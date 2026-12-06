# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan:
- Skenario dipilih: Backup otomatis terjadwal.
- Alasan: Kami memilih skenario backup otomatis karena pencadangan data merupakan salah satu kebutuhan penting dalam pengelolaan server. Dengan menggunakan cron, proses backup dapat dijalankan secara berkala tanpa perlu dilakukan secara manual. Selain itu, penggunaan rsync membantu proses penyalinan dan sinkronisasi file dari folder sumber ke folder tujuan.

## Kendala saat build/run
- ...

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/): 

Pengujian dilakukan untuk memastikan proses backup otomatis berjalan sesuai konfigurasi. Pengujian mencakup proses build Docker image, startup container, aktivasi cron, serta pengujian sinkronisasi file secara otomatis.

### 1. Build dan Startup Container

Docker image berhasil dibangun menggunakan base image `ubuntu:22.04`. Ketika container dijalankan, script `provision.sh` otomatis dieksekusi dan melakukan backup awal.

![Build dan Run Docker](bukti/01-build-dan-run-docker.png)

### 2. Status Container dan Konfigurasi Cron

Container berhasil berjalan dan layanan cron aktif di dalam container. Jadwal backup dikonfigurasi menggunakan cron dengan interval setiap 3 menit.

![Status Docker dan Konfigurasi Cron](bukti/02-status-docker-dan-konfigurasi-cron.png)

### 3. Kondisi Sebelum Backup Otomatis

Pengujian dilakukan dengan menambahkan file baru bernama `baru.txt` ke folder sumber `/data/penting`. Sebelum cron menjalankan jadwal berikutnya, file tersebut belum tersedia di folder tujuan `/data/backup/latest`.

![Sebelum Backup Cron](bukti/03-sebelum-backup-cron.png)

### 4. Kondisi Setelah Backup Otomatis

Setelah cron menjalankan proses backup, file `baru.txt` berhasil muncul di folder `/data/backup/latest`. Isi file juga diperiksa dan menunjukkan teks `data baru dari demo`.

Aktivitas backup otomatis tercatat di `provision.log`, yang menunjukkan bahwa cron berhasil menjalankan proses backup secara berkala.

![Sesudah Backup Cron](bukti/04-sesudah-backup-cron.png)

### 5. Kesimpulan Pengujian

Berdasarkan hasil pengujian, proses backup otomatis berhasil dijalankan menggunakan Docker, cron, dan rsync. File baru yang ditambahkan ke folder sumber berhasil disinkronkan ke folder tujuan setelah jadwal cron berjalan.

Dengan demikian, implementasi otomasi backup terjadwal berhasil berjalan sesuai skenario yang telah direncanakan.
## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 05 Desember 2026 | Gemini | Untuk skenario jadwal backup otomatis, apakah cron saja cukup? atau perlu menambahkan perintah lain seperti curl atau rsync? | Cron hanya berfungsi sebagai penjadwal waktu, sehingga perlu menambahkan perintah rsync untuk menyalin data folder secara sinkron, sedangkan curl berfunsi untuk transfer data HTTP/API. | Menginstallasi paket rsync pada dockerfile dan menerapkannya pada provision.sh |
| 06 Desember 2026 | ChatGPT | Berdasarkan Dockerfile, `provision.sh`, dan hasil pengujian Docker yang telah dilakukan, bantu susun jurnal proses serta dokumentasi bukti otomasi berjalan dalam format Markdown untuk GitHub. | Memberikan saran penyusunan jurnal, menjelaskan alur pengujian backup awal dan backup terjadwal, serta membantu menyusun dokumentasi bukti berdasarkan screenshot dan log hasil pengujian. | Menggunakan saran AI sebagai referensi dalam menyusun `JURNAL.md` dan dokumentasi GitHub. Isi disesuaikan kembali dengan implementasi, perintah Docker, hasil pengujian, dan bukti yang diperoleh selama pengerjaan. |

