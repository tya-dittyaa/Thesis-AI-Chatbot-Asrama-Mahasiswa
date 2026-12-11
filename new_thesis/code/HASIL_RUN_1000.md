# HASIL RUN BENCHMARK 1.000 TIKET (`clario/gemini-3.7-flash`)

**Tanggal eksekusi:** 11 Desember 2026  
**Model:** `clario/gemini-3.7-flash` (ClarioHub Gateway, full run 0 → 1.000 tiket)  
**Verifikasi Integritas:**
- `S1`, `S2`, `S3`, `S4`: masing-masing tepat **1.000 baris** dengan `FeedbackHeaderID` identik (`same_ids = True`).
- `model_used` pada summary S2, S3, S4: **`clario/gemini-3.7-flash`**.
- Jumlah baris dengan `ErrorMessage` tidak kosong: **0** di S2, **0** di S3, **0** di S4 (Validitas JSON S2 `100.0%`, S3 `99.9%`, *Native Function Calling* S4 **`100.0%`**).

---

## 1. Akurasi & Macro-F1: Keseluruhan (N = 1.000) vs 500 Lama (`v500`) vs 500 Baru (`added_2026-12`)

| Skenario | N = 1.000 (Semua)<br>Acc / Macro-F1 | 500 Lama (`v500`)<br>Acc / Macro-F1 | 500 Baru (`added_2026-12`)<br>Acc / Macro-F1 | Acuan Des 500<br>Acc |
| :--- | :---: | :---: | :---: | :---: |
| **S1 (Classical ML: TF-IDF + LR)** | **75.60%** / **75.35%** | 76.00% / 75.87% | 75.20% / 74.81% | 76.0% |
| **S2 (Single-Agent Zero-Shot)** | 74.70% / 74.53% | 74.80% / 74.61% | 74.60% / 74.54% | 75.0% |
| **S3 (Single-Agent + RAG)** | 73.90% / 73.77% | 74.40% / 74.20% | 73.40% / 73.39% | 74.2% |
| **S4 (Modular Chained MAS)** | **75.00%** / **74.84%** | 74.80% / 74.58% | **75.20%** / **75.18%** | 75.0% |
| **Hybrid (`conf_only`, $\theta=0.98$, dev 100)** | 74.90% / 74.77% | 74.80% / 74.58% | 75.00% / 75.04% | 75.0% ($\theta=0.85$) |

**Catatan Stabilitas:**
- Selisih performa antara 500 lama (`v500`) dan 500 baru (`added_2026-12`) sangat tipis ($\le 1.0\%$), membuktikan benchmark baru representatif.
- Pada batch 500 baru, **S4 MAS (`75.20%` Acc, `75.18%` Macro-F1)** menyamai akurasi S1 (`75.20%`) dan **melampaui Macro-F1 S1 (`74.81%`)**.
- **Exact McNemar ($N=1.000$):** `S1 vs S4` $p = 0.7277$, `S2 vs S4` $p = 0.8013$, `S3 vs S4` $p = 0.1849$ (seluruh perbedaan agregat tidak signifikan; S4 setara statistik dengan S1 tanpa pelatihan ulang).

---

## 2. Error S4 (MAS) per Jenis & 5 Pasangan Salah Terbanyak (Total = 250 / 1.000)

| Jenis Error S4 | Jumlah | % dari Galat | Perbandingan Acuan 500 |
| :--- | :---: | :---: | :---: |
| **`intrinsic`** (S2, S3, S4 sama-sama salah — ambigu/borderline) | **211** | **84.4%** | 84.0% (105/125) |
| **`chaining`** (S3 benar, S4 salah — hilang saat estafet Agen 1 → Agen 2) | **23** | **9.2%** | 10.4% (13/125) |
| **`retrieval`** (S2 benar, S3 & S4 salah — konteks handbook mengecoh) | **16** | **6.4%** | 5.6% (7/125) |

*Dari 250 galat S4, 144 juga salah di S1 dan 133 salah di keempat skenario.*

**5 Pasangan Salah Terbanyak pada S4 ($N = 1.000$):**
1. **`FN → MR`**: **56 tiket**
2. **`MR → FN`**: **37 tiket**
3. **`OP → SO`**: **27 tiket**
4. **`SO → OP`**: **24 tiket**
5. **`MR → OP`**: **22 tiket**
*(Urutan ke-6: `SO → ED` sebanyak 16 tiket.)*

---

## 3. Jejak Hybrid (`dev_set.csv` N=100 vs Acuan $\theta=0.85$)

Kalibrasi pada `dev_set.csv` ($N=100$, 20/dept, terpisah dari benchmark 1.000) memilih **`conf_only`, $\theta = 0.98$** (karena di dev set 100 tiket, S4 unggul +4.0% atas S2: `77.0%` vs `73.0%`). Berikut perbandingan kedua titik operasi pada benchmark $N=1.000$:

