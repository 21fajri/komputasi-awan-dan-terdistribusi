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


## Proses perbaikan

- Dependency dicatat dalam `app/requirements.txt`.
- Konfigurasi dipindahkan ke environment variable.
- Penulisan log diarahkan ke `stdout` agar tidak bergantung pada folder komputer
  tertentu.

## Refleksi Kelompok 
- Berdasarkan hasil diskusi kelompok, temuan yang paling mudah dikenali adalah pelanggaran Factor III pada berkas bad_app.py. Konfigurasi sensitif dan spesifik lingkungan seperti DATABASE_URL yang memuat username serta password, PAYMENT_API_KEY (sk_live_...), dan LOG_PATH (/Users/developer-a/foodgo/logs/app.log) tertulis langsung di dalam kode sumber. Sementara itu, temuan yang memerlukan diskusi lebih lanjut meliputi Factor I (Codebase) yang tidak dapat disimpulkan hanya dari membaca isi berkas Python karena harus diperiksa melalui alur kerja Git dan riwayat commit repositori, serta Factor II (Dependencies) karena penggunaan pustaka requests belum disertai berkas requirements.txt sehingga versinya perlu dikunci menjadi requests==2.32.4 dan diisolasi menggunakan venv. Secara keseluruhan, kelompok menyimpulkan bahwa pemindahan konfigurasi ke environment variable, pengalihan log ke stdout, dan penguncian versi dependensi akan menjaga konsistensi aplikasi saat berpindah antar perangkat pengembang maupun ke server produksi.

## Kendala Dan Penyelesaian
- Pada file requirements.txt sempat ada karakter literal \n di belakang baris yang membuat error dan diselesaikan dengan menghapus \n tersebut menjadi requests==2.32.4.
- Kendala perbedaan shell pada Windows terjadi ketika perintah aktivasi PowerShell seperti Activate.ps1 tidak berjalan di Command Prompt (cmd.exe). Permasalahan ini diselesaikan dengan menggunakan berkas aktivasi khusus Command Prompt, yaitu venv\Scripts\activate.bat. Selain itu, pengaturan maupun pengosongan nilai environment variable di Command Prompt dilakukan menggunakan perintah set VAR=nilai untuk mengisi dan set VAR= untuk mengosongkan, tanpa menambahkan tanda kutip.

## Hasil Pengujian 
- Instalasi dependensi yang terdokumentasi pada bukti/install-dependency.png dilakukan dengan menjalankan perintah pip install -r app\requirements.txt di dalam venv, dan berhasil menginstal requests-2.32.4.
- Pengujian tanpa environment variable pada bukti/uji-tanpa-env.png dilakukan dengan mengosongkan DATABASE_URL, PAYMENT_API_URL, dan PAYMENT_API_KEY, sehingga saat menjalankan python app\fixed_app.py muncul pesan RuntimeError bahwa environment variable DATABASE_URL belum diatur.
- Pengujian dengan environment variable dummy pada bukti/uji-dengan-env.png menunjukkan bahwa setelah ketiga variabel diisi nilai uji coba, perintah python app\fixed_app.py berjalan sukses dan mencetak log waktu 2026-12-18 18:39:16,083 INFO Aplikasi FoodGo dimulai dan konfigurasi wajib tersedia ke stdout.
- Verifikasi Factor I Codebase pada bukti/bukti-codebase-git.png dilakukan menggunakan perintah git log --oneline -n 5 -- . yang membuktikan bahwa perubahan kode dilacak dalam satu repositori Git.

## Log Penggunaan AI

Penggunaan AI dalam penyusunan awal berkas ini dicatat secara terbuka. Sesuaikan
catatan dengan aktivitas aktual kelompok dan aturan dosen yang berlaku.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan bantuan | Bagian yang diperiksa/diubah oleh kelompok |
|---|---|---|---|---|
| 18-12-2026 | ChatGPT | Membantu meninjau dan menyusun ulang proyek Tugas 13 SaaS & Twelve-Factor App dari berkas instruksi yang diberikan. | Bantuan untuk memahami struktur tugas, menyiapkan contoh dokumentasi audit, dan menyusun contoh implementasi perbaikan. | Kelompok perlu membaca ulang kode, memastikan konfigurasi lingkungan, menjalankan pengujian sendiri, dan menyesuaikan refleksi serta bukti dengan pekerjaan aktual. |
