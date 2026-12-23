# P03-A3-R8F46 — Internal Pilot Readiness & Handoff Package

**Status: HANDOFF_PACKAGE_READY / TECHNICAL_CI_PASS / ACADEMIC_UNREVIEWED / STUDENT_TEST_PENDING / ACCESSIBILITY_PENDING / DO_NOT_FREEZE / NO_GO**

## 1. Identitas dan snapshot
- Repositori: `itera-bermatika/fondasi-matematika-tka`; [PR #8](https://github.com/itera-bermatika/fondasi-matematika-tka/pull/8) **draft**.
- **Baseline konten/teknis untuk diserahkan:** `6f590715afd9a3102329dc96fdc2998a8bb83705` (R8F44; ditetapkan R8F45). SHA ini digunakan untuk membandingkan materi, soal, rubrik, dan HTML secara konsisten.
- **Snapshot administrasi R8F45 yang diperiksa:** `2c379ce6449652be1c64c7a7e1d754361b806a62`; CI pada snapshot ini **9/9 push PASS dan 14/14 PR PASS**.
- Dokumen R8F46 ditambahkan setelah snapshot; pemeriksaan CI harus diulang bila HEAD berubah dan hendak dipakai untuk pengujian.

## 2. Paket bahan berdasarkan peran
| Peran | Bahan yang diserahkan | Tujuan |
|---|---|---|
| Koordinator | `a3-r8f38-independent-reviewer-assignment-pack.md`, `a3-r8f38-review-tracking.csv`, `a3-r8f39-review-tracking-and-readiness-gate.md`, `a3-r8f40-independent-review-execution-sop.md`, `a3-r8f40-review-execution-intake-checklist.md` | Menetapkan reviewer sendiri nanti, mengendalikan undangan, bukti dan tenggat |
| Reviewer akademik SD | `a3-r8f27-student-pilot-lessons.md` (SD), `a3-r8f27-pedagogical-review-and-release-gates.md`, `a3-r8f28-student-learning-preview.html`, `a3-r8f35-independent-academic-review-form.md`, `a3-r8f25-academic-traceability-and-pedagogical-audit.md` | Ketepatan konsep pecahan, ukuran keseluruhan, empat bukti rubrik, kesesuaian TKA |
| Reviewer akademik SMP | Bahan naskah, rubrik, HTML dan formulir yang sama (bagian SMP), ditambah `a3-r8f41-internal-academic-quality-assurance.md` | Operasi kedua ruas, diagnosis kesalahan, rubrik L1/T1, pengayaan dua ruas |
| Penguji siswa (setelah izin dan persiapan) | HTML `a3-r8f28-student-learning-preview.html`, `a3-r8f27-student-pilot-lessons.md` sebagai referensi fasilitator, `a3-r8f23-device-audit-session-sheet.md` | Menguji keterpahaman, navigasi, dan penyelesaian tugas tanpa membocorkan kunci |
| Penguji aksesibilitas (ketika dijadwalkan) | `a3-r8f18-manual-accessibility-execution-checklist.md`, `a3-r8f20-guided-manual-accessibility-test.md`, `a3-r8f23-device-audit-session-sheet.md` | Uji keyboard, alternatif visual, pembaca layar dan pencatatan defect |

**Perhatian:** rubrik dan bahan penilaian adalah untuk reviewer/fasilitator, **bukan** disisipkan ke halaman siswa. Jangan menganggap repo publik sebagai tempat aman untuk menyimpan kunci jawaban privat.

## 3. Manifest konten pilot
| Unit | Materi inti | Latihan utama | Pengayaan opsional (belum diskor) | Status |
|---|---|---|---|---|
| SD — Pecahan Senilai | Model luas `6/8=3/4`; operasi faktor sama `2/5=4/10` | L2: 9/12 petak; T1: 4/10 petak | SD-P03: dua keseluruhan berbeda ukuran dengan 2/4 bagian diarsir | DRAFT |
| SMP — Persamaan Linear Satu Variabel | `2x+6=14`, operasi setara dan substitusi | P1 diagnosis `2x+6=14 → 2x=14`; L1 `3x+5=20`; T1 cerita `4x+7=31` | SMP-P02: `2(x+3)=x+11` | DRAFT |

Kode butir internal bukan kode indikator resmi TKA. Kesesuaian yang telah dicatat baru tingkat topik; kedalaman dan kesesuaian kompetensi masih memerlukan ahli.

## 4. Bukti teknis
- Laporan `a3-r8f45-final-regression-and-internal-baseline.md`: baseline R8F44 `6f590715afd9a3102329dc96fdc2998a8bb83705`, **9/9 push PASS, 14/14 PR PASS**, termasuk R8F43 **6/6 unittest OK**.
- Pemeriksaan langsung pada R8F45 HEAD `2c379ce6449652be1c64c7a7e1d754361b806a62`: **9/9 push PASS, 14/14 PR PASS**.
- Pengujian yang relevan: R8F29 static preview, R8F30 browser integration, R8F34 academic remediation, R8F43 assessment consistency.
- Kontrak HTML: lima textarea (`sd-l2`, `sd-t1`, `smp-p1`, `smp-l1`, `smp-t1`), ekspor lokal `catatan-belajar-r8f28.txt`; tidak ada auto-grading atau penyimpanan server.

## 5. Checklist serah-terima (status faktual)
- [x] Naskah SD/SMP dan pratinjau responsif tersedia.
- [x] Rubrik SD empat bukti dan SMP L1/T1 terpisah tersedia.
- [x] Pengayaan opsional sinkron antara naskah dan pratinjau.
- [x] Bukti regresi pada snapshot terpin tersedia.
- [x] Form review, SOP, checklist, dan register penugasan tersedia.
- [ ] Reviewer SD dan SMP ditetapkan oleh koordinator.
- [ ] Penilaian enam dimensi, bukti dan signoff diterima.
- [ ] Uji siswa dengan persetujuan/prosedur yang sesuai dilakukan.
- [ ] Uji aksesibilitas manual/NVDA dilakukan (saat ini ditunda).
- [ ] Seluruh temuan mayor ditutup dan diverifikasi.

## 6. Protokol pelaksanaan nanti
1. Catat SHA materi yang benar-benar dipakai pada tiap sesi; jangan mengasumsikan HEAD terbaru sama dengan baseline.
2. Reviewer menilai unit secara terpisah menggunakan R8F35; hanya reviewer yang mengisi skor dan signoff.
3. Catat temuan dan tindak lanjut di register R8F38; jika materi berubah, perbarui SHA dan jalankan regresi.
4. Uji siswa dan aksesibilitas adalah gate **terpisah**, bukan pengganti review akademik.
5. Jangan freeze, merge PR #8, atau mempublikasikan pilot sampai semua gate dan persetujuan terpenuhi.

**Keputusan:** paket internal **siap untuk diserahkan ketika penanggung jawab siap**, bukan pernyataan bahwa pilot telah dilaksanakan atau disahkan. **DO_NOT_FREEZE / NO_GO**.
