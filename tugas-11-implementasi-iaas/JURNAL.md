# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan:
- Skenario dipilih: Backup otomatis terjadwal.
- Alasan: Kami memilih skenario backup otomatis karena pencadangan data merupakan salah satu kebutuhan penting dalam pengelolaan server. Dengan menggunakan cron, proses backup dapat dijalankan secara berkala tanpa perlu dilakukan secara manual. Selain itu, penggunaan rsync membantu proses penyalinan dan sinkronisasi file dari folder sumber ke folder tujuan.

## Kendala saat build/run
- ...

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/): ...

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 05 Desember 2026 | Gemini | Untuk skenario jadwal backup otomatis, apakah cron saja cukup? atau perlu menambahkan perintah lain seperti curl atau rsync? | Cron hanya berfungsi sebagai penjadwal waktu, sehingga perlu menambahkan perintah rsync untuk menyalin data folder secara sinkron, sedangkan curl berfunsi untuk transfer data HTTP/API. | Menginstallasi paket rsync pada dockerfile dan menerapkannya pada provision.sh |
