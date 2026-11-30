# Naskah Voice-over: Video Presentasi RuSim

Durasi video **9:35,5** (575,5 detik). File ini hanya berisi **narasi** untuk direkam.
Semua teks yang muncul di layar ada di file terpisah, [`TEKS-LAYAR.md`](TEKS-LAYAR.md).

## Cara membaca

- Kecepatan acuan **120 kata per menit** (2 kata per detik). Mulai setiap kalimat pada
  waktunya; jeda setelahnya memang disengaja.
- Kolom "Gambar" hanya petunjuk posisi. Jangan dibacakan.
- Narasi tidak pernah mengulang teks di layar kata per kata, dan teks di layar tidak
  pernah mengulang narasi kata per kata.
- Jika satu kalimat terlalu panjang saat direkam, potong kalimatnya; jangan geser
  waktunya, karena gambar tidak ikut bergeser.
- Pelafalan: WT32 = "we-te tiga dua"; ESP32-S3 = "e-es-pe tiga dua es tiga";
  ATmega2560 = "a-te mega dua lima enam nol"; LVGL = "el-ve-ge-el"; CSV = "se-es-ve";
  Supabase = "supa-beis"; PostgreSQL = "post-gres-kyu-el".

Total narasi: **788 kata**, sekitar 6,6 menit bicara.

---

## 1. Latar belakang (0:00–0:45)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 0:00,5 | Foto node di water bath; kamera mendekat ke probe pH. | Botol-botol kecil ini meniru bagian terpenting dari pencernaan sapi: rumen. | 10 (5 s) |
| 0:08 | Gambar sistem pencernaan sapi; rumen disorot, gas naik darinya. | Pada sapi, kambing, dan domba, mikroba di dalam rumen memfermentasi pakan, menghasilkan energi bagi ternak serta gas metana dan karbon dioksida. | 21 (10,5 s) |
| 0:20 | Foto metode in vitro di laboratorium: botol berisi cairan dengan suntikan. | Di laboratorium, proses ini ditiru secara in vitro: pakan dan cairan rumen diinkubasi dalam botol tertutup bersuhu sekitar 39 derajat. | 20 (10 s) |
| 0:30 | Foto dua alat komersial. | Alat simulasi rumen komersial mampu melakukannya secara otomatis, tetapi mahal dan rumit untuk praktikum mahasiswa sarjana. | 16 (8 s) |
| 0:38 | Foto prototipe sebelumnya. | Prototipe sebelumnya memakai Raspberry Pi: komputer lengkap untuk tugas yang sebenarnya sederhana. | 12 (6 s) |

## Judul (0:45–0:53)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 0:45,5 | Kartu judul. | Karena itu, kami membangun RuSim, yang membagi tugas komputer itu ke beberapa mikrokontroler kecil. | 14 (7 s) |

## 2. Tujuan dan fungsi (0:53–1:28)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 0:53,5 | Gambar satu botol mulai tergambar. | Tujuannya: alat pemantau fermentasi berbiaya rendah untuk praktikum mahasiswa Fakultas Peternakan. | 11 (5,5 s) |
| 0:59 | Lima sensor muncul satu per satu: dua di cairan, tiga di ruang gas. | Setiap botol membawa lima sensor: suhu dan pH di dalam cairan, serta karbon dioksida, metana, dan tekanan di ruang gas di atasnya. | 22 (11 s) |
| 1:10 | Botol berlipat menjadi empat, lalu menjadi enam kelompok. | Satu node membaca empat botol, dan sistem dirancang untuk enam node, atau dua puluh empat botol. | 16 (8 s) |
| 1:19 | Garis data bercabang ke layar display (kiri) dan dashboard (kanan). | Datanya tampil di layar sentuh di samping alat, tersimpan di database cloud, dan bisa dipantau lewat browser dari mana saja. | 20 (10 s) |

## 3. Penjelasan singkat (1:28–2:13)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 1:28,5 | Label bacaan pH berwarna biru muncul di botol. | Mari ikuti satu bacaan pH, dari botol sampai ke layar. | 10 (5 s) |
| 1:33 | Kotak node tergambar; label pH masuk ke dalamnya. | Node sensor, sebuah mikrokontroler ATmega2560, membaca kelima sensor di keempat botol. | 11 (5,5 s) |
| 1:39 | Kotak WT32 dan garis serial ke node. | Setiap lima detik, modul jaringan WT32-ETH01 meminta data terbaru dari node melalui jalur serial. | 14 (7 s) |
| 1:47 | Cabang ke atas: kotak display dengan layar Home. | WT32 meneruskannya ke display ESP32-S3, sehingga nilai di layar sentuh selalu terbaru. | 12 (6 s) |
| 1:54 | Cabang ke kanan: internet ke kotak database. | Pada interval yang diatur per eksperimen, misalnya tiga puluh detik, WT32 juga mengirim bacaan itu lewat internet ke database Supabase. | 20 (10 s) |
| 2:05 | Kotak dashboard; label pH tiba. | Dari database, dashboard web menampilkannya di laptop maupun ponsel. | 9 (4,5 s) |
| 2:10 | Seluruh diagram terlihat. | Setiap bagian punya satu tugas. | 5 (2,5 s) |

