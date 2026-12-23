# P03-A3-R8F20 — Panduan uji aksesibilitas terpandu

**Tujuan:** menjalankan 16 pemeriksaan manual R8F18 pada komputer/perangkat penguji. **Status awal: NOT_TESTED.** CI otomatis tidak menggantikan pengujian manusia.

## A. Menjalankan halaman pratinjau

1. Unduh/clone cabang `feature/p03-a2c-academic-traceability` dari repositori `itera-bermatika/fondasi-matematika-tka`.
2. Buka terminal pada direktori akar repositori.
3. Jalankan `python -m http.server 8000` (atau `py -m http.server 8000` pada Windows).
4. Buka `http://localhost:8000/content/p03/a3-r8f5-visual-test-harness.html` di browser. Jangan membuka berkas HTML langsung melalui `file://` bila aset tidak termuat.
5. Pastikan empat panel dan semua gambar tampil. Jika port 8000 sedang dipakai, pilih port lain dan sesuaikan alamat.

## B. Pembesaran asli browser (Z01–Z06)

1. Di desktop, atur lebar jendela kira-kira 1280px dan zoom browser 100% dengan `Ctrl+0` (Mac: `Cmd+0`). Catat Z01.
2. Gunakan menu Zoom browser atau `Ctrl++` sampai 200%; baca semua rumus dan grid 12 petak. Catat Z02.
3. Ulangi pada 400%; periksa apakah halaman utama memerlukan scroll horizontal dan apakah alternatif teks kehilangan informasi. Catat Z03.
4. Pada ponsel atau emulator perangkat yang memang mendukung pengaturan ukuran teks/zoom, uji lebar 360px dan pembesaran setara 200%. Catat Z04 dan bedakan dari CSS zoom otomatis.
5. Pada ponsel, geser tiap SVG di dalam panel, lalu periksa instruksi HTML tetap terbaca (Z05).
6. Pada L2, hitung sembilan petak bertanda dan tiga kosong; pastikan jawaban pecahan yang disederhanakan tidak ditampilkan (Z06).

## C. Keyboard saja (K01–K05)

1. Klik area di luar kontrol, lalu muat ulang halaman agar posisi fokus dimulai dari awal.
2. Tekan `Tab` delapan kali; urutannya: area gambar 1 → tautan gambar 1 → area gambar 2 → tautan 2 → area gambar 3 → tautan 3 → area gambar 4 → tautan 4. Catat K01.
3. Tekan `Shift+Tab` dari tautan keempat dan pastikan fokus kembali ke area gambar keempat. Catat K02.
4. Pada layar sempit, fokuskan tiap area gambar dan tekan `ArrowRight`, lalu `ArrowLeft`; pastikan gambar bergeser dan kembali. Catat K03.
5. Pastikan outline fokus terlihat dan tidak tertutup (K04). Buka tautan gambar dengan `Enter`, kembali dengan `Alt+Left` (atau tombol Back), dan pastikan navigasi tetap dapat dilanjutkan (K05).

## D. Pembaca layar (S01–S05)

**Windows:** jalankan NVDA lalu Chrome atau Firefox. **macOS:** aktifkan VoiceOver lalu Safari. Catat versi. Jangan menyimpulkan lulus hanya dari nama ARIA pada kode.

1. Navigasi menggunakan perintah heading pembaca layar; dengarkan urutan judul empat panel (S01).
2. Dengarkan cara pengucapan `6/8 = 3/4` dan `2/5 = 4/10`; minta penguji menyatakan makna yang dipahami (S02).
3. Dengarkan deskripsi tiga baris × empat petak L2; pastikan petak B dan K dipahami dan jawaban tidak dibocorkan (S03).
4. Dengarkan langkah `2x + 6 = 14`, `2x = 8`, `x = 4`; pastikan urutannya dan maknanya tidak ambigu (S04).
5. Fokuskan empat area gambar dan tautan; periksa nama area berbeda, instruksi penggeseran tersedia, dan tidak ada pengulangan deskripsi yang mengganggu (S05).

## E. Cara menyerahkan hasil

Untuk setiap Z01–Z06, K01–K05, S01–S05, isi `PASS`, `FAIL`, `BLOCKED`, atau `NOT_TESTED` beserta perangkat/browser, langkah reproduksi, dan catatan. Gunakan formulir `content/p03/a3-r8f18-manual-accessibility-execution-checklist.md` dan register `content/p03/a3-r8f19-manual-audit-evidence-record.json`. Simpan bukti tanpa identitas peserta. Jika pembaca layar tidak tersedia, biarkan S01–S05 sebagai `NOT_TESTED`, bukan `PASS`.

**Kriteria selesai:** seluruh pemeriksaan yang diwajibkan dilakukan, semua masalah blocking/major ditangani dan diuji ulang, lalu hasil ditinjau independen. Belum ada pengujian manusia yang dilakukan dalam R8F20; keputusan tetap **NO_GO / DO_NOT_FREEZE**.
