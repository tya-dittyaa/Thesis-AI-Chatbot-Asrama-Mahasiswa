# BAB IV HASIL DAN PEMBAHASAN

## 4.1. Rekapitulasi Hasil Eksperimen Multi-Model 4 Skenario & Kerangka Hibrida (Golden Benchmark N=500)

Evaluasi komparatif dijalankan secara penuh pada *Golden Benchmark* ($N = 500$ tiket berimbang: masing-masing 100 tiket untuk departemen `ED`, `OP`, `FN`, `MR`, dan `SO`) dengan kondisi **zero label leakage** (field portal `InitialDepartmentName` dan `SubjectCategory` tidak pernah dikirim ke LLM) serta direktori taksonomi resmi 26 sub-kategori (`MsFeedbackSubject`) yang identik.

Untuk membuktikan generalisasi lintas keluarga model, seluruh skenario LLM (S2, S3, S4), kalibrasi *dev set* terpisah ($N=50$ dari `train_pool.csv`), serta audit Agen 3 ($N=50$) dijalankan secara penuh dengan **0 galat API (500/500 tiket selesai, 100.0% validitas skema JSON dan Native Function Calling)** pada dua keluarga model berbeda: **`gemini-3.7-flash`** (utama) dan **`deepseek-v4-flash`** (model *reasoning* pembanding lintas keluarga).

### Tabel 4.1. Tabel Komparasi Utama 4 Skenario & Hybrid *Dev-Locked* (`gemini-3.7-flash` & `deepseek-v4-flash`, N=500)

| Metrik Evaluasi | S1: Classical ML (`TF-IDF+LR`) | `gemini-3.7-flash`<br>S2 / S3 / **S4 (MAS)** | `deepseek-v4-flash`<br>S2 / S3 / **S4 (MAS)** | Hybrid *Dev-Locked* (`conf < θ`)<br>**Gemini ($\theta=0.85$)** / **DeepSeek ($\theta=0.70$)** |
| :--- | :---: | :---: | :---: | :---: |
| **Akurasi Keseluruhan** | **76.00%** (380/500)<br>CI95: [72.4, 79.8] | 75.00% / 74.20% / **75.00%**<br>S4 CI95: [71.4, 78.8] | 74.00% / **74.60%** / 73.00%<br>S4 CI95: [69.2, 76.8] | **75.00%** / **74.20%** |
| **Macro-F1 Score** | **75.90%**<br>CI95: [72.19, 79.63] | 74.84% / 74.00% / **74.76%** | 73.75% / **74.35%** / 72.67% | **74.81%** / **73.95%** |
| • Estate Dept (`ED`) | 91.00% | 92.0 / 91.0 / **93.0%** | **95.0** / 93.0 / 93.0% | 92.0% / **95.0%** |
| • Operations (`OP`) | **86.00%** | 84.0 / 83.0 / 80.0% | 71.0 / 79.0 / 72.0% | 84.0% / 72.0% |
| • Finance (`FN`) | **72.00%** | 59.0 / 58.0 / 59.0% | **65.0** / 63.0 / 58.0% | 59.0% / **65.0%** |
| • Marketing (`MR`) | 63.00% | **70.0** / 69.0 / **70.0%** | 68.0 / 66.0 / 66.0% | **70.0%** / 68.0% |
| • Student Support (`SO`) | 68.00% | 70.0 / 70.0 / **73.0%** | 71.0 / 72.0 / **76.0%** | 70.0% / 71.0% |
| **Validitas Skema / Tool** | N/A | 100.0 / 100.0 / **100.0%** | 100.0 / 100.0 / **100.0%** | **100.0%** / **100.0%** |
| **Rata-rata Latensi / Tiket** | **0.0015 s** | 12.11 / 8.59 / 26.73 s | 8.54 / 15.04 / 64.55 s | **13.36 s (-50.0%)** / **9.94 s (-84.6%)** |
| **Rata-rata Token / Tiket** | **0 token** | 1.711 / 2.025 / 4.763 | 1.957 / 2.277 / 5.838 | **2.000 (-58.0%)** / **2.155 (-63.1%)** |
| **Kalibrasi Confidence ($\Delta$ Benar−Salah)** | 0.796 vs 0.602 (+0.194) | +0.048 / +0.054 / **+0.084**<br>(S4: 0.908 vs 0.824) | +0.089 / +0.078 / **+0.105**<br>(S4: 0.903 vs 0.798) | Eskalasi: **6.0%** / **3.4%** |

