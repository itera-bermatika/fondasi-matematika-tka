# P03-C59 — Matriks Keterlacakan dan Bukti Validasi C43–C58

**Status: PARTIAL_CI_EVIDENCE / OPEN_FAILURE_RETEST / DO_NOT_FREEZE / NO_GO**

## Matriks keterlacakan
| Milestone | Artefak utama | Bukti implementasi | Bukti eksekusi (pada SHA 14854f013aa5 sebelum perbaikan C59) | Status |
|---|---|---|---|---|
| C43 | `assets/c43-multi-model-validator.js`, `test_c43_multi_model_dispatch.cjs` | Ada; dispatch 3 model | C43 PR run 51447515888 queued | Belum diverifikasi |
| C44 | Three-model preview, browser test C44 | Ada | PR run 51447516055 success | CI PASS untuk SHA tersebut |
| C45 | Rational guided steps, browser test C45 | Ada | PR run 51447516410 in_progress saat inspeksi | Menunggu |
| C46 | Rational graph, browser test C46 | Ada | PR run 51447515905 success | CI PASS untuk SHA tersebut |
| C47 | Rational parameters, browser test C47 | Ada | 10/10 test C47 PASS di log C51 push; PR C47 run 51447515879 in_progress | Parsial PASS |
| C48 | Rational inquiry | Ada; bug hint kosong diperbaiki di C56 | Sebagian interaksi diuji C51 | Parsial |
| C49 | Rational consistency, Node test C49 | Ada | Sebagian interaksi diuji C51 | Parsial |
| C50 | Consolidated structural gate | Ada | PR run 51447516028 queued | Menunggu |
| C51 | Browser integration suite (11 tests) | Ada | C51 push run 51447502696 FAILURE: 10 PASS, 1 FAIL | Perlu retest |
| C52 | CI verification/triage document | Ada | Observasi status queued historis | Dokumentasi |
| C53 | CI rerun and triage document | Ada | Observasi status queued historis | Dokumentasi |
| C54 | Runner diagnosis document | Ada | Observasi status queued historis | Dokumentasi |
| C55 | Read-only diagnosis script and document | Ada | Skrip belum dieksekusi operator | Menunggu |
| C56 | C48 hint bug fix and review | Ada | C51 test_hint_requires_observation PASS di run C51 push | Bukti parsial |
| C57 | `test_c57_rational_regression.py` (7 tests) | Ada; dimasukkan CI | Tidak dieksekusi di run C51 karena tahap C51 gagal lebih dulu | Menunggu |
| C58 | `test_c58_cross_model_isolation.py` (5 tests), shared hint fix | Ada; dimasukkan CI | Tidak dieksekusi di run C51 karena tahap C51 gagal lebih dulu | Menunggu |

## Temuan baru yang mengubah status antrean historis
Pada pemeriksaan C59, GitHub Actions **sudah mulai berjalan**. C51 push run [51447502696](https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51447502696) selesai dengan `failure`. Log menyatakan:
- C47: 10 test PASS.
- C51: 10 test PASS, 1 test FAIL.
- Failure spesifik: `test_switch_clears_prior_answer_and_feedback` mengharapkan kata `penyebut` di `#rationalInquiryPrompt` untuk parameter h, sedangkan teks prompt yang benar adalah `Pertahankan a dan k. Ubah h. Bagaimana letak garis yang tidak boleh dilalui domain dan posisi grafik?`.
- Ini **mismatch ekspektasi tes terhadap redaksi**, bukan bukti kegagalan perpindahan state: assertion reset jawaban dan feedback sebelumnya berhasil.
- C59 mengubah ekspektasi menjadi `Ubah h`, sesuai prompt yang benar. Perlu CI rerun untuk membuktikan perbaikan.
- Workflow C51 menjalankan C47 → C51 → C57 → C58 secara berurutan dengan shell fail-fast; karena C51 gagal, C57 dan C58 tidak berjalan pada run ini.

## Aturan pembacaan status
- **Implemented**: kode/tes tersedia, bukan PASS.
- **Static reviewed**: struktur diperiksa, bukan PASS runtime.
- **CI PASS**: hanya untuk run dan SHA tertentu, bukan seluruh proyek.
- **Pending**: belum ada hasil eksekusi.
- **FAIL**: ada kegagalan dengan log yang bisa ditindaklanjuti.
- **Release**: tetap NO_GO sampai seluruh gate, audit akademik dan aksesibilitas manual terpenuhi.

## Tindak lanjut
1. Pantau CI pada commit setelah C59; verifikasi C51, C57, C58 benar-benar dieksekusi dan hasilnya.
2. Bila C57/C58 gagal, gunakan log untuk perbaikan spesifik.
3. Konsolidasikan hasil C43–C50 terbaru dan cocokkan dengan SHA yang dinilai.
4. Lakukan review akademik independen, NVDA, keyboard, zoom, dan uji perangkat sebelum freeze.

**Keputusan: DO_NOT_FREEZE / NO_GO. PR #8 tetap draft, main tidak berubah.**
