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

## Pemetaan tabel normatif v0.2
Berkas `content/p03/a2c-normative-subelement-rules.json` menyimpan aturan pemetaan berdasarkan pasangan ID dataset dan subelemen portal. Aturan tersebut mencakup keempat dataset (30+30+25+25 indikator) dan menyimpan **halaman tercetak** lampiran Perkaban 47/45 sebagai titik rujukan. Pengujian cakupan ada pada `tests/test_p03_a2c_normative_rules.py`.

**Temuan penting:** label portal `Perbandingan Trigonometri` berada di bawah `Geometri dan Pengukuran`, tetapi pada Perkaban 45 Matematika Wajib termasuk elemen normatif **Trigonometri** (halaman 17). Label `Data dan Ketidakpastian` pada portal SD mengarah ke elemen normatif **Data** (Perkaban 47 halaman 15). SMP `Bilangan real` dan `Bilangan Real` sama-sama merujuk ke tabel `Bilangan Real` (halaman 21), tanpa mengubah label mentah.

Pemetaan **subelemen dan halaman** sudah diperiksa pada teks PDF. Kecocokan **rumusan kompetensi spesifik dan batasan** untuk setiap indikator belum disahkan. Ketersediaan rujukan halaman tidak berarti bahwa seluruh 110 indikator sudah tervalidasi pada tingkat kompetensi. Pengujian otomatis belum menjadi pengganti penelaahan akademik.

## P03-A2C-1 — Audit indikator individual: tahap triase 101 baris
- Sembilan indikator telah mempunyai catatan audit terfokus pada `a2c-focused-competency-review.json`.
- **101 indikator sisanya** (SD 30; SMP 30; SMA Wajib 20; SMA Lanjut 21) kini memiliki catatan individual pada `a2c1-remaining-101-review.json`: teks indikator dan kompetensi portal, kandidat elemen/subelemen normatif, rujukan halaman tercetak, serta pertanyaan pemeriksaan batasan materi yang spesifik menurut topik.
- Pengujian `tests/test_p03_a2c1_remaining.py` memeriksa 9 + 101 = 110 identitas unik, tanpa duplikasi dan tanpa persetujuan akademik palsu.
- **Belum selesai:** mengutip rumusan kompetensi normatif persis dari PDF untuk setiap baris, menentukan cocok/parsial/tidak cocok berdasarkan substansi, menyelesaikan pengecualian, mendapatkan sign-off akademik, dan memastikan CI lulus. Triase bukan sertifikasi kesesuaian.

## P03-A2C-1B — Audit substansi SD (30 indikator)
PDF Perkaban 47 yang diunggah telah diperiksa pada tabel **Matematika SD/MI**, halaman tercetak **13–15**. Hasil per indikator tersimpan dalam `content/p03/a2c1b-sd-competency-audit.json` dengan ringkasan: **22 sesuai, 7 sesuai sebagian, 1 perlu verifikasi, 0 tidak sesuai**. Keputusan adalah **provisional**, berdasar perbandingan teks indikator portal dengan cakupan tabel normatif; bukan pemeriksaan soal asli atau sign-off akademik.

Pengecualian prioritas: indikator SD **#23** menyebut **lingkaran**, sedangkan batasan `Objek Geometri` dalam tabel halaman 14 secara eksplisit menyebut segitiga, segiempat, dan segibanyak. Perlu memeriksa apakah lingkaran digunakan sekadar objek pembanding atau menjadi kompetensi yang diujikan. Indikator **#8–11** menggunakan persamaan sederhana yang tidak tercantum sebagai subbutir eksplisit, sehingga kesesuaiannya dinilai parsial sampai model soal diperiksa. Indikator **#18** memakai neraca yang tidak disebut eksplisit, walaupun terkait berat benda.

Pengujian integritas: `tests/test_p03_a2c1b_sd.py`. **SMP 30, SMA Wajib 25, dan SMA Lanjut 25 belum diaudit pada kedalaman yang sama dalam tahap 1B.** Seluruh hasil masih menunggu penelaahan independen dan CI.

