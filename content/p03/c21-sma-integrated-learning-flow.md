# P03-C21 — Integrasi Alur Pembelajaran Fungsi Kuadrat SMA

**Status: IMPLEMENTED / C21_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline terverifikasi
Workflow `P03 C05 quadratic functional validation`, run **51297706064** pada commit `4a261c582976b58a83fec72eb38de363861e3bb2`, berakhir **SUCCESS**: 6/6 tes statis dan 28/28 browser, total **34/34 PASS**. Perbaikan overflow layar 375px pada C20 termasuk di dalam baseline ini.

## Implementasi
Halaman `c04-sma-quadratic-interactive-lab.html` kini mempunyai navigasi **Alur pembelajaran terpadu** yang menghubungkan:
1. Eksplorasi koefisien, grafik, dan tabel.
2. Eksplorasi terbimbing dengan diagnosis sementara dan bantuan remedial bertingkat.
3. Evaluasi formatif dengan dugaan, bukti, dan revisi.
4. Refleksi diri menggunakan empat indikator rubrik.

Tombol navigasi mengarahkan fokus keyboard ke kontrol atau judul yang relevan. Ringkasan progres menunjukkan **jumlah isian**: banyak langkah guided learning berisi catatan, jumlah komponen tugas formatif aktif yang terisi, dan banyak indikator refleksi yang dicentang. **Ini bukan skor, kelulusan, atau ukuran ketepatan matematika**. Siswa bebas berpindah dan memperbaiki pekerjaan; tidak ada penguncian atau penilaian otomatis.

Data tetap hanya dalam memori halaman; reload menghapusnya. Tidak ada API, akun siswa, penyimpanan, pelacakan, atau pengiriman data.

## Pengujian
Dua tes browser baru memeriksa perpindahan fokus antartahap serta pembaruan progres tanpa penskoran, termasuk reset setelah reload. Target suite **36 tes** (6 statis + 30 browser). Hasil C21 belum boleh dinyatakan PASS sebelum log terbaru diperiksa.

## Batas keputusan
Navigasi dan regresi browser tidak menggantikan pengujian manual pembaca layar, review akademik independen, atau evaluasi pedagogis dengan siswa. Review independen ditunda atas keputusan pengguna, bukan dihapus. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau izin pilot siswa.
