# P03-C62 — Perbaikan Fokus Keyboard dan Nilai Slider

**Status: IMPLEMENTED / AUTOMATED_CI_PENDING / MANUAL_NVDA_PENDING / DO_NOT_FREEZE / NO_GO**

## Perbaikan
- Pada C47, setiap perubahan parameter atau reset menyimpan nilai viewport grafik, membuat ulang grafik, lalu mengembalikan nilai viewport dan fokus keyboard bila fokus sebelumnya berada di slider viewport. Ini mencegah pengaturan viewport kembali ke default dan mengurangi risiko kehilangan fokus ketika elemen lama diganti.
- Slider parameter a, h, k kini memiliki `aria-describedby` yang mengacu pada elemen output nilainya. Slider viewport C46 juga mengacu pada output rentang tampilan.
- Tidak ada perubahan pada definisi fungsi, domain, range, asimtot, contoh diskret, ataupun mekanisme penilaian.

## Regresi otomatis
Empat pengujian Playwright baru di `tests/p03/test_c62_rational_accessibility_regression.py`: (1) fokus dan nilai viewport tetap setelah perubahan h, (2) navigasi ArrowRight pada viewport setelah perubahan k, (3) hubungan label/output untuk semua slider, (4) reset parameter mempertahankan pengaturan viewport. Suite ditambahkan ke workflow Chromium C51.

## Batasan
Perubahan ini diuji secara konseptual melalui inspeksi kode dan **belum dikonfirmasi PASS di GitHub Actions pada SHA terbaru**. `aria-describedby` dan fokus DOM tidak menjamin pembacaan NVDA; perlu uji Edge + NVDA nyata dan zoom 200%/400%. Fokus dipulihkan pada node slider pengganti, bukan identitas DOM yang sama; pengumuman ulang pembaca layar harus diverifikasi.

## Gerbang
Technical CI PASS untuk SHA final; audit akademik independen; A01–A08 aksesibilitas manual dan temuan mayor/kritis ditutup. PR #8 tetap draft; tidak ada freeze atau merge.
