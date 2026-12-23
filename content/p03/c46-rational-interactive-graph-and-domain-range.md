# P03-C46 — Visualisasi Interaktif Fungsi Rasional dan Domain–Range

**Status: INTERNAL_PREVIEW_IMPLEMENTED / C44_C45_C46_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit CI
- C43 run 51312062560: completed/success.
- C44 run 51312494931: queued saat pemeriksaan C46.
- C45 run 51312933836: queued saat pemeriksaan C46.
- C46 workflow baru menargetkan 10 tes browser; hasil akhir belum diverifikasi.

## Implementasi
Dibuat `assets/c46-rational-graph.js` dan `c46-rational-visualization-preview.html` secara terpisah dari template C30, pratinjau C44, dan guided learning C45. Untuk \(f(x)=2/(x-1)+3\), SVG menampilkan **dua cabang terpisah** pada domain \(x<1\) dan \(x>1\), garis asimtot tegak \(x=1\), garis asimtot datar \(y=3\), dan sumbu koordinat. Kurva tidak digambar melewati pole. Slider mengubah rentang viewport x simetris di sekitar h, **bukan** domain matematis atau range.

Tabel aksesibel memuat x = -1,0,1,2,3 dengan nilai f(x) = 2,1,tidak terdefinisi,5,4. Teks alternatif SVG (title/desc) dan ringkasan eksplisit menjelaskan domain real \(\mathbb R\setminus\{1\}\) serta range real \(\mathbb R\setminus\{3\}\). Visualisasi tidak menggantikan penjelasan aljabar dan guided inquiry sebelumnya.

## Pengujian
Sepuluh tes Chromium baru: judul/deskripsi SVG, dua cabang, dua asimtot, titik tak terdefinisi, tabel benar, ringkasan domain/range, perubahan viewport tidak mengubah domain, isolasi linear/kuadrat, kegagalan modul yang aman, dan reflow 320 px. CI baru `p03-c46-rational-visualization.yml` belum PASS hingga log final diperiksa.

## Batas
Visualisasi ini adalah sampling numerik pada viewport terbatas, bukan grafik simbolik eksak; garis asimtot dan representasi kurva dibatasi oleh area gambar. Belum ada dukungan rasional umum, removable discontinuity, rentang domain interval, pembaca layar manual, review akademik independen, maupun pilot siswa. Tidak ada scoring, persistensi, akun, API eksternal, merge, freeze, publikasi, atau perubahan main. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
