# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** Di dalam `bad_app.py` sendiri tidak ada pelanggaran langsung, tetapi file ini menyimpan kredensial asli (password database dan API key live) dan path milik satu developer. Jika file ini di-commit ke repository, rahasia tersebut ikut tersimpan di riwayat version control dan terbawa ke semua deploy/clone. Satu codebase seharusnya sama untuk semua deploy (dev, staging, produksi), dan perbedaannya hanya ada di konfigurasi, bukan di kode.

**Perbaikan:** Kode dan konfigurasi dipisah. Semua nilai yang berbeda antar deploy dipindah ke environment variable, sehingga satu codebase di satu repository GitHub bisa dipakai di semua lingkungan. File `.env` (jika dipakai lokal) tidak di-commit. Kredensial yang sempat tertulis di `bad_app.py` dianggap sudah bocor dan perlu diganti (rotate) jika ini aplikasi sungguhan.

## Factor II — Dependencies

**Temuan:** `bad_app.py` memakai package `requests` tetapi tidak ada `requirements.txt` atau file dependency lain yang mendeklarasikannya. Aplikasi mengasumsikan `requests` sudah terpasang di sistem, dan versinya tidak terkunci sehingga hasilnya bisa berbeda antar mesin.

**Perbaikan:** Dibuat `app/requirements.txt` dengan versi terkunci:

```
requests==2.32.3
```

Dependency dipasang dengan `pip install -r requirements.txt`, sebaiknya di dalam virtual environment (`python -m venv venv`) supaya terisolasi dari package sistem.

## Factor III — Config

**Temuan 1:** Kredensial dan endpoint yang hardcoded: `DATABASE_URL` (berisi username dan password database serta host internal), `PAYMENT_API_KEY` (API key live payment gateway), dan URL endpoint payment gateway di dalam fungsi `kirim_notifikasi_pembayaran`.

**Perbaikan 1:** `DATABASE_URL` dan `PAYMENT_API_KEY` dibaca lewat `os.environ` dan wajib ada (aplikasi berhenti dengan pesan error jika belum di-set). Endpoint payment dibaca dari `PAYMENT_API_URL` dengan nilai default. Contoh menjalankan:

```
export DATABASE_URL="postgresql://user:password@host:5432/orders"
export PAYMENT_API_KEY="isi-key-di-sini"
python app/fixed_app.py
```

**Temuan 2:** `LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"` adalah path lokal milik satu developer, sehingga tidak akan ada di server lain.

**Perbaikan 2:** Path dibaca dari environment variable `LOG_PATH` dengan default relatif `logs/app.log`, dan folder dibuat otomatis jika belum ada.

## Ringkasan Perubahan di `fixed_app.py`

- `DATABASE_URL` dan `PAYMENT_API_KEY` dipindah dari hardcoded ke environment variable (wajib ada).
- Endpoint payment gateway dipindah ke `PAYMENT_API_URL` (opsional, ada default).
- `LOG_PATH` dipindah ke environment variable dengan default path relatif, folder log dibuat otomatis.
- Output `print` tidak lagi menampilkan URL database lengkap (agar password tidak bocor ke log/terminal).
- Ditambahkan `app/requirements.txt` dengan `requests` versi terkunci.
