# P03-A3-R8F45 — Final Regression Verification & Internal Content Baseline

**Status: TECHNICAL_REGRESSION_PASS / INTERNAL_CONTENT_BASELINE_PINNED / INDEPENDENT_REVIEW_PENDING / DO_NOT_FREEZE / NO_GO**

## Baseline yang diverifikasi
- Repository: `itera-bermatika/fondasi-matematika-tka`.
- Draft PR #8: https://github.com/itera-bermatika/fondasi-matematika-tka/pull/8
- **Pinned technical/content snapshot:** `6f590715afd9a3102329dc96fdc2998a8bb83705` (HEAD R8F44).
- Perubahan R8F45 ini hanya menambahkan laporan; hasil CI di bawah **melekat pada SHA yang dipin**, bukan otomatis pada HEAD setelah commit laporan.

## Bukti GitHub Actions pada SHA pinned
| Jenis | Hasil | Keterangan |
|---|---|---|
| Push | **9/9 success** | R8F29, R8F30, R8F34 dan enam workflow lain |
| Pull request | **14/14 success** | Termasuk workflow baru R8F43 |
| R8F43 assessment consistency | **6/6 unittest OK** | PR run `51284929751`, job `158421423231` |
| R8F29 preview regression | **success** | Push run `51284919888`; PR run `51284929732` |
| R8F30 browser integration | **success** | Push run `51284919793`; PR run `51284929898` |
| R8F34 academic remediation | **success** | Push run `51284919771`; PR run `51284929798` |

Referensi:
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51284929751
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51284929898
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51284919771

## Penutupan defect R8F44
- Kegagalan sebelumnya disebabkan pemeriksaan literal `berbeda ukuran` yang tidak menerima redaksi setara `berukuran lebih besar daripada` pada naskah SD.
- Assertion diperbaiki pada commit `20f780c349d74042c46ed62c6f2e88be533debfb`.
- **Recheck PASS:** keenam pengujian R8F43 berhasil pada baseline pinned. Tidak ada perubahan substansi matematika untuk menutup defect ini.

## Ruang lingkup baseline internal
- Naskah SD/SMP R8F27 beserta pengayaan opsional R8F42.
- HTML pratinjau R8F28 dengan lima textarea dan ekspor lokal.
- Rubrik SD empat bukti dan rubrik SMP-L1/T1 terpisah.
- Pengujian R8F29, R8F30, R8F34, R8F43.
- Aset SVG/harness visual yang sebelumnya dibekukan **tidak diubah**.

## Batas keputusan
**Baseline internal** berarti snapshot teknis yang konsisten untuk dilanjutkan dan diaudit, **bukan** `FREEZE` akademik atau izin publikasi. Pengayaan tetap opsional dan belum diskor. Reviewer independen belum ditunjuk; penunjukannya akan ditentukan sendiri oleh koordinator. Uji siswa dan NVDA belum dilakukan. Status **DO_NOT_FREEZE / NO_GO**; PR #8 tetap draft dan tidak merge ke `main`.
