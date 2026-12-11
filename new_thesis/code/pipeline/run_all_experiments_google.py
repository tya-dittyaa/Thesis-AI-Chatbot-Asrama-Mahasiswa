"""
Master Pipeline Runner: Skenario 1 - 4, Dev Calibration, Agent 3 Audit & Comparative Evaluation
Provider: Google GenAI Direct (6 API Keys Load Balanced)
Model   : gemini-3.5-flash-lite
"""

import sys
import time
import shutil
import argparse
import subprocess
from pathlib import Path
from datetime import datetime

parser = argparse.ArgumentParser()
parser.add_argument("--fresh", action="store_true", help="Gunakan --no-resume untuk mulai dari nol (menimpa progres lama)")
_args = parser.parse_args()
RESUME_FLAG = "--no-resume" if _args.fresh else "--resume"

PIPELINE_DIR = Path(__file__).resolve().parent
WORKSPACE_ROOT = PIPELINE_DIR.parent
PYTHON_EXE = r"E:\Thesis\legacy_thesis\code\venv\Scripts\python.exe"
MODEL_NAME = "gemini-3.5-flash-lite"

print("=" * 80)
print("GOOGLE GENAI PIPELINE RUNNER — FULL CLEAN EVALUATION")
print("=" * 80)
print(f"Timestamp   : {datetime.now().isoformat()}")
print(f"Model       : {MODEL_NAME} (Google GenAI Direct)")
print(f"Python      : {PYTHON_EXE}")
print(f"Benchmark   : 500 tiket bersih (test_golden_benchmark_500.csv)")
print("=" * 80)

# Archive previous 3.1-flash-lite predictions before clean overwrite
arch_dir = PIPELINE_DIR / "_archive_31_flash_lite"
arch_dir.mkdir(exist_ok=True)
for rel in [
    "05_single_agent_baseline/results/baseline_predictions.csv",
    "05b_single_agent_rag/results/single_agent_rag_predictions.csv",
    "06_multi_agent_system/results/mas_predictions.csv",
]:
    src = PIPELINE_DIR / rel
    if src.exists() and not (arch_dir / src.name).exists():
        shutil.copy2(src, arch_dir / src.name)

def run_step(step_name: str, script_path: str, args: list = None):
    print(f"\n{'#'*80}")
    print(f"MEMULAI: {step_name}")
    print(f"{'#'*80}\n", flush=True)
    cmd = [PYTHON_EXE, script_path] + (args or [])
    t0 = time.time()
    res = subprocess.run(cmd, cwd=str(WORKSPACE_ROOT))
    dur = time.time() - t0
    if res.returncode != 0:
        print(f"\n[ERROR] {step_name} gagal dengan return code {res.returncode} setelah {dur:.1f}s!", flush=True)
        sys.exit(res.returncode)
    print(f"\n[SUKSES] {step_name} selesai dalam {dur:.1f}s ({dur/60:.2f} menit).\n", flush=True)

# 1. Skenario 1: Classical ML (instan, 1 detik)
run_step("Skenario 1: Classical ML (TF-IDF + Logistic Regression)", "pipeline/00_classical_ml_baseline/run_classical_ml.py")

# 2. Skenario 2: Monolithic Single-Agent Baseline
run_step(f"Skenario 2: Monolithic Single-Agent Baseline ({MODEL_NAME})", "pipeline/05_single_agent_baseline/run_single_agent_baseline.py", ["--model", MODEL_NAME, RESUME_FLAG])

# 3. Skenario 3: Single-Agent + RAG Handbook
run_step(f"Skenario 3: Single-Agent + RAG Handbook ({MODEL_NAME})", "pipeline/05b_single_agent_rag/run_single_agent_rag.py", ["--model", MODEL_NAME, RESUME_FLAG])

# 4. Skenario 4: Modular Chained Multi-Agent System (MAS)
run_step(f"Skenario 4: Modular Chained MAS ({MODEL_NAME})", "pipeline/06_multi_agent_system/run_multi_agent_system.py", ["--model", MODEL_NAME, RESUME_FLAG])

# 4b. Auto-retry any transient API/quota failures on S4 (fair retry only)
run_step(f"Skenario 4b: Fair Retry Failed MAS Tickets ({MODEL_NAME})", "pipeline/06_multi_agent_system/retry_failed_mas_tickets.py", ["--model", MODEL_NAME])

# 5. Comparative Evaluation, Stats, Hybrid Sweep & 50-Sample Export
run_step("Tahap 07: Comparative Evaluation & Figures Generation", "pipeline/07_comparative_evaluation/compare_results.py")

# 6. Disjoint Dev-Set Calibration for Hybrid Gate (N=50 from train_pool.csv)
run_step(f"Tahap 07b: Disjoint Dev-Set Hybrid Calibration ({MODEL_NAME})", "pipeline/07_comparative_evaluation/calibrate_hybrid_dev.py", ["--model", MODEL_NAME])

# 7. Automated LLM-as-a-Judge Audit on 50 Agent 3 Samples
run_step(f"Tahap 07c: Automated LLM-as-a-Judge Audit ({MODEL_NAME})", "pipeline/07_comparative_evaluation/audit_agent3_and_kappa.py", ["--llm-judge", "--model", MODEL_NAME])

print("\n" + "=" * 80)
print(f"SELURUH EKSPERIMEN PENELITIAN SELESAI PADA {datetime.now().isoformat()}!")
print("=" * 80)

