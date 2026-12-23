# P03-C43 — Validasi Prototipe Rasional dan Kontrak Multi-Jenis Fungsi

**Status: IMPLEMENTED_ISOLATED / C41_PARTIAL / C42_CI_PENDING / C43_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Bukti CI yang diamati
- C41 run **51311194337**: `browser-regression` job **158510499336** telah **completed/success**, tetapi `math-smoke` job **158510500304** masih **queued**. Gate gabungan 72 tes **belum PASS**.
- C42 run **51311745258**, job **158512432919**, masih **queued**. Sepuluh tes rasional belum terkonfirmasi PASS.
- C43 workflow baru membutuhkan hasil final tersendiri; jangan mengklaim lulus sebelum lognya tersedia.

## Implementasi
1. `assets/c43-multi-model-validator.js`: facade **opt-in** `FondasiMultiModelValidator.validate(unit)` dengan dispatch eksplisit berdasarkan `unit.model.kind`. Model linear dan kuadrat tetap dialihkan ke validator C36; `shifted-reciprocal` ke oracle C42 setelah kontrak pembelajaran dan presentasi diperiksa. Model tidak dikenal ditolak; tidak ada fallback yang melewati validasi.
2. `assets/c43-rational-prototype-config.js`: konfigurasi pembelajaran draft dengan empat tahap, pertanyaan terbimbing, petunjuk, domain diskret, kodomain real, range dan tabel. Untuk \(f(x)=2/(x-1)+3\), tabel \((-1,2),(0,1),(2,5),(3,4)\) dan range \(\{1,2,4,5\}\) benar. Untuk domain real selain 1, range real selain 3.
3. `tests/p03/test_c43_multi_model_dispatch.cjs`: **10 tes** cross-model untuk linear, kuadrat, rasional, kegagalan model/range/domain/tabel/kontrak, serta pembatasan API.
4. `.github/workflows/p03-c43-multi-model-contract.yml`: menjalankan 10 tes C42 dan 10 tes C43 (target 20 eksekusi Node).

## Isolasi dan risiko
Template utama C30 dan validator C36 **tidak diubah**. Prototipe rasional tidak terdaftar pada UI pembelajaran siswa; belum ada bukti browser untuk integrasi rasional. Dispatcher bukan bukti bahwa fungsi rasional umum, diskontinuitas removable, atau domain interval telah didukung. Pembanding numerik bertoleransi bukan bukti simbolik eksak. Perlu uji lintas browser, audit akademik, aksesibilitas manual, dan keputusan eksplisit sebelum aktivasi.

PR #8 tetap draft; tidak ada merge, perubahan main, freeze, publikasi, atau izin pilot siswa. **DO_NOT_FREEZE / NO_GO**.
