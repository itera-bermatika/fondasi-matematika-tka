# P03-C07 — Integrasi Guided Learning dan Penyempurnaan UX SMA

**Status: IMPLEMENTED / BROWSER_CI_PENDING / ACADEMIC_UNREVIEWED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Perubahan substantif
Laboratorium `content/p03/c04-sma-quadratic-interactive-lab.html` diperluas dengan alur tiga langkah:
1. Mengamati pengaruh tanda koefisien a terhadap arah buka dan ekstrem.
2. Menyelidiki pengaruh b pada sumbu simetri sambil menjaga a dan c.
3. Membandingkan domain real dan diskret, serta kodomain dan range.

Setiap langkah menyediakan pertanyaan penalaran, area catatan siswa, tombol petunjuk opsional yang hanya memberi arah berpikir, dan navigasi sebelumnya/berikutnya. Catatan dipertahankan saat berpindah langkah, **hanya dalam memori halaman**, dan hilang saat reload; tidak ada penyimpanan lokal, server, penilaian otomatis, atau pembocoran kunci soal. Fokus keyboard berpindah ke judul langkah; status dan ekspansi petunjuk menggunakan atribut aksesibilitas.

## Pengujian
Menambahkan dua kasus browser pada `tests/p03/test_c05_quadratic_browser.py`: (i) navigasi tiga langkah dan perilaku petunjuk; (ii) isolasi catatan per langkah dan hilang setelah reload. Enam pengujian browser sebelumnya tetap ada; enam pemeriksaan statis tetap ada. **Total direncanakan 14 pengujian otomatis**, belum boleh diklaim PASS sebelum log CI pada SHA terbaru diperiksa.

Workflow C05 yang sudah ada memicu tes ketika HTML atau berkas browser test berubah. Pengujian keyboard manual, pembaca layar, zoom, dan validasi pedagogis tetap terbuka.

## Kendali
Tidak mengubah pilot SD/SMP, aset SVG baseline, reviewer, register siswa, atau branch main. PR #8 tetap draft; tidak ada otorisasi pilot, freeze atau publikasi.
