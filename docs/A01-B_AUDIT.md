# A01-B — Audit dan hardening MVP v0.1

Tanggal: 23 Desember 2026

## Ruang lingkup
- Memisahkan CSS dan JavaScript dari `index.html` agar mudah dipelihara.
- Mempertahankan perilaku navigasi, pemilihan jenjang, dan latihan.
- Menambah pemeriksaan regresi statis yang dapat dijalankan tanpa dependensi eksternal.

## Hasil pemeriksaan
- CSS dan JavaScript dipisahkan tanpa perubahan logika soal.
- Atribut `lang="id"`, viewport, skip link, label ARIA, dan `prefers-reduced-motion` dipertahankan.
- Belum ada uji browser nyata, audit WCAG menyeluruh, atau validasi konten terhadap kerangka TKA resmi.

## Pengujian manual sebelum freeze
1. Buka website pada HP, tablet, dan laptop; periksa horizontal scrolling dan menu mobile.
2. Pilih SD/SMP/SMA dan periksa perubahan peta materi dan latihan.
3. Pilih jawaban salah dan benar, periksa pembahasan, lalu ulangi.
4. Navigasikan halaman dengan keyboard, periksa fokus dan label tombol.
5. Periksa konsol browser dan network request untuk CSS/JS.

## Keputusan
**A01-B: implementasi refaktor selesai; baseline tetap Release Candidate (belum FROZEN)** sampai pengujian browser dan validasi konten selesai.
