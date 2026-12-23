# P03-C25 — Validasi Matematis dan Pengujian Fungsional Fungsi Linear SMA

**Status: IMPLEMENTED / C25_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline yang diperiksa
Workflow **P03 C24 linear functional validation** run **51300484079** pada commit `d39f9af268c2a59a7d27555e818353be87ccf0d8` selesai **SUCCESS**, **8/8 tes Chromium PASS**. Ini bukti baseline C24, bukan hasil pengujian C25.

## Invarian matematika yang diuji
Untuk `f(x)=mx+k`, kodomain ℝ:
- Domain ℝ dan m ≠ 0 ⇒ range ℝ.
- Domain ℝ dan m = 0 ⇒ range {k}.
- Domain D={−2,−1,0,1,2} ⇒ range {mx+k : x∈D}, sebagai himpunan tanpa duplikasi.
- Tabel lima titik harus sesuai hasil perhitungan independen pada setiap pasangan m,k.
- Grafik terpotong pada viewport tidak boleh mengubah range matematis.

Tes matriks mencakup pasangan (m,k) = (−4,−5), (−2,3), (0,−5), (0,5), (0.5,−1.5), (4,5), sehingga mencakup gradien negatif/positif/nol, bilangan pecahan, dan parameter ekstrem.

## Perbaikan substantif Guided Learning
Audit menemukan risiko instruksi **“arah garis”** tetap ditampilkan pada domain diskret, padahal grafik hanya lima titik dan tidak menyatakan semua titik di antaranya sebagai anggota domain. Instruksi kini berubah sesuai mode: domain diskret meminta perbandingan keluaran pada titik-titik domain, sedangkan domain ℝ membahas arah garis. Petunjuk bantuan tahap pertama juga menyesuaikan domain. Perubahan parameter atau domain membatalkan petunjuk sebelumnya sehingga tidak tersisa umpan balik yang tidak sesuai konteks; catatan siswa tetap dipertahankan.

## Regresi
Tiga tes browser baru:
1. Perbandingan tabel dan range terhadap oracle numerik independen untuk enam pasangan parameter dalam dua domain.
2. Ketepatan bahasa petunjuk untuk domain diskret/real dan invalidasi petunjuk lama.
3. Pemisahan viewport dan range ketika garis melampaui batas grafik.

Target suite **11 tes browser** (8 baseline + 3 baru), dijalankan oleh workflow `p03-c24-linear-functional-validation.yml`. Hasil C25 **belum dinyatakan PASS** sebelum CI baru selesai.

## Batas bukti
Ini merupakan pemeriksaan matematis berbasis contoh dan regresi teknis, bukan pembuktian formal bahwa seluruh perilaku UI bebas cacat. Review akademik independen, validasi pedagogis oleh siswa, dan uji manual NVDA masih ditunda/belum dilakukan. Tidak ada penskoran otomatis, pilot siswa, merge, freeze, atau publikasi. PR #8 tetap draft.
