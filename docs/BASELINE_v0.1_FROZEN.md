# Baseline MVP v0.1 — FROZEN

Tanggal penetapan: 23 Desember 2026
Proyek: Fondasi Matematika TKA
Repositori: itera-bermatika/fondasi-matematika-tka

## Keputusan
Baseline fungsional MVP v0.1 ditetapkan **FROZEN** setelah A01-A (audit awal), A01-B (refaktor/hardening), dan A01-C (verifikasi).

## Bukti verifikasi
- 12/12 pemeriksaan regresi statis dinyatakan lulus dari inspeksi kode.
- GitHub Actions `A01-C static smoke test #1` berstatus sukses (berdasarkan tangkapan layar pengguna).
- Pengguna mengonfirmasi website dapat diakses dan tiga pemeriksaan manual berjalan baik: pemilihan jenjang SD/SMP/SMA, latihan/periksa jawaban/ulangi, dan tata letak pada lebar jendela menyerupai HP.
- Pada tangkapan layar yang sama, deployment Pages #7 masih *in progress*; keberhasilan run terbaru belum dikonfirmasi secara independen.

## Cakupan freeze
- Website statis responsif pada GitHub Pages.
- Navigasi jenjang SD/SMP/SMA dan pratinjau topik.
- Satu latihan demonstrasi per jenjang beserta umpan balik.
- Pemisahan `index.html`, CSS, dan JavaScript.
- Pemeriksaan regresi statis melalui GitHub Actions.

## Batasan
Freeze ini adalah **baseline teknis dan fungsional**, bukan validasi pedagogis atau sertifikasi kesesuaian dengan spesifikasi TKA resmi.
Pengujian manual dilakukan pengguna; audit aksesibilitas komprehensif, pengujian multi-perangkat fisik, dan validasi soal belum selesai.

## Aturan perubahan
Perubahan selanjutnya dikerjakan sebagai v0.2 atau patch terkontrol, dengan pemeriksaan regresi sebelum rilis.
