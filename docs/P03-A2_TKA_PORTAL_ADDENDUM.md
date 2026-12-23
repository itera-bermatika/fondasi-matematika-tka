# P03-A2 — Pemeriksaan Portal TKA Kemendikdasmen (addendum)
Tanggal pemeriksaan: 23 Desember 2026
Status: **SOURCE DISCOVERY COMPLETE; COMPETENCY EXTRACTION PENDING**

## Situs yang diperiksa
- https://tka.kemendikdasmen.go.id/
- https://tka.kemendikdasmen.go.id/hasiltka/
- https://tka.kemendikdasmen.go.id/hasiltka/daya-serap

Halaman utama tidak dapat diambil secara langsung oleh alat penelusuran, tetapi indeks pencarian menampilkan konten portal TKA 2026. Portal menjelaskan tujuan TKA: capaian akademik terstandar, dukungan seleksi, penyetaraan dan informasi kekuatan/kelemahan siswa.

## Temuan baru yang relevan
1. **Portal hasil TKA** menampilkan statistik nasional per mata pelajaran, termasuk Matematika wajib dan Matematika Lanjut sebagai kategori berbeda.
2. **Portal daya serap** menyediakan struktur hierarkis **kompetensi → rincian indikator → contoh soal** beserta persentase capaian. Ini merupakan sumber tambahan yang berpotensi menghubungkan matriks P03-A dengan indikator terukur dan contoh soal.
3. Pada akses yang berhasil ditampilkan, halaman daya serap berada pada filter default **Bahasa Indonesia**, sehingga **belum ada data hierarki Matematika yang diekstraksi**. Jangan menyalin indikator Bahasa Indonesia ke matriks matematika.
4. Angka statistik hasil asesmen **bukan** daftar cakupan kompetensi dan tidak dapat digunakan sebagai pengganti kerangka resmi.

## Pemetaan sumber menurut fungsi
| Sumber | Fungsi |
|---|---|
| `pusmendik.kemendikdasmen.go.id/tka/kerangka/...` | Definisi cakupan, elemen, subelemen dan batasan resmi |
| `tka.kemendikdasmen.go.id/hasiltka/daya-serap` | Indikator/kompetensi yang diukur, contoh soal, capaian empiris jika filter Matematika dapat diakses |
| `tka.kemendikdasmen.go.id/hasiltka/` | Statistik agregat hasil TKA |
| `tka.kemendikdasmen.go.id/` | Informasi umum program dan pelaksanaan |

## Gate tambahan
- A2-07: Buka filter `Mata Pelajaran = Matematika` di halaman daya serap dan catat hierarki matematika, jenjang, tahun pelajaran dan wilayah yang dipilih. **OPEN**.
- A2-08: Rekonsiliasi setiap indikator yang ditemukan terhadap subelemen dan batasan pada dokumen kerangka. **OPEN**.
- A2-09: Bedakan indikator empiris 2025/2026 dari kerangka normatif; hindari menganggap contoh soal sebagai izin reproduksi. **OPEN**.

**Keputusan:** sumber portal TKA berguna untuk memperkuat P03-A2, tetapi **belum menutup gap verifikasi matriks matematika**. Status P03-A2 tetap NOT FROZEN.
