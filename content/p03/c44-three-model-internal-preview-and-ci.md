# P03-C44 — Integrasi Prototipe Rasional ke Pratinjau Multi-Materi

**Status: INTERNAL_PREVIEW_IMPLEMENTED / C44_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit CI aktual
- **C41** run 51311194337: dua job `browser-regression` (158510499336) dan `math-smoke` (158510500304) keduanya **completed/success**. Log menunjukkan **62 tes browser** (9+10+7+9+10+9+8) dan **10 tes Node**, semuanya lulus pada SHA workflow C41.
- **C42** run 51311745258, job 158512432919: **completed/success** untuk suite prototipe rasional pada SHA C42.
- **C43** run 51312062560: **queued** pada pemeriksaan terakhir.
- **C44** run 51312494931: **queued** pada pemeriksaan awal. Sembilan tes browser baru belum dinyatakan PASS.

## Implementasi terisolasi
Dibuat `content/p03/c44-three-model-internal-preview.html` sebagai salinan terpisah dari template C30, yang **tidak diubah**. Pratinjau ini menyediakan navigasi ke linear, kuadrat, dan rasional (`?unit=rational`). Memuat modul dispatcher C43 dan oracle rasional C42, lalu memvalidasi konfigurasi melalui `FondasiMultiModelValidator.validate` sebelum render. Konfigurasi tidak sah atau modul hilang menampilkan alert dan fokus keyboard.

Untuk \(f(x)=2/(x-1)+3\), tabel domain diskret \(\{-1,0,2,3\}\) menghasilkan \(\{2,1,5,4\}\); catatan menegaskan \(x=1\) tidak terdefinisi dan untuk domain real range mengecualikan 3. Konten tetap empat tahap: eksplorasi, guided learning, pemeriksaan kelengkapan formatif (bukan penskoran kebenaran), dan refleksi.

## Pengujian
`tests/p03/test_c44_three_model_preview.py` memuat 9 tes Chromium: pemuatan tiga model, tabel dan titik terlarang, petunjuk rasional, navigasi tanpa membawa isian, alert fokus pada topik tidak dikenal, modul hilang, konfigurasi tidak sah, reflow 320/375/768 px, dan tidak ada permintaan jaringan eksternal. Workflow `p03-c44-three-model-preview.yml` menjalankan suite ini; hasil akhir masih perlu diverifikasi.

## Batas dan keputusan
Pratinjau **hanya internal**, tidak dipublikasikan dan tidak didaftarkan pada template siswa C30. Belum mendukung semua fungsi rasional, diskontinuitas yang dapat dihilangkan, domain interval, grafik asimtot interaktif, atau bukti simbolik eksak. Tidak ada review akademik independen, uji NVDA manual, pilot siswa, freeze, merge, atau perubahan main. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
