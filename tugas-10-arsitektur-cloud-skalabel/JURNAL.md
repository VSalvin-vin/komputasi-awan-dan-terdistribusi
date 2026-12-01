# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance

* Kendala saat konfigurasi upstream: -

## Hasil Load Test Horizontal (3 instance)

* Distribusi request per instance: app1 = 100, app2 = 100, app3 = 100. Total 300 request (concurrency 30), selesai dalam 2,29 detik (±131 req/s), tanpa request gagal. Distribusinya merata karena Nginx memakai algoritma Round Robin.

## Hasil Setelah Scale-up (4 instance)

* Distribusi request per instance:
   * app1 = 75, app2 = 75, app3 = 75, app4 = 75. Total 300 request, selesai dalam 2,62 detik (±115 req/s), tanpa request gagal.
   * app4 ditambahkan saat app1–app3 tetap berjalan (app4 "Up About a minute", instance lain "Up 33 minutes"). Jatah tiap instance turun dari 100 menjadi 75 request.
   * Durasinya sedikit lebih lama dari 3 instance karena semua container berbagi CPU di satu laptop, dan beban 300 request masih bisa ditangani 3 instance.

## Hasil Vertical Scaling (1 instance besar)

* Latensi/kegagalan dibanding horizontal: 1 instance (`app_vertical`) dengan 2 CPU dan 1 GB RAM menyelesaikan 300 request dalam 9,57 detik (±31 req/s), tanpa request gagal. Ini sekitar 4 kali lebih lambat dibanding horizontal 3 instance (2,29 detik). Tidak ada kegagalan, tetapi latensi lebih tinggi karena seluruh 300 request dan 30 koneksi konkuren ditangani satu instance saja, sedangkan pada horizontal beban terbagi ke beberapa instance. Menambah CPU/RAM pada satu instance tidak menghilangkan batas kapasitas satu server tersebut.
## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 01-12-2026 | ChatGPT | Apa saja faktor yang dapat menyebabkan horizontal scaling dengan 4 instance memiliki performa lebih lambat dibandingkan 3 instance? | AI memberikan beberapa kemungkinan, seperti keterbatasan CPU perangkat, penggunaan sumber daya bersama, overhead container, dan variasi hasil pengujian. | Mempertimbangkan faktor tersebut dalam pembahasan dengan mengacu pada hasil pengujian yang diperoleh. |
