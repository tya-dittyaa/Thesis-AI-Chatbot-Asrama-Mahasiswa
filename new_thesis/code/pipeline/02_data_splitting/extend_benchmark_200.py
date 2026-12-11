"""
Perluas Golden Benchmark dari 100 menjadi 200 tiket per departemen (500 -> 1.000).
=================================================================================
Letakkan file ini di: pipeline/02_data_splitting/extend_benchmark_200.py
Jalankan SEKALI, sebelum menjalankan ulang pipeline:

    python pipeline/02_data_splitting/extend_benchmark_200.py            # cek saja (dry run)
    python pipeline/02_data_splitting/extend_benchmark_200.py --apply    # tulis file & patch script

Prinsip:
  1. 500 tiket lama TETAP (tidak diubah) -> hasil S2-S4 lama bisa dipakai ulang lewat --resume.
  2. 100 tiket baru per departemen diambil dari train_pool (seed 2026), dengan syarat
     tidak beririsan dengan dev set 50 tiket (seed 123) yang dipakai kalibrasi hybrid.
  3. Dev set 50 dibekukan ke data/dev_set_50.csv, supaya kalibrasi hybrid tidak berubah
     walaupun train_pool mengecil.
  4. train_pool baru = train_pool lama dikurangi 500 tiket baru (S1 dilatih ulang di pool ini).
  5. Semua file lama dibackup dengan akhiran _v500. Tidak ada .env / API key yang dibaca.
"""

import sys
import shutil
import argparse
from pathlib import Path

import pandas as pd

SPLIT_DIR = Path(__file__).resolve().parent
PIPELINE_DIR = SPLIT_DIR.parent
DATA = SPLIT_DIR / "data"

OLD_TEST = DATA / "test_golden_benchmark_500.csv"
NEW_TEST = DATA / "test_golden_benchmark_1000.csv"
TRAIN = DATA / "train_pool.csv"
TRAIN_BAK = DATA / "train_pool_v500.csv"
DEV_FILE = DATA / "dev_set_50.csv"

PER_DEPT_TARGET = 200
NEW_SEED = 2026
DEV_SEED, DEV_PER_DEPT = 123, 10          # harus sama dengan calibrate_hybrid_dev.py
MIN_TRAIN_PER_DEPT = 150                  # batas aman sisa data latih S1 per departemen

# Script yang membaca nama benchmark secara hardcode
SCRIPTS_TO_PATCH = [
    "00_classical_ml_baseline/run_classical_ml.py",
    "05_single_agent_baseline/run_single_agent_baseline.py",
    "05b_single_agent_rag/run_single_agent_rag.py",
    "06_multi_agent_system/run_multi_agent_system.py",
    "06_multi_agent_system/retry_failed_mas_tickets.py",
    "07_comparative_evaluation/compare_results.py",
    "07_comparative_evaluation/calibrate_hybrid_dev.py",
]
CALIB = PIPELINE_DIR / "07_comparative_evaluation" / "calibrate_hybrid_dev.py"
CALIB_ANCHOR = "    dev_df = pd.concat(dev_parts, ignore_index=True)\n"
CALIB_INSERT = (
    '    _dev_fixed = PIPELINE_DIR / "02_data_splitting" / "data" / "dev_set_50.csv"\n'
    '    if _dev_fixed.exists():  # dev set dibekukan oleh extend_benchmark_200.py\n'
    '        dev_df = pd.read_csv(_dev_fixed)\n'
)


