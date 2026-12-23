# P03-C31 — Validasi Template dan Implementasi Unit Kedua Berbasis Konfigurasi

**Status: IMPLEMENTED / C30_CI_QUEUED / C31_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Hasil substantif
Satu halaman `c30-sma-multi-topic-template.html` kini dapat menampilkan **dua konfigurasi materi** tanpa menduplikasi HTML:
- `?unit=linear` atau tanpa parameter: `SMA-TEMPLATE-LINEAR-01`, contoh f(x)=2x+1 dengan x∈{−1,0,1}.
- `?unit=quadratic`: `SMA-TEMPLATE-QUADRATIC-01`, contoh f(x)=x²−4x+3 dengan x∈{0,1,2,3,4} dan tabel keluaran 3,0,−1,0,3. Range diskret {−1,0,3}. Grafik kontinu **tidak** diasumsikan dari lima titik diskret.

Pemilihan menggunakan daftar eksplisit (allowlist) `linear` dan `quadratic`, bukan evaluasi kode dinamis atau path dari query string. Konfigurasi kedua tersimpan dalam `assets/c31-quadratic-template-config.js`. Navigasi topik disediakan sebagai tautan biasa; membuka topik lain membuat halaman baru tanpa memindahkan isian pribadi.

## Validasi matematis internal
Untuk f(x)=x²−4x+3, substitusi x=0,1,2,3,4 memberikan 3,0,−1,0,3. Nilai minimum −1 pada domain diskret dicapai di x=2. Kesimpulan untuk domain real tidak ditarik tanpa pembahasan tambahan. Contoh ini adalah materi demonstrasi teknis; tidak menggantikan review akademik independen.

## Pengujian
Suite C31 menambahkan **8 tes Chromium**: pemilihan linear, tabel kuadrat, isolasi data saat berganti topik, bantuan dan formatif kuadrat, penolakan topik tidak dikenal, kehilangan konfigurasi, reflow 320/375px, dan larangan penilaian otomatis. Workflow C31 menjalankan kembali **9 tes C30** sehingga target total **17 tes browser**. Hasil C31 **belum dikonfirmasi**. Pada awal tahap ini workflow C30 run **51304720676** masih berstatus **QUEUED**.

## Batas arsitektur
Template adalah pembaca konfigurasi untuk tabel dan teks, bukan generator model matematika atau grafik umum. Menambah topik tetap memerlukan pemeriksaan konten, pengujian konfigurasi, serta validasi pedagogis. Modul offline membutuhkan HTML dan berkas JavaScript relatif pada folder assets. Tidak ada penyimpanan, backend, skor, pilot siswa, merge, freeze, publikasi, atau perubahan baseline SD/SMP. Review independen ditunda; PR #8 tetap draft.
