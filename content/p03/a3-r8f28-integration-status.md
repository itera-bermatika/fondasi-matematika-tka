# P03-A3-R8F28 — Integrasi pratinjau pembelajaran

**Status: IMPLEMENTED_AS_DRAFT / TEST_PENDING / DO_NOT_FREEZE / NO_GO**

## Perubahan
- Menambahkan `content/p03/a3-r8f28-student-learning-preview.html` sebagai **pratinjau baru**. Baseline audit visual `a3-r8f5-visual-test-harness.html` tidak diubah.
- Dua unit dengan navigasi jangkar, tujuan belajar, penjelasan konsep, contoh terbimbing, pertanyaan penalaran, latihan mandiri dan transfer.
- Memakai kembali tiga SVG relevan: `r8d6-fraction-equivalence-grid.svg`, `r8d7-example-c1-six-of-eight.svg`, dan `r8e-equation-balance.svg`. Latihan L2 menggunakan grid HTML semantik dengan alternatif teks setara.
- Form jawaban `textarea` berlabel untuk lima tugas. Tombol unduh menyusun jawaban menjadi berkas `.txt` secara lokal. Tidak ada penilaian otomatis, backend, akun, telemetri, atau penyimpanan persisten.
- Desain responsif, skip link, fokus terlihat, area gambar dapat digeser, dan teks alternatif. **Keberadaan atribut ini bukan bukti keberhasilan NVDA.**
- Tidak menampilkan kunci numerik latihan mandiri/transfer dalam HTML atau JavaScript.

## Pemeriksaan berbasis sumber yang dilakukan
| ID | Kriteria | Hasil |
|---|---|---|
| R28-01 | Dokumen HTML baru terpisah dari harness lama | SOURCE_PRESENT |
| R28-02 | Navigasi ke unit SD dan SMP | SOURCE_PRESENT |
| R28-03 | Lima isian jawaban berlabel | SOURCE_PRESENT |
| R28-04 | Tombol unduh catatan lokal | SOURCE_PRESENT, BROWSER_NOT_TESTED |
| R28-05 | SVG dan alternatif tekstual | SOURCE_PRESENT, RENDER_NOT_TESTED |
| R28-06 | Kunci latihan tidak disertakan | SOURCE_REVIEW_ONLY |
| R28-07 | Pengujian keyboard/zoom/pembaca layar aktual | NOT_TESTED |
| R28-08 | Validasi akademik independen | PENDING |
| R28-09 | Uji siswa | PENDING |

## Instruksi uji lokal
1. Unduh cabang `feature/p03-a2c-academic-traceability`.
2. Dari root repo jalankan `python -m http.server 8000`.
3. Buka `http://localhost:8000/content/p03/a3-r8f28-student-learning-preview.html`.
4. Periksa tautan unit, tampilan SVG, urutan fokus, zoom asli browser, isi jawaban dan berkas unduhan.
5. Bandingkan dengan harness R8F5; jangan mengganti baseline sebelum hasil regresi diverifikasi.

## Gate berikutnya
- Tambahkan uji otomatis terhadap halaman baru (navigasi, label, aset, kebocoran jawaban, ekspor catatan) dan periksa hasil CI terbaru.
- Audit tampilan 360px, 1280px, zoom 200%/400% asli, serta interaksi keyboard.
- Tinjau kecocokan dengan indikator asesmen, bahasa sesuai usia, dan kesetaraan visual/nonvisual.
- NVDA manual tetap ditunda sesuai keputusan pengguna.
- Jangan merge ke `main` atau publikasi siswa sebelum semua gate.
