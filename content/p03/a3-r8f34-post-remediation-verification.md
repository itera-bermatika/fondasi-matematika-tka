# P03-A3-R8F34 — Post-remediation verification

**Status: PRIOR_HEAD_CI_PASS / NEW_REGRESSION_CI_QUEUED / INDEPENDENT_REVIEW_PENDING / DO_NOT_FREEZE / NO_GO.**

## A. Bukti pascaperbaikan R8F33
Pada commit `4e28f68bc78a145ccd124624d02189cfb5c381d7` (HEAD R8F33):
- Push: **8/8 workflow success**.
- Pull request: **12/12 workflow success**.
- R8F29: push run `51280409889`, job `158406421378`, log: **7 tests OK**.
- R8F30: push run `51280409636`, job `158406420438`, log: **5 passed in 2.30s**.
- R8F29 PR run `51280416966`: success.
- R8F30 PR run `51280416927`: success.

Bukti:
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51280409889
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51280409636

## B. Penguatan verifikasi R8F34
Ditambahkan `tests/p03/test_r8f34_post_remediation.py` (5 pengujian kontrak):
1. Empat kategori bukti penilaian SD tidak tumpang tindih.
2. Prompt SD meminta uraian jumlah bagian dengan kata-kata.
3. Soal diagnosis kesalahan SMP sinkron pada naskah, halaman, dan rubrik.
4. Pemetaan kode dan indikator ditegaskan internal serta sumber Pusmendik tercantum.
5. Lima textarea dan ekspor tetap tersedia.

Workflow: `.github/workflows/p03-r8f34-academic-remediation.yml`.

Pada commit `450f5a4b0140ccba0aa475ec00d2fd09a160bd38`, run baru R8F34 `51281084124` masih **queued** saat pemeriksaan; belum boleh dilabeli PASS. Pengujian R8F29/R8F30 sudah terbukti PASS pada HEAD R8F33, tetapi verifikasi pada HEAD setelah penambahan uji R8F34 perlu dikonfirmasi.

## C. Paket validasi akademik independen
**Berkas untuk reviewer:** R8F25 (cakupan resmi), R8F27 (naskah + rubrik), R8F28 (antarmuka), R8F32 (temuan), R8F33 (perbaikan), R8F34 (bukti CI).

**Protokol reviewer (masing-masing jenjang):**
1. Cocokkan setiap konsep, notasi, gambar, soal, dan rubrik dengan naskah.
2. Beri skor 0–2 pada enam dimensi R8F25; cantumkan bukti dan temuan untuk setiap skor.
3. Verifikasi kesesuaian kedalaman kompetensi dan proses kognitif terhadap cakupan TKA; jangan memperlakukan kode internal sebagai kode resmi.
4. Uji secara visual apakah empat batang SD mewakili keseluruhan yang sama dan apakah petak berluas sama.
5. Periksa validitas empat bukti skor SD dan soal diagnosis kesalahan SMP.
6. Catat nama reviewer, kompetensi, tanggal, versi commit, rekomendasi revisi, dan tanda persetujuan atau penolakan.
7. Kriteria minimal: ketepatan konsep 2/2 dan kesesuaian kompetensi resmi 2/2 per unit; seluruh isu mayor harus ditutup sebelum usulan freeze.

**Belum ada** penunjukan reviewer, skor independen, pengujian siswa, atau retest NVDA. Penundaan NVDA dihormati.

## D. Keputusan
Pemeriksaan otomatis R8F29 dan R8F30 pada R8F33 **PASS**; pengujian khusus R8F34 **PENDING** sampai workflow selesai. Gate akademik independen **BELUM LULUS**. PR #8 tetap draft, tanpa merge `main`. **DO_NOT_FREEZE / NO_GO**.
