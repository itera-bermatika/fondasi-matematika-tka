# P03-C57 — Regresi Fungsi Rasional dan Audit Perilaku Pembelajaran

**Status: TESTS_AUTHORED_NOT_EXECUTED / DO_NOT_FREEZE / NO_GO.**

## Ruang lingkup
Pengujian Playwright baru `tests/p03/test_c57_rational_regression.py` memuat tujuh kasus:
1. Permintaan petunjuk saat pengamatan kosong (termasuk klik berulang) tidak menghabiskan petunjuk pertama.
2. Berpindah investigasi mereset urutan petunjuk.
3. Mengubah h memindahkan pengecualian domain, bukan range.
4. Mengubah k memindahkan pengecualian range, bukan domain.
5. Mengubah tanda a tidak menggeser asimtot.
6. Struktur kontrol: group berlabel, label textarea, button type, aria-pressed dan role=status.
7. Tombol simpan baseline dapat diaktifkan dengan keyboard Enter.

Workflow `.github/workflows/p03-c51-rational-browser.yml` sekarang menjalankan suite C57 setelah C47 dan C51, serta memicu run ketika berkas C57 berubah.

## Pemeriksaan matematis statis
Untuk f(x)=a/(x-h)+k dengan a≠0, domain R\\{h}, range R\\{k}, asimtot x=h dan y=k. Tanda a menentukan orientasi relatif terhadap asimtot, tetapi tidak mengubah keduanya. Logika C47/C49 yang dibaca sejalan dengan sifat ini. Hal ini belum menggantikan verifikasi browser ataupun review pakar independen.

## Batasan bukti
Suite baru **belum dijalankan** di Chromium atau lokal. Status GitHub Actions sebelumnya queued. Pemeriksaan elemen aksesibilitas dalam DOM tidak menggantikan uji NVDA, zoom 200%/400%, maupun uji keyboard menyeluruh.

## Cara menjalankan
```bash
python -m pip install playwright==1.58.0
python -m playwright install chromium
python -m unittest discover -s tests/p03 -p 'test_c57_rational_regression.py' -v
```

Tidak ada perubahan pada `main`, PR #8 tetap draft. **NO_GO** sampai ada hasil pengujian aktual, review akademik, dan audit aksesibilitas.
