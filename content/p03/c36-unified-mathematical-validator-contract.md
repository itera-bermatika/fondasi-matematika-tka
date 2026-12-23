# P03-C36 — Konsolidasi Validator Matematis dan Kontrak Unit Pembelajaran

**Status: IMPLEMENTED / CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Hasil
Menambahkan `assets/c36-unit-validator.js` sebagai facade `FondasiUnitValidator.validate(unit)` yang mengembalikan objek immutable `{ok,stage,reason}`. Urutan pemeriksaan: (1) identitas/topik/empat tahap pembelajaran melalui `FondasiLearning.configure`; (2) judul, eksplorasi, pertanyaan, petunjuk, dan tabel numerik; (3) kesesuaian model polinomial dengan tabel melalui `FondasiMathOracle`; (4) domain, kodomain, range melalui `FondasiSetOracle`. Alasan kegagalan diklasifikasikan menurut tahap; halaman tetap menampilkan pesan umum yang aman, bukan detail internal.

Template `c30-sma-multi-topic-template.html` kini hanya memanggil facade untuk validasi menyeluruh sebelum render. Oracle C33 dan C34 tetap modul terpisah; tidak ada perubahan rumus matematika pada C36. Konfigurasi linear/kuadrat lama tetap digunakan.

## Pengujian
Sembilan tes integrasi baru memeriksa dua unit valid, hasil immutable, klasifikasi kesalahan empat tahap, kegagalan pemuatan facade, ketiadaan API penskoran, dan penolakan topik tak dikenal. Workflow C36 menjalankan enam suite browser: C30 9 + C31 10 + C33 7 + C34 9 + C35 10 + C36 9 = **54 tes target**. Angka ini bukan hasil PASS sebelum CI selesai.

## Status baseline
Pada pemeriksaan awal tahap ini, workflow C35 run **51307022712** masih **QUEUED**. Hasil PASS C35 belum dikonfirmasi. PR #8 tetap draft.

## Batas
Facade memeriksa kelengkapan dan konsistensi konfigurasi numerik yang didukung, bukan kebenaran seluruh teks pedagogis atau jawaban siswa. Tidak ada scoring, persistensi, publikasi, merge, freeze, pilot siswa, review akademik independen, maupun perubahan main/baseline SD/SMP. Status **DO_NOT_FREEZE / NO_GO**.
