# P03-C27 — Integrasi Lintas Materi SMA dan Konsolidasi Arsitektur

**Status: IMPLEMENTED / C27_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline P03-C26
Workflow run **51302005712** (13 tes browser fungsi linear) dan **51302005813** (4 tes kontrak bersama) pada commit `0a1353c4641f3070d06a18999b8a014e17b8a897` sama-sama berakhir **SUCCESS**. Ini mengonfirmasi perbaikan inisialisasi JavaScript dan kontrak C26; tidak memvalidasi otomatis C27.

## Integrasi yang diimplementasikan
Dua laboratorium offline SMA sekarang diuji melalui **satu workflow integrasi** `.github/workflows/p03-c27-sma-cross-unit-integration.yml`, tanpa mengubah atau menggabungkan mesin matematika masing-masing. Suite `test_c27_sma_cross_unit_browser.py` memeriksa:
1. Keempat navigasi tahap pada kedua unit dan target fokus keyboard.
2. Kesinambungan catatan selama berpindah bagian.
3. Isolasi checkbox refleksi ketika berpindah unit.
4. Invarian khusus topik: range fungsi linear konstan dan titik puncak/range fungsi kuadrat.
5. Reflow pada lebar 320px dan 375px, termasuk setelah navigasi.
6. Tidak ada persistensi jawaban setelah meninggalkan dan membuka kembali halaman.

Workflow juga menjalankan empat tes kontrak bersama. Target total **10 tes (4 kontrak + 6 browser)**. Hasil C27 menunggu CI dan harus diperiksa sebelum dinyatakan PASS.

## Keputusan arsitektur
- **Komponen yang dapat distandardisasi:** label empat tahap pembelajaran, struktur dugaan–bukti–revisi, empat kriteria refleksi, aturan tidak melakukan penskoran otomatis, navigasi keyboard, dan perilaku data lokal sementara.
- **Komponen yang harus terpisah:** model matematis, perhitungan range, grafik, aturan diagnosis, petunjuk remedial spesifik, serta contoh soal tiap topik.
- **Belum dilakukan:** ekstraksi modul JavaScript bersama, penggabungan dua HTML menjadi satu aplikasi, penambahan backend, penyimpanan akun siswa, atau pengubahan baseline SD/SMP. Hal-hal tersebut memerlukan desain antarmuka modul dan regresi yang lebih luas.
- **Batas bukti:** browser otomatis dan kontrak statis tidak membuktikan kualitas pedagogis atau aksesibilitas pembaca layar nyata.

## Keputusan gerbang
Review akademik independen tetap ditunda sesuai arahan pengguna. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau pilot siswa. Status keseluruhan **DO_NOT_FREEZE / NO_GO**.