def rebuild_dev_set(train_df, bench_ids):
    """Reproduksi persis cara calibrate_hybrid_dev.py memilih dev set."""
    # Urutan sama dengan DEPARTMENTS di compare_results.py (urutan memengaruhi hasil sampling)
    DEPARTMENTS = ["Estate Department", "Operations", "Finance", "Marketing", "Student Support Office"]
    t = train_df[~train_df["FeedbackHeaderID"].astype(str).isin(bench_ids)].copy()
    t = t[t["CleanedComplaint"].notna() & (t["CleanedComplaint"].astype(str).str.strip().str.len() >= 15)]
    parts = [t[t["HandledDepartmentName"] == d].sample(n=DEV_PER_DEPT, random_state=DEV_SEED) for d in DEPARTMENTS]
    return pd.concat(parts, ignore_index=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="Tulis file dan patch script (tanpa ini hanya dry run)")
    args = ap.parse_args()

    if NEW_TEST.exists():
        sys.exit(f"[STOP] {NEW_TEST.name} sudah ada. Script ini hanya boleh dijalankan sekali.")
    if TRAIN_BAK.exists():
        sys.exit(f"[STOP] {TRAIN_BAK.name} sudah ada; train_pool kemungkinan sudah diperkecil.")

    old = pd.read_csv(OLD_TEST)
    train = pd.read_csv(TRAIN)
    old_ids = set(old["FeedbackHeaderID"].astype(str))
    assert len(old) == 500, f"Benchmark lama bukan 500 tiket ({len(old)})"
    assert old_ids.isdisjoint(set(train["FeedbackHeaderID"].astype(str))), "Benchmark lama beririsan dengan train_pool!"

    # 1) Bekukan dev set lama dan cek terhadap hasil kalibrasi Desember (jika ada)
    dev = rebuild_dev_set(train, old_ids)
    dev_ids = set(dev["FeedbackHeaderID"].astype(str))
    for p in [PIPELINE_DIR / "07_comparative_evaluation" / "results" / "dev_s2_predictions.csv",
              PIPELINE_DIR / "model_runs" / "gemini-3.7-flash" / "07_comparative_evaluation" / "results" / "dev_s2_predictions.csv"]:
        if p.exists():
            prev = set(pd.read_csv(p)["FeedbackHeaderID"].astype(str))
            print(f"[CEK] Dev set hasil rekonstruksi == dev set di {p.relative_to(PIPELINE_DIR)}: {prev == dev_ids}")
            assert prev == dev_ids, "Dev set tidak sama dengan run Desember; hentikan dan cek dulu."
            break
    else:
        print("[INFO] dev_s2_predictions.csv tidak ditemukan; dev set tidak bisa dicek silang.")

    # 2) Ambil 100 tiket baru per departemen dari train_pool, di luar dev set
    pool = train[~train["FeedbackHeaderID"].astype(str).isin(dev_ids)]
    new_parts = []
    print("\n[KETERSEDIAAN]")
    for dept, g_old in old.groupby("HandledDepartmentName"):
        need = PER_DEPT_TARGET - len(g_old)
        cand = pool[pool["HandledDepartmentName"] == dept]
        left = len(train[train["HandledDepartmentName"] == dept]) - need
        print(f"  {dept:25} lama {len(g_old)}, tambah {need}, kandidat {len(cand):,}, sisa latih S1 {left:,}")
        assert len(cand) >= need, f"{dept}: kandidat tidak cukup"
        assert left >= MIN_TRAIN_PER_DEPT, f"{dept}: sisa data latih terlalu sedikit ({left})"
        new_parts.append(cand.sample(n=need, random_state=NEW_SEED))
    new = pd.concat(new_parts, ignore_index=True)

    old = old.assign(BenchmarkBatch="v500")
    new = new.assign(BenchmarkBatch="added_2026-12")
    bench = pd.concat([old, new[old.columns]], ignore_index=True)
    new_ids = set(new["FeedbackHeaderID"].astype(str))
    new_train = train[~train["FeedbackHeaderID"].astype(str).isin(new_ids)].reset_index(drop=True)

    assert len(bench) == 1000 and bench["FeedbackHeaderID"].astype(str).is_unique
    assert (bench["HandledDepartmentName"].value_counts() == PER_DEPT_TARGET).all()
    assert set(bench["FeedbackHeaderID"].astype(str)).isdisjoint(set(new_train["FeedbackHeaderID"].astype(str)))
    assert set(bench["FeedbackHeaderID"].astype(str)).isdisjoint(dev_ids)
    print(f"\nBenchmark baru: {len(bench)} tiket; train_pool: {len(train):,} -> {len(new_train):,}; dev set: {len(dev)} (dibekukan)")

    if not args.apply:
        print("\n[DRY RUN] Belum ada file yang ditulis. Jalankan lagi dengan --apply.")
        return

    # 3) Tulis file (backup dulu)
    shutil.copy2(TRAIN, TRAIN_BAK)
    bench.to_csv(NEW_TEST, index=False, encoding="utf-8")
    new_train.to_csv(TRAIN, index=False, encoding="utf-8")
    dev.to_csv(DEV_FILE, index=False, encoding="utf-8")
    print(f"[OK] Ditulis: {NEW_TEST.name}, {TRAIN.name} (backup {TRAIN_BAK.name}), {DEV_FILE.name}")

    # 4) Patch nama benchmark di script pipeline (backup .bak_v500)
    for rel in SCRIPTS_TO_PATCH:
        p = PIPELINE_DIR / rel
        if not p.exists():
            print(f"[LEWATI] {rel} tidak ada"); continue
        src = p.read_text(encoding="utf-8")
        out = src.replace("test_golden_benchmark_500.csv", "test_golden_benchmark_1000.csv")
        if p == CALIB and CALIB_ANCHOR in out and "dev_set_50.csv" not in out:
            out = out.replace(CALIB_ANCHOR, CALIB_ANCHOR + CALIB_INSERT)
        if out != src:
            shutil.copy2(p, p.with_suffix(p.suffix + ".bak_v500"))
            p.write_text(out, encoding="utf-8")
            print(f"[PATCH] {rel}")
    print("\nSelesai. Lanjutkan dengan langkah di README (jalankan pipeline dengan --resume).")


if __name__ == "__main__":
    main()

