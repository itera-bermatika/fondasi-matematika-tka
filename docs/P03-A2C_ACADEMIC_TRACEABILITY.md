# P03-A2C — Audit keterlacakan akademik (v0.1, NOT FROZEN)

## Tujuan
Pisahkan **hierarki hasil TKA** (empiris, snapshot portal 2025/2026) dari **kerangka asesmen normatif** (peraturan dan lampirannya). Jangan menyamakan kecocokan kata dengan kesesuaian akademik.

## Inventaris
Crosswalk mencakup 110 indikator: SD 30, SMP 30, SMA/SMK Matematika 25, SMA/SMK Matematika Lanjut 25. Setiap baris mempertahankan teks portal, elemen, subelemen, kompetensi, nomor, dan persentase. Kolom normatif sengaja `null` dan status `unverified` sampai sumber primer dibaca secara utuh.

## Sumber primer yang perlu diverifikasi
- Perkaban Nomor 47 Tahun 2025: kerangka asesmen TKA SD/MI dan SMP/MTs. PDF resmi: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/6023_Salinan%20Perkaban%20Nomor%2047%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SD_MI%20dan%20SMP_MTs.pdf
- Perkaban Nomor 45 Tahun 2025: kerangka asesmen TKA SMA/MA dan SMK/MAK. PDF resmi: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/5512_Salinan%20Perkaban%20Nomor%2045%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SMA_MA%20dan%20SMK_MAK.pdf

Salinan kedua PDF kini tersedia melalui unggahan pengguna. Pemeriksaan awal lampiran sudah dilakukan; audit kecocokan per indikator belum lengkap.

## Temuan dari dataset portal (bukan kesimpulan normatif)
- SD memakai elemen `Data dan Ketidakpastian`; SMP dan SMA Matematika memakai `Data dan Peluang`.
- SMP mencatat dua label subelemen berbeda kapitalisasi: `Bilangan Real` dan `Bilangan real`. Pertahankan keduanya sebagai label mentah; normalisasi harus dicatat terpisah.
- SMA Matematika Lanjut merupakan mata pelajaran terpisah dari Matematika Wajib; jangan menggabungkan populasi atau penomoran indikator.
- Konten contoh soal **tidak** tervalidasi hanya dari teks tautan `Lihat Soal`.
- Persentase capaian bukan indikator tunggal kesulitan materi dan tidak membuktikan kesetaraan antar kelompok peserta.

## Kriteria gate A2C
- [x] Crosswalk 110 baris dengan provenance portal dan status awal unverified.
- [x] Pemisahan sumber normatif dan sumber empiris.
- [x] Audit awal nomenklatur yang berpotensi berbeda.
- [ ] Akses teks lengkap kedua regulasi, catat halaman/tabel/rumusan asli.
- [ ] Isi referensi normatif tiap baris; label cocok / parsial / tidak cocok, sertakan justifikasi.
- [ ] Tinjauan akademik independen dan sign-off.
- [ ] Jalankan dan verifikasi CI.

Status: **WORK IN PROGRESS; tidak boleh FROZEN atau digunakan sebagai klaim kesesuaian normatif.**

## Pemeriksaan langsung PDF yang diunggah (23 Desember 2026)
- **Perkaban 45, Matematika Wajib (halaman tercetak 11–12):** lima elemen normatif: Bilangan, Aljabar, Geometri dan Pengukuran, Data dan Peluang, Trigonometri. Portal daya serap hanya menampilkan empat elemen; perbedaan cakupan harus dipertahankan.
- **Perkaban 45, Matematika Tingkat Lanjut (halaman tercetak 23–27):** Aljabar, Geometri dan Pengukuran, Kalkulus. Tabel asesmen mulai halaman tercetak 26. Matriks mencakup determinan dan invers ukuran 2×2 atau 3×3; polinomial berderajat paling tinggi 4 dan berkoefisien real.
- **Perkaban 45, jenis soal (halaman tercetak 8–9):** pilihan ganda sederhana, MCMA, pilihan ganda kompleks kategori; soal tunggal dan grup berbasis stimulus.
- **Perkaban 47:** bagian Matematika SD dan SMP beserta tabelnya tersedia dari unggahan pengguna. Pencocokan per baris kompetensi dan batasan belum selesai.

**Batas verifikasi:** ini adalah verifikasi cakupan umum dan sejumlah batasan eksplisit, bukan konfirmasi kesesuaian normatif seluruh 110 indikator. Status indikator tetap unverified sampai rujukan halaman, rumusan, dan telaah akademik tercatat.
