# P03-C33 — Validasi Matematis Otomatis untuk Konfigurasi Materi

**Status: IMPLEMENTED / C33_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Implementasi
Modul `assets/c33-math-oracle.js` memvalidasi tabel numerik terhadap model polinomial eksplisit tanpa `eval`, parsing rumus bebas, akses jaringan, penyimpanan, atau penskoran siswa. Model deklaratif:
- Linear: `{kind:'linear',coefficients:[m,k]}` untuk `f(x)=mx+k`.
- Kuadrat: `{kind:'quadratic',coefficients:[a,b,c]}` untuk `f(x)=ax²+bx+c`, dengan `a≠0`.

Oracle menghitung setiap keluaran menggunakan skema Horner, menolak koefisien bukan bilangan finite, bentuk model yang tidak sesuai, baris tidak lengkap, dan pasangan `(x,y)` yang tidak cocok dengan model. Toleransi perbandingan adalah `1e-9 * max(1, |expected|, |y|)`, sehingga perbandingan bilangan floating point tidak menggunakan kesamaan bit mutlak. Toleransi ini adalah kompromi numerik, bukan bukti matematis formal.

Kedua konfigurasi contoh kini mencantumkan `model`; template memvalidasi tabel sebelum menampilkan konten. Jika gagal, pesan kesalahan ditampilkan dan tabel tidak dirender. Model hanya digunakan untuk **validasi contoh yang disediakan pengembang**, bukan untuk menilai argumen atau jawaban siswa.

## Pemeriksaan matematis internal
- `f(x)=2x+1`, x∈{−1,0,1} ⇒ [−1,1,3].
- `f(x)=x²−4x+3`, x∈{0,1,2,3,4} ⇒ [3,0,−1,0,3], range diskret {−1,0,3}.
- Perubahan salah satu nilai tabel kuadrat (contoh f(2)=0) harus menyebabkan penolakan sebelum render.

## Pengujian
Workflow `p03-c33-math-oracle.yml` menjalankan 9 tes C30, 10 tes C31, dan 7 tes oracle baru: target **26 tes Chromium**. Run pertama **51306110846** berstatus QUEUED pada pemeriksaan awal; jangan menyatakan PASS sebelum memeriksa log final.

## Keterbatasan
Oracle hanya mendukung polinomial linear/kuadrat dalam format koefisien, tidak mengurai ekspresi teks, tidak memvalidasi pernyataan pedagogis, tidak memeriksa secara otomatis domain–kodomain–range atau keabsahan seluruh soal, dan tidak membuktikan seluruh pasangan benar di luar tabel yang dicantumkan. Materi lain memerlukan validator spesifik dan audit akademik. Review independen tetap ditunda; PR #8 draft. Tidak ada merge, freeze, pilot siswa, publikasi, atau perubahan baseline SD/SMP.
