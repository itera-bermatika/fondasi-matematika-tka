# P03-C01 — Draf unit baru SMA: fungsi kuadrat dan representasinya

**Status: CONTENT_DRAFT / TOPIC_MATCH_VERIFIED_SMA_WAJIB / UNREVIEWED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

> Unit baru, terpisah dari dua unit pilot SD dan SMP. **P03-C02:** topik fungsi kuadrat terverifikasi dalam matriks TKA **Matematika Wajib SMA**, elemen **Aljabar**, sub-elemen **Fungsi** (domain, kodomain, range dan representasi fungsi linear, kuadrat, rasional). Ini bukan validasi mutu pedagogis atau signoff reviewer. Sumber: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sma/matematika .

## 1. Tujuan pembelajaran usulan internal
Setelah mempelajari unit ini, peserta didik diharapkan dapat:
1. Mengidentifikasi bentuk `f(x)=ax²+bx+c` dengan `a≠0` dan membedakannya dari fungsi linear.
2. Menjelaskan pengaruh tanda `a` terhadap arah buka parabola.
3. Menghubungkan bentuk aljabar, titik potong sumbu, sumbu simetri, titik puncak, dan sketsa grafik.
4. Menguji klaim tentang grafik menggunakan substitusi atau transformasi aljabar, bukan hafalan semata.

**Prasyarat:** operasi aljabar, persamaan kuadrat sederhana, koordinat Kartesius, substitusi nilai.

## 2. Pertanyaan pemantik
Dua fungsi `p(x)=x²` dan `q(x)=(x−2)²+1` sama-sama mempunyai koefisien `x²` positif. Apa yang sama dari bentuk grafiknya, dan apa yang berbeda? Bagaimana kamu membuktikan dugaanmu tanpa menggambar banyak titik?

## 3. Eksplorasi terbimbing
Perhatikan `f(x)=x²−4x+3`.

**Langkah A — nilai fungsi.** Hitung `f(0)`, `f(1)`, `f(2)`, `f(3)`, dan `f(4)`. Tempatkan pasangan `(x,f(x))` pada bidang koordinat. Bandingkan nilai pada `x=1` dan `x=3`; apa yang kamu amati?

**Langkah B — bentuk kuadrat sempurna.** Lengkapi langkah berikut tanpa melewatkan alasan:

`x²−4x+3 = (x−2)²−1`.

Periksa dengan mengembangkan ruas kanan. Jelaskan mengapa nilai terkecil terjadi ketika `x=2`, dan sebutkan titik puncaknya.

**Langkah C — titik potong.** Untuk menemukan titik potong dengan sumbu-x, gunakan syarat `f(x)=0`. Untuk titik potong sumbu-y, gunakan `x=0`. Jelaskan perbedaan kedua syarat ini.

**Langkah D — generalisasi.** Bandingkan `f(x)` dengan `g(x)=−x²+4x−3`. Apa pengaruh tanda koefisien kuadrat terhadap arah buka dan jenis nilai ekstrem?

## 3A. Eksplorasi domain, kodomain, dan range (tambahan C03)

Untuk menghindari ambiguitas, gunakan notasi **fungsi sebagai pemetaan** `f:A→B`. **Domain** adalah himpunan input `A`; **kodomain** adalah himpunan target `B` yang dinyatakan dalam definisi; **range** adalah himpunan keluaran yang benar-benar dihasilkan `{f(x):x∈A}`, sehingga range merupakan subset kodomain.

**Kegiatan 1 — domain terbatas.** Diberikan `f:A→B` dengan `A={0,1,2,3,4}`, `B={−1,0,1,2,3,4}`, dan `f(x)=x²−4x+3`. Lengkapi tabel berikut dan tentukan domain, kodomain, serta range. Apakah semua anggota kodomain muncul sebagai hasil?

| x | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| f(x) | ... | ... | ... | ... | ... |

**Kegiatan 2 — domain real.** Sekarang nyatakan `F:ℝ→ℝ` dengan rumus sama. Bandingkan domain, kodomain, dan range dengan Kegiatan 1. Gunakan bentuk `F(x)=(x−2)²−1` untuk menjelaskan batas bawah range. **Jangan** menyamakan kodomain `ℝ` dengan range fungsi.

