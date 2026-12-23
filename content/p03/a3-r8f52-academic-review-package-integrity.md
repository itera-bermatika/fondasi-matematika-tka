# P03-A3-R8F52 — Academic Review Package Integrity & Pre-Assignment Verification

**Status: PRE_ASSIGNMENT_CONTRACT_CONFIGURED / CI_NOT_YET_VERIFIED / REVIEWERS_UNASSIGNED / NOT_SENT / DO_NOT_FREEZE / NO_GO**

## Implementasi
- Perbaikan format pada `a3-r8f38-independent-reviewer-assignment-pack.md`: dua karakter escape `\\n\\n` yang tertulis literal dikembalikan menjadi pemisah paragraf.
- `tests/p03/test_r8f52_review_package_integrity.py`: enam pemeriksaan terhadap 23 kolom register, dua penugasan, SHA baseline seragam, status reviewer kosong, instrumen enam dimensi, keberadaan sumber konten/rubrik/HTML, serta draf undangan yang belum dikirim.
- `.github/workflows/p03-r8f52-review-package-integrity.yml`: jalankan enam pemeriksaan pada push dan PR saat sumber terkait berubah.

## Kontrak baseline
- SD: `AR-SD-01`; SMP: `AR-SMP-01`; keduanya `NOT_ASSIGNED`.
- SHA konten yang dipin: `6f590715afd9a3102329dc96fdc2998a8bb83705` (R8F45).
- Belum ada reviewer, undangan, nilai, signoff, temuan reviewer, atau uji siswa.
- Tes otomatis membuktikan **konsistensi paket**, bukan akurasi pedagogis independen.

## Verifikasi dan batas
Pada pemeriksaan awal, HEAD R8F51 `9fbad4b91ea9b3918f020651e1d95b52cb06c671` memiliki beberapa workflow masih berjalan. Workflow baru R8F52 dibuat pada commit `24675cf2d54599fbebf5537d0c788d14f6116ce9`; status hasil **belum terverifikasi** saat laporan disusun. Jangan menganggap tes PASS sebelum log GitHub Actions diperiksa.

Tidak ada perubahan pada materi siswa, rubrik, SVG, `main`, atau status draft PR #8. Review akademik, uji siswa, dan aksesibilitas masih gate tersendiri. **DO_NOT_FREEZE / NO_GO**.
