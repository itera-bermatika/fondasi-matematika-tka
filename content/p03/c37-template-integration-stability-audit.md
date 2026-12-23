# P03-C37 — Audit Integrasi dan Stabilitas Template Multi-Materi

**Status: IMPLEMENTED / C37_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit baseline
GitHub Actions C35 run **51307022712** dan C36 run **51307434752** masih **QUEUED** ketika diperiksa pada awal C37. Tidak ada klaim PASS untuk kedua run tersebut. PR #8 tetap draft.

## Perubahan implementasi
Template `c30-sma-multi-topic-template.html` kini menampilkan pesan kegagalan yang **menerima fokus keyboard** ketika konfigurasi tidak dikenal, modul hilang, atau validasi gagal. Pemeriksaan terpadu dan pemanggilan konfigurasi diapit `try/catch` sehingga pengecualian tak terduga dari validator tidak lagi menyebabkan kegagalan JavaScript tanpa pesan. Teks pesan tetap generik agar detail internal tidak ditampilkan kepada pengguna.

Tidak ada perubahan pada rumus, hasil fungsi, atau kontrak himpunan. Keduanya tetap diverifikasi oleh oracle yang terpisah.

## Pengujian C37
Delapan tes Chromium baru memeriksa:
1. Kedua unit memuat tanpa error JavaScript.
2. Topik tidak dikenal menampilkan pesan dan memindahkan fokus.
3. Hilangnya modul matematis menampilkan pesan dan memindahkan fokus.
4. Pengecualian validator yang disuntikkan ditangani.
5. Pergantian materi tidak membawa jawaban sebelumnya.
6. Petunjuk dan pemeriksaan formatif tetap berfungsi di dua materi.
7. Reflow 320/375/768 px.
8. Tidak ada permintaan HTTP(S) ketika membuka template via `file://`.

Workflow `p03-c37-template-stability.yml` menjalankan ulang 9 tes C30, 10 C31, 7 C33, 9 C34, 10 C35, 9 C36, dan 8 C37: **target 62 tes browser**. Hasil akhir CI C37 harus diverifikasi sebelum dinyatakan PASS.

## Batas
Pengujian browser otomatis bukan pengganti NVDA manual atau review akademik. Belum ada pilot siswa, signoff akademik, publikasi, merge, freeze, atau perubahan main/baseline SD/SMP. Status tetap **DO_NOT_FREEZE / NO_GO**.
