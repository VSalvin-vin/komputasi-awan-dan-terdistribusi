# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: Pada awal pemeriksaan, kelompok kami menemukan beberapa masalah pada bad_app.py, seperti username dan password database serta API key yang masih ditulis langsung di dalam kode. Selain itu, package requests juga belum dicantumkan pada file dependency. Setelah didiskusikan kembali, kami juga mengidentifikasi URL payment gateway yang masih ditulis langsung di kode dan penggunaan path log yang masih mengarah ke folder milik developer. Selanjutnya, kelompok mencocokkan setiap temuan dengan ketiga faktor Twelve-Factor App yang menjadi fokus tugas.

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: Kendala yang dihadapi kelompok kami adalah mengubah konfigurasi yang sebelumnya ditulis langsung di dalam kode menjadi environment variable. Kelompok kami juga perlu memastikan bahwa aplikasi tetap bisa berjalan setelah perubahan dilakukan. Selain itu, kelompok harus menambahkan pengecekan agar aplikasi memberikan pesan error jika konfigurasi wajib belum diisi. Untuk path log, kelompok mengubah lokasinya agar tidak bergantung pada folder di komputer developer. Kelompok juga menambahkan file requirements.txt untuk mencantumkan package yang digunakan beserta versinya.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 18 Desember 2026 | Gemini | Apa saja pelanggaran yang mungkin terjadi pada faktor I-III Twelve-Factor App dan cara memverifikasinya | Memberi gambaran umum pelanggaran serta cara memverifikasi | Memahami pelanggaran apa saja yang mungkin terjadi dan cara memverifikasinya sebelum memperbaiki kode |
