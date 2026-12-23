# P03-A3-R8F25 — Matriks keterlacakan akademik dan audit pedagogis awal

**Status: DRAFT / REVIEW_REQUIRED / DO_NOT_FREEZE / NO_GO.**

## Metode dan batasan
Pemeriksaan ini menggunakan konten yang benar-benar tampil dalam `a3-r8f5-visual-test-harness.html`, temuan `a3-r8f24-pilot-hardening-review.md`, serta protokol `a3-r8f18-manual-accessibility-execution-checklist.md`. **Kerangka asesmen resmi telah ditemukan pada laman Pusmendik** (rujukan di bagian F). Kolom calon indikator tetap merupakan **rumusan operasional internal**, bukan kode indikator resmi; keterkaitan topik kini didukung matriks resmi, tetapi kualitas unit dan validasi ahli belum dinyatakan lulus. Tidak ada signoff ahli.

## A. Matriks keterlacakan calon indikator

| Kode | Jenjang / konten | Calon indikator pembelajaran (USULAN, bukan indikator resmi) | Bukti pada pratinjau | Tingkat proses yang diamati | Keterbatasan / tindak lanjut |
|---|---|---|---|---|---|
| SD-P01 | Pecahan senilai 6/8 = 3/4 | Menjelaskan kesetaraan dua pecahan melalui partisi luas yang sama | Teks enam dari delapan = tiga dari empat; SVG batang pecahan | Pemahaman representasi | Periksa apakah visual menegaskan keseluruhan yang sama dan bagian sama luas. |
| SD-P02 | Pecahan senilai 2/5 = 4/10 | Mengenali pecahan senilai melalui penggandaan pembilang dan penyebut | Teks dua dari lima = empat dari sepuluh; SVG | Pemahaman/penalaran awal | Jelaskan mengapa mengalikan kedua komponen dengan bilangan sama mempertahankan nilai. |
| SD-C01 | Contoh enam dari delapan petak | Menghubungkan bagian terarsir dengan notasi pecahan dan bentuk sederhananya | Delapan petak; enam terarsir; 6/8 = 3/4 | Penerapan terbimbing | Bedakan banyak petak, luas tiap petak, dan nilai pecahan. |
| SD-L02 | Latihan sembilan dari dua belas petak | Menentukan pecahan dari model petak dan menyederhanakannya secara mandiri | 12 petak, 9 bertanda, 3 tidak; jawaban tidak ditampilkan | Penerapan mandiri | Periksa kebocoran jawaban di teks alternatif, nama berkas dan visual; hasil akhir hanya dalam kunci guru. |
| SMP-E01 | 2x + 6 = 14 | Menentukan nilai variabel melalui operasi setara pada kedua ruas | 2x + 6 = 14 → 2x = 8 → x = 4 | Penerapan prosedural | Tambahkan alasan sifat kesetaraan dan substitusi untuk verifikasi. |

## B. Pemeriksaan matematis dan pedagogis awal

### SD — pecahan senilai
- **Benar secara aritmetis:** 6/8 = 3/4 dan 2/5 = 4/10.
- **Risiko miskonsepsi:** dua gambar dengan penyebut berbeda hanya sah dibandingkan jika mewakili **satu keseluruhan yang sama ukurannya**. Kesamaan luas keseluruhan perlu eksplisit pada instruksi dan diagram.
- **Risiko pedagogis:** siswa dapat menyimpulkan bahwa penyederhanaan berarti mengurangi pembilang dan penyebut dengan bilangan yang sama; contoh sebaiknya menjelaskan operasi **pembagian** dengan faktor yang sama, bukan pengurangan.
- **Rekomendasi:** urutkan konteks visual → pernyataan bagian terhadap keseluruhan → notasi → alasan kesetaraan → contoh → latihan tanpa kunci.

### SD — latihan L2
- **Kunci internal (jangan tampilkan di halaman siswa):** 9/12 = 3/4, karena FPB(9,12)=3.
- **Risiko kebocoran:** nama berkas `r8d7-exercise-l2-nine-of-twelve.svg` menyebut jumlah bagian bertanda, tetapi bukan hasil penyederhanaan. Alt text juga menyebut sembilan dari dua belas, sesuai informasi gambar; **jangan** menyembunyikan informasi dasar gambar demi mencegah kebocoran jawaban.
- **Rekomendasi:** nilai secara terpisah (i) pembilang/penyebut dari model, (ii) penyederhanaan, (iii) penjelasan faktor yang sama. Kunci disimpan di artefak guru, bukan markup siswa.

### SMP — operasi setara
- **Benar secara aljabar:** dari 2x + 6 = 14, kurangi 6 di kedua ruas untuk memperoleh 2x = 8, kemudian bagi kedua ruas dengan 2 sehingga x = 4.
- **Verifikasi:** substitusi x=4 memberi 2(4)+6=14.
- **Risiko miskonsepsi:** istilah 'pindah ruas' tanpa operasi invers dapat menyamarkan prinsip kesetaraan. Pertahankan penjelasan eksplisit tentang melakukan operasi yang sama pada kedua ruas.
- **Rekomendasi:** tambahkan satu pertanyaan konseptual, misalnya 'Mengapa kedua ruas harus dikurangi 6?' dan satu latihan transfer dengan koefisien/konstanta berbeda, tanpa menyamakan latihan dengan contoh.

