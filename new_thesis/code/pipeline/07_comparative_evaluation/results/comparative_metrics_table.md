# Tabel Komparasi Hasil Eksperimen 4 Skenario (Golden Benchmark N=500)

| Metrik Evaluasi                        | Skenario 1 (Classical ML)   | Skenario 2 (Single-Agent)   | Skenario 3 (Single+RAG)   | Skenario 4 (Chained MAS)   |
|:---------------------------------------|:----------------------------|:----------------------------|:--------------------------|:---------------------------|
| Total Tiket Evaluasi (N)               | 1000                        | 1000                        | 1000                      | 1000                       |
| Akurasi Keseluruhan (%)                | 75.6% (756/1000)            | 74.7% (747/1000)            | 73.9% (739/1000)          | 75.0% (750/1000)           |
| Macro-Precision (%)                    | 77.69%                      | 74.69%                      | 73.95%                    | 74.92%                     |
| Macro-Recall (%)                       | 75.6%                       | 74.7%                       | 73.9%                     | 75.0%                      |
| Macro-F1 Score (%)                     | 75.35%                      | 74.53%                      | 73.77%                    | 74.84%                     |
| Akurasi Estate Department (ED)         | 91.5%                       | 93.0%                       | 93.0%                     | 91.5%                      |
| Akurasi Operations (OP)                | 87.5%                       | 73.0%                       | 72.5%                     | 74.5%                      |
| Akurasi Finance (FN)                   | 77.0%                       | 65.5%                       | 64.5%                     | 64.0%                      |
| Akurasi Marketing (MR)                 | 60.5%                       | 66.5%                       | 65.0%                     | 68.0%                      |
| Akurasi Student Support Office (SO)    | 61.5%                       | 75.5%                       | 74.5%                     | 77.0%                      |
| Validitas Skema JSON/Function Call (%) | N/A                         | 100.0%                      | 99.9%                     | 100.0%                     |
| Rata-rata Latensi per Tiket (detik)    | 0.0015 s                    | 12.664 s                    | 22.984 s                  | 93.403 s                   |
| Rata-rata Konsumsi Token per Tiket     | 0 token                     | 2291.2 token                | 2599.0 token              | 5687.6 token               |
