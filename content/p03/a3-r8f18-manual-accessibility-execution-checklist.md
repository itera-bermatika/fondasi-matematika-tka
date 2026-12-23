# P03-A3-R8F18 — Lembar pelaksanaan audit aksesibilitas manual

**Status: BELUM DIUJI.** Ini instrumen untuk penguji manusia, bukan laporan kelulusan. Materi percontohan masih **DO_NOT_FREEZE / NO_GO**.

## Persiapan

- [ ] Catat tanggal, kode penguji, perangkat, sistem operasi, browser dan versi, teknologi bantu dan versinya. Hindari identitas siswa.
- [ ] Buka pratinjau lokal `content/p03/a3-r8f5-visual-test-harness.html` melalui server HTTP lokal agar aset SVG termuat.
- [ ] Pastikan ada empat panel: SD pecahan senilai, SD contoh C1, SD latihan L2, SMP operasi setara.
- [ ] Gunakan lembar temuan di bawah; isi **PASS / FAIL / BLOCKED / NOT_TESTED** beserta bukti. Jangan mengisi PASS hanya berdasarkan CI.

## A. Pembesaran asli browser

| ID | Pemeriksaan manual | Hasil | Bukti/catatan |
|---|---|---|---|
| Z01 | Desktop 1280px, zoom browser 100%: keempat alternatif HTML terbaca | NOT_TESTED | |
| Z02 | Desktop 1280px, zoom browser 200%: teks, rumus dan urutan langkah terbaca tanpa kehilangan informasi | NOT_TESTED | |
| Z03 | Desktop 1280px, zoom browser 400%: teks dan grid 12 petak terbaca; tidak perlu menggulir seluruh halaman ke samping | NOT_TESTED | |
| Z04 | Ponsel 360px, zoom/ukuran teks sistem setara 200%: alternatif HTML dapat dibaca | NOT_TESTED | |
| Z05 | Ponsel 360px: SVG dapat digeser di dalam panel, tanpa menyembunyikan instruksi alternatif HTML | NOT_TESTED | |
| Z06 | Latihan L2: 9 petak bertanda dan 3 kosong, jawaban akhir tidak ditampilkan | NOT_TESTED | |

## B. Keyboard saja

| ID | Pemeriksaan manual | Hasil | Bukti/catatan |
|---|---|---|---|
| K01 | Delapan posisi fokus berurutan: area SVG 1, tautan 1, ... area SVG 4, tautan 4 | NOT_TESTED | |
| K02 | Shift+Tab mengembalikan fokus tanpa terjebak | NOT_TESTED | |
| K03 | ArrowRight dan ArrowLeft dapat menggeser keempat gambar saat diperlukan | NOT_TESTED | |
| K04 | Fokus terlihat jelas dan tidak tertutup konten | NOT_TESTED | |
| K05 | Tautan membuka aset yang sesuai dan dapat dikembalikan dengan keyboard | NOT_TESTED | |

## C. Pembaca layar (NVDA + Chrome/Firefox atau VoiceOver + Safari)

| ID | Pemeriksaan manual | Hasil | Bukti/catatan |
|---|---|---|---|
| S01 | Heading dan empat judul panel dibacakan dalam urutan logis | NOT_TESTED | |
| S02 | Persamaan 6/8 = 3/4 dan 2/5 = 4/10 dipahami secara benar saat dibacakan | NOT_TESTED | |
| S03 | Instruksi dan representasi 12 petak pada latihan L2 dipahami tanpa bocoran jawaban | NOT_TESTED | |
| S04 | Langkah 2x + 6 = 14, 2x = 8, x = 4 dibacakan berurutan dan tidak ambigu | NOT_TESTED | |
| S05 | Area gulir dan tautan gambar dikenali, tanpa pengulangan deskripsi yang mengganggu | NOT_TESTED | |

## D. Catatan temuan

Gunakan satu baris per masalah, tanpa identitas peserta.

| ID temuan | ID tes | Keparahan (blocking/major/minor) | Cara reproduksi | Dampak belajar | Tindakan | Status |
|---|---|---|---|---|---|---|
| — | — | — | — | — | — | OPEN |

**Gate aksesibilitas manual:** hanya PASS jika seluruh pemeriksaan wajib telah dilakukan, tidak ada isu blocking/major yang belum diselesaikan, dan bukti serta penguji dicatat. Bila pengujian belum dijalankan, status tetap **NOT_TESTED**.

## E. Persiapan uji formatif SD dan SMP

- [ ] Fasilitator ditunjuk dan memahami protokol `a3-r8f3-student-readability-and-accessibility-test-protocol.json`.
- [ ] Persetujuan orang tua/wali dan persetujuan/assent peserta diperoleh sesuai kebijakan institusi.
- [ ] Peserta dipilih secara sukarela; target formatif sedikitnya tiga per jenjang, bukan sampel statistik.
- [ ] Sediakan tugas SD-T1–SD-T3 dan SMP-T1–SMP-T3, serta materi tanpa jawaban yang terlihat.
- [ ] Catatan pengamatan disimpan pada media privat yang disetujui, bukan GitHub publik.
- [ ] Jangan unggah rekaman, formulir persetujuan, atau jawaban individual ke repositori.
- [ ] Setelah sesi, catat agregat anonim, temuan, revisi, pengujian ulang dan peninjauan akademik independen.

**Status awal:** fasilitator BELUM DITUNJUK; peserta 0; sesi 0; pembaca layar NOT_TESTED; pembesaran asli NOT_TESTED; signoff akademik PENDING.
