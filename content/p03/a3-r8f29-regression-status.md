# P03-A3-R8F29 — Automated integration and regression testing

**Status: TESTS_COMMITTED / CI_RESULT_PENDING / DO_NOT_FREEZE / NO_GO**

## Implementasi
- `tests/p03/test_r8f29_preview_regression.py`: 7 kelompok uji berbasis Python standard library.
- `.github/workflows/p03-r8f29-preview-regression.yml`: menjalankan uji pada push, pull request, dan workflow_dispatch.
- Target: `content/p03/a3-r8f28-student-learning-preview.html`.
- Baseline regresi: `content/p03/a3-r8f5-visual-test-harness.html` **tidak dimodifikasi**.

## Cakupan pengujian
1. Struktur HTML: ID unik, tautan navigasi SD/SMP, bahasa halaman.
2. Lima area jawaban memiliki label yang terhubung.
3. Aset gambar relatif benar-benar ada dan memiliki alt text.
4. Ekspresi matematika penting hadir dan kunci latihan L2 tidak ditulis sebagai persamaan jawaban.
5. Implementasi ekspor catatan lokal memiliki event handler, Blob, nama unduhan, dan revoke URL.
6. Empat gambar serta judul baseline visual tetap tersedia.
7. Hook aksesibilitas: skip link, fokus terlihat, status live, dan alternatif grid.

## Batas validasi
- Pemeriksaan **statis**, bukan simulasi browser atau pembaca layar. Keberadaan token JavaScript **tidak membuktikan** tombol unduh berhasil di browser.
- Tidak menguji screenshot responsif, 200%/400% native zoom, keyboard, NVDA, VoiceOver, ataupun pemahaman siswa.
- Tidak ada kunci jawaban rinci yang diterbitkan.
- Sesaat setelah workflow ditambahkan, query GitHub Actions untuk commit `1d350ff1696efdd77bcac337e0f4534b5f2cba4a` belum mengembalikan run push/PR; **jangan mengklaim CI PASS** sebelum run muncul dan log diperiksa.
- Jalankan lokal: `python -m unittest discover -s tests/p03 -p 'test_r8f29_preview_regression.py' -v`.

## Gate
- CI workflow baru harus PASS pada commit terkini.
- Jalankan browser integration tests untuk unduhan, navigasi, dan perilaku pada lebar 360/1280.
- Audit aksesibilitas manual tetap tertunda.
- Signoff akademik dan uji siswa belum dilakukan.
- **NO_GO / DO_NOT_FREEZE**; jangan merge `main` otomatis.
