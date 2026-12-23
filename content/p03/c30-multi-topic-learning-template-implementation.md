# P03-C30 — Template Unit Pembelajaran Multi-Materi

**Status: IMPLEMENTED / C30_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline
Workflow C29 run **51304293536** masih **IN_PROGRESS** pada pemeriksaan awal C30. Jangan menganggap 57/57 PASS tanpa hasil final.

## Hasil implementasi
Template offline `c30-sma-multi-topic-template.html` kini memuat dua modul lokal melalui path relatif: `assets/c28-shared-learning.js` dan `assets/c30-unit-template-config.js`. Template tidak menyalin kode laboratorium linear atau kuadrat; ia merender judul, eksplorasi, tabel contoh, pertanyaan pengarah, dan petunjuk dari konfigurasi deklaratif.

Empat tahap tetap: eksplorasi, Guided Learning, evaluasi formatif dugaan–bukti–revisi, dan refleksi. Pemeriksaan kelengkapan memanggil `FondasiLearning.inspect`; konfigurasi diverifikasi menggunakan `FondasiLearning.configure`. Navigasi mengelola fokus keyboard. Ketika modul atau konfigurasi tidak dapat dimuat, halaman menampilkan pesan kesalahan dan tidak menginisialisasi aktivitas.

Konfigurasi contoh `SMA-TEMPLATE-LINEAR-01` menggunakan `f(x)=2x+1` dan tiga pasangan nilai (−1,−1), (0,1), (1,3). Ini **contoh teknis** untuk memverifikasi kontrak, bukan materi baru yang telah disetujui. Domain tabel {−1,0,1} dinyatakan eksplisit.

## Kontrak untuk unit berikutnya
Salin **hanya file konfigurasi** dengan nama baru, lalu ubah `id`, `topic`, `title`, `explore`, `guide`, `hints`, `example` sambil mempertahankan empat `stages`. Gunakan template HTML yang sama dan simpan berkas di struktur folder yang sesuai. Setiap konten matematika tetap harus diverifikasi sendiri. Template tidak otomatis membuat grafik, memeriksa bukti matematis, menilai kebenaran, atau mengimpor bank soal.

## Regresi dan batas
Sembilan tes Chromium baru memeriksa konfigurasi, tabel, navigasi, bantuan bertingkat, formatif, kehilangan modul/konfigurasi, responsivitas, dan tidak adanya persistensi. CI C30 belum dinyatakan PASS sampai log tersedia. Tidak ada data siswa, penyimpanan, skor, backend, merge, freeze, atau publikasi. Review akademik independen tetap ditunda; PR #8 tetap draft.
