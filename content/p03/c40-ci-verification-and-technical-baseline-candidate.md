# P03-C40 — Verifikasi CI dan Kandidat Baseline Teknis

**Status: TECHNICAL_BASELINE_CANDIDATE / C38_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Bukti CI terverifikasi (GitHub Actions, 23 Desember 2026)
| Tahap | Run ID | Job ID | Hasil | Jumlah tes |
|---|---|---|---|---:|
| C35 | 51307022712 | 158496184173 | completed / success | 45/45 |
| C36 | 51307434752 | 158497595706 | completed / success | 54/54 |
| C37 | 51308302976 | 158500567999 | completed / success | 62/62 |
| C38 | 51308927314 | 158502713375 | queued / no conclusion | 10 target, belum terverifikasi |

Bukti C36: log job memuat enam suite masing-masing `Ran 9`, `Ran 10`, `Ran 7`, `Ran 9`, `Ran 10`, `Ran 9` dengan `OK` (total 54).
Bukti C37: log job memuat tujuh suite masing-masing `Ran 9`, `Ran 10`, `Ran 7`, `Ran 9`, `Ran 10`, `Ran 9`, `Ran 8` dengan `OK` (total 62).
C35 sukses telah diverifikasi pada C39. Hasil pengujian ini **berlaku untuk commit yang dijalankan workflow masing-masing**, bukan otomatis untuk HEAD yang terus bergerak. Jangan menjumlahkan 45+54+62 sebagai tes independen; banyak tes sama yang dijalankan ulang.

## Keputusan baseline
- **C37 adalah kandidat baseline teknis teruji untuk 62 pengujian browser pada commit C37**, mencakup template linear/kuadrat, validator model dan himpunan, kontrak unit, serta stabilitas UI.
- **C38 belum lolos gate** karena job smoke Node masih queued. C39 menambah skrip diagnostik, bukan perubahan validator.
- **HEAD branch belum dapat diberi label ALL_CI_PASS** sampai workflow pada SHA HEAD selesai dan pengujian relevan diverifikasi.
- Tidak melakukan freeze, release, merge, atau perubahan `main`. PR #8 tetap draft.

## Penghambat dan tindak lanjut
1. Tunggu atau periksa status akhir C38 run 51308927314; jika gagal, ambil log job dan perbaiki akar masalah. Jika sukses, catat jumlah tes dari log.
2. Periksa CI untuk commit terbaru setelah C40, karena workflow dengan filter `paths` mungkin tidak berjalan untuk perubahan dokumentasi. Ketiadaan workflow bukan bukti PASS.
3. Audit manual NVDA, review akademik independen, dan pilot siswa tetap terpisah dan ditunda. Semua tetap wajib sebelum keputusan kelayakan rilis.

## Catatan lingkungan
Log job menampilkan peringatan deprecation Node.js 20 untuk `actions/checkout@v4` dan `actions/setup-python@v5` yang dipaksa berjalan pada Node.js 24. Peringatan ini **tidak menggagalkan** job C36–C37; evaluasi pembaruan action dapat dilakukan secara terpisah tanpa mengaburkan status tes.

**Kesimpulan:** C35–C37 SUCCESS; C38 belum diverifikasi. Kandidat baseline teknis bukan baseline frozen dan bukan izin uji siswa. **DO_NOT_FREEZE / NO_GO**.
