# P02-A — Kontrak data dan validator (v0.1 RC)

Tanggal: 23 Desember 2026
Cabang: `feature/p02-a-content-validation`
Status: Implemented, pending CI confirmation and review; **not FROZEN**.

## Kontrak
- Sumber skema: `content/schema/unit.schema.json` (JSON Schema Draft 2020-12).
- Data contoh: `content/examples/demo-fractions.json` berstatus `draft`, bukan materi TKA resmi.
- Validator: `scripts/validate_content.py`, Python 3 tanpa dependensi pihak ketiga.
- Validator mendukung keyword skema yang **saat ini dipakai**: `type`, `required`, `properties`, `additionalProperties: false`, `items`, `minItems`, `minLength`, `pattern`, dan `enum`. Ini **bukan** implementasi JSON Schema lengkap. Perubahan skema yang menambah keyword harus diikuti peningkatan validator atau penggantian dengan validator standar.

## Aturan publikasi
- `draft`: konten belum disetujui.
- `math-reviewed`: nama reviewer matematika dan tanggal wajib.
- `tka-reviewed` dan `published`: reviewer matematika, reviewer TKA, tanggal, dan minimal satu sumber wajib.
- **Penting:** pemeriksaan ini hanya memastikan metadata ada; tidak membuktikan sumber benar, reviewer benar-benar meninjau, atau soal matematis valid. Pemeriksaan manusia tetap wajib.

## Jalankan lokal
```bash
python3 scripts/validate_content.py
python3 -m unittest discover -s tests -p 'test_content.py'
python3 tests/smoke.py
```

## Gate P02-A
1. Data contoh lulus validator.
2. Sembilan uji positif/negatif lulus.
3. GitHub Actions berhasil pada branch pengembangan.
4. Review kesesuaian kontrak dan pengakuan batas validator.
5. Tidak ada perubahan website produksi sampai disetujui untuk merge.

## Catatan teknis
`source_refs` di skema belum memverifikasi domain URL, tanggal ISO, dan asal penerbit. Validasi semantik lintas topik dan pemeriksaan duplikasi ID lintas file akan dikembangkan sebelum konten dipublikasikan.
