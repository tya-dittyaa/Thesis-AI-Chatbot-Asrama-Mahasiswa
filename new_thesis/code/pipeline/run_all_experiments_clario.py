"""
Master Sequential Experiment Runner (ClarioHub Gateway)
Urutan satu-per-satu: S1 -> S2 -> S3 -> S4 -> S4 Retry -> Compare -> Dev Calibration -> Agent 3 Audit.
Default menggunakan --resume (aman jika terputus); gunakan --fresh untuk mulai dari nol.
"""

import os
import sys
import time
import argparse
import subprocess
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

PIPELINE_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = PIPELINE_DIR.parent
PYTHON_EXE = r"E:\Thesis\legacy_thesis\code\venv\Scripts\python.exe"

load_dotenv(WORKSPACE_ROOT / ".env", override=True)
CLARIO_MODEL = os.getenv("CLARIO_MODEL", "clario/gemini-3.7-flash").strip()

parser = argparse.ArgumentParser(description="Sequential ClarioHub Experiment Runner")
parser.add_argument("--fresh", action="store_true", help="Mulai dari nol (--no-resume), menimpa hasil lama")
args = parser.parse_args()
RESUME_FLAG = "--no-resume" if args.fresh else "--resume"

print("=" * 80)
print("CLARIOHUB SEQUENTIAL PIPELINE RUNNER (SATU PER SATU)")
print("=" * 80)
print(f"Timestamp   : {datetime.now().isoformat()}")
print(f"Model       : {CLARIO_MODEL}")
print(f"Mode        : {'FRESH (--no-resume)' if args.fresh else 'SAFE RESUME (--resume)'}")
print(f"Python      : {PYTHON_EXE}")
print("=" * 80, flush=True)


def run_step(step_name: str, script_path: str, extra_args: list[str] | None = None):
    print(f"\n{'#' * 80}\nMEMULAI: {step_name}\n{'#' * 80}\n", flush=True)
    cmd = [PYTHON_EXE, script_path] + (extra_args or [])
    t0 = time.time()
    res = subprocess.run(cmd, cwd=str(WORKSPACE_ROOT))
    dur = time.time() - t0
    if res.returncode != 0:
        print(f"\n[ERROR] {step_name} gagal (exit {res.returncode}) setelah {dur:.1f}s.", flush=True)
        sys.exit(res.returncode)
    print(f"\n[SUKSES] {step_name} selesai dalam {dur:.1f}s ({dur / 60:.2f} menit).\n", flush=True)


run_step("1/8 Skenario 1: Classical ML (TF-IDF + Logistic Regression)", "pipeline/00_classical_ml_baseline/run_classical_ml.py")
run_step(f"2/8 Skenario 2: Single-Agent Baseline ({CLARIO_MODEL})", "pipeline/05_single_agent_baseline/run_single_agent_baseline.py", [RESUME_FLAG])
run_step(f"3/8 Skenario 3: Single-Agent + RAG ({CLARIO_MODEL})", "pipeline/05b_single_agent_rag/run_single_agent_rag.py", [RESUME_FLAG])
run_step(f"4/8 Skenario 4: Modular Chained MAS ({CLARIO_MODEL})", "pipeline/06_multi_agent_system/run_multi_agent_system.py", [RESUME_FLAG])
run_step(f"5/8 Skenario 4b: Fair Retry Failed MAS Tickets ({CLARIO_MODEL})", "pipeline/06_multi_agent_system/retry_failed_mas_tickets.py")
run_step("6/8 Tahap 07: Comparative Evaluation, Stats, Hybrid Sweep & Figures", "pipeline/07_comparative_evaluation/compare_results.py")
run_step(f"7/8 Tahap 07b: Disjoint Dev-Set Hybrid Calibration ({CLARIO_MODEL})", "pipeline/07_comparative_evaluation/calibrate_hybrid_dev.py", ["--model", CLARIO_MODEL])
run_step(f"8/8 Tahap 07c: Automated LLM-as-a-Judge Audit ({CLARIO_MODEL})", "pipeline/07_comparative_evaluation/audit_agent3_and_kappa.py", ["--llm-judge", "--model", CLARIO_MODEL])

print("=" * 80)
print(f"SELURUH PIPELINE CLARIO SELESAI PADA {datetime.now().isoformat()}!")
print("=" * 80)