## C. Rubrik review akademik independen (0–2 per dimensi)
| Dimensi | 0 — belum memadai | 1 — sebagian | 2 — memadai |
|---|---|---|---|
| Ketepatan konsep | Salah atau ambigu secara substantif | Benar tetapi penjelasan kurang presisi | Benar dan eksplisit |
| Representasi | Gambar/notasi tidak konsisten | Konsisten sebagian | Visual, teks dan simbol selaras |
| Urutan pedagogis | Lompatan konsep | Ada scaffolding tetapi kurang | Dari intuisi ke konsep, contoh, latihan |
| Kesesuaian indikator resmi | Tidak ada sumber/pemetaan | Pemetaan parsial | Kode indikator, sumber, bukti, reviewer terverifikasi |
| Kualitas asesmen | Jawaban bocor/tugas tidak mengukur target | Sebagian sesuai | Tugas valid, mandiri, tanpa bocoran |
| Aksesibilitas konten | Informasi hilang | Sebagian dapat diakses | Informasi setara dan diuji dengan teknologi bantu |

**Aturan:** skor maksimum 12 per unit. Skor hanya boleh diberikan oleh penelaah setelah melihat sumber dan bukti, bukan diisi otomatis oleh dokumen ini. Ketepatan konsep dan kesesuaian indikator resmi wajib bernilai 2 sebelum usulan freeze, disertai gate aksesibilitas dan uji siswa.

## D. Bukti yang harus dilengkapi untuk alignment resmi
| Elemen | SD | SMP |
|---|---|---|
| Nama dan versi dokumen kerangka asesmen resmi | Laman matriks Pusmendik SD ditemukan; versi dokumen tidak tertera dalam kutipan yang diperiksa | Laman matriks Pusmendik SMP ditemukan; versi dokumen tidak tertera dalam kutipan yang diperiksa |
| Kode domain/elemen/kompetensi resmi | Elemen Bilangan; sub-elemen Bilangan Rasional; tidak ada kode unik yang diverifikasi | Elemen Aljabar; sub-elemen Persamaan dan Pertidaksamaan Linier; tidak ada kode unik yang diverifikasi |
| Rumusan indikator yang dikutip/dirujuk | Cakupan pecahan senilai dengan gambar dan simbol, terverifikasi | Cakupan persamaan linear satu variabel, terverifikasi |
| Pemetaan ke unit, contoh dan latihan | USULAN_INTERNAL | USULAN_INTERNAL |
| Nama/kode reviewer dan tanggal signoff | PENDING | PENDING |
| Hasil uji siswa dan perbaikan | PENDING | PENDING |

## F. Verifikasi terhadap matriks resmi Pusmendik (R8F26)

**Sumber primer resmi:**
- SD: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sd/matematika — Matriks Asesmen, baris **1**, elemen **Bilangan**, sub-elemen **Bilangan Rasional**, mencantumkan cakupan **pecahan senilai menggunakan gambar dan simbol matematika**.
- SMP: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/smp — Matriks Asesmen, baris **2**, elemen **Aljabar**, sub-elemen **Persamaan dan Pertidaksamaan Linier**, mencantumkan **persamaan linear satu variabel**.

| Unit | Pemetaan topik terhadap cakupan resmi | Hasil | Batas klaim |
|---|---|---|---|
| SD pecahan senilai (SD-P01, SD-P02, SD-C01, SD-L02) | Bilangan → Bilangan Rasional → pecahan senilai menggunakan gambar dan simbol matematika | **TOPIC_MATCH_VERIFIED** | Bukan verifikasi kualitas visual, kedalaman kompetensi, atau signoff akademik. |
| SMP operasi setara (SMP-E01) | Aljabar → Persamaan dan Pertidaksamaan Linier → persamaan linear satu variabel | **TOPIC_MATCH_VERIFIED** | Contoh prosedural belum cukup membuktikan cakupan aplikasi, penalaran, dan pemecahan masalah. |

**Catatan:** Nomor 1 dan 2 di atas adalah **nomor baris matriks asesmen**, bukan kode kompetensi nasional yang unik. Pemetaan indikator rinci dan level kognitif tiap latihan memerlukan penelaahan ahli. Tidak menyalin soal resmi maupun mengklaim contoh percontohan sebagai soal TKA resmi.

## E. Keputusan
- **Audit konsep awal:** tidak ditemukan kesalahan aritmetika/aljabar pada ekspresi yang diperiksa.
- **Audit pedagogis:** temuan dan rekomendasi dicatat; belum divalidasi oleh reviewer independen.
- **Alignment topik dengan matriks TKA resmi:** TOPIC_MATCH_VERIFIED untuk kedua unit berdasarkan sumber primer Pusmendik. **Alignment kompetensi secara menyeluruh dan validasi akademik:** PENDING; bukan PASS.
- **Aksesibilitas:** pengujian manual belum lengkap; pembacaan pecahan NVDA belum diuji ulang setelah remediasi.
- **Freeze/publikasi:** DO_NOT_FREEZE / NO_GO.
- **Cabang:** `feature/p03-a2c-academic-traceability`; jangan merge `main` tanpa persetujuan eksplisit.
