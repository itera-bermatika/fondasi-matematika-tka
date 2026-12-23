# P03-C16 — Audit Miskonsepsi dan Pengurangan False Positive Umpan Balik SMA

**Status: IMPLEMENTED / CI_C16_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Verifikasi baseline C15
Workflow P03 C05 quadratic functional validation, run **51294949516**, pada commit **028a75ce84f676fd03ccd47d0488fdf56945bb39**: **COMPLETED / SUCCESS**; log mencatat **6/6 static** dan **13/13 Chromium**, total **19/19 PASS**. Hasil tersebut tidak otomatis berlaku untuk perubahan C16.

## Temuan dan perbaikan C16
1. **Miskonsepsi eksplisit:** jawaban “a positif membuka ke bawah dan puncak maksimum” sebelumnya hanya dianggap menyebut istilah penting. Kini sistem meminta pemeriksaan ulang hubungan tanda a, arah buka, dan ekstrem, tanpa menyatakan benar/salah.
2. **Penyangkalan dan keraguan:** respons “tidak yakin”, “belum”, “bukan”, dan pola serupa diarahkan untuk memperjelas pernyataan dan bukti, bukan diberi penguatan kata kunci.
3. **Kodomain vs range:** klaim eksplisit “range selalu sama dengan kodomain” memicu permintaan membandingkan himpunan keluaran dan kodomain yang dideklarasikan.
4. **False positive karakter b:** aturan sebelumnya cocok dengan huruf b di kata apa pun; kini hanya `b` sebagai token terpisah atau istilah kontekstual yang dipakai.
5. **Bahasa umpan balik:** tetap tidak memberikan skor, sertifikasi jawaban, atau jawaban akhir; logika berbasis pola tidak mengklaim memahami seluruh semantik bahasa Indonesia.

## Pengujian
Empat tes browser baru ditambahkan: (i) a positif–buka bawah, (ii) negasi/ketidakpastian, (iii) penyamaan range dan kodomain, (iv) huruf b di dalam kata. Suite diharapkan **23 tes** (6 statis + 17 browser); **jangan klaim PASS sampai workflow terbaru selesai**.

## Batas heuristik
Pola eksplisit tetap dapat menghasilkan false positive/false negative untuk kalimat majemuk, kutipan, koreksi diri, ironi, dan variasi penulisan rumus. Pengujian regresi bukan validasi psikometrik maupun review akademik independen. Review tetap **ditunda**, bukan dihapus, dan uji siswa tidak diizinkan.

PR #8 tetap draft. Tidak mengubah main, baseline SD/SMP, atau bukti pilot.
