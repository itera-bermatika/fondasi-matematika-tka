# P03-C47 — Eksplorasi Parameter Fungsi Rasional

**Status: IMPLEMENTED_INTERNAL / CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Implementasi
Dibuat pratinjau internal `c47-rational-parameter-preview.html` dan modul `assets/c47-rational-parameters.js` tanpa mengubah template utama C30 atau pratinjau C46. Slider a,h,k (rentang −4 sampai 4, langkah 0,5) mengubah grafik dua cabang, tabel nilai di sekitar pole, serta ringkasan domain, range dan asimtot pada fungsi \(f(x)=a/(x-h)+k\), \(a\ne0\). Nilai a=0 ditolak dan input dikembalikan ke nilai terakhir yang sah; tombol reset mengembalikan (a,h,k)=(2,1,3). Parameter eksplorasi bersifat lokal, tidak disimpan.

**Invarian matematis:** domain real \(\mathbb R\setminus\{h\}\), range real \(\mathbb R\setminus\{k\}\), asimtot tegak \(x=h\), asimtot datar \(y=k\). Perubahan a memengaruhi orientasi dan skala cabang tetapi tidak mengubah lokasi kedua asimtot. Slider viewport dalam grafik tetap mengubah tampilan saja. Tabel pembelajaran statis C43 tetap memakai fungsi awal dan kini secara eksplisit dibedakan dari tabel interaktif.

## Bukti CI
- C43 run 51312062560: completed/success.
- C44 run 51312494931: queued pada pemeriksaan C47.
- C45 run 51312933836: queued pada pemeriksaan C47.
- C46 run 51313337153: queued pada pemeriksaan C47.
- C47 menambahkan **10 tes Chromium** (parameter, larangan a=0, domain/range, tabel, reset, isolasi materi, reflow). Workflow baru belum diverifikasi PASS.

## Batas
Rentang slider hanya demonstrasi, bukan cakupan seluruh parameter real. Grafik adalah sampling numerik dan tidak membuktikan limit formal. Tidak mendukung fungsi rasional umum atau diskontinuitas removable. Tidak ada scoring, akun, persistensi, API eksternal, publikasi, merge, freeze, perubahan main, review akademik independen, NVDA manual, maupun pilot siswa. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
