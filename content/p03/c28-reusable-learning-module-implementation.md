# P03-C28 — Kerangka Modul Pembelajaran yang Dapat Digunakan Ulang

**Status: IMPLEMENTED / C28_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline
GitHub Actions run **51302790868**, workflow integrasi P03-C27 pada commit `f52758da6991db556a60afd22b9d172495235836`, selesai **SUCCESS**. Ini memvalidasi baseline integrasi C27, bukan otomatis refaktor C28.

## Implementasi
Modul JavaScript **`content/p03/assets/c28-shared-learning.js`** kini digunakan bersama oleh dua halaman HTML offline:
- `c04-sma-quadratic-interactive-lab.html`
- `c24-sma-linear-interactive-lab.html`

API kecil dan topik-netral:
- `FondasiLearning.inspect(fields, reflection, minimumLength)`: memeriksa tiga isian (dugaan, bukti, revisi), jumlah indikator refleksi yang dicentang, serta isian terlalu singkat. Hasil **bukan** penilaian kebenaran.
- `FondasiLearning.empty()`: membuat keadaan kosong baru dengan empat indikator refleksi tanpa berbagi referensi array.

Kedua halaman kini memanggil utilitas bersama, tetapi **tetap memiliki teks umpan balik, diagram, diagnosis, aturan matematis, dan model interaksi spesifik topik**. Fungsi kuadrat mempertahankan ambang panjang 18 karakter; fungsi linear mempertahankan pemeriksaan kelengkapan tanpa ambang. Modul hanya membaca input lokal, tidak mengirim atau menyimpan data, dan dimuat melalui path relatif agar tetap berfungsi melalui `file://` tanpa server.

## Pengujian
Workflow `p03-c28-shared-learning-module.yml` menjalankan:
- **6 tes browser modul bersama**: pemuatan offline, validasi kontrak, larangan skor, umpan balik kedua unit, isolasi objek kosong.
- **13 tes browser linear** dan **33 tes browser kuadrat** yang sudah ada.
- Target **52 tes browser**; hasil C28 masih menunggu CI. Integrasi C27 memiliki workflow tersendiri.

## Batas arsitektur
Ini adalah ekstraksi modul JavaScript bersama **yang benar-benar digunakan runtime**, bukan sekadar kontrak JSON. Namun belum ada framework aplikasi generik, mesin soal lintas topik, penyimpanan, backend, atau penskoran otomatis. Halaman offline kini memerlukan file modul relatif pada folder `assets`; menyalin hanya HTML tanpa modul akan membuat halaman tidak berjalan. Untuk distribusi, kedua HTML dan folder assets harus dipaketkan bersama.

Review akademik independen tetap ditunda; belum ada uji siswa atau NVDA manual. PR #8 tetap draft. Tidak ada merge, freeze, publikasi, atau perubahan baseline SD/SMP.
