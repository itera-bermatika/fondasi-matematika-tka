# P03-C13 — Prosedur Penyerahan Paket dan Penerimaan Review Akademik Independen SMA

**Status: HANDOFF_MECHANISM_READY / REVIEWER_UNASSIGNED / NOT_REQUESTED / DO_NOT_FREEZE / NO_GO**

## Mekanisme operasional
1. **Penetapan reviewer (manual, belum dilakukan):** penanggung jawab memilih reviewer, memeriksa kompetensi dan konflik kepentingan, lalu mencatat hasil `independence_check=CLEARED`. Tidak ada undangan otomatis.
2. **Undangan:** isi `reviewer_id`, `invitation_date`, `acceptance_status=INVITED` pada `c13-sma-reviewer-handoff-tracker.csv`. Lampirkan paket C12 dan protokol C11; jangan menganggap undangan sebagai penerimaan.
3. **Penerimaan:** setelah reviewer menyatakan setuju, catat `acceptance_status=ACCEPTED`, `acceptance_date`, `review_commit_sha` (40 karakter SHA) dan tenggat yang disepakati. Jika menolak, catat `DECLINED` dan lakukan penugasan ulang melalui keputusan penanggung jawab.
4. **Pelaksanaan:** reviewer memeriksa AR-01–AR-10 pada `c11-sma-academic-review-register.csv` berdasarkan commit yang dibekukan **untuk tujuan pembandingan review saja**, bukan freeze produk.
5. **Penyerahan:** setelah bukti tersedia, isi `submission_date`, `submission_reference`, `review_status=SUBMITTED`. Arsipkan hasil yang dapat ditelusuri, bukan hanya status.
6. **Triase temuan:** klasifikasikan temuan, tetapkan penanggung jawab perbaikan, rujuk commit perbaikan dan verifikasi reviewer. `review_status=CLOSED` hanya sesudah `triage_status=COMPLETED`; ini tetap **bukan** otorisasi pilot.
7. **Keputusan lanjutan:** aksesibilitas manual, kualitas akademik, dan izin pilot diputuskan secara terpisah oleh pihak berwenang.

## Field dan status
`acceptance_status`: `NOT_REQUESTED`, `INVITED`, `ACCEPTED`, `DECLINED`.

`review_status`: `NOT_STARTED`, `IN_PROGRESS`, `SUBMITTED`, `CLOSED`.

`triage_status`: `NOT_STARTED`, `IN_PROGRESS`, `COMPLETED`.

Register C11 mencatat **isi review**; tracker C13 mencatat **proses penugasan dan serah terima**. Keduanya harus konsisten dan menyebut SHA bahan yang ditinjau.

## Pemeriksaan otomatis
`tests/p03/test_c13_reviewer_handoff.py` memeriksa status awal dan menolak penerimaan, penyerahan atau penutupan tanpa prasyarat yang diwajibkan. Workflow `p03-c13-reviewer-handoff.yml` menjalankan tes pada perubahan terkait. Ini tidak membuktikan independensi reviewer atau validitas temuan; verifikasi manusia tetap wajib.

## Status faktual saat pembuatan
Satu entri `SMA-FK-REVIEW-01` disiapkan dengan `NOT_REQUESTED / NOT_STARTED`. Reviewer, tanggal undangan, tanggal penerimaan, dan hasil review masih kosong. Tidak mengirim email/undangan, tidak mengubah PR #8 dari draft, main, materi pilot SD/SMP, atau baseline frozen.
