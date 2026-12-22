# P02-RC-U1 — Penyempurnaan responsif dan aksesibilitas
Status: Implemented in feature branch; pending CI and browser acceptance. Not FROZEN.
Tanggal: 23 Desember 2026.

## Perubahan
- Menu mobile katalog dan halaman unit dengan `aria-expanded`, `aria-controls`, dan label navigasi.
- Menu menutup saat tautan dipilih, Escape ditekan, klik di luar menu, atau breakpoint berubah.
- Target sentuh minimum 44px pada kontrol utama.
- Indikator fokus keyboard, keterbacaan input 16px, grid satu kolom pada layar sempit.
- Pengaturan filter jenjang menjadi vertikal pada HP, serta pengamanan overflow teks.
- Tidak mengubah homepage v0.1 atau konten akademik.

## Uji penerimaan yang masih diperlukan
1. HP 320/360/390px: buka/tutup menu; pastikan tidak ada horizontal scroll.
2. Tablet 768/1024px dan desktop: tautan katalog/beranda tersedia.
3. Keyboard: Tab, Shift+Tab, Enter, Escape, fokus terlihat.
4. Zoom 200% dan 400%: konten tetap dapat diakses.
5. Tombol, filter, dan input nyaman disentuh.
6. Browser aktual Chrome/Edge/Firefox dan satu browser mobile bila tersedia.

## Gate
Workflow `P02-RC-U1 responsive checks` harus hijau, lalu pengujian browser manual harus disetujui sebelum merge ke `release/p02-rc`. Static checks bukan bukti kompatibilitas lintas perangkat.
