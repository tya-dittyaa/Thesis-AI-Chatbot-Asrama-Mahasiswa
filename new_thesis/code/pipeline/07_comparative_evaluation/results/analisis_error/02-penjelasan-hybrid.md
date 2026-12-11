# Cara kerja hybrid dan jejaknya per tiket

## Apa yang dilakukan hybrid

1. Setiap tiket **selalu** dikerjakan dulu oleh S2 (single agent): cepat dan murah. S2 memberi tebakan departemen dan *confidence* (0–1).
2. **Gate** memeriksa hasil S2. Aturan yang dipakai: **confidence S2 < 0.98** (aturan `conf_only`).
3. Kalau gate tidak menyala, jawaban S2 langsung dipakai (jalur cepat).
4. Kalau gate menyala, tiket **dieskalasi** ke S4 (MAS 3 agen) dan jawaban S4 yang dipakai. Biaya tiket ini = biaya S2 + biaya S4, karena S2 sudah terlanjur jalan.
5. Gate hanya melihat keluaran S2. Field departemen dari portal (yang membocorkan label) tidak dipakai.
6. Aturan dan ambang dipilih di **dev set 50 tiket** yang terpisah dari benchmark, bukan di benchmark, supaya tidak ada *tuning* di data uji.

## Angka pada benchmark

| Hal | Jumlah |
|---|---|
| Total tiket | 1000 |
| Dijawab S2 saja (tidak eskalasi) | 231 (23.1%) |
| Dieskalasi ke S4 | 769 (76.9%) |

Dari 769 tiket yang dieskalasi:

| Hasil | Jumlah |
|---|---|
| S2 salah → S4 benar (diperbaiki) | 32 |
| S2 benar → S4 salah (dirusak) | 30 |
| Dua-duanya salah | 203 |
| Dua-duanya benar | 504 |

Efek bersih eskalasi: 32 − 30 = **+2 tiket**.

Dari 231 tiket yang tidak dieskalasi, S2 benar 213 dan salah 18. Tiket salah yang tidak tertangkap gate ini adalah S2 yang **yakin tapi salah** (confidence ≥ 0.98).

| Skenario | Akurasi | Median latensi (s) | Rata-rata token |
|---|---|---|---|
| S2 | 74.7% | 9.30 | 2,291 |
| S4 | 75.0% | 70.03 | 5,688 |
| Hybrid | 74.9% | 70.98 | 6,744 |

## Per departemen

| Dept | Tiket | Eskalasi | Diperbaiki | Dirusak | Akurasi S2 | Akurasi Hybrid | Akurasi S4 |
|---|---|---|---|---|---|---|---|
| ED | 200 | 108 | 1 | 4 | 93% | 92% | 92% |
| OP | 200 | 129 | 8 | 5 | 73% | 74% | 74% |
| FN | 200 | 169 | 6 | 9 | 66% | 64% | 64% |
| MR | 200 | 171 | 9 | 7 | 66% | 68% | 68% |
| SO | 200 | 192 | 8 | 5 | 76% | 77% | 77% |

## Daftar tiket yang dieskalasi

