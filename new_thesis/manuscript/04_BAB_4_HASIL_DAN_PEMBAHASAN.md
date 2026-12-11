# BAB IV HASIL DAN PEMBAHASAN

## 4.1. Rekapitulasi Hasil Eksperimen Utama 4 Skenario & Hybrid (Golden Benchmark N = 1.000)

Evaluasi utama dijalankan secara penuh pada *Golden Benchmark* diperluas (**$N = 1.000$ tiket berimbang**: masing-masing 200 tiket untuk departemen `ED`, `OP`, `FN`, `MR`, dan `SO`) dengan kondisi **zero label leakage** (field portal tidak pernah dikirim ke LLM), direktori taksonomi resmi 26 sub-kategori (`MsFeedbackSubject`), dan fondasi model utama **`clario/gemini-3.7-flash`** (**0 galat API**, **1.000/1.000 tiket selesai**, **100.0% validitas *Native Function Calling***). Untuk generalisasi lintas keluarga model, hasil pembanding **`clario/deepseek-v4-flash`** pada sub-benchmark $N=500$ disajikan pada Subbab 4.2.4.

### Tabel 4.1. Tabel Komparasi Utama 4 Skenario & Hybrid (`clario/gemini-3.7-flash`, Golden Benchmark N = 1.000)

