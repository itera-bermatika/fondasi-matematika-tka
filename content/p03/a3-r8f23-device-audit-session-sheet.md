# P03-A3-R8F23 — Sesi audit aksesibilitas perangkat nyata

**Status: MENUNGGU PENGUJI MANUSIA — belum ada sesi yang dilaksanakan.** Pengujian otomatis R8F22 lulus, tetapi tidak dapat menggantikan observasi perangkat nyata.

## Identitas sesi (tanpa informasi pribadi)
- Kode penguji: __________
- Tanggal dan zona waktu: __________
- Perangkat, OS, resolusi: __________
- Browser dan versi: __________
- Pembaca layar dan versi (jika tersedia): __________
- Commit/kode versi yang diuji: __________
- URL lokal: `http://localhost:8000/content/p03/a3-r8f5-visual-test-harness.html`

## Langkah awal
1. Checkout cabang `feature/p03-a2c-academic-traceability`, jalankan `py -m http.server 8000` (Windows) atau `python -m http.server 8000` dari akar repositori.
2. Buka URL di atas, pastikan empat panel dan SVG tampil.
3. Jalankan pemeriksaan sesuai `a3-r8f20-guided-manual-accessibility-test.md`.
4. Catat `PASS`, `FAIL`, `BLOCKED`, atau `NOT_TESTED` dan bukti; jangan menganggap PASS hanya dari CI.

| ID | Uji | Hasil | Bukti/temuan |
|---|---|---|---|
| Z01 | Zoom browser 100% desktop | NOT_TESTED | |
| Z02 | Zoom browser 200% desktop | NOT_TESTED | |
| Z03 | Zoom browser 400% desktop | NOT_TESTED | |
| Z04 | Zoom/ukuran teks 200% pada perangkat 360px | NOT_TESTED | |
| Z05 | Geser empat gambar pada layar sempit | NOT_TESTED | |
| Z06 | L2: sembilan B, tiga K, tanpa jawaban | NOT_TESTED | |
| K01 | Urutan delapan fokus | NOT_TESTED | |
| K02 | Shift+Tab kembali | NOT_TESTED | |
| K03 | Pan kiri/kanan empat gambar | NOT_TESTED | |
| K04 | Indikator fokus terlihat | NOT_TESTED | |
| K05 | Tautan SVG dapat dibuka dan kembali | NOT_TESTED | |
| S01 | Heading diumumkan berurutan | NOT_TESTED | |
| S02 | Pecahan diumumkan secara bermakna | NOT_TESTED | |
| S03 | Grid L2 dapat dipahami tanpa jawaban | NOT_TESTED | |
| S04 | Persamaan dan operasi diumumkan berurutan | NOT_TESTED | |
| S05 | Empat nama region berbeda dan tidak berulang berlebihan | NOT_TESTED | |

## Klasifikasi temuan
- **BLOCKING:** tugas tidak dapat diselesaikan dengan aksesibilitas yang diuji.
- **MAJOR:** informasi matematika salah/ambigu atau fungsi utama sangat sulit digunakan.
- **MINOR:** masalah tidak menghalangi pemahaman/tugas namun perlu perbaikan.

| Temuan | ID uji | Keparahan | Langkah reproduksi | Perbaikan yang diusulkan | Uji ulang |
|---|---|---|---|---|---|
| — | — | — | — | — | NOT_TESTED |

## Penutupan sesi
- Jumlah PASS: ___ / FAIL: ___ / BLOCKED: ___ / NOT_TESTED: ___ (total 16).
- Masalah blocking/major belum selesai: ___.
- Bukti yang boleh dibagikan: catatan teknis dan tangkapan layar tanpa data pribadi.
- Kesimpulan penguji: **PENDING**, hingga hasil diisi dan diverifikasi.
- Pemeriksaan ulang setelah perbaikan: **PENDING**.

**Aturan keputusan:** tidak boleh menyatakan audit lulus bila masih ada pemeriksaan wajib NOT_TESTED, BLOCKED, atau masalah blocking/major yang belum ditangani. Jangan menyimpan identitas siswa, rekaman, atau persetujuan dalam repositori publik. **DO_NOT_FREEZE / NO_GO.**