## P03-A2C-1B — Audit substansi SMP (30 indikator)
Tabel Matematika SMP/MTs Perkaban 47/2025 dibaca langsung pada halaman tercetak **21–25**. Audit indikator per indikator tersedia pada `content/p03/a2c1b-smp-competency-audit.json`: **20 sesuai, 8 sesuai sebagian, 2 perlu verifikasi, 0 tidak sesuai**. Seluruh klasifikasi **provisional**; rumusan indikator portal belum diverifikasi melalui isi contoh soal.

Pengecualian utama: **#21** luas juring/panjang busur tidak disebut eksplisit dalam cakupan luas/keliling lingkaran (halaman 24); **#30** estimasi populasi dari pengambilan tanpa pengembalian dapat melibatkan model sampling di luar peluang kejadian tunggal (halaman 25). **#23–24** menyebut luas permukaan bangun ruang, sedangkan tabel Pengukuran menyebut volume prisma, limas, dan bola; **#28** menyebut dua kondisi dan perlu memastikan tidak menjadi kejadian majemuk. **#22** menggabungkan Pengukuran dan kesebangunan dari Objek Geometri. Portal mengeja `Linear`, sementara tabel SMP menggunakan `Linier`; pertahankan teks asli dan catat normalisasi terpisah.

Pengujian integritas: `tests/test_p03_a2c1b_smp.py`. **SMA Wajib dan SMA Lanjut masih menunggu audit substansi pada kedalaman yang sama**. Sign-off akademik dan status CI tetap belum disahkan.

## P03-A2C-1B — Audit substansi SMA Matematika Wajib (25 indikator)
Tabel normatif Matematika SMA/MA dan SMK/MAK dalam Perkaban **45/2025**, halaman tercetak **14–18**, telah dibaca langsung dari PDF yang diunggah. Audit per indikator disimpan pada `content/p03/a2c1b-sma-wajib-competency-audit.json`: **23 sesuai, 2 sesuai sebagian, 0 perlu verifikasi, 0 tidak sesuai**. Seluruh keputusan bersifat **provisional** sampai stimulus/soal asli diperiksa dan reviewer akademik menandatangani hasil.

Pengecualian dan klarifikasi: **#1** gabungan/irisan himpunan bilangan tidak disebut eksplisit dalam subelemen Bilangan Real (halaman 14); dinilai sesuai sebagian sampai soal asli diperiksa. **#24** rumusan kondisi yang mungkin/peluang bersifat umum, sehingga model probabilitas yang dipakai perlu dikonfirmasi. **#20** harus ditempatkan pada elemen normatif **Trigonometri**, bukan elemen portal Geometri dan Pengukuran (halaman 17). **#22** aturan pencacahan adalah bagian dari subelemen **Data** dan berlanjut ke halaman 18; **#25** peluang kejadian majemuk secara eksplisit termasuk cakupan Peluang. Batas sistem linear adalah maksimum **tiga variabel** (halaman 15).

Pengujian integritas ditambahkan di `tests/test_p03_a2c1b_sma_wajib.py`. Dengan SD 30, SMP 30, dan SMA Wajib 25, total **85/110** indikator sudah memperoleh audit substansi awal. **SMA Matematika Lanjut 25 indikator** masih menunggu audit setara. Pengujian CI dan validasi akademik independen belum dinyatakan lulus.

## P03-A2C-1B — Audit substansi SMA Matematika Tingkat Lanjut (25 indikator)
PDF Perkaban **45/2025**, tabel Matematika Tingkat Lanjut halaman tercetak **26–28**, telah diperiksa langsung. Audit 25 indikator tersedia pada `content/p03/a2c1b-sma-lanjut-competency-audit.json`: **21 sesuai, 4 sesuai sebagian, 0 perlu verifikasi, 0 tidak sesuai** (semua **provisional**, bukan persetujuan akademik final).

