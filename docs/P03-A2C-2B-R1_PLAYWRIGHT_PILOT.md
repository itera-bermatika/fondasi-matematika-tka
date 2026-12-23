# P03-A2C-2B-R1 — Pilot akuisisi bukti dengan Playwright

**Status: READY FOR LOCAL PILOT; NOT VALIDATED; NOT FROZEN.**

Skrip `scripts/p03_a2c2b_r1_capture.py` adalah prototipe *operator-assisted*, bukan pengambil soal yang sudah terbukti berhasil. Belum dijalankan pada sesi portal interaktif dalam pengembangan ini. Target awal lima indikator SD: **23, 5, 7, 8, 9**. Urutan mengutamakan pengecualian SD #23. Periksa hasil sebelum melanjutkan ke 24 pengecualian atau 110 soal.

## Instalasi di komputer Windows

1. Pastikan Python 3.10+ terpasang. Dari folder root repository jalankan `python -m pip install playwright`.
2. Jalankan `python -m playwright install chromium`.
3. Jalankan:
   ```powershell
   python scripts/p03_a2c2b_r1_capture.py --dataset sd-matematika --numbers 23,5,7,8,9
   ```
4. Pada browser Chromium yang terbuka, pilih jenjang **SD** dan mata pelajaran **Matematika** di portal resmi. Setelah tabel indikator benar terlihat, kembali ke terminal dan tekan Enter.
5. Skrip mencoba menemukan baris dengan nomor indikator, klik **Lihat Soal**, lalu menyimpan tangkapan layar penuh dan teks dialog jika ada. Tutup dialog secara manual dan tekan Enter untuk melanjutkan indikator berikutnya.
6. Periksa folder `p03-a2c2b-r1-local-evidence/`: berkas PNG, JSON, dan `manifest.json`. Unggah hanya paket hasil yang telah diperiksa dan disunting jika ada data pribadi.

## Batasan dan kriteria kelulusan pilot

- Tidak ada mekanisme untuk melewati CAPTCHA, login, pembatasan akses, atau rate limit.
- Jika portal mengubah struktur HTML, deteksi baris bisa gagal. Jika dialog tidak memiliki peran aksesibilitas `dialog`, teks soal mungkin tidak tertangkap; screenshot tetap perlu diperiksa.
- Teks JSON **bukan** bukti kelengkapan soal sampai dibandingkan dengan screenshot. Screenshot bisa memuat elemen halaman yang tidak relevan.
- **PASS** hanya jika minimal tiga dari lima nomor cocok dengan baris yang benar, screenshot menunjukkan soal lengkap, dan metadata sumber/nomor dapat diverifikasi manual. Jika tidak, **FAIL/NEEDS-ADAPTATION**, bukan klaim berhasil.
- Berkas bukti lokal tidak otomatis dikomit ke GitHub. Jangan menyimpan kredensial, cookies, HAR autentikasi, atau data pribadi.
- Setelah pilot lulus, perlu revisi skrip untuk pemilihan jenjang/mapel dan pengambilan banyak soal secara terukur. Hasil audit akademik tetap membutuhkan pemeriksaan kesesuaian isi dan reviewer independen.
