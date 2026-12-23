# P03-C19 — Evaluasi Formatif Berbasis Penalaran Fungsi Kuadrat SMA

**Status: IMPLEMENTED / C19_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline C18
GitHub Actions run **51296854133** pada commit `4f3b246fa47712594101c6a03fdefd1fbdde36e2`: **SUCCESS**. Bukti ini memverifikasi perubahan kode C18, bukan otomatis C19.

## Fitur yang diimplementasikan
Di `c04-sma-quadratic-interactive-lab.html` ditambahkan bagian **6. Evaluasi formatif: dugaan, bukti, revisi** dengan tiga tugas:
1. Tanda koefisien a dan jenis ekstrem pada domain real.
2. Koefisien b dan sumbu simetri ketika a,c tetap.
3. Domain diskret, kodomain ℝ, dan range aktual.

Untuk setiap tugas siswa menuliskan **dugaan awal**, **bukti dari grafik/tabel/perhitungan**, serta **revisi kesimpulan dengan alasan**. Tombol `Periksa kelengkapan proses` mengarahkan bagian yang masih kosong, terlalu singkat, atau sudah terisi. Status terisi **tidak berarti benar**: sistem tidak menilai kebenaran, tidak menghasilkan skor, tidak membandingkan jawaban dengan kunci, dan tidak menyimpan data di luar memori halaman.

Jawaban dipisahkan per tugas. Mengubah jawaban menghapus umpan balik sebelumnya; `Kosongkan jawaban tugas ini` tidak menghapus tugas lain. Memuat ulang halaman menghapus seluruh catatan.

## Pengujian dan risiko
Tiga pengujian browser ditambahkan: (i) alur kelengkapan dugaan–bukti–revisi, (ii) isolasi tiga tugas dan penghapusan selektif, (iii) invalidasi umpan balik setelah edit dan hilangnya data setelah reload. Target suite **32 pemeriksaan** (6 statis + 26 browser); **CI C19 belum dikonfirmasi**.

Keterbatasan: pemeriksaan berbasis keberadaan dan panjang teks, sehingga argumen yang keliru pun dapat terdeteksi lengkap. Prototipe tidak boleh digunakan sebagai penilaian sumatif, sertifikasi penguasaan, atau bukti validasi akademik. Uji siswa, review independen, dan aksesibilitas manual masih terpisah; review ditunda atas keputusan pengguna.

PR #8 tetap draft. Tidak ada merge, freeze, publikasi, atau perubahan baseline SD/SMP.
