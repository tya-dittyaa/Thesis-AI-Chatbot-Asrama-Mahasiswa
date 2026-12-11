# BAB V KESIMPULAN DAN SARAN

## 5.1. Kesimpulan

Berdasarkan evaluasi empiris pada *Golden Benchmark* diperluas (**$N = 1.000$ tiket berimbang**, 200/departemen, *zero label leakage*, 0 galat API pada `clario/gemini-3.7-flash`) beserta validasi lintas keluarga model (`clario/deepseek-v4-flash`, $N=500$), dapat ditarik empat kesimpulan utama:

1. **Kinerja Unggul S4 MAS di Antara Arsitektur LLM & Kesetaraan Statistik dengan Supervised ML (RQ1):**
   * Pada $N=1.000$, **Skenario 4 (Modular Chained MAS)** meraih akurasi **75.00% (Macro-F1 74.84%)**—tertinggi di antara seluruh arsitektur LLM (mengungguli S2 `74.70%` dan S3 `73.90%`) serta **setara secara statistik** dengan *Classical Supervised ML* S1 (`75.60%`, Exact McNemar $p = 0.7277$) tanpa pelatihan ulang pada 28.664 tiket.
   * Pada domain naratif dan sosial, S4 mengungguli S1 secara tajam: recall *Student Support Office* naik **+15.5%** (`61.5%` $\rightarrow$ **`77.0%`**) dan *Marketing* naik **+7.5%** (`60.5%` $\rightarrow$ **`68.0%`**).
   * Injeksi RAG mentah pada S3 secara konsisten memicu *context cluttering* (`-0.80%` vs S2), sementara dekomposisi *Policy Distiller* pada S4 memulihkan akurasi sekaligus menekan *Retrieval Context Noise* hingga hanya **6.4% (16/250 galat)**.

2. **Keandalan *Native Function Calling*, Kalibrasi Keyakinan, & Kualitas Agen 3 (RQ2):**
   * Agen 2 mencapai **100.0% validitas skema *Native Function Calling* (1.000/1.000 tiket)** dan menghasilkan kalibrasi keyakinan paling tajam ($\Delta = +0.101$: benar `0.905` vs salah `0.804`).
   * Audit terstratifikasi Agen 2+3 ($N=50$, *Automated LLM-as-a-Judge*) menunjukkan ketepatan entitas **96.0%**, kewajaran urgensi **100.0%**, empati **4.78/5**, dan **100.0% bebas halusinasi** (lebih patuh SOP dibanding `deepseek-v4-flash` di `88.0%`).

3. **Trade-Off Efisiensi Komputasi pada *Hybrid Tiered Framework* (RQ3):**
   * Kalibrasi pada *dev set* terpisah (`dev_set.csv`, $N=100$) menunjukkan dua titik operasi operasional pada $N=1.000$: mode **Akurasi Maksimal (`conf < 0.98`, eskalasi 76.9%)** meraih **74.90%** (+2 tiket bersih di atas S2), sedangkan mode **Efisiensi Maksimal (`conf < 0.85`, eskalasi 13.3%)** mempertahankan **74.70%** sambil **memangkas latensi 73.8% (`24.45s` vs `93.40s`)** dan **menghemat token 45.4% (`3.105` vs `5.688`)** dibanding full MAS.

4. **Dominasi Ambiguitas Lintas Unit & Inkonsistensi Label Historis (Error Cascade):**
   * Sebanyak **84.4% (211/250)** galat S4 berasal dari *Intrinsic Borderline Domain Ambiguity* (terutama 93 tiket `FN ↔ MR` akibat batas *renewal* vs pembayaran dan inkonsistensi kategori portal historis), membuktikan perlunya skema *multi-label routing* di lingkungan produksi.

---

## 5.2. Saran dan Penelitian Lanjutan

1. **Skema *Multi-Label Routing* (`secondary_department`):** Mendukung tiket majemuk lintas departemen (khususnya `Finance ↔ Marketing` dan `Operations ↔ Student Support Office`) secara simultan.
2. **Validasi *Inter-Rater Reliability* (Cohen's Kappa) oleh 2 Penilai Manusia:** Melengkapi audit *Automated LLM-as-a-Judge* menggunakan lembar `agent3_entity_eval_sample_50.csv` saat pengajuan jurnal.
3. **Integrasi Produksi & Pengamanan *Prompt Injection*:** Menghubungkan kerangka Hybrid dengan Web API Binus Square disertai validasi enum *server-side* terhadap `MsFeedbackSubject` serta isolasi delimiter keluhan penghuni.
4. **Ablasi *Dense Embedding Retriever* vs *TF-IDF RAG*:** Menguji apakah retriever *dense multilingual* dapat menekan *context cluttering* S3 dan *chaining loss* S4 (9.2%) lebih jauh pada keluhan dwibahasa Indonesia–Inggris.
