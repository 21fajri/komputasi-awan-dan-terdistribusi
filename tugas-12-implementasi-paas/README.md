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
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Analisis Kelompok

1. Link app aktif: https://spectre9905.pythonanywhere.com/
![ss app dari browser](halaman%20utama.png)

2. Tabel Perbandingan Tanggung Jawab (Shared Responsibility Model)

   Dalam komputasi awan, pembagian tugas antara pengguna (*developer*) dan penyedia layanan PaaS mengikuti konsep **Shared Responsibility Model** (Model Tanggung Jawab Bersama). Pada model PaaS, penyedia platform mengelola seluruh infrastruktur hingga *runtime*, sehingga *developer* dapat fokus sepenuhnya pada kode aplikasi dan data.

| Aspek / Lapisan | Tanggung Jawab Kalian (*Developer*) | Tanggung Jawab Platform PaaS (mis. PythonAnywhere) |
| :--- | :--- | :--- |
| **Kode Aplikasi & Logika Bisnis** | Menulis, menguji, dan memelihara kode Flask (`app.py`), *routing*, serta menangani *bug* aplikasi. | Tidak bertanggung jawab atas *error* atau celah keamanan di dalam kode aplikasi. |
| **Data & Konfigurasi Aplikasi** | Mengelola data pengguna, *environment variables*, *API keys*, dan keamanan data sensitif. | Menyediakan mekanisme penyimpanan dan isolasi dasar antar-pengguna. |
| **Dependensi Aplikasi** | Menentukan daftar *library* Python (seperti `Flask`) yang dibutuhkan aplikasi. | Menyediakan *environment* Python dan alat instalasi paket (`pip` / *virtualenv*). |
| **Runtime & Web Server (WSGI)** | Memastikan variabel aplikasi sesuai standar WSGI (mis. objek `app`). | Mengelola versi Python, konfigurasi WSGI, serta *web server / reverse proxy* (Nginx/uWSGI). |
| **Sistem Operasi & Patching** | Tidak perlu mengelola OS sama sekali. | Menginstal, memperbarui (*patching*), dan mengamankan OS *host* secara berkala. |
| **Jaringan, Port & TLS/HTTPS** | Menggunakan URL publik yang diberikan platform. | Mengatur *routing* jaringan, *firewall*, *port binding*, serta penerbitan dan pembaruan sertifikat SSL/HTTPS otomatis. |
| **Infrastruktur Fisik & Server** | Tidak perlu mengelola perangkat keras. | Menjaga ketersediaan (*uptime*), pendinginan, listrik, dan keamanan fisik *data center*. |

3. PaaS menjalankan aplikasi di sandbox terisolasi tanpa akses root atau sudo. Kalau aplikasi Anda memerlukan driver perangkat keras, modul kernel tertentu, atau paket apt/yum yang tidak ada di bawaan PaaS, dua masalah muncul. Build gagal karena Anda tidak bisa menjalankan sudo apt-get install untuk memasang dependensi OS. Aplikasi juga crash saat berjalan dengan ImportError atau OSError, karena sistem tidak menemukan shared library (.so) atau driver yang dicari.

   IaaS atau kontainer custom (Tugas 11) lebih tepat dibanding PaaS saat:

- Aplikasi butuh dependensi OS dan driver khusus. Contohnya library C/C++ tingkat sistem, driver GPU/CUDA untuk machine learning, atau versi tertentu dari ffmpeg dan tesseract yang tidak tersedia di PaaS.
- Anda perlu kontrol penuh atas konfigurasi. Anda mengatur Nginx atau Apache, menyetel kernel Linux, menjalankan background process yang kompleks, dan menyusun firewall serta jaringan privat (VPC).
- Anda ingin portabilitas. Docker membungkus OS, library, dan aplikasi dalam satu image yang berjalan sama di penyedia cloud mana pun, sehingga Anda tidak terikat aturan satu platform PaaS.
- Trafik besar dan stabil menaikkan biaya. PaaS menagih lebih mahal per unit resource daripada VM atau klaster kontainer yang Anda kelola sendiri.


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
