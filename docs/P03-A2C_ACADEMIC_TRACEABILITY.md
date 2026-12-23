# P03-A2C — Audit keterlacakan akademik (v0.1, NOT FROZEN)

## Tujuan
Pisahkan **hierarki hasil TKA** (empiris, snapshot portal 2025/2026) dari **kerangka asesmen normatif** (peraturan dan lampirannya). Jangan menyamakan kecocokan kata dengan kesesuaian akademik.

## Inventaris
Crosswalk mencakup 110 indikator: SD 30, SMP 30, SMA/SMK Matematika 25, SMA/SMK Matematika Lanjut 25. Setiap baris mempertahankan teks portal, elemen, subelemen, kompetensi, nomor, dan persentase. Kolom normatif sengaja `null` dan status `unverified` sampai sumber primer dibaca secara utuh.

## Sumber primer yang perlu diverifikasi
- Perkaban Nomor 47 Tahun 2025: kerangka asesmen TKA SD/MI dan SMP/MTs. PDF resmi: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/6023_Salinan%20Perkaban%20Nomor%2047%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SD_MI%20dan%20SMP_MTs.pdf
- Perkaban Nomor 45 Tahun 2025: kerangka asesmen TKA SMA/MA dan SMK/MAK. PDF resmi: https://pusmendik.kemendikdasmen.go.id/uploads/regulasi/5512_Salinan%20Perkaban%20Nomor%2045%20Tahun%202025%20tentang%20Kerangka%20Asesmen%20TKA_SMA_MA%20dan%20SMK_MAK.pdf

Upaya akses PDF langsung pada 23 Desember 2026 melalui alat penelusuran tidak berhasil. **Tidak ada klaim bahwa lampiran regulasi telah dibandingkan secara penuh.**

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
