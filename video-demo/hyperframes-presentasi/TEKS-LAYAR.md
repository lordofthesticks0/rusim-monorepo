# Teks di Layar: Video Presentasi RuSim

Semua teks yang tampil di video, terpisah dari narasi ([`NASKAH.md`](NASKAH.md)).

## Aturan

- Teks yang persis diucapkan di narasi tidak ditampilkan.
- **Judul bagian** menandai kelima bagian. **Label** hanya menamai benda di gambar
  (nomor komponen, rumus, nama teknologi). **Kartu** berisi judul dan kredit.
- Teks antarmuka aplikasi (display dan dashboard) tetap berbahasa Inggris karena itu
  produk aslinya, dan tidak dicantumkan di sini.
- Video demo tetap memakai caption bahasa Indonesia seperti di bawah. Narasi diatur agar
  tidak mengulang caption itu.

## Bagian yang dibuat untuk video ini

### 1. Latar belakang

| Waktu | Teks | Jenis |
|---|---|---|
| 0:01,5 | Latar belakang | judul bagian |
| 0:13,5 | VFA | label |
| 0:16 | CH₄ | label |
| 0:17 | CO₂ | label |
| 0:25 | anaerob | label |
| 0:32 | RUSITEC | label |
| 0:33,5 | ANKOM RF | label |
| 0:40 | Raspberry Pi 3B · Linux · Chromium | label |

### Judul

| Waktu | Teks | Jenis |
|---|---|---|
| 0:45,6 | RuSim | kartu |
| 0:46,2 | Rancang Bangun Sistem Mikrokontroler Terdistribusi untuk Fermentasi Rumen In Vitro dengan Antarmuka LVGL | kartu |
| 0:47 | Fachri Ahmad Baryza · 140910230006 | kartu |
| 0:47,2 | Indra Budi Pangestu · 140910230007 | kartu |
| 0:47,6 | Tugas Akhir Capstone Design · Teknik Elektro FMIPA · Universitas Padjadjaran · 2026 | kartu |

### 2. Tujuan dan fungsi

| Waktu | Teks | Jenis |
|---|---|---|
| 0:53,5 | Tujuan dan fungsi | judul bagian |
| 1:00,5 | pH · E201C | label |
| 1:01,5 | Suhu · DS18B20 | label |
| 1:04,5 | CO₂ · MH-Z19C | label |
| 1:05,5 | CH₄ · TGS2611 | label |
| 1:06,5 | Tekanan · MPS20N0040D | label |
| 1:14 | Node 1 … Node 6 | label |

### 3. Penjelasan singkat

| Waktu | Teks | Jenis |
|---|---|---|
| 1:28,5 | Penjelasan singkat | judul bagian |
| 1:29,5 | pH 6,30 | label |
| 1:33,5 | ATmega2560 | label |
| 1:39,5 | WT32-ETH01 | label |
| 1:41 | UART 9600 | label |
| 1:47,5 | ESP32-S3 | label |
| 1:48,5 | rusim-line | label |
| 1:55 | HTTPS | label |
| 1:59 | Supabase | label |
| 2:05,5 | Dashboard | label |

### 4. Implementasi sistem

| Waktu | Teks | Jenis |
|---|---|---|
| 2:13,5 | Implementasi sistem | judul bagian |
| 2:29,5 | E201C | label |
| 2:31 | DS18B20 | label |
| 2:49 | WT32-ETH01 | label |
| 2:50,5 | RJ45 | label |
| 2:54 | halaman login WT32 | label |
| 3:01 | RAM | label |
| 3:09 | Supabase · PostgreSQL | label |
| 3:14 | React + TypeScript · Vite | label |
| 3:16 | Netlify | label |
| 3:22 | Sunton ESP32-8048S050C · 800 × 480 | label |
| 3:26,5 | LVGL 9.6 | label |
| 3:39,5 | Demonstrasi sistem | judul bagian |

### Kredit

| Waktu | Teks | Jenis |
|---|---|---|
| 9:22 | Tim | kartu |
| 9:22,2 | Fachri Ahmad Baryza · 140910230006 | kartu |
| 9:22,4 | Indra Budi Pangestu · 140910230007 | kartu |
| 9:23,5 | Dosen pembimbing | kartu |
| 9:23,7 | Ir. Agus Trisanto, M.T., Ph.D. | kartu |
| 9:23,9 | Ir. Muhammad Rasyid Ramdhani, M.T. | kartu |
| 9:24,1 | Ir. Yulianri Rizki Yanza, S.Pt., M.Si., Ph.D., IPM. | kartu |
| 9:25,5 | Program Studi Sarjana Teknik Elektro · FMIPA · Universitas Padjadjaran · 2026 | kartu |

## Caption video demo display

Versi bahasa Indonesia dari `out.mp4` (bab, caption, keterangan).

