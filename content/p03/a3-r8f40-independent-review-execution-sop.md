# P03-A3-R8F40 — Independent Review Execution Setup

**Status: REVIEW_EXECUTION_CONFIGURED / REVIEWERS_UNASSIGNED / NOT_SENT / NO_SIGNOFF / DO_NOT_FREEZE / NO_GO**

## 1. Sasaran dan batas
Tahap ini menetapkan prosedur operasional penugasan, penerimaan, triase temuan dan penutupan review independen untuk dua pilot: SD Pecahan Senilai (`AR-SD-01`) dan SMP Persamaan Linear Satu Variabel (`AR-SMP-01`). **Tidak** menunjuk reviewer, mengirim undangan, mengisi skor, atau memberi persetujuan akademik.

## 2. Baseline dan dokumen
- PR #8: https://github.com/itera-bermatika/fondasi-matematika-tka/pull/8 (draft).
- Baseline **konten**: `16d346ba6d5076582f96c8d0000e2c5cc1a5baf2`; bukti CI pada baseline **paket R8F38**: `1eba7cf8f5997373d512c37891f07f03b8260e8a` (9/9 push, 13/13 PR PASS menurut R8F39).
- Formulir: `a3-r8f35-independent-academic-review-form.md`.
- Paket penugasan: `a3-r8f38-independent-reviewer-assignment-pack.md`.
- Register utama: `a3-r8f38-review-tracking.csv`.
- Readiness gate: `a3-r8f39-review-tracking-and-readiness-gate.md`.
- Setiap penugasan harus mencantumkan SHA spesifik. Bila konten berubah, versi baru wajib ditelaah dan CI diulang.

## 3. Alur pelaksanaan dan tanggung jawab
| Tahap | Pelaksana | Bukti yang wajib ada | Status yang boleh ditetapkan |
|---|---|---|---|
| Nominasi | Koordinator | Nama, afiliasi/keahlian, pernyataan independensi | NOMINATED |
| Undangan | Koordinator | Tanggal, kanal, identitas penerima, baseline, tenggat usulan | INVITED |
| Persetujuan | Reviewer | Konfirmasi kesediaan dan tenggat yang disepakati | ASSIGNED |
| Telaah | Reviewer | Form R8F35 terisi, tautan bukti dan versi commit | REVIEW_IN_PROGRESS |
| Penerimaan hasil | Koordinator | Form diterima dan seluruh dimensi diperiksa kelengkapannya | REVIEW_RECEIVED |
| Triase | Koordinator bersama reviewer | Temuan teridentifikasi dengan severity, owner dan tindak lanjut | REVISE_REQUIRED atau REVIEW_UNDER_DECISION |
| Verifikasi ulang | Reviewer | Commit perbaikan, hasil CI, keputusan reviewer | RECHECKED |
| Keputusan | Reviewer | Skor, alasan, tanggal dan signoff independen | ACADEMICALLY_ACCEPTABLE_FOR_PILOT atau REVISE |

**Larangan:** koordinator tidak boleh menandatangani atas nama reviewer; CI PASS tidak mengubah status akademik.

## 4. Severity dan penanganan temuan
- **BLOCKER:** kesalahan konsep/representasi yang membahayakan pemahaman atau ketidaksesuaian kompetensi fundamental; tahan review/pilot.
- **MAJOR:** rubrik tidak valid, instruksi ambigu substantif, masalah aksesibilitas yang menghalangi penyelesaian tugas; perbaiki dan minta reviewer memverifikasi.
- **MINOR:** editorial atau konsistensi yang tidak mengubah target konsep; perbaiki dan catat.
- **ENHANCEMENT:** usulan pengembangan di luar cakupan pilot; backlog, tidak otomatis menghalangi pilot.
- Satu temuan per baris `record_type=FINDING` dalam register R8F38; gunakan ID `F-SD-001` atau `F-SMP-001` dan seterusnya. Setiap baris wajib memuat `unit`, `finding_priority`, `finding_description`, `evidence_reference`, `owner`, `recheck_status`. Jangan mengarang temuan reviewer.

## 5. Pemeriksaan kelengkapan sebelum menerima hasil
- [ ] Reviewer nyata dan independen, identitas serta keahlian terdokumentasi.
- [ ] Versi konten, tanggal undangan, kesediaan, dan tenggat tercatat.
- [ ] Keenam skor (0–2) memiliki bukti spesifik.
- [ ] Ketepatan konsep dan kesesuaian kompetensi masing-masing 2/2 untuk usulan layak pilot.
- [ ] Tidak ada BLOCKER/MAJOR yang belum ditutup.
- [ ] Tindak lanjut dan hasil verifikasi ulang memiliki bukti commit dan review.
- [ ] Keputusan reviewer serta tanggal/signoff tersedia.
- [ ] Uji siswa dan aksesibilitas tetap gate terpisah.

## 6. Status saat konfigurasi
- Reviewer SD: **NOT_ASSIGNED**; reviewer SMP: **NOT_ASSIGNED**.
- Undangan: **NOT_SENT**; formulir diterima: **0**; signoff: **0**.
- CI R8F39 pada HEAD `2c95afdf4f65c5a56b5b2df438ef08a290fc8f67`: sebagian workflow masih **in_progress** saat pemeriksaan; jangan klaim semua PASS untuk commit tersebut.
- NVDA masih ditunda, pengujian siswa belum dilaksanakan.
- PR #8 tetap **draft**, tidak merge `main`. **DO_NOT_FREEZE / NO_GO**.
