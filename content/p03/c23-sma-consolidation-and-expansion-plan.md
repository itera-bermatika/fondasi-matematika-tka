# P03-C23 — Konsolidasi Prototipe SMA dan Rancangan Perluasan Materi

**Status: IMPLEMENTED / C23_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Verifikasi baseline C22
GitHub Actions **P03 C05 quadratic functional validation**, run **51298622247**, pada commit `716ae4632466364008856161b0140c722b83090d` berakhir **SUCCESS**. Ini memvalidasi baseline C22, bukan otomatis perubahan C23.

## Konsolidasi yang diterapkan
Pada `c04-sma-quadratic-interactive-lab.html` tiga langkah Guided Learning kini menggunakan satu registry `learningUnits` dengan ID `SMA-FK-QUADRATIC-01`, jenjang `SMA`, topik `fungsi-kuadrat`, dan array `units`. Catatan, umpan balik, diagnosis, dan penghitung bantuan kini dibentuk dari jumlah langkah di registry, bukan array tiga elemen yang diketik manual. Jumlah tugas formatif juga dibentuk dari jumlah prompt dan diperiksa kesesuaiannya dengan registry.

Perubahan ini adalah **refaktor internal terbatas**: prototipe tetap satu file HTML yang dapat dibuka tanpa server. Registry baru belum merupakan API lintas topik, belum mendukung penyimpanan atau impor konten, dan belum menggeneralisasi aturan diagnosis fungsi kuadrat ke fungsi lain. Memindahkan semua aturan secara otomatis akan berisiko salah secara matematis.

## Regresi
Dua tes browser baru memeriksa metadata registry, kesesuaian jumlah langkah dan tugas formatif, serta isolasi catatan antarlangkah. Target **41 pengujian** (6 statis + 35 browser); hasil C23 masih menunggu CI.

## Rencana perluasan yang dibatasi cakupan resmi
Dokumen audit C02 mencatat matriks TKA SMA Matematika wajib pada **Aljabar → Fungsi** mencakup domain, kodomain, range dan representasi fungsi linear, kuadrat, rasional. Referensi resmi yang sebelumnya diperiksa: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sma/matematika .

**Kandidat berikut: fungsi linear SMA**, karena berdekatan dalam matriks fungsi dan memungkinkan penggunaan ulang pola eksplorasi aljabar–tabel–grafik, dugaan–bukti–revisi, serta refleksi. Namun materi, contoh, diagnosis, dan remedial fungsi linear **harus dirancang dan diuji sendiri**; jangan mengasumsikan bahwa aturan parabola berlaku untuk garis lurus.

Rancangan kontrak unit berikutnya:
- Identitas dan metadata jenjang/topik/rujukan kurikulum.
- Definisi domain, kodomain, range dan batas viewport yang eksplisit.
- Model matematis serta invariannya yang dapat diuji.
- Langkah guided learning dan pertanyaan formatif yang selaras.
- Aturan diagnosis spesifik topik dengan kasus false positive/negative.
- Rubrik refleksi yang tidak menjadi skor otomatis.
- Pengujian matematis, aksesibilitas, dan responsivitas.

## Keputusan dan batas
Perluasan belum dikerjakan pada C23. Tidak ada review independen, uji siswa, persetujuan pilot, merge, freeze, atau publikasi. Review tetap ditunda atas keputusan pengguna; PR #8 tetap draft. Baseline SD/SMP dan main tidak diubah.
