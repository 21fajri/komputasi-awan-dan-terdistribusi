# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** 1

| Nama                                  | NIM          |
| ------------------------------------- | ------------ |
| Yan Chrisdaniel Partogi rayano Ludjen | 103072400010 |
| Bima Luthfi Nurhakim                  | 103072400030 |
| Jeremy Joving Winargo                 | 103072400085 |
| Ahmad Nur Fajri                       | 103072430007 |

## Factor I — Codebase

**Temuan:** Dari file bad_app.py belum cukup untuk membuktikan apakah proyek
dikelola dengan satu repositori version control atau memiliki beberapa codebase.
Tidak terlihat informasi repositori, riwayat commit, maupun proses deployment
pada file tersebut. Karena itu, faktor ini perlu diperiksa juga pada alur kerja
kelompok, bukan disimpulkan hanya dari isi Python.

**Perbaikan :** Aplikasi sebaiknya dikelola dalam satu repositori Git agar semua kode tersimpan di satu tempat. 
Codebase yang sama digunakan untuk development, testing, dan production, tetapi setiap lingkungan tetap bisa 
memiliki konfigurasi dan proses deployment yang berbeda. Dengan begitu, setiap perubahan kode dapat dilihat 
melalui riwayat commit tanpa perlu membuat salinan proyek yang berbeda untuk setiap lingkungan. Sebagai bukti, 
kelompok dapat melampirkan URL repositori Git dan riwayat commit yang sudah dibuat.

## Factor II — Dependencies

**Temuan:** `bad_app.py` mengimpor pustaka pihak ketiga `requests`, tetapi paket
tersebut tidak dicantumkan pada berkas dependency. Akibatnya, aplikasi dapat
berjalan di komputer yang sudah memiliki `requests`, tetapi gagal pada lingkungan
baru yang belum memasangnya. Versi yang tidak ditentukan juga membuat hasil
instalasi berpotensi berbeda antar mesin.

**Perbaikan:** Dependency dicatat dalam `app/requirements.txt` dengan versi
spesifik:

```text
requests==2.32.4
```

Instalasi dilakukan pada environment Python terisolasi, misalnya:

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r app/requirements.txt
```

## Factor III — Config

**Temuan 1:** `DATABASE_URL` berisi alamat database beserta username dan password
langsung di source code. `PAYMENT_API_KEY` juga ditulis langsung sebagai nilai
tetap. Selain menyulitkan perbedaan konfigurasi antar deployment, kredensial
dapat ikut tersebar ketika kode dibagikan atau repositori dipublikasikan.

**Perbaikan 1:** Kedua nilai dipindahkan ke environment variable `DATABASE_URL`
dan `PAYMENT_API_KEY`. URL endpoint pembayaran juga dijadikan konfigurasi
`PAYMENT_API_URL`. Nilai tersebut diatur pada lingkungan deployment atau secret
manager, bukan disimpan dalam source code. Jangan mencetak nilai rahasia ke log.
Jika kredensial asli pernah ter-commit ke repositori, kredensial perlu dirotasi;
menghapusnya dari file saja tidak menghilangkan salinan di riwayat Git.

**Temuan 2:** `LOG_PATH` menunjuk ke direktori khusus komputer developer
(`/Users/developer-a/...`). Direktori tersebut belum tentu tersedia pada server
atau komputer anggota kelompok lain sehingga proses pencatatan log dapat gagal.

**Perbaikan 2:** Aplikasi menulis log ke `stdout` melalui modul `logging`.
Platform deployment dapat mengumpulkan dan menyimpan output tersebut sesuai
kebutuhannya. Dengan demikian, aplikasi tidak bergantung pada struktur folder
lokal tertentu.

## Alasan & Skenario Kegagalan Config Hardcoded
- Penggunaan environment variable jauh lebih unggul dibandingkan konfigurasi hardcoded karena memisahkan kode dan konfigurasi, sehingga kode program (app/fixed_app.py) tetap identik di semua tempat sementara nilainya disuntikkan dari lingkungan saat aplikasi dijalankan. Hal ini meningkatkan portabilitas antar lingkungan pengembangan, staging, maupun produksi tanpa perlu mengedit file Python setiap berpindah mesin (menjaga Factor I Codebase), sekaligus memudahkan keamanan dan rotasi kredensial karena API key atau kata sandi database dapat diganti langsung pada pengaturan server atau secret manager tanpa mengubah kode maupun membuat commit baru. Sebaliknya, konfigurasi hardcoded dapat memicu beberapa skenario kegagalan serius. Pertama, kebocoran kredensial ke repositori publik ketika DATABASE_URL yang berisi kredensial dan PAYMENT_API_KEY (sk_live_...) ditulis langsung di bad_app.py lalu tidak sengaja terdorong ke GitHub publik, sehingga pihak luar dapat menyalahgunakan akses produksi dan penghapusan pada commit baru tidak cukup karena nilai lama tetap terekam permanen di riwayat git log sehingga seluruh kredensial wajib dirotasi. Kedua, salah target lingkungan yang berisiko merusak data produksi apabila alamat database atau endpoint pembayaran produksi (api.paymentgateway.example.com) tertanam tetap di kode sumber, sehingga saat tim menjalankan pengujian di laptop lokal tanpa menggantinya aplikasi berpotensi terhubung ke database produksi atau memicu transaksi ke sistem pembayaran live, berbeda dengan fixed_app.py yang memanfaatkan fungsi required_config() untuk langsung menghentikan aplikasi melalui RuntimeError jika environment variable belum diatur. Ketiga, asumsi path lokal dan ketidakcocokan multi-server akibat melakukan hardcode path seperti /Users/developer-a/foodgo/logs/app.log yang hanya berjalan di perangkat pembuatnya, namun akan langsung mengalami crash seperti FileNotFoundError atau PermissionError saat dijalankan di sistem operasi developer lain, container Docker, maupun platform PaaS.

## Ringkasan Perubahan di `app/fixed_app.py`

- Menghapus kredensial dan konfigurasi tetap dari source code.
- Membaca `DATABASE_URL`, `PAYMENT_API_KEY`, dan `PAYMENT_API_URL` dari environment.
- Memberikan pesan error yang jelas jika konfigurasi wajib belum tersedia.
- Menambahkan timeout dan pemeriksaan status pada request HTTP.
- Mengganti path log lokal dengan logging ke `stdout`.
- Mempertahankan `bad_app.py` tanpa perubahan sebagai versi sebelum perbaikan.

## Catatan Pengujian

Pengujian lokal dapat dilakukan dengan memasang dependency dari `requirements.txt`,
lalu mengatur environment variable yang diperlukan. Fungsi notifikasi melakukan
request ke layanan eksternal, sehingga pengujian integrasi memerlukan endpoint
pembayaran yang memang disediakan untuk testing. Jangan menggunakan API key
produksi dalam pengujian atau mengunggah rahasia ke repositori.
