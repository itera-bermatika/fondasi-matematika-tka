# P03-C29 — Validasi Modul Bersama dan Persiapan Arsitektur Multi-Materi

**Status: IMPLEMENTED / C29_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline terverifikasi
GitHub Actions P03-C28 run **51303718978** pada commit `230bc8819b843f3ed30241ed01e8b627de3dd141` berakhir **SUCCESS**, dengan **6 tes modul bersama, 13 tes fungsi linear, dan 35 tes fungsi kuadrat**: total **54/54 PASS**. Angka ini memperbaiki estimasi 52 tes dalam dokumentasi C28; tidak berlaku otomatis untuk perubahan C29.

## Perubahan implementasi
1. Modul `assets/c28-shared-learning.js` kini menyediakan `FondasiLearning.configure({id,topic,stages})`. Konfigurasi harus memiliki ID berbentuk `SMA-...`, topik nonkosong, dan tepat empat tahap berurutan: `explore`, `guided`, `formative`, `reflection`. Hasil dan array tahap dibekukan (immutable) dan tidak memegang referensi array milik pemanggil.
2. Dua unit yang telah ada mendaftarkan konfigurasi topiknya masing-masing melalui API bersama. ID konfigurasi diekspos sebagai atribut `data-learning-config` untuk pengujian tanpa mengakses variabel privat.
3. **Ketahanan ketika berkas modul hilang:** kedua halaman menampilkan pesan kesalahan yang dapat ditindaklanjuti, menyebut kebutuhan folder `assets`, dan menghentikan inisialisasi aktivitas alih-alih gagal diam-diam dengan `ReferenceError`. Pesan bukan pemulihan otomatis: pengguna masih perlu menempatkan berkas pada struktur folder yang benar.
4. Tes modul ditambah tiga skenario: validitas konfigurasi dua unit, penolakan konfigurasi tidak sah/isolasi referensi, dan simulasi kegagalan memuat modul. Workflow C28 yang sudah ada menjalankan pengujian baru bersama regresi linear dan kuadrat.

## Kontrak multi-materi yang diusulkan
`configure()` sengaja hanya memvalidasi identitas dan urutan tahap pembelajaran. Untuk topik baru, model matematika, himpunan domain/kodomain/range, representasi, diagnosis, petunjuk bertahap, dan rubrik spesifik harus disediakan dan diuji terpisah. Modul ini **belum** membuat materi baru secara otomatis, belum mengimpor JSON eksternal, belum menyimpan jawaban, dan belum menjadi framework UI generik.

## Bukti dan batas
Target C29: **57 tes browser** (9 modul bersama + 13 linear + 35 kuadrat). Hasil **CI C29 belum dikonfirmasi**. Pengujian manual pembaca layar, validasi akademik independen, dan pilot siswa tetap belum dilakukan. PR #8 tetap draft, tidak ada merge, freeze, publikasi, atau perubahan main/baseline SD/SMP.
