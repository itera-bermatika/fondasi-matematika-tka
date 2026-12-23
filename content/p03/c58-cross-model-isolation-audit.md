# P03-C58 — Audit Konsistensi Lintas Model

**Status: STATIC_AUDIT_AND_FIX_COMPLETE / BROWSER_RUN_PENDING / NO_GO**

## Temuan
Halaman pratinjau memilih konfigurasi linear, quadratic, atau rational berdasarkan query `unit`, memvalidasinya melalui C43, dan hanya memasang modul rasional di dalam cabang `selected==='rational'`. Teks HTML ini memberikan bukti struktur pemisahan, bukan bukti perilaku runtime.

Audit sumber menemukan bug lintas model pada handler `#hintButton`: penghitung `attempts` bertambah walaupun `#guideNote` kosong. Hal ini dapat melewati petunjuk pertama setelah siswa menulis pengamatan. Handler diperbaiki sehingga pengamatan kosong tidak mengonsumsi petunjuk, untuk ketiga model.

## Pengujian baru
`tests/p03/test_c58_cross_model_isolation.py`:
1. Identitas unit dan judul untuk linear/kuadrat/rasional.
2. Kontrol rasional tidak terpasang pada linear/kuadrat.
3. Petunjuk kosong tidak menghabiskan petunjuk pertama untuk setiap unit.
4. Isian formatif dan guided tidak terbawa ketika navigasi antarmodel.
5. Pemeriksaan kelengkapan tidak mengklaim kebenaran atau skor.

Suite ditambahkan ke `.github/workflows/p03-c51-rational-browser.yml` bersama C47/C51/C57.

## Bukti dan batasan
Pemeriksaan dilakukan terhadap sumber GitHub; **tidak ada klaim bahwa tes Playwright telah berjalan atau lulus**. Tidak ada perubahan ke branch main. Audit akademik independen, NVDA, dan uji perangkat tetap tertunda.

## Perintah eksekusi
```bash
python -m unittest discover -s tests/p03 -p 'test_c58_cross_model_isolation.py' -v
```

**Keputusan: DO_NOT_FREEZE / NO_GO.**
