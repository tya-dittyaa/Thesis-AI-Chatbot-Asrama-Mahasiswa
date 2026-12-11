# Tabel Komparasi Hasil Eksperimen 4 Skenario (Golden Benchmark N=500)

| Metrik Evaluasi                        | Skenario 1 (Classical ML)   | Skenario 2 (Single-Agent)   | Skenario 3 (Single+RAG)   | Skenario 4 (Chained MAS)   |
|:---------------------------------------|:----------------------------|:----------------------------|:--------------------------|:---------------------------|
| Total Tiket Evaluasi (N)               | 500                         | 500                         | 500                       | 500                        |
| Akurasi Keseluruhan (%)                | 76.0% (380/500)             | 74.0% (370/500)             | 74.6% (373/500)           | 73.0% (365/500)            |
| Macro-Precision (%)                    | 77.57%                      | 74.42%                      | 75.07%                    | 73.18%                     |
| Macro-Recall (%)                       | 76.0%                       | 74.0%                       | 74.6%                     | 73.0%                      |
| Macro-F1 Score (%)                     | 75.9%                       | 73.75%                      | 74.35%                    | 72.67%                     |
| Akurasi Estate Department (ED)         | 91.0%                       | 95.0%                       | 93.0%                     | 93.0%                      |
| Akurasi Operations (OP)                | 86.0%                       | 71.0%                       | 79.0%                     | 72.0%                      |
| Akurasi Finance (FN)                   | 72.0%                       | 65.0%                       | 63.0%                     | 58.0%                      |
| Akurasi Marketing (MR)                 | 63.0%                       | 68.0%                       | 66.0%                     | 66.0%                      |
| Akurasi Student Support Office (SO)    | 68.0%                       | 71.0%                       | 72.0%                     | 76.0%                      |
| Validitas Skema JSON/Function Call (%) | N/A                         | 100.0%                      | 100.0%                    | 100.0%                     |
| Rata-rata Latensi per Tiket (detik)    | 0.0015 s                    | 8.54 s                      | 15.037 s                  | 64.548 s                   |
| Rata-rata Konsumsi Token per Tiket     | 0 token                     | 1956.6 token                | 2277.2 token              | 5838.4 token               |
