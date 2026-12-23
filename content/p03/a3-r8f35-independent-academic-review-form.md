# P03-A3-R8F35 — Instrumen validasi akademik independen (SD dan SMP)

**Status: REVIEW_PACKET_PREPARED / REVIEWER_NOT_ASSIGNED / NO_SIGNOFF / DO_NOT_FREEZE / NO_GO**

## Identitas telaah (diisi reviewer)
- Nama reviewer: ____________________
- Bidang keahlian/jenjang: ____________________
- Unit: [ ] SD Pecahan Senilai [ ] SMP Persamaan Linear Satu Variabel
- Tanggal: __________
- Commit versi konten yang ditelaah: ____________________
- Dokumen acuan TKA (URL, tanggal akses, bagian yang dirujuk): ____________________

## Bahan wajib
1. `a3-r8f25-academic-traceability-and-pedagogical-audit.md` (cakupan resmi dan rubrik 0–2).
2. `a3-r8f27-student-pilot-lessons.md` (naskah).
3. `a3-r8f27-pedagogical-review-and-release-gates.md` (rubrik dan pemetaan internal).
4. `a3-r8f28-student-learning-preview.html` beserta SVG.
5. `a3-r8f32-academic-content-quality-gate.md` dan `a3-r8f33-academic-remediation.md`.
6. `a3-r8f34-post-remediation-verification.md` (bukti uji otomatis).

## Skala penilaian per dimensi
**0:** tidak memadai atau keliru; **1:** sebagian memadai/perlu perbaikan; **2:** memadai dan didukung bukti. Gunakan kriteria rinci pada R8F25. **Tidak boleh mengisi skor tanpa bukti.**

| Dimensi | Skor 0/1/2 | Kutipan/tautan bukti | Temuan dan tindakan |
|---|---|---|---|
| Ketepatan konsep | ____ | ____ | ____ |
| Representasi visual, verbal dan simbolik | ____ | ____ | ____ |
| Urutan pedagogis dan scaffolding | ____ | ____ | ____ |
| Kesesuaian kompetensi resmi (bukan hanya topik) | ____ | ____ | ____ |
| Validitas latihan dan rubrik | ____ | ____ | ____ |
| Aksesibilitas dan kesetaraan informasi | ____ | ____ | ____ |
| **Total (maksimum 12)** | ____ | | |

## Tugas khusus reviewer SD
- Pastikan keseluruhan batang yang dibandingkan sama luas dan tiap petak dalam satu model sama luas.
- Tinjau penggunaan perkalian/pembagian faktor sama dan pencegahan miskonsepsi 'pengurangan pembilang-penyebut'.
- Periksa latihan 9 dari 12 dan 4 dari 10 tanpa menyisipkan jawaban di konten siswa.
- Audit empat poin rubrik SD: uraian jumlah bagian, notasi awal, penyederhanaan, alasan faktor; satu bukti tidak boleh mendapat skor ganda.
- Evaluasi keterbacaan instruksi untuk usia SD.

## Tugas khusus reviewer SMP
- Periksa legitimasi operasi pada kedua ruas, termasuk syarat pembagian oleh bilangan tak nol.
- Tinjau contoh 2x+6=14, latihan 3x+5=20, dan model cerita.
- Tinjau diagnosis kesalahan langkah 2x+6=14 → 2x=14; nilai apakah prompt meminta alasan konseptual.
- Tentukan kebutuhan variasi persamaan/tingkat penalaran menurut cakupan TKA.

## Pemeriksaan keterlacakan
Untuk setiap butir internal SD-P01, SD-P02, SD-C01, SD-L02, SD-T01, SMP-E01, SMP-P01, SMP-L01, SMP-T01: catat (a) elemen/subelemen resmi, (b) rumusan resmi yang didukung sumber, (c) bukti pada unit, (d) tingkat proses kognitif **usulan internal**, (e) verdict reviewer. Kode tersebut **bukan** kode resmi.

## Aturan keputusan
- **REVISE:** salah satu dimensi 0, temuan mayor terbuka, atau bukti tidak memadai.
- **ACADEMICALLY_ACCEPTABLE_FOR_PILOT:** ketepatan konsep dan kesesuaian kompetensi resmi keduanya **2**, dimensi lain memenuhi keputusan tertulis reviewer, dan semua temuan mayor ditutup. Ini **bukan** izin publikasi.
- **UNREVIEWED:** belum ada reviewer dan skor. Status awal kedua unit: **UNREVIEWED**.
- Uji siswa, uji aksesibilitas manual (NVDA masih ditunda), dan gate rilis tetap terpisah.

## Keputusan dan signoff
- Putusan reviewer: [ ] REVISE [ ] ACADEMICALLY_ACCEPTABLE_FOR_PILOT [ ] UNREVIEWED
- Daftar temuan prioritas: ____________________
- Pernyataan reviewer: ____________________
- Tanggal/tanda persetujuan: ____________________

**Dilarang menganggap pengisian template ini sebagai signoff.** PR #8 tetap draft; tidak merge `main`.
