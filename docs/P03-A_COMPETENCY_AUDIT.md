# P03-A — Matriks Kompetensi TKA dan Keterlacakan Sumber
Versi: v0.1 DRAFT | 23 Desember 2026
Status: **KERANGKA MATRIKS TERBENTUK — VALIDASI RINCI BELUM SELESAI**

## Hasil implementasi
- `content/p03/competency-matrix.json`: 12 baris elemen tingkat atas (SD 3, SMP 4, SMA 5), ID stabil, source ID, URL, tanggal pemetaan, status dan kolom review.
- `content/p03/competency-matrix.csv`: representasi tabel untuk peninjauan.
- `tests/test_p03_matrix.py`: pengujian struktur, cakupan, rujukan sumber, dan pencegahan klaim verifikasi palsu.

## Provenance dan batas kepastian
Elemen diwarisi dari `content/tka-framework-map.json` (P02-E), yang mencatat sumber primer berikut:
- SD: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sd/
- SMP: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/smp/
- SMA Matematika wajib: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/

Pada tahap ini sumber **belum diverifikasi ulang per tabel/subelemen**. Karena itu kolom `subelement`, `competency`, dan `source_section` sengaja `null`. Semua entri berstatus `preliminary-source-mapping` dan `unreviewed`. Jumlah kompetensi terverifikasi = **0**, bukan 12. Tidak boleh menyamakan nama elemen dengan kompetensi terukur.

## Aturan pemetaan
1. Baca tabel kerangka primer untuk masing-masing jenjang, catat bagian, deskripsi subelemen, dan batasan cakupan **secara akurat**.
2. Buat baris kompetensi yang dapat diamati, dan tandai sebagai interpretasi operasional jika bukan teks resmi.
3. Simpan `source_section` (bagian/halaman/tabel), tanggal akses, reviewer, serta status `source-mapped` setelah pencocokan.
4. Tandai `reviewed` hanya setelah pemeriksaan independen matematika dan asesmen.
5. Jangan memasukkan contoh `demo-fractions` sebagai butir TKA terverifikasi. Statusnya tetap `draft`.
6. Bedakan SMA Matematika wajib dari Matematika Lanjutan.

## Gate P03-A
| Gate | Kriteria | Kondisi |
|---|---|---|
| A-01 | ID stabil, cakupan 3 jenjang, provenance | Implemented; CI pending |
| A-02 | Detail subelemen dan batasan dari sumber primer | OPEN |
| A-03 | Kompetensi operasional ditelusuri per subelemen | OPEN |
| A-04 | Review independen dan persetujuan matriks | OPEN |
| A-05 | Tidak ada klaim resmi tanpa bukti | Implemented; CI pending |

## Keputusan
**P03-A v0.1 DRAFT, NOT FROZEN.** Matriks tingkat atas siap sebagai kerangka kerja. Pengisian rincian sumber dan review akademik masih wajib sebelum P03-A dianggap selesai.
