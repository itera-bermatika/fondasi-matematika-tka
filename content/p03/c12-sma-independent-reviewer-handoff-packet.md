# P03-C12 — Paket Penugasan Reviewer Independen (Siap Diserahkan, Belum Ditugaskan)

**Status: REVIEWER_HANDOFF_PREPARED / REVIEWER_UNASSIGNED / ACADEMIC_REVIEW_NOT_STARTED / DO_NOT_FREEZE / NO_GO**

## 1. Tujuan penugasan
Meminta penilaian independen atas unit pembelajaran **Fungsi Kuadrat — Matematika Wajib SMA** dan prototipe Guided Learning sebelum keputusan pilot siswa. Dokumen ini adalah **template penugasan internal**, bukan surat keputusan atau bukti reviewer telah menerima tugas.

## 2. Ruang lingkup dan bahan
- Materi: `c01-sma-fungsi-kuadrat-draf-unit-pembelajaran.md`.
- Batas klaim matriks resmi: `c02-sma-official-matrix-verification-and-quadratic-content-audit.md`.
- Pemeriksaan internal: `c03-sma-quadratic-content-revision-and-internal-check.md` dan `c08-sma-guided-learning-pedagogical-audit-and-validation.md`.
- Prototipe interaktif: `c04-sma-quadratic-interactive-lab.html`.
- Aksesibilitas internal: `c09-sma-accessibility-interaction-audit.md`.
- Daftar aspek AR-01–AR-10 dan kasus uji: `c10-sma-independent-academic-review-packet.md`.
- Protokol: `c11-sma-independent-review-protocol.md`.
- Formulir pencatatan: `c11-sma-academic-review-register.csv`.

Semua path di atas relatif terhadap folder `content/p03/` pada branch `feature/p03-a2c-academic-traceability`.

## 3. Formulir penugasan (belum diisi)
| Field | Nilai |
|---|---|
| Reviewer | **BELUM DITUNJUK** |
| Keahlian/peran | **BELUM DIKONFIRMASI** |
| Unit pemberi penugasan | **BELUM DITETAPKAN** |
| Tanggal undangan | **BELUM DITETAPKAN** |
| Batas waktu | **BELUM DISEPAKATI** |
| Versi commit materi yang dinilai | **DIISI SAAT PENUGASAN** |
| Status penerimaan | **NOT_REQUESTED** |
| Status review | **NOT_STARTED** |

## 4. Instruksi untuk reviewer setelah penugasan sah
1. Periksa kecocokan topik dengan matriks TKA SMA Wajib; jangan memperluas klaim hanya dari kemiripan topik.
2. Verifikasi rumus dan kasus batas (domain real/diskret, kodomain/range, titik puncak, nilai ekstrem, titik potong).
3. Tinjau urutan Guided Learning, kualitas petunjuk, latihan inti L01/L02/L04/L05, pengayaan L03/T01, dan rubrik 0–2.
4. Catat tiap temuan AR-01–AR-10 pada register; sertakan referensi bukti, severity, rekomendasi dan keputusan sesuai protokol C11.
5. Kembalikan hasil review untuk perbaikan; keputusan final pilot **bukan** otomatis berasal dari penilaian reviewer saja.

## 5. Persyaratan pemisahan peran dan jejak audit
Reviewer tidak boleh dianggap independen hanya karena namanya tercantum. Penanggung jawab perlu memeriksa konflik kepentingan dan peran penulis/pengembang. Setiap hasil harus mengacu pada commit yang ditinjau; perubahan setelah itu memerlukan peninjauan ulang bagian terdampak. Jangan mengubah status menjadi `PASS` tanpa bukti dan verifikasi independen.

## 6. Kondisi keputusan
CI yang lulus membuktikan hasil tes otomatis pada commit tertentu, **bukan** validasi akademik, kelulusan aksesibilitas manual, atau otorisasi pilot. PR #8 tetap draft; tidak merge `main`, freeze, publikasi, atau memodifikasi pilot SD/SMP.
