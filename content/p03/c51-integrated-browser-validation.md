# P03-C51 — Pengujian Browser Terintegrasi C47–C49

**Status: TESTS_AUTHORED / CI_PENDING / REVIEW_DEFERRED / DO_NOT_FREEZE / NO_GO**

## Deliverables
1. `tests/p03/test_c51_rational_browser_integration.py`: 11 pengujian Chromium untuk investigasi C48 dan konsistensi C49.
2. `.github/workflows/p03-c51-rational-browser.yml`: menjalankan regresi C47, integrasi C51, dan gate struktural C50 pada PR/push/manual.

## Cakupan pengujian
- Tiga pilihan investigasi dan pilihan aktif.
- Petunjuk mensyaratkan pengamatan awal.
- Perpindahan investigasi menghapus isian dan umpan balik.
- Pemeriksaan kelengkapan tidak mengklaim benar secara matematis.
- Satu parameter berubah: tabel sebelum/sesudah untuk h dan asimtot.
- Banyak parameter berubah: peringatan dan pengambilan baseline baru.
- Reset slider menyegarkan tabel.
- Penolakan a=0.
- Isolasi unit linear dan kuadrat.
- Reflow viewport 320 px.
- Fokus dan aktivasi tombol menggunakan keyboard.

## Bukti yang belum tersedia
Tidak ada bukti PASS dari eksekusi workflow baru pada SHA kandidat, belum ada review akademik independen, uji screen reader manual, dan audit aksesibilitas menyeluruh. Jika CI gagal, perbaiki implementasi dan tes sesuai log, jangan mengubah ekspektasi untuk menyembunyikan bug.

## Exit criteria
C47+C51 browser PASS, C50 structural PASS, regresi C43–C46 PASS, tidak ada pageerror, aksesibilitas manual dan review akademik disetujui. Baru kemudian pertimbangkan gerbang freeze; PR #8 memuat pekerjaan lebih luas dan memerlukan review terpisah.

**Keputusan: DO_NOT_FREEZE / NO_GO.** Tidak ada merge, publikasi siswa, akun, API, atau scoring.
