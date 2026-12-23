# P03-C32 — Pengujian Konfigurasi Multi-Materi dan Penyempurnaan Template

**Status: IMPLEMENTED / C32_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit baseline
GitHub Actions C30 run **51304720676** berakhir **FAILURE**: 8 dari 9 tes PASS, satu tes `test_table_uses_config_not_hardcoded_markup` FAIL karena mengharapkan karakter minus Unicode `−` padahal nilai numerik pada tabel dirender sebagai minus ASCII `-`. Ini kegagalan asumsi pengujian, bukan kesalahan nilai fungsi. Pengujian diperbaiki agar memeriksa karakter minus yang benar-benar dihasilkan konversi angka JavaScript.

Saat audit awal, workflow C31 run **51305193858** masih QUEUED; jangan menyimpulkan hasilnya dari hasil C30.

## Perbaikan C32
Template `c30-sma-multi-topic-template.html` sekarang memvalidasi data sebelum merender:
- `title`, `explore`, `guide` harus string tidak kosong.
- `hints` harus array tidak kosong berisi string tidak kosong.
- `example` harus array tidak kosong berisi pasangan tepat dua bilangan JavaScript finite, sehingga nilai `NaN`, `Infinity`, string, dan baris tidak lengkap ditolak.
- Konfigurasi invalid memunculkan pesan kesalahan dan tidak menghasilkan tabel parsial.

Dua tes Chromium C31 baru mensimulasikan konfigurasi kuadrat dengan keluaran tabel berupa string dan petunjuk null. Keduanya harus ditolak. Suite C31 menjadi **10 tes baru**, ditambah **9 tes C30** yang diregresikan: total target **19 tes**.

## Invarian matematika
Untuk fungsi kuadrat contoh `f(x)=x²−4x+3` dan domain `{0,1,2,3,4}`, keluaran `[3,0,−1,0,3]` dan range `{−1,0,3}`. Template hanya memvalidasi **bentuk data**, bukan memastikan tabel cocok dengan rumus. Verifikasi matematis tetap memerlukan oracle/tes khusus materi dan review independen sebelum pilot.

## Batas
Belum ada pengujian manual NVDA, uji siswa, signoff akademik, atau penskoran otomatis. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau perubahan main dan baseline SD/SMP. Status akhir CI C32 harus diperiksa sebelum menyatakan PASS.
