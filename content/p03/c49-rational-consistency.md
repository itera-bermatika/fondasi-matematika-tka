# P03-C49 — Konsistensi Perubahan Parameter Fungsi Rasional

**Status: IMPLEMENTED_INTERNAL / BROWSER_CI_PENDING / REVIEW_DEFERRED / DO_NOT_FREEZE / NO_GO**

## Implementasi
- Modul `assets/c49-rational-consistency.js` terintegrasi pada pratinjau internal C47, hanya unit rasional.
- Siswa dapat menyimpan keadaan awal dan membandingkan parameter a,h,k dengan keadaan setelah perubahan slider.
- Tabel sebelum/sesudah menampilkan parameter, asimtot, pengecualian domain, dan pengecualian range.
- Sistem mengingatkan jika lebih dari satu parameter berubah; tidak menyatakan hubungan kausal dari perubahan simultan.
- Model matematis deterministik memeriksa a ≠ 0, nilai parameter hingga, asimtot x=h dan y=k, domain R kecuali h, range R kecuali k.
- Pemeriksaan tidak memberikan skor atau memvalidasi kebenaran uraian siswa.

## Pengujian
`node tests/p03/test_c49_rational_consistency.cjs` menyediakan 14 asersi deterministik (belum dijalankan di CI pada saat commit).
Masih wajib: tes browser untuk sinkronisasi slider, reset, baseline, tabel, reflow, keyboard, screen reader, serta regresi C43–C48.

## Batas dan keputusan
Tidak ada perubahan branch main, merge, persistensi, API, akun, publikasi, atau pilot siswa. PR #8 tetap draft.
**DO_NOT_FREEZE / NO_GO** sampai bukti CI, regresi, aksesibilitas, dan review akademik tersedia.