| # | ID (8 awal) | Benar | S2 | Conf S2 | S4 | Hasil |
|---|---|---|---|---|---|---|
| 1 | E5172AC1 | SO | OP | 0.20 | SO | diperbaiki |
| 2 | 768045BC | ED | SO | 0.20 | SO | dua-duanya salah |
| 3 | D9A735CB | FN | OP | 0.20 | OP | dua-duanya salah |
| 4 | D206FBB0 | FN | FN | 0.20 | FN | dua-duanya benar |
| 5 | 12DCB2F5 | FN | OP | 0.25 | OP | dua-duanya salah |
| 6 | CD765AE8 | OP | SO | 0.30 | SO | dua-duanya salah |
| 7 | A8E86991 | FN | OP | 0.30 | FN | diperbaiki |
| 8 | 89E65724 | SO | OP | 0.30 | OP | dua-duanya salah |
| 9 | 61CCAF5A | OP | SO | 0.30 | SO | dua-duanya salah |
| 10 | 874B55F8 | OP | OP | 0.35 | OP | dua-duanya benar |
| 11 | 2E9A7FC2 | OP | SO | 0.35 | SO | dua-duanya salah |
| 12 | 62695595 | FN | FN | 0.40 | OP | dirusak |
| 13 | 200AA0D7 | OP | SO | 0.55 | OP | diperbaiki |
| 14 | D548B055 | FN | OP | 0.55 | OP | dua-duanya salah |
| 15 | A385F1BE | SO | SO | 0.55 | OP | dirusak |
| 16 | BAAD76E2 | OP | OP | 0.60 | SO | dirusak |
| 17 | 309C6408 | OP | OP | 0.60 | OP | dua-duanya benar |
| 18 | 74E03CC3 | OP | OP | 0.60 | OP | dua-duanya benar |
| 19 | FF00F372 | OP | SO | 0.60 | SO | dua-duanya salah |
| 20 | 573D87C2 | OP | OP | 0.60 | OP | dua-duanya benar |
| 21 | 941A1A75 | MR | OP | 0.60 | OP | dua-duanya salah |
| 22 | 574B5858 | MR | OP | 0.65 | OP | dua-duanya salah |
| 23 | 1803F1FB | ED | ED | 0.65 | ED | dua-duanya benar |
| 24 | 806C415B | MR | OP | 0.65 | MR | diperbaiki |
| 25 | B11D45DD | SO | SO | 0.65 | SO | dua-duanya benar |
| 26 | C77B4AE8 | ED | OP | 0.65 | OP | dua-duanya salah |
| 27 | AFBDB346 | OP | OP | 0.65 | OP | dua-duanya benar |
| 28 | 4815A68D | FN | ED | 0.66 | ED | dua-duanya salah |
| 29 | 32834FBB | FN | MR | 0.68 | MR | dua-duanya salah |
| 30 | 42BABEB9 | OP | OP | 0.70 | OP | dua-duanya benar |
| 31 | 2501754E | MR | FN | 0.70 | FN | dua-duanya salah |
| 32 | 68BC6830 | FN | MR | 0.70 | FN | diperbaiki |
| 33 | E042E0D9 | MR | OP | 0.70 | OP | dua-duanya salah |
| 34 | 0DBA5C34 | OP | OP | 0.70 | OP | dua-duanya benar |
| 35 | C5EF70DC | OP | OP | 0.70 | OP | dua-duanya benar |
| 36 | D4E198D1 | MR | OP | 0.70 | MR | diperbaiki |
| 37 | 1B153B32 | SO | SO | 0.70 | SO | dua-duanya benar |
| 38 | 0C66B246 | MR | OP | 0.70 | OP | dua-duanya salah |
| 39 | 5D40FA04 | FN | FN | 0.72 | MR | dirusak |
| 40 | 742F832A | OP | ED | 0.72 | ED | dua-duanya salah |
| 41 | 100EEA83 | FN | MR | 0.72 | MR | dua-duanya salah |
| 42 | 2210B0D1 | MR | OP | 0.72 | OP | dua-duanya salah |
| 43 | 50E5F7C6 | MR | MR | 0.72 | FN | dirusak |
| 44 | 8BFDB495 | MR | SO | 0.72 | SO | dua-duanya salah |
| 45 | 361FB4F3 | MR | MR | 0.72 | MR | dua-duanya benar |
| 46 | D83EF9A5 | SO | OP | 0.72 | OP | dua-duanya salah |
| 47 | 08D7BC97 | ED | ED | 0.72 | SO | dirusak |
| 48 | 195B0222 | FN | FN | 0.72 | FN | dua-duanya benar |
| 49 | A7BFA262 | MR | MR | 0.72 | FN | dirusak |
| 50 | 9B5DE0F7 | OP | OP | 0.72 | OP | dua-duanya benar |
| 51 | 8418AA66 | OP | SO | 0.72 | OP | diperbaiki |
| 52 | 1BA6F28E | SO | OP | 0.72 | OP | dua-duanya salah |
| 53 | 0B77420D | MR | OP | 0.72 | OP | dua-duanya salah |
| 54 | 5DCB7CF6 | MR | FN | 0.72 | FN | dua-duanya salah |
| 55 | 940163C4 | MR | OP | 0.72 | OP | dua-duanya salah |
| 56 | 789A6CF4 | SO | SO | 0.72 | SO | dua-duanya benar |
| 57 | 7FBAB543 | FN | MR | 0.74 | FN | diperbaiki |
| 58 | 527ABC99 | FN | FN | 0.75 | FN | dua-duanya benar |
| 59 | 7B1A045D | MR | OP | 0.75 | OP | dua-duanya salah |
| 60 | D80A5CAF | FN | FN | 0.75 | FN | dua-duanya benar |
| 61 | C3FEFBB7 | MR | FN | 0.75 | FN | dua-duanya salah |
| 62 | 6E7E9B37 | MR | FN | 0.75 | FN | dua-duanya salah |
| 63 | ECAB9958 | FN | FN | 0.75 | FN | dua-duanya benar |
| 64 | 403D3631 | MR | MR | 0.75 | MR | dua-duanya benar |
| 65 | E943E846 | MR | OP | 0.75 | OP | dua-duanya salah |
| 66 | 487BDB64 | MR | OP | 0.75 | SO | dua-duanya salah |
| 67 | 347E71F0 | OP | MR | 0.75 | MR | dua-duanya salah |
| 68 | 78866EB1 | FN | MR | 0.75 | FN | diperbaiki |
| 69 | BA328991 | OP | OP | 0.75 | OP | dua-duanya benar |
| 70 | 9B5752F6 | OP | OP | 0.75 | SO | dirusak |
| 71 | B9AC2095 | SO | OP | 0.75 | MR | dua-duanya salah |
| 72 | FE9CAB6F | OP | OP | 0.75 | OP | dua-duanya benar |
| 73 | FDCED48C | MR | MR | 0.75 | OP | dirusak |
| 74 | 00CF6AB7 | SO | OP | 0.75 | SO | diperbaiki |
| 75 | E2DEC39A | FN | OP | 0.78 | MR | dua-duanya salah |
| 76 | B75444D9 | FN | FN | 0.78 | FN | dua-duanya benar |
| 77 | 3F995371 | FN | OP | 0.78 | OP | dua-duanya salah |
| 78 | C08C9A19 | FN | FN | 0.78 | FN | dua-duanya benar |
| 79 | FC7B5321 | OP | SO | 0.78 | OP | diperbaiki |
| 80 | 8DE76E90 | OP | OP | 0.78 | OP | dua-duanya benar |
| 81 | 73B8C6F0 | SO | SO | 0.78 | OP | dirusak |
| 82 | B49757DE | MR | OP | 0.78 | MR | diperbaiki |
| 83 | 6DF71446 | MR | FN | 0.78 | MR | diperbaiki |
| 84 | 8357FB96 | MR | MR | 0.78 | SO | dirusak |
| 85 | CCC0F810 | MR | FN | 0.78 | FN | dua-duanya salah |
| 86 | C43D0A0E | OP | OP | 0.78 | ED | dirusak |
| 87 | A1F54FB6 | OP | FN | 0.78 | FN | dua-duanya salah |
| 88 | F83A7E7F | ED | SO | 0.80 | SO | dua-duanya salah |
| 89 | 7A3204E4 | SO | OP | 0.80 | SO | diperbaiki |
| 90 | 7D0B4547 | FN | MR | 0.80 | MR | dua-duanya salah |
| 91 | BFD89FAE | SO | SO | 0.80 | SO | dua-duanya benar |
| 92 | 66A096DF | ED | ED | 0.80 | FN | dirusak |
| 93 | 54C2B6F9 | SO | SO | 0.80 | MR | dirusak |
| 94 | ABE3E637 | SO | SO | 0.80 | SO | dua-duanya benar |
| 95 | B5CA3494 | FN | MR | 0.80 | MR | dua-duanya salah |
| 96 | 2C854A6B | MR | MR | 0.80 | MR | dua-duanya benar |
| 97 | 830BB80F | MR | MR | 0.80 | MR | dua-duanya benar |
| 98 | A3D4AB0B | FN | FN | 0.80 | MR | dirusak |
| 99 | 76D7EB72 | MR | SO | 0.80 | MR | diperbaiki |
| 100 | 8D770DEA | MR | MR | 0.80 | MR | dua-duanya benar |
| 101 | 2EE4B36F | OP | SO | 0.80 | OP | diperbaiki |
| 102 | 49253778 | FN | MR | 0.80 | MR | dua-duanya salah |
| 103 | 3C45D276 | OP | SO | 0.80 | SO | dua-duanya salah |
| 104 | AD233EA3 | FN | FN | 0.80 | FN | dua-duanya benar |
| 105 | C6BA160B | MR | OP | 0.80 | OP | dua-duanya salah |
| 106 | A73CC043 | MR | OP | 0.80 | OP | dua-duanya salah |
| 107 | FD6FD0BE | FN | FN | 0.80 | MR | dirusak |
| 108 | 1B039B72 | SO | SO | 0.80 | SO | dua-duanya benar |
| 109 | 943E72F0 | SO | OP | 0.82 | OP | dua-duanya salah |
| 110 | 9464DA3E | OP | OP | 0.82 | OP | dua-duanya benar |
| 111 | 20D1F17F | SO | SO | 0.82 | SO | dua-duanya benar |
| 112 | 1C8D59DF | FN | FN | 0.82 | FN | dua-duanya benar |
| 113 | 91225D5B | OP | SO | 0.82 | SO | dua-duanya salah |
| 114 | 9F98DB04 | FN | FN | 0.82 | FN | dua-duanya benar |
| 115 | 879F08E0 | FN | FN | 0.82 | MR | dirusak |
| 116 | 46826DF5 | FN | FN | 0.82 | FN | dua-duanya benar |
| 117 | 0FD5B3A9 | FN | FN | 0.82 | FN | dua-duanya benar |
| 118 | B4BD3110 | SO | SO | 0.82 | SO | dua-duanya benar |
| 119 | A58A23B7 | SO | OP | 0.82 | OP | dua-duanya salah |
| 120 | 91E715DE | SO | SO | 0.82 | SO | dua-duanya benar |
| 121 | FBF00788 | FN | ED | 0.82 | ED | dua-duanya salah |
| 122 | EDB6AD5E | OP | MR | 0.82 | MR | dua-duanya salah |
| 123 | B7742956 | OP | OP | 0.82 | OP | dua-duanya benar |
| 124 | CD725BF5 | SO | SO | 0.82 | SO | dua-duanya benar |
| 125 | C6E6BED5 | MR | FN | 0.82 | FN | dua-duanya salah |
| 126 | C8C27A71 | MR | FN | 0.82 | FN | dua-duanya salah |
| 127 | A1544252 | MR | MR | 0.82 | MR | dua-duanya benar |
| 128 | BFAA870F | OP | ED | 0.82 | ED | dua-duanya salah |
| 129 | 4F9A76FD | MR | MR | 0.82 | MR | dua-duanya benar |
| 130 | A957BF77 | MR | MR | 0.82 | MR | dua-duanya benar |
| 131 | A6B78927 | FN | MR | 0.84 | MR | dua-duanya salah |
| 132 | 175DA38C | FN | MR | 0.84 | FN | diperbaiki |
| 133 | 77AFEEB6 | FN | FN | 0.84 | FN | dua-duanya benar |
| 134 | E726AAD3 | ED | FN | 0.85 | FN | dua-duanya salah |
| 135 | 9801F16B | ED | OP | 0.85 | ED | diperbaiki |
| 136 | AB5E3680 | SO | SO | 0.85 | SO | dua-duanya benar |
| 137 | 4C907E1B | SO | ED | 0.85 | ED | dua-duanya salah |
| 138 | 2FDF343C | SO | SO | 0.85 | SO | dua-duanya benar |
| 139 | 9EF62D9A | MR | MR | 0.85 | MR | dua-duanya benar |
| 140 | 19B50B35 | ED | ED | 0.85 | ED | dua-duanya benar |
| 141 | 235029E5 | SO | OP | 0.85 | SO | diperbaiki |
| 142 | 143383C6 | OP | OP | 0.85 | ED | dirusak |
| 143 | 10D64C26 | OP | SO | 0.85 | SO | dua-duanya salah |
| 144 | 0AB35005 | MR | ED | 0.85 | OP | dua-duanya salah |
| 145 | 53D808E7 | MR | FN | 0.85 | FN | dua-duanya salah |
| 146 | F598BD7C | FN | FN | 0.85 | FN | dua-duanya benar |
| 147 | D00798F6 | OP | OP | 0.85 | OP | dua-duanya benar |
| 148 | 3D3B561D | MR | MR | 0.85 | MR | dua-duanya benar |
| 149 | 84102C48 | MR | MR | 0.85 | MR | dua-duanya benar |
| 150 | 6BEBDBF2 | OP | SO | 0.85 | OP | diperbaiki |
| 151 | 8E165C23 | OP | SO | 0.85 | OP | diperbaiki |
| 152 | 28465000 | OP | SO | 0.85 | SO | dua-duanya salah |
| 153 | FBA3955A | OP | OP | 0.85 | OP | dua-duanya benar |
| 154 | 7D9238DF | OP | OP | 0.85 | OP | dua-duanya benar |
| 155 | 7DDCDF7D | OP | SO | 0.85 | SO | dua-duanya salah |
| 156 | B1486AEF | OP | OP | 0.85 | MR | dirusak |
| 157 | 79847890 | FN | MR | 0.85 | MR | dua-duanya salah |
| 158 | CD81E2F6 | FN | ED | 0.85 | MR | dua-duanya salah |
| 159 | 613C7493 | FN | FN | 0.85 | FN | dua-duanya benar |
| 160 | 49403248 | FN | MR | 0.85 | MR | dua-duanya salah |
| 161 | DA84F54E | FN | MR | 0.85 | MR | dua-duanya salah |
| 162 | 6F556A6E | FN | SO | 0.85 | ED | dua-duanya salah |
| 163 | 2F849393 | OP | SO | 0.85 | SO | dua-duanya salah |
| 164 | CA3EDCF5 | FN | MR | 0.85 | MR | dua-duanya salah |
| 165 | 07E4EC37 | FN | FN | 0.85 | FN | dua-duanya benar |
| 166 | 510E03E6 | SO | SO | 0.85 | ED | dirusak |
| 167 | 40433908 | SO | SO | 0.85 | SO | dua-duanya benar |
| 168 | 8502C486 | ED | ED | 0.85 | FN | dirusak |
| 169 | EBB2D5AE | FN | FN | 0.85 | FN | dua-duanya benar |
| 170 | 249B1CE6 | SO | ED | 0.85 | SO | diperbaiki |
| 171 | 48AD4D89 | SO | SO | 0.85 | ED | dirusak |
| 172 | 7B9C1FFF | SO | OP | 0.85 | OP | dua-duanya salah |
| 173 | 32618DC7 | SO | SO | 0.85 | SO | dua-duanya benar |
| 174 | A431AFCF | FN | MR | 0.85 | MR | dua-duanya salah |
| 175 | 4A09BF33 | FN | MR | 0.85 | MR | dua-duanya salah |
| 176 | F7E87FA4 | ED | ED | 0.85 | ED | dua-duanya benar |
| 177 | 15569487 | SO | SO | 0.85 | SO | dua-duanya benar |
| 178 | 46275B02 | SO | SO | 0.85 | SO | dua-duanya benar |
| 179 | AA3C4586 | FN | MR | 0.85 | MR | dua-duanya salah |
| 180 | 5C047F81 | SO | SO | 0.85 | SO | dua-duanya benar |
| 181 | 91E2B67C | SO | SO | 0.85 | SO | dua-duanya benar |
| 182 | 4C1CCBA5 | FN | FN | 0.85 | FN | dua-duanya benar |
| 183 | AAE71F58 | FN | FN | 0.85 | FN | dua-duanya benar |
| 184 | 0C29E2FD | FN | MR | 0.85 | MR | dua-duanya salah |
| 185 | 2CE92D70 | FN | FN | 0.85 | FN | dua-duanya benar |
| 186 | 745AE333 | MR | FN | 0.86 | FN | dua-duanya salah |
| 187 | 8408AFFF | MR | MR | 0.86 | FN | dirusak |
| 188 | 200FA1DB | FN | FN | 0.86 | FN | dua-duanya benar |
| 189 | EB7BC27C | MR | MR | 0.86 | MR | dua-duanya benar |
| 190 | 781BCFBA | FN | MR | 0.86 | MR | dua-duanya salah |
| 191 | B2D9067B | FN | MR | 0.86 | MR | dua-duanya salah |
| 192 | A0304C1B | MR | OP | 0.86 | OP | dua-duanya salah |
| 193 | C5F46C91 | OP | OP | 0.86 | OP | dua-duanya benar |
| 194 | 1CDAEF9C | OP | SO | 0.86 | SO | dua-duanya salah |
| 195 | 7056A629 | OP | MR | 0.86 | MR | dua-duanya salah |
| 196 | B4BA08A4 | OP | SO | 0.86 | SO | dua-duanya salah |
| 197 | C71FA933 | OP | OP | 0.86 | OP | dua-duanya benar |
| 198 | FBB778A9 | FN | ED | 0.86 | FN | diperbaiki |
| 199 | EE575CCA | FN | ED | 0.86 | ED | dua-duanya salah |
| 200 | D4E18DEA | OP | ED | 0.86 | ED | dua-duanya salah |
| 201 | CFEE573F | MR | FN | 0.86 | FN | dua-duanya salah |
| 202 | DEA8CCB0 | OP | SO | 0.86 | SO | dua-duanya salah |
| 203 | 4447C7BF | FN | FN | 0.86 | FN | dua-duanya benar |
| 204 | 83437FB7 | SO | OP | 0.86 | OP | dua-duanya salah |
| 205 | 5F47B2D1 | FN | MR | 0.86 | MR | dua-duanya salah |
| 206 | 039FC1D1 | OP | SO | 0.86 | SO | dua-duanya salah |
| 207 | C8FE26B6 | SO | SO | 0.87 | SO | dua-duanya benar |
| 208 | DA2A403E | ED | ED | 0.87 | SO | dirusak |
| 209 | 33C2C59B | SO | ED | 0.87 | ED | dua-duanya salah |
| 210 | 77E2A494 | MR | FN | 0.87 | FN | dua-duanya salah |
| 211 | E61838A8 | FN | FN | 0.88 | FN | dua-duanya benar |
| 212 | C48E18D5 | FN | FN | 0.88 | FN | dua-duanya benar |
| 213 | 68E2AD18 | FN | FN | 0.88 | FN | dua-duanya benar |
| 214 | 637877FC | OP | SO | 0.88 | SO | dua-duanya salah |
| 215 | 01BA846A | MR | MR | 0.88 | MR | dua-duanya benar |
| 216 | 4BF682B3 | OP | SO | 0.88 | SO | dua-duanya salah |
| 217 | 4DFECDFC | MR | FN | 0.88 | FN | dua-duanya salah |
| 218 | D510A210 | MR | MR | 0.88 | MR | dua-duanya benar |
| 219 | 4D9D2500 | MR | MR | 0.88 | MR | dua-duanya benar |
| 220 | 0F94240E | MR | MR | 0.88 | MR | dua-duanya benar |
| 221 | 0AF3E840 | FN | FN | 0.88 | FN | dua-duanya benar |
| 222 | 7A0014EC | OP | ED | 0.88 | OP | diperbaiki |
| 223 | 6B1AA3CF | MR | FN | 0.88 | FN | dua-duanya salah |
| 224 | C6A1530C | SO | SO | 0.88 | SO | dua-duanya benar |
| 225 | 1FA38ABF | MR | FN | 0.88 | MR | diperbaiki |
| 226 | 49D9471B | SO | SO | 0.88 | SO | dua-duanya benar |
| 227 | 623DC6E7 | FN | FN | 0.88 | FN | dua-duanya benar |
| 228 | 4235B592 | FN | MR | 0.88 | MR | dua-duanya salah |
| 229 | D4FE1C0C | FN | FN | 0.88 | FN | dua-duanya benar |
| 230 | 16D3E73A | SO | ED | 0.88 | SO | diperbaiki |
| 231 | 7C854C39 | SO | SO | 0.88 | SO | dua-duanya benar |
| 232 | 57847D1F | FN | FN | 0.88 | MR | dirusak |
| 233 | 4B851B0F | FN | FN | 0.88 | MR | dirusak |
| 234 | C84E035E | MR | MR | 0.88 | MR | dua-duanya benar |
| 235 | A6B90D80 | MR | FN | 0.88 | FN | dua-duanya salah |
| 236 | 39F55009 | MR | MR | 0.88 | MR | dua-duanya benar |
| 237 | 16230CB0 | OP | SO | 0.88 | SO | dua-duanya salah |
| 238 | 1C494BCA | OP | SO | 0.88 | SO | dua-duanya salah |
| 239 | E045D20A | SO | OP | 0.88 | OP | dua-duanya salah |
| 240 | A5DD720A | MR | FN | 0.90 | FN | dua-duanya salah |
| 241 | D69A3435 | OP | OP | 0.90 | OP | dua-duanya benar |
| 242 | 8842F711 | MR | OP | 0.90 | MR | diperbaiki |
| 243 | 695D165D | MR | FN | 0.90 | MR | diperbaiki |
| 244 | 2FFF8215 | FN | FN | 0.90 | FN | dua-duanya benar |
| 245 | 618FCE03 | FN | MR | 0.90 | MR | dua-duanya salah |
| 246 | EF846BC3 | OP | OP | 0.90 | OP | dua-duanya benar |
| 247 | 614FAD7B | FN | MR | 0.90 | MR | dua-duanya salah |
| 248 | DF2F1188 | SO | SO | 0.90 | SO | dua-duanya benar |
| 249 | 031DC9FF | SO | OP | 0.90 | OP | dua-duanya salah |
| 250 | 1E404112 | MR | MR | 0.90 | MR | dua-duanya benar |
| 251 | 70A11525 | SO | OP | 0.90 | OP | dua-duanya salah |
| 252 | E86AB689 | OP | OP | 0.90 | OP | dua-duanya benar |
| 253 | B4FC8722 | MR | FN | 0.90 | FN | dua-duanya salah |
| 254 | 70966FAB | MR | FN | 0.90 | FN | dua-duanya salah |
| 255 | 545A2391 | OP | OP | 0.90 | OP | dua-duanya benar |
| 256 | C0359560 | OP | ED | 0.90 | ED | dua-duanya salah |
| 257 | F0653328 | OP | OP | 0.90 | OP | dua-duanya benar |
| 258 | 5885AD87 | SO | OP | 0.90 | OP | dua-duanya salah |
| 259 | 4A61D683 | FN | FN | 0.90 | FN | dua-duanya benar |
| 260 | 6A5F25C7 | MR | MR | 0.90 | OP | dirusak |
| 261 | CFA11AAF | MR | OP | 0.90 | MR | diperbaiki |
| 262 | D210E4D9 | MR | MR | 0.90 | MR | dua-duanya benar |
| 263 | 208DE2D0 | MR | MR | 0.90 | MR | dua-duanya benar |
| 264 | AF613C03 | MR | MR | 0.90 | FN | dirusak |
| 265 | FB5B7502 | SO | SO | 0.90 | SO | dua-duanya benar |
| 266 | 6917C4B1 | SO | SO | 0.90 | SO | dua-duanya benar |
| 267 | 38B4C9D9 | SO | SO | 0.90 | SO | dua-duanya benar |
| 268 | 707BE649 | SO | ED | 0.90 | ED | dua-duanya salah |
| 269 | 4D5ED247 | SO | SO | 0.90 | SO | dua-duanya benar |
| 270 | 07763D35 | FN | MR | 0.90 | MR | dua-duanya salah |
| 271 | 7597F7EB | FN | MR | 0.90 | MR | dua-duanya salah |
| 272 | 939BE0F7 | FN | OP | 0.90 | OP | dua-duanya salah |
| 273 | 0AB8143D | FN | MR | 0.90 | MR | dua-duanya salah |
| 274 | 71D6B6A4 | ED | ED | 0.90 | ED | dua-duanya benar |
| 275 | 8A933FAC | ED | ED | 0.90 | ED | dua-duanya benar |
| 276 | C19A74AE | ED | ED | 0.90 | ED | dua-duanya benar |
| 277 | B769A684 | ED | ED | 0.90 | ED | dua-duanya benar |
| 278 | A0EE16C8 | SO | SO | 0.90 | SO | dua-duanya benar |
| 279 | 194EBAF4 | SO | SO | 0.90 | SO | dua-duanya benar |
| 280 | 3DB86438 | SO | SO | 0.90 | SO | dua-duanya benar |
| 281 | EDA98DC9 | FN | MR | 0.90 | MR | dua-duanya salah |
| 282 | 0B8006CC | FN | FN | 0.90 | FN | dua-duanya benar |
| 283 | BFD2AC3A | FN | FN | 0.90 | FN | dua-duanya benar |
| 284 | A4C6B633 | OP | OP | 0.90 | OP | dua-duanya benar |
| 285 | 8B3BB4C9 | SO | SO | 0.90 | SO | dua-duanya benar |
| 286 | A9420AD6 | SO | SO | 0.90 | SO | dua-duanya benar |
| 287 | 373BFBA9 | SO | MR | 0.90 | MR | dua-duanya salah |
| 288 | 620207C9 | SO | SO | 0.90 | SO | dua-duanya benar |
| 289 | 775BDC05 | SO | MR | 0.90 | MR | dua-duanya salah |
| 290 | 668BE8EC | FN | FN | 0.90 | FN | dua-duanya benar |
| 291 | C54792DE | OP | OP | 0.90 | OP | dua-duanya benar |
| 292 | A0529980 | FN | FN | 0.90 | FN | dua-duanya benar |
| 293 | EFA7D663 | SO | SO | 0.92 | SO | dua-duanya benar |
| 294 | 487A2BD6 | FN | FN | 0.92 | OP | dirusak |
| 295 | 4D9F1847 | SO | ED | 0.92 | ED | dua-duanya salah |
| 296 | 4CAC6EF7 | MR | OP | 0.92 | OP | dua-duanya salah |
| 297 | 2906CF57 | MR | MR | 0.92 | MR | dua-duanya benar |
| 298 | 999806ED | OP | OP | 0.92 | OP | dua-duanya benar |
| 299 | 2D28D630 | MR | MR | 0.92 | MR | dua-duanya benar |
| 300 | 407E2425 | MR | MR | 0.92 | MR | dua-duanya benar |
| 301 | EA119A46 | FN | FN | 0.92 | FN | dua-duanya benar |
| 302 | 14B3C15A | OP | OP | 0.92 | OP | dua-duanya benar |
| 303 | 2BF7F699 | MR | MR | 0.92 | MR | dua-duanya benar |
| 304 | 850ED6A9 | MR | MR | 0.92 | MR | dua-duanya benar |
| 305 | BF9C6DB1 | OP | SO | 0.92 | SO | dua-duanya salah |
| 306 | 0D514C83 | MR | FN | 0.92 | FN | dua-duanya salah |
| 307 | BAE0DF06 | MR | SO | 0.92 | SO | dua-duanya salah |
| 308 | 4E928673 | MR | FN | 0.92 | FN | dua-duanya salah |
| 309 | ADDF6887 | MR | FN | 0.92 | FN | dua-duanya salah |
| 310 | 36F67686 | SO | SO | 0.92 | SO | dua-duanya benar |
| 311 | 11C2B8BE | SO | SO | 0.92 | SO | dua-duanya benar |
| 312 | BE6117B7 | MR | FN | 0.92 | FN | dua-duanya salah |
| 313 | 477C71F3 | OP | ED | 0.92 | ED | dua-duanya salah |
| 314 | 6191E244 | SO | SO | 0.92 | SO | dua-duanya benar |
| 315 | 53A13646 | MR | OP | 0.92 | OP | dua-duanya salah |
| 316 | 7A58C0D7 | SO | SO | 0.92 | SO | dua-duanya benar |
| 317 | 9813C08F | OP | ED | 0.92 | OP | diperbaiki |
| 318 | 44816C93 | OP | SO | 0.92 | SO | dua-duanya salah |
| 319 | 4456A0EC | OP | OP | 0.92 | OP | dua-duanya benar |
| 320 | 5109C054 | OP | OP | 0.92 | OP | dua-duanya benar |
| 321 | 75E40F91 | SO | SO | 0.92 | SO | dua-duanya benar |
| 322 | 9E2A37F7 | FN | MR | 0.92 | MR | dua-duanya salah |
| 323 | 77201534 | FN | FN | 0.92 | FN | dua-duanya benar |
| 324 | A55E7237 | FN | FN | 0.92 | FN | dua-duanya benar |
| 325 | C46BA723 | ED | SO | 0.92 | SO | dua-duanya salah |
| 326 | 78901586 | SO | SO | 0.92 | SO | dua-duanya benar |
| 327 | 4F033CC4 | SO | SO | 0.92 | SO | dua-duanya benar |
| 328 | B40DD6EE | SO | OP | 0.92 | OP | dua-duanya salah |
| 329 | 21173675 | SO | ED | 0.92 | ED | dua-duanya salah |
| 330 | 7B2F0AB8 | SO | SO | 0.92 | SO | dua-duanya benar |
| 331 | AC5FE793 | SO | SO | 0.92 | SO | dua-duanya benar |
| 332 | ADA61F4B | ED | OP | 0.92 | OP | dua-duanya salah |
| 333 | 2E1BF61A | SO | SO | 0.92 | SO | dua-duanya benar |
| 334 | 3817AD49 | SO | SO | 0.92 | SO | dua-duanya benar |
| 335 | D7AF43D8 | SO | FN | 0.93 | FN | dua-duanya salah |
| 336 | 5B627FB0 | MR | MR | 0.93 | MR | dua-duanya benar |
| 337 | A794812F | ED | ED | 0.93 | ED | dua-duanya benar |
| 338 | E4FFC3D7 | ED | ED | 0.95 | ED | dua-duanya benar |
| 339 | 34176FDD | ED | ED | 0.95 | ED | dua-duanya benar |
| 340 | 50D9A7EC | ED | OP | 0.95 | OP | dua-duanya salah |
| 341 | 7115958E | ED | ED | 0.95 | ED | dua-duanya benar |
| 342 | DC619105 | ED | ED | 0.95 | ED | dua-duanya benar |
| 343 | 936C9D73 | ED | ED | 0.95 | ED | dua-duanya benar |
| 344 | FD6B7745 | ED | ED | 0.95 | ED | dua-duanya benar |
| 345 | 457F6AD2 | ED | ED | 0.95 | ED | dua-duanya benar |
| 346 | 9313DBBD | ED | ED | 0.95 | ED | dua-duanya benar |
| 347 | 20A10B5D | MR | MR | 0.95 | MR | dua-duanya benar |
| 348 | 7ABBDB4A | MR | MR | 0.95 | MR | dua-duanya benar |
| 349 | 6D3B1710 | ED | FN | 0.95 | FN | dua-duanya salah |
| 350 | E8B5F401 | ED | ED | 0.95 | ED | dua-duanya benar |
| 351 | 35021CDA | SO | SO | 0.95 | SO | dua-duanya benar |
| 352 | 10A05D92 | ED | ED | 0.95 | ED | dua-duanya benar |
| 353 | EB283BF1 | SO | SO | 0.95 | SO | dua-duanya benar |
| 354 | 70BB4AEB | FN | MR | 0.95 | MR | dua-duanya salah |
| 355 | 1D493F74 | ED | ED | 0.95 | ED | dua-duanya benar |
| 356 | 0C54C157 | MR | MR | 0.95 | MR | dua-duanya benar |
| 357 | B4F47385 | ED | ED | 0.95 | ED | dua-duanya benar |
| 358 | C4B4FC1C | ED | ED | 0.95 | ED | dua-duanya benar |
| 359 | 57B1E9D7 | ED | ED | 0.95 | ED | dua-duanya benar |
| 360 | 8C52340A | SO | SO | 0.95 | SO | dua-duanya benar |
| 361 | CCFABF6E | SO | SO | 0.95 | SO | dua-duanya benar |
| 362 | 16BB8415 | SO | SO | 0.95 | SO | dua-duanya benar |
| 363 | 5B3E245D | SO | SO | 0.95 | SO | dua-duanya benar |
| 364 | C036BD39 | SO | MR | 0.95 | MR | dua-duanya salah |
| 365 | 6346DAA9 | SO | ED | 0.95 | ED | dua-duanya salah |
| 366 | 2447D9E1 | SO | SO | 0.95 | SO | dua-duanya benar |
| 367 | 09DC051F | ED | ED | 0.95 | ED | dua-duanya benar |
| 368 | 0D251ACD | ED | ED | 0.95 | ED | dua-duanya benar |
| 369 | E01109F9 | MR | MR | 0.95 | MR | dua-duanya benar |
| 370 | 7896EB46 | SO | OP | 0.95 | OP | dua-duanya salah |
| 371 | 470D272C | SO | SO | 0.95 | SO | dua-duanya benar |
| 372 | 90F761FA | SO | SO | 0.95 | SO | dua-duanya benar |
| 373 | 903CDE68 | SO | SO | 0.95 | SO | dua-duanya benar |
| 374 | EE9BD200 | SO | SO | 0.95 | SO | dua-duanya benar |
| 375 | 651547A6 | SO | OP | 0.95 | OP | dua-duanya salah |
| 376 | 30F9F592 | SO | SO | 0.95 | SO | dua-duanya benar |
| 377 | 8558669A | MR | MR | 0.95 | MR | dua-duanya benar |
| 378 | EE0BBBD9 | FN | MR | 0.95 | MR | dua-duanya salah |
| 379 | 6D7A872C | SO | SO | 0.95 | SO | dua-duanya benar |
| 380 | 6CD1EB21 | SO | ED | 0.95 | ED | dua-duanya salah |
| 381 | D400D4B8 | FN | FN | 0.95 | FN | dua-duanya benar |
| 382 | 05AC252D | FN | FN | 0.95 | FN | dua-duanya benar |
| 383 | A7CC56B3 | OP | SO | 0.95 | SO | dua-duanya salah |
| 384 | 238048B5 | FN | FN | 0.95 | FN | dua-duanya benar |
| 385 | 72AF2BE5 | SO | SO | 0.95 | SO | dua-duanya benar |
| 386 | 3BD61A86 | SO | SO | 0.95 | SO | dua-duanya benar |
| 387 | F0EE5AA6 | SO | SO | 0.95 | SO | dua-duanya benar |
| 388 | 1603BE0B | SO | SO | 0.95 | SO | dua-duanya benar |
| 389 | 3C35F811 | SO | SO | 0.95 | SO | dua-duanya benar |
| 390 | 12D779CA | MR | OP | 0.95 | OP | dua-duanya salah |
| 391 | 31C9D306 | SO | SO | 0.95 | SO | dua-duanya benar |
| 392 | ECDCA7B4 | SO | SO | 0.95 | SO | dua-duanya benar |
| 393 | 7FDE2B9A | SO | SO | 0.95 | SO | dua-duanya benar |
| 394 | 46476BDD | SO | SO | 0.95 | SO | dua-duanya benar |
| 395 | 186004F6 | FN | FN | 0.95 | FN | dua-duanya benar |
| 396 | AB487CDA | FN | FN | 0.95 | FN | dua-duanya benar |
| 397 | CBA30FC6 | OP | OP | 0.95 | OP | dua-duanya benar |
| 398 | 810CB4F6 | SO | SO | 0.95 | SO | dua-duanya benar |
| 399 | 7D7A5C3E | SO | SO | 0.95 | SO | dua-duanya benar |
| 400 | 2EC1A7E0 | OP | OP | 0.95 | OP | dua-duanya benar |
| 401 | 56F5C7D5 | MR | MR | 0.95 | MR | dua-duanya benar |
| 402 | 4E321DDB | SO | SO | 0.95 | SO | dua-duanya benar |
| 403 | 03BB0AC6 | MR | MR | 0.95 | MR | dua-duanya benar |
| 404 | C8871A61 | ED | FN | 0.95 | FN | dua-duanya salah |
| 405 | 13F3DB76 | OP | OP | 0.95 | OP | dua-duanya benar |
| 406 | 5834B7CF | ED | ED | 0.95 | ED | dua-duanya benar |
| 407 | 74A7E0B6 | ED | ED | 0.95 | ED | dua-duanya benar |
| 408 | 5B62929C | FN | FN | 0.95 | FN | dua-duanya benar |
| 409 | 0C7CEFE4 | ED | ED | 0.95 | ED | dua-duanya benar |
| 410 | 09BA32F9 | ED | ED | 0.95 | ED | dua-duanya benar |
| 411 | EBC11139 | OP | OP | 0.95 | OP | dua-duanya benar |
| 412 | 7B1B071E | SO | SO | 0.95 | SO | dua-duanya benar |
| 413 | 110B7C01 | SO | SO | 0.95 | SO | dua-duanya benar |
| 414 | 00B62008 | FN | FN | 0.95 | FN | dua-duanya benar |
| 415 | 03ABE713 | MR | MR | 0.95 | MR | dua-duanya benar |
| 416 | 76F1BC5A | MR | FN | 0.95 | FN | dua-duanya salah |
| 417 | B29CDEE3 | ED | ED | 0.95 | ED | dua-duanya benar |
| 418 | 9F213D1D | MR | FN | 0.95 | FN | dua-duanya salah |
| 419 | EC24391D | ED | ED | 0.95 | ED | dua-duanya benar |
| 420 | 2D8498B7 | ED | ED | 0.95 | ED | dua-duanya benar |
| 421 | F1DA4359 | FN | FN | 0.95 | FN | dua-duanya benar |
| 422 | 2ABA6656 | OP | OP | 0.95 | OP | dua-duanya benar |
| 423 | A8F1AC2C | OP | ED | 0.95 | ED | dua-duanya salah |
| 424 | 32102211 | FN | FN | 0.95 | FN | dua-duanya benar |
| 425 | 616F40B7 | MR | MR | 0.95 | MR | dua-duanya benar |
| 426 | A38B530D | FN | MR | 0.95 | MR | dua-duanya salah |
| 427 | 20CF18F7 | MR | MR | 0.95 | MR | dua-duanya benar |
| 428 | E31B7BE1 | FN | FN | 0.95 | FN | dua-duanya benar |
| 429 | 4D68A9AD | FN | MR | 0.95 | MR | dua-duanya salah |
| 430 | B137A06E | SO | SO | 0.95 | SO | dua-duanya benar |
| 431 | D3968749 | SO | ED | 0.95 | ED | dua-duanya salah |
| 432 | DA273E1B | OP | OP | 0.95 | OP | dua-duanya benar |
| 433 | F0E53CBA | FN | FN | 0.95 | FN | dua-duanya benar |
| 434 | 93B386C9 | MR | MR | 0.95 | MR | dua-duanya benar |
| 435 | C020386C | FN | FN | 0.95 | FN | dua-duanya benar |
| 436 | C2C6BB8F | SO | MR | 0.95 | SO | diperbaiki |
| 437 | 8B5EBB43 | MR | FN | 0.95 | FN | dua-duanya salah |
| 438 | 0FC9E221 | FN | FN | 0.95 | FN | dua-duanya benar |
| 439 | 50CE3C75 | SO | SO | 0.95 | SO | dua-duanya benar |
| 440 | 5C806B79 | ED | ED | 0.95 | ED | dua-duanya benar |
| 441 | D98BE2EE | ED | ED | 0.95 | ED | dua-duanya benar |
| 442 | FD85DD64 | ED | ED | 0.95 | ED | dua-duanya benar |
| 443 | 3F7EBB1A | ED | ED | 0.95 | ED | dua-duanya benar |
| 444 | 8262A64F | FN | FN | 0.95 | FN | dua-duanya benar |
| 445 | 7DE2A712 | ED | ED | 0.95 | ED | dua-duanya benar |
| 446 | FA25AB36 | ED | ED | 0.95 | ED | dua-duanya benar |
| 447 | 2AA44F48 | ED | ED | 0.95 | ED | dua-duanya benar |
| 448 | 88026D07 | MR | FN | 0.95 | FN | dua-duanya salah |
| 449 | 14DD6BFB | ED | ED | 0.95 | ED | dua-duanya benar |
| 450 | 33EE06EF | ED | ED | 0.95 | ED | dua-duanya benar |
| 451 | 836BD822 | ED | ED | 0.95 | ED | dua-duanya benar |
| 452 | 6628C161 | FN | FN | 0.95 | FN | dua-duanya benar |
| 453 | 5193848E | MR | MR | 0.95 | MR | dua-duanya benar |
| 454 | 8B0B4C5C | ED | ED | 0.95 | ED | dua-duanya benar |
| 455 | 01529DEA | OP | OP | 0.95 | OP | dua-duanya benar |
| 456 | 19BCC2E6 | OP | ED | 0.95 | ED | dua-duanya salah |
| 457 | 626FBBBE | ED | ED | 0.95 | ED | dua-duanya benar |
| 458 | C7DA461C | OP | OP | 0.95 | OP | dua-duanya benar |
| 459 | E26B0C9A | OP | SO | 0.95 | SO | dua-duanya salah |
| 460 | 1701E7C5 | OP | ED | 0.95 | ED | dua-duanya salah |
| 461 | 53210CB7 | FN | FN | 0.95 | FN | dua-duanya benar |
| 462 | A13AF979 | FN | FN | 0.95 | FN | dua-duanya benar |
| 463 | 0780F57C | OP | ED | 0.95 | ED | dua-duanya salah |
| 464 | B21A6F84 | FN | FN | 0.95 | FN | dua-duanya benar |
| 465 | B5F29947 | FN | FN | 0.95 | FN | dua-duanya benar |
| 466 | 575993C1 | SO | ED | 0.95 | ED | dua-duanya salah |
| 467 | 2CA0FB88 | SO | SO | 0.95 | SO | dua-duanya benar |
| 468 | 37A824CB | SO | SO | 0.95 | SO | dua-duanya benar |
| 469 | 21292948 | SO | SO | 0.95 | SO | dua-duanya benar |
| 470 | D5604BC2 | SO | ED | 0.95 | ED | dua-duanya salah |
| 471 | 5D831AB8 | SO | SO | 0.95 | SO | dua-duanya benar |
| 472 | 528BDE2F | SO | SO | 0.95 | SO | dua-duanya benar |
| 473 | 0BA9C19D | OP | OP | 0.95 | OP | dua-duanya benar |
| 474 | FA799C0D | SO | OP | 0.95 | OP | dua-duanya salah |
| 475 | 6E4BBED2 | OP | OP | 0.95 | OP | dua-duanya benar |
| 476 | 823B1DAE | FN | FN | 0.95 | FN | dua-duanya benar |
| 477 | 0F247C5D | FN | MR | 0.95 | MR | dua-duanya salah |
| 478 | 9D9D2329 | FN | FN | 0.95 | FN | dua-duanya benar |
| 479 | CF1C9687 | FN | FN | 0.95 | FN | dua-duanya benar |
| 480 | 28510CB0 | FN | FN | 0.95 | OP | dirusak |
| 481 | 0D60B7E1 | MR | MR | 0.95 | MR | dua-duanya benar |
| 482 | 74B1E43A | OP | OP | 0.95 | OP | dua-duanya benar |
| 483 | 9150935B | OP | OP | 0.95 | OP | dua-duanya benar |
| 484 | CFF5594B | FN | FN | 0.95 | FN | dua-duanya benar |
| 485 | 175F584A | FN | ED | 0.95 | ED | dua-duanya salah |
| 486 | 6C294477 | FN | MR | 0.95 | MR | dua-duanya salah |
| 487 | 83CB9D78 | FN | FN | 0.95 | FN | dua-duanya benar |
| 488 | 68F18F89 | OP | SO | 0.95 | SO | dua-duanya salah |
| 489 | 2BB198AF | FN | FN | 0.95 | FN | dua-duanya benar |
| 490 | 0A6EBADE | FN | FN | 0.95 | FN | dua-duanya benar |
| 491 | EF367793 | FN | MR | 0.95 | MR | dua-duanya salah |
| 492 | F1B901A6 | FN | FN | 0.95 | FN | dua-duanya benar |
| 493 | 6EEB47B9 | FN | FN | 0.95 | FN | dua-duanya benar |
| 494 | 52438561 | OP | OP | 0.95 | OP | dua-duanya benar |
| 495 | C98C46E5 | FN | FN | 0.95 | FN | dua-duanya benar |
| 496 | 24641804 | FN | FN | 0.95 | FN | dua-duanya benar |
| 497 | 18AADE52 | FN | FN | 0.95 | FN | dua-duanya benar |
| 498 | C552B28F | MR | OP | 0.95 | OP | dua-duanya salah |
| 499 | DD3912EF | MR | MR | 0.95 | MR | dua-duanya benar |
| 500 | 57E6379E | FN | MR | 0.95 | MR | dua-duanya salah |
| 501 | F337DEA4 | MR | OP | 0.95 | OP | dua-duanya salah |
| 502 | E149DCE7 | MR | MR | 0.95 | MR | dua-duanya benar |
| 503 | 84182C20 | FN | FN | 0.95 | FN | dua-duanya benar |
| 504 | 0AA9E3B3 | FN | OP | 0.95 | OP | dua-duanya salah |
| 505 | 860DB999 | FN | FN | 0.95 | FN | dua-duanya benar |
| 506 | B78EA912 | FN | MR | 0.95 | MR | dua-duanya salah |
| 507 | AF6B183F | FN | FN | 0.95 | FN | dua-duanya benar |
| 508 | 0FF4A802 | MR | FN | 0.95 | FN | dua-duanya salah |
| 509 | 361C1AAB | MR | MR | 0.95 | MR | dua-duanya benar |
| 510 | 062696E5 | MR | FN | 0.95 | FN | dua-duanya salah |
| 511 | 673E1C46 | OP | OP | 0.95 | OP | dua-duanya benar |
| 512 | B42256B1 | OP | OP | 0.95 | OP | dua-duanya benar |
| 513 | 3A5353CC | MR | MR | 0.95 | MR | dua-duanya benar |
| 514 | 3B190465 | MR | MR | 0.95 | MR | dua-duanya benar |
| 515 | A462F69F | OP | OP | 0.95 | OP | dua-duanya benar |
| 516 | C5A78A7C | OP | OP | 0.95 | OP | dua-duanya benar |
| 517 | F5D898A6 | OP | OP | 0.95 | OP | dua-duanya benar |
| 518 | 14523708 | OP | OP | 0.95 | OP | dua-duanya benar |
| 519 | 57299F07 | MR | MR | 0.95 | MR | dua-duanya benar |
| 520 | 2C4DCA47 | MR | MR | 0.95 | MR | dua-duanya benar |
| 521 | A93F346A | MR | MR | 0.95 | MR | dua-duanya benar |
| 522 | 1CC0F439 | MR | MR | 0.95 | MR | dua-duanya benar |
| 523 | 134A247F | MR | MR | 0.95 | MR | dua-duanya benar |
| 524 | DDBE7452 | MR | MR | 0.95 | MR | dua-duanya benar |
| 525 | BF65176D | MR | MR | 0.95 | MR | dua-duanya benar |
| 526 | 3AD3F139 | MR | ED | 0.95 | ED | dua-duanya salah |
| 527 | CE0B3952 | OP | OP | 0.95 | OP | dua-duanya benar |
| 528 | FF798323 | OP | OP | 0.95 | OP | dua-duanya benar |
| 529 | E8236257 | OP | OP | 0.95 | OP | dua-duanya benar |
| 530 | 00169888 | OP | OP | 0.95 | OP | dua-duanya benar |
| 531 | 6D9CF7B7 | MR | MR | 0.95 | MR | dua-duanya benar |
| 532 | 1DB5B1EA | MR | MR | 0.95 | MR | dua-duanya benar |
| 533 | 9BCB3402 | ED | ED | 0.95 | ED | dua-duanya benar |
| 534 | EFC1F0DE | ED | ED | 0.95 | ED | dua-duanya benar |
| 535 | D6A25530 | ED | ED | 0.95 | ED | dua-duanya benar |
| 536 | 2F618E3F | ED | ED | 0.95 | ED | dua-duanya benar |
| 537 | 094299AA | OP | OP | 0.95 | OP | dua-duanya benar |
| 538 | 8F43789B | OP | OP | 0.95 | OP | dua-duanya benar |
| 539 | B24C7D23 | MR | MR | 0.95 | MR | dua-duanya benar |
| 540 | 4555F15C | MR | MR | 0.95 | MR | dua-duanya benar |
| 541 | BB4802A3 | MR | MR | 0.95 | MR | dua-duanya benar |
| 542 | 952EE53D | MR | MR | 0.95 | MR | dua-duanya benar |
| 543 | 7F9A8C3A | MR | MR | 0.95 | MR | dua-duanya benar |
| 544 | 159875D8 | MR | MR | 0.95 | MR | dua-duanya benar |
| 545 | 0613B183 | MR | MR | 0.95 | MR | dua-duanya benar |
| 546 | B8F567A6 | MR | MR | 0.95 | MR | dua-duanya benar |
| 547 | CA79FF75 | MR | MR | 0.95 | MR | dua-duanya benar |
| 548 | D9B11DF5 | OP | OP | 0.95 | OP | dua-duanya benar |
| 549 | 427AB305 | OP | OP | 0.95 | OP | dua-duanya benar |
| 550 | 4CC6553D | ED | ED | 0.95 | ED | dua-duanya benar |
| 551 | 56E3F65C | ED | ED | 0.95 | ED | dua-duanya benar |
| 552 | FBA1EE62 | ED | ED | 0.95 | ED | dua-duanya benar |
| 553 | 92633367 | SO | SO | 0.95 | SO | dua-duanya benar |
| 554 | 11D975CE | SO | SO | 0.95 | SO | dua-duanya benar |
| 555 | CA568F3C | SO | SO | 0.95 | SO | dua-duanya benar |
| 556 | E2F06F4E | SO | SO | 0.95 | SO | dua-duanya benar |
| 557 | 815A65E5 | SO | SO | 0.95 | SO | dua-duanya benar |
| 558 | A2DC2DE7 | OP | MR | 0.95 | MR | dua-duanya salah |
| 559 | 001671B7 | OP | OP | 0.95 | OP | dua-duanya benar |
| 560 | D2D78EB2 | MR | MR | 0.95 | MR | dua-duanya benar |
| 561 | 624FA0A5 | MR | MR | 0.95 | MR | dua-duanya benar |
| 562 | 19905CFF | MR | MR | 0.95 | MR | dua-duanya benar |
| 563 | C811C97C | MR | MR | 0.95 | MR | dua-duanya benar |
| 564 | 3D99797D | MR | MR | 0.95 | MR | dua-duanya benar |
| 565 | 7A5E2169 | MR | MR | 0.95 | MR | dua-duanya benar |
| 566 | 0670600C | MR | MR | 0.95 | MR | dua-duanya benar |
| 567 | 0AC5F5F2 | SO | SO | 0.95 | SO | dua-duanya benar |
| 568 | B1D635BC | SO | SO | 0.95 | SO | dua-duanya benar |
| 569 | 5CEE121D | SO | SO | 0.95 | SO | dua-duanya benar |
| 570 | 7CF343FA | SO | SO | 0.95 | SO | dua-duanya benar |
| 571 | 3CC174C1 | SO | OP | 0.95 | OP | dua-duanya salah |
| 572 | 0A4905B6 | SO | SO | 0.95 | SO | dua-duanya benar |
| 573 | 85415ABF | SO | SO | 0.95 | SO | dua-duanya benar |
| 574 | 8F764D3B | SO | SO | 0.95 | SO | dua-duanya benar |
| 575 | 13583633 | SO | SO | 0.95 | SO | dua-duanya benar |
| 576 | 7A3E2C95 | SO | ED | 0.95 | ED | dua-duanya salah |
| 577 | E07E19EC | SO | SO | 0.95 | SO | dua-duanya benar |
| 578 | 652A212F | SO | SO | 0.95 | SO | dua-duanya benar |
| 579 | 5BB2701E | SO | OP | 0.95 | OP | dua-duanya salah |
| 580 | C253FD74 | MR | MR | 0.95 | MR | dua-duanya benar |
| 581 | 217341DB | MR | MR | 0.95 | MR | dua-duanya benar |
| 582 | 9C9F5AEB | MR | MR | 0.95 | MR | dua-duanya benar |
| 583 | 43F498F2 | ED | ED | 0.95 | ED | dua-duanya benar |
| 584 | 0CA1E69C | ED | ED | 0.95 | ED | dua-duanya benar |
| 585 | D249B43A | ED | ED | 0.95 | ED | dua-duanya benar |
| 586 | AFE4B21F | ED | ED | 0.95 | ED | dua-duanya benar |
| 587 | 05445D03 | SO | SO | 0.95 | SO | dua-duanya benar |
| 588 | D61409B0 | SO | SO | 0.95 | SO | dua-duanya benar |
| 589 | B2C00588 | SO | SO | 0.95 | SO | dua-duanya benar |
| 590 | B53260EF | SO | ED | 0.95 | SO | diperbaiki |
| 591 | 58E4211D | SO | SO | 0.95 | SO | dua-duanya benar |
| 592 | 061EF3B3 | SO | OP | 0.95 | OP | dua-duanya salah |
| 593 | 5D032E07 | SO | SO | 0.95 | SO | dua-duanya benar |
| 594 | 4EF891CE | ED | ED | 0.95 | ED | dua-duanya benar |
| 595 | 8982B050 | SO | SO | 0.95 | SO | dua-duanya benar |
| 596 | 14F36800 | SO | SO | 0.95 | SO | dua-duanya benar |
| 597 | 9438A850 | FN | FN | 0.95 | FN | dua-duanya benar |
| 598 | B4DC6B7B | FN | MR | 0.95 | MR | dua-duanya salah |
| 599 | 20CFE929 | FN | FN | 0.95 | FN | dua-duanya benar |
| 600 | 8CACDEBB | ED | ED | 0.96 | ED | dua-duanya benar |
| 601 | 74CA4F7D | ED | ED | 0.96 | ED | dua-duanya benar |
| 602 | D6DA9727 | SO | SO | 0.96 | SO | dua-duanya benar |
| 603 | 4FDE7BF2 | SO | SO | 0.96 | SO | dua-duanya benar |
| 604 | FB5F8942 | MR | MR | 0.96 | MR | dua-duanya benar |
| 605 | B4154E2F | MR | MR | 0.96 | MR | dua-duanya benar |
| 606 | CE4DB858 | OP | OP | 0.96 | OP | dua-duanya benar |
| 607 | B32FFDE1 | SO | SO | 0.96 | SO | dua-duanya benar |
| 608 | D51D6957 | SO | ED | 0.96 | ED | dua-duanya salah |
| 609 | E5125BC8 | OP | OP | 0.96 | OP | dua-duanya benar |
| 610 | C73E8E3C | ED | ED | 0.96 | ED | dua-duanya benar |
| 611 | 046EA8D8 | OP | OP | 0.96 | OP | dua-duanya benar |
| 612 | 96949209 | OP | MR | 0.96 | MR | dua-duanya salah |
| 613 | 13B78D5C | ED | ED | 0.96 | ED | dua-duanya benar |
| 614 | 360B7EC9 | ED | ED | 0.96 | ED | dua-duanya benar |
| 615 | 049BD37A | ED | ED | 0.96 | ED | dua-duanya benar |
| 616 | 815A5587 | FN | FN | 0.96 | FN | dua-duanya benar |
| 617 | DC1BB8DF | FN | MR | 0.96 | MR | dua-duanya salah |
| 618 | 38FCD39F | SO | SO | 0.96 | SO | dua-duanya benar |
| 619 | 478FAD13 | SO | SO | 0.96 | SO | dua-duanya benar |
| 620 | E4C221E6 | FN | MR | 0.96 | MR | dua-duanya salah |
| 621 | 77A0D489 | OP | OP | 0.96 | OP | dua-duanya benar |
| 622 | 4586C5F4 | FN | MR | 0.96 | MR | dua-duanya salah |
| 623 | 0FD3E219 | FN | FN | 0.96 | FN | dua-duanya benar |
| 624 | 073C0136 | FN | MR | 0.96 | MR | dua-duanya salah |
| 625 | B1FDBA36 | FN | MR | 0.96 | MR | dua-duanya salah |
| 626 | E602C564 | FN | FN | 0.96 | FN | dua-duanya benar |
| 627 | 4A703D1D | FN | FN | 0.96 | FN | dua-duanya benar |
| 628 | 2EFBE1B2 | SO | SO | 0.96 | SO | dua-duanya benar |
| 629 | F82BC66C | MR | FN | 0.96 | FN | dua-duanya salah |
| 630 | 33C961EE | MR | MR | 0.96 | MR | dua-duanya benar |
| 631 | B7377205 | OP | OP | 0.96 | OP | dua-duanya benar |
| 632 | CEF1F3BD | MR | MR | 0.96 | MR | dua-duanya benar |
| 633 | 356FAD64 | OP | SO | 0.96 | SO | dua-duanya salah |
| 634 | A22E03FF | FN | MR | 0.96 | MR | dua-duanya salah |
| 635 | 066C14BF | FN | FN | 0.96 | FN | dua-duanya benar |
| 636 | 11D64E88 | FN | MR | 0.96 | MR | dua-duanya salah |
| 637 | 1282BD0F | ED | ED | 0.96 | ED | dua-duanya benar |
| 638 | 08A06D2A | OP | OP | 0.96 | OP | dua-duanya benar |
| 639 | 89C1DCFC | ED | ED | 0.96 | ED | dua-duanya benar |
| 640 | 39E649A0 | ED | ED | 0.96 | ED | dua-duanya benar |
| 641 | 9ABC3565 | FN | FN | 0.96 | FN | dua-duanya benar |
| 642 | 491F713A | ED | ED | 0.96 | ED | dua-duanya benar |
| 643 | 5A8AAFA2 | FN | MR | 0.96 | MR | dua-duanya salah |
| 644 | 51F6B177 | SO | ED | 0.96 | ED | dua-duanya salah |
| 645 | DBE635E4 | OP | OP | 0.96 | OP | dua-duanya benar |
| 646 | D80106FB | FN | MR | 0.96 | MR | dua-duanya salah |
| 647 | 61E30ED6 | SO | SO | 0.96 | SO | dua-duanya benar |
| 648 | 26A30360 | FN | MR | 0.96 | MR | dua-duanya salah |
| 649 | E7AF9F63 | FN | FN | 0.96 | FN | dua-duanya benar |
| 650 | BE39846E | MR | MR | 0.96 | MR | dua-duanya benar |
| 651 | AEB8910B | SO | SO | 0.96 | SO | dua-duanya benar |
| 652 | 4CDA8431 | OP | OP | 0.96 | OP | dua-duanya benar |
| 653 | FF1B8338 | MR | MR | 0.96 | MR | dua-duanya benar |
| 654 | 88E910DC | MR | FN | 0.96 | FN | dua-duanya salah |
| 655 | E7600FF0 | MR | MR | 0.96 | MR | dua-duanya benar |
| 656 | 88CC4278 | MR | MR | 0.96 | MR | dua-duanya benar |
| 657 | 22202B7A | MR | MR | 0.96 | MR | dua-duanya benar |
| 658 | A0D86103 | MR | MR | 0.96 | MR | dua-duanya benar |
| 659 | 45616EB7 | MR | MR | 0.96 | MR | dua-duanya benar |
| 660 | F801AB4E | OP | MR | 0.96 | MR | dua-duanya salah |
| 661 | 43CADF71 | OP | OP | 0.96 | OP | dua-duanya benar |
| 662 | 9FCF00DB | OP | OP | 0.96 | OP | dua-duanya benar |
| 663 | 305BAF0B | MR | MR | 0.96 | MR | dua-duanya benar |
| 664 | A7AF2785 | SO | SO | 0.96 | SO | dua-duanya benar |
| 665 | 25A8FCE9 | MR | MR | 0.96 | MR | dua-duanya benar |
| 666 | 0AA8C43F | SO | SO | 0.96 | SO | dua-duanya benar |
| 667 | 34313BF2 | SO | SO | 0.96 | SO | dua-duanya benar |
| 668 | 38E04593 | SO | SO | 0.96 | SO | dua-duanya benar |
| 669 | F0EF6B0D | SO | SO | 0.96 | SO | dua-duanya benar |
| 670 | 824430AC | MR | MR | 0.96 | MR | dua-duanya benar |
| 671 | B87FED04 | SO | SO | 0.96 | SO | dua-duanya benar |
| 672 | 23821376 | SO | SO | 0.96 | SO | dua-duanya benar |
| 673 | 4A1287DE | SO | SO | 0.96 | SO | dua-duanya benar |
| 674 | 0DE8B298 | SO | SO | 0.96 | SO | dua-duanya benar |
| 675 | DE9483B6 | SO | SO | 0.96 | SO | dua-duanya benar |
| 676 | 049DEEF7 | MR | MR | 0.96 | MR | dua-duanya benar |
| 677 | 97002CA9 | MR | MR | 0.96 | MR | dua-duanya benar |
| 678 | 6BB067E1 | MR | MR | 0.96 | MR | dua-duanya benar |
| 679 | 617837FF | SO | SO | 0.96 | SO | dua-duanya benar |
| 680 | 2426F7EA | MR | MR | 0.96 | MR | dua-duanya benar |
| 681 | B7737317 | SO | SO | 0.96 | SO | dua-duanya benar |
| 682 | F57D11BD | SO | SO | 0.96 | SO | dua-duanya benar |
| 683 | BFC37C64 | SO | SO | 0.96 | SO | dua-duanya benar |
| 684 | 4EFFA955 | SO | SO | 0.96 | SO | dua-duanya benar |
| 685 | D3BE4586 | MR | MR | 0.96 | MR | dua-duanya benar |
| 686 | 909FE0F2 | SO | SO | 0.96 | SO | dua-duanya benar |
| 687 | 1BA639DF | SO | SO | 0.96 | SO | dua-duanya benar |
| 688 | 30013B0A | ED | ED | 0.96 | ED | dua-duanya benar |
| 689 | 58EFEBE0 | SO | SO | 0.96 | SO | dua-duanya benar |
| 690 | DF03382D | SO | SO | 0.96 | SO | dua-duanya benar |
| 691 | E8A2758F | ED | ED | 0.96 | ED | dua-duanya benar |
| 692 | 99249978 | ED | ED | 0.96 | ED | dua-duanya benar |
| 693 | 6EB21851 | SO | SO | 0.96 | SO | dua-duanya benar |
| 694 | 2229FCA2 | FN | FN | 0.96 | FN | dua-duanya benar |
| 695 | 61CAE45A | FN | FN | 0.96 | FN | dua-duanya benar |
| 696 | 6531445D | MR | MR | 0.96 | MR | dua-duanya benar |
| 697 | ACD1DDEA | MR | MR | 0.96 | MR | dua-duanya benar |
| 698 | 4202B280 | SO | SO | 0.96 | SO | dua-duanya benar |
| 699 | D6657C94 | MR | MR | 0.96 | MR | dua-duanya benar |
| 700 | F3BEF44D | MR | MR | 0.96 | MR | dua-duanya benar |
| 701 | 672AD5E5 | SO | SO | 0.96 | SO | dua-duanya benar |
| 702 | 4CF97A79 | SO | SO | 0.96 | SO | dua-duanya benar |
| 703 | 86271CE2 | SO | OP | 0.96 | OP | dua-duanya salah |
| 704 | 61C3E13F | MR | MR | 0.96 | MR | dua-duanya benar |
| 705 | 65E7DDBB | MR | MR | 0.96 | MR | dua-duanya benar |
| 706 | E3312406 | ED | ED | 0.96 | ED | dua-duanya benar |
| 707 | C02D86A8 | ED | ED | 0.96 | ED | dua-duanya benar |
| 708 | B07B2C4B | SO | SO | 0.96 | SO | dua-duanya benar |
| 709 | 5B03E130 | ED | ED | 0.96 | ED | dua-duanya benar |
| 710 | F9F62E63 | ED | ED | 0.96 | ED | dua-duanya benar |
| 711 | 60790843 | ED | ED | 0.96 | ED | dua-duanya benar |
| 712 | A6BB0728 | ED | ED | 0.96 | ED | dua-duanya benar |
| 713 | 5B78D40D | SO | SO | 0.96 | SO | dua-duanya benar |
| 714 | 0872304B | SO | OP | 0.96 | OP | dua-duanya salah |
| 715 | 94540C35 | ED | ED | 0.96 | ED | dua-duanya benar |
| 716 | 09F0695B | MR | MR | 0.96 | MR | dua-duanya benar |
| 717 | 83F426AE | MR | MR | 0.96 | MR | dua-duanya benar |
| 718 | 133E0761 | ED | ED | 0.96 | ED | dua-duanya benar |
| 719 | 253731BB | FN | FN | 0.97 | FN | dua-duanya benar |
| 720 | 2D7ED96C | OP | OP | 0.97 | OP | dua-duanya benar |
| 721 | DC79FBFF | ED | ED | 0.97 | ED | dua-duanya benar |
| 722 | 48C5F93F | ED | ED | 0.97 | ED | dua-duanya benar |
| 723 | F15D46D5 | FN | FN | 0.97 | FN | dua-duanya benar |
| 724 | 41F9B5A4 | FN | FN | 0.97 | FN | dua-duanya benar |
| 725 | 9915CEA3 | MR | MR | 0.97 | MR | dua-duanya benar |
| 726 | 0FB33F13 | FN | FN | 0.97 | FN | dua-duanya benar |
| 727 | 48AE2CE4 | SO | SO | 0.97 | SO | dua-duanya benar |
| 728 | C1EEEDAC | MR | MR | 0.97 | MR | dua-duanya benar |
| 729 | 1D8E64FC | MR | MR | 0.97 | MR | dua-duanya benar |
| 730 | 480923CA | OP | FN | 0.97 | FN | dua-duanya salah |
| 731 | A90BB81E | OP | OP | 0.97 | OP | dua-duanya benar |
| 732 | 7E894249 | SO | SO | 0.97 | SO | dua-duanya benar |
| 733 | FD9DF5F2 | ED | FN | 0.97 | FN | dua-duanya salah |
| 734 | C92E5D6F | ED | ED | 0.97 | ED | dua-duanya benar |
| 735 | E0760049 | ED | ED | 0.97 | ED | dua-duanya benar |
| 736 | 7FACE83F | ED | FN | 0.97 | FN | dua-duanya salah |
| 737 | B102AFFE | ED | ED | 0.97 | ED | dua-duanya benar |
| 738 | FA3C8977 | ED | ED | 0.97 | ED | dua-duanya benar |
| 739 | 89815852 | FN | FN | 0.97 | FN | dua-duanya benar |
| 740 | 4F87FBCC | ED | ED | 0.97 | ED | dua-duanya benar |
| 741 | 21D59590 | SO | SO | 0.97 | SO | dua-duanya benar |
| 742 | 5ED52168 | SO | ED | 0.97 | ED | dua-duanya salah |
| 743 | 6A3D4457 | OP | ED | 0.97 | ED | dua-duanya salah |
| 744 | 803DD97B | SO | SO | 0.97 | SO | dua-duanya benar |
| 745 | 4665EDD8 | SO | SO | 0.97 | SO | dua-duanya benar |
| 746 | 1761899F | ED | ED | 0.97 | ED | dua-duanya benar |
| 747 | 755AEAFF | ED | ED | 0.97 | ED | dua-duanya benar |
| 748 | 9654B2EB | FN | MR | 0.97 | MR | dua-duanya salah |
| 749 | B224EB83 | ED | ED | 0.97 | ED | dua-duanya benar |
| 750 | BE23A637 | FN | FN | 0.97 | FN | dua-duanya benar |
| 751 | D5EA197F | ED | ED | 0.97 | ED | dua-duanya benar |
| 752 | 18E385F4 | MR | MR | 0.97 | MR | dua-duanya benar |
| 753 | 6A3B7310 | OP | OP | 0.97 | OP | dua-duanya benar |
| 754 | 94E18024 | ED | ED | 0.97 | ED | dua-duanya benar |
| 755 | 92315ACF | OP | SO | 0.97 | SO | dua-duanya salah |
| 756 | 63916FD4 | ED | ED | 0.97 | ED | dua-duanya benar |
| 757 | 1D00AB6B | ED | ED | 0.97 | ED | dua-duanya benar |
| 758 | 1736B3FE | FN | FN | 0.97 | FN | dua-duanya benar |
| 759 | A7BD43BA | FN | FN | 0.97 | FN | dua-duanya benar |
| 760 | 463F247A | FN | FN | 0.97 | FN | dua-duanya benar |
| 761 | 4459E059 | FN | FN | 0.97 | FN | dua-duanya benar |
| 762 | 2C70F8C0 | SO | SO | 0.97 | SO | dua-duanya benar |
| 763 | 688F13A8 | FN | FN | 0.97 | FN | dua-duanya benar |
| 764 | 425283CD | FN | FN | 0.97 | FN | dua-duanya benar |
| 765 | EB76ED0D | ED | ED | 0.97 | ED | dua-duanya benar |
| 766 | B94EEE72 | OP | OP | 0.97 | OP | dua-duanya benar |
| 767 | 4307AD15 | OP | OP | 0.97 | OP | dua-duanya benar |
| 768 | 129BCED3 | ED | ED | 0.97 | ED | dua-duanya benar |
| 769 | 850997ED | FN | FN | 0.97 | FN | dua-duanya benar |

Data lengkap ada di `hybrid_per_tiket.csv`.