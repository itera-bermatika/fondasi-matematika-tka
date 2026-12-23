# P03-C03 — Penyempurnaan Substantif Unit Fungsi Kuadrat SMA

**Status: CONTENT_REVISED / INTERNAL_MATH_CHECK_COMPLETE / ITEM_REVIEW_PENDING / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Perubahan yang benar-benar dilakukan
Memperbarui `content/p03/c01-sma-fungsi-kuadrat-draf-unit-pembelajaran.md` dengan:
1. Definisi presisi domain, kodomain, dan range untuk pemetaan `f:A→B`.
2. Kegiatan dua domain: diskret `A={0,1,2,3,4}` dan real `ℝ`, termasuk perubahan kodomain tanpa mengubah rumus.
3. Jembatan representasi aljabar–tabel–grafik, penekanan grafik domain diskret terdiri atas titik saja (bukan kurva kontinu), dan spesifikasi padanan aksesibel grafik.
4. Dua latihan inti baru L04 dan L05, tanpa kunci pada materi siswa.
5. Rubrik analitik **draf** empat dimensi 0–2 (maksimum 8 per butir), belum digunakan untuk memberi nilai.
6. Memisahkan L03 translasi sebagai **pengayaan internal**, dan menandai T01 memerlukan audit cakupan.

## Pemeriksaan matematis internal (kunci untuk pengembang/reviewer, bukan halaman siswa)
- Untuk `f(x)=x²−4x+3`, `A={0,1,2,3,4}`: tabel output `3,0,−1,0,3`; range `{−1,0,3}`; kodomain yang dideklarasikan `B={−1,0,1,2,3,4}`; bukan surjektif ke B.
- Untuk `F:ℝ→ℝ` dengan rumus sama, `(x−2)²−1≥−1`, sehingga range `[−1,∞)`, bukan `ℝ`. `G:ℝ→[−1,∞)` dengan rumus sama surjektif ke kodomainnya.
- L04: `u:D→K`, `D={−2,−1,0,1,2}`, `K={0,1,2,3,4,5}`, `u(x)=x²` menghasilkan `{0,1,4}`, tidak semua K; `U:ℝ→ℝ` memiliki range `[0,∞)`.
- L05: `v(x)=x²−2x` untuk input `−1,0,1,2,3` memberi output `3,0,−1,0,3`; sumbu simetri `x=1`; lima titik bukan grafik kontinu pada domain ℝ.
- Rubrik 8 poin bersifat usulan; relevansi kriteria per butir perlu dipastikan reviewer, bukan skor final.

## Audit risiko tersisa
| Risiko | Status | Tindakan |
|---|---|---|
| Kesalahan konsep domain/kodomain/range | Diperiksa internal | Reviewer independen memverifikasi |
| Representasi grafik | Instruksi sketsa dan padanan tabel tersedia, belum ada aset visual | Buat grafik berlabel aksesibel sebelum pilot |
| Kesesuaian butir dengan matriks SMA | Topic match, item alignment belum divalidasi | Review ahli |
| Kecocokan rubrik per butir | Rubrik draf, belum ditelaah | Audit/revisi sebelum asesmen |
| Pengayaan L03 dan T01 | Belum masuk cakupan inti | Pertahankan sebagai pengayaan/opsional |
| Pengujian siswa dan aksesibilitas | Belum dilakukan | Gate tetap tertutup |

## Kendali perubahan
Tidak menyentuh dua unit pilot SD/SMP, empat SVG baseline, register reviewer, maupun evidence siswa. Tidak ada reviewer yang ditunjuk, pilot, freeze, merge atau publikasi. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
