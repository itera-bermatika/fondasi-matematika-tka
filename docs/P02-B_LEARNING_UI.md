# P02-B — Katalog dan halaman unit pembelajaran
Tanggal: 23 Desember 2026
Status: implementasi branch pengembangan; **belum FROZEN**.

## Implementasi
- `catalog.html`: daftar unit, filter jenjang, status pemuatan dan empty state.
- `unit.html?id=demo-fractions`: tujuan, prasyarat, konsep, intuisi, miskonsepsi, contoh langkah bertahap dan latihan demonstrasi.
- `assets/js/learning.js`: pemuatan JSON melalui `fetch` menggunakan allowlist path; semua teks konten ditampilkan dengan `textContent`, bukan `innerHTML`.
- `assets/css/learning.css`: tampilan responsif dan aksesibilitas dasar.
- Materi berstatus `draft` diberi peringatan eksplisit; tidak dipromosikan sebagai soal resmi TKA.

## Cara uji pada GitHub Pages
Karena branch fitur belum digabungkan ke `main`, halaman belum tampil pada website publik. Uji setelah deployment pratinjau/merge:
1. Buka `catalog.html`, filter SD/SMP/SMA; jenjang tanpa konten harus menampilkan empty state.
2. Buka unit pecahan, periksa setiap panel dan `details` contoh.
3. Buka `unit.html?id=tidak-ada`; harus muncul pesan unit tidak ditemukan.
4. Putuskan koneksi/ubah path pada lingkungan pengujian untuk memeriksa pesan gagal memuat.
5. Uji keyboard dan lebar layar mobile.

## Batasan
Belum ada mesin penilaian interaktif P02-C, penyimpanan progres P02-D, validasi kurikulum P02-E, atau pengujian browser otomatis. Data contoh tetap draft. Website v0.1 produksi tidak berubah.
