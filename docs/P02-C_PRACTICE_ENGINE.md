# P02-C — Mesin latihan dan umpan balik
Tanggal: 23 Desember 2026
Status: implementasi pada branch fitur, **belum FROZEN**.

## Cakupan
- Engine deterministik `PracticeEngine.evaluate(answer, expected)` untuk jawaban bilangan bulat atau pecahan.
- Pecahan senilai diterima melalui perkalian silang dengan `BigInt` (tanpa kesalahan floating point).
- Masukan kosong, desimal, ekspresi, dan penyebut nol ditolak dengan umpan balik.
- Formulir latihan memiliki label, pesan status, jawaban acuan dan langkah pembahasan **setelah** jawaban valid dikirim, serta tombol coba lagi.
- Konten dimasukkan dengan `textContent`, bukan HTML mentah; tidak ada data pribadi disimpan.
- Unit contoh masih berstatus `draft` dan bukan soal TKA resmi.

## Batasan
- Tipe jawaban yang didukung saat ini **hanya bilangan bulat dan pecahan**. Tidak mendukung pilihan ganda, aljabar simbolik, desimal, satuan, atau toleransi numerik.
- Jawaban acuan disimpan di JSON publik (wajar untuk latihan formatif; **bukan** mekanisme ujian aman).
- Hasil latihan tidak disimpan; P02-D akan membahas progres.
- Pengujian DOM/browser aktual dan pengujian CI masih perlu konfirmasi.

## Pengujian
```bash
node --test tests/practice-engine.test.cjs
python3 scripts/validate_content.py
python3 tests/smoke.py
```
Uji browser: kirim `3/4` (benar), `6/8` (benar senilai), `1/2` (salah), `1/0` (ditolak), kemudian klik **Coba lagi**.
