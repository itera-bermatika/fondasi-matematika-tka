# P03-A3-R7A — Instrumen Review Akademik Formal

Status: **DRAFT FOR INDEPENDENT REVIEW — DO_NOT_FREEZE**. Berkas formulir CSV belum memuat persetujuan, tanda tangan, atau keputusan reviewer.

## Berkas
1. `a3-r7a-normative-review-form.csv` — 31 baris sub-elemen SD, SMP, SMA Wajib, dan SMA Lanjut.
2. `a3-r7a-prerequisite-review-form.csv` — 39 relasi terarah yang masih berupa usulan.

## Petunjuk review normatif
- Buka PDF resmi Perkaban 47/2025 untuk SD dan SMP atau Perkaban 45/2025 untuk SMA; cocokkan halaman tercetak pada formulir.
- Isikan **teks resmi kompetensi** dan **Batasan/Catatan** lengkap, atau tulis `NONE` hanya bila kolom resmi benar-benar tidak memuat batasan.
- Periksa ketepatan dan kelengkapan rumusan editorial, termasuk batasan; catat seluruh perbedaan dan usulan perbaikan.
- Pilih satu keputusan: `APPROVE`, `REVISE`, atau `REJECT`. Kolom kosong berarti **belum diperiksa**, bukan persetujuan diam-diam.
- Reviewer mengisi nama, afiliasi/peran, tanggal ISO, rujukan bukti, dan pernyataan atestasi sendiri. Pemeriksa kedua mengonfirmasi koreksi yang disengketakan.

## Petunjuk review relasi
- Tinjau apakah pengetahuan dari simpul asal diperlukan **secara universal** sebelum seluruh sub-elemen tujuan, atau hanya relevan untuk tujuan pembelajaran tertentu.
- Pilih: `KEEP_AS_OPTIONAL_CONCEPTUAL_BRIDGE`, `KEEP_AS_OPTIONAL_SUPPORT`, `REMOVE_GLOBAL_EDGE`, atau `REVISE_RELATION`.
- Catat alasan matematis, alternatif asesmen diagnostik tingkat unit, dan bukti. Usulan `access_blocking_requested_YN=Y` tidak memberi hak untuk memblokir akses; hal itu memerlukan keputusan terpisah dan pemeriksaan kebijakan.
- Kolom internal proposal tidak boleh dianggap sebagai keputusan reviewer.

## Aturan integritas dan signoff
- Jangan mengisi identitas atau atestasi reviewer secara otomatis. Tanda tangan/atestasi harus berasal dari reviewer yang benar-benar memeriksa sumber.
- Hindari mencantumkan informasi pribadi di repositori publik; untuk dokumen bertanda tangan, gunakan penyimpanan berizin dan cantumkan referensi bukti yang aman. Formulir publik dapat berisi status nonpersonal atau ID reviewer yang diotorisasi.
- Perubahan hasil review harus diaudit (reviewer, tanggal, sumber, keputusan, versi, dan perubahan). Keputusan `REVISE` harus ditindaklanjuti dan diverifikasi ulang.
- Tidak ada promosi status ke `FROZEN` hanya berdasarkan kelengkapan kolom atau pengujian CI. Pengesahan akademik adalah proses manusia dan harus disetujui secara eksplisit.

## Gate
- Cakupan sumber primer editorial: 31/31 tercatat; belum menggantikan pemeriksaan verbatim.
- Persetujuan normatif independen: 0/31.
- Persetujuan relasi independen: 0/39.
- Status: **DO_NOT_FREEZE**.
