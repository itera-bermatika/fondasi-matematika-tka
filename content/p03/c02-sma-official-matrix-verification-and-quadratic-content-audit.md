# P03-C02 — Verifikasi Matriks TKA SMA dan Audit Konten Fungsi Kuadrat

**Status: OFFICIAL_TOPIC_MATCH_VERIFIED_SMA_WAJIB / ITEM_ALIGNMENT_PENDING / ACADEMIC_UNREVIEWED / DO_NOT_FREEZE / NO_GO**

## 1. Sumber resmi dan hasil pemeriksaan
1. **Matematika Wajib SMA**, Pusmendik: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sma/matematika . Pada **elemen Aljabar, sub-elemen Fungsi**, matriks memuat domain, kodomain, range, dan **representasi fungsi linear, kuadrat, dan rasional dalam berbagai bentuk**. Catatan batasan: identifikasi fungsi secara analitis dan grafis. **TOPIC_MATCH_VERIFIED** untuk C01.
2. **Matematika Tingkat Lanjut SMA**, Pusmendik: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-pilihan/sma/matematika-tingkat-lanjut . Elemen Aljabar, sub-elemen Fungsi memuat domain, kodomain, range, dan grafik fungsi polinom, rasional, akar, eksponensial, logaritma, mutlak, dan trigonometri; polinom dibatasi maksimum orde 4. Fungsi kuadrat secara matematis adalah polinom orde 2, tetapi **unit C01 ditetapkan ke Matematika Wajib**, bukan otomatis diklaim mencakup tuntutan Tingkat Lanjut.
3. Matriks resmi menggunakan level kognitif **Pengetahuan dan Pemahaman**, **Aplikasi**, dan **Penalaran**. Pemetaan level per soal di bawah adalah **hipotesis internal**, belum penilaian ahli.

Sumber diperiksa dalam tahap C02; tidak menyalin contoh soal resmi, tidak menganggap kode internal sebagai kode Pusmendik.

## 2. Matriks audit unit C01
| ID internal | Kegiatan | Keterkaitan dengan cakupan resmi | Level usulan | Putusan |
|---|---|---|---|---|
| SMA-FK-P01 | Bentuk fungsi kuadrat, grafik, sumbu simetri, puncak | Representasi analitis dan grafis fungsi kuadrat | Pengetahuan/Pemahaman dan Aplikasi | **TOPIC_MATCH_VERIFIED** |
| SMA-FK-L01 | Sumbu simetri, puncak, titik potong dari `h(x)=x²+2x−3` | Menghubungkan representasi fungsi kuadrat | Aplikasi | **INTERNAL_ITEM_REVIEW_REQUIRED** |
| SMA-FK-L02 | Sanggahan klaim semua parabola `a>0` memotong sumbu-x dua kali | Penalaran tentang representasi fungsi kuadrat | Penalaran | **INTERNAL_ITEM_REVIEW_REQUIRED** |
| SMA-FK-L03 | Translasi grafik `y=x²` | Terkait representasi fungsi, tetapi transformasi grafik fungsi **tidak disebut eksplisit** dalam butir Fungsi SMA Wajib yang diperiksa | Aplikasi | **SCOPE_REVIEW_REQUIRED** |
| SMA-FK-T01 | Menentukan fungsi dari puncak dan satu titik | Rekonstruksi representasi analitis dari informasi grafis; tingkat tuntutan belum diuji | Penalaran | **SCOPE_REVIEW_REQUIRED** |

## 3. Audit matematis internal
- `f(x)=x²−4x+3=(x−2)²−1`: puncak `(2,−1)`, sumbu `x=2`, membuka ke atas; titik potong sumbu-x `(1,0)` dan `(3,0)`, sumbu-y `(0,3)`. Konsisten.
- `g(x)=−x²+4x−3=−f(x)`: membuka ke bawah; puncak `(2,1)`. Konsisten.
- `h(x)=x²+2x−3=(x+1)²−4`: puncak `(−1,−4)`, titik potong sumbu-x `(−3,0)`, `(1,0)`, sumbu-y `(0,−3)`. Konsisten.
- Klaim semua `a>0` memiliki dua akar real salah; contoh tandingan `x²+1`. Konsisten.
- Translasi `y=x²` dua kanan, tiga bawah menghasilkan `y=(x−2)²−3`. Konsisten.
- Puncak `(1,−4)` dan melalui `(0,−3)`: `y=a(x−1)²−4`, substitusi menghasilkan `a=1`; fungsi `(x−1)²−4`. Unik dalam kelas fungsi kuadrat. Konsisten.

Audit internal ini **bukan** verifikasi reviewer independen. Jawaban di atas hanya dalam dokumen audit internal, bukan HTML siswa.

## 4. Celah dan keputusan perbaikan
1. **Domain/kodomain/range:** sumber resmi menyebut ketiganya, tetapi C01 belum memberi tugas eksplisit untuk membedakan domain, kodomain, dan range. **MAJOR_CONTENT_GAP** untuk klaim unit mencakup keseluruhan sub-elemen Fungsi; tidak menghalangi draf parsial.
2. **Level penalaran:** latihan L02/T01 berpotensi sesuai, tetapi kedalaman dan rubrik harus diperiksa ahli.
3. **L03 translasi:** jangan mengklaim translasi grafik fungsi tercantum eksplisit sebagai subkompetensi Fungsi; pertahankan sebagai pengayaan internal sampai verifikasi.
4. **Representasi:** perlu grafik berlabel yang dapat diakses atau tabel titik yang ekuivalen sebelum uji siswa; draf C01 saat ini berbasis teks.
5. **Rubrik:** belum ada rubrik formal atau validasi independen; jangan beri skor keberhasilan.

## 5. Prioritas pengembangan berikut
**P03-C03:** perbaiki C01 secara substantif dengan kegiatan eksplisit domain–kodomain–range, representasi tabel–grafik–aljabar, dan rubrik awal yang dapat diaudit. Pisahkan pengayaan translasi dari cakupan inti. Setelah itu lakukan tes konsistensi konten dan review akademik independen sebelum pilot.

## 6. Pengendalian
Dua unit pilot SD/SMP dan empat SVG baseline tidak diubah. Reviewer SD/SMP belum ditunjuk; tidak ada undangan, sesi siswa, signoff, freeze, merge `main`, atau publikasi. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
