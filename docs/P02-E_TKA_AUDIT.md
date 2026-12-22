# P02-E — Audit awal dan pemetaan kerangka TKA
Tanggal: 23 Desember 2026
Status: **audit sumber awal selesai; review akademik dan pemetaan menyeluruh belum selesai**.
Cabang: `feature/p02-e-curriculum-audit`

## 1. Sumber primer
- SD: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sd/
- SMP: https://pusmendik.kemendikdasmen.go.id/tka/kerangka/smp/
- SMA (Matematika wajib): https://pusmendik.kemendikdasmen.go.id/tka/kerangka/sma/
- FAQ TKA: https://pusmendik.kemendikdasmen.go.id/tka/

Pemetaan ringkas yang dapat dibaca mesin: `content/tka-framework-map.json`.

## 2. Elemen yang tercantum pada kerangka resmi
| Jenjang | Elemen |
|---|---|
| SD | Bilangan; Geometri dan Pengukuran; Data |
| SMP | Bilangan; Aljabar; Geometri dan Pengukuran; Data dan Peluang |
| SMA Matematika wajib | Bilangan; Aljabar; Geometri dan Pengukuran; Data dan Peluang; Trigonometri |

**Penting:** SMA Matematika wajib berbeda dari mata pelajaran pilihan Matematika Lanjutan. Penggunaan label produk SD/SMP/SMA tidak boleh dianggap sebagai klaim bahwa semua materi sudah terpetakan.

## 3. Audit unit contoh
`demo-fractions` (SD) membahas penjumlahan pecahan, yang terdapat dalam cakupan Bilangan → Bilangan Rasional pada kerangka SD. Dengan demikian **kesesuaian topik awal** didukung oleh sumber primer. Namun:
- Soal `1/2 + 1/4` belum diperiksa sebagai representasi tingkat kognitif atau format TKA.
- Belum ada peninjau matematika dan TKA yang mengesahkan konten.
- `source_refs` di unit masih kosong, `status` tetap `draft`; tidak mengubah metadata menjadi reviewed/published hanya karena pemetaan topik.

## 4. Kesenjangan arsitektur
- P02-C saat ini menggunakan isian pecahan; FAQ resmi menyebut pilihan ganda biasa dan pilihan ganda kompleks. Latihan isian tetap berguna untuk pembelajaran formatif, tetapi tidak boleh dilabeli simulasi format resmi.
- Struktur domain/subdomain dalam katalog belum merupakan taksonomi final resmi.
- Pemetaan level kognitif dan konteks soal belum dilakukan per butir.

## 5. Gate sebelum P02-RC
1. Audit menyeluruh matriks kompetensi dan batasan tiap jenjang.
2. Review matematis/editorial setiap unit dan butir; nama reviewer dan tanggal tercatat.
3. Tandai aktivitas formatif vs simulasi format TKA dengan jelas.
4. Uji validasi data dan engine secara otomatis, serta uji browser nyata.
5. Audit aksesibilitas dan risiko privasi penyimpanan lokal.
6. Hanya setelah gate terpenuhi, pertimbangkan freeze v0.2.

## 6. Kesimpulan
P02-E menghasilkan sumber resmi, pemetaan elemen tingkat atas, dan catatan audit unit pertama. Ini **bukan** pengesahan keseluruhan konten, kurikulum, atau soal sebagai materi TKA tervalidasi.
