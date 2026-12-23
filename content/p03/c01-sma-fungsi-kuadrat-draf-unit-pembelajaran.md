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

**SMA-FK-L03 — Transfer.** Grafik `y=x²` ditranslasikan dua satuan ke kanan dan tiga satuan ke bawah. Tuliskan bentuk fungsi hasilnya, lalu jelaskan perubahan titik puncak dan sumbu simetri.

**SMA-FK-T01 — Penalaran.** Sebuah fungsi kuadrat memiliki titik puncak `(1,−4)` dan melalui titik `(0,−3)`. Bentuklah fungsi yang memenuhi informasi tersebut dan jelaskan mengapa informasi yang diberikan cukup untuk menentukan fungsi secara unik.

## 6. Pedoman fasilitasi dan penilaian awal (internal)
- Nilai **representasi** berdasarkan keterhubungan ekspresi, titik, dan grafik, bukan hanya hasil numerik.
- Nilai **argumentasi** dari alasan penggunaan sumbu simetri, kuadrat sempurna, atau substitusi.
- Untuk diagnosis kesalahan, periksa apakah peserta didik memberikan contoh tandingan yang benar.
- Untuk transfer, periksa apakah arah translasi dipahami dan dapat diverifikasi.
- **Belum menetapkan rubrik skor formal**; rubrik baru ditetapkan setelah pemetaan kompetensi resmi dan audit pedagogis.

## 7. Keterlacakan dan gate
| Item internal | Fokus | Sumber resmi | Status |
|---|---|---|---|
| SMA-FK-P01 | Membaca bentuk dan grafik fungsi kuadrat | Matriks SMA Wajib: Aljabar → Fungsi (TOPIC_MATCH_VERIFIED) | PROPOSED_INTERNAL |
| SMA-FK-L01 | Menghubungkan bentuk aljabar dan grafik | Kandidat internal pada cakupan representasi fungsi kuadrat SMA Wajib | INTERNAL_MAPPING_REVIEW_REQUIRED |
| SMA-FK-L02 | Menguji generalisasi melalui contoh tandingan | Belum dipetakan | UNMAPPED |
| SMA-FK-L03 | Transformasi grafik | Belum dipetakan | UNMAPPED |
| SMA-FK-T01 | Rekonstruksi fungsi dari informasi grafik | Belum dipetakan | UNMAPPED |

**Sebelum pilot:** audit kesesuaian setiap butir dengan kompetensi dan level kognitif resmi; verifikasi khusus bahwa translasi grafik (L03) dan rekonstruksi fungsi (T01) tidak melampaui cakupan yang dibuktikan; lakukan review akademik independen, audit aksesibilitas, dan uji siswa sesuai gate proyek. Tidak menganggap semua subtopik otomatis tercakup TKA.

## 8. Pengendalian perubahan
Draf ini **tidak** mengubah `a3-r8f27-student-pilot-lessons.md`, `a3-r8f28-student-learning-preview.html`, rubrik pilot, empat SVG baseline, atau register reviewer dan uji siswa. Tidak ditambahkan ke navigasi publik. PR #8 tetap draft; tidak freeze/merge/publikasi.
