FONDASI MATEMATIKA TKA - PRATINJAU v0.2 RC

Paket ini untuk pengujian browser lokal. Tidak mengubah GitHub Pages publik.

WINDOWS:
1. Ekstrak seluruh isi ZIP ke folder biasa.
2. Pastikan Python 3 terpasang.
3. Klik dua kali start-preview.bat.
4. Browser akan membuka http://localhost:8765/catalog.html
5. Untuk menghentikan server, tutup jendela terminal atau tekan Ctrl+C.

MAC / LINUX:
1. Ekstrak ZIP dan buka Terminal pada folder hasil ekstraksi.
2. Jalankan: sh start-preview.sh
3. Buka http://localhost:8765/catalog.html
4. Tekan Ctrl+C untuk menghentikan server.

PENGUJIAN:
- Filter SD/SMP/SMA; jenjang tanpa materi harus memberi pesan.
- Pilih unit Penjumlahan Pecahan.
- Periksa konsep, contoh, latihan.
- Jawab 3/4 (benar), 6/8 (benar), 1/2 (salah), 1/0 (ditolak).
- Coba lagi.
- Pastikan progres tidak disimpan sebelum aktivasi.
- Aktifkan progres, jawab, refresh, kemudian hapus progres.
- Uji layar sempit dan navigasi keyboard.

CATATAN: localStorage bersifat per-origin. Progres localhost tidak sama dengan progres situs publik.
Jangan membuka unit.html langsung via file:// karena fetch JSON dapat diblokir browser.
Materi masih demonstrasi dan belum disahkan sebagai soal resmi TKA.
