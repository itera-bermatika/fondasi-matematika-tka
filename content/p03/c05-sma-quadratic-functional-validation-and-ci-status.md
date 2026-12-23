# P03-C05 — Pengujian Fungsional dan Validasi Matematis Visualisasi Fungsi Kuadrat

**Status: AUTOMATED_TESTS_COMMITTED / CI_PENDING / MANUAL_ACCESSIBILITY_PENDING / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Hasil implementasi
- Enam pengujian statis C04 dipertahankan di `tests/p03/test_c04_quadratic_lab.py`.
- Enam pengujian browser Chromium Playwright ditambahkan di `tests/p03/test_c05_quadratic_browser.py`.
- Workflow `.github/workflows/p03-c05-quadratic-functional-validation.yml` ditambahkan untuk menjalankan pengujian statis dan browser pada push/PR relevan.
- Tidak ada perubahan ke visualisasi C04 pada tahap ini; tidak ada perubahan materi pilot SD/SMP.

## Matriks skenario browser
| Kasus | Ekspektasi matematis/perilaku | Metode |
|---|---|---|
| Default `a=1,b=−4,c=3` | Puncak (2,−1), sumbu x=2, range [−1,∞), tabel 3,0,−1,0,3 | Playwright DOM |
| `a=−1,b=4,c=−3` | Puncak (2,1), range (−∞,1], membuka ke bawah | Input event + DOM |
| Domain diskret | Lima titik, tidak ada kurva, range {−1,0,3}, kodomain ℝ | DOM/SVG |
| `a=0` | Nilai ditolak, tidak terjadi pembagian nol | Input event |
| Reset | Parameter dan domain kembali ke awal, fokus ke slider a | DOM/fokus |
| Viewport 375px | Tidak ada overflow horizontal, SVG terlihat | Browser viewport |

## Batas verifikasi
Pada saat laporan disusun, workflow C05 **baru ditambahkan** dan belum diperoleh bukti log keberhasilan. Oleh karena itu **tidak** mengklaim 12/12 PASS atau browser QA selesai. CI perlu dipantau dan kegagalan nyata harus diperbaiki sebelum status teknis dinyatakan PASS.

Pengujian otomatis tidak menggantikan pemeriksaan grafik visual, interaksi touch, zoom 200%, keyboard-only, NVDA/screen reader, atau validasi akademik independen. Tidak ada sesi siswa, skor siswa, reviewer atau signoff yang direkayasa.

**Keputusan: DO_NOT_FREEZE / NO_GO.** PR #8 tetap draft; tidak merge `main` atau publikasi.
