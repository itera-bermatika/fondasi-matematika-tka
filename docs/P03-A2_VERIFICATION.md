# P03-A2 — Verifikasi Matriks dan Batasan Kompetensi
Tanggal: 23 Desember 2026
Status: **PARTIAL SOURCE VERIFICATION — NOT FROZEN**

## Pekerjaan yang dilakukan
- Membaca ulang data P03-A1 dan melakukan pencarian terhadap halaman kerangka resmi Pusmendik.
- Memeriksa adanya elemen SMA **Data dan Peluang**, subelemen **Data**, dan bukti materi peluang dari contoh soal pada situs resmi.
- Menambahkan dua entri SMA, `sma-s09` (Data) dan `sma-s10` (Peluang), sehingga data kerja menjadi **24 entri**: SD 4, SMP 10, SMA 10.
- Menambahkan metadata metode verifikasi, bukti, dan batas ketidakpastian. Entri baru sengaja diberi `source-mapped-partial`, bukan `reviewed`.

## Sumber yang digunakan
- https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/
- https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/?jenis=mata-pelajaran-wajib&mapel=matematika
- https://pusmendik.kemendikdasmen.go.id/tka/kerangka/smp/?jenis=mata-pelajaran-wajib&mapel=matematika
- https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/5512_Salinan%20Perkaban%20Nomor%2045%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SMA_MA%20dan%20SMK_MAK.pdf

**Metode:** hasil indeks pencarian halaman resmi dan cuplikan regulasi. Pengambilan penuh halaman resmi melalui browser riset gagal; cuplikan terpotong, sehingga ini **bukan** transkripsi lengkap matriks resmi atau pemeriksaan PDF per halaman.

## Temuan spesifik
1. Halaman resmi SMA menyebut lima elemen termasuk Data dan Peluang.
2. Matriks terindeks memuat subelemen Data dengan penyajian data, ukuran pemusatan/penyebaran, dan indikasi aturan pencacahan; kelanjutan teks tabel tidak lengkap.
3. Contoh soal pada halaman resmi membahas peluang kejadian tunggal maupun majemuk. **Nama baris subelemen Peluang dan redaksi cakupannya masih perlu konfirmasi langsung pada tabel penuh.**
4. Rincian batasan, penunjuk halaman, dan rumusan kompetensi operasional untuk semua jenjang masih terbuka.

## Gate
| Gate | Kondisi |
|---|---|
| A2-01 Jejak sumber dan entri tambahan SMA | Implemented; CI pending |
| A2-02 Pencocokan penuh matriks SD/SMP/SMA terhadap regulasi | OPEN |
| A2-03 Batasan dan halaman/tabel tepat per subelemen | OPEN |
| A2-04 Rumusan kompetensi operasional ditelaah | OPEN |
| A2-05 Review akademik independen | OPEN |
| A2-06 Tes struktur dan regresi | Added; CI pending |

## Keputusan
**P03-A2 belum dapat ditutup sebagai verifikasi lengkap.** Pekerjaan ini memperbaiki kesenjangan yang diketahui tanpa mengarang detail sumber yang belum terlihat. Seluruh entri tetap menunggu peninjauan akademik. P03-A, P03-A1, dan P03-A2 belum FROZEN. Baseline v0.2-demo tetap tidak berubah.
