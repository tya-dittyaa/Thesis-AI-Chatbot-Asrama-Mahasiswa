# Handoff README — Status Riset & Eksekusi Tesis (11 Des 2026)

Dokumen ini merangkum seluruh pekerjaan yang sudah selesai dan langkah lanjut untuk percakapan baru.

---

## 1. Konteks Singkat Tesis
- **Judul:** *"Pengembangan Arsitektur Multi-Agent System Berbasis LLM Function Calling untuk Otomasi Triase Keluhan di Fasilitas Hunian Mahasiswa"* (MTI BINUS, 2026 — studi kasus Binus Square).
- **4 Skenario + Hybrid:**
  - `S1`: Classical ML (`TF-IDF + Logistic Regression`)
  - `S2`: Monolithic Single-Agent (Zero-Shot JSON)
  - `S3`: Single-Agent + RAG *Boarder Handbook* (46 chunk, $\tau \ge 0.08$)
  - `S4`: Modular Chained MAS (Agen 1 *Policy Distiller* → Agen 2 *Native Function Calling* → Agen 3 draf respon staf)
  - `Hybrid`: Tier-1 S2 → eskalasi ke Tier-2 S4 jika `ConfidenceScore < 0.85` (`conf_only`, dikalibrasi di *dev set* terpisah $N=50$ dari `train_pool.csv`).
- **Aturan Wajib (Jangan Dilanggar):**
  1. Jangan pernah menampilkan, menyalin, atau memasukkan `.env` / API key ke zip atau chat.
  2. Model utama tetap `clario/gemini-3.7-flash` (jangan ubah prompt, skema, temperature, atau model).
  3. Jangan memilih ulang ambang Hybrid di benchmark — gate tetap terkunci di `conf_only`, $\theta = 0.85$.
  4. Jangan ubah 500 tiket benchmark lama (`v500`).

---

## 2. Yang Sudah Selesai (10–11 Des 2026)

