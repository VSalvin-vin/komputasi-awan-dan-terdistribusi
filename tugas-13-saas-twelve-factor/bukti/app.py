"""
Tugas 13 - Versi perbaikan sesuai Twelve-Factor App (Factor I, II, III)

Konfigurasi dibaca dari environment variable, bukan hardcoded.
Variabel yang dibutuhkan:
  DATABASE_URL     (wajib)
  PAYMENT_API_KEY  (wajib)
  PAYMENT_API_URL  (opsional, default ke endpoint contoh)
  LOG_PATH         (opsional, default ./logs/app.log)
"""

import os
import sys

import requests


def ambil_env_wajib(nama):
    nilai = os.environ.get(nama)
    if not nilai:
        sys.exit(f"Error: environment variable {nama} belum di-set")
    return nilai


DATABASE_URL = ambil_env_wajib("DATABASE_URL")
PAYMENT_API_KEY = ambil_env_wajib("PAYMENT_API_KEY")
PAYMENT_API_URL = os.environ.get(
    "PAYMENT_API_URL", "https://api.paymentgateway.example.com/v1/notify"
)
LOG_PATH = os.environ.get("LOG_PATH", os.path.join("logs", "app.log"))


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal (contoh saja, tidak benar-benar dipanggil)."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
    )
    return response.status_code


def catat_log(pesan):
    folder = os.path.dirname(LOG_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(LOG_PATH, "a") as f:
        f.write(pesan + "\n")


if __name__ == "__main__":
    # Jangan cetak URL lengkap karena mengandung password
    print("Menghubungkan ke database (URL dibaca dari DATABASE_URL)")
    catat_log("Aplikasi dimulai")