| Waktu | Bab | Caption | Keterangan |
|---|---|---|---|
| 3:43 | SIMULASI RUMEN IN VITRO | Cara memakai display | Dari login jaringan sampai eksperimen berjalan. |
| 3:50 | LOGIN JARINGAN | Pertama, login ke jaringan | Pindai kode dengan ponsel, lalu login di halaman yang terbuka. |
| 3:58,5 | LOGIN JARINGAN | Layar ini berlanjut sendiri | Display tidak pernah melihat nama pengguna atau kata sandi Anda. |
| 4:07 | RINGKASAN | Empat tab di bagian atas | Ketuk tab, atau geser ke samping, untuk berpindah halaman. |
| 4:15 | RINGKASAN | Kartu run memulai eksperimen | Atur durasi, lalu tahan tombol bulat selama 2 detik. |
| 4:24 | RINGKASAN | Status merangkum seluruh alat | Botol aktif, bacaan hilang, setpoint, dan peralatan. |
| 4:32 | RINGKASAN | Status koneksi dan peringatan di kanan atas | Ketuk chip untuk detail, atau lonceng untuk daftar bacaan yang hilang. |
| 4:41 | DATA | Data menampilkan enam node | Setiap node memuat empat botol. Kartu abu-abu belum terhubung. |
| 4:49 | DATA | Setiap botol menampilkan suhunya | Botol 4 tidak mengirim data, jadi ditandai merah. |
| 4:57,5 | DATA | Lima sensor per botol | CO2, metana, tekanan, pH, dan suhu. |
| 5:05,5 | DATA | Ketuk ubin sensor untuk melihat grafiknya | Grafik mencakup 12 menit terakhir. |
| 5:14 | KONTROL | Atur nomor eksperimen dan durasi | Tahan tombol minus atau plus agar angkanya berubah lebih cepat. |
| 5:23 | KONTROL | Sakelar perlu ditahan 2 detik | Ketukan singkat tidak berpengaruh, jadi tidak ada yang menyala tanpa sengaja. |
| 5:32 | KONTROL | Tahan tombol start selama 2 detik | Cincin terisi selama tombol ditahan. |
| 5:41 | KONTROL | Tanpa database, start diblokir | Pesannya memberi tahu apa yang perlu diperiksa. |
| 5:50 | KONTROL | Berikutnya, buka halaman Info |  |
| 5:56,5 | INFO | Info menampilkan link dan database | Nilai merah menunjukkan masalah. Di sini, WT32 belum terhubung. |
| 6:05,5 | INFO | Di bawahnya: run, antrean unggahan, dan aliran sensor | Beban UI thread menunjukkan seberapa sibuk display. |
| 6:14 | RINGKASAN | Saat run berjalan, Overview menampilkan progres | Durasi terkunci. Tahan tombol stop 2 detik untuk mengakhiri. |
| 6:23,5 | MODE TIDUR | Setelah 60 detik tanpa sentuhan, layar tidur | Sentuhan pertama hanya membangunkannya, jadi tidak ada yang tertekan tanpa sengaja. |
| 6:33,5 | SIMULASI RUMEN IN VITRO |  |  |

## Caption video demo dashboard

Desktop dipakai 0–122 s (mulai 6:39,5). Ponsel dipakai 16,0–36,4 s (mulai 8:41,5) dan
122,0–141,6 s (mulai 9:01,9). Kolom "Ponsel" diisi bila teksnya berbeda.

| Waktu di film desktop | Caption | Ponsel |
|---|---|---|
| 6:40 | Setiap chamber, dari browser mana pun | Setiap chamber, dari ponsel Anda |
| 6:48,6 | Masuk dengan token perangkat |  |
| 6:55,5 | Eksperimen yang berjalan, sekilas |  |
| 7:01,5 | 24 chamber. Yang diam menjadi jingga |  |
| 7:07,7 | Pilih satu untuk membaca lima sensornya |  |
| 7:16,9 | Lihat kembali eksperimen sebelumnya |  |
| 7:23,3 | Buka satu run, lalu pilih chamber |  |
| 7:30,7 | Setiap sensor, setiap bacaan dalam run |  |
| 7:39,9 | Arahkan kursor ke titik mana pun untuk nilai dan waktunya | Ketuk titik mana pun untuk nilai dan waktunya |
| 7:52,3 | Rata-rata, minimum, dan maksimum tiap chamber |  |
| 8:03,3 | Ekspor baris yang Anda lihat sebagai CSV |  |
| 8:16,7 | Tumpuk chamber dari eksperimen mana pun |  |
| 8:34,3 | Chamber 3 dari dua run, dalam satu grafik |  |

| Waktu di film ponsel | Caption |
|---|---|
| 8:41,5 | Eksperimen yang berjalan, sekilas |
| 8:47,5 | 24 chamber. Yang diam menjadi jingga |
| 8:53,7 | Pilih satu untuk membaca lima sensornya |
| 9:01,9 | Pantau langsung. Lihat kembali. Bandingkan. |

## Kartu akhir (dari video demo ponsel)

| Waktu | Teks |
|---|---|
| 9:10,5 | RuSim |
| 9:10,9 | Dashboard Fermentasi Rumen In Vitro |
| 9:11,3 | IAIS Lab · Teknik Elektro · Universitas Padjadjaran |
| 9:12,5 | unpadrumensim.netlify.app |
| 9:16,6 | Pindai untuk membuka dashboard |

---
Dibuat untuk tim RuSim, 2026-11-30. Periksa tumpang tindih dengan `python3 tools/check-teks.py`.