### A. Evaluasi Dual-Model 500 Tiket (Selesai 100%, 0 Error)
Disimpan di `E:\Thesis\new_thesis\code\pipeline\model_runs\`:
- **`clario/gemini-3.7-flash` (utama):** S2 `75.0%` · S3 `74.2%` · S4 `75.0%` (100% *Native Tool Calling*, kalibrasi $\Delta = +0.084$, Hybrid `conf<0.85`: `75.0%` Acc, latensi `-50.0%`, token `-58.0%`, eskalasi `6.0%` dengan efek bersih `3 diperbaiki − 3 dirusak = +0`). Audit Agen 3 ($N=50$): Entity `98.0%`, Urgensi `100.0%`, Empati `4.70/5`, *No-Hallucination* `100.0%`.
- **`clario/deepseek-v4-flash` (pembanding lintas keluarga):** S2 `74.0%` · S3 `74.6%` · S4 `73.0%` (`SO` `76.0%`, 100% *Native Tool Calling*, latensi `64.55s`, kalibrasi $\Delta = +0.105$, Hybrid *dev-locked* `conf<0.70`: `74.2%` Acc, latensi `-84.6%`, token `-63.1%`). Audit Agen 3 ($N=50$): Entity `94.0%`, Urgensi `100.0%`, Empati `4.82/5`, *No-Hallucination* `88.0%`.
- **Naskah Bab 3, Bab 4, Bab 5** di `E:\Thesis\new_thesis\manuscript\` sudah diperbarui dengan hasil dual-model 500 tiket + uji statistik (Exact McNemar + 95% Bootstrap CI) dan dikemas bersih tanpa PII/secret di `E:\Thesis\new_thesis.zip` (5.59 MB).

### B. Perluasan Benchmark 500 → 1.000 Tiket (Keputusan Bimbingan 11 Des 2026)
- **Backup sebelum perluasan:** `E:\Thesis\backup_sebelum_1000.zip` (33.81 MB, tanpa `.env`).
- **Skrip yang sudah dibuat & dijalankan di `E:\Thesis\new_thesis\code\`:**
  - `pipeline\02_data_splitting\extend_benchmark_200.py` — sudah dijalankan (`--apply`) dan lolos verifikasi `[CEK] Dev set == dev_s2_predictions.csv: True`.
    - Menghasilkan `test_golden_benchmark_1000.csv` (200/dept: 500 `v500` + 500 `added_2026-12`), `train_pool.csv` (28.664 tiket, `SO` sisa 247, backup di `train_pool_v500.csv`), dan `dev_set_50.csv` (dibekukan).
    - Sudah mem-patch 7 skrip pipeline (backup `.bak_v500`).
  - `pipeline\07_comparative_evaluation\analisis_error_dan_hybrid.py` — sudah dibuat sesuai Lampiran B (menghasilkan `01-daftar-error.md`, `02-penjelasan-hybrid.md`, `03-jumlah-tiket.md`, `04-contoh-tiket.md`, `error_per_tiket.csv`, `hybrid_per_tiket.csv`).
- **Paket Docker Server (`E:\Thesis\server_run_1000\` & `E:\Thesis\server_run_1000.zip`):**
  - Khusus `clario/gemini-3.7-flash` (`pipeline/run_gemini_1000.py`).
  - **Status saat ini di VPS (`~/dittyaa/server_run_1000`, container `thesis-gemini-1000`):** sedang menjalankan **full 1.000 tiket dari nol** (atas permintaan user) setelah patch `run_classical_ml.py:97` (`assert len(df_final) == len(df_test)`) dan `compare_results.py` (`/1000)`).

---

## 3. Langkah Selanjutnya (Di Percakapan Baru)

Setelah container `thesis-gemini-1000` di server menampilkan `SELURUH RUN 1.000 TIKET ... SELESAI`:

1. **Di server Linux**, bungkus hasil & bersihkan disk VPS (tadi disk `/` sudah **96.1%**):
   ```bash
   cd ~/dittyaa/server_run_1000 && tar -czf ~/dittyaa/hasil_1000.tar.gz pipeline/*/results logs/run_1000.log
   ```
   Download `hasil_1000.tar.gz` ke `E:\Thesis\hasil_1000.tar.gz`, lalu di server bersihkan:
   ```bash
   cd ~/dittyaa/server_run_1000 && docker compose down && docker system prune -af
   ```
2. **Di percakapan baru**, cukup arahkan agen ke file ini (`E:\Thesis\HANDOFF_README.md`) dan `E:\Thesis\hasil_1000.tar.gz` untuk mengerjakan:
   - Sinkronkan hasil 1.000 tiket ke `E:\Thesis\new_thesis\code\pipeline\*/results\` (dan perbaiki `assert len(df_final) == len(df_test)` di `new_thesis\code\pipeline\00_classical_ml_baseline\run_classical_ml.py`).
   - Verifikasi: 1.000 baris dengan ID identik di S1–S4, `model_used == clario/gemini-3.7-flash`, hitung jumlah `ErrorMessage` non-kosong.
   - Jalankan `analisis_error_dan_hybrid.py --gate conf_only --theta 0.85` (jika belum ada di `hasil_1000.tar.gz`).
   - Tulis laporan **`E:\Thesis\new_thesis\code\HASIL_RUN_1000.md`** berisi:
     - Akurasi & Macro-F1 S1–S4 dan Hybrid pada 1.000 tiket + perbandingan terpisah 500 lama (`v500`) vs 500 baru (`added_2026-12`).
     - Jumlah error S4 per jenis (`intrinsic` / `chaining` / `retrieval`) + 5 pasangan salah terbanyak.
     - Jumlah tiket Hybrid yang dieskalasi, diperbaiki, dan dirusak.
     - 3 contoh misrouting paling representatif dari `04-contoh-tiket.md` (nama orang, nomor kamar, nomor HP disamarkan).
     - Catatan masalah yang ditemui (mis. patch `assert == 500`, run penuh dari nol).
   - Zip folder `pipeline` (tanpa `.env`, `venv`, `.bak_v500`) untuk dikirim ke Claude, update Bab 3–5 jika diperlukan, dan repack `E:\Thesis\new_thesis.zip`.

---

## 4. Lokasi File Penting
- `E:\Thesis\new_thesis\code\` — ROOT proyek aktif (sudah di-extend ke 1.000 tiket)
- `E:\Thesis\new_thesis\manuscript\` — Bab 1–5 (saat ini sinkron dengan hasil dual-model 500 tiket)
- `E:\Thesis\backup_sebelum_1000.zip` — Backup ROOT sebelum perluasan ke 1.000 tiket
- `E:\Thesis\new_thesis.zip` — Arsip bersih bebas PII & `.env` (versi dual-model 500 tiket)
- `E:\Thesis\server_run_1000\` & `server_run_1000.zip` — Paket Docker server 1.000 tiket (boleh dihapus lokal setelah selesai)
- Python venv lokal: `E:\Thesis\legacy_thesis\code\venv\Scripts\python.exe`