| Konfigurasi Hybrid | Eskalasi | Diperbaiki | Dirusak | Efek Bersih | Akurasi | Avg Latensi | Avg Token |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`conf_only`, $\theta = 0.98$ (hasil `dev_set.csv` 100)** | **769 (76.9%)** | **32** | **30** | **+2 tiket** | **74.90%** | 84.96 s | 6.744 |
| **`conf_only`, $\theta = 0.85$ (acuan bimbingan dev 50)** | **133 (13.3%)** | — | — | **+0 tiket** | **74.70%** | **24.45 s (-73.8% vs S4)** | **3.105 (-45.4% vs S4)** |

*(Pada $\theta = 0.98$: dari 769 tiket dieskalasi, 504 dua-duanya benar, 203 dua-duanya salah, 32 diperbaiki S4, 30 dirusak S4. Dari 231 tidak dieskalasi, 213 benar dan 18 salah.)*

**Audit Agen 3 ($N=50$, Automated LLM-as-a-Judge):** Entity **96.0%**, Urgensi **100.0%**, Empati **4.78 / 5.0**, *No-Hallucination* **100.0%**.

---

## 4. Tiga Contoh Misrouting Paling Representatif (Disamarkan)

1. **`FN → MR` (ID `70969229`, kategori portal: `Room Payment and Due Date`, jenis: `intrinsic`)**
   > *"Selamat Pagi Pak dan Ibu. saya ingin hendak memperpanjang kontrak tempat tinggal saya di room [KAMAR_ANONIM] menjadi 4 bulan"*
   - **Tebakan:** S1 `MR`, S2 `MR`, S3 `MR`, S4 `MR` (conf `0.97`) | **Label historis:** `FN`
   - **Alasan Agen 2:** Permintaan utama adalah prosedur perpanjangan kontrak sewa kamar (*Renewal* — ranah Marketing/`MR`), tanpa indikasi tagihan/pembayaran. Misrouting ini mencerminkan inkonsistensi kategori portal historis, bukan kesalahan penalaran LLM.

2. **`MR → FN` (ID `C093E5D1`, kategori portal: `Renewal`, jenis: `intrinsic`)**
   > *"Selamat malam. Saya ingin bertanya mengenai pembayaran. Pembayaran untuk term selanjutnya jatuh tempo kapan ya? Saya bayar yang per 4 bulan. Terimakasih."*
   - **Tebakan:** S1 `FN`, S2 `FN`, S3 `FN`, S4 `FN` (conf `0.97`) | **Label historis:** `MR`
   - **Alasan Agen 2:** Penghuni menanyakan jadwal jatuh tempo pembayaran sewa kamar (*Room Payment and Due Date* — ranah Finance/`FN`). Keempat skenario sepakat `FN`, sementara label historis tercatat `MR` karena tiket masuk lewat menu `Renewal`.

3. **`OP → SO` (ID `BF9C6DB1`, kategori portal: `Others`, jenis: `intrinsic`)**
   > *"Izin pulang diatas jam 10 malam, karena saya sedang mendatangi seminar offline dan selesai sampai malam"*
   - **Tebakan:** S1 `OP`, S2 `SO`, S3 `SO`, S4 `SO` (conf `0.95`) | **Label historis:** `OP`
   - **Alasan Agen 2:** Permintaan izin pelanggaran jam malam (*curfew*) terkait tata tertib asrama sehingga diarahkan ke `SO`, namun secara operasional harian izin pulang malam juga kerap ditangani resepsionis/Front Office (`OP`).

---

## 5. Masalah yang Ditemui & Penanganannya

1. **`AssertionError == 500` di `run_classical_ml.py:97`:** Assert lama masih mematok `len(df_final) == 500`. Sudah diperbaiki menjadi `assert len(df_final) == len(df_test)` (serta label `/500)` di `compare_results.py` diganti dinamis `/{total_tickets})`).
2. **Run penuh 0 → 1.000 & perluasan dev set ke 100 tiket:** Atas permintaan peneliti, seluruh 1.000 tiket dijalankan penuh dari nol pada `clario/gemini-3.7-flash` (bukan resume parsial 500 lama) dan dev set dinaikkan menjadi `dev_set.csv` (100 tiket, 20/dept). Karena di dev set 100 tiket S4 unggul +4% atas S2, gate otomatis memilih $\theta=0.98$ (eskalasi tinggi 76.9%); untuk perbandingan efisiensi operasional, metrik pada ambang acuan $\theta=0.85$ (eskalasi 13.3%, hemat latensi 73.8%) juga dicantumkan berdampingan di atas.
3. **Output lengkap analisis error:** Tersimpan di `pipeline/07_comparative_evaluation/results/analisis_error/` (`01-daftar-error.md`, `02-penjelasan-hybrid.md`, `03-jumlah-tiket.md`, `04-contoh-tiket.md`, `error_per_tiket.csv`, `hybrid_per_tiket.csv`).

