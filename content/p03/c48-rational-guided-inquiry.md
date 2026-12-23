# P03-C48 — Investigasi Terpandu Transformasi Parameter Rasional

**Status: IMPLEMENTED_INTERNAL / TEST_PENDING / REVIEW_DEFERRED / DO_NOT_FREEZE / NO_GO**

## Tujuan
Memperluas C47 dengan investigasi tiga parameter fungsi f(x)=a/(x-h)+k, a≠0, menggunakan prinsip mengubah satu parameter setiap kali.

## Implementasi
- Modul `content/p03/assets/c48-rational-inquiry.js` terpasang pada pratinjau internal C47 khusus unit rasional.
- Tiga tab investigasi: a (orientasi dan asimtot), h (penyebut nol dan domain), k (asimtot horizontal dan range).
- Isian dugaan dan alasan, petunjuk bertahap, pemeriksaan kelengkapan teks non-skor.
- Pergantian investigasi menghapus isian sebelumnya, tanpa persistensi. Tidak ada penilaian otomatis terhadap kebenaran matematika.
- Materi linear/kuadrat tidak menampilkan panel C48.

## Invarian
- a tidak nol, domain R\\{h}, range R\\{k}, asimtot x=h dan y=k (dipertahankan dari C47).
- Petunjuk tidak langsung mengungkap jawaban final.
- Panel C48 tidak memodifikasi model C47; siswa menggeser slider C47 secara mandiri.

## Acceptance criteria / pengujian yang masih diperlukan
1. Tiga investigasi muncul pada unit rasional.
2. Investigasi lain mengosongkan jawaban dan umpan balik sebelumnya.
3. Petunjuk mensyaratkan pengamatan awal.
4. Umpan balik kelengkapan tidak mengklaim memeriksa kebenaran.
5. Unit linear dan kuadrat tetap tanpa panel.
6. Navigasi keyboard, fokus, kontras, reflow 320 px, dan screen reader diperiksa.
7. Uji regresi C43–C47 serta CI berhasil.

Belum ada bukti eksekusi pengujian otomatis atau review akademik independen untuk C48. Tidak ada perubahan main, merge, scoring, API, akun, maupun pilot siswa. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO.**
