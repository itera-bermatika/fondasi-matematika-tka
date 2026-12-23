# P03-C45 — Interaksi dan Guided Learning Fungsi Rasional

**Status: IMPLEMENTED_INTERNAL / C43_C44_CI_PENDING / C45_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Status CI yang diperiksa
- C43 run 51312062560: job 158513527351 masih queued.
- C44 run 51312494931: job 158515008167 masih queued.
- C41 gate 72 tes telah completed/success, dan C42 10 tes completed/success, sebagaimana diaudit C44.
- C45 menambahkan 10 tes browser baru; hasil PASS belum boleh diklaim sampai log workflow tersedia.

## Perubahan
- `assets/c45-rational-guided-steps.js`: empat langkah inkuiri berurutan (penyebut/domain; tabel dan range diskret; range domain real; asimtot dan representasi). Setiap langkah memiliki pertanyaan terbuka dan satu petunjuk spesifik yang ditampilkan hanya atas permintaan. Pergantian langkah menyembunyikan petunjuk sebelumnya, dan `aria-pressed` menandai langkah aktif.
- `c45-rational-guided-preview.html`: pratinjau internal baru yang menggunakan C44 sebagai basis. Unit linear dan kuadrat tetap dapat dibuka, tetapi langkah khusus rasional hanya muncul pada `?unit=rational`. Modul hilang menyebabkan error yang terlihat; template utama C30 dan pratinjau C44 tidak diubah.
- `tests/p03/test_c45_rational_guided.py`: 10 tes Chromium untuk navigasi, konten pertanyaan, petunjuk, state aksesibilitas, isolasi lintas topik, kegagalan modul, dan reflow.
- Workflow `p03-c45-rational-guided.yml` menjalankan tes tersebut pada CI.

## Batas
Petunjuk **tidak mengoreksi jawaban secara otomatis** dan tidak mengeluarkan skor; pengguna tetap diminta mengemukakan alasan matematis. Asimtot dan range yang dijelaskan hanya berlaku untuk \(f(x)=2/(x-1)+3\) dan keluarga \(a/(x-h)+k\), \(a\ne0\), bukan fungsi rasional umum. Tidak ada grafik interaktif baru, penyimpanan, akun, atau API eksternal. Belum ada review akademik independen, pengujian NVDA manual, maupun pilot siswa. PR #8 tetap draft, tanpa merge/freeze/publikasi/perubahan main. **DO_NOT_FREEZE / NO_GO**.
