# P03-C35 — Validasi Terpadu Konfigurasi Matematika dan Regresi Kasus Batas

**Status: IMPLEMENTED / C35_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit CI yang benar-benar teramati
- **P03-C33**, GitHub Actions run **51306110846**, pada commit `95a8b6ee62beb70ea717118af335d1184feb5740`: **SUCCESS** (workflow menjalankan 9 tes C30 + 10 tes C31 + 7 tes C33; target 26).
- **P03-C34**, run **51306500386**, masih **QUEUED** ketika diperiksa. Jangan menyatakan 35/35 PASS.
- **P03-C35**, run **51307022712**, masih **QUEUED** ketika diperiksa. Jangan menyatakan PASS tanpa log final.

## Perbaikan nyata
Oracle himpunan `assets/c34-set-oracle.js` sebelumnya menggunakan toleransi `1e-9` untuk menentukan apakah dua anggota domain berhingga sama. Hal ini salah secara semantik: dua bilangan real berbeda seperti 0 dan `1e-10` dapat dianggap anggota duplikat. C35 memisahkan:
1. **Identitas tepat** (`===`) untuk keunikan anggota domain dan pencocokan koordinat x pada tabel.
2. **Toleransi numerik** untuk membandingkan keluaran fungsi yang dihitung menggunakan floating-point terhadap nilai y/range/kodomain yang dideklarasikan.

Pemisahan ini menjaga keanggotaan domain sebagai konsep himpunan dan menghindari kegagalan palsu pada perhitungan desimal seperti `0.1+0.2`. Toleransi untuk keluaran tetap berisiko menyamakan bilangan yang sangat berdekatan; ini batas pendekatan numerik, bukan validasi simbolik eksak.

## Regresi baru
Sepuluh tes Chromium `test_c35_integrated_math_boundaries.py` mencakup:
- dua anggota domain berbeda yang berjarak sangat dekat;
- anggota domain identik yang harus ditolak;
- pembulatan desimal untuk kodomain/range;
- parabola membuka ke bawah dan batas atas range;
- interval range terbuka pada titik ekstrem yang harus ditolak;
- fungsi linear nonkonstan dengan range real;
- fungsi linear konstan yang tidak boleh mengklaim range real;
- keluaran polinomial overflow/nonfinite;
- tabel salah yang harus ditolak oleh kedua oracle;
- kodomain berhingga yang boleh lebih besar daripada range.

Workflow `p03-c35-integrated-math-regression.yml` menjalankan **9 C30 + 10 C31 + 7 C33 + 9 C34 + 10 C35 = 45 tes Chromium**. Target bukan hasil PASS sampai CI selesai.

## Batas dan keputusan
Dukungan tetap terbatas pada model polinomial linear/kuadrat, domain berhingga atau real penuh, serta deklarasi range yang didukung. Belum ada aritmetika eksak untuk semua bilangan real, domain interval terbatas, fungsi rasional, validasi teks pedagogis, review akademik independen, NVDA manual, atau pilot siswa. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau perubahan main/baseline SD/SMP. Status **DO_NOT_FREEZE / NO_GO**.
