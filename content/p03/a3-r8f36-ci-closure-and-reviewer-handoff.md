# P03-A3-R8F36 — CI Closure & Reviewer Handoff

**Status: CI_FIX_COMMITTED / CI_RECHECK_PENDING / REVIEW_PACKET_READY / NO_SIGNOFF / DO_NOT_FREEZE / NO_GO**

## A. Diagnosis dan perbaikan CI
- Pada HEAD R8F35 `b3bb35f7abdd4447f1b92afeb20afa24488a59e6`, workflow R8F34 gagal:
  - push run https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51281799455
  - PR run https://github.com/itera-bermatika/fondasi-matematika-tka/actions/runs/51281810755
- Log push menunjukkan **4 dari 5** pemeriksaan lulus; `test_smp_diagnosis_synchronized` gagal karena regex literal memakai **dua** backslash dalam raw string (`r"2x\\\\s*=\\\\s*14"` dalam representasi teks), sehingga mencocokkan backslash, bukan whitespace.
- Perbaikan pada `tests/p03/test_r8f34_post_remediation.py`: gunakan pola Python `r"2x\\s*=\\s*14"` (satu backslash sebelum `s` dalam isi file), untuk mencocokkan variasi spasi dalam `2x=14`.
- Commit perbaikan: `ac3a97b0a93ed2d70ef7afe6797c2d5f38ab7715`.
- Ini **defect pengujian**, bukan defect matematika atau antarmuka siswa. Hasil CI untuk commit perbaikan perlu diperiksa setelah run selesai; jangan klaim PASS sebelum tersedia bukti.

## B. Paket handoff reviewer
| Artefak | Tujuan |
|---|---|
| `a3-r8f25-academic-traceability-and-pedagogical-audit.md` | Acuan pemetaan resmi dan rubrik enam dimensi |
| `a3-r8f27-student-pilot-lessons.md` | Naskah materi dan soal |
| `a3-r8f27-pedagogical-review-and-release-gates.md` | Kriteria asesmen dan pemetaan internal |
| `a3-r8f28-student-learning-preview.html` | Halaman aktual yang ditelaah |
| `a3-r8f32-academic-content-quality-gate.md` | Daftar temuan dan risiko |
| `a3-r8f33-academic-remediation.md` | Bukti perubahan remediasi |
| `a3-r8f34-post-remediation-verification.md` | Riwayat pengujian pascaperbaikan |
| `a3-r8f35-independent-academic-review-form.md` | **Formulir penilaian yang diisi reviewer** |

### Prosedur serah-terima
1. Tetapkan satu reviewer kompeten untuk SD dan satu untuk SMP; dapat lebih dari satu bila diperlukan.
2. Berikan tautan PR #8 dan **SHA commit konten yang sama** untuk semua reviewer.
3. Reviewer mengisi formulir R8F35 untuk unit masing-masing, termasuk skor, sumber bukti, daftar temuan, tanggal, dan keputusan.
4. Temuan mayor dikembalikan ke cabang pengembangan; perbaikan wajib diuji ulang dan dikonfirmasi reviewer.
5. Tidak ada persetujuan otomatis; tanda tangan/signoff hanya dari reviewer nyata.

## C. Gate
- Reviewer: **BELUM DITUNJUK**.
- Skor dan persetujuan independen: **BELUM ADA**.
- Uji siswa: **BELUM DILAKUKAN**.
- Aksesibilitas manual/NVDA: **DITUNDA** sesuai keputusan pengguna.
- PR #8: **DRAFT**; `main` tidak diubah.
- Freeze/publikasi: **DO_NOT_FREEZE / NO_GO**.
