# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- Nama platform & alasan: PythonAnywhere, karena menyediakan layanan hosting aplikasi Python melalui paket Beginner (Free) tanpa memerlukan kartu kredit. Platform ini memungkinkan pengembang menjalankan aplikasi Flask tanpa harus mengelola sistem operasi dan web server secara manual. sedangkan render walapun ada free tapi harus kaitkan kartu dulu.

## Kendala saat deploy
- Error build/start yang ditemui dan cara mengatasinya: Tidak ada

## Link aplikasi aktif
- URL aplikasi: [https://spectre9905.pythonanywhere.com/]
- Halaman utama (/): [http://localhost:5000/]
- Endpoint health check (/health): [http://localhost:5000/health]

## Langkah Konfigurasi Dashboard PythonAnywhere
- Proses implementasi dan deployment aplikasi berbasis PaaS di PythonAnywhere diawali dengan masuk ke akun free tier Beginner (ahmadnurfajri) tanpa menggunakan kartu kredit, lalu membuka Bash console dari Dashboard untuk melakukan git clone repositori GitHub kelompok ke direktori /home/ahmadnurfajri/komputasi-awan-dan-terdistribusi. Selanjutnya, dilakukan navigasi ke direktori tugas-12-implementasi-paas/app guna memeriksa versi Python yang tersedia (Python 3.13.1), membuat virtual environment (python3 -m venv ~/venv), mengaktifkannya (source ~/venv/bin/activate), serta menginstal seluruh dependensi yang tercatat pada requirements.txt (Flask 3.0.3 dan Gunicorn 22.0.0), dengan dokumentasi pada bukti/log-deploy.png. Tahap berikutnya adalah membuat web app baru melalui tab Web dengan memilih Add a new web app, melanjutkan pada domain ahmadnurfajri.pythonanywhere.com, serta menentukan Manual configuration dengan versi Python 3.13 agar selaras dengan virtual environment. Pada bagian Code dan Virtualenv, path diarahkan masing-masing ke /home/ahmadnurfajri/komputasi-awan-dan-terdistribusi/tugas-12-implementasi-paas/app dan /home/ahmadnurfajri/venv (bukti/dashboard-webapp.png). Setelah itu, berkas konfigurasi WSGI (/var/www/ahmadnurfajri_pythonanywhere_com_wsgi.py) disesuaikan dengan menambahkan path folder app ke dalam sys.path dan mengimpor objek Flask melalui perintah from app import app as application sebelum menyimpannya (bukti/konfigurasi-wsgi.png). Terakhir, tombol Reload pada tab Web ditekan untuk mengaktifkan perubahan konfigurasi, diikuti dengan pengujian akses publik ke endpoint https://ahmadnurfajri.pythonanywhere.com/ dan https://ahmadnurfajri.pythonanywhere.com/health melalui peramban guna memastikan aplikasi merespons secara normal, sebagaimana terlampir pada bukti/halaman utama.png dan bukti/healthcheck.png.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
