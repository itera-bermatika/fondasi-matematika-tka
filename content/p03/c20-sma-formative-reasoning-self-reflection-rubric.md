# P03-C20 — Rubrik Refleksi Formatif dan Umpan Balik Penalaran Matematis

**Status: IMPLEMENTED / C20_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Bukti dan perbaikan baseline C19
GitHub Actions run **51297383729** pada commit `6484835dff5bafc8744736663b6434328a12b844` berakhir **FAILURE**. Semua 6 tes statis dan 25 dari 26 tes Chromium lulus; satu gagal pada lebar 375px: `document.documentElement.scrollWidth=401`. Perubahan C20 menambahkan pembatas lebar kontrol, `min-width:0`, pemenggalan teks, serta aturan reflow pada viewport sempit. Hasil perbaikan harus diverifikasi pada CI baru.

## Implementasi rubrik
Pada bagian **Evaluasi formatif: dugaan, bukti, revisi** di `c04-sma-quadratic-interactive-lab.html`, empat indikator refleksi diri ditambahkan:
1. Dugaan menyatakan hubungan matematis yang dapat diuji.
2. Bukti relevan dan dapat diperiksa melalui contoh atau perhitungan.
3. Hubungan logis antara bukti dan kesimpulan dijelaskan.
4. Revisi atau pemertahanan dugaan disertai alasan.

Masing-masing menggunakan checkbox sebagai **pernyataan refleksi siswa**, bukan penilaian otomatis. Ketika siswa meminta pemeriksaan, sistem mengingatkan jumlah indikator yang belum dicentang atau bahwa semua indikator telah dicentang tetapi **tidak membuktikan jawaban benar**. Tidak ada skor, persentase, predikat kelulusan, kunci jawaban, atau verifikasi kualitas penalaran.

Refleksi terpisah untuk tiga tugas, dapat dihapus per tugas, dan hilang setelah halaman dimuat ulang. Mengubah checkbox membatalkan umpan balik lama.

## Pengujian
Dua pengujian browser ditambahkan untuk memastikan checkbox tidak menghasilkan skor dan statusnya terpisah per tugas, serta dapat direset. Suite ditargetkan **34 tes** (6 statis + 28 browser). Hasil C20 belum boleh dinyatakan PASS sebelum CI selesai.

## Batas penggunaan
Rubrik belum divalidasi secara akademik, psikometrik, atau oleh siswa. Sistem belum bisa menilai ketepatan dugaan, relevansi bukti, ataupun logika revisi; centang merupakan refleksi diri, bukan observasi objektif. Review akademik independen **ditunda, tidak dihapus**. PR #8 tetap draft, tidak ada merge, freeze, publikasi, atau pilot siswa.
