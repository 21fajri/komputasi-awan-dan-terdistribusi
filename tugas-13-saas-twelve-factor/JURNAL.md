# Jurnal Proses — Tugas 13

> Lengkapi bagian refleksi dengan proses yang benar-benar dilakukan oleh anggota
> kelompok. Jangan mengisi tanggal, diskusi, commit, atau hasil pengujian yang
> belum terjadi.

## Proses audit

- Pemeriksaan awal: meninjau struktur file dan menandai bagian yang berkaitan
  dengan codebase, dependency, serta konfigurasi.
- Hal yang perlu dikonfirmasi kelompok: praktik penggunaan Git dan pembagian
  deployment, karena informasi tersebut tidak dapat dipastikan hanya dari
  `bad_app.py`.
- Temuan yang perlu dibahas: ketergantungan eksternal perlu dicatat agar proses
  instalasi konsisten; konfigurasi deployment sebaiknya tidak ditanam di kode.

**Refleksi kelompok:** [Tuliskan temuan yang paling mudah dikenali, temuan yang
memerlukan diskusi, dan alasan kelompok mengambil kesimpulan tersebut.]

## Proses perbaikan

- Dependency dicatat dalam `app/requirements.txt`.
- Konfigurasi dipindahkan ke environment variable.
- Penulisan log diarahkan ke `stdout` agar tidak bergantung pada folder komputer
  tertentu.

**Kendala dan penyelesaian:** [Tuliskan kendala yang benar-benar dialami saat
menyiapkan environment, mengatur variabel, atau menguji aplikasi.]

**Hasil pengujian:** [Catat perintah yang dijalankan, hasil aktual, dan bukti
berupa screenshot atau output terminal pada folder `bukti/`.]

## Log Penggunaan AI

Penggunaan AI dalam penyusunan awal berkas ini dicatat secara terbuka. Sesuaikan
catatan dengan aktivitas aktual kelompok dan aturan dosen yang berlaku.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan bantuan | Bagian yang diperiksa/diubah oleh kelompok |
|---|---|---|---|---|
| 18-12-2026 | ChatGPT | Membantu meninjau dan menyusun ulang proyek Tugas 13 SaaS & Twelve-Factor App dari berkas instruksi yang diberikan. | Bantuan untuk memahami struktur tugas, menyiapkan contoh dokumentasi audit, dan menyusun contoh implementasi perbaikan. | Kelompok perlu membaca ulang kode, memastikan konfigurasi lingkungan, menjalankan pengujian sendiri, dan menyesuaikan refleksi serta bukti dengan pekerjaan aktual. |
