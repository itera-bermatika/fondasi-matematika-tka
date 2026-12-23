# P03-C15 — Guided Learning Adaptif Berbasis Aturan untuk Fungsi Kuadrat SMA

**Status: IMPLEMENTED / CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Perubahan substantif
Prototipe `c04-sma-quadratic-interactive-lab.html` kini memiliki tombol **Periksa penalaran** untuk masing-masing dari tiga langkah Guided Learning. Fungsi `guidedFeedback(step,text)` menghasilkan respons kontekstual berbasis aturan lokal:
1. Jawaban kosong: ajakan menuliskan pengamatan dan alasan.
2. Jawaban terlalu singkat: ajakan menambahkan bukti.
3. Langkah a: mengarahkan ke arah buka dan jenis ekstrem pada domain real.
4. Langkah b: mengarahkan ke dua nilai b dan sumbu simetri `x=−b/(2a)`.
5. Langkah domain: mengarahkan ke perbedaan kurva real, titik diskret, kodomain, dan range.

Umpan balik **bukan penilaian benar/salah**, tidak mengeluarkan skor, dan tidak menyatakan bahwa jawaban benar hanya karena kata kunci muncul. Heuristik dapat salah membaca negasi, sinonim, penjelasan implisit, atau jawaban matematis yang benar dengan redaksi berbeda. Karena itu, siswa harus tetap memverifikasi dengan grafik/tabel dan reviewer perlu mengevaluasi kualitas pedagogis sebelum pilot.

## Pengalaman pengguna dan privasi
- Catatan dan umpan balik terpisah untuk setiap langkah dan tetap ada saat berpindah langkah.
- Mengedit jawaban menghapus umpan balik lama sehingga siswa dapat meminta pemeriksaan ulang.
- Semua data hanya dalam memori halaman; reload menghapus catatan dan umpan balik. Tidak ada penyimpanan, API, pelacakan, AI generatif, atau biaya model.
- Umpan balik diumumkan melalui `role=status` dan `aria-live=polite`; aksesibilitas manual belum diuji.

## Pengujian
Dua regresi browser ditambahkan ke `tests/p03/test_c05_quadratic_browser.py`: jawaban kosong/parsial serta pemisahan respons per langkah dan penghapusan setelah reload. Suite diharapkan **19 tes** (6 statis + 13 browser). Jangan mengklaim PASS sebelum memeriksa log CI terbaru.

## Keputusan dan tindak lanjut
Review akademik independen **ditunda atas keputusan pengguna**, bukan dihapus. Tidak ada undangan reviewer, penilaian siswa, izin pilot, freeze, merge, atau publikasi. PR #8 tetap draft; main dan baseline SD/SMP tidak diubah.

Tahap substantif berikut yang disarankan setelah CI: uji miskonsepsi dan kasus negasi pada rule-based feedback; perbaiki false positives sebelum penggunaan oleh siswa.
