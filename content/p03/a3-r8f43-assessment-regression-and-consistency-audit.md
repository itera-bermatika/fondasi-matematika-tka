# P03-A3-R8F43 — Assessment Regression & Content Consistency Audit

**Status: REGRESSION_TESTS_COMMITTED / CI_PENDING / INDEPENDENT_REVIEW_PENDING / DO_NOT_FREEZE / NO_GO**

## Ruang lingkup
Menguji konsistensi pengayaan opsional R8F42 di naskah `a3-r8f27-student-pilot-lessons.md` dan HTML `a3-r8f28-student-learning-preview.html`, serta kompatibilitas rubrik dan ekspor. Ini adalah **pengujian kontrak sumber**, bukan penilaian kualitas pedagogis oleh ahli.

## Pengujian yang ditambahkan
- `tests/p03/test_r8f43_assessment_consistency.py`: enam pemeriksaan `unittest`.
  1. SD: keseluruhan berbeda ukuran, luas diarsir dan pecahan dari keseluruhan tercantum pada kedua sumber.
  2. SMP: persamaan dua ruas `2(x+3)=x+11`, operasi mengurangi `x` pada kedua ruas dan verifikasi tercantum pada kedua sumber.
  3. Status pengayaan tetap opsional dan belum diskor; rubrik L1/T1 tetap terpisah.
  4. Rubrik SMP-L1 tidak memberikan poin untuk menyalin persamaan yang sudah diberikan.
  5. Lima textarea dan nama unduhan `catatan-belajar-r8f28.txt` tetap sama.
  6. Halaman tetap berstatus DRAF / NO_GO, tanpa kunci jawaban siswa dan tanpa pemeriksaan jawaban otomatis.
- Workflow `.github/workflows/p03-r8f43-assessment-consistency.yml` menjalankan tes pada push dan PR yang menyentuh sumber terkait.

## Bukti CI sebelumnya
Pada HEAD R8F42 `9a74ab481baa5448c4cfddb73e99c76c463daea5`, ketika diperiksa: workflow push R8F34 telah PASS, tetapi beberapa workflow push dan PR masih berjalan/antre. **Tidak boleh** menyimpulkan semua PASS dari snapshot tersebut.

Pada commit workflow R8F43 `f2af229556c8fc76de61117218a792d2ca990b86`, run `51284541648` untuk R8F43 terdeteksi **queued** saat diperiksa. Pengujian baru belum dinyatakan lulus sampai log menyatakan PASS.

## Keterbatasan dan keputusan
- Pengayaan SD membedakan nilai pecahan dan luas absolut; pengayaan SMP menuntut distributivitas serta variabel di kedua ruas. Keduanya **belum dinilai oleh reviewer** dan belum menjadi asesmen wajib.
- Tidak ada skor akademik, signoff, uji siswa, atau NVDA yang dibuat.
- Reviewer akan ditentukan koordinator sendiri di kemudian hari; tidak ada penugasan atau undangan.
- PR #8 tetap draft; tidak merge `main`.
- **DO_NOT_FREEZE / NO_GO**.
