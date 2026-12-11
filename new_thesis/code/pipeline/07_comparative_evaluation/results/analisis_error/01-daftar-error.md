# Daftar tiket yang salah diklasifikasi (N = 1000)

Sumber: file prediksi S1–S4. Kolom S1–S4 berisi departemen tebakan tiap skenario; **tebal** = salah.

## Ringkasan jumlah error

| Skenario | Benar | Salah | Akurasi |
|---|---|---|---|
| S1 | 756 | 244 | 75.6% |
| S2 | 747 | 253 | 74.7% |
| S3 | 739 | 261 | 73.9% |
| S4 | 750 | 250 | 75.0% |

## Error S4 (MAS) menurut sumber: 250 tiket

| Jenis | Arti | Jumlah | % |
|---|---|---|---|
| intrinsic | S2, S3, S4 sama-sama salah (keluhan memang ambigu) | 211 | 84.4% |
| chaining | S3 benar tapi S4 salah (informasi hilang saat estafet Agen 1 → Agen 2) | 23 | 9.2% |
| retrieval | S2 benar, S3 dan S4 salah (konteks handbook justru mengecoh) | 16 | 6.4% |

Dari 250 error S4, 144 juga salah di S1, dan 133 salah di keempat skenario.

## Matriks kebingungan S4 (baris = benar, kolom = tebakan)

| Benar \ Tebakan | ED | OP | FN | MR | SO |
|---|---|---|---|---|---|
| ED | 183 | 5 | 7 | 0 | 5 |
| OP | 15 | 149 | 2 | 7 | 27 |
| FN | 6 | 10 | 128 | 56 | 0 |
| MR | 1 | 22 | 37 | 136 | 4 |
| SO | 16 | 24 | 1 | 5 | 154 |

Pasangan salah terbanyak: FN→MR (56), MR→FN (37), OP→SO (27), SO→OP (24), MR→OP (22), SO→ED (16).

## Daftar lengkap tiket yang salah di S4

Diurutkan per pasangan (benar → tebakan S4). Conf = confidence S4.

