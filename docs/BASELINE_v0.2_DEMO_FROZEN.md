# BASELINE v0.2-demo — FROZEN (teknis)

Tanggal penetapan: 23 Desember 2026
Proyek: Fondasi Matematika TKA
Repositori: `itera-bermatika/fondasi-matematika-tka`
Branch baseline: `release/p02-rc`
Jenis keputusan: **FROZEN untuk baseline teknis demonstrasi, bukan rilis akademik TKA tervalidasi**.

## Dasar keputusan
Pemilik proyek memilih opsi A: membekukan baseline teknis `v0.2-demo` dengan batasan akademik terdokumentasi.

Pada commit integrasi P02-RC-U1 `ba9b901174f78ae6dc72823c9c05a8b34b72dc5e`, tiga workflow push GitHub Actions telah diverifikasi `completed/success`: `P02-RC integration gate`, `P02-RC-U1 responsive checks`, dan `P02-RC-U1 browser preview package`. Pengguna mengonfirmasi uji browser fungsional, navigasi, dan tampilan lintas perangkat; hasil tersebut bersifat user-reported, bukan laporan laboratorium multi-browser.

## Lingkup yang dibekukan
1. Katalog dan halaman unit berbasis JSON, termasuk filter SD/SMP/SMA dan empty state.
2. Satu unit demonstrasi SD, penjumlahan pecahan (`demo-fractions`).
3. Pemeriksaan jawaban pecahan ekuivalen, umpan balik dan pengulangan.
4. Progres belajar lokal opt-in, refresh, nonaktifkan dan hapus data.
5. Navigasi responsif untuk katalog/unit dan dukungan keyboard dasar.
6. Validator konten subset JSON Schema, tes Python/JavaScript dan CI integrasi.
7. Pemetaan kerangka TKA tingkat atas sebagai referensi pengembangan, **bukan** sertifikasi materi.

## Batasan wajib
- Unit `demo-fractions` tetap `status: draft`; `source_refs` kosong; reviewer matematika dan TKA belum ditetapkan.
- **Tidak ada soal atau unit yang diklaim telah disahkan sebagai TKA resmi.**
- Katalog hanya memiliki satu unit contoh SD; jenjang SMP/SMA belum memiliki unit pembelajaran.
- Latihan isian pecahan merupakan latihan formatif, **bukan simulasi format soal TKA resmi**.
- Validator hanya mengimplementasikan subset JSON Schema; belum ada pemeriksaan substansi akademik otomatis.
- Audit aksesibilitas WCAG, keamanan menyeluruh, privasi, zoom dan pengujian lintas browser/perangkat belum lengkap.
- Penyimpanan progres memakai browser localStorage secara opsional, tidak disinkronkan antardevice.

## Aturan freeze
- Perubahan fitur setelah baseline ini harus melalui branch dan gate regresi, dengan catatan perubahan.
- Perubahan konten tidak boleh menaikkan status `draft` menjadi `reviewed`/`published` tanpa bukti peninjau akademik.
- Freeze ini **tidak otomatis mengizinkan penggabungan ke `main` atau deployment publik**; publikasi memerlukan keputusan terpisah.
- Bila dipublikasikan sebagai demo, label demonstrasi dan batasan harus terlihat jelas.

## Gate tahap berikutnya
- Review matematika dan kesesuaian kerangka TKA per unit dan butir.
- Pengembangan format latihan dan simulasi TKA yang dibedakan secara eksplisit.
- Perluasan materi SD/SMP/SMA dengan provenance sumber.
- Uji browser, aksesibilitas, keamanan dan kebijakan privasi yang dapat diaudit.

## Jejak audit
- `docs/P02-RC_RELEASE_AUDIT.md`
- `docs/P02-E_TKA_AUDIT.md`
- `docs/P02-RC-U1_RESPONSIVE.md`
- PR #1 (`release/p02-rc` → `main`), PR #2 (U1, merged)
