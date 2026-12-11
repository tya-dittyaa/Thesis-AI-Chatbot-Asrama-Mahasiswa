# Tabel Komparasi Hasil Eksperimen 4 Skenario (Golden Benchmark N=500)

| Metrik Evaluasi                        | Skenario 1 (Classical ML)   | Skenario 2 (Single-Agent)   | Skenario 3 (Single+RAG)   | Skenario 4 (Chained MAS)   |
|:---------------------------------------|:----------------------------|:----------------------------|:--------------------------|:---------------------------|
| Total Tiket Evaluasi (N)               | 500                         | 500                         | 500                       | 500                        |
| Akurasi Keseluruhan (%)                | 76.0% (380/500)             | 75.0% (375/500)             | 74.2% (371/500)           | 75.0% (375/500)            |
| Macro-Precision (%)                    | 77.57%                      | 76.66%                      | 75.64%                    | 75.92%                     |
| Macro-Recall (%)                       | 76.0%                       | 75.0%                       | 74.2%                     | 75.0%                      |
| Macro-F1 Score (%)                     | 75.9%                       | 74.84%                      | 74.0%                     | 74.76%                     |
| Akurasi Estate Department (ED)         | 91.0%                       | 92.0%                       | 91.0%                     | 93.0%                      |
| Akurasi Operations (OP)                | 86.0%                       | 84.0%                       | 83.0%                     | 80.0%                      |
| Akurasi Finance (FN)                   | 72.0%                       | 59.0%                       | 58.0%                     | 59.0%                      |
| Akurasi Marketing (MR)                 | 63.0%                       | 70.0%                       | 69.0%                     | 70.0%                      |
| Akurasi Student Support Office (SO)    | 68.0%                       | 70.0%                       | 70.0%                     | 73.0%                      |
| Validitas Skema JSON/Function Call (%) | N/A                         | 100.0%                      | 100.0%                    | 100.0%                     |
| Rata-rata Latensi per Tiket (detik)    | 0.0017 s                    | 12.106 s                    | 8.591 s                   | 26.725 s                   |
| Rata-rata Konsumsi Token per Tiket     | 0 token                     | 1710.7 token                | 2025.2 token              | 4763.0 token               |