## 4. Implementasi sistem (2:13–3:43)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 2:13,5 | Foto node di water bath. | Ini node sensor yang terpasang di water bath. Botol 250 mililiter menggantung di bawah kotak sensor, dan probe masuk lewat tutupnya. | 21 (10,5 s) |
| 2:28 | Foto dekat botol dan kedua probe. | Probe pH dan probe suhu terendam di dalam cairan. Keduanya dibaca langsung oleh node. | 14 (7 s) |
| 2:38 | Diagram sensor buatan tim; sorotan berpindah antar sensor gas. | Di ruang gas di atas setiap botol, tiga sensor lain membaca karbon dioksida, metana, dan tekanan. | 16 (8 s) |
| 2:48 | Kartu WT32; kode QR di display; ponsel. | Modul WT32-ETH01 terhubung ke internet lewat kabel Ethernet. Untuk masuk ke jaringan kampus, display menampilkan kode QR, lalu login dilakukan dari ponsel. | 22 (11 s) |
| 3:00 | Baris data menumpuk saat koneksi putus, lalu terkirim. | Jika koneksi terputus, bacaan tetap ditahan di antrean memori WT32 dan dikirim ulang begitu koneksi pulih. | 16 (8 s) |
| 3:08 | Sisi cloud: database dan dashboard. | Di sisi cloud, data disimpan di database PostgreSQL melalui Supabase, dan setiap perangkat masuk dengan tokennya sendiri. Dashboard-nya dibuat dengan React dan TypeScript. | 23 (11,5 s) |
| 3:20 | Foto meja kerja: display dalam casing dan node. | Display-nya adalah layar sentuh lima inci berbasis ESP32-S3. Antarmukanya kami bangun dengan LVGL, pustaka grafis yang ringan untuk mikrokontroler. | 19 (9,5 s) |
| 3:31 | Kamera mendekat ke layar display. | Display hanya menampilkan kondisi terbaru dan menerima perintah operator. | 9 (4,5 s) |
| 3:39,5 | Judul bagian demonstrasi, lalu masuk ke rekaman display. | *(diam)* | – |

## 5a. Demonstrasi: display (3:43–6:39,5)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 3:43,5 | Kartu pembuka video display. | Bagian demonstrasi. Rekaman display ini diambil dari simulatornya, dengan tampilan yang sama seperti panel asli. | 15 (7,5 s) |
| 3:51 | Layar kode QR. | Saat menyala, display menampilkan kode QR. Pindai, lalu selesaikan login kampus dari ponsel. | 13 (6,5 s) |
| 3:59 | Layar menunggu login. | Begitu WT32 melaporkan login berhasil, tampilan pindah otomatis tanpa perlu disentuh. | 11 (5,5 s) |
| 4:07,5 | Halaman Home; tab di atas disorot. | Halaman utama punya empat tab: Home, Data, Control, dan Info. | 10 (5 s) |
| 4:15,5 | Kartu run disorot. | Dari sini eksperimen dijalankan. Durasinya diambil dari database, atau diatur langsung di layar. | 13 (6,5 s) |
| 4:24,5 | Kartu status disorot. | Di sebelahnya, kartu status memberi gambaran kondisi alat secara keseluruhan. | 10 (5 s) |
| 4:32,5 | Chip koneksi dan lonceng disorot; ketuk tab Data. | Chip di pojok menunjukkan apakah WT32 tersambung, dan lonceng mengumpulkan sensor yang tidak terbaca. | 14 (7 s) |
| 4:41,5 | Halaman Data: kartu node. | Di rekaman ini, baru satu dari enam node yang terhubung. | 10 (5 s) |
| 4:49,5 | Isi node: empat botol. | Membuka node menampilkan keempat botolnya. Botol yang diam langsung terlihat dari warnanya. | 12 (6 s) |
| 4:58 | Satu botol: lima ubin sensor. | Setiap sensor punya nilai terbaru dan garis trennya sendiri. | 9 (4,5 s) |
| 5:06 | Grafik sensor; ketuk tab Control. | Grafiknya membantu melihat apakah nilai stabil atau sedang berubah. Selanjutnya, tab Control. | 12 (6 s) |
| 5:14,5 | Halaman Control. | Tab Control dipakai operator untuk menyiapkan eksperimen sebelum dimulai. | 9 (4,5 s) |
| 5:23,5 | Sakelar ditahan. | Perintah penting sengaja dibuat tidak instan, karena alat ini dipakai bersama banyak mahasiswa. | 13 (6,5 s) |
| 5:32,5 | Tombol start ditahan; cincin terisi. | Tombol start juga harus ditahan, sampai cincinnya penuh. | 8 (4 s) |
| 5:41,5 | Pesan start diblokir. | Di rekaman ini database belum terhubung, sehingga eksperimen tidak bisa dimulai, dan display menjelaskan alasannya. | 15 (7,5 s) |
| 5:50,5 | Ketuk tab Info. | Penyebabnya bisa dicari di tab Info. | 6 (3 s) |
| 5:57 | Halaman Info: link dan database. | Halaman ini dibuat untuk diagnosis, jadi bagian yang bermasalah langsung terlihat. | 11 (5,5 s) |
| 6:06 | Halaman Info bagian bawah. | Teknisi juga bisa memeriksa data yang belum terkirim dan beban kerja prosesornya. | 12 (6 s) |
| 6:14,5 | Home saat eksperimen berjalan. | Selama eksperimen berjalan, kemajuannya terlihat di Home, dan durasinya tidak bisa diubah sampai selesai. | 14 (7 s) |
| 6:24 | Layar padam, lalu disentuh. | Jika dibiarkan satu menit, lampu layar padam, dan sentuhan berikutnya hanya menyalakannya kembali. | 13 (6,5 s) |
| 6:34 | Kartu penutup video display. | Berikutnya, data yang sama dari sisi web. | 7 (3,5 s) |

