"""
Tugas 13 - Contoh aplikasi setelah perbaikan Twelve-Factor App.

Konfigurasi dibaca dari environment variable. Log ditulis ke stdout
agar pengelola deployment dapat mengarahkannya ke sistem log masing-masing.
"""

import logging
import os

import requests


logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger(__name__)


def required_config(name):
    """Ambil konfigurasi wajib dan berikan pesan yang jelas jika belum tersedia."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Environment variable {name} belum diatur. "
            "Atur konfigurasi sebelum menjalankan aplikasi."
        )
    return value


def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway dengan konfigurasi dari environment."""
    payment_api_url = required_config("PAYMENT_API_URL")
    payment_api_key = required_config("PAYMENT_API_KEY")

    response = requests.post(
        payment_api_url,
        headers={"Authorization": f"Bearer {payment_api_key}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=10,
    )
    response.raise_for_status()
    return response.status_code


def catat_log(pesan):
    """Kirim log ke stdout, bukan ke path lokal yang spesifik pada satu komputer."""
    logger.info("%s", pesan)


def main():
    # DATABASE_URL tetap menjadi konfigurasi deployment, bukan nilai di source code.
    # Contoh ini memvalidasi keberadaannya; tidak melakukan koneksi database sungguhan.
    required_config("DATABASE_URL")
    required_config("PAYMENT_API_URL")
    required_config("PAYMENT_API_KEY")

    catat_log("Aplikasi FoodGo dimulai dan konfigurasi wajib tersedia.")


if __name__ == "__main__":
    main()
