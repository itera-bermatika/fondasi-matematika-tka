# P03-C24 — Unit Interaktif Fungsi Linear SMA

**Status: IMPLEMENTED / C24_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline dan koreksi C23
GitHub Actions run **51299816578** pada commit `b6ff1f46fe9269e0ef4a17134e3847aa4c05cb53` berakhir **FAILURE**. Penyebab: pengujian mengakses `learningUnits` langsung dari luar IIFE sehingga terjadi `ReferenceError`; 34 tes browser lain lulus. C24 memperbaiki pengujian agar membaca metadata DOM eksplisit (`data-learning-unit`, `data-learning-level`, `data-learning-topic`, dan jumlah langkah) yang diekspos dari dalam IIFE. Perubahan ini tidak membuka akses ke jawaban siswa.

## Implementasi baru
Berkas `content/p03/c24-sma-linear-interactive-lab.html` merupakan laboratorium mandiri tanpa server untuk **f(x)=mx+k**, gradien m ∈ [−4,4] dan intersep k ∈ [−5,5] pada interval 0,5. Grafik SVG membedakan domain real ℝ (garis kontinu) dan domain diskret {−2,−1,0,1,2} (lima titik). Kodomain selalu ℝ, sedangkan range:
- Domain ℝ dan m ≠ 0: ℝ.
- Domain ℝ dan m = 0: {k}.
- Domain diskret: himpunan nilai unik {mx+k : x ∈ {−2,−1,0,1,2}}.

Jendela grafik x∈[−5,5], y∈[−10,10] adalah viewport dan **tidak membatasi domain maupun range**. Tabel lima nilai menyediakan alternatif numerik.

Alur pedagogis:
1. Eksplorasi gradien dan titik potong y melalui slider, grafik, dan tabel.
2. Guided Learning dengan petunjuk bertingkat (tanpa diagnosis berbasis aturan parabola).
3. Evaluasi formatif dugaan–bukti–revisi.
4. Empat indikator refleksi diri yang tidak menghasilkan skor.

Tidak ada API, pelacakan, penyimpanan permanen, akun, kunci jawaban, atau verifikasi otomatis kebenaran argumen.

## Pengujian
Delapan tes browser baru: default, gradien nol, domain diskret/range, gradien negatif, bantuan bertingkat, evaluasi/refleksi, reset reload, dan reflow 320/375px. Workflow khusus `p03-c24-linear-functional-validation.yml` menjalankan Chromium. **Jangan klaim PASS sebelum CI selesai**.

## Keterlacakan cakupan
Audit C02 sebelumnya mencocokkan topik fungsi linear/kuadrat/rasional dan domain–kodomain–range serta representasinya pada matriks TKA SMA Matematika wajib: https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sma/matematika . Ini adalah kecocokan topik, **bukan validasi butir, kualitas instruksi, atau kesesuaian seluruh tingkat kognitif**.

## Gate
Review independen ditunda, bukan dihapus. Tidak ada pilot siswa, pengujian NVDA manual, merge, freeze, atau publikasi. PR #8 tetap draft; baseline SD/SMP tidak berubah.