| # | ID (8 awal) | Benar | S1 | S2 | S3 | S4 | Conf | Jenis | Kategori portal | Keluhan |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 8502C486 | ED | ED | ED | **FN** | **FN** | 0.72 | retrieval | Electricity Usage | Excuse me sir, i would like to ask my electric city usage until today because in my boarder portal hasn't been updated. Thank You. |
| 2 | 6D3B1710 | ED | ED | **FN** | **FN** | **FN** | 0.93 | intrinsic | Building Facilities | Selamat pagi pak. Saya mau request Pemakaian listrik dari tanggal 31 Januari - 17 Februari . Terima kasih |
| 3 | C8871A61 | ED | **FN** | **FN** | **FN** | **FN** | 0.93 | intrinsic | Electricity Usage | Kak saya minta data rincian listrik di bulan mei-juni (nanti titip di fo aj ya kak) |
| 4 | E726AAD3 | ED | ED | **FN** | ED | **FN** | 0.95 | chaining | Electricity Usage | Selamat malam, saya Jane dari kamar [KAMAR_ANONIM].30. Saya ingin meminta perincian pemakaian listrik periode awal Februari 2023 hingga hari ini. terima kasih |
| 5 | 66A096DF | ED | ED | ED | **FN** | **FN** | 0.95 | retrieval | Electricity Usage | Minta rincian pemakaian listrik nov des |
| 6 | 7FACE83F | ED | ED | **FN** | **FN** | **FN** | 0.95 | intrinsic | Building Facilities | halo, bole minta rincian pemakaian listrik bulan ga ya? |
| 7 | FD9DF5F2 | ED | **FN** | **FN** | **FN** | **FN** | 0.95 | intrinsic | Electricity Usage | Halo kak saya merasa bahwa pada bulan Juni saya tidak memakai listrik sebanyak ini, apakah saya bisa mendapatkan rincian pemakaian listrik? Terima kasih |
| 8 | 50D9A7EC | ED | **OP** | **OP** | **OP** | **OP** | 0.30 | intrinsic | AC Service | Tesgdfhhgddbgeeghjgnfbdhehehehehehs |
| 9 | C77B4AE8 | ED | **OP** | **OP** | **OP** | **OP** | 0.50 | intrinsic | Electricity Usage | Selamat pagi, apakah pesan saya yang sebelumnya masuk? Terima kasih. |
| 10 | ADA61F4B | ED | **OP** | **OP** | ED | **OP** | 0.88 | chaining | Electricity Usage | Halo kak, buat yang feedback sebelumnya besok saya WFO tetapi ada adek saya di kamar [KAMAR_ANONIM] bisa di titipkan di adek saya di kamar |
| 11 | E93E866F | ED | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Telephone Signal | [KAMAR_ANONIM]- masuk sebelah kanan wifinya gk ada koneksi internet |
| 12 | 973CFB14 | ED | **OP** | **OP** | **OP** | **OP** | 0.96 | intrinsic | Others | sampai sekarang fasilitas internetnya belum bisa padahal sudah 2 minggu setelah pemasangan internet namun masih tidak bisa digunakan, dan terdapat lampu merah k… |
| 13 | 768045BC | ED | **OP** | **SO** | **OP** | **SO** | 0.50 | intrinsic | Room Maintenance | saya berada dikamar [KAMAR_ANONIM] ini dan tanggal 3 jam 10-11 pagi gitu pak. terima kasih |
| 14 | 08D7BC97 | ED | **OP** | ED | ED | **SO** | 0.62 | chaining | Building Facilities | kak apakah barang barang ini boleh dipindahkan? karena sangat mengganggu dan baunya tidak enak, saya juga lagi jemur pakaian di sana takutnya jadi bau juga, moh… |
| 15 | DA2A403E | ED | ED | ED | **SO** | **SO** | 0.65 | retrieval | Building Facilities | Selamat siang pak. Jadi, saya cuci dan jempur sepatu hari selasa sore, di ujung lorong dekat toilet. Kemarin malam saat saya mau ambil sepatu saja, sepatu saya … |
| 16 | C46BA723 | ED | **OP** | **SO** | **SO** | **SO** | 0.78 | intrinsic | Others | Saya sedang dalam masa magang (tepatnya di Agency Iklan) sehingga akan ada proses shooting hingga jam >24.00, apa bisa izin untuk masuk ke area BSQ pada jam itu… |
| 17 | F83A7E7F | ED | **OP** | **SO** | **SO** | **SO** | 0.90 | intrinsic | Building Facilities | Selamat siang, saya ingin bertanya kenapa teko air saya yang berada di pantry di buang sama pihak management. |
| 18 | 6F556A6E | FN | **OP** | **SO** | **ED** | **ED** | 0.75 | intrinsic | Others | kemarin flazz saya hilang lalu saya mau masuk ke dalam tower boys tanpa tapping id card lalu satpam yang bernama ASEP DWI menahan saya secara keras dan membenta… |
| 19 | 4815A68D | FN | **OP** | **ED** | **ED** | **ED** | 0.75 | intrinsic | Room Payment and Due Date | pagi pak/bu, saya mau nanya dong kok ac & wifi kamar [KAMAR_ANONIM] mati ya dan gabisa nyala? soalnya saya udah bayar, mau mastiin aja ini bukan karena saya bel… |
| 20 | EE575CCA | FN | **ED** | **ED** | **ED** | **ED** | 0.82 | intrinsic | Others | beberapa hari yang lalu saya ada kehilangan skop sampah warna biru di lantai 14. saya mengira ada yang minjam jd saya biarkan dulu tp sdh berapa hari ini barang… |
| 21 | FBF00788 | FN | **ED** | **ED** | **ED** | **ED** | 0.85 | intrinsic | Electricity Bill | Permisi pak gimana kabar [KAMAR_ANONIM] udah dibenerin pak? Soalnya sebelum 26 maret. Nanti listrik saya dimatikan tanpa alasan loh pak. Tolong dikonfirmasi sec… |
| 22 | B1D32085 | FN | **ED** | **ED** | **ED** | **ED** | 0.95 | intrinsic | Others | tlg d service / bersihin tkutny brjamu acny krang dingin utk wktu bsa bsok - jumat d kamar [KAMAR_ANONIM] tx |
| 23 | 175F584A | FN | **ED** | **ED** | **ED** | **ED** | 0.95 | intrinsic | Security Deposit | Kunci laci di lemari bagian bawah hilang, saya ingin ganti |
| 24 | DA84F54E | FN | FN | **MR** | **MR** | **MR** | 0.62 | intrinsic | Others | Selamat malam kak. Saya (Jocelyn - [NIM_ANONIM]- [KAMAR_ANONIM].08) ingin pause/ cuti kamar [KAMAR_ANONIM] bulam September. Prosedurnya bagaimana yah kak ? |
| 25 | 49403248 | FN | FN | **MR** | **MR** | **MR** | 0.62 | intrinsic | Others | Ingin bertanya sisa jatah di Binus Square berapa lama ya (masih bisa dipakai tinggal berapa lama)? Terimakasih |
| 26 | CA3EDCF5 | FN | FN | **MR** | **MR** | **MR** | 0.62 | intrinsic | Room Payment and Due Date | Kak saya mau freeze untuk bulan agustus sekarang saya udah balik ke daerah asal saya |
| 27 | 7597F7EB | FN | FN | **MR** | **MR** | **MR** | 0.65 | intrinsic | Room Payment and Due Date | Tanggal kontraknya abis kapan ya ? |
| 28 | 7D0B4547 | FN | **OP** | **MR** | **MR** | **MR** | 0.68 | intrinsic | Others | Bu desi ini temen aku rena jadinya check in bulan september,bisa ga bu? |
| 29 | 79847890 | FN | FN | **MR** | **MR** | **MR** | 0.68 | intrinsic | Others | Selamat pagi ka, saya mau ngefreeze kamar [KAMAR_ANONIM] bulan juli dan agustus dikarenakan saya pulang ke rumah. Terima kasih. |
| 30 | 32834FBB | FN | FN | **MR** | **MR** | **MR** | 0.68 | intrinsic | Room Payment and Due Date | Selamat siang kak, Saya ingin mengajukan freeze untuk durasi tinggal saya di Binus Square. Setelah berkomunikasi dengan nomor WhatsApp dari Finance, saya memili… |
| 31 | 4B851B0F | FN | FN | FN | **MR** | **MR** | 0.72 | retrieval | Room Payment and Due Date | Halo saya Ruth Destiny, saya check in di BINUS Square pada 5 Maret 2022 lalu setelah dana dibekukan selama pandemi. Saya sudah menyewa setahun, jadi saya ingin … |
| 32 | B5CA3494 | FN | FN | **MR** | **MR** | **MR** | 0.72 | intrinsic | Room Payment and Due Date | Selamat malam, untuk pembayaran promo 2 tahun gratis 5 bulan, paling lambat kapan ya? terima kasih sebelumnya. |
| 33 | A3D4AB0B | FN | **MR** | FN | FN | **MR** | 0.72 | chaining | Others | Sore. Saya mau ganti metode pemabayaran dri promo 1 tahun gratis 2 bulan jadi no promo bisa ga yah? |
| 34 | E2DEC39A | FN | **OP** | **OP** | **OP** | **MR** | 0.72 | intrinsic | Security Deposit | halo, sehubungan dengan kofid, saya blm pernah ke binus square lagi. dan barang saya masih disana, saya juga blm bayar semasa kofid. jadi mau nanya aja barang s… |
| 35 | A431AFCF | FN | FN | **MR** | **MR** | **MR** | 0.75 | intrinsic | Room Payment and Due Date | Saya kan dulu pulang kembali ke rumah karena kuliah diubah menjadi online dan kuota kamar [KAMAR_ANONIM] di freeze. Sekarang saya sudah check-in kembali dan ing… |
| 36 | 49253778 | FN | **MR** | **MR** | **MR** | **MR** | 0.76 | intrinsic | Room Payment and Due Date | Saya tadi malam coba transfer ke 000602101660550 untuk renewal room [KAMAR_ANONIM] nya gak bisa dan tidak terdaftar. Jadi untuk renewal nya gimana ya? Soalnya t… |
| 37 | CD81E2F6 | FN | **OP** | **ED** | **MR** | **MR** | 0.78 | intrinsic | Others | Permisi, saya Gerry Nurimba dari [KAMAR_ANONIM] 25. Teman saya Mikaelkimiko sudah meniggalkan kamar [KAMAR_ANONIM] sepertinya belum mengembalikan kunci kamar [K… |
| 38 | FD6FD0BE | FN | FN | FN | FN | **MR** | 0.78 | chaining | Others | Selamat malam, saya ingin melakukan perpanjangan 2 bulan lagi Juli-Agustus karena kmarin saya sudah membayar smpai bulan juli. Namun mengingat orang tua saya be… |
| 39 | 5D40FA04 | FN | **MR** | FN | **MR** | **MR** | 0.78 | retrieval | Room Payment and Due Date | Selamat Sore, Boleh minta bantuannya untuk mengecek dana saya sekarang yang ada di BS? Karena sebelumnya saya freeze di semester lalu. Saya barusan juga menelpo… |
| 40 | AA3C4586 | FN | FN | **MR** | FN | **MR** | 0.78 | chaining | Others | hallo , saya mau nanya dong kalo co bln september . dana buln september- januari nya hangus ga ya? |
| 41 | 100EEA83 | FN | FN | **MR** | **MR** | **MR** | 0.80 | intrinsic | Room Payment and Due Date | Selamat siang, saya ingin bertanya. Sisa masa waktu saya sampai tanggal berapa? |
| 42 | A6B78927 | FN | FN | **MR** | **Marketing Department** | **MR** | 0.82 | intrinsic | Security Deposit | Dear Finance Department, Saya Brenda dari kamar [KAMAR_ANONIM], saya ingin melakukan checkout dan hold deposit saya karena untuk semester depan saya akan mengik… |
| 43 | 879F08E0 | FN | FN | FN | FN | **MR** | 0.82 | chaining | Security Deposit | Selamat sore kak. Clarissa bulan depan balik pulang ke rumah kak, jadi tidak tinggal di BSQ lagi karena situasi sekarang. Jadi untuk pembayaran bulan 8 bisa di … |
| 44 | EDA98DC9 | FN | FN | **MR** | **MR** | **MR** | 0.82 | intrinsic | Others | Halo saya Arif Musadi dari kamar [KAMAR_ANONIM] 0802 saya ingin bertanya masa lama tinggal saya berapa lama lagi ya? Dan tanggal berapa ya masa habisnya? |
| 45 | 781BCFBA | FN | FN | **MR** | **MR** | **MR** | 0.82 | intrinsic | Room Payment and Due Date | Selamat siang kak. Nama saya Deni Muhamad Akbar, NIM [NIM_ANONIM] Kamar [KAMAR_ANONIM].08. Izin bertanya, untuk durasi saya di binus square sampe kapan ya? Teri… |
| 46 | 0C29E2FD | FN | FN | **MR** | **MR** | **MR** | 0.82 | intrinsic | Room Payment and Due Date | Dear Finance, Saya ingin bertanya untuk deadline pembayaran early bird kamar [KAMAR_ANONIM] periode 1 tahun ( Bayar 1 tahun gratis 3 bulan) apakah pada akhir bu… |
| 47 | 07763D35 | FN | FN | **MR** | **MR** | **MR** | 0.82 | intrinsic | Room Payment and Due Date | halo selamat sore… saya ingin menanyakan mengenai batas kontrak kamar [KAMAR_ANONIM] di binus square… kira-kira batas waktu kontraknya selesainya kapan ya? teri… |
| 48 | B2D9067B | FN | FN | **MR** | **MR** | **MR** | 0.82 | intrinsic | Room Payment and Due Date | selamat pagi kak, aku mau tanya kalo pembayaran aku untuk perpanjangan sampe bulan agustus kira kira bisa ga ya kak? soalnya aku masi ngga tau lanjut atau tidak… |
| 49 | 614FAD7B | FN | FN | **MR** | **MR** | **MR** | 0.84 | intrinsic | Room Payment and Due Date | Dear tim finance binus square, saya ingin bertanya berapa sisa bulan yang saya miliki dan kapan saya harus checkout dri kamar [KAMAR_ANONIM] ingin pindah dari b… |
| 50 | 4235B592 | FN | **MR** | **MR** | **MR** | **MR** | 0.85 | intrinsic | Others | Karena program 3 1 yang dimulai Maret 2016, saya akan internship di Bandung selama 1 tahun. Setelah selesai internship saya ingin kembali ke Binus Square, jadi … |
| 51 | 5F47B2D1 | FN | FN | **MR** | **MR** | **MR** | 0.85 | intrinsic | Room Payment and Due Date | Selamat malam, saya ingin bertanya perihal due date untuk kamar [KAMAR_ANONIM] itu tanggal berapa dan untuk renewal kamar [KAMAR_ANONIM] prosesnya bagaimana dan… |
| 52 | 0F247C5D | FN | FN | **MR** | **MR** | **MR** | 0.85 | intrinsic | Others | selamat siang saya mau tanya, saya ingin mengambil payment "early Bird" untuk kamar [KAMAR_ANONIM] standart tp waktu itu saya baca batas pembayarannya 10 juni d… |
| 53 | 4A09BF33 | FN | **MR** | **MR** | **MR** | **MR** | 0.85 | intrinsic | Others | Selamat malam Kak, awal April lalu saya sudah mengisi form untuk check out dr BS pada akhir April serta melampirkan PDP (Pernyataan Dosen Penguji) sebagai bukti… |
| 54 | A22E03FF | FN | FN | **MR** | **MR** | **MR** | 0.85 | intrinsic | Others | saya sudah renewal kamar [KAMAR_ANONIM] selama 1 Tahun. tapi saya rubah ke 4bulan. saya sudah melakukan pembayaran di 11-06-2019. Berarti saya masih termasuk Ea… |
| 55 | 618FCE03 | FN | FN | **MR** | **MR** | **MR** | 0.86 | intrinsic | Room Payment and Due Date | Saya rencana mau lanjut di bs dan mau perpanjang untuk 4 bulan. Rencana mamah saya mau bayar di pertengahan bulan oktober atau akhir oktober apakah bisa? dan ma… |
| 56 | B1FDBA36 | FN | **MR** | **MR** | **MR** | **MR** | 0.86 | intrinsic | Room Payment and Due Date | Mau konfirmasi pembayaran renewal untuk 1 tahun. Sudah saya chat via WA beberapa kali tapi tidak ada balasan |
| 57 | 073C0136 | FN | **MR** | **MR** | **MR** | **MR** | 0.86 | intrinsic | Others | selamat pagi, maaf mengganggu. saya ingin bertanya dong, sebelumnya kan saya sudah confirm untuk out dari BS, terakhir di bulan desember ini. namun, orangtua sa… |
| 58 | 57847D1F | FN | FN | FN | FN | **MR** | 0.88 | chaining | Room Payment and Due Date | Hallo saya mau nanya untuk perpanjang kamar [KAMAR_ANONIM] periode januari-april 2018 jatuh tempo pada tanggal 11 desember 2017, apa ada perpanjangan waktu untu… |
| 59 | 4586C5F4 | FN | FN | **MR** | **MR** | **MR** | 0.90 | intrinsic | Others | Halo selamat malam , saya tanggal 10 juni mengisi renewal form , pada saat itu bagian promo nya cuma ada 1 pilihan yaitu no promo , saat itu saya memilih no pro… |
| 60 | 9E2A37F7 | FN | **MR** | **MR** | **MR** | **MR** | 0.90 | intrinsic | Room Payment and Due Date | Halo kak, saya hari ini tanggal 29 desember 2022 checkout ya, tolong room [KAMAR_ANONIM] di freeze ya kak di kamar [KAMAR_ANONIM].01, terus untuk teman boarder … |
| 61 | E4C221E6 | FN | **MR** | **MR** | **MR** | **MR** | 0.92 | intrinsic | Others | kalo mau perpanjang sewa kamar [KAMAR_ANONIM] brp skrng yg per bulanny ? |
| 62 | 70BB4AEB | FN | FN | **MR** | **MR** | **MR** | 0.92 | intrinsic | Room Payment and Due Date | malam kak, unntuk pengajuan renewal formnya kok saya gabisa terus ya kak, setiap mau submit selalu mental terus, sampe akhirnya saya mau submit malam ini gabisa… |
| 63 | 6C294477 | FN | **MR** | **MR** | **MR** | **MR** | 0.92 | intrinsic | Others | Selamat Siang pak, saya mau menanyakan perihal check out. Saya mau menyarankan agar latest checkout nya bukan pada tanggal 18 Agusuts, kalau bisa di akhir bulan… |
| 64 | A38B530D | FN | FN | **MR** | **MR** | **MR** | 0.93 | intrinsic | Room Payment and Due Date | Dear Bapak/Ibu, Mengenai sisa pembayaran untuk renewal kamar [KAMAR_ANONIM] sudah lunas dan diproses oleh marketing. Terima kasih. Regards, Anita |
| 65 | 9654B2EB | FN | FN | **MR** | **MR** | **MR** | 0.93 | intrinsic | Others | maaf mau bertanya saya kmr [KAMAR_ANONIM] sudah membayar hingga desember apakah bisa jika hanya perpanjang sampai januari atau februari saja? karena saya desemb… |
| 66 | 11D64E88 | FN | **MR** | **MR** | **MR** | **MR** | 0.93 | intrinsic | Others | Saya ingin memperpanjang masa tinggal saya di Binus Square dengan periode 1 tahun. Kata marketing saya harus mengisi form Renewal di Boarder Portal, tetapi tida… |
| 67 | B78EA912 | FN | FN | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | Halo kak maaf ganggu waktunya. Saya mau nanya nih, kalau ga salah saya tinggal di BSQ sampai bulan Juni ya, kak? Kalau misalnya mau perpanjang untuk 3 atau 4 bu… |
| 68 | EE0BBBD9 | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | Selamat pagi finance team, saya ingin melakukan renewal untuk bulan maret-agustus, boleh saya tau rincian harga dan detilnya? Terima kasih |
| 69 | 5A8AAFA2 | FN | FN | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | terus yang promo early bird gimana ya ? makasih |
| 70 | CC6E4479 | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | siang saya ingin mengisi exit form untuk cek out dari binus square hari ini mas/mba, sekitar jam 3 |
| 71 | EF367793 | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Security Deposit | Siang, permisi mau tnya ini untuk durasi kamar [KAMAR_ANONIM] aktif sampai tanggal berapa ya? sama nanti kalo mau checkout perlu apa aja. terima kasih sebelumny… |
| 72 | B4DC6B7B | FN | FN | **MR** | **MR** | **MR** | 0.95 | intrinsic | Others | siang ka. saya dan teman sekamar [KAMAR_ANONIM] mau mengajukan permohonan extend tinggal di BS. saat ini saya sudah lulus dan tinggal menunggu wisuda (wisuda ki… |
| 73 | 0AB8143D | FN | FN | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | Selamat Malam Saya Chandra Agata NIM [NIM_ANONIM] kamar [KAMAR_ANONIM].12 Saya mau menanyakan masa tinggal saya di Binus Square itu tanggal berapa berakhir dan … |
| 74 | 57E6379E | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | Selamat siang kak, saya ingin bertanya tentang pembayaran untuk di Binus Square nanti. Sebelumnya saya mendapat WA dan mendapat informasi bahwa saya harus melak… |
| 75 | DC1BB8DF | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Security Deposit | Tomorrow I will check out here. |
| 76 | D80106FB | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Others | Min, saya mau tanya. Untuk tanggal pengembalian room [KAMAR_ANONIM] dan pemeriksaan sebelum keluar dari BS tanggalnya bisa diganti ga ya min? soalnya di form sa… |
| 77 | 4D68A9AD | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Others | Tadi saya sudah ke bagian marketing dan dan ketika saya mengisi renewal form tidak bisa. Terima kasih |
| 78 | 26A30360 | FN | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Payment and Due Date | Selamat siang. Saya Lia dari kamar [KAMAR_ANONIM]. Jumat lalu saya tidak bisa menemui bagian finance/marketing karena ada halangan. Saya ingin melakukan renewal… |
| 79 | 70969229 | FN | **MR** | **MR** | **MR** | **MR** | 0.97 | intrinsic | Room Payment and Due Date | Selamat Pagi Pak dan Ibu. saya ingin hendak memperpanjang kontrak tempat tinggal saya di room [KAMAR_ANONIM].26 menjadi 4 bulan |
| 80 | 62695595 | FN | FN | FN | FN | **OP** | 0.30 | chaining | Electricity Bill | Nicodiaz Wisman [KAMAR_ANONIM] 115/FIN/I/2024 |
| 81 | D9A735CB | FN | FN | **OP** | **OP** | **OP** | 0.50 | intrinsic | Electricity Bill | Nicodiaz Wisman [KAMAR_ANONIM] 100/FIN/XI/2023 |
| 82 | 12DCB2F5 | FN | **OP** | **OP** | **OP** | **OP** | 0.50 | intrinsic | Electricity Bill | Selamat pagi, saya mau ta |
| 83 | D548B055 | FN | **OP** | **OP** | **OP** | **OP** | 0.55 | intrinsic | Others | Maaf krn kesalahan teknis attachment di feedback saya sebelumnya tidak terkirim |
| 84 | 3F995371 | FN | FN | **OP** | **OP** | **OP** | 0.62 | intrinsic | Others | kak, saya onsitenya dipindahkan ke Tim B yang mulainya bulan mei, jadi saya sekarang mau balik ke rumah dulu. mohon di freeze ya room [KAMAR_ANONIM] |
| 85 | 487A2BD6 | FN | FN | FN | **OP** | **OP** | 0.82 | retrieval | Electricity Bill | OVER QUOTA EXPENSE |
| 86 | 28510CB0 | FN | FN | FN | **OP** | **OP** | 0.82 | retrieval | Electricity Bill | Rini [KAMAR_ANONIM].29 Over Quota Expense |
| 87 | 939BE0F7 | FN | FN | **OP** | **OP** | **OP** | 0.85 | intrinsic | Others | Saya telah lunas membayar double room [KAMAR_ANONIM] 1 tahun. Tetapi sekarang saya berubah pikiran dan ingin mengambil single room [KAMAR_ANONIM] Apakah saya bi… |
| 88 | 0AA9E3B3 | FN | FN | **OP** | **OP** | **OP** | 0.90 | intrinsic | Others | mau tanya kak untuk pemidahan kamar [KAMAR_ANONIM] single caranya bagaimana ya ? dan perhitungan biaya nya juga seperti apa ? |
| 89 | 88D8D40F | FN | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Others | ni internet knapa sih?? mw internasional gak bisa mw ngerjain tugas gimana coba???? |
| 90 | 3AD3F139 | MR | **ED** | **ED** | **ED** | **ED** | 0.95 | intrinsic | Others | selamat malam,saya evita dari room [KAMAR_ANONIM] 16 22 saya ingin melaporkan bahwa ada masalah dengan wastafel di dapur lantai 16 building D karena setiap sele… |
| 91 | 50E5F7C6 | MR | **FN** | MR | **FN** | **FN** | 0.60 | retrieval | Others | Selamat siang kak, saya alvin sebastian binusian 2023, boarder dengan nomor room [KAMAR_ANONIM]. Saya ingin bertanya kak untuk masa freeze waktu sewa karena pan… |
| 92 | 2501754E | MR | MR | **FN** | **FN** | **FN** | 0.62 | intrinsic | Others | Apakah binus square ingin menaikkan harganya kah? :) Mohon Info nya. |
| 93 | C3FEFBB7 | MR | MR | **FN** | **FN** | **FN** | 0.65 | intrinsic | Others | Ini kan saya mau magang, nah saya bisa freeze dananya ga ya? |
| 94 | 745AE333 | MR | **FN** | **FN** | **FN** | **FN** | 0.65 | intrinsic | Others | dengar2 ada kenaikan harga kamar [KAMAR_ANONIM]? mohon informasi selengkapnya . makasih |
| 95 | AF613C03 | MR | **OP** | MR | **FN** | **FN** | 0.65 | retrieval | Check Out | Selamat siang bapak/ibu Terkait pembicaraan melalui telpon ke saya oleh pihak binus tentang check out pada hari Kamis kemarin, kalau tidak salah dengar bahwa sa… |
| 96 | 5DCB7CF6 | MR | **FN** | **FN** | **FN** | **FN** | 0.68 | intrinsic | Renewal | Selamat sore, saya sudah mengisi form beberapa hari lalu dan sekarang hendak ingin membayar. Namun kok seperti ini ya? Mohon bantuannya. Terima kasih |
| 97 | C6E6BED5 | MR | **FN** | **FN** | **FN** | **FN** | 0.68 | intrinsic | Renewal | Saya mau nanya, kalau misalnya udah bayar utk kamar [KAMAR_ANONIM] dan mau dibatalin itu bisa gak ya? |
| 98 | 70966FAB | MR | **FN** | **FN** | **FN** | **FN** | 0.72 | intrinsic | Others | Halo saya mau melakukan freeze dana BSQ saya. Saya berencana datang pada Sabtu, 20 Maret sekitaran jam 10-12 untuk melakukan pengurusan freeze dana BSQ saya. |
| 99 | A7BFA262 | MR | **FN** | MR | MR | **FN** | 0.72 | chaining | Others | Selamat pagi, saya Verencia dengan NIM [NIM_ANONIM]. Saya mau bertanya terkait masa stay saya di Binus Square. Saya check in tahun 2019 dan membayar yang setahu… |
| 100 | B4FC8722 | MR | **OP** | **FN** | **FN** | **FN** | 0.72 | intrinsic | Others | Pada tanggal 6 Januari ini, fasilitas saya di BS (masuk ke gedung, internet, dan lift) tiba-tiba dicabut. Padahal saya sudah membayar pada Desember kemarin. Kok… |
| 101 | BE6117B7 | MR | MR | **FN** | **FN** | **FN** | 0.78 | intrinsic | Promotion Program | Selamat sore, saya erwin dan telah mengisi exit formnya , untuk mengkonfirmasi saja ya ini , saya akan check out 15 Agustus. Lalu bolehkah saya bertabya kapan y… |
| 102 | 6E7E9B37 | MR | MR | **FN** | **FN** | **FN** | 0.78 | intrinsic | Others | Selamat sore kak, mau bertanya kemarin sejak covid pada bulan maret 2020 kan BS ditutup lalu saya pernah bertanya ke bagian marketing kalau selama tidak tinggal… |
| 103 | CCC0F810 | MR | **FN** | **FN** | **FN** | **FN** | 0.78 | intrinsic | Others | Selamat siang, saya boarders BINUS SQUARE nama andrew rudolph chung nim [NIM_ANONIM] kamar [KAMAR_ANONIM], saya ingin bertanya kak mengenai ruangan saya dan fee… |
| 104 | 77E2A494 | MR | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Renewal | Siang pak/bu, kemarin saya sudah isi renewal form dan mau bayar yg utk 1 tahun, itu di transfer ke virtual account yg mana ya? Saya coba utk transfer ke virtual… |
| 105 | 6B1AA3CF | MR | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Renewal | saya mau membayar biaya renewal tetapi ketika nomor virtual account dimasukkan tagihan tidak muncul |
| 106 | 88E910DC | MR | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Others | maaf sebelumnya, apakah sudah benar untuk term kedua ini untuk saya? soalnya seingat orang tua saya katanya waktu itu membayar untuk 1 tahun. |
| 107 | 9F213D1D | MR | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Others | Kak aku border dari kamar [KAMAR_ANONIM], mau konfirmasi jadi kemaren lupa bgt tranfer buat biaya kamar [KAMAR_ANONIM] rencana sabtu balik mau lgsung ngurus bua… |
| 108 | 0D514C83 | MR | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Renewal | Selamat Malam Saya maria juliana dari Kamar [KAMAR_ANONIM] Saya ingin bertanya mengenai pembayaran untuk perpanjangan masa kontrak di binus square karena saya t… |
| 109 | 4E928673 | MR | **FN** | **FN** | **FN** | **FN** | 0.85 | intrinsic | Renewal | Saya sudah isi renewal form dan mau trf lewat virtual account, tp kenapa tagihan di virtual account masih Rp 0? |
| 110 | C8C27A71 | MR | **FN** | **FN** | **FN** | **FN** | 0.85 | intrinsic | Others | Siang, saya mau bertanya. Teman saya kan dulu tinggal di BS, dia sudah lulus dan masi memliki sekitar 6 bulan karena saat itu bayar yang setahun. Untuk proses r… |
| 111 | 062696E5 | MR | MR | **FN** | **FN** | **FN** | 0.87 | intrinsic | Renewal | Nomor bca virtual account nya tidak ada, sy tidak bisa trf buat renewal |
| 112 | F82BC66C | MR | **FN** | **FN** | **FN** | **FN** | 0.88 | intrinsic | Others | sorry mau tanya kalau diatas tanggal 26 baru bayar masih bisa? kenapa kalau blm bayar tapi juni 29 udh di nonaktifkan acsess cardnya ? kan Juli, agustus udh bay… |
| 113 | 88026D07 | MR | **FN** | **FN** | **FN** | **FN** | 0.88 | intrinsic | Renewal | Saya mau tanya, kemarin saya sudah mengisi form renewal tapi virtual account saya masih tertera Rp 0 untuk tagihannya. Agar tidak salah transfer, saya mau konfi… |
| 114 | 53D808E7 | MR | MR | **FN** | **FN** | **FN** | 0.90 | intrinsic | Others | Voucher MAP untuk pembayaran september-desember sudah bisa diambil? |
| 115 | ADDF6887 | MR | **FN** | **FN** | **FN** | **FN** | 0.90 | intrinsic | Others | Kak saya menempati kamar [KAMAR_ANONIM] dan mendapat promo di awal pembayaran seharga 6,8. Untuk januari sy ingin melanjutkan namun apakah saya bisa melakukan, … |
| 116 | A6B90D80 | MR | **FN** | **FN** | **FN** | **FN** | 0.90 | intrinsic | Check Out | Yth Pihak Marketing dan Finance Binus Square. Sehubungan dengan informasi dari Circular Letter mengenai disuruhnya mahasiswa untuk balik rumah sebelum 31 maret … |
| 117 | CFEE573F | MR | **FN** | **FN** | **FN** | **FN** | 0.92 | intrinsic | Others | hallo saya wilson joselim ([NIM_ANONIM]) saya ada pertanyaan, jumlah uang yang saya perlu dibayar berapa ya? |
| 118 | A5DD720A | MR | **FN** | **FN** | **FN** | **FN** | 0.92 | intrinsic | Others | pagi, saya mau nanya, saya kan kelebihan kuota listrik dan sekarang listrik saya mati, tapi saya merasa pemakaian tidak seperti yang tertera di border portal, b… |
| 119 | D294386A | MR | MR | **FN** | **FN** | **FN** | 0.93 | intrinsic | Renewal | Dear Marketing, Kemarin saya memilih untuk melakukan pembayar kamar [KAMAR_ANONIM] periode 4 bulan. Sekarang saya mau melanjutkan pembayaran kamar [KAMAR_ANONIM… |
| 120 | 0FF4A802 | MR | MR | **FN** | **FN** | **FN** | 0.93 | intrinsic | Check Out | Ada pengembalian uang deposit gk untuk check out? |
| 121 | 8408AFFF | MR | **FN** | MR | **FN** | **FN** | 0.93 | retrieval | Others | Selamat sore pak/bu, Saya mau tanya, kamar [KAMAR_ANONIM] sisa berapa bulan yah? Dan tepatnya tanggal berapa habis. Fyi, saya pulang kampung tanggal 17 Maret 20… |
| 122 | 8B5EBB43 | MR | **FN** | **FN** | **FN** | **FN** | 0.93 | intrinsic | Renewal | Saya sudah menhubungi finance untuk meminta bukti pembayaran via email, dia blg akan segera di bantu buatkan, tp sdh 5 hari blm ada hasil dan jawaban |
| 123 | 4DFECDFC | MR | **FN** | **FN** | **FN** | **FN** | 0.93 | intrinsic | Renewal | Selamat malam, saya mau tanya untuk pembayaran periode Januari - April untuk kamar [KAMAR_ANONIM] yang membawa teman sendiri bayarannya tetap 5 juta atau jadi b… |
| 124 | A338D978 | MR | **FN** | **FN** | **FN** | **FN** | 0.95 | intrinsic | Others | Selamat pagi kak, saya mau nanya total pembayaran bs utk januari-april brp ya? Soalny sy lupa hehe. Thx |
| 125 | 93948E5A | MR | **FN** | **FN** | **FN** | **FN** | 0.95 | intrinsic | Renewal | Selamat malam bpk/ibu disini saya melampirkan bukti pembayaran saya untuk biaya sewa kamar [KAMAR_ANONIM] tahun 2019-2020 dengan NIM [NIM_ANONIM] no kamar [KAMA… |
| 126 | 76F1BC5A | MR | **FN** | **FN** | **FN** | **FN** | 0.95 | intrinsic | Renewal | untuk pembayaran bulan juni itu untuk september ya ? yang single standard jadi 10,800 ya ? Makasih |
| 127 | C093E5D1 | MR | **FN** | **FN** | **FN** | **FN** | 0.97 | intrinsic | Renewal | Selamat malam. Saya ingin bertanya mengenai pembayaran. Pembayaran untuk term selanjutnya jatuh tempo kapan ya? Saya bayar yang per 4 bulan. Terimakasih. |
| 128 | D5FA5B44 | MR | **SO** | **OP** | **OP** | **OP** | 0.30 | intrinsic | Others | test test test test test (please ignore) |
| 129 | 940163C4 | MR | **OP** | **OP** | **OP** | **OP** | 0.50 | intrinsic | Promotion Program | Mau Tanya saya mau ambil sepatu Dan bju saya yg ada di kmr [KAMAR_ANONIM] bisa??? |
| 130 | E042E0D9 | MR | **FN** | **OP** | **OP** | **OP** | 0.55 | intrinsic | Promotion Program | Selamat siang, saya skolastika ([NIM_ANONIM]) saya cuman mau bertanya aja kenapa WA dari saya belum ada tanggapan yaa? |
| 131 | A73CC043 | MR | **OP** | **OP** | **OP** | **OP** | 0.55 | intrinsic | Others | Mat pagi Pak/Bu.. Saya ingin mengambil sesuatu yang penting di kamar [KAMAR_ANONIM] Kapan ya waktu yang tepat untuk itu? |
| 132 | E943E846 | MR | **OP** | **OP** | **OP** | **OP** | 0.60 | intrinsic | Others | Pak, saya mau ganti nomor hp saya yg terdaftar jadi [PHONE_ANONIM]Terima kasih |
| 133 | 574B5858 | MR | **OP** | **OP** | **OP** | **OP** | 0.60 | intrinsic | Others | mau ambil barang |
| 134 | 0B77420D | MR | MR | **OP** | **OP** | **OP** | 0.60 | intrinsic | Promotion Program | Selamat malam Mbak/Mas..saya ingin menanyakan terkait Binus square.. Apakah Binus square sekarangg tetap buka atau masih ditutup? jika boarders kemungkinan akan… |
| 135 | 941A1A75 | MR | **ED** | **OP** | **OP** | **OP** | 0.62 | intrinsic | Others | Halo min , Email saya di ganti pls , salah soalnya , yang benar ini : limyongsen.fl@gmail.com |
| 136 | FDCED48C | MR | MR | MR | **OP** | **OP** | 0.62 | retrieval | Promotion Program | Selamat siang vocher map kapan bisa di ambilnya Terimakasih |
| 137 | C6BA160B | MR | **OP** | **OP** | **OP** | **OP** | 0.62 | intrinsic | Others | Saya ingin mengambil beberapa barang dari kamar [KAMAR_ANONIM] ingin mengambil laundry saya |
| 138 | 2210B0D1 | MR | MR | **OP** | **OP** | **OP** | 0.62 | intrinsic | Promotion Program | Halo, saya mau bertanya mengenali kebalikan saya ke binus square. semisal saya bolak balik 2 kali itu boleh ga ya? soalnya saya harus membawa barang-barang saya… |
| 139 | 6A5F25C7 | MR | MR | MR | MR | **OP** | 0.65 | chaining | Promotion Program | untuk starbucks gift cardnya udah bisa di ambil ? |
| 140 | 7B1A045D | MR | MR | **OP** | **OP** | **OP** | 0.70 | intrinsic | Others | Halo selamat sore,saya ingin tanya kalau ingin ambil barang yg tertinggal sebelum corona,bisa di hari apa saja ya?? (Belum ada rencana checkout).terimakasih |
| 141 | 0C66B246 | MR | **OP** | **OP** | **OP** | **OP** | 0.72 | intrinsic | Others | Selamat siang pak/bu untuk feedback saya seblumnya abaikan saja. Saya ingin mengambil barang di hari minggu tanggal 13 September, apakah bisa? |
| 142 | 4CAC6EF7 | MR | **SO** | **OP** | **OP** | **OP** | 0.72 | intrinsic | Others | Selamat malam bapak, Saya ingin memberikan feedback terhadap pelayanan dan attitude pada pegawai yang mengurus front office. Untuk hal seperti itu sebainya saya… |
| 143 | A0304C1B | MR | MR | **OP** | **OP** | **OP** | 0.82 | intrinsic | Others | Hello, my room [KAMAR_ANONIM] reserved and paid till the 15th of july. The 1st of july my sisters are visiting me and we going to travel till the 28th of july. … |
| 144 | 0AB35005 | MR | **OP** | **ED** | **OP** | **OP** | 0.85 | intrinsic | Others | kegiatan kunjungan dari tante ke kamar [KAMAR_ANONIM] mengambil beberapa barang yang ada. |
| 145 | 53A13646 | MR | MR | **OP** | **OP** | **OP** | 0.86 | intrinsic | Promotion Program | Selamat siang marketing binus square, saya, ivan riady kemarin" sudah request untuk sekamar [KAMAR_ANONIM] adik saya yang bernama hansen riady. Namun hri in ket… |
| 146 | F337DEA4 | MR | MR | **OP** | **OP** | **OP** | 0.90 | intrinsic | Others | pagi kak saya mau tanya untuk pemidahan room [KAMAR_ANONIM] double ke single perhitungannya gmn ya ? |
| 147 | 12D779CA | MR | **OP** | **OP** | **OP** | **OP** | 0.92 | intrinsic | Others | Selamat sore, saya Sutyo Handoko Boarder nomor A 1205. Saya mau bertanya mengenai laundry. Saya nge drop laundry sehari sebelum orangtua memkasa untuk balik ke … |
| 148 | C552B28F | MR | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Others | Saya berencana untuk pindah ke kamar [KAMAR_ANONIM] periode berikutnya, apakah bisa dibooking untuk kamar [KAMAR_ANONIM] lantai 8 Tower B ? Terima kasih |
| 149 | 9DF035FC | MR | **OP** | **OP** | **OP** | **OP** | 0.96 | intrinsic | Renewal | Internet di kamar [KAMAR_ANONIM] dari kemarin Jumat tidak bisa diakses, untuk memperbaruinya bagaimana caranya? |
| 150 | 8BFDB495 | MR | **FN** | **SO** | **SO** | **SO** | 0.55 | intrinsic | Others | Selamat sore, saya mau memberi feedback terkait BS diliburkan sampai bulan september, saya mengerti ini diberlakukan karena adanya COVID-19 dan juga kebetulan u… |
| 151 | 487BDB64 | MR | **OP** | **OP** | **OP** | **SO** | 0.72 | intrinsic | Others | Maaf saya kan hari ini mau nginap sampe hari rabu minggu depan, jadi saya mau mengisi form yang menyatakan saya akan nginap. Tapi tadi ternyata saya malah mengi… |
| 152 | 8357FB96 | MR | MR | MR | MR | **SO** | 0.85 | chaining | Others | orang marketing semuanya jutek, sikapnya gak layak jadi marketing, terutama china yang namanya owi. yang cewe rambut pendek jutek dan kasar cara penyampaiannya,… |
| 153 | BAE0DF06 | MR | **OP** | **SO** | **SO** | **SO** | 0.90 | intrinsic | Check Out | Izin pulang telat, karena sedang mengerjakan deadline tugas, diusahakan sebelum jam 12 malam. Terima kasih |
| 154 | C43D0A0E | OP | OP | OP | **ED** | **ED** | 0.70 | retrieval | Room Change | Selamat Pagi, Saya Aliani Andrea dari kamar [KAMAR_ANONIM], kemarin akses kartu saya mati karena harus hubungi staff operations. Tapi. beberapa hari lalu saya s… |
| 155 | 143383C6 | OP | OP | OP | **ED** | **ED** | 0.75 | retrieval | Others | Pagi, bagian bwt bantu pindah kasur ke kamar [KAMAR_ANONIM] yg mana ya? Trims |
| 156 | 742F832A | OP | OP | **ED** | **ED** | **ED** | 0.80 | intrinsic | Others | Selamat sore kak, saya Justin Surya Wijaya, no kamar: [KAMAR_ANONIM]. Ingin memberitahu perihal pemindahan kulkas kakak saya dari kamar [KAMAR_ANONIM] ke kamar … |
| 157 | 477C71F3 | OP | OP | **ED** | **ED** | **ED** | 0.80 | intrinsic | Others | Flazz card bisa tapping masuk ke tower (dari luar), tapi tidak bisas tapping keluar dari tower (dari dalam) |
| 158 | BFAA870F | OP | OP | **ED** | **ED** | **ED** | 0.82 | intrinsic | Others | kerusakan barang dan butuh liat cctv untuk alasan terjadinya. saya sudah tanya office katanya untuk mengisi feedback portal. |
| 159 | C0359560 | OP | OP | **ED** | OP | **ED** | 0.82 | chaining | Room Change | Pindah kamar [KAMAR_ANONIM] : ada tomcat 4× request dibersihkan, tapi masih muncul terus |
| 160 | D4E18DEA | OP | OP | **ED** | **ED** | **ED** | 0.85 | intrinsic | Tenants (Laundry, Cafeteria, C… | Yth OP Binus Square Sudah beberapa kali saya mencuci tangan saya di tempat pencucian tangan cafetaria. Setelah saya perhatikan, setiap kali saya mencuci tangan … |
| 161 | A8F1AC2C | OP | **ED** | **ED** | **ED** | **ED** | 0.88 | intrinsic | Room Change | Lantai 16 terlalu sepi.. wc juga ada bbrpa lampu yang mati, jadi klo malem gelap serem |
| 162 | 19BCC2E6 | OP | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Others | Selamat Siang Bapak/Ibu. Saya hendak menginformasikan bahwa lampu utama di kamar [KAMAR_ANONIM] mengalami gangguan/tidak normal saat dinyalakan. Lampu menyala b… |
| 163 | 1701E7C5 | OP | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Room Change | Banyak tomket di kamar [KAMAR_ANONIM] sudah berkali2 disemprot tapi tetap ada dan sudah pernah kena digigit tomket |
| 164 | 0780F57C | OP | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Tenants (Laundry, Cafeteria, C… | Banyak meja kosong yang kotor, terutama saat jam malam. Tolong diminta cleaning servicenya agar membersihkan meja-meja setelah dipakai boarder. nb: piring dan g… |
| 165 | 6A3D4457 | OP | **ED** | **ED** | **ED** | **ED** | 0.95 | intrinsic | Others | Selamat malam kak, boleh minta tolong kamar [KAMAR_ANONIM] untuk disemprot obat kimia lagi untuk membasmi tomcat dan serangga-serangga lainnya? beberapa minggu … |
| 166 | B5F3D7ED | OP | **ED** | **ED** | **ED** | **ED** | 0.96 | intrinsic | Others | ac dikamar [KAMAR_ANONIM] bocor lagi |
| 167 | DB7B3A54 | OP | **ED** | **ED** | **ED** | **ED** | 0.96 | intrinsic | Others | Selamat pagi pak, saya ayu dari kamar [KAMAR_ANONIM] ingin melaporkan kalau AC di kamar [KAMAR_ANONIM] bocor lagi, dan saya ada di kamar [KAMAR_ANONIM] 10-malam… |
| 168 | 0A65D813 | OP | **ED** | **ED** | **ED** | **ED** | 0.96 | intrinsic | Uncategorized | pak ac saya panas bisa ngga ya besok minta diservis? unit [KAMAR_ANONIM] |
| 169 | A1F54FB6 | OP | **FN** | **FN** | **FN** | **FN** | 0.82 | intrinsic | Others | Selamat siang, saya clarisah ingin meng freeze dana karena masa onsite saya telah habis. Dan saya akan balik ke daerah pada tanggal 10 april 2022. |
| 170 | 480923CA | OP | **FN** | **FN** | **FN** | **FN** | 0.96 | intrinsic | Electricity Usage | listrik yang tercantum yang benar periode oct-nov atau sept-nov, lalu tidak masuk akal apabila penggunaan listrik 1sept-30sept 160kwh.. dan 1okt-15okt cuman 101… |
| 171 | 347E71F0 | OP | OP | **MR** | OP | **MR** | 0.65 | chaining | Internet | Permisi kak, saya melakukan kesalahan dalam mengisi form health declaration dimana saya lupa mencentang salah satu kotaknya karena HP saya mengalami glitch (say… |
| 172 | B1486AEF | OP | OP | OP | OP | **MR** | 0.72 | chaining | Visitor | Hari kamis saya ingin izin untuk mengambil barang saya yang tersisa di binus square [KAMAR_ANONIM] |
| 173 | EDB6AD5E | OP | **MR** | **MR** | **MR** | **MR** | 0.82 | intrinsic | Room Change | Saya udah renewal kamar [KAMAR_ANONIM] single ke double tapi belum isi renewal form karena ga bisa keisi di formnya, saya juga mau request kamar [KAMAR_ANONIM] … |
| 174 | 7056A629 | OP | **MR** | **MR** | **MR** | **MR** | 0.82 | intrinsic | Internet | Selamat malam, bagaimana status operasional binus square? Apakah masih belum dibuka ataukah sudah ada tanggal pasti? Selain itu, apakah sudah ada himbauan menge… |
| 175 | A2DC2DE7 | OP | **MR** | **MR** | **MR** | **MR** | 0.92 | intrinsic | Others | saya akan checkout pada tanggal 31 Maret 2022, saya sudah mengisi refund dan exit form dan sudah menemui bagian marketing. |
| 176 | F801AB4E | OP | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Others | Selamat malam, kak. Saya ingin mengajukan untuk checkout dan mengambil barang dari Binus Square. Kira-kira waktu dan syarat yang harus dipenuhi itu apa saja ya,… |
| 177 | 96949209 | OP | **MR** | **MR** | **MR** | **MR** | 0.95 | intrinsic | Room Change | Saya ingin bertabya apakah saya bisa melakukan checkout pada minggu 18 agustis 2019 dikarenakan saya sedang magang di bogor dan bari bisa berada di jakarta pada… |
| 178 | CD765AE8 | OP | OP | **SO** | **SO** | **SO** | 0.40 | intrinsic | Others | Saya magang di hari ini di jam 8 pagi sampai 5 sore di jakarta timur selama 1 minggu |
| 179 | 2E9A7FC2 | OP | **ED** | **SO** | **SO** | **SO** | 0.50 | intrinsic | Others | Keterangan magang Tempat : Tzu Chi School Hari WFO : Rabu Kamis Jumat Jam WFO : 8.00 - 15.15 |
| 180 | FF00F372 | OP | OP | **SO** | **SO** | **SO** | 0.60 | intrinsic | Others | Selamat malam, pada hari ini saya Michael Wijaya ingin menyampaikan bahwa saya telat untuk clock in dikarenakan jalan pulang macet. Terima kasih. |
| 181 | E26B0C9A | OP | OP | **SO** | **SO** | **SO** | 0.60 | intrinsic | Others | Pagi kak, aku mau izin ke mangga dua untuk cari kursi dan laptop bekas |
| 182 | 61CCAF5A | OP | OP | **SO** | OP | **SO** | 0.60 | chaining | Mail and Package | Selamat malam, Saya lagi katering dari tgl 16 juli - 10 Agustus mohon diterima Terimakasih |
| 183 | BAAD76E2 | OP | OP | OP | **ED** | **SO** | 0.60 | retrieval | Others | Kak aku mau kabarin kalo hari sabtu kemarin aku habis laundry sama kasih barang, aku disuruh pulang ke rumah karena ada yang harus aku urus. Hari ini aku balik … |
| 184 | 9B5752F6 | OP | OP | OP | OP | **SO** | 0.62 | chaining | Mail and Package | Pak saya ijin untuk diperbolehkan dititipi catering setiap sore |
| 185 | 3C45D276 | OP | OP | **SO** | **SO** | **SO** | 0.62 | intrinsic | Others | Dear pak/ibu, saya Felix Ciawi dari kamar [KAMAR_ANONIM] ingin meminta izin untuk keluar ke kantor besok pagi untuk WFO. Terima kasih |
| 186 | 10D64C26 | OP | OP | **SO** | **SO** | **SO** | 0.62 | intrinsic | Others | Halo selamat pagi. Saya berencana untuk kembali ke BS pada tanggal 3 Juli. Tapi saya baru mendengar info bahwa BS tidak menerima boarder lagi untuk sementara. A… |
| 187 | 1CDAEF9C | OP | OP | **SO** | **SO** | **SO** | 0.62 | intrinsic | Others | Halo, saya mau izin keluar di hari Minggu, 5 September 2021 ya. Thank you! |
| 188 | 4BF682B3 | OP | OP | **SO** | **SO** | **SO** | 0.65 | intrinsic | Others | Halo kak, saya ijin keluar pada tanggal 2 febuari ada interview kerja di kantornya. Jadi saya harus keluar dari jam 1-6 sore karena kantornya di BSD. Makasih ka… |
| 189 | DEA8CCB0 | OP | OP | **SO** | **SO** | **SO** | 0.72 | intrinsic | Others | Ijin Keluar untuk hari ini/Senin 8 Maret 2021/ Sekitar Jam 11 - 12/ untuk potong rambut dan beli makan |
| 190 | 68F18F89 | OP | OP | **SO** | **SO** | **SO** | 0.72 | intrinsic | Others | Selamat pagi kak,saya izin pergi nugas ya. Terima kasih |
| 191 | 7DDCDF7D | OP | OP | **SO** | OP | **SO** | 0.72 | chaining | Others | Selamat siang Bapak/Ibu. Sekedar menginformasikan bahwa mulai hari Kamis s/d Minggu ada perayaan² besar di Gereja Katolik. Saya hendak menguti perayaan tersebut… |
| 192 | 637877FC | OP | OP | **SO** | **SO** | **SO** | 0.72 | intrinsic | Others | Kak aku nanti mau izin keluar BS ya sekitar jam 3 aku mau pulang ke rumah karena weekend, makasih kak. |
| 193 | 91225D5B | OP | OP | **SO** | **SO** | **SO** | 0.80 | intrinsic | Others | Selamat Sore kak, aku besok mau izin ada acara lamaran sodara aku di daerah lebak bulus acaranya jam 1 siang. Aku izin keluar bs jam 10 pagi karna mau pulang du… |
| 194 | 039FC1D1 | OP | OP | **SO** | OP | **SO** | 0.82 | chaining | Others | Ijin menginap di daerah syahdan selama 2 hari |
| 195 | A7CC56B3 | OP | OP | **SO** | **SO** | **SO** | 0.82 | intrinsic | Others | Sore ka, mau minta izin keluar untuk besok, dikarenakan ingin melakukan test antigen dan medical checkup untuk kebutuhan magang apakah di perbolekan |
| 196 | 2F849393 | OP | OP | **SO** | **SO** | **SO** | 0.82 | intrinsic | Others | Selamat sore saya sukrisno dari kamar [KAMAR_ANONIM] saya ingin izin pergi besok pagi pada jam 06.00 kebandung untuk meet dengan keluarga, dan akan kembali pada… |
| 197 | B4BA08A4 | OP | OP | **SO** | **SO** | **SO** | 0.82 | intrinsic | Others | Smoking area jangan jam 10 lah |
| 198 | 28465000 | OP | OP | **SO** | **SO** | **SO** | 0.85 | intrinsic | Others | Selamat Siang Bapak/Ibu, Saya Sutyo Handoko dari kamar [KAMAR_ANONIM]. Saya mau izin untuk keperluan imlek di hari Kamis, 11 Februari 2020 sampai Minggu, 14 Jan… |
| 199 | 44816C93 | OP | OP | **SO** | **SO** | **SO** | 0.88 | intrinsic | Others | Dear pak/ibu, saya Felix Ciawi dari kamar [KAMAR_ANONIM] ingin meminta izin untuk bermain bulutangkis di luar siang nanti bersama boarder lainnya. Saya akan kem… |
| 200 | 16230CB0 | OP | OP | **SO** | **SO** | **SO** | 0.90 | intrinsic | Others | Saya mau minta izin keluar jam 6.30 untuk ke Central Park dan akan kembali sebelum jam malam. Terima kasih atas pengertiannya. |
| 201 | 1C494BCA | OP | OP | **SO** | **SO** | **SO** | 0.90 | intrinsic | Others | Selamat malam. Saya Krisna dari [KAMAR_ANONIM], sehubungan dengan masalah kesehatan saya yang terakhir, dokter akan menjalankan operasi pada hari Jumat, 12 Mare… |
| 202 | 356FAD64 | OP | **SO** | **SO** | **SO** | **SO** | 0.92 | intrinsic | Others | Tolong ditegur boarder di lantai 5 ke atas untuk stop lempar sampah ke bawah. Lama lama balkonnya jadi bau dan suara lemparannya terdengar setiap hari. (Saya cu… |
| 203 | 92315ACF | OP | **SO** | **SO** | **SO** | **SO** | 0.93 | intrinsic | Others | Boarder yang ada tepat diatas saya suka menghentakan kaki ke lantai dan bersuara keras biasanya pada siang jam 1-3 dan malam jam setengah 12 sampai pagi dan itu… |
| 204 | BF9C6DB1 | OP | OP | **SO** | **SO** | **SO** | 0.95 | intrinsic | Others | Izin pulang diatas jam 10 malam, karena saya sedang mendatangi seminar offline dan selesai sampai malam |
| 205 | 510E03E6 | SO | **OP** | SO | SO | **ED** | 0.62 | chaining | Others | misi kak gini ya panci saya illang tadi sore skitar jam 5 ada yg ngambil di pantry padahal sya habis cuci lupa ambil pas balik udah illang |
| 206 | 6CD1EB21 | SO | SO | **ED** | **ED** | **ED** | 0.78 | intrinsic | Others | dear PD, saya tidak bisa mendownload jadwal shuttle BUS tgl 1 feb-6feb 2016, tolong d fix linknya terimakasih |
| 207 | 33C2C59B | SO | SO | **ED** | **ED** | **ED** | 0.82 | intrinsic | Others | Selamat sore bapak /ibu, Sepatu (3 pasang) berserta rak sepatu saya hilang, saya terakhir melihat sepatu saya jam 12.15 siang ini. Saya mohon bantuannya segera.… |
| 208 | 21173675 | SO | **ED** | **ED** | **ED** | **ED** | 0.82 | intrinsic | Boarder's Behavior | Siang kak, saya mau melapor bahwa saya kehilangan sendal jepit saya yang saya letak di rak sepatu. Mohon ditingkatkan keamanan nya. Terima kasih |
| 209 | 707BE649 | SO | SO | **ED** | **ED** | **ED** | 0.85 | intrinsic | Rules and Regulations | Kaa :" mau komplain nih, saya boarder yang kampus utamanya di alsut. Saya punya kesulitan dengan shuttle bus anggrek-alsut, karena seringkali kami dicegat masuk… |
| 210 | 48AD4D89 | SO | SO | SO | SO | **ED** | 0.85 | chaining | Boarder's Behavior | Dear PD, sangat disayangkan beberapa bulan terakhir lorong & kamar [KAMAR_ANONIM] gedung C lantai 7 kotor sekali. Saya rasa menjaga kebersihan Binus Square adal… |
| 211 | 4C907E1B | SO | **ED** | **ED** | **ED** | **ED** | 0.85 | intrinsic | Others | Sudah berkali" facewash saya hilang, barusan jam 5.00-6.30, hilang lagi, bisa di cek di cctv siapa yang ambil? Kalau bisa saya lihat juga rekamannya Peralatan m… |
| 212 | D51D6957 | SO | SO | **ED** | **ED** | **ED** | 0.90 | intrinsic | Others | Malam,sy mau ngmg ttg tetangga kmr [KAMAR_ANONIM] nmr [KAMAR_ANONIM],sering sekali pintu ditutup ataupun dibuka keras sekali sehingga mengganggu saya sebagai te… |
| 213 | D3968749 | SO | **ED** | **ED** | **ED** | **ED** | 0.90 | intrinsic | Others | mas saya minta tolong untuk matiin ac kamar [KAMAR_ANONIM], karena saya kayaknya lupa matiin dan saya sudah dirumah. trims |
| 214 | 4D9F1847 | SO | **ED** | **ED** | SO | **ED** | 0.90 | chaining | Boarder`s Programs and Events | Dear Program Development Center, Satu bulan terakhir ini kamar [KAMAR_ANONIM] dan balkon disekitar kamar [KAMAR_ANONIM] lantai 7 gedung C sering sekali kotor, b… |
| 215 | 51F6B177 | SO | SO | **ED** | **ED** | **ED** | 0.90 | intrinsic | Boarder's Behavior | Dear PD, di hall A lantai 6, banyak anak2 kecoa di jalan sampe ke WC, setelah ditelusuri, diduga kuat dari kamar [KAMAR_ANONIM] (banyak kecoa yang keluar masuk … |
| 216 | D5604BC2 | SO | **ED** | **ED** | **ED** | **ED** | 0.92 | intrinsic | Rules and Regulations | Dear Estate Department, Saya ingin menyampaikan saran untukn bisa memperpanjang jam operasional kolam renang dan lapangan basket. yang dimana untuk saat ini han… |
| 217 | 5ED52168 | SO | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Academic Consultation | Selamat Malam, saya Constantine Paskalino dari kamar [KAMAR_ANONIM].09 ingin mengganti baterai remote AC, karena AC tidak mau merespon saat saya ingin menyalaka… |
| 218 | 7A3E2C95 | SO | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Others | Selamat malam, harap diadakan shuttle diantara jam 7:30 dan 9:30 karena bukan hanya jadwal jam 7-7:30 selalu full shuttlenya (beberapa kali tidak dapat tempat s… |
| 219 | 6346DAA9 | SO | **ED** | **ED** | **ED** | **ED** | 0.93 | intrinsic | Boarder's Behavior | Lantai 10 bagian C, seisi toilet nya bau bangett, mau sikat gigi/cuci wajah pun perlu nahan muntah. Tolong dibantu, Terima kasih. |
| 220 | 575993C1 | SO | **ED** | **ED** | **ED** | **ED** | 0.95 | intrinsic | Others | Selamat malam, di kamar [KAMAR_ANONIM] banyak serangga tomcat, saya merasa terganggu dan terancam karena tetangga kamar [KAMAR_ANONIM] sudah tergigit.Saya ingin… |
| 221 | D7AF43D8 | SO | **FN** | **FN** | **FN** | **FN** | 0.93 | intrinsic | Others | TINDAKAN - BINUS SQUARE PEMBAYARAN Halo Binus, saya Devina Wijaya dari jurusan Marketing Communication [NIM_ANONIM] Jadi, pada masalah kali ini, saya selaku boa… |
| 222 | 54C2B6F9 | SO | SO | SO | **ED** | **MR** | 0.65 | retrieval | Others | SIJI, tempat dimana saya menjalankan magang saya, ingin memasangkan poster untuk me-rekrut mahasiswa binus untuk mengikuti program magang di perusahaan saya ini… |
| 223 | B9AC2095 | SO | **OP** | **OP** | **MR** | **MR** | 0.72 | intrinsic | Boarder's Behavior | Disini ada ditinggalkan jemuran handuk dan beberapa barang lain serta ada note yang terbang ke lantai "silakan diambil kalo butuh", sepengetahuan saya ini milik… |
| 224 | C036BD39 | SO | **ED** | **MR** | **MR** | **MR** | 0.72 | intrinsic | Others | Dear ED, Apakah nanti adakan Jumbo Sale 2016 lagi? Terima kasih |
| 225 | 775BDC05 | SO | **OP** | **MR** | **MR** | **MR** | 0.86 | intrinsic | Boarder`s Programs and Events | halo pihak pdc, saya barusan sudah mengisi form yang pemulangan boarder.. saya sudah pulang dari tanggal 15 lalu dan sekitar 40% barang saya masih ada di kamar … |
| 226 | 373BFBA9 | SO | **OP** | **MR** | **MR** | **MR** | 0.88 | intrinsic | Rules and Regulations | Selamat pagi pak/bu. Saya ingin bertanya, kalau semester depan saya mengambil kuliah onsite dan ingin kembali ke Binus Square itu perlu ada pendaftaran terlebih… |
| 227 | A385F1BE | SO | **OP** | SO | SO | **OP** | 0.55 | chaining | Others | Izin Vaksin |
| 228 | 943E72F0 | SO | **OP** | **OP** | **OP** | **OP** | 0.60 | intrinsic | Others | Selamat siang, untuk link pemberitahuan tanggal kepulangan ke rumah tidak bisa saya buka. Bersama pesan ini saya telah lampirkan foto pembukaan linknya. Terima … |
| 229 | D83EF9A5 | SO | **MR** | **OP** | **OP** | **OP** | 0.65 | intrinsic | Others | reservation reading glass room [KAMAR_ANONIM] 12:00 - 22:00? |
| 230 | 83437FB7 | SO | **OP** | **OP** | **OP** | **OP** | 0.70 | intrinsic | Others | Halo kak, saya ingin menyampaikan tentang keluhan teman saya yang tidak bisa login binus portal. Statusnya dia saat ini di freeze, karna magang. Nah ketebulan d… |
| 231 | 5885AD87 | SO | **OP** | **OP** | **OP** | **OP** | 0.72 | intrinsic | Rules and Regulations | Dear Program Development Center, Saya ingin mengajukan izin untuk mengakses kamar [KAMAR_ANONIM] keperluan mengambil barang pada tanggal 27 Oktober 2020 besok, … |
| 232 | E045D20A | SO | **OP** | **OP** | **OP** | **OP** | 0.75 | intrinsic | Rules and Regulations | Selamat malam. OP, ED dan PD Mohon info apakah untuk inspeksi kamar, dilakukan tanpa notifikasi terlebih dahulu kepada boarder? Dan apakah tidak ada pesan tertu… |
| 233 | A58A23B7 | SO | **OP** | **OP** | **OP** | **OP** | 0.78 | intrinsic | Others | Selamat Pagi, Tolong untuk web binus.ac.id/binussquare ketika sudah login untuk popup yang muncul tentang laundry di hilngkan, dikarenakan meskipun kita sudah m… |
| 234 | 7B9C1FFF | SO | **OP** | **OP** | **OP** | **OP** | 0.82 | intrinsic | Rules and Regulations | hi, i'm wondering if I can move back to bsq any time and date? also can i be guaranteed if there won't be any future lockdown from bsq itself? |
| 235 | 73B8C6F0 | SO | SO | SO | **OP** | **OP** | 0.82 | retrieval | Others | Saya mau izin penggunaan glass room [KAMAR_ANONIM] 28 Oct 2023 dari jam 10 pagi sampai 8 malam Jumlah kurang lebih 10 orang |
| 236 | B40DD6EE | SO | **ED** | **OP** | **OP** | **OP** | 0.85 | intrinsic | Others | tolong petugas front office nya agar ramah sedikit!, seenggaknya ada senyum salam sapa nya, kita disini juga pelanggan. |
| 237 | 3CC174C1 | SO | SO | **OP** | **OP** | **OP** | 0.85 | intrinsic | Boarder's Behavior | Assalamualaikum PD Binus Square, dengan tidak mengurangi rasa hormat, saya ingin request untuk pindah kamar [KAMAR_ANONIM] mengganti teman sekamar [KAMAR_ANONIM… |
| 238 | 031DC9FF | SO | **OP** | **OP** | **OP** | **OP** | 0.85 | intrinsic | Others | Selamat pagi. Di kamar [KAMAR_ANONIM] ada makanan yang tertinggal, dan saya sudah berangkat liburan. Saya mau minta tolong teman saya untuk ambil makanan tsb di… |
| 239 | 70A11525 | SO | **OP** | **OP** | **OP** | **OP** | 0.86 | intrinsic | Boarder's Behavior | Mohon maaf saya tidak betah. Saya terjadi kehilangan uang lagi. Dan ini sudah ke-5 kali nya. Setelah lapor kemarin tidak ada tanggapan. Setelah ini saya mau lap… |
| 240 | 651547A6 | SO | **OP** | **OP** | **OP** | **OP** | 0.90 | intrinsic | Rules and Regulations | Selamat sore, Bu/Pak Saya ingin mengambil barang di binus square apakah harus menggunakan surat antigen? Dan untuk jadwal berkunjung diperkenankan pada hari apa… |
| 241 | 1BA6F28E | SO | **OP** | **OP** | **MR** | **OP** | 0.92 | intrinsic | Rules and Regulations | Selamat Pagi Kak, jika saya ingin mengambil barang pada hari Sabtu, 16 oktober apakah bisa ya? Pada saat pagi hari, karena kebetulan saya lagi kosong kak, terim… |
| 242 | 061EF3B3 | SO | **OP** | **OP** | **OP** | **OP** | 0.92 | intrinsic | Others | selamat malam, apakah saya bisa berkunjung ke BS untuk mengambil barang di kamar [KAMAR_ANONIM] Kamis, 9 Juli 2020? terima kasih :) |
| 243 | FA799C0D | SO | **OP** | **OP** | **OP** | **OP** | 0.93 | intrinsic | Others | Selamat malam, saya ingin bertanya apakah jika wifi saya belum bisa digunakan karena saya belum mengikuti orientasi? saya sudah mengikuti 2 orientasi namun saya… |
| 244 | 86271CE2 | SO | **OP** | **OP** | **OP** | **OP** | 0.93 | intrinsic | Rules and Regulations | Sore, mau tanya, kalau ad keluarga (kakek sama nenek) mau berkunjung apakah bisa masuk ke kawasan bsq? Dan apakah bisa naik sampai kamar? Cuman ini blm pasti |
| 245 | 5BB2701E | SO | **OP** | **OP** | **OP** | **OP** | 0.93 | intrinsic | Rules and Regulations | Selamat pagi/siang/sore/malam, kak. Apakah selama new normal tetap diizinkan untuk mendapatkan paket dari belanja online? |
| 246 | 0872304B | SO | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Others | Malam.. Saya hanya ingin memberitahuan, hari ini saya ingin mengambil paket untuk obat jerawat saya, mungkin memang salah karena ambilnya malam tapi saya juga b… |
| 247 | 7896EB46 | SO | SO | **OP** | **OP** | **OP** | 0.95 | intrinsic | Others | Dear all terima kasih atas tanggapannya.. memang benar sesuai dengan aturan di Binus Square bahwa paket akan di keep di bagian FO selama 1 bulan (kecuali paket … |
| 248 | 89E65724 | SO | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Others | room [KAMAR_ANONIM] request |
| 249 | 48DD2EF9 | SO | **OP** | **OP** | **OP** | **OP** | 0.95 | intrinsic | Boarder's Behavior | Pengen pindah kamar [KAMAR_ANONIM] ungkapinnya lewat feedback |
| 250 | D6DADDE4 | SO | **OP** | **OP** | **OP** | **OP** | 0.96 | intrinsic | Others | Saya mempunyai masalah dengan pendaftaran internet, saya sudah mengisi mac address tetapi saya tidak bisa menekan tombol "Save" , dan disitu ada tulisan berwarn… |

ID lengkap dan semua kolom ada di `error_per_tiket.csv`.