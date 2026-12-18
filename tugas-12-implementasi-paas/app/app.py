"""
Tugas 12 - Aplikasi Flask sederhana untuk dideploy ke platform PaaS.
"""

import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

# Ganti dengan nama kelompok kalian
NAMA_KELOMPOK = "Kelompok 1"


@app.route("/")
def index():
    waktu_sekarang = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        f"<h1>Tugas 12 - Aplikasi Flask PaaS</h1>"
        f"<p><strong>Nama Kelompok:</strong> {NAMA_KELOMPOK}</p>"
        f"<p><strong>Waktu Server:</strong> {waktu_sekarang}</p>"
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "kelompok": NAMA_KELOMPOK,
        "timestamp": datetime.datetime.now().isoformat()
    }), 200


if __name__ == "__main__":
    # Platform PaaS umumnya menyediakan PORT lewat environment variable.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)