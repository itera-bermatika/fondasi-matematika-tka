# P03-A3-R8F39 — Review Tracking & Readiness Gate

**Keputusan: TECHNICAL_CI_PASS / ADMIN_PACKET_READY / REVIEW_NOT_STARTED / DO_NOT_FREEZE / NO_GO**

## 1. Verifikasi CI pada baseline R8F38
- Repository: `itera-bermatika/fondasi-matematika-tka`
- PR #8 (draft), cabang `feature/p03-a2c-academic-traceability`
- SHA yang diverifikasi: `1eba7cf8f5997373d512c37891f07f03b8260e8a`
- Push: **9 dari 9** workflow completed/success.
- Pull request: **13 dari 13** workflow completed/success.
- R8F29: push `51282864361` PASS; PR `51282878498` PASS.
- R8F30: push `51282864270` PASS; PR `51282878196` PASS.
- R8F34: push `51282864327` PASS; PR `51282878206` PASS.

Bukti:
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51282864327
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51282864270
- https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51282864361

**Batas bukti:** CI ini berlaku pada SHA R8F38 tersebut. Perubahan dokumen R8F39 menghasilkan HEAD baru; status CI HEAD baru harus diperiksa terpisah. Keberhasilan CI tidak membuktikan validasi ahli, uji siswa, atau uji NVDA.

## 2. Pemeriksaan register R8F38
- Berkas `a3-r8f38-review-tracking.csv` memiliki **23 kolom**; header dan kedua baris penugasan konsisten (23 kolom).
- Dua baris penugasan: `AR-SD-01` dan `AR-SMP-01`.
- Kolom reviewer, keahlian, independensi, tanggal undangan/penerimaan, skor, temuan, dan signoff masih kosong.
- `workflow_status=NOT_ASSIGNED` pada keduanya; tidak boleh diubah menjadi `ACCEPTED` tanpa bukti penerimaan reviewer.
- Baseline tercatat `16d346ba6d5076582f96c8d0000e2c5cc1a5baf2` (konten R8F36); commit R8F38 `1eba7cf8f5997373d512c37891f07f03b8260e8a` adalah snapshot **paket administratif yang CI-nya telah diverifikasi**. Koordinator wajib menyatakan versi yang dipakai dalam setiap undangan.

## 3. Aturan perubahan status (tidak otomatis)
| Kondisi berbukti | Status yang diperbolehkan | Tidak boleh disimpulkan |
|---|---|---|
| Paket lengkap, reviewer belum ada | READY_TO_ASSIGN | Review sudah berjalan |
| Reviewer independen setuju, tanggal dan baseline tercatat | ASSIGNED | Konten sudah disetujui |
| Formulir reviewer diterima dengan skor dan bukti | REVIEW_RECEIVED | Gate akademik otomatis PASS |
| Temuan mayor terbuka atau dimensi 0 | REVISE_REQUIRED | Freeze |
| Reviewer menyatakan layak, ketepatan konsep 2/2, kesesuaian kompetensi 2/2, semua mayor tertutup | ACADEMICALLY_ACCEPTABLE_FOR_PILOT | Izin publikasi |
| Uji siswa dan aksesibilitas selesai dan semua gate terverifikasi | CANDIDATE_FOR_RELEASE_REVIEW | Otomatis merge/publikasi |

## 4. Gate kesiapan penugasan
- [x] Dokumen sumber dan naskah SD/SMP tersedia (R8F25, R8F27, R8F28).
- [x] Audit, remediasi dan bukti CI tersedia (R8F32–R8F37).
- [x] Instrumen enam dimensi dan ketentuan signoff tersedia (R8F35).
- [x] Paket penugasan terpisah dan register konsisten (R8F38).
- [x] CI pada SHA R8F38 PASS.
- [ ] Reviewer SD independen ditunjuk dan menyatakan kesediaan.
- [ ] Reviewer SMP independen ditunjuk dan menyatakan kesediaan.
- [ ] Jadwal review disepakati dan tercatat.
- [ ] Formulir hasil penilaian independen diterima.
- [ ] Temuan mayor ditutup dan signoff diperoleh.

**Hasil:** paket **READY_TO_ASSIGN**, bukan `REVIEW_IN_PROGRESS`. Tidak ada penugasan, undangan, atau persetujuan yang dilakukan pada tahap ini.

## 5. Instruksi operasional koordinator
1. Tentukan reviewer SD dan SMP, cek keahlian serta independensinya.
2. Konfirmasi baseline yang akan dinilai, idealnya commit konten `16d346ba6d5076582f96c8d0000e2c5cc1a5baf2`, dan catat tautan artefak R8F35/R8F38.
3. Kirim undangan **setelah** identitas dan persetujuan pengiriman jelas; catat bukti undangan dan kesediaan.
4. Perbarui register tanpa menulis skor atau signoff atas nama reviewer.
5. Terima formulir R8F35; lakukan triase temuan, revisi, CI, dan review ulang bila diperlukan.
6. Pertahankan status `DO_NOT_FREEZE / NO_GO` hingga gate akademik, uji siswa, dan aksesibilitas terpenuhi.

**PR #8 tetap draft; tidak ada merge ke `main`.**
