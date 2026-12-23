# P03-A3-R8F44 — CI Verification & Assessment Stabilization

**Status: CI_DEFECT_DIAGNOSED_AND_TEST_CORRECTED / RECHECK_PENDING / DO_NOT_FREEZE / NO_GO**

## Pemeriksaan baseline R8F43
- HEAD sebelum koreksi: `a95e5a3f254152427e812d1e6563156883d80885`.
- Push: **9/9** workflow sukses; workflow R8F43 tidak terpicu pada commit laporan saja karena path filter.
- PR: **13/14** workflow sukses, **1/14** gagal: `P03 R8F43 assessment consistency`, run `51284612269`, job `158420359195`.
- Log: `Ran 6 tests`, `FAILED (failures=1)`. Lima pengujian lain lulus.

## Akar kegagalan
`test_sd_optional_whole_size_concept_both_sources` mewajibkan frasa literal `berbeda ukuran` pada naskah dan HTML. HTML memuat `berbeda ukuran`, tetapi naskah menyatakan makna yang sama sebagai `berukuran lebih besar daripada`. Ini **mismatch redaksi pada tes**, bukan kesalahan konsep pecahan.

## Koreksi
- Berkas: `tests/p03/test_r8f43_assessment_consistency.py`.
- Assertion diperluas untuk menerima kedua frasa semantik yang didukung sumber: `berbeda ukuran` **atau** `berukuran lebih besar daripada`.
- Commit koreksi: `20f780c349d74042c46ed62c6f2e88be533debfb`.
- Naskah, HTML, SVG baseline, rubrik, lima textarea, dan ekspor jawaban **tidak diubah** pada koreksi ini.

## Status verifikasi ulang
Saat diperiksa, workflow R8F43 push run `51284869068` dan PR run `51284875491` pada commit koreksi masih **queued**. Jangan klaim PASS sebelum selesai. CI untuk HEAD laporan R8F44 perlu diverifikasi tersendiri bila relevan.

## Gate yang tidak berubah
- Reviewer independen SD/SMP belum ditunjuk; akan dipilih koordinator sendiri.
- Pengayaan masih opsional dan belum diskor.
- Uji siswa belum dilakukan, NVDA masih ditunda.
- PR #8 tetap draft; tidak ada merge ke `main`.
- **DO_NOT_FREEZE / NO_GO**.
