# P03-A2B — Integrasi data daya serap TKA (WORK IN PROGRESS)

## Sumber dan cakupan
Empat berkas HTML disimpan pengguna dari portal resmi https://tka.kemendikdasmen.go.id/hasiltka/daya-serap, filter 2025/2026, Nasional, Matematika.

| Dataset | Sekolah | Peserta | Elemen | Indikator |
| --- | ---: | ---: | ---: | ---: |
| SD Matematika | 173265 | 4451475 | 3 | 30 |
| SMP Matematika | 68144 | 4218005 | 4 | 30 |
| SMA/SMK Matematika | 43461 | 3464569 | 4 | 25 |
| SMA/SMK Matematika Lanjut | 19518 | 400335 | 3 | 25 |
| Total indikator | | | | **110** |

Jumlah peserta antarmata pelajaran tidak boleh dijumlahkan sebagai individu unik. Capaian adalah persentase yang ditampilkan portal, bukan standar kompetensi normatif.

## Ringkasan elemen (persen)
- SD: Bilangan 43.13; Geometri dan Pengukuran 41.91; Data dan Ketidakpastian 47.07.
- SMP: Bilangan 36.03; Aljabar 41.27; Geometri dan Pengukuran 39.29; Data dan Peluang 42.43.
- SMA/SMK Matematika: Bilangan 30.09; Aljabar 28.40; Geometri dan Pengukuran 30.41; Data dan Peluang 25.12.
- SMA/SMK Matematika Lanjut: Aljabar 35.07; Geometri dan Pengukuran 26.00; Kalkulus 21.98.

## Batasan
1. Berkas HTML tersimpan merupakan snapshot, bukan API live.
2. Label 'Lihat Soal' tersedia, tetapi isi contoh soal tidak terbukti tersimpan dalam snapshot; jangan mengklaim telah mengaudit contoh soal.
3. Hierarki portal bukan pengganti PDF kerangka asesmen normatif; lakukan crosswalk terpisah dengan sumber peraturan.
4. Penamaan subelemen dan kompetensi dipertahankan apa adanya, termasuk kemungkinan ketidakkonsistenan editorial.
5. Dataset lengkap hasil ekstraksi 110 indikator disiapkan sebagai artefak lokal untuk pemeriksaan sebelum di-commit; branch ini belum mengandung seluruh indikator.
6. Status: **NOT FROZEN**. Memerlukan impor JSON hasil ekstraksi, validasi akademik, pemeriksaan duplikasi, dan CI.

## Rencana gate
- [x] Identifikasi empat snapshot dan cakupan 110 indikator.
- [x] Ringkasan elemen, peserta, sekolah.
- [x] Sediakan skrip ekstraksi yang mempertahankan teks dan sumber.
- [ ] Commit hasil ekstraksi penuh yang sudah diaudit.
- [ ] Crosswalk normatif per indikator.
- [ ] Pemeriksaan isi contoh soal bila diperoleh.
- [ ] Review akademik dan CI.
