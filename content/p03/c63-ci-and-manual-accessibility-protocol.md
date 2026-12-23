# P03-C63 — Verifikasi CI dan Protokol Audit Aksesibilitas

**Status: CI_QUEUED / MANUAL_BROWSER_UNAVAILABLE / NVDA_NOT_TESTED / DO_NOT_FREEZE / NO_GO**

## Bukti pada SHA ddb02019f108
GitHub Actions diperiksa pada SHA PR #8 `ddb02019f108fef7d32f3827d8f66801a594d172`:
- C51 push: run 51450330894 **queued**.
- C51 pull_request: run 51450345915 **queued**.
- C46 PR: run 51450345752 **queued**.
- C47 PR: run 51450345587 **queued**.
- C50 PR: run 51450345503 **queued**.

Tidak ada bukti PASS pada SHA C62 saat pemeriksaan. Hasil 33/33 dari C60 berlaku pada SHA lama `a109f63acafe`, tidak otomatis berlaku pada SHA ini.

## Pemeriksaan kode
C62 menambahkan `aria-describedby` pada slider parameter a,h,k dan viewport. Saat parameter diubah, C47 menyimpan nilai viewport dan status fokus, membuat ulang grafik, lalu mengembalikan nilai serta fokus ke slider pengganti. Perlu diperiksa bahwa pembaca layar mengumumkan rentang baru dan bahwa perubahan fokus tidak menimbulkan kehilangan konteks. Tidak ada klaim uji NVDA aktual.

## Keterbatasan browser
Upaya mengakses browser terhubung menghasilkan pesan `Browser access requires the originating browser context`; karena itu pengujian interaktif Edge/NVDA **tidak dijalankan** pada tahap ini.

## Protokol uji manual Edge + NVDA
1. Buka `content/p03/c47-rational-parameter-preview.html?unit=rational` melalui situs uji yang memuat semua assets. Catat URL, SHA, versi Edge, versi NVDA, resolusi, skala Windows.
2. Gunakan Tab/Shift+Tab dari awal halaman; catat fokus setiap link, tombol, textarea, slider, dan checkbox. Pastikan fokus terlihat.
3. Fokuskan slider a, h, k secara bergantian; gunakan panah kiri/kanan. Catat apakah NVDA mengumumkan nama, nilai saat ini, dan perubahan nilai. Coba a mendekati nol dan pastikan pesan penolakan dipahami.
4. Fokuskan slider `Rentang tampilan x`; ubah nilainya dengan panah. Ubah h melalui slider lain, kembali ke viewport dan pastikan nilai tampilan tetap tersimpan serta fokus dapat digunakan.
5. Gunakan navigasi heading/landmark NVDA; verifikasi urutan eksplorasi, guided learning, evaluasi formatif, refleksi.
6. Navigasikan tabel dengan perintah tabel NVDA; pastikan caption, header x/f(x), dan nilai tidak terdefinisi terbaca.
7. Navigasikan SVG; pastikan nama dan deskripsi grafik serta ringkasan domain/range/asimtot tersedia sebagai teks yang dapat dibaca.
8. Ulangi pada zoom 200% dan 400%, viewport sempit; catat clipping, overflow horizontal, serta kontrol yang tidak dapat dijangkau.
9. Ulangi pemeriksaan navigasi dasar pada `?unit=linear` dan `?unit=quadratic` untuk memastikan isolasi.

## Format bukti
`case_id | sha | browser_version | nvda_version | viewport | zoom | steps | expected | actual | pass/fail | screenshot_or_recording | severity | owner | reviewer | date`

## Gerbang
Selesaikan CI C46/C47/C50/C51 (termasuk C62); tutup masalah kritis/mayor; selesaikan uji Edge/NVDA dan review akademik independen sebelum keputusan freeze. PR #8 tetap draft dan `main` tidak diubah.