| Metrik Evaluasi | S1: Classical ML (`TF-IDF+LR`, 28.664 *train*) | S2: Monolithic Single-Agent | S3: Single-Agent + RAG | S4: Modular Chained MAS (Proposed) | Hybrid (`conf < 0.85` / `conf < 0.98`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Akurasi Keseluruhan** | **75.60%** (756/1.000)<br>CI95: [73.0, 78.1] | 74.70% (747/1.000)<br>CI95: [71.9, 77.3] | 73.90% (739/1.000)<br>CI95: [71.2, 76.5] | **75.00%** (750/1.000)<br>CI95: [72.3, 77.6] | 74.70% / **74.90%** |
| **Macro-F1 Score** | **75.35%**<br>CI95: [72.69, 77.85] | 74.53%<br>CI95: [71.69, 77.08] | 73.77%<br>CI95: [70.98, 76.27] | **74.84%**<br>CI95: [72.02, 77.38] | 74.55% / **74.77%** |
| • Estate Dept (`ED`, 200) | 91.50% | **93.00%** | **93.00%** | 91.50% | 92.5% / 92.0% |
| • Operations (`OP`, 200) | **87.50%** | 73.00% | 72.50% | 74.50% | 73.5% / 74.0% |
| • Finance (`FN`, 200) | **77.00%** | 65.50% | 64.50% | 64.00% | 65.5% / 64.0% |
| • Marketing (`MR`, 200) | 60.50% | 66.50% | 65.00% | **68.00% (+7.5% vs S1)** | 67.0% / **68.0%** |
| • Student Support (`SO`, 200) | 61.50% | 75.50% | 74.50% | **77.00% (+15.5% vs S1)** | 75.0% / **77.0%** |
| **Validitas Skema / Tool** | N/A | **100.0%** | 99.9% | **100.0%** (1.000/1.000) | **100.0%** |
| **Rata-rata Latensi / Tiket** | **0.0015 s** | 12.664 s | 22.984 s | 93.403 s | **24.45 s (-73.8%)** / 84.96 s |
| **Rata-rata Token / Tiket** | **0 token** | 2.291,2 | 2.599,0 | 5.687,6 | **3.105 (-45.4%)** / 6.744 |
| **Kalibrasi Confidence ($\Delta$ Benar−Salah)** | 0.794 vs 0.607 (+0.187) | 0.934 vs 0.855 (+0.079) | 0.935 vs 0.846 (+0.089) | **0.905 vs 0.804 (+0.101)** | Eskalasi: **13.3%** / **76.9%** |

---

### Tabel 4.2. Rincian Precision, Recall, dan F1-Score per Departemen (`clario/gemini-3.7-flash`, N = 1.000)

| Departemen | S1 (Classical ML)<br>P / R / F1 (%) | S2 (Single-Agent)<br>P / R / F1 (%) | S3 (Single+RAG)<br>P / R / F1 (%) | S4 (Modular MAS)<br>P / R / F1 (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Estate Dept (`ED`)** | **82.81** / 91.50 / 86.94 | 81.94 / **93.00 / 87.12** | 81.58 / **93.00** / 86.92 | **82.81** / 91.50 / 86.94 |
| **Operations (`OP`)** | 64.10 / **87.50 / 74.00** | 68.54 / 73.00 / 70.70 | 68.08 / 72.50 / 70.22 | **70.95** / 74.50 / 72.68 |
| **Finance (`FN`)** | 71.30 / **77.00 / 74.04** | **74.86** / 65.50 / 69.87 | 71.67 / 64.50 / 67.89 | 73.14 / 64.00 / 68.27 |
| **Marketing (`MR`)** | **75.62** / 60.50 / 67.22 | 68.21 / 66.50 / **67.34** | 67.01 / 65.00 / 65.99 | 66.67 / **68.00** / 67.33 |
| **Student Support (`SO`)** | **94.62** / 61.50 / 74.55 | 79.89 / 75.50 / 77.63 | 81.42 / 74.50 / 77.81 | 81.05 / **77.00 / 78.97** |

---

### 4.1.1. Uji Signifikansi Statistik & Stabilitas Batch (`v500` vs `added_2026-12`)

1. **Exact Two-Sided McNemar's Test ($N = 1.000$):** Seluruh pasangan agregat menunjukkan kesetaraan statistik (`S1 vs S4`: $p = 0.7277$; `S1 vs S2`: $p = 0.5746$; `S2 vs S4`: $p = 0.8013$; `S3 vs S4`: $p = 0.1849$; `S2 vs S3`: $p = 0.3317$). Tanpa pelatihan ulang pada 28.664 tiket, **S4 MAS (75.00%) secara statistik tidak terbedakan dari *supervised ML* S1 (75.60%)**, sekaligus menjadi arsitektur LLM tertinggi di $N=1.000$.
2. **Stabilitas Lintas Batch (`v500` vs `added_2026-12`):** Performa sangat konsisten antara 500 tiket lama dan 500 tiket baru: S1 (`76.0%` vs `75.2%`), S2 (`74.8%` vs `74.6%`), S3 (`74.4%` vs `73.4%`), dan **S4 (`74.8%` vs `75.2%` — pada batch baru, Macro-F1 S4 `75.18%` melampaui Macro-F1 S1 `74.81%`)**.

---

## 4.2. Analisis Pembahasan Ilmiah (Discussion)

### 4.2.1. Keunggulan Semantik & Pemulihan *Context Cluttering* oleh S4 MAS
1. **Lompatan Domain Naratif & Sosial:** Saat benchmark diperluas ke 200 tiket per departemen, keunggulan pemahaman semantik S4 MAS terhadap Classical ML semakin tajam: recall *Student Support Office* (`SO`) melonjak **+15.5%** (`61.5%` $\rightarrow$ **`77.0%`**, F1 `78.97%`) dan *Marketing* (`MR`) naik **+7.5%** (`60.5%` $\rightarrow$ **`68.0%`**).
2. **Konfirmasi *Context Cluttering* Naive RAG (S3) dan Pemulihan oleh S4:** Injeksi langsung pasal Handbook pada S3 menurunkan akurasi dibandingkan S2 di kedua batch (`74.70%` $\rightarrow$ `73.90%`, `-0.80%`). Dekomposisi peran pada **S4 MAS** (Agen 1 *Policy Distiller* $\rightarrow$ Agen 2 *Native Function Calling*) konsisten **memulihkan akurasi ke `75.00%` (+1.10% di atas S3, +0.30% di atas S2)**.

### 4.2.2. Kemampuan Operasional S4: 100% Native Tool Calling, Kalibrasi, & Audit Agen 3
1. **Validitas *Native Function Calling* 100.0% (1.000/1.000):** Tidak ada satu pun galat skema parameter pada Agen 2 di seluruh 1.000 tiket.
2. **Kalibrasi Keyakinan Paling Tajam ($\Delta = +0.101$):** Rata-rata `ConfidenceScore` S4 pada prediksi benar mencapai **0.905** dan turun ke **0.804** pada prediksi salah ($\Delta = +0.101$), lebih tajam dibandingkan S2 ($\Delta = +0.079$) dan S3 ($\Delta = +0.089$).
3. **Audit Kualitas Ekstraksi Entitas & Draf Respon Agen 3 (Automated LLM-as-a-Judge, $N=50$):** Ketepatan ekstraksi entitas **96.0%**, kewajaran `UrgencyLevel` **100.0%**, skor empati **4.78 / 5.0**, dan bebas halusinasi (*No-Hallucination*) **100.0%**.

### 4.2.3. Kalibrasi *Dev Set* ($N=100$) & Trade-Off *Hybrid Tiered Framework*
Pada *dev set* terpisah (`dev_set.csv`, $N=100$, 20/departemen), S4 unggul **+4.0%** di atas S2 (`77.0%` vs `73.0%`), sehingga optimasi berbasis Macro-F1 memilih `conf_only` dengan $\theta = 0.98$ (eskalasi tinggi **76.9%** pada benchmark $N=1.000$, memperbaiki 32 tiket vs merusak 30 tiket, efek bersih **+2 tiket**, akurasi **74.90%**, latensi `84.96s`). Sebaliknya, pada titik operasi hemat biaya (**$\theta = 0.85$** dari kalibrasi dev 50), eskalasi turun drastis menjadi hanya **13.3% tiket**, mempertahankan akurasi **74.70%** sekaligus **memangkas latensi 73.8% (`93.40s` $\rightarrow$ `24.45s`)** dan **menghemat token 45.4% (`5.688` $\rightarrow$ `3.105` token/tiket)**.

### 4.2.4. Validasi Generalisasi Lintas Keluarga Model (`deepseek-v4-flash`, Sub-benchmark N = 500)
Sebagai kontrol generalisasi lintas keluarga model, arsitektur yang sama juga diuji penuh pada **`clario/deepseek-v4-flash`** ($N=500$, 0 error, 100.0% *Native Function Calling*): S2 `74.00%`, S3 `74.60%`, S4 `73.00%` (`SO` `76.0%`, kalibrasi $\Delta = +0.105$, latensi S4 `64.55s`), Hybrid *dev-locked* (`conf < 0.70`) `74.20%` (-84.6% latensi, -63.1% token), dan audit Agen 3 ($N=50$) Entity `94.0%`, Empati `4.82/5`, *No-Hallucination* `88.0%`. Perbandingan ini menegaskan bahwa `gemini-3.7-flash` lebih unggul dalam kepatuhan *no-hallucination* (100% vs 88%) dan stabilitas *chaining* S4 (`75.0%` vs `73.0%`).

---

## 4.3. Analisis Propagasi Kesalahan (*Error Cascade Analysis*) pada Skenario 4 (N = 1.000)

Dari 1.000 tiket uji pada Skenario 4, terdapat **250 tiket (25.0%)** yang berbeda dari label historis tunggal database (144 di antaranya juga salah di S1, dan 133 salah di keempat skenario):

| Sumber Galat Skenario 4 (MAS, N = 1.000) | Jumlah Tiket | % dari Total Galat |
| :--- | :---: | :---: |
| **1. Intrinsic Borderline Domain Ambiguity** (S2, S3, S4 sama-sama salah) | **211 tiket** | **84.4%** |
| **2. Agent Chaining / Summarization Loss** (S3 benar, S4 salah) | 23 tiket | 9.2% |
| **3. Retrieval Context Noise** (S2 benar, S3 & S4 salah) | **16 tiket** | **6.4%** |

**Pasangan Konfusi Tertinggi:** `FN → MR` (**56**), `MR → FN` (**37**), `OP → SO` (**27**), `SO → OP` (**24**), `MR → OP` (**22**), `SO → ED` (**16**).

Pemeriksaan kualitatif terhadap contoh misrouting (`04-contoh-tiket.md`) mengungkap bahwa mayoritas galat `intrinsic` (khususnya 93 tiket `FN ↔ MR`) bukan merupakan kesalahan penalaran LLM, melainkan **inkonsistensi historis kategori portal**—misalnya keluhan perpanjangan kontrak (*Renewal*) yang secara SOP merupakan ranah `MR` tercatat berlabel `FN` karena masuk lewat menu `Room Payment and Due Date`, dan sebaliknya pertanyaan jatuh tempo pembayaran tercatat `MR` karena masuk lewat menu `Renewal`. Temuan ini memvalidasi bahwa batas atas akurasi label tunggal (~75%) mencerminkan ambiguitas operasional dunia nyata dan kebutuhan skema *multi-label routing*.
