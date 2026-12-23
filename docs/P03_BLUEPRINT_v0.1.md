# P03 — Blueprint Pengembangan Konten dan Sistem Pembelajaran TKA
Versi: v0.1 DRAFT | 23 Desember 2026
Baseline masukan: `docs/BASELINE_v0.2_DEMO_FROZEN.md`
Status: **PERENCANAAN — belum ada konten resmi tervalidasi**

## 1. Sasaran
Meningkatkan Fondasi Matematika TKA dari prototipe pembelajaran dengan satu unit demonstrasi menjadi sistem konten bertahap, terstruktur, dapat ditelusuri sumbernya, dan layak ditinjau akademik untuk SD, SMP, dan SMA. P03 tidak mengubah baseline teknis v0.2-demo maupun website publik v0.1.

## 2. Prinsip pengendali
1. Concept-first dan guided learning: konsep, prasyarat, miskonsepsi, contoh bertahap, latihan, dan refleksi.
2. Setiap pemetaan ke kerangka TKA harus menyebut sumber, jenjang, elemen/subelemen, dan status verifikasi.
3. Bedakan **latihan formatif** dari **simulasi format TKA** secara eksplisit dalam model dan UI.
4. Tidak ada `published` tanpa pemeriksaan matematika, kesesuaian asesmen, editorial, dan persetujuan.
5. Kunci jawaban dan rubrik harus dapat diaudit; pemeriksaan jawaban deterministik pada tipe yang didukung.
6. Akses tanpa akun, progres lokal opsional, mobile-first, dan aman dari klaim resmi yang tidak berdasar.
7. Hindari menganggap contoh sintetis sebagai butir TKA resmi.

## 3. Paket kerja dan urutan
| Paket | Keluaran | Gate |
|---|---|---|
| P03-A | Matriks kompetensi dan provenance SD/SMP/SMA | Sumber primer dan status verifikasi tiap baris; gap tercatat |
| P03-B | Taksonomi konten, skema butir, jenis soal dan rubrik | Schema tests; backward compatibility unit v0.2-demo |
| P03-C | Bank soal versi awal + pipeline review akademik | Semua butir berstatus draft sampai disetujui; validasi matematika |
| P03-D | Guided learning bertahap, diagnostik, umpan balik berbasis miskonsepsi | Uji alur siswa dan aksesibilitas |
| P03-E | Engine pilihan ganda dan pilihan ganda kompleks, latihan formatif | Unit tests penilaian, edge cases, tidak mengklaim simulasi resmi |
| P03-F | UI latihan, katalog kompetensi, statistik lokal nonidentitas | Uji HP/tablet/desktop, privasi, navigasi keyboard |
| P03-G | Audit editorial, sumber, keamanan, aksesibilitas dan lintas browser | Laporan temuan dan perbaikan terverifikasi |
| P03-RC | Integrasi, pengujian penerimaan, keputusan freeze | Gate CI hijau, review akademik dan persetujuan eksplisit |

Paket dapat dipecah lebih lanjut setelah P03-A disetujui. Perluasan soal dilakukan secara bertahap, bukan mengisi seluruh jenjang tanpa review.

## 4. Model kompetensi yang direncanakan
`jenjang → elemen → subelemen → kompetensi terukur → topik → unit → butir`.
Setiap baris wajib memuat: ID stabil, label, sumber primer, bagian/halaman/URL, tanggal akses, status `unverified / source-mapped / reviewed`, peninjau, dan catatan gap. `content/tka-framework-map.json` adalah masukan awal, bukan pemetaan final.

## 5. Model butir yang direncanakan
- ID dan versi; jenjang; keterkaitan kompetensi; tujuan; konteks dan stimulus.
- `purpose`: `formative` atau `assessment-format-practice`; tidak ada nilai `official`.
- `type`: `single-choice`, `multiple-select`, atau `constructed-response` (yang terakhir hanya formatif sampai verifikasi).
- Opsi dan kunci, pembahasan bertahap, miskonsepsi, kesulitan, aturan penskoran dan rubrik.
- Sumber dan jejak pembuatan; status `draft → math-reviewed → assessment-reviewed → published` dengan gate eksplisit.
- Aturan soal pilihan ganda kompleks dan penskorannya harus diputuskan sebelum implementasi.

## 6. Kriteria penerimaan
- Matriks kompetensi dapat ditelusuri hingga sumber primer, tanpa klaim yang belum diperiksa.
- Konten contoh lama tetap dapat dimuat dan tidak diam-diam diubah statusnya.
- Bank soal mendukung review dan audit perubahan.
- Engine deterministik dengan tes benar, salah, sebagian (bila berlaku), input rusak, dan reset.
- Siswa dapat membedakan aktivitas formatif dan praktik format asesmen.
- Responsif, keyboard-accessible, dan tidak menyimpan identitas pribadi secara default.
- Semua temuan terbuka dinyatakan dan diputuskan sebelum freeze P03.

## 7. Keputusan terbuka
- D-P03-01: Dokumen dan versi kerangka resmi yang dijadikan baseline; pemeriksaan detail per subelemen.
- D-P03-02: Urutan prioritas jenjang/topik awal berdasarkan nilai pedagogis dan kesiapan review.
- D-P03-03: Bentuk dan penskoran pilihan ganda kompleks (termasuk partial credit).
- D-P03-04: Peran reviewer matematika, reviewer TKA, dan pihak yang menyetujui publikasi.
- D-P03-05: Definisi mastery dan ambang rekomendasi ulang/lanjut.
- D-P03-06: Kriteria bukti pengujian lintas browser dan perangkat sebelum freeze.

## 8. Batas perubahan
Seluruh pekerjaan P03 dilakukan pada branch fitur dan PR terpisah. `release/p02-rc` tetap baseline v0.2-demo FROZEN; `main` dan GitHub Pages publik v0.1 tidak disentuh sampai ada keputusan rilis tersendiri.
