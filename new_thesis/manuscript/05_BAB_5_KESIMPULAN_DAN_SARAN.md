# BAB V KESIMPULAN DAN SARAN

## 5.1. Kesimpulan

Berdasarkan evaluasi komparatif lintas keluarga model (**`gemini-3.7-flash`** dan **`deepseek-v4-flash`**) terhadap 4 skenario arsitektur triase keluhan pada *Golden Benchmark* ($N = 500$ tiket berimbang, *zero label leakage*, 0 galat API), dapat ditarik empat kesimpulan ilmiah utama:

1. **Kesetaraan Statistik Zero-Shot LLM/MAS & Dinamika RAG Lintas Model (RQ1):**
   * Secara statistik (*Exact McNemar's test*, $p \ge 0.1633$ di seluruh pasangan agregat pada kedua model), pendekatan zero-shot LLM dan Modular MAS mencapai akurasi keseluruhan yang **setara** dengan *Classical Supervised ML* (`76.00%`) tanpa pelatihan ulang pada 29.164 tiket historis, sambil meningkatkan recall domain sosial/naratif (`SO` naik dari 68.0% pada S1 ke **73.0%** pada S4 Gemini dan **76.0%** pada S4 DeepSeek).
   * Dampak injeksi RAG mentah (S3) bersifat *model-dependent*: pada `gemini-3.7-flash`, S3 memicu *context cluttering* (`75.00%` $\rightarrow$ `74.20%`) yang berhasil dipulihkan oleh *Policy Distiller* S4 (`75.00%`); sedangkan pada model *reasoning* `deepseek-v4-flash`, S3 mampu menyerap konteks RAG (`74.00%` $\rightarrow$ `74.60%`), namun S4 menanggung *chaining loss* lebih tinggi (`16.3%` vs `10.4%`) serta penalti latensi 2,4× (`64.55s` vs `26.73s`). Ambang batas RAG $\tau \ge 0.08$ konsisten menekan *Retrieval Context Noise* di bawah 6% pada kedua model (**5.6%** dan **5.9%**).

2. **Keandalan *Native Function Calling*, Kalibrasi Keyakinan, & Kualitas Respon Agen 3 (RQ2):**
   * Implementasi *Native Function Calling* (`route_and_classify_complaint`) pada Agen 2 mencapai **100.0% validitas skema (500/500 tiket)** pada kedua model.
   * Skenario 4 konsisten menghasilkan **kalibrasi skor keyakinan paling tajam** ($\Delta = +0.084$ pada Gemini dan $\Delta = +0.105$ pada DeepSeek), menyediakan sinyal *Human-in-the-Loop* yang paling andal.
   * Pada audit terstratifikasi Agen 2+3 ($N=50$, *Automated LLM-as-a-Judge*), **`gemini-3.7-flash`** unggul dalam kepatuhan SOP (**100.0% bebas halusinasi**, **98.0% ketepatan entitas**, **100.0% kewajaran urgensi**, empati **4.70/5**), sedangkan **`deepseek-v4-flash`** lebih hangat dalam nada balasan (**4.82/5**, entitas **94.0%**, urgensi **100.0%**) namun mencatat 12% halusinasi detail prosedural (*no-hallucination* **88.0%**).

3. **Efisiensi Komputasi melalui *Dev-Locked Hybrid Tiered Framework* (RQ3):**
   * Kalibrasi pada *dev set* terpisah ($N=50$ dari `train_pool.csv`, bebas *test-set tuning*) secara independen memilih gerbang **`conf_only`** pada kedua model ($\theta = 0.85$ untuk Gemini; $\theta = 0.70$ untuk DeepSeek).
   * Pada *Golden Benchmark* ($N=500$), kerangka hibrida ini hanya mengelevasi **3.4%–6.0% tiket** ke MAS: mempertahankan **75.00% akurasi** (Macro-F1 **74.81%**) dengan penghematan **50.0% latensi & 58.0% token** pada `gemini-3.7-flash`, serta mencapai **74.20% akurasi** (melampaui S2 maupun full S4) dengan penghematan **84.6% latensi (`9.94s`) & 63.1% token (`2.155`)** pada `deepseek-v4-flash`.

4. **Batas Alami Klasifikasi Label Tunggal (Error Cascade):**
   * Sebanyak **77.8%–84.0%** galat S4 di kedua keluarga model bersumber dari *Intrinsic Borderline Domain Ambiguity* pada keluhan majemuk lintas unit (identik dengan 32 tiket `FN -> MR` di kedua model), yang menegaskan perlunya skema *multi-label routing* di lingkungan produksi.

---

## 5.2. Saran dan Penelitian Lanjutan

1. **Dukungan Skema *Multi-Label Routing* untuk Tiket Majemuk (*Multi-Intent*):**
   Mengembangkan skema *Function Calling* dengan parameter opsional `secondary_department` agar tiket lintas unit (mis. `Finance <-> Marketing`) dapat terdistribusi secara simultan tanpa kehilangan konteks.
2. **Validasi Manusia *Inter-Rater Reliability* (Cohen's Kappa) pada Sampel Agen 3:**
   Melengkapi hasil *Automated LLM-as-a-Judge* dengan penilaian 2 annotator manusia pada lembar terstratifikasi `agent3_entity_eval_sample_50.csv` untuk mengukur *Cohen's Kappa* secara formal saat publikasi jurnal.
3. **Integrasi Produksi & Pengamanan *Prompt Injection* pada Web API:**
   Menghubungkan arsitektur *Hybrid Tiered Framework* (`gemini-3.7-flash` + gerbang `conf < 0.85`) dengan backend Web API Binus Square disertai validasi enum *server-side* terhadap `MsFeedbackSubject` serta isolasi delimiter keluhan penghuni guna mencegah *prompt injection*.
4. **Ablasi *Dense Embedding Retriever* vs *TF-IDF RAG*:**
   Membandingkan retriever berbasis *dense multilingual embedding* terhadap *TF-IDF* pada S3 dan S4 untuk menguji dampaknya terhadap *context cluttering* dan recall regulasi dwibahasa (Indonesia–Inggris).
