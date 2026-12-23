# P03-C11 — Protokol Review Akademik Independen dan Pencatatan Temuan SMA

**Status: INSTRUMENT_PREPARED / REVIEWERS_NOT_ASSIGNED / NOT_REVIEWED / DO_NOT_FREEZE / NO_GO**

## Ruang lingkup
Gunakan paket `c10-sma-independent-academic-review-packet.md` bersama register `c11-sma-academic-review-register.csv`. Sepuluh baris AR-01–AR-10 mewakili sepuluh kriteria dalam paket C10. Satu baris memuat penilaian terakhir per kriteria; untuk riwayat beberapa putaran, lampirkan catatan bertanggal dan rujuk pada `evidence_reference`, jangan timpa bukti lama tanpa jejak perubahan Git.

## Petunjuk reviewer
1. Penanggung jawab proyek menunjuk reviewer independen **di luar** mekanisme otomatis ini. Jangan mengisi nama sebelum ada penunjukan.
2. Reviewer membuka bahan C10, menguji kasus matematika, mencatat temuan faktual dan bukti yang bisa ditelusuri (path/section/commit), lalu mengisi `reviewer_id`, `reviewer_role`, `review_date`, `evidence_reference`, dan `finding`.
3. Gunakan `severity`: `NONE`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. Awalnya `NOT_ASSESSED`.
4. Gunakan `decision`: `NOT_REVIEWED`, `REVISION_REQUIRED`, `PASS_WITH_NOTES`, `PASS`, `NOT_APPLICABLE`. Pilihan `NOT_APPLICABLE` memerlukan justifikasi dalam `finding`.
5. Untuk temuan yang diperbaiki, isi `remediation_reference` dengan commit atau dokumen perbaikan. Keputusan positif memerlukan `verification_reference`, `verified_by`, dan `verified_date` dari verifikasi independen.
6. Keputusan akhir review hanya boleh ditetapkan setelah seluruh kriteria diperiksa, temuan HIGH/CRITICAL ditutup dan diverifikasi, cakupan dan rubrik disetujui, serta penanggung jawab akademik memberi otorisasi yang terpisah. **CI tidak dapat memberikan persetujuan akademik.**

## Pengendalian kualitas
`tests/p03/test_c11_academic_review_register.py` menguji kelengkapan sepuluh ID, nilai status, kewajiban bukti untuk keputusan yang sudah dinilai, dan pencegahan PASS tanpa verifikasi atau dengan temuan HIGH/CRITICAL tanpa rujukan perbaikan. Ini **validasi struktur**, bukan verifikasi kebenaran isi temuan. Workflow `p03-c11-academic-review-integrity.yml` menjalankannya pada perubahan relevan.

## Keterbatasan dan gate
Belum ada reviewer ditunjuk, temuan nyata, atau hasil signoff. Audit aksesibilitas manual dan otorisasi pilot tetap terpisah. Jangan mengubah status pilot SD/SMP, PR #8 (draft), `main`, atau baseline frozen.
