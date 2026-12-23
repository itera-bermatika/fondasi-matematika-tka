# P03-A3-R8F50 — Pilot Governance & Academic Review Readiness

**Status: GOVERNANCE_READY_FOR_COORDINATOR_DECISIONS / REVIEWERS_UNASSIGNED / ACADEMIC_UNREVIEWED / PILOT_NOT_STARTED / DO_NOT_FREEZE / NO_GO**

## 1. Keputusan dan bukti yang telah diverifikasi
- Repositori `itera-bermatika/fondasi-matematika-tka`, [PR #8](https://github.com/itera-bermatika/fondasi-matematika-tka/pull/8) tetap **draft**.
- Snapshot sebelum R8F50: `82e98981defbcbae92d6375e30987a81ad3f808b` (HEAD R8F49); CI **9/9 push success, 15/15 PR success** pada SHA tersebut.
- Baseline konten internal yang dipin di R8F45: `6f590715afd9a3102329dc96fdc2998a8bb83705`. Commit administrasi terbaru tidak otomatis mengubah baseline materi.
- R8F49 menutup persiapan teknis; penutupan teknis **bukan** persetujuan akademik.

## 2. Matriks kewenangan
| Keputusan/kegiatan | Penanggung jawab | Syarat bukti | Kondisi sekarang |
|---|---|---|---|
| Memilih reviewer SD/SMP | Koordinator | Keahlian, independensi, kesediaan | **Belum dipilih**; ditentukan sendiri oleh koordinator nanti |
| Menilai ketepatan konsep dan kesesuaian TKA | Reviewer independen masing-masing unit | R8F35 enam dimensi dan referensi spesifik | **UNREVIEWED** |
| Memutuskan layak secara akademik untuk pilot | Reviewer independen | Konsep 2/2, kesesuaian kompetensi 2/2, temuan mayor ditutup, signoff | **Belum** |
| Mengizinkan dan menjadwalkan uji siswa | Koordinator bersama pihak berwenang | Review akademik, izin/persetujuan, protokol R8F47, SHA | **Belum** |
| Melaksanakan observasi siswa | Fasilitator/penguji yang ditugaskan | Catatan anonim, sesi nyata, instrumen R8F47 | **Belum** |
| Memeriksa aksesibilitas manual | Penguji aksesibilitas | R8F18/R8F20/R8F23 dan bukti uji ulang | **Belum lengkap; NVDA ditunda** |
| Memutuskan freeze/rilis/merge | Pemilik proyek melalui persetujuan eksplisit | Semua gate terkait dan bukti terkini | **Dilarang saat ini** |

Koordinator tidak dapat menggantikan tanda tangan reviewer. CI tidak memberikan nilai akademik, hasil uji siswa, atau otorisasi rilis.

## 3. Urutan gate dan aturan keputusan
1. **G0 — Technical evidence:** CI dan kontrak register lolos pada SHA yang dinyatakan. **PASS pada snapshot R8F49**, bukan jaminan untuk perubahan berikutnya.
2. **G1 — Academic reviewer assignment:** dua reviewer independen menerima penugasan dan SHA materi yang ditelaah dicatat. **PENDING**.
3. **G2 — Academic signoff:** dua unit dinilai dengan R8F35; konsep dan alignment resmi masing-masing 2/2; tidak ada BLOCKER/MAJOR terbuka. **PENDING**.
4. **G3 — Student pilot authorization:** izin, fasilitator, perangkat, protokol dan pemisahan data sensitif dikonfirmasi. **PENDING**.
5. **G4 — Student evidence:** sesi sungguhan, catatan observasi dan tindak lanjut pada R8F47. **NOT_TESTED**.
6. **G5 — Manual accessibility:** bukti perangkat nyata, termasuk uji ulang isu S02 dan pemeriksaan yang tertunda. **PENDING/DEFERRED**.
7. **G6 — Release decision:** pemeriksaan menyeluruh dan persetujuan eksplisit sebelum freeze/merge/publikasi. **NO_GO**.

**Aturan:** gate berikutnya tidak otomatis terbuka karena gate sebelumnya PASS. Tidak ada nilai total otomatis yang dapat menggantikan bukti dan persetujuan manusia.

## 4. Paket kerja dan sumber otoritatif
- **Konten siswa:** `a3-r8f27-student-pilot-lessons.md`, `a3-r8f28-student-learning-preview.html` (SD pecahan senilai; SMP PLSV; pengayaan opsional tidak diskor).
- **Rubrik dan keterlacakan:** `a3-r8f27-pedagogical-review-and-release-gates.md`, `a3-r8f25-academic-traceability-and-pedagogical-audit.md`, `a3-r8f41-internal-academic-quality-assurance.md`.
- **Penugasan dan penilaian:** `a3-r8f35-independent-academic-review-form.md`, `a3-r8f38-review-tracking.csv`, `a3-r8f40-independent-review-execution-sop.md`, `a3-r8f40-review-execution-intake-checklist.md`.
- **Uji siswa:** `a3-r8f47-pilot-execution-and-evidence-management.md`, `a3-r8f47-pilot-evidence-register.csv`, validator dan workflow R8F48.
- **Aksesibilitas:** `a3-r8f23-device-audit-session-sheet.md`; hasil terdahulu 7 PASS, 1 FAIL, 8 NOT_TESTED dari 16 pemeriksaan; belum boleh diklaim lulus.
- **Bukti penutupan teknis:** `a3-r8f49-evidence-gate-ci-verification-and-pilot-preparation-closure.md`.

## 5. Catatan penting: baseline pada register reviewer
Register R8F38 masih memuat SHA lama `16d346ba6d5076582f96c8d0000e2c5cc1a5baf2` untuk kedua baris penugasan, sedangkan baseline konten internal R8F45 adalah `6f590715afd9a3102329dc96fdc2998a8bb83705`. **Jangan memakai SHA lama itu sebagai bukti review konten terbaru.** Sebelum undangan dikirim, koordinator harus menetapkan SHA materi yang benar-benar akan ditelaah, memperbarui register secara terkendali, dan mengonfirmasi CI pada SHA tersebut. Register belum diubah karena belum ada penugasan/undangan.

## 6. Tindakan berikutnya ketika koordinator siap
- Pilih reviewer SD dan SMP sendiri; verifikasi independensi dan kesediaan.
- Tentukan versi materi yang akan ditelaah; sinkronkan SHA pada formulir, undangan dan register.
- Terima review tertulis, triase temuan dan minta verifikasi ulang bila ada perbaikan.
- Setelah G2 selesai, baru putuskan apakah menyiapkan jadwal dan izin uji siswa.
- Uji NVDA tidak diminta sekarang; tetap dalam backlog sesuai keputusan sebelumnya.

## 7. Keputusan R8F50
Dokumentasi tata kelola dan urutan keputusan **siap digunakan**, tetapi belum ada reviewer yang ditunjuk, skor yang diberikan, siswa yang diuji, atau signoff. Tidak ada undangan, perubahan materi siswa, pembekuan baru, merge ke `main`, atau publikasi. **DO_NOT_FREEZE / NO_GO**.