**Kegiatan 3 — cek definisi.** Bandingkan `F:ℝ→ℝ` dan `G:ℝ→[−1,∞)`, keduanya memakai rumus `x²−4x+3`. Apakah nilai keluarannya berubah? Apakah kodomainnya berubah? Apakah keduanya surjektif ke kodomain masing-masing? (Istilah surjektif sebagai pengayaan, bukan target wajib.)

## 3B. Representasi aljabar–tabel–grafik (tambahan C03)

1. Gunakan hasil tabel Kegiatan 1 untuk menandai lima titik pada koordinat Kartesius; beri label kedua sumbu dan satuan yang sama.
2. Tunjukkan pasangan titik yang berjarak sama dari garis `x=2`, lalu jelaskan kesamaan nilai fungsinya.
3. Hubungkan `f(x)=x²−4x+3` dan `f(x)=(x−2)²−1` dengan titik puncak dan arah buka parabola.
4. Bedakan **lima titik sampel** dari **grafik fungsi pada domain seluruh ℝ**: untuk domain terbatas A yang diskret, grafiknya hanya lima titik; untuk domain ℝ, grafiknya kurva parabola kontinu.
5. Jika grafik visual dibuat kemudian, sediakan padanan tabel titik, deskripsi sumbu, titik puncak, arah buka, dan titik potong agar informasi matematis tetap tersedia tanpa melihat gambar.

## 4. Inti konsep
Untuk fungsi kuadrat `f(x)=ax²+bx+c` dengan `a≠0`:
- Grafik berbentuk parabola; membuka ke atas jika `a>0`, ke bawah jika `a<0`.
- Sumbu simetri: `x=−b/(2a)`.
- Titik puncak memiliki absis `−b/(2a)` dan ordinat `f(−b/(2a))`.
- Titik potong sumbu-y: `(0,c)`.
- Titik potong sumbu-x, jika ada, memenuhi `ax²+bx+c=0`; tidak semua parabola memotong sumbu-x.

**Catatan konseptual:** nilai maksimum/minimum pada titik puncak berlaku untuk domain seluruh bilangan real. Jika domain dibatasi, ekstrem pada domain tersebut perlu diperiksa kembali.

## 5. Latihan mandiri (tanpa kunci pada halaman siswa)
**SMA-FK-L01 — Representasi.** Diberikan `h(x)=x²+2x−3`. Tentukan sumbu simetri, titik puncak, titik potong sumbu-y, dan kemungkinan titik potong sumbu-x. Jelaskan cara memeriksa hasilmu.

**SMA-FK-L02 — Diagnosis kesalahan.** Seorang siswa menyatakan, “Semua fungsi kuadrat dengan `a>0` memotong sumbu-x di dua titik.” Setujukah kamu? Berikan satu contoh tandingan atau pembenaran yang sah.

**SMA-FK-L04 — Domain, kodomain, range.** Diberikan `u:D→K` dengan `D={−2,−1,0,1,2}`, `K={0,1,2,3,4,5}`, dan `u(x)=x²`. Tentukan range dan jelaskan apakah `u` menghasilkan setiap anggota `K`. Bedakan jawabanmu dari kasus `U:ℝ→ℝ` dengan rumus sama.

**SMA-FK-L05 — Membaca representasi.** Untuk `v(x)=x²−2x` dengan domain `{−1,0,1,2,3}`, buat tabel pasangan `(x,v(x))`, sketsa titik-titik pada koordinat, dan tentukan garis simetri berdasarkan nilai tabel. Apakah titik-titik tersebut sudah sama dengan seluruh grafik fungsi `V:ℝ→ℝ`?

### Pengayaan internal — belum diklaim sebagai subkompetensi eksplisit TKA SMA Wajib

**SMA-FK-L03 — Transfer.** Grafik `y=x²` ditranslasikan dua satuan ke kanan dan tiga satuan ke bawah. Tuliskan bentuk fungsi hasilnya, lalu jelaskan perubahan titik puncak dan sumbu simetri.

**SMA-FK-T01 — Penalaran.** Sebuah fungsi kuadrat memiliki titik puncak `(1,−4)` dan melalui titik `(0,−3)`. Bentuklah fungsi yang memenuhi informasi tersebut dan jelaskan mengapa informasi yang diberikan cukup untuk menentukan fungsi secara unik.

## 6. Rubrik analitik awal C03 (usulan internal, belum divalidasi)

