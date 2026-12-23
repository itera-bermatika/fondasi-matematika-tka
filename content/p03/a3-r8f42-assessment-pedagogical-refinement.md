# P03-A3-R8F42 — Assessment Quality & Pedagogical Refinement

**Status: OPTIONAL_ENRICHMENT_IMPLEMENTED / INTERNAL_CHECK_COMPLETE / EXPERT_VALIDATION_PENDING / DO_NOT_FREEZE / NO_GO**

## Perubahan konten
| ID | Jenjang | Perubahan | Target penalaran | Ketentuan |
|---|---|---|---|---|
| SD-P03 | SD | Dua keseluruhan berbeda ukuran, masing-masing 2 dari 4 petak diarsir | Membedakan **nilai pecahan** dari **luas absolut**; pecahan sama tidak otomatis berarti luas daerah sama | Opsional; belum diskor |
| SMP-P02 | SMP | Persamaan `2(x+3)=x+11`; tanyakan apakah mengurangi `x` di kedua ruas sah | Prinsip operasi setara, distributivitas, variabel kedua ruas, verifikasi | Opsional; belum diskor |

Kedua pertanyaan ditambahkan ke `a3-r8f27-student-pilot-lessons.md` dan `a3-r8f28-student-learning-preview.html`. Tidak menampilkan kunci numerik latihan baru, tidak menambah field atau mengubah fungsi ekspor jawaban. Kolom transfer lama boleh digunakan untuk catatan pengayaan. Rubrik L2/T1 dan SMP-L1/T1 **tidak otomatis berlaku** untuk pengayaan ini.

## Audit risiko pedagogis
- **SD:** redaksi memisahkan 'luas daerah yang diarsir' dan 'pecahan dari keseluruhan', sehingga tidak menyamakan nilai rasio dengan luas absolut. Perlu uji apakah siswa memahami perbedaan tanpa diagram tambahan.
- **SMP:** operasi mengurangi `x` pada kedua ruas sah; penyelesaian memerlukan distributivitas dan operasi setara. Perlu penilaian ahli tentang tingkat kesulitan.
- **Asesmen:** soal tambahan adalah pengayaan nonwajib, **bukan** butir TKA resmi atau bukti ketercapaian kompetensi.
- **Aksesibilitas:** seluruh data soal tambahan disampaikan dalam teks; tetap memerlukan pemeriksaan manual dan uji teknologi bantu.
- **Keterlacakan:** kode SD-P03 dan SMP-P02 adalah kode **internal**, bukan indikator resmi.

## Pemeriksaan regresi yang wajib
1. R8F29 static preview regression.
2. R8F30 browser integration pada 360×780 dan 1280×800, keyboard dan ekspor.
3. R8F34 academic remediation regression.
4. Periksa lima textarea: `sd-l2`, `sd-t1`, `smp-p1`, `smp-l1`, `smp-t1`; nama ekspor `catatan-belajar-r8f28.txt`.
5. Jangan menyatakan CI PASS pada commit perubahan sebelum hasil Actions tersedia.

## Gate
- Penelaahan akademik independen belum dilakukan; penunjukan reviewer ditunda sampai koordinator menentukan.
- Uji siswa belum dilakukan; NVDA tetap ditunda.
- PR #8 tetap draft; `main` tidak berubah.
- **DO_NOT_FREEZE / NO_GO**.