Pengecualian: **#4** indikator perkalian matriks berbeda penekanan dari kompetensi portal yang menyebut invers; **#7** menentukan dimensi dari volume memerlukan bukti bahwa soal menguji operasi/pemfaktoran polinomial; **#23** limit di ketakhinggaan perlu cek bentuk fungsi; **#24** rasio luas segitiga/setengah lingkaran perlu ditunjukkan reduksinya ke limit trigonometri. Batasan eksplisit: invers/determinan matriks 2×2 atau 3×3 dengan entri real (hlm. 26); polinomial maksimum derajat empat dan koefisien real, basis eksponensial bilangan asli, vektor maksimum tiga komponen (hlm. 27); limit harus dapat diselesaikan **tanpa L’Hôpital** (hlm. 28).

Pengujian: `tests/test_p03_a2c1b_sma_lanjut.py`. Dengan audit SD 30, SMP 30, SMA Wajib 25, dan SMA Lanjut 25, **110/110 indikator memiliki audit substansi awal**. Ini **tidak** berarti semua indikator normatif terverifikasi: diperlukan pemeriksaan contoh soal, penyelesaian catatan parsial, review independen, dan CI yang lulus sebelum freeze.

## P03-A2C-2 — Register pengecualian dan bukti primer
Dari 110 audit awal, **24** berstatus `sesuai sebagian` (21) atau `perlu verifikasi` (3): SD **8**, SMP **10**, SMA Wajib **2**, SMA Lanjut **4**. Register lengkap `content/p03/a2c2-exception-register.json` mencatat per indikator: rujukan halaman normatif, substansi perbedaan, prioritas, bukti yang diperlukan, dan status penyelesaian.

**Tujuh prioritas tinggi:** SD #23 (lingkaran), SMP #21 (juring/busur), #23–24 (luas permukaan bangun ruang), #30 (sampling tanpa pengembalian), SMA Wajib #1 (operasi himpunan), SMA Lanjut #24 (rasio luas menuju limit trigonometri). Sisanya **17** prioritas normal; prioritas adalah urutan review, bukan vonis tidak sesuai.

**Semua 24 kasus tetap OPEN** karena berkas HTML daya serap yang disimpan hanya mencatat label `Lihat Soal`, tidak memuat teks butir, stimulus, atau pilihan jawaban. Tidak ada dasar untuk menyatakan pengecualian sudah ditutup. Untuk menyelesaikan kasus, diperlukan isi soal asli dari portal, kutipan batasan normatif yang relevan, dan keputusan reviewer akademik yang terdokumentasi. Pengujian register `tests/test_p03_a2c2_exceptions.py` menegakkan cakupan dan status OPEN. Gate P03-A2C tetap **NOT FROZEN**.

## P03-A2C-2B — Akuisisi bukti soal asli (belum berhasil)
Portal resmi `https://tka.kemendikdasmen.go.id/hasiltka/daya-serap` diperiksa melalui pembaca web, tetapi konten soal dinamis tidak dapat diekstrak. Keempat berkas HTML hasil simpan yang tersedia mengandung tombol `Lihat Soal` untuk seluruh 110 indikator, namun tidak menyimpan konten modal soal ataupun URL langsung butir. Karena itu, **0 dari 24** contoh soal pengecualian berhasil diperoleh, dan **24 tetap blocked/open**; tidak ada teks soal yang direkonstruksi atau direka.

Register akuisisi `content/p03/a2c2b-item-evidence-acquisition.json` menghubungkan seluruh 24 pengecualian dengan kebutuhan bukti: soal lengkap, stimulus, opsi, kunci bila tersedia, nomor indikator, jenjang/mapel, waktu dan sumber tangkapan. Tujuh kasus prioritas tinggi didahulukan. Pengujian integritas `tests/test_p03_a2c2b_acquisition.py` memastikan tidak ada kasus ditandai acquired tanpa bukti.

**Tindakan manusia yang dibutuhkan:** pada portal resmi pilih jenjang/mapel yang sesuai, buka tombol `Lihat Soal` untuk nomor indikator prioritas, lalu simpan tangkapan layar lengkap atau ekspor konten modal dan unggah. Jika tombol tidak membuka soal, catat pesan kesalahan dan waktu. Sesudah bukti diterima, evaluasi ulang satu per satu dan mintakan persetujuan reviewer akademik. **P03-A2C NOT FROZEN**.
