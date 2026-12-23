# P03-C34 — Validasi Domain, Kodomain, dan Range Konfigurasi Multi-Materi

**Status: IMPLEMENTED / C34_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Implementasi
Modul `assets/c34-set-oracle.js` memvalidasi deklarasi domain, kodomain, dan range untuk model linear dan kuadrat dengan koefisien numerik finite. Template C30 menolak konfigurasi sebelum render apabila oracle model C33 atau oracle himpunan C34 gagal.

**Domain finite**: nilai domain harus unik dan finite; tabel wajib memuat tepat satu pasangan untuk setiap nilai domain dalam urutan yang dideklarasikan. Range adalah himpunan tepat dari semua keluaran (tanpa duplikasi); kodomain finite harus memuat setiap keluaran, sedangkan kodomain real diperbolehkan. Perbedaan kodomain dan range dipertahankan.

**Domain real**: kodomain real; fungsi linear dengan gradien bukan nol mempunyai range real, sedangkan fungsi konstan mempunyai range singleton. Fungsi kuadrat mempunyai range interval tertutup ke atas atau ke bawah menurut tanda koefisien utama, dengan batas `c-b²/(4a)`. Ini hanya memvalidasi deklarasi berbasis model, bukan menggambar semua titik domain real.

## Contoh internal
- Linear: f(x)=2x+1; domain {−1,0,1}; kodomain ℝ; range {−1,1,3}.
- Kuadrat: f(x)=x²−4x+3; domain {0,1,2,3,4}; kodomain ℝ; range {−1,0,3}.
- Kuadrat real f(x)=x²−4x+3; domain dan kodomain ℝ; range [−1,∞).

## Pengujian
Sembilan tes Chromium C34 memeriksa kedua konfigurasi, range salah, kodomain tidak memuat output, domain berulang, tabel tak lengkap, interval real kuadrat benar/salah, fungsi linear konstan, dan kegagalan render. Workflow C34 menjalankan kembali 9 tes C30, 10 tes C31, 7 tes C33, dan 9 tes C34: target **35 tes browser**. Belum ada hasil CI final pada saat dokumentasi dibuat.

## Batas penting
Oracle bukan pembukti formal, tidak memeriksa teks pedagogis, tidak mendukung domain interval terbatas, domain pecahan nonnumerik, fungsi rasional, atau seluruh konsep surjektivitas. Perbandingan floating-point menggunakan toleransi sehingga nilai numerik yang sangat dekat dapat diperlakukan sama. Untuk domain real, tabel contoh tidak dimaksudkan mencakup seluruh domain. Penilaian akademik independen, NVDA manual, dan uji siswa tetap ditunda. PR #8 draft; tidak ada merge, freeze, publikasi, atau perubahan main/baseline SD/SMP.
