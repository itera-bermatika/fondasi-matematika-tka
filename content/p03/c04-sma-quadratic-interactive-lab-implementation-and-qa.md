# P03-C04 — Visualisasi Interaktif Fungsi Kuadrat SMA

**Status: INTERACTIVE_PROTOTYPE_CREATED / STATIC_TESTS_ADDED_NOT_YET_RUN / MANUAL_BROWSER_QA_PENDING / UNREVIEWED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Implementasi
- Artefak mandiri: `content/p03/c04-sma-quadratic-interactive-lab.html`.
- Slider koefisien `a,b,c`; `a` dijaga tidak nol; reset ke `x²−4x+3`.
- SVG kurva, grid, sumbu, sumbu simetri, dan titik puncak diperbarui saat input berubah.
- Pilihan domain `ℝ` versus `{0,1,2,3,4}`: untuk domain diskret hanya lima titik, bukan kurva kontinu.
- Tabel nilai, range, kodomain, arah buka dan puncak diperbarui otomatis.
- Viewport grafik terbatas pada `x∈[−6,6]`, `y∈[−12,12]`; clipping tidak boleh disalahartikan sebagai batas domain/range.
- Navigasi keyboard, skip link, SVG title/desc, live region, tabel semantik, dan layout responsif; **belum diuji dengan screen reader/manual perangkat**.
- Tidak ada penyimpanan, permintaan jaringan, penilaian otomatis, atau kunci jawaban latihan.

## Pemeriksaan yang ditambahkan
`tests/p03/test_c04_quadratic_lab.py` memiliki enam uji statis: HTML mandiri, kontrol dan reaktivitas, pemisahan domain/kodomain/range, penjagaan a≠0 dan rumus puncak, markup aksesibilitas, serta status draf/no persistence. **Belum ada bukti eksekusi tes atau CI untuk commit ini**, sehingga tidak diklaim PASS.

## Skenario uji manual yang masih wajib
1. `a=1,b=−4,c=3`: puncak `(2,−1)`, sumbu `x=2`, range real `[−1,∞)`; tabel `3,0,−1,0,3`.
2. `a=−1,b=4,c=−3`: puncak `(2,1)`, membuka ke bawah, range real `(−∞,1]`.
3. `a=1,b=−4,c=3` domain diskret: hanya lima titik dan range `{−1,0,3}`, kodomain tetap `ℝ`.
4. `a` digeser ke nol: kontrol kembali ke nilai nonnol sebelumnya; tidak ada pembagian nol.
5. Perangkat sempit, keyboard-only, pembesaran 200%, serta pembacaan grafik dan perubahan parameter dengan teknologi bantu.
6. Pastikan grafik di luar viewport tidak mengubah rentang matematis yang ditampilkan.

## Lingkup dan batasan
Draf visualisasi ini terpisah dari HTML pilot SD/SMP, SVG baseline yang dibekukan, dan register reviewer. Belum ditautkan ke navigasi publik atau digunakan dalam sesi siswa. Alignment butir SMA dan rubrik C03 masih memerlukan review akademik independen. **DO_NOT_FREEZE / NO_GO**.