## 5b. Demonstrasi: dashboard desktop (6:39,5–8:41,5)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 6:40 | Halaman login dashboard. | Dashboard web cukup dibuka lewat browser, tanpa memasang aplikasi apa pun. | 11 (5,5 s) |
| 6:49 | Token diketik; masuk. | Aksesnya memakai token milik alat, bukan akun pribadi. | 8 (4 s) |
| 6:55,5 | Halaman Monitoring. | Halaman Monitoring menampilkan eksperimen yang sedang berjalan; di sini berisi data contoh. | 12 (6 s) |
| 7:01,5 | Deretan chamber. | Satu chamber sama dengan satu botol, dan semuanya terlihat dalam satu baris. | 12 (6 s) |
| 7:08 | Chamber 3 dipilih; lima bacaan. | Memilih satu chamber membuka kelima bacaannya beserta grafik tren. | 9 (4,5 s) |
| 7:17 | Tab History. | Tab History menyimpan semua eksperimen yang pernah dijalankan. | 8 (4 s) |
| 7:23,5 | Experiment 4 dibuka; chamber 3 dipilih. | Kita buka Experiment 4, lalu ikuti chamber 3. | 8 (4 s) |
| 7:31 | Grafik seluruh eksperimen. | Kelima sensor punya grafik untuk seluruh durasi eksperimen. | 8 (4 s) |
| 7:40 | Tooltip pada grafik. | Tooltip memudahkan mahasiswa mencatat nilai tertentu tanpa menebak dari grafik. | 10 (5 s) |
| 7:52,5 | Tabel statistik. | Ringkasan statistiknya siap dipakai untuk laporan praktikum. | 7 (3,5 s) |
| 8:03,5 | Tombol unduh CSV; isi berkas. | Datanya juga bisa diunduh dalam format CSV, lalu diolah di Excel atau perangkat lunak statistik. | 15 (7,5 s) |
| 8:17 | Tab Compare; baris diubah dan ditambah. | Tab Compare menggabungkan beberapa chamber pada grafik yang sama. Setiap baris memilih satu eksperimen dan satu chamber, dan baris baru bisa ditambahkan kapan saja. | 24 (12 s) |
| 8:34,5 | Dua garis chamber 3. | Perbedaan antar-eksperimen pun langsung terlihat. | 5 (2,5 s) |

## 5c. Demonstrasi: dashboard di ponsel (8:41,5–9:01,9)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 8:42 | Dashboard yang sama di layar ponsel. | Tampilan yang sama menyesuaikan diri di ponsel, jadi praktikan bisa memantau botolnya dari mana saja, bahkan saat tidak berada di laboratorium. | 21 (10,5 s) |

## Penutup (9:01,9–9:35,5)

| Waktu | Gambar | Narasi | Kata |
|---|---|---|---|
| 9:01,9 | Ponsel; kamera masuk ke tanda RuSim. | *(diam)* | – |
| 9:11 | Kartu akhir dengan alamat situs dan kode QR. | Dashboard-nya bisa dicoba langsung: pindai kode QR ini. | 8 (4 s) |
| 9:21,5 | Kredit. | *(diam)* | – |
| 9:32 | Kredit. | Terima kasih. | 2 (1 s) |

---
Dibuat untuk tim RuSim, 2026-11-30. Periksa tumpang tindih dengan `python3 tools/check-teks.py`.
