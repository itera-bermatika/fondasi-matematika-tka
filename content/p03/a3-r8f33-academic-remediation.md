# P03-A3-R8F33 — Academic Remediation

**Status: P1_SOURCE_REMEDIATED / CI_RECHECK_PENDING / INDEPENDENT_REVIEW_PENDING / DO_NOT_FREEZE / NO_GO.**

## Perubahan yang diterapkan
1. **AQ-SD-06 (P1):** rubrik SD L2 dan T1 kini membedakan empat bukti: deskripsi jumlah bagian **dengan kata-kata**, notasi pecahan awal, penyederhanaan, dan penjelasan pembagian dengan faktor sama. Ditegaskan larangan menghitung bukti yang sama dua kali. Prompt HTML dan naskah disesuaikan.
2. **AQ-ALL-01 (P1):** tabel keterlacakan resmi-vs-internal dimasukkan ke rubrik R8F27. Kode SD-P01 dst. dan klasifikasi proses adalah **internal**, bukan kode TKA nasional. Sumber resmi Pusmendik SD/SMP dicantumkan; kesesuaian kompetensi secara menyeluruh tetap **PENDING**.
3. **AQ-SMP-04 (P2 dipercepat):** pertanyaan penalaran SMP-P01 kini memuat diagnosis langkah keliru `2x+6=14` lalu `2x=14`; siswa diminta menjelaskan kesalahan operasi sepihak dan perbaikannya. Tidak ada kunci latihan di halaman siswa.
4. **Sinkronisasi:** naskah R8F27 dan halaman R8F28 sama-sama diperbarui; lima textarea dan identitasnya tidak diubah agar ekspor catatan serta tes R8F29/R8F30 tetap kompatibel.

## Status temuan
| ID | Status | Bukti | Yang belum selesai |
|---|---|---|---|
| AQ-SD-06 | SOURCE_REMEDIATED | Rubrik + prompt latihan | Validasi ahli tentang independensi butir skor |
| AQ-ALL-01 | SOURCE_REMEDIATED_TOPIC_ONLY | Tabel keterlacakan | Verifikasi tingkat kompetensi/kognitif oleh ahli |
| AQ-SD-02 | SOURCE_CHECKED | Koordinat SVG sama panjang | Pemeriksaan visual aktual dan perangkat |
| AQ-SMP-04 | SOURCE_REMEDIATED | Diagnosis kesalahan SMP-P01 | Penilaian mutu butir oleh ahli |
| AQ-SD-05 | PENDING | Bahasa jenjang SD | Uji keterpahaman siswa |
| AQ-SMP-03 | PENDING | Variasi bentuk persamaan | Keputusan ahli atas kebutuhan variasi |
| Aksesibilitas | PENDING | Atribut sumber tersedia | NVDA ditunda, belum retest |

## Bukti yang diperlukan sebelum menutup gate
- CI R8F29 dan R8F30 dijalankan **ulang pada HEAD setelah perubahan R8F33**; hasil PASS R8F31 berlaku untuk commit sebelumnya, bukan otomatis untuk perubahan ini.
- Reviewer akademik independen untuk SD dan SMP menilai rubrik, akurasi, kedalaman dan cakupan; tidak ada skor yang dibuat otomatis.
- Pemeriksaan visual dan uji siswa masih tertunda.
- Jangan mengubah status **DO_NOT_FREEZE / NO_GO** atau merge ke `main`.

## Berkas yang diubah
- `content/p03/a3-r8f27-pedagogical-review-and-release-gates.md`
- `content/p03/a3-r8f27-student-pilot-lessons.md`
- `content/p03/a3-r8f28-student-learning-preview.html`
