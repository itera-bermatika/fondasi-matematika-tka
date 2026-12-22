# P02-D — Penyimpanan progres lokal opsional
Tanggal: 23 Desember 2026
Status: implementasi branch pengembangan; **belum FROZEN**.

## Keputusan privasi
- **Opt-in eksplisit:** tidak ada penulisan ke localStorage sebelum tombol Aktifkan diklik.
- Hanya agregat `attempts` dan `correct` per ID unit-soal disimpan. Tidak menyimpan jawaban mentah, nama, email, atau data identitas.
- Penyimpanan terbatas pada browser dan perangkat saat ini; tanpa akun dan tanpa sinkronisasi.
- Tombol Hapus progres dan nonaktifkan menghapus key aplikasi.
- Jika storage diblokir/tidak tersedia, latihan tetap dapat digunakan tanpa penyimpanan.
- Data dapat hilang jika pengguna menghapus data browser, memakai mode privat, atau mengganti perangkat.
- Kunci dan format versi: `fondasi-tka-progress-v1`, `{version:1,enabled:true,records:{[id]:{attempts,correct}}}`.
- Tidak ada klaim penguasaan kompetensi berdasarkan hitungan sederhana ini.

## Uji otomatis
```bash
node --test tests/learning-progress.test.cjs
node --test tests/practice-engine.test.cjs
python3 scripts/validate_content.py
```
Kasus: opt-in default, enable, catat benar/salah, muat ulang, hapus, ID tidak valid, storage diblokir, data rusak, versi lama/tidak dikenal.

## Uji browser yang diperlukan
1. Sebelum opt-in: periksa localStorage tidak ada key aplikasi.
2. Aktifkan, jawab benar/salah, muat ulang halaman: agregat tetap tampil.
3. Hapus progres: key hilang dan status nonaktif.
4. Mode privat/storage diblokir: latihan tetap dapat digunakan.

## Batasan
Tidak ada login, penyimpanan server, ekspor progres, atau sinkronisasi perangkat. Keberhasilan CI dan pengujian browser belum diverifikasi.
