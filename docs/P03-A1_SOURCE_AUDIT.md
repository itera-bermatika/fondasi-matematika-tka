# P03-A1 — Audit Rinci Kerangka TKA Matematika
Tanggal: 23 Desember 2026
Status: **SOURCE-MAPPED PARTIAL — REVIEW PENDING**

## Sumber primer
- SD: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sd/
- SMP: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/smp/?jenis=mata-pelajaran-wajib&mapel=matematika
- SMA Matematika wajib: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/?jenis=mata-pelajaran-wajib&mapel=matematika
- Dokumen regulasi SD/SMP: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/6023_Salinan%20Perkaban%20Nomor%2047%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SD_MI%20dan%20SMP_MTs.pdf
- Dokumen regulasi SMA: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/5512_Salinan%20Perkaban%20Nomor%2045%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SMA_MA%20dan%20SMK_MAK.pdf

Halaman web sumber utama tidak dapat dibuka langsung pada sesi audit, tetapi hasil indeks halaman resmi Pusmendik menampilkan bagian **Matriks Asesmen** dan dokumen regulasi resmi ditemukan. Isi ringkas di bawah diparafrasekan dari bagian terindeks, **bukan salinan verbatim**. Verifikasi ulang pada halaman/PDF lengkap diperlukan sebelum persetujuan akademik.

## Keluaran
`content/p03/source-audit-subelements.json` memuat 22 subelemen yang telah diidentifikasi dari matriks terindeks: SD 4, SMP 10, SMA 8. Cakupan dan batasan dicatat sebagai ringkasan, dengan URL sumber, bagian sumber, dan status `source-mapped`. Tidak ada kompetensi operasional yang ditetapkan sebagai reviewed.

## Cakupan
| Jenjang | Elemen | Subelemen terpetakan | Kesenjangan |
|---|---:|---:|---|
| SD | 3 | 4 | Batasan dan rincian setiap butir masih perlu audit PDF |
| SMP | 4 | 10 | Batasan dan rincian setiap butir masih perlu audit PDF |
| SMA wajib | 5 | 8 | Elemen Data dan Peluang belum ditranskripsi lengkap; wajib dilengkapi |

## Level kognitif
Sumber SMP dan SMA mengelompokkan proses berpikir pada Pengetahuan dan Pemahaman, Aplikasi, dan Penalaran. Level tidak otomatis ditetapkan ke setiap subelemen atau soal tanpa telaah tersendiri.

## Koreksi penting dari tahap P03-A
- P03-A sebelumnya hanya menyimpan 12 **elemen**, bukan 12 kompetensi.
- P03-A1 mencatat subelemen yang teridentifikasi, tetapi belum mengekstraksi seluruh kompetensi operasional dan batasan secara lengkap.
- Unit `demo-fractions` tetap `draft` dan hanya memiliki keselarasan topik awal dengan SD Bilangan Rasional.
- SMA Matematika wajib dibedakan dari Matematika Tingkat Lanjut pilihan.

## Gate lanjutan
1. Lengkapi seluruh subelemen SMA Data dan Peluang dan cek ulang setiap baris pada regulasi asli.
2. Rekam penunjuk halaman/tabel regulasi dan batasan lengkap; hilangkan ketidakpastian akibat hasil indeks.
3. Susun kompetensi operasional sebagai interpretasi pedagogis yang terpisah dari teks resmi.
4. Lakukan review independen matematika dan asesmen; simpan nama reviewer, tanggal, dan keputusan.
5. Setelah gate terpenuhi, perbarui matriks P03-A utama dan ajukan freeze. Jangan mengubah status konten menjadi published sebelum review.

**Keputusan:** P03-A1 v0.1 source-mapped partial, **NOT FROZEN**. Baseline v0.2-demo dan situs publik v0.1 tidak diubah.
