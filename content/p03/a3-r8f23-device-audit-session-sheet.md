# P03-A3-R8F23 — Sesi audit aksesibilitas perangkat nyata

**Status: PENGUJIAN MANUAL SEBAGIAN DILAPORKAN — belum lengkap dan belum diverifikasi independen.** Pengujian otomatis R8F22 lulus, tetapi tidak dapat menggantikan observasi perangkat nyata.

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
| Z02 | Zoom browser 200% desktop | PASS | Laporan penguji: Penguji melaporkan teks dan gambar terbaca pada zoom browser 200%. |
| Z03 | Zoom browser 400% desktop | NOT_TESTED | |
| Z04 | Zoom/ukuran teks 200% pada perangkat 360px | NOT_TESTED | |
| Z05 | Geser empat gambar pada layar sempit | NOT_TESTED | |
| Z06 | L2: sembilan B, tiga K, tanpa jawaban | NOT_TESTED | |
| K01 | Urutan delapan fokus | PASS | Laporan penguji: Delapan posisi fokus sesuai urutan. |
| K02 | Shift+Tab kembali | PASS | Laporan penguji: Shift+Tab kembali ke region gambar SMP. |
| K03 | Pan kiri/kanan empat gambar | PASS | Laporan penguji: Keempat gambar dapat digeser kanan dan kiri pada zoom 200%. |
| K04 | Indikator fokus terlihat | PASS | Laporan penguji: Indikator fokus terlihat pada area gambar dan tautan. |
| K05 | Tautan SVG dapat dibuka dan kembali | PASS | Laporan penguji: Enter membuka SVG; Alt+panah kiri kembali; Tab berfungsi. |
| S01 | Heading diumumkan berurutan | PASS | Laporan penguji: NVDA membacakan keempat heading berurutan. |
| S02 | Pecahan diumumkan secara bermakna | FAIL | Laporan penguji: NVDA membacakan 'enam garis miring delapan sama dengan tiga garis miring empat'; makna pecahan kurang eksplisit; perbaikan perlu uji ulang. |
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

## Catatan perubahan setelah pengujian
- Uji dilakukan pada salinan lokal dari cabang fitur; versi tepat dan tanggal sesi belum dicatat, sehingga hasil bersifat laporan penguji, bukan verifikasi independen.
- Z03: teks terbaca pada zoom 400%, tetapi akses keseluruhan gambar belum dikonfirmasi; tetap NOT_TESTED.
- S02: perubahan `role="math"` dan `aria-label` pada ekspresi di harness dilakukan pada commit `9070d5697b742308718682f9c0f00b65ef7320cc`. **Belum diuji ulang dengan NVDA atau CI**; tidak mengubah FAIL menjadi PASS.
- Pengujian NVDA S03–S05 ditunda atas permintaan penguji.

## Penutupan sesi
- Jumlah sementara berdasarkan laporan penguji: PASS 7 / FAIL 1 / BLOCKED 0 / NOT_TESTED 8 (total 16).
- Masalah blocking/major belum selesai: ___.
- Bukti yang boleh dibagikan: catatan teknis dan tangkapan layar tanpa data pribadi.
- Kesimpulan penguji: **PENDING**, hingga hasil diisi dan diverifikasi.
- Pemeriksaan ulang setelah perbaikan: **PENDING**.

**Aturan keputusan:** tidak boleh menyatakan audit lulus bila masih ada pemeriksaan wajib NOT_TESTED, BLOCKED, atau masalah blocking/major yang belum ditangani. Jangan menyimpan identitas siswa, rekaman, atau persetujuan dalam repositori publik. **DO_NOT_FREEZE / NO_GO.**
