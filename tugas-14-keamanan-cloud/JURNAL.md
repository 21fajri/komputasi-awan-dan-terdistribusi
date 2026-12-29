# Jurnal Proses — Tugas 14

## Hasil scan Gitleaks
Pemindaian rahasia di repositori dilakukan menggunakan Gitleaks yang dipasang di Windows baik lewat winget maupun pemasangan manual, lalu dijalankan dengan perintah gitleaks detect dari folder utama repositori. Proses ini memeriksa 88 commit dalam 702 ms dan menyimpan hasilnya ke bukti/gitleaks-report.json.

Dari hasil itu, terdeteksi tiga temuan identik untuk PAYMENT_API_KEY pada berkas tugas-13-saas-twelve-factor/app/bad_app.py, yang muncul di commit 5bdf092f, a20d7897, dan 569ed1a8. Karena nilai ini hanya dummy key untuk latihan Tugas 13 dan bukan kredensial asli, pencabutan kunci maupun penulisan ulang riwayat Git tidak diperlukan  cukup dicatat di README.md dan dilampirkan tangkapan layarnya di bukti/01-gitleaks-scan-terminal.png. Namun jika kebocoran serupa terjadi pada key produksi, langkah wajibnya adalah mencabut dan merotasi kunci tersebut, lalu membersihkan riwayat Git agar kredensial tidak lagi tersimpan.

## Kendala setup GitHub Secrets/Actions
- Pada bagian Annotations GitHub Actions, muncul peringatan bahwa Node.js 20 sudah usang, tetapi peringatan ini tidak menghentikan proses sehingga status workflow tetap Success.

- perintah curl ke httpbin.org mengirimkan header ke server luar, sehingga pengujian ini  hanya menggunakan dummy key dan mengarahkan hasil respons ke /dev/null agar tidak memenuhi log.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| - | - | - | - | - |
