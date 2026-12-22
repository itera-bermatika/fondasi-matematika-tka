# P02 — Arsitektur Pembelajaran dan Konten TKA
Versi: v0.1 DRAFT | 23 Desember 2026

## 1. Tujuan
Menyediakan rancangan yang dapat ditelusuri untuk pembelajaran mandiri matematika jenjang SD, SMP, SMA. MVP v0.1 tetap FROZEN; P02 adalah rancangan v0.2, belum rilis.

## 2. Prinsip desain
1. **Concept-first**: siswa memahami definisi, intuisi, representasi, dan miskonsepsi sebelum mengerjakan soal.
2. **Guided learning**: contoh diselesaikan dalam langkah berurutan; siswa diminta memikirkan langkah berikutnya sebelum melihat penjelasan.
3. **Mastery berbasis bukti**: kemajuan ditentukan oleh aktivitas dan ketepatan, bukan sekadar membuka halaman.
4. **No-login first**: belajar terbuka; penyimpanan progres lokal bersifat opsional, dengan informasi privasi yang jelas.
5. **Source traceability**: setiap klaim kesesuaian TKA dan butir asesmen memerlukan rujukan dokumen resmi yang dapat diverifikasi.
6. **Accessibility/mobile first**: navigasi keyboard, semantik HTML, kontras, dan tata letak responsif.

## 3. Hierarki informasi
`Jenjang → Domain → Subdomain → Topik → Unit pembelajaran → Aktivitas`.
- Jenjang: SD / SMP / SMA (label produk; nomenklatur resmi menunggu pemetaan).
- Domain/subdomain: **belum ditetapkan sebagai cakupan resmi TKA**.
- Topik: satu tujuan belajar yang dapat diamati.
- Unit: konsep, intuisi, prasyarat, representasi, miskonsepsi, contoh, latihan, refleksi.
- Aktivitas: pertanyaan diagnostik, cek pemahaman, latihan formatif, evaluasi.

## 4. Model konten
Setiap objek memiliki `id`, `version`, `status`, `source_refs`, dan `review`.
- **source_refs**: judul, penerbit, tanggal, URL, bagian/halaman, tanggal akses; kosong berarti tidak ada klaim resmi.
- **review**: pemeriksa matematika, pemeriksa kesesuaian TKA, tanggal, catatan.
- **status**: `draft`, `math-reviewed`, `tka-reviewed`, `published`.
- Konten baru tidak boleh diberi status `published` sebelum lolos validasi matematis, editorial, dan kesesuaian kurikulum/asesmen.

## 5. Alur belajar siswa
Pilih jenjang → pilih topik → cek prasyarat → pelajari konsep → contoh bertahap → latihan → umpan balik spesifik → evaluasi singkat → rekomendasi mengulang atau lanjut.

## 6. Progres dan privasi
MVP v0.2 direncanakan menggunakan `localStorage` untuk progres **opsional** di perangkat yang sama, tanpa identitas pribadi atau data sensitif. Progres dapat dihapus. Tidak ada sinkronisasi antargawai. Penyimpanan tidak boleh dianggap permanen; pengguna perlu diberi informasi jika fitur ini diaktifkan.

## 7. Kontrak penilaian
- Soal memiliki `stem`, opsi/jawaban, `solution_steps`, `explanation`, `difficulty`, `skills`, `source_refs`.
- Pemeriksaan jawaban deterministik; normalisasi jawaban numerik hanya bila aturan toleransi jelas.
- Untuk latihan, berikan penjelasan konseptual, bukan hanya benar/salah.
- Simulasi TKA resmi **tidak boleh diklaim** sampai bentuk dan cakupan diverifikasi.

## 8. Rencana implementasi
| Paket | Hasil | Gate |
|---|---|---|
| P02-A | Model data, contoh konten sintetis, validator | Skema konsisten dan data contoh lolos |
| P02-B | UI katalog dan halaman unit | Keyboard, mobile, empty state |
| P02-C | Engine latihan dan umpan balik | Uji kasus benar/salah/reset |
| P02-D | Progres lokal opsional | Privasi, hapus progres, fallback |
| P02-E | Audit konten terhadap dokumen resmi | Jejak sumber dan review |
| P02-RC | Regresi, aksesibilitas, deployment | Persetujuan baseline v0.2 |

## 9. Kriteria penerimaan v0.2
- Semua halaman dapat dibuka tanpa akun dan berfungsi pada GitHub Pages subpath.
- Unit dapat dirender dari data terpisah tanpa menyisipkan HTML tidak tepercaya.
- Validasi struktur konten dan pemeriksaan regresi otomatis lulus.
- Pengguna dapat menyelesaikan alur konsep → contoh → latihan → umpan balik.
- Tidak ada label "resmi TKA" tanpa sumber dan persetujuan review.
- v0.1 tetap dapat dilacak melalui dokumen baseline.

## 10. Keputusan terbuka
D-P02-01: Dokumen rujukan TKA resmi per jenjang dan versi yang digunakan.
D-P02-02: Prioritas topik pertama setelah pemetaan resmi.
D-P02-03: Metode pengukuran penguasaan (ambang dan retake).
D-P02-04: Apakah progres lokal dimasukkan pada rilis v0.2 atau berikutnya.

**Status:** DRAFT; tidak mengubah situs produksi.
