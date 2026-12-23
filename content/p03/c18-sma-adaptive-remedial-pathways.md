# P03-C18 — Validasi Diagnosis Bertingkat dan Jalur Remedial Adaptif SMA

**Status: IMPLEMENTED / C18_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline yang terverifikasi
Workflow `P03 C05 quadratic functional validation` run **51296236615** pada commit `50ce46d4f3a6604d67005297e74e39955488da66`: **SUCCESS**, **6/6 statis** dan **20/20 Chromium**, total **26/26 PASS**. Bukti ini untuk C17, bukan perubahan C18.

## Implementasi
`c04-sma-quadratic-interactive-lab.html` menggunakan `diagnoseReasoning` dari C17 dan fungsi baru `remedialPrompt(step,kind,level)` untuk memilih petunjuk berdasarkan empat diagnosis sementara:
- `INCOMPLETE`: tahap 1 meminta parameter dan pengamatan; tahap 2 tabel pengamatan sebelum/sesudah.
- `CLARIFICATION`: tahap 1 meminta dugaan yang tidak ambigu; tahap 2 memisahkan dugaan, contoh, dan bukti.
- `POSSIBLE_MISCONCEPTION`: tahap 1 meminta contoh penyangkal; tahap 2 memberi eksperimen khusus tanda a atau range–kodomain, tanpa jawaban final.
- `UNVERIFIED`: tahap 1 meminta bukti; tahap 2 meminta contoh pembanding, khusus koefisien b menggunakan rumus sumbu simetri.

Perubahan jawaban mengatur ulang tahap bantuan; data tetap lokal dalam memori halaman. Diagnosis bersifat **heuristik, bukan skor atau validasi kebenaran**.

## Pengujian
Tiga tes browser baru memeriksa jalur remedial `INCOMPLETE/CLARIFICATION`, `POSSIBLE_MISCONCEPTION` pada range–kodomain, dan `UNVERIFIED` pada koefisien b. Ekspektasi uji C17 diselaraskan dengan petunjuk tahap 2 yang kini lebih spesifik. Total suite ditargetkan **29 tes** (6 statis + 23 browser); jangan klaim PASS sebelum CI selesai.

## Batas
Kata kunci tidak cukup untuk menentukan miskonsepsi sebenarnya. Eksperimen yang disarankan perlu dievaluasi manusia sebelum digunakan oleh siswa. Review akademik independen ditunda, tidak dihapus. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau pilot siswa.