---

### Tabel 4.2. Rincian Precision, Recall, dan F1-Score per Departemen (S1 vs `gemini-3.7-flash` & `deepseek-v4-flash`)

| Departemen | S1 (Classical ML)<br>P / R / F1 (%) | `gemini-3.7-flash` S2<br>P / R / F1 (%) | `gemini-3.7-flash` S4 (MAS)<br>P / R / F1 (%) | `deepseek-v4-flash` S2<br>P / R / F1 (%) | `deepseek-v4-flash` S4 (MAS)<br>P / R / F1 (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Estate Dept (`ED`)** | 79.82 / 91.00 / 85.05 | 77.31 / 92.00 / 84.02 | 76.86 / 93.00 / 84.16 | 76.00 / **95.00** / 84.44 | 78.15 / 93.00 / **84.93** |
| **Operations (`OP`)** | 63.70 / **86.00** / 73.19 | 68.85 / 84.00 / **75.68** | **70.18** / 80.00 / 74.77 | 67.62 / 71.00 / 69.27 | 69.23 / 72.00 / 70.59 |
| **Finance (`FN`)** | 77.42 / **72.00 / 74.61** | 81.94 / 59.00 / 68.60 | 80.82 / 59.00 / 68.21 | **82.28** / 65.00 / 72.63 | 77.33 / 58.00 / 66.29 |
| **Marketing (`MR`)** | **75.00** / 63.00 / **68.48** | 63.06 / **70.00** / 66.35 | 64.81 / **70.00** / 67.31 | 67.33 / 68.00 / 67.66 | 62.86 / 66.00 / 64.39 |
| **Student Support (`SO`)** | 91.89 / 68.00 / 78.16 | **92.11** / 70.00 / **79.55** | 86.90 / 73.00 / 79.35 | 78.89 / 71.00 / 74.74 | 78.35 / **76.00** / 77.16 |

---

### 4.1.1. Uji Signifikansi Statistik (Exact McNemar's Test & 95% Bootstrap CI)

Pengujian **Exact Two-Sided McNemar's Test** secara berpasangan per tiket ($N=500$) dan estimasi **95% Percentile Bootstrap CI ($B=2.000$)** mengungkap temuan konsisten di kedua keluarga model:

* **Kesetaraan Statistik Zero-Shot LLM & MAS terhadap *Supervised ML* (S1):** Seluruh perbandingan agregat antar-skenario pada kedua model menunjukkan perbedaan yang **tidak signifikan secara statistik** ($\alpha = 0.05$):
  * `gemini-3.7-flash`: `S1 vs S2` ($p=0.6785$), `S1 vs S4` ($p=0.6817$), `S2 vs S3` ($p=0.4807$), `S2 vs S4` ($p=1.0000$), `S3 vs S4` ($p=0.5847$).
  * `deepseek-v4-flash`: `S1 vs S2` ($p=0.3682$), `S1 vs S3` ($p=0.5250$), `S1 vs S4` ($p=0.1633$), `S2 vs S3` ($p=0.7201$), `S2 vs S4` ($p=0.5114$), `S3 vs S4` ($p=0.2430$).
* **Implikasi Ilmiah:** Tanpa proses pelatihan ulang pada 29.164 tiket historis, pendekatan zero-shot LLM dan Modular MAS mencapai akurasi agregat yang *statistically comparable* dengan *supervised ML*, sembari membuka kapabilitas operasional yang tidak dimiliki model klasik (ekstraksi entitas, *native function calling*, kalibrasi keyakinan, dan penyusunan draf balasan).

---

## 4.2. Analisis Pembahasan Ilmiah (Discussion)

### 4.2.1. Dinamika Lintas Keluarga Model: `gemini-3.7-flash` vs `deepseek-v4-flash`
Evaluasi dua keluarga model berbeda mengungkap kontras arsitektural yang berharga:
1. **Sensitivitas terhadap *Naive RAG* (S3) Bersifat *Model-Dependent*:**
   * Pada **`gemini-3.7-flash`**, injeksi pasal Handbook mentah (S3) menurunkan akurasi (`75.00%` $\rightarrow$ `74.20%`) akibat *context cluttering*, dan dekomposisi *Policy Distiller* pada **S4 MAS memulihkan akurasi kembali ke `75.00%`** (`S2 vs S4`: $p=1.0000$) dengan 100% *Native Tool Calling*.
   * Sebaliknya, pada **`deepseek-v4-flash`** (model berorientasi *reasoning*), injeksi RAG pada S3 justru sedikit menaikkan akurasi (`74.00%` $\rightarrow$ `74.60%`, khususnya `OP` naik dari `71%` ke `79%`), namun *chaining* 3 agen pada S4 menimbulkan *summarization loss* lebih besar (**16.3%** vs **10.4%** pada Gemini) sehingga akurasi S4 berada di `73.00%`—meski tetap menghasilkan recall tertinggi pada domain sosial (`SO` **76.0%**).
2. **Biaya Komputasi *Reasoning* pada Arsitektur Berantai:**
   * Karena `deepseek-v4-flash` menghasilkan token *internal reasoning* di setiap agen, eksekusi 3 agen berantai pada S4 membengkak hingga **64.55 detik/tiket** dan **5.838,4 token/tiket** (**2,4× lebih lambat** dibanding S4 `gemini-3.7-flash` di `26.73 detik/tiket`). Temuan ini memperkuat urgensi arsitektur *Hybrid Tiered* terutama saat memakai model *reasoning*.

---

### 4.2.2. Kemampuan Operasional S4: 100% Native Tool Calling, Kalibrasi Keyakinan, & Audit Agen 3

| Metrik Operasional Skenario 4 (MAS) | `gemini-3.7-flash` | `deepseek-v4-flash` |
| :--- | :---: | :---: |
| **Validitas Skema *Native Function Calling* ($N=500$)** | **100.0%** (500/500) | **100.0%** (500/500) |
| **Kalibrasi Confidence (Benar vs Salah)** | **0.908 vs 0.824 ($\Delta = +0.084$)** | **0.903 vs 0.798 ($\Delta = +0.105$)** |
| **Audit Agen 2+3 ($N=50$): Ketepatan Ekstraksi Entitas** | **98.0%** | 94.0% |
| **Audit Agen 2+3 ($N=50$): Kewajaran `UrgencyLevel`** | **100.0%** | **100.0%** |
| **Audit Agen 3 ($N=50$): Skor Empati Draf Respon (1–5)** | 4.70 / 5.0 | **4.82 / 5.0** |
| **Audit Agen 3 ($N=50$): Bebas Halusinasi (*No-Hallucination*)** | **100.0%** | 88.0% |

1. **Validitas *Native Function Calling* Sempurna (100.0%):** Pada kedua model, Agen 2 memanggil `route_and_classify_complaint` secara valid pada seluruh 500 tiket tanpa satu pun galat skema.
2. **Ketajaman Kalibrasi Keyakinan Konsisten Tertinggi di S4:** Baik pada `gemini-3.7-flash` ($\Delta = +0.084$ vs S2 $+0.048$) maupun `deepseek-v4-flash` ($\Delta = +0.105$ vs S2 $+0.089$), S4 menghasilkan pemisahan skor keyakinan paling tajam antara prediksi benar dan salah, menjadikannya sinyal *Human-in-the-Loop* yang paling andal.
3. **Trade-off *Groundedness* vs *Warmth* pada Agen 3 (Automated LLM-as-a-Judge, $N=50$):** `gemini-3.7-flash` menunjukkan disiplin kepatuhan SOP paling ketat (**100.0% bebas halusinasi**, **98.0% ketepatan entitas**), sementara `deepseek-v4-flash` menyusun balasan lebih hangat (**4.82/5**) namun menyisipkan detail prosedural di luar keluhan pada 12% sampel (*no-hallucination* **88.0%**). *(Lembar sampel terstratifikasi $N=50$ juga tersedia di `agent3_entity_eval_sample_50.csv` untuk verifikasi Cohen's Kappa oleh 2 penilai manusia.)*

---

### 4.2.3. Kalibrasi *Dev-Set* Terpisah & Efisiensi *Hybrid Tiered Framework* (S2 + S4)

Untuk menghindari bias *test-set tuning*, pemilihan mode gerbang dan ambang batas $\theta$ dilakukan secara ketat pada ***dev set* terpisah ($N=50$ tiket berimbang dari `train_pool.csv`, `seed=123`)**. Pada kedua model, kalibrasi *dev set* secara independen memilih gerbang murni berbasis keyakinan (**`gate_mode = conf_only`**) dengan ambang batas yang sesuai karakteristik kalibrasi tiap model: $\theta = 0.85$ untuk `gemini-3.7-flash` dan $\theta = 0.70$ untuk `deepseek-v4-flash`.

Ketika konfigurasi terkunci tersebut dievaluasi pada *Golden Benchmark* ($N=500$):
* **`gemini-3.7-flash` Hybrid (`conf < 0.85`):** Mengelevasi hanya **6.0% tiket** ke S4, mempertahankan akurasi **75.00% (Macro-F1 74.81%)**—identik dengan full S4—sekaligus **memangkas latensi 50.0% (`26.73s` $\rightarrow$ `13.36s`)** dan **menghemat token 58.0% (`4.763` $\rightarrow$ `2.000` token/tiket)**.
* **`deepseek-v4-flash` Hybrid (`conf < 0.70`):** Mengelevasi hanya **3.4% tiket** ke S4, mencapai akurasi **74.20% (Macro-F1 73.95%)**—**melampaui baik S2 (`74.00%`) maupun full S4 (`73.00%`)**—sekaligus **memangkas latensi 84.6% (`64.55s` $\rightarrow$ `9.94s`)** dan **menghemat token 63.1% (`5.838` $\rightarrow$ `2.155` token/tiket)**.

---

## 4.3. Analisis Propagasi Kesalahan (*Error Cascade Analysis*) pada Skenario 4

Dekomposisi taksonomi kesalahan Skenario 4 pada kedua model menunjukkan pola struktural yang sangat konsisten:

| Sumber Galat Skenario 4 (MAS) | `gemini-3.7-flash` ($N_{\text{galat}} = 125$) | `deepseek-v4-flash` ($N_{\text{galat}} = 135$) |
| :--- | :---: | :---: |
| **1. Intrinsic Borderline Domain Ambiguity** | **105 tiket (84.0%)** | **105 tiket (77.8%)** |
| **2. Agent Chaining / Summarization Loss** | 13 tiket (10.4%) | 22 tiket (16.3%) |
| **3. Retrieval Context Noise (Agen 1 RAG)** | **7 tiket (5.6%)** | **8 tiket (5.9%)** |
| **Pasangan Konfusi Tertinggi** | `FN -> MR` (32), `MR -> OP` (15), `SO -> ED` (13), `MR -> FN` (12) | `FN -> MR` (32), `MR -> FN` (15), `OP -> SO` (15), `MR -> OP` (14) |

1. **Dominasi Ambiguitas Lintas Unit (77.8%–84.0%):** Lebih dari tiga perempat galat di kedua model berasal dari keluhan majemuk (*compound complaints*) yang beririsan wewenang—khususnya pasangan `Finance <-> Marketing` (kasus *renewal* & *security deposit*, identik di kedua model dengan 32 tiket `FN -> MR`).
2. **Efektivitas Filter RAG ($\tau \ge 0.08$):** *Retrieval Context Noise* berhasil ditekan konsisten di bawah 6% pada kedua model (**5.6%** pada Gemini dan **5.9%** pada DeepSeek).
3. **Validasi Kebutuhan *Multi-Label Routing*:** Identiknya pasangan konfusi utama (`FN -> MR` = 32 tiket di kedua keluarga LLM) membuktikan bahwa plafon akurasi label tunggal (~74%–76%) mencerminkan kompleksitas multi-departemen di dunia nyata yang idealnya ditangani dengan skema *primary + secondary department routing*.
