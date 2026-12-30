# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.

   Aplikasi FoodGo berhasil dideploy menggunakan platform PythonAnywhere dengan layanan gratis (Beginner).
   Link aplikasi: https://fahmifajarmaulana.pythonanywhere.com/

**Bukti hasil deployment:**
#### -Halaman Utama

![Halaman Utama](bukti/halaman-utama.png)

#### -Health Check

![Health Check](bukti/health-check.png)

#### -Dashboard PythonAnywhere

![Dashboard PythonAnywhere](bukti/dashboard-pythonanywhere.png)

3. Tabel perbandingan tanggung jawab kami vs tanggung jawab platform

| Komponen | IaaS (Tugas 11) | PaaS (PythonAnywhere) |
|---|---|---|
| Hardware, jaringan fisik, data center | Penyedia | Platform |
| Virtualisasi | Penyedia | Platform |
| Sistem operasi dan *patching* keamanan | Kami | Platform |
| *Runtime* Python | Kami (instal sendiri) | Platform menyediakan, kami memilih versinya |
| Web server dan konfigurasi port | Kami | Platform |
| TLS/HTTPS | Kami (pasang dan perbarui sertifikat) | Platform menyediakan untuk domain `pythonanywhere.com` |
| Dependensi aplikasi (`requirements.txt`) | Kami | Kami |
| Kode aplikasi | Kami | Kami |
| Konfigurasi aplikasi (file WSGI, *reload* aplikasi) | Kami | Kami |
| Data, *secret*, dan keamanan akun | Kami | Kami |
| Memantau *error log* dan batas pemakaian | Kami | Kami (log dan infrastrukturnya disediakan platform) |

Kesimpulannya, dengan PaaS kami tidak perlu mengurus OS, *patching*, web server, port, dan sertifikat HTTPS. Namun kode, dependensi, data, dan konfigurasi aplikasi tetap menjadi tanggung jawab kami.

4. Jika aplikasi membutuhkan library sistem operasi khusus

Pada PythonAnywhere kami tidak memiliki akses *root*, sehingga tidak bisa memasang paket sistem (misalnya lewat `apt install`) atau driver khusus. Jika library yang dibutuhkan belum tersedia di platform, instalasi atau *import* di aplikasi bisa gagal. Pilihannya adalah mencari library Python alternatif, meminta penyedia menambahkannya, atau pindah ke IaaS/kontainer *custom*.

IaaS atau kontainer *custom* (Tugas 11) lebih tepat jika:

- Aplikasi membutuhkan paket sistem atau driver tertentu, misalnya driver database atau perangkat khusus.
- Aplikasi membutuhkan versi OS atau library tertentu agar lingkungan pengembangan dan produksi sama.
- Aplikasi perlu menjalankan layanan tambahan, *background process*, atau membuka port non-HTTP.
- Tim perlu mengatur sendiri konfigurasi web server, jaringan, atau keamanan.

Sebagai gantinya, tim harus mengurus sendiri lebih banyak hal. Pada kontainer, tim perlu memperbarui *base image* dan dependensi sistem. Pada IaaS, tim juga perlu mengurus *patching* OS. Driver yang berupa modul kernel umumnya tidak cukup dengan kontainer, karena kontainer memakai kernel milik *host*, sehingga membutuhkan VM (IaaS).

PaaS lebih cocok untuk aplikasi web standar seperti aplikasi Flask FoodGo ini, yang dependensinya cukup dipasang lewat `pip`.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