Untuk setiap butir inti, gunakan empat kriteria dengan skor **0–2** per kriteria, maksimum **8 poin per butir**. Ini rancangan untuk pemeriksaan reviewer, **bukan** hasil penilaian siswa.

| Kriteria | 0 | 1 | 2 |
|---|---|---|---|
| Ketepatan konsep | Konsep salah/tidak ada | Sebagian tepat, ada kekeliruan penting | Tepat dan konsisten |
| Prosedur/perhitungan | Tidak valid | Ada langkah valid, hasil/operasi belum konsisten | Langkah dan hasil valid |
| Representasi | Tidak menghubungkan data, simbol, atau grafik | Sebagian hubungan tepat | Hubungan relevan lengkap dan tepat |
| Penjelasan/verifikasi | Tidak ada alasan | Alasan parsial | Alasan matematis atau pemeriksaan memadai |

**Penerapan:** L01 mengutamakan relasi bentuk dan grafik; L02 alasan dan contoh tandingan; L04 ketepatan definisi domain/kodomain/range; L05 tabel, simetri, dan pembedaan grafik diskret/kontinu. Jika kriteria kurang relevan pada suatu butir, reviewer perlu merevisi rubrik sebelum digunakan; jangan otomatis memberi poin penuh. L03 dan T01 masih **pengayaan/penalaran lanjutan yang memerlukan audit cakupan**, bukan butir inti terotorisasi.

## 6A. Pedoman fasilitasi dan penilaian awal (internal)
- Nilai **representasi** berdasarkan keterhubungan ekspresi, titik, dan grafik, bukan hanya hasil numerik.
- Nilai **argumentasi** dari alasan penggunaan sumbu simetri, kuadrat sempurna, atau substitusi.
- Untuk diagnosis kesalahan, periksa apakah peserta didik memberikan contoh tandingan yang benar.
- Untuk transfer, periksa apakah arah translasi dipahami dan dapat diverifikasi.
- Rubrik C03 bersifat **draf analitik**; bobot dan kesesuaian per butir memerlukan validasi akademik independen.

## 7. Keterlacakan dan gate
| Item internal | Fokus | Sumber resmi | Status |
|---|---|---|---|
| SMA-FK-P01 | Membaca bentuk dan grafik fungsi kuadrat | Matriks SMA Wajib: Aljabar → Fungsi (TOPIC_MATCH_VERIFIED) | PROPOSED_INTERNAL |
| SMA-FK-L01 | Menghubungkan bentuk aljabar dan grafik | Kandidat internal pada cakupan representasi fungsi kuadrat SMA Wajib | INTERNAL_MAPPING_REVIEW_REQUIRED |
| SMA-FK-L02 | Menguji generalisasi melalui contoh tandingan | Belum dipetakan | UNMAPPED |
| SMA-FK-L03 | Translasi grafik, pengayaan | Tidak diklaim eksplisit dalam matriks Fungsi | ENRICHMENT_SCOPE_REVIEW_REQUIRED |
| SMA-FK-T01 | Rekonstruksi fungsi dari informasi grafik | Kaitan topik ada, tuntutan kognitif perlu review | SCOPE_REVIEW_REQUIRED |\n| SMA-FK-L04 | Domain, kodomain, range fungsi diskret | Matriks SMA Wajib: Aljabar → Fungsi | INTERNAL_ITEM_REVIEW_REQUIRED |\n| SMA-FK-L05 | Tabel dan grafik fungsi kuadrat | Matriks SMA Wajib: representasi analitis dan grafis | INTERNAL_ITEM_REVIEW_REQUIRED |

**Sebelum pilot:** audit kesesuaian setiap butir dengan kompetensi dan level kognitif resmi; verifikasi khusus bahwa translasi grafik (L03) dan rekonstruksi fungsi (T01) tidak melampaui cakupan yang dibuktikan; lakukan review akademik independen, audit aksesibilitas, dan uji siswa sesuai gate proyek. Tidak menganggap semua subtopik otomatis tercakup TKA.

## 8. Pengendalian perubahan
Draf ini **tidak** mengubah `a3-r8f27-student-pilot-lessons.md`, `a3-r8f28-student-learning-preview.html`, rubrik pilot, empat SVG baseline, atau register reviewer dan uji siswa. Tidak ditambahkan ke navigasi publik. PR #8 tetap draft; tidak freeze/merge/publikasi.
