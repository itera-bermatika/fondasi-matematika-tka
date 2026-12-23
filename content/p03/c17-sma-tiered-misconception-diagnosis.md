# P03-C17 — Diagnosis Miskonsepsi Bertingkat pada Guided Learning SMA

**Status: IMPLEMENTED / CI_PENDING / REVIEW_DEFERRED / DO_NOT_FREEZE / NO_GO**

## Dasar bukti dan koreksi C16
Workflow C16 pada commit `83127b9a686e4a2c77225a8a936632a83291abd7`, run **51295885021**, berakhir **FAILURE**: 6/6 uji statis lulus, 15/17 browser lulus, 2 browser gagal. Satu kegagalan disebabkan ekspektasi kapitalisasi `Ini` vs `ini` pada teks umpan balik; satu lagi disebabkan kata `mungkin` diperlakukan sebagai ketidakpastian meskipun pengujian menargetkan isolasi token koefisien b. C17 mengoreksi ekspektasi kapitalisasi dan mempersempit pemicu ketidakpastian eksplisit; tes perlu dijalankan ulang. **C16 tidak boleh diklaim PASS.**

## Implementasi C17
Prototipe `c04-sma-quadratic-interactive-lab.html` kini menampilkan diagnosis **sementara**, bukan label kemampuan atau penilaian otomatis:
- `INCOMPLETE`: jawaban kosong atau sangat singkat.
- `CLARIFICATION`: ada keraguan atau penyangkalan yang perlu dijelaskan.
- `POSSIBLE_MISCONCEPTION`: pola kesalahan eksplisit pada tanda a atau penyamaan range–kodomain.
- `UNVERIFIED`: penjelasan tersedia tetapi belum diperiksa kebenarannya.

Tombol **Periksa penalaran** menyediakan bantuan tahap 1 berupa pertanyaan pengarah. Pada permintaan kedua tanpa mengubah jawaban, bantuan tahap 2 memberikan contoh eksperimen parameter/tabel, **bukan jawaban akhir**. Pengeditan jawaban mengatur ulang tahap bantuan, dan diagnosis serta catatan hanya disimpan di memori halaman dan dipisahkan per langkah.

## Keterbatasan pedagogis
Kategori berasal dari pola teks sederhana, bukan analisis semantik atau bukti penguasaan konsep. Kalimat dengan negasi kompleks, kutipan miskonsepsi untuk dibantah, atau simbol alternatif dapat salah diklasifikasikan. Label `POSSIBLE_MISCONCEPTION` harus dibaca sebagai **indikasi**, bukan vonis. Tidak ada skor, keputusan benar/salah, persistensi, API AI, atau otorisasi pilot.

## Pengujian
Tiga tes browser baru mencakup transisi kategori dan bantuan 1→2, klarifikasi dan reset setelah edit, serta pemisahan state per langkah/reload. Ditambah perbaikan dua sumber kegagalan C16. Total suite: **26 pemeriksaan** (6 statis + 20 browser). Hasilnya **PENDING** sampai CI terbaru selesai.

Review independen tetap **ditunda sesuai keputusan pengguna**, bukan dihapus. PR #8 tetap draft, `main` dan baseline SD/SMP tidak diubah.
