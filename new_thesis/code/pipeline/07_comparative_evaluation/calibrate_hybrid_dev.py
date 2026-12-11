"""
Disjoint Dev-Set Calibration for Hybrid Gate (S2 Fast-Path + S4 MAS).
Samples N=50 stratified tickets (10/dept, seed=123) from train_pool.csv (strictly disjoint
from test_golden_benchmark_1000.csv), runs S2 and S4, and selects the optimal (gate_mode, theta)
strictly on the dev set to avoid test-set tuning bias.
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
from tqdm import tqdm

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASE_DIR = Path(__file__).resolve().parent
PIPELINE_DIR = BASE_DIR.parent
WORKSPACE_ROOT = PIPELINE_DIR.parent
for p in [
    WORKSPACE_ROOT,
    PIPELINE_DIR / "05_single_agent_baseline",
    PIPELINE_DIR / "06_multi_agent_system",
    BASE_DIR,
]:
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from pipeline.api_key_manager import ApiKeyManager
from run_single_agent_baseline import call_gemini_baseline, normalize_dept_name
from run_multi_agent_system import (
    HandbookRetriever,
    call_agent1_reception,
    call_agent2_triage,
    call_agent3_response,
)
from compare_results import DEPARTMENTS, sweep_hybrid_thresholds


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=str, default="gemini-3.1-flash-lite")
    parser.add_argument("--per-dept", type=int, default=10)
    parser.add_argument("--seed", type=int, default=123)
    args = parser.parse_args()

    load_dotenv(WORKSPACE_ROOT / ".env", override=True)
    clario_key = os.getenv("CLARIO_API_KEY", "").strip()
    use_clario = bool(clario_key and "YOUR_API_KEY" not in clario_key)
    km = None
    if not use_clario:
        km = ApiKeyManager(env_path=str(WORKSPACE_ROOT / ".env"), min_interval_per_key=4.15)
        # Pre-probe keys so exhausted RPD keys are skipped immediately
        for idx, client in enumerate(km.clients):
            try:
                client.models.generate_content(model=args.model, contents="OK")
            except Exception as e:
                err_l = str(e).lower()
                if any(k in err_l for k in ["perday", "quota", "429", "resource_exhausted"]):
                    km.mark_daily_exhausted(idx)
                elif any(k in err_l for k in ["invalid", "401", "403"]):
                    km.mark_invalid(idx)

    train_df = pd.read_csv(PIPELINE_DIR / "02_data_splitting" / "data" / "train_pool.csv")
    bench_ids = set(pd.read_csv(PIPELINE_DIR / "02_data_splitting" / "data" / "test_golden_benchmark_1000.csv", usecols=["FeedbackHeaderID"])["FeedbackHeaderID"].astype(str))
    train_df = train_df[~train_df["FeedbackHeaderID"].astype(str).isin(bench_ids)].copy()
    train_df = train_df[train_df["CleanedComplaint"].notna() & (train_df["CleanedComplaint"].astype(str).str.strip().str.len() >= 15)]

    dev_parts = [train_df[train_df["HandledDepartmentName"] == d].sample(n=args.per_dept, random_state=args.seed) for d in DEPARTMENTS]
    dev_df = pd.concat(dev_parts, ignore_index=True)
    _dev_fixed = PIPELINE_DIR / "02_data_splitting" / "data" / "dev_set_50.csv"
    if _dev_fixed.exists():  # dev set dibekukan oleh extend_benchmark_200.py
        dev_df = pd.read_csv(_dev_fixed)
    assert set(dev_df["FeedbackHeaderID"].astype(str)).isdisjoint(bench_ids), "Dev set overlaps benchmark!"

    prompts_dir = PIPELINE_DIR / "04_agent_schemas_and_prompts" / "prompts"
    s2_prompt = (prompts_dir / "single_agent_baseline.txt").read_text(encoding="utf-8")
    p1 = (prompts_dir / "agent1_reception_rag.txt").read_text(encoding="utf-8")
    p2 = (prompts_dir / "agent2_triage_specialist.txt").read_text(encoding="utf-8")
    p3 = (prompts_dir / "agent3_response_generator.txt").read_text(encoding="utf-8")
    tool_schema = json.loads((PIPELINE_DIR / "04_agent_schemas_and_prompts" / "schemas" / "triage_tool_schema.json").read_text(encoding="utf-8"))
    retriever = HandbookRetriever(PIPELINE_DIR / "06_multi_agent_system" / "data" / "handbook_chunks.json")

    def eval_s2(row):
        tid = str(row["FeedbackHeaderID"])
        complaint = str(row["CleanedComplaint"]).strip()
        handled = str(row["HandledDepartmentName"]).strip()
        parsed, _, lat, pt, rt = call_gemini_baseline(None, args.model, s2_prompt, {"CleanedComplaint": complaint}, key_manager=km)
        pred = normalize_dept_name(parsed.get("target_department_name") or parsed.get("target_department") or "")
        conf = float(parsed.get("confidence_score", 0.0) or 0.0)
        return {
            "FeedbackHeaderID": tid,
            "HandledDepartmentName": handled,
            "PredictedDepartmentName": pred,
            "ConfidenceScore": round(conf, 3),
            "IsCorrect": int(pred.lower().strip() == handled.lower().strip()),
            "IsValidJson": int(bool(parsed)),
            "LatencySeconds": round(lat, 3),
            "TotalTokens": int(pt + rt),
        }

    def eval_s4(row):
        tid = str(row["FeedbackHeaderID"])
        complaint = str(row["CleanedComplaint"]).strip()
        handled = str(row["HandledDepartmentName"]).strip()
        chunks = retriever.retrieve(complaint, top_k=2, min_score=0.08)
        ctx = "\n\n".join([f"[{c['section_title']} (Hal. {c['page_start']})]\n{c['text_content']}" for c in chunks])
        a1, lat1, tok1 = call_agent1_reception(None, args.model, p1, complaint, ctx, key_manager=km)
        a1_sum = a1.get("complaint_summary") or a1.get("direct_answer") or complaint
        a1_pol = a1.get("extracted_handbook_policy") or a1.get("direct_answer") or ""
        _, tool_args, lat2, tok2 = call_agent2_triage(None, args.model, p2, tool_schema, complaint, a1_sum, "", agent1_policy=a1_pol, key_manager=km)
        fn_ok = int(bool(tool_args and "target_department" in tool_args))
        pred = normalize_dept_name(tool_args.get("target_department_name") or tool_args.get("target_department") or "")
        conf = float(tool_args.get("confidence_score", 0.0) or 0.0)
        _, lat3, tok3 = call_agent3_response(None, args.model, p3, complaint, tool_args, key_manager=km)
        return {
            "FeedbackHeaderID": tid,
            "HandledDepartmentName": handled,
            "PredictedDepartmentName": pred,
            "ConfidenceScore": round(conf, 3),
            "IsCorrect": int(pred.lower().strip() == handled.lower().strip()),
            "FunctionCallSuccess": fn_ok,
            "TotalLatencySeconds": round(lat1 + lat2 + lat3, 3),
            "TotalTokens": int(tok1 + tok2 + tok3),
        }

    rows_list = [row for _, row in dev_df.iterrows()]
    s2_rows, s4_rows = [], []
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(eval_s2, r) for r in rows_list]
        for f in tqdm(as_completed(futs), total=len(futs), desc="Dev S2"):
            s2_rows.append(f.result())
    with ThreadPoolExecutor(max_workers=5) as ex:
        futs = [ex.submit(eval_s4, r) for r in rows_list]
        for f in tqdm(as_completed(futs), total=len(futs), desc="Dev S4"):
            s4_rows.append(f.result())

    df_dev_s2 = pd.DataFrame(s2_rows)
    df_dev_s4 = pd.DataFrame(s4_rows)
    df_sweep = sweep_hybrid_thresholds(df_dev_s2, df_dev_s4)

    # Pick best config on dev set by Macro-F1 (tie-break by lower latency)
    best = df_sweep.sort_values(by=["macro_f1", "avg_latency_sec"], ascending=[False, True]).iloc[0].to_dict()

    results_dir = BASE_DIR / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    df_dev_s2.to_csv(results_dir / "dev_s2_predictions.csv", index=False, encoding="utf-8")
    df_dev_s4.to_csv(results_dir / "dev_s4_predictions.csv", index=False, encoding="utf-8")
    df_sweep.to_csv(results_dir / "dev_hybrid_sweep.csv", index=False, encoding="utf-8")

    summary = {
        "timestamp": datetime.now().isoformat(),
        "model": args.model,
        "dev_n": len(dev_df),
        "per_dept": args.per_dept,
        "seed": args.seed,
        "dev_s2_accuracy": round(float(df_dev_s2["IsCorrect"].mean() * 100), 2),
        "dev_s4_accuracy": round(float(df_dev_s4["IsCorrect"].mean() * 100), 2),
        "selected_on_dev": best,
    }
    (results_dir / "dev_hybrid_calibration.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDEV-SET HYBRID CALIBRATION COMPLETE:")
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    print("\nDEV SWEEP:")
    print(df_sweep.to_string(index=False))


if __name__ == "__main__":
    main()

