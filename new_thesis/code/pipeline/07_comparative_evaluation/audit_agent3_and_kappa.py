"""
Agent 3 & Entity Extraction Audit Utility:
1. --llm-judge : Automated LLM-as-a-Judge audit on the 50 stratified samples
                 (explicitly labeled as automated judge; never overwrites human Rater1/Rater2 columns).
2. --compute-kappa : Computes Cohen's Kappa and summary metrics once 2 human raters fill
                     results/agent3_entity_eval_sample_50.csv.
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
from dotenv import load_dotenv
from google.genai import types
from sklearn.metrics import cohen_kappa_score
from tqdm import tqdm

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = BASE_DIR.parent.parent
if str(WORKSPACE_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKSPACE_ROOT))

from pipeline.api_key_manager import ApiKeyManager
from pipeline.clario_client import call_clario_completion

JUDGE_SYSTEM_PROMPT = """Anda adalah auditor kualitas sistem triase keluhan fasilitas hunian mahasiswa (Binus Square).
Evaluasi output ekstraksi entitas (Agen 2) dan draf balasan staf (Agen 3) berdasarkan keluhan asli mahasiswa.
Keluarkan JSON murni dengan tepat 5 kunci:
- "entity_correct_01": 1 jika FacilityItem dan PredictedCategory relevan dengan keluhan, 0 jika salah/mengada-ada.
- "urgency_ok_01": 1 jika UrgencyLevel (Low/Medium/High/Emergency) wajar untuk keluhan tersebut, 0 jika jelas meleset.
- "reply_empathy_1to5": integer 1-5 menilai kesopanan, empati, dan kejelasan tindak lanjut pada OfficialStaffReply.
- "no_hallucination_01": 1 jika OfficialStaffReply TIDAK mengarang angka tagihan/saldo/jadwal pasti/kebijakan palsu di luar keluhan, 0 jika berhalusinasi.
- "judge_note": catatan singkat (<= 20 kata) alasan penilaian."""


def run_llm_judge(sample_path: Path, results_dir: Path, model_name: str):
    load_dotenv(WORKSPACE_ROOT / ".env", override=True)
    clario_key = os.getenv("CLARIO_API_KEY", "").strip()
    use_clario = bool(clario_key and "YOUR_API_KEY" not in clario_key)
    km = None if use_clario else ApiKeyManager(env_path=str(WORKSPACE_ROOT / ".env"), min_interval_per_key=4.15)
    df = pd.read_csv(sample_path)
    cfg = types.GenerateContentConfig(
        system_instruction=JUDGE_SYSTEM_PROMPT,
        temperature=0.0,
        response_mime_type="application/json",
    )

    def score_one(row):
        prompt = (
            f"Keluhan Mahasiswa: {row.get('CleanedComplaint', '')}\n"
            f"Departemen Prediksi: {row.get('PredictedDepartmentName', '')}\n"
            f"Kategori: {row.get('PredictedCategory', '')} | Urgensi: {row.get('UrgencyLevel', '')} | Fasilitas: {row.get('FacilityItem', '')}\n"
            f"Draf Balasan Agen 3: {row.get('OfficialStaffReply', '')}"
        )
        parsed = {}
        if use_clario:
            clario_model = os.getenv("CLARIO_MODEL", model_name).strip()
            parsed, _, _, _, _ = call_clario_completion(
                messages=[{"role": "system", "content": JUDGE_SYSTEM_PROMPT}, {"role": "user", "content": prompt}],
                model=clario_model,
                temperature=0.0,
                response_format={"type": "json_object"},
            )
        else:
            for _ in range(10):
                key_idx, client = km.acquire_client_with_index()
                try:
                    resp = client.models.generate_content(model=model_name, contents=prompt, config=cfg)
                    parsed = json.loads(resp.text)
                    break
                except Exception as e:
                    err_l = str(e).lower()
                    if any(k in err_l for k in ["api_key_invalid", "401", "403"]):
                        km.mark_invalid(key_idx)
                    elif "perday" in err_l or "requests per day" in err_l or ("429" in err_l and "quota" in err_l):
                        km.mark_daily_exhausted(key_idx)
                    else:
                        km.rotate(wait_sec=2, idx=key_idx)
        return {
            "FeedbackHeaderID": row["FeedbackHeaderID"],
            "HandledDepartmentName": row["HandledDepartmentName"],
            "PredictedDepartmentName": row["PredictedDepartmentName"],
            "EntityCorrect_01": int(parsed.get("entity_correct_01", 0)),
            "UrgencyOk_01": int(parsed.get("urgency_ok_01", 0)),
            "ReplyEmpathy_1to5": int(parsed.get("reply_empathy_1to5", 0)),
            "NoHallucination_01": int(parsed.get("no_hallucination_01", 0)),
            "JudgeNote": str(parsed.get("judge_note", "")),
        }

    out_rows = []
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(score_one, r) for _, r in df.iterrows()]
        for f in tqdm(as_completed(futs), total=len(futs), desc="LLM-as-a-Judge (N=50)"):
            out_rows.append(f.result())

    df_out = pd.DataFrame(out_rows)
    df_out.to_csv(results_dir / "agent3_llm_judge_50.csv", index=False, encoding="utf-8-sig")
    summary = {
        "timestamp": datetime.now().isoformat(),
        "evaluator": f"Automated LLM-as-a-Judge ({model_name})",
        "n": int(len(df_out)),
        "entity_accuracy_pct": round(float(df_out["EntityCorrect_01"].mean() * 100), 2),
        "urgency_appropriateness_pct": round(float(df_out["UrgencyOk_01"].mean() * 100), 2),
        "reply_empathy_mean_1to5": round(float(df_out["ReplyEmpathy_1to5"].mean()), 2),
        "no_hallucination_pct": round(float(df_out["NoHallucination_01"].mean() * 100), 2),
    }
    (results_dir / "agent3_llm_judge_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nAUTOMATED LLM-AS-A-JUDGE SUMMARY (N=50):")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def compute_human_kappa(sample_path: Path, results_dir: Path):
    df = pd.read_csv(sample_path)
    pairs = [
        ("entity_correct", "Rater1_EntityCorrect_01", "Rater2_EntityCorrect_01"),
        ("urgency_ok", "Rater1_UrgencyOk_01", "Rater2_UrgencyOk_01"),
        ("reply_empathy", "Rater1_ReplyEmpathy_1to5", "Rater2_ReplyEmpathy_1to5"),
        ("no_hallucination", "Rater1_NoHallucination_01", "Rater2_NoHallucination_01"),
    ]
    report = {}
    for name, c1, c2 in pairs:
        sub = df[[c1, c2]].dropna()
        if len(sub) < 2:
            report[name] = {"status": "incomplete", "filled_rows": int(len(sub))}
            continue
        r1, r2 = sub[c1].astype(int), sub[c2].astype(int)
        weights = "quadratic" if "1to5" in c1 else None
        kappa = float(cohen_kappa_score(r1, r2, weights=weights)) if (r1.nunique() > 1 or r2.nunique() > 1) else 1.0
        report[name] = {
            "n": int(len(sub)),
            "exact_agreement_pct": round(float((r1 == r2).mean() * 100), 2),
            "cohen_kappa": round(kappa, 4),
            "mean_score": round(float((r1.mean() + r2.mean()) / 2.0), 3),
        }
    (results_dir / "agent3_human_kappa_summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--llm-judge", action="store_true")
    parser.add_argument("--compute-kappa", action="store_true")
    parser.add_argument("--model", type=str, default="gemini-3.1-flash-lite")
    args = parser.parse_args()

    results_dir = BASE_DIR / "results"
    sample_path = results_dir / "agent3_entity_eval_sample_50.csv"
    if not sample_path.exists():
        print(f"[ERROR] Sample file not found: {sample_path}. Run compare_results.py first.")
        sys.exit(1)

    if args.llm_judge:
        run_llm_judge(sample_path, results_dir, args.model)
    if args.compute_kappa:
        compute_human_kappa(sample_path, results_dir)
    if not args.llm_judge and not args.compute_kappa:
        print("Specify --llm-judge and/or --compute-kappa")


if __name__ == "__main__":
    main()

