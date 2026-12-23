# P03-A3-R8F38 — Paket penugasan reviewer akademik independen

**Status: READY_TO_ASSIGN / NOT_SENT / REVIEWERS_UNASSIGNED / DO_NOT_FREEZE / NO_GO**

## Identitas paket
- Repositori: `itera-bermatika/fondasi-matematika-tka`
- PR: https://github.com/itera-bermatika/fondasi-matematika-tka/pull/8 (draft)
- Cabang: `feature/p03-a2c-academic-traceability`
- **Baseline konten untuk penilaian:** `6f590715afd9a3102329dc96fdc2998a8bb83705` (HEAD R8F44; 9/9 push dan 14/14 PR workflow PASS menurut verifikasi R8F45).
- Dokumen koordinasi hingga R8F51 ditambahkan setelah baseline. Bila reviewer menggunakan versi HEAD terkini, koordinator **wajib** mencatat SHA baru dan memeriksa kembali CI.
- Dokumen sumber: R8F25 (pemetaan), R8F27 (naskah dan rubrik), R8F28 (HTML), R8F32 (audit), R8F33 (remediasi), R8F34/R8F37 (CI), R8F35 (formulir penilaian).

## Dua paket penugasan terpisah
| Paket | Reviewer yang dibutuhkan | Unit | Fokus telaah | Penugasan |
|---|---|---|---|---|
| AR-SD-01 | Ahli pendidikan matematika SD / asesmen jenjang SD yang independen dari penyusun | Pecahan senilai | Kesamaan keseluruhan dan luas petak, keterpahaman bahasa, operasi faktor sama, empat bukti rubrik SD | BELUM_DITUNJUK |
| AR-SMP-01 | Ahli pendidikan matematika SMP / aljabar sekolah yang independen dari penyusun | Persamaan linear satu variabel | Operasi kedua ruas, diagnosis kesalahan, pemodelan, kualitas asesmen dan rubrik | BELUM_DITUNJUK |

## Teks penugasan siap disalin (belum dikirim)
**Subjek:** Permohonan telaah akademik independen — Fondasi Matematika TKA — [SD/SMP]

Yth. Bapak/Ibu [nama reviewer],

Kami memohon kesediaan Bapak/Ibu melakukan telaah independen terhadap draf unit **[SD Pecahan Senilai / SMP Persamaan Linear Satu Variabel]** dalam proyek Fondasi Matematika TKA.

Bahan telaah tersedia pada PR #8 (tautan di atas). Mohon menggunakan baseline konten `6f590715afd9a3102329dc96fdc2998a8bb83705` dan mengisi instrumen `content/p03/a3-r8f35-independent-academic-review-form.md`. Penilaian mencakup enam dimensi (0–2), bukti tiap skor, kesesuaian cakupan TKA, temuan yang memerlukan perbaikan, serta keputusan tertulis.

Mohon konfirmasi kesediaan dan perkiraan waktu penyelesaian. Penugasan ini belum merupakan persetujuan akademik atau izin rilis.

Hormat kami,
[koordinator proyek]

## Prosedur pengendalian
1. Koordinator menetapkan reviewer nyata dan memeriksa independensi serta kompetensi jenjangnya.
2. Catat tanggal undangan, kesediaan, tenggat yang disepakati, dan baseline commit dalam register `a3-r8f38-review-tracking.csv`.
3. Reviewer mengisi formulir R8F35 secara terpisah untuk setiap unit; skor **tidak boleh** diisi oleh penyusun atau otomatis.
4. Koordinator mencatat setiap temuan dalam register dengan ID, tingkat prioritas, rujukan bukti, penanggung jawab, commit perbaikan, dan hasil verifikasi ulang.
5. Jika temuan mayor ada, status **REVISE**; review ulang harus merujuk versi commit terbaru.
6. Hanya reviewer yang dapat memberi keputusan dan signoff akademik; koordinator tidak boleh menyimpulkan lulus dari status CI.

## Kriteria penerimaan administrasi
- Identitas reviewer, bidang kompetensi, independensi dan persetujuan berpartisipasi tercatat.
- Formulir R8F35 memuat enam skor, bukti, temuan, tanggal dan commit.
- Skor ketepatan konsep dan kesesuaian kompetensi masing-masing 2/2 per unit untuk kelayakan akademik.
- Semua temuan mayor ditutup dengan bukti perbaikan dan verifikasi reviewer.
- Uji siswa dan aksesibilitas manual tetap gate terpisah; NVDA belum dijadwalkan ulang.

**Pembaruan R8F51:** SHA pada teks undangan dan register R8F38 disinkronkan dengan baseline konten R8F45; ini bukan bukti review, dan harus diperiksa ulang jika materi berubah.\n\n**Keputusan saat paket disusun:** kedua unit **UNREVIEWED**, reviewer **BELUM_DITUNJUK**, tidak ada undangan yang dikirim, tidak ada signoff, **DO_NOT_FREEZE / NO_GO**.
