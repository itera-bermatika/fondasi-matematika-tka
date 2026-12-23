# P03-C10 — Paket Review Akademik Independen: Fungsi Kuadrat SMA

**Status: READY_FOR_REVIEWER_ASSIGNMENT / NOT_REVIEWED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## 1. Bahan yang perlu ditinjau
1. Unit draf `content/p03/c01-sma-fungsi-kuadrat-draf-unit-pembelajaran.md` (tujuan, eksplorasi, L01–L05, T01, rubrik).
2. Audit sumber dan batas klaim `content/p03/c02-sma-official-matrix-verification-and-quadratic-content-audit.md`.
3. Audit matematis internal `content/p03/c03-sma-quadratic-content-revision-and-internal-check.md`.
4. Visualisasi dan Guided Learning `content/p03/c04-sma-quadratic-interactive-lab.html`.
5. Catatan koreksi domain diskret `content/p03/c08-sma-guided-learning-pedagogical-audit-and-validation.md`.
6. Audit aksesibilitas `content/p03/c09-sma-accessibility-interaction-audit.md`.

## 2. Instrumen review akademik (belum diisi reviewer)
| ID | Aspek | Pertanyaan reviewer | Bukti/hasil | Keputusan |
|---|---|---|---|---|
| AR-01 | Kesesuaian matriks TKA SMA Wajib | Apakah klaim cakupan terbatas pada elemen Aljabar → Fungsi, domain/kodomain/range dan representasi fungsi kuadrat? | PENDING | NOT_REVIEWED |
| AR-02 | Kebenaran matematika | Apakah rumus sumbu simetri, puncak, range, ekstrem domain real/diskret, dan titik potong benar untuk kasus tepi? | PENDING | NOT_REVIEWED |
| AR-03 | Representasi | Apakah tabel, kurva kontinu dan lima titik diskret dibedakan secara konsisten? | PENDING | NOT_REVIEWED |
| AR-04 | Urutan Guided Learning | Apakah urutan a → b → domain/range membantu membangun konsep, tanpa mengandalkan jawaban langsung? | PENDING | NOT_REVIEWED |
| AR-05 | Kualitas petunjuk | Apakah setiap hint memberi scaffolding yang memadai tanpa membocorkan hasil akhir? | PENDING | NOT_REVIEWED |
| AR-06 | Kualitas butir | Apakah L01, L02, L04, L05 sesuai cakupan dan level kognitif? | PENDING | NOT_REVIEWED |
| AR-07 | Pengayaan | Apakah L03 dan T01 tepat diberi label pengayaan, atau perlu diubah/dikeluarkan? | PENDING | NOT_REVIEWED |
| AR-08 | Rubrik | Apakah empat kriteria skor 0–2 cocok untuk tiap butir; adakah kriteria yang tidak relevan? | PENDING | NOT_REVIEWED |
| AR-09 | Aksesibilitas matematis | Apakah grafik punya padanan naratif/tabel yang setara dan interaksi bisa diikuti tanpa melihat warna? | PENDING | NOT_REVIEWED |
| AR-10 | Kesiapan pilot | Apakah ada risiko miskonsepsi atau instruksi yang perlu diperbaiki sebelum siswa mencoba? | PENDING | NOT_REVIEWED |

## 3. Contoh uji konseptual untuk reviewer
- `x²−4x+3`, domain real: puncak `(2,−1)`, range `[−1,∞)`.
- Rumus sama, domain `{0,1,2,3,4}`: range `{−1,0,3}`; kodomain pada visualisasi adalah `ℝ`, sedangkan pada kegiatan unit terbatas kodomain `{−1,0,1,2,3,4}`. Keduanya **definisi pemetaan berbeda**, bukan kontradiksi.
- `x²−5x+3`, domain lima bilangan: ekstrem diskret minimum `−3`, maksimum `3`; ordinat puncak real `−3.25`.
- `x²+1` tidak memotong sumbu-x; gunakan sebagai contoh tandingan L02.
- `x²` dengan domain `{−2,−1,0,1,2}` mempunyai range `{0,1,4}`.

## 4. Tata cara dan gerbang keputusan
Reviewer independen perlu mencatat identitas/peran, tanggal, temuan per ID, tingkat keparahan, rekomendasi revisi, dan keputusan. **Belum ada reviewer ditunjuk atau hasil penilaian.** Keputusan `PASS` tidak boleh diisi oleh penulis berdasarkan audit sendiri.

Kriteria pengajuan pilot: seluruh temuan matematika kritis ditutup dan diverifikasi; cakupan dan rubrik disetujui reviewer; audit aksesibilitas manual diselesaikan; protokol serta otorisasi pilot disetujui secara eksplisit. Belum satu pun diartikan otomatis selesai oleh CI.

PR #8 tetap draft. Tidak mengubah main, pilot SD/SMP, bukti siswa, maupun status freeze.
