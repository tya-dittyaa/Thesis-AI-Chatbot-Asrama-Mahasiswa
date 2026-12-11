# Jumlah tiket di setiap tahap

| Tahap | Total | ED | OP | FN | MR | SO |
|---|---|---|---|---|---|---|
| Data mentah 2015–2025 | 30,314 | 16,314 | 10,792 | 1,781 | 980 | 447 |
| Setelah buang label noise | 29,664 | 15,664 | 10,792 | 1,781 | 980 | 447 |
| Benchmark (uji) | 1,000 | 200 | 200 | 200 | 200 | 200 |
| Train pool (latih S1) | 28,664 | 15,464 | 10,592 | 1,581 | 780 | 247 |
| Dev set hybrid | 100 | 20 | 20 | 20 | 20 | 20 |

Label noise: 650 dari 30314 tiket (2.1442%), semuanya tiket ED yang berisi kata kunci keuangan (bayar, kwh, tagihan, dll.).

Benchmark yang dianalisis di file ini: 1000 tiket.