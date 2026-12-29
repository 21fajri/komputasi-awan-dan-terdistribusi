# Tugas 14 (Pekan 14) — Keamanan Cloud

**Materi terkait:** Shared Responsibility Model, Identity & Access Management (IAM).

## Studi Kasus

Terjadi kebocoran data karena *access key* cloud (kredensial API) **ter-commit ke repositori GitHub publik**. Ini salah satu insiden keamanan cloud paling umum — bot pemindai otomatis di internet menemukan kredensial semacam ini **dalam hitungan menit** setelah ter-push ke repo publik.

## Tugas Kelompok

### Bagian 1 — Scan Repositori Sendiri (Wajib, Gratis, Cukup Laptop)

Gunakan **[Gitleaks](https://github.com/gitleaks/gitleaks)** (tool open-source gratis, jalan sepenuhnya lokal, tidak mengirim data kalian ke server manapun) untuk memindai **seluruh riwayat commit** repo fork kalian, mencari kredensial yang mungkin pernah ter-commit (termasuk dari tugas-tugas sebelumnya).

Instalasi (pilih sesuai OS, semua gratis):
```bash
# Mac (Homebrew)
brew install gitleaks

# Linux/Windows: download binary dari https://github.com/gitleaks/gitleaks/releases
```

Jalankan dari root repo kalian:
```bash
gitleaks detect --source . --verbose --report-path tugas-14-keamanan-cloud/bukti/gitleaks-report.json
```

- Jika ditemukan kredensial (termasuk yang sengaja dibuat contoh di Tugas 13 `bad_app.py` — itu memang ditaruh di sana **sebagai bahan latihan**, bukan kredensial asli), dokumentasikan temuannya.
- Simpan laporan (`gitleaks-report.json`) di folder `bukti/`.

### Bagian 2 — Praktik GitHub Secrets

1. Buat **GitHub Secret** di repo fork kalian (Settings → Secrets and variables → Actions), misalnya secret bernama `DUMMY_API_KEY` berisi nilai contoh (bukan kredensial asli).
2. Lengkapi `# TODO` di [`../.github/workflows/tugas-14-ci-example.yml`](../.github/workflows/tugas-14-ci-example.yml) — workflow GitHub Actions sederhana yang **memakai** secret tersebut sebagai environment variable saat berjalan, TANPA pernah menampilkan nilainya di log. **Catatan penting:** GitHub Actions hanya mengenali workflow yang berada di `.github/workflows/` pada **root repositori**, bukan di dalam folder tugas — karena itu file workflow-nya ditaruh di root, cukup dibatasi (`paths:`) agar hanya terpicu saat folder `tugas-14-keamanan-cloud/` berubah.
3. Jalankan workflow (push ke repo, atau trigger manual di tab Actions), tunjukkan di log bahwa secret tidak pernah tercetak dalam bentuk plain text (GitHub otomatis mask nilai secret di log — buktikan ini).
4. Screenshot halaman Settings → Secrets (tanpa membuka nilai secret-nya, cukup nama secretnya) dan log run workflow, simpan di `bukti/`.

### Bagian 3 — Analisis Shared Responsibility Model

Tulis di `README.md`:
1. Dalam kebocoran *access key* di skenario ini, bagian mana yang jadi **tanggung jawab penyedia cloud** dan bagian mana yang jadi **tanggung jawab pengguna** (developer)? Gunakan kerangka *Shared Responsibility Model*.
2. Kaitkan dengan `.gitignore` — jelaskan kenapa file `.env` (berisi config asli, ingat Tugas 13) **tidak boleh** ikut ter-commit, dan bagaimana `.gitignore` mencegah ini (lihat contoh di `.gitignore` folder ini).
3. Jelaskan konsep **least privilege** dalam IAM — kenapa access key sebaiknya dibatasi izinnya (mis. hanya bisa baca, tidak bisa hapus) dibanding memberi akses penuh (admin/root) ke semua service.

## Struktur Submission

```
tugas-14-keamanan-cloud/
├── README.md                          # Analisis Shared Responsibility Model + Least Privilege
├── JURNAL.md
├── .gitignore                          # Sudah disediakan sebagai contoh
├── .env.example                        # Template config (nilai asli TIDAK PERNAH di-commit)
└── bukti/
    ├── gitleaks-report.json
    └── (screenshot GitHub Secrets settings, log workflow run)

# Catatan: file workflow-nya ada di root repo, BUKAN di folder ini:
# .github/workflows/tugas-14-ci-example.yml   # Lengkapi TODO di sini
```

## Rubrik Penilaian (Tugas 14)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Hasil scan Gitleaks & dokumentasinya | 25% | Laporan lengkap, temuan (jika ada) dijelaskan |
| Implementasi GitHub Secrets & workflow | 30% | Secret dipakai benar, tidak pernah tercetak plain text di log |
| Analisis Shared Responsibility Model | 30% | Pemetaan tanggung jawab spesifik ke skenario kebocoran, bukan definisi umum |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI gambaran umum Shared Responsibility Model/IAM untuk brainstorming; **tidak boleh** meminta AI menuliskan isi `# TODO` di workflow atau analisis akhir. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `README.md` wajib menjelaskan mengapa GitHub bisa otomatis mem-mask nilai secret di log Actions (apa mekanismenya, dan apa keterbatasannya — mis. tetap bisa bocor jika secret di-decode/encode ulang dalam log).

## Analisis Kelompok

1. **Dokumentasi 3 temuan Gitleaks**, 
Pemindaian riwayat repositori menggunakan Gitleaks mencakup 88 commit dan selesai dalam 702 ms, dengan keluaran laporan di gitleaks-report.json. Dari pemindaian itu, ditemukan satu pola kebocoran yang identik pada 3 commit untuk secret PAYMENT_API_KEY (aturan stripe-access-token, entropi 4.327567) di  tugas-13-saas-twelve-factor/app/bad_app.py, yaitu pada commit 5bdf092f (baris 16, 16 Jul 2026, Rizky Fenado Maulana), a20d7897 (baris 15, 22 Okt 2026, 21fajri), dan 569ed1a8 (baris 15, 25 Okt 2026, 21fajri).

    Temuan ini muncul tiga kali karena Git menyimpan SS dan riwayat perubahan secara kronologis, menghapus atau mengubah baris kredensial di commit terbaru tidak secara otomatis menghapus jejaknya dari commit-commit sebelumnya di git history. Secara status, temuan ini dikonfirmasi sebagai dummy key untuk keperluan latihan Tugas 13, namun apabila kejadian serupa terjadi pada sistem produksi, langkah wajibnya adalah segera melakukan revoke serta rotasi key dan membersihkan riwayat Git mungkin contohnya menggunakan history rewriting dan force push terkoordinasi.

##
2. **Analisis Shared Responsibility Model**,
Pada skenario access key bocor, Shared Responsibility Model membagi keamanan menjadi dua bagian yaitu penyedia cloud mengurus keamanan infrastruktur dan ketersediaan layanan, sedangkan pengguna atau developer mengurus perlindungan kredensial dan cara pakainya. Penyedia cloud bertugas menjaga keamanan fisik, server, jaringan, serta layanan IAM dan secret management. Mereka juga menyediakan fitur kontrol seperti aturan izin IAM, pencabutan atau rotasi kunci, serta catatan audit seperti CloudTrail. Namun batasnya jelas jika sebuah kunci memang sah secara teknis, penyedia cloud tidak bisa membedakan apakah pemakainya adalah pemilik asli atau bot penyerang.

    Sebaliknya, pengguna atau developer harus menjaga agar access key tidak ditulis langsung di kode maupun diunggah ke repositori publik. Praktik yang perlu dilakukan mencakup penyimpanan di secret manager atau GitHub Secrets, pemindaian rahasia sebelum commit memakai alat seperti Gitleaks, pengaturan IAM, pemantauan log untuk aktivitas mencurigakan, serta pencabutan dan rotasi kunci secepatnya jika bocor. Kesimpulannya, saat access key ikut ter-commit ke GitHub publik, tanggung jawab utamanya ada pada pengguna, bukan pada penyedia cloud.

##
3. **Peran .gitignore, .env, dan .env.example**, Dalam pengelolaan konfigurasi proyek, file .env, .gitignore, dan .env.example bekerja sama agar rahasia aplikasi tidak bocor. File .env menyimpan kredensial asli seperti API key, alamat database, atau token. Jika file ini ikut tercommit ke repositori publik, bot pemindai bisa langsung membacanya, dan jejaknya akan tetap tersimpan di riwayat Git meski belakangan dihapus.

    Untuk mencegah hal itu, .gitignore berfungsi memberi tahu Git agar mengabaikan file atau pola tertentu seperti .env, *.pem, atau *.key saat mengecek status maupun menyiapkan commit. Namun aturan ini punya batas yaitu .gitignore tidak berlaku surut untuk file yang sudah terlanjur dilacak atau di commit sebelumnya. Jika sudah telanjur masuk, file tersebut perlu dilepas dari pelacakan Git memakai git rm --cached, lalu kredensialnya diganti dan riwayatnya dibersihkan. Sebagai gantinya, .env.example aman untuk di commit karena hanya memuat daftar nama variabel dan contoh format kosong sebagai panduan setup bagi anggota tim, tanpa nilai rahasia yang asli.

##
4. **Least Privilege dalam IAM**, Konsep least privilege pada IAM berarti setiap access key, pengguna, atau layanan hanya diberi hak akses paling minim yang memang dibutuhkan untuk menjalankan tugasnya. Perbedaan dampaknya sangat terasa jika kredensial sampai bocor. Kunci tingkat admin atau root memberi ruang gerak luas bagi penyerang untuk menghapus basis data, menyalakan VM mahal untuk penambangan kripto, mengubah aturan IAM, hingga mengambil alih seluruh akun. Sebaliknya, kunci dengan prinsip least privilege misalnya hanya read only ke satu bucket atau endpoint tertentu membuat area dampaknya jauh lebih sempit, membatasi kerusakan, dan lebih mudah dilacak maupun dicabut. Sebagai pelengkap, kunci sebaiknya dipisahkan per aplikasi, lalu dibatasi masa berlakunya dan dirotasi secara berkala.

##
5. **Mekanisme & Keterbatasan Auto Masking GitHub Actions**, Fitur auto masking di GitHub Actions bekerja dengan mencatat nilai secret yang dipakai ke dalam daftar penyamaran di memori runner saat workflow berjalan. Sebelum setiap baris keluaran ditulis ke log, runner mencocokkan teks persisnya dan menggantinya dengan ***, seperti yang terlihat di screenshot bukti/03-github-actions-log.png.

    Meski begitu, penyamaran ini punya banyak celah. Jika nilai secret diubah bentuknya misalnya di encode ke Base64 atau hex, dibalik urutannya, dipecah per karakter, atau disisipi pemisah pencocokan persis tidak lagi mengenalinya sehingga tetap bisa muncul di log. Risiko juga terjadi jika secret terkirim ke server luar yang tidak tepercaya misalnya saat uji coba curl ke httpbin.org, sehingga wajib memakai dummy key, atau terbaca oleh kode maupun action pihak ketiga karena di dalam runner nilainya tetap ada sebagai teks biasa di memori atau environment. Karena itu, auto masking sebaiknya dipahami hanya sebagai jaring pengaman terakhir, bukan alasan untuk sengaja mencetak secret di workflow.