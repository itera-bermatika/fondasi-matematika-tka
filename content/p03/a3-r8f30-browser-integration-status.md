# P03-A3-R8F30 — Browser integration dan responsive validation

**Status: BROWSER_TESTS_COMMITTED / EXECUTION_PENDING / DO_NOT_FREEZE / NO_GO**

## Implementasi
- `tests/p03/test_r8f30_browser_integration.py`: pytest + Playwright Chromium.
- `.github/workflows/p03-r8f30-browser-integration.yml`: memasang Chromium, menjalankan HTTP server lokal, dan mengeksekusi browser tests pada push/PR/manual dispatch.
- Tidak mengubah HTML R8F28 atau baseline harness R8F5.

## Kasus pengujian
1. Viewport **360×780**: navigasi SD/SMP, pemuatan SVG, 5 isian, kesalahan JavaScript, dan overflow horizontal halaman.
2. Viewport **1280×800**: pemeriksaan yang sama.
3. Mengisi kelima isian, mengunduh berkas `.txt`, memeriksa nama dan isi berkas.
4. Memuat baseline R8F5 dan memverifikasi empat SVG termuat.
5. Navigasi keyboard: fokus awal pada skip link dan Enter menuju `#main`.

## Pelaksanaan
```bash
python -m pip install pytest playwright
python -m playwright install chromium
python -m http.server 8765 --bind 127.0.0.1
# terminal kedua
python -m pytest tests/p03/test_r8f30_browser_integration.py -v
```

## Bukti dan batasan
- Workflow ditambahkan pada commit `c37068c912438ae6ada80a1a3e5c29ddc0169fab`.
- Query GitHub Actions segera setelah commit tersebut belum mengembalikan run push atau pull_request; **belum ada bukti PASS**.
- Uji responsif di sini mencakup ukuran viewport, **bukan** native browser zoom 200%/400%, audit kontras, atau NVDA.
- Jika workflow gagal, perbaiki penyebabnya dan ulangi sebelum status PASS.
- Penilaian akademik independen, uji siswa, dan uji pembaca layar masih pending; pengujian NVDA manual tetap ditunda.
- Tidak ada merge `main`; **NO_GO / DO_NOT_FREEZE**.
