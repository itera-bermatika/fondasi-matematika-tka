# P02-RC — Audit integrasi dan keputusan kesiapan rilis
Tanggal: 23 Desember 2026
Target: Fondasi Matematika TKA v0.2
Status: **RC — NOT READY TO FREEZE**

## Lingkup
P02-A validator JSON; P02-B katalog dan halaman unit; P02-C pemeriksa pecahan; P02-D penyimpanan progres lokal opt-in; P02-E pemetaan sumber awal. Semua dikembangkan di branch berantai dari v0.1 FROZEN. Tidak ada merge ke `main` saat dokumen ini dibuat.

## Temuan audit statis
| ID | Prioritas | Temuan | Tindak lanjut |
|---|---|---|---|
| RC-01 | Gate | CI per modul dan integrasi belum terkonfirmasi lulus pada commit RC | Jalankan `P02-RC integration gate` dan periksa log |
| RC-02 | Gate | Belum ada uji browser untuk katalog, latihan, opt-in, refresh, hapus, keyboard, dan mobile | Lakukan acceptance test di pratinjau branch |
| RC-03 | Gate konten | Pemetaan TKA hanya tingkat elemen; review akademik soal masih pending | Tetap label demonstrasi/draft, jangan klaim konten tervalidasi |
| RC-04 | Major | Katalog hanya satu unit SD, SMP/SMA masih empty state | Layak untuk pratinjau terbatas, belum layak klaim katalog komprehensif |
| RC-05 | Major | Validator skema hanya mendukung subset JSON Schema dan review bersifat metadata | Perkuat sebelum publikasi konten |
| RC-06 | Major | Engine latihan hanya isian bilangan bulat/pecahan; bukan format simulasi TKA | Pertahankan label latihan formatif |
| RC-07 | Major | Belum ada pengujian lintas browser, aksesibilitas komprehensif, atau audit keamanan mendalam | Uji sebelum rilis publik v0.2 |

## Gate otomatis
Workflow `.github/workflows/p02-rc.yml` menjalankan:
1. Python compile check
2. Validator konten
3. Seluruh unit test Python `test_*.py`
4. Smoke test v0.1
5. Syntax check seluruh JS
6. Unit test Node.js untuk mesin latihan dan progres

**Catatan:** Penambahan workflow bukan bukti pengujian lulus. Status lulus harus didukung GitHub Actions.

## Uji penerimaan manual
1. Buka katalog, filter SD/SMP/SMA; periksa empty state.
2. Buka unit `demo-fractions`; semua panel, langkah contoh dan pembahasan tampil.
3. Jawab `3/4`, `6/8`, `1/2`, `1/0`; periksa pesan, coba lagi.
4. Pastikan tidak ada data progres sebelum opt-in.
5. Aktifkan progres, kirim jawaban, refresh; hitungan bertahan.
6. Hapus progres; key lokal hilang dan latihan tetap dapat digunakan.
7. Periksa navigasi keyboard, zoom 200%, dan tampilan HP.
8. Pastikan tidak ada error konsol kritis.

## Keputusan RC
**HOLD / NOT FROZEN.** Rilis v0.2 ke `main` menunggu gate otomatis hijau dan persetujuan hasil uji manual. Bila rilis hanya memuat satu unit contoh, labelnya harus tegas sebagai pratinjau pembelajaran, bukan katalog TKA tervalidasi.

## Referensi
- `docs/BASELINE_v0.1_FROZEN.md`
- `docs/P02-A_VALIDATION.md`
- `docs/P02-B_LEARNING_UI.md`
- `docs/P02-C_PRACTICE_ENGINE.md`
- `docs/P02-D_LOCAL_PROGRESS.md`
- `docs/P02-E_TKA_AUDIT.md`
