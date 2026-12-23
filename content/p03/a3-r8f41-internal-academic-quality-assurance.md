# P03-A3-R8F41 — Internal Academic Quality Assurance

**Status: INTERNAL_SOURCE_REVIEW_COMPLETE / RUBRIC_REMEDIATED / INDEPENDENT_REVIEW_PENDING / DO_NOT_FREEZE / NO_GO**

## Ruang lingkup dan metode
Audit internal membandingkan langsung `a3-r8f27-student-pilot-lessons.md`, `a3-r8f27-pedagogical-review-and-release-gates.md`, temuan `a3-r8f32-academic-content-quality-gate.md`, dan protokol `a3-r8f35-independent-academic-review-form.md`. Pemeriksaan ini **bukan** pemberian skor oleh reviewer independen, pengujian siswa, atau pengujian NVDA.

## Matriks pemeriksaan berbasis sumber
| ID | Butir | Bukti yang diperiksa | Hasil internal / tindakan |
|---|---|---|---|
| IQA-SD-01 | Pecahan senilai | Naskah menyatakan `6/8=3/4`, `2/5=4/10`; keseluruhan dua model sama besar | Secara aritmetika benar; validasi visual perangkat dan pemahaman usia tetap terbuka |
| IQA-SD-02 | L2 | 12 petak, 9 diarsir; meminta uraian verbal, notasi, penyederhanaan, alasan faktor | Empat bukti berbeda sesuai rubrik SD pascaremediasi; penilaian keterpahaman belum dilakukan |
| IQA-SD-03 | T1 | 10 petak, 4 diarsir; meminta jumlah secara verbal, notasi dan alasan | Sejalan dengan rubrik empat bukti; reviewer tetap harus menguji validitas butir |
| IQA-SD-04 | Miskonsepsi | Teks melarang menyederhanakan dengan mengurangi pembilang dan penyebut dengan bilangan sama | Pengingat konseptual ada; uji miskonsepsi siswa belum ada |
| IQA-SMP-01 | Contoh | `2x+6=14`, operasi dua ruas dan substitusi | Langkah aljabar konsisten; bukan bukti validasi ahli |
| IQA-SMP-02 | Diagnosis | SMP-P1 meminta mengidentifikasi langkah keliru `2x+6=14` lalu `2x=14` | Variasi penalaran sudah ditambahkan R8F33 |
| IQA-SMP-03 | L1 | Soal **sudah memberikan** `3x+5=20`; rubrik sebelumnya memberi 1 poin menuliskan persamaan awal | **DEFECT RUBRIK**: diperbaiki dengan memisahkan operasi pengurangan dan pembagian, solusi, dan substitusi; tidak ada poin untuk menyalin soal |
| IQA-SMP-04 | T1 | Cerita empat kali bilangan ditambah 7 menghasilkan 31; siswa membangun persamaan | Rubrik T1 dipisahkan: pemodelan, operasi, solusi, verifikasi dan interpretasi |
| IQA-ALL-01 | Pemetaan TKA | R8F27 hanya mengklaim kesesuaian **topik** SD dan SMP pada sumber resmi | **Belum** terverifikasi kesesuaian indikator dan kedalaman kognitif oleh ahli |
| IQA-ALL-02 | Aksesibilitas | Alternatif nonvisual SD tersedia pada naskah; hasil NVDA sebelumnya belum diuji ulang | MANUAL_PENDING, tidak dapat dinyatakan PASS |

## Perubahan yang diterapkan
Rubrik SMP dalam `a3-r8f27-pedagogical-review-and-release-gates.md` dipecah menjadi **L1** dan **T1** masing-masing empat poin dengan bukti terpisah. Ini memperbaiki ketidaksesuaian antara instruksi L1 dan rubrik generik lama, tanpa memasukkan kunci numerik latihan ke halaman siswa.

## Daftar isu yang masih terbuka
1. **ACADEMIC_REVIEW_PENDING:** keakuratan konsep dan kesesuaian kompetensi memerlukan reviewer independen.
2. **AGE_APPROPRIATENESS_PENDING:** keterbacaan bahasa dan tingkat penalaran bagi siswa SD/SMP belum diuji.
3. **SMP_ASSESSMENT_BREADTH:** latihan utama masih struktur `ax+b=c` dengan bilangan positif; perlu keputusan ahli apakah variasi cukup.
4. **SD_WHOLE_COMPARISON:** soal eksplisit membandingkan keseluruhan berbeda belum dibuat; rekomendasi pengayaan R8F32 belum ditutup.
5. **ACCESSIBILITY_MANUAL_PENDING:** pengujian NVDA ditunda sesuai keputusan pengguna.
6. **STUDENT_TEST_PENDING:** belum ada bukti uji siswa.

## Gate
- Pemeriksaan sumber dan koreksi rubrik: **SELESAI SECARA INTERNAL**.
- Skor enam dimensi: **BELUM DINILAI**; tidak boleh diisi atas nama reviewer.
- Reviewer SD/SMP: **BELUM DITUNJUK** (penunjukan akan ditentukan sendiri oleh koordinator nanti).
- CI pada commit baru: **PERLU VERIFIKASI ULANG**; CI PASS lama tidak otomatis berlaku.
- PR #8: tetap **draft**; `main` tidak diubah.
- Keputusan: **DO_NOT_FREEZE / NO_GO**.
