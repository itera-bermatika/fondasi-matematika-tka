# P03-C61 — Audit Akademik Awal dan Kesiapan Aksesibilitas

**Keputusan: INTERNAL_PRE_REVIEW_COMPLETE / INDEPENDENT_REVIEW_PENDING / MANUAL_A11Y_PENDING / DO_NOT_FREEZE / NO_GO.**

## 1. Lingkup bukti
Audit statis dilakukan terhadap konfigurasi rasional C43, langkah penalaran C45, SVG C46, dan integrasi HTML C47 yang sebelumnya dibaca; bukan observasi pengguna, pengujian NVDA, atau persetujuan reviewer independen. Bukti CI sebelumnya: run PR 51448631578 pada SHA a109f63acafe: 33/33 browser tests PASS dan STRUCTURAL_GATE=PASS. Hasil tersebut tidak menilai seluruh isi 110 indikator TKA.

## 2. Pemeriksaan matematika awal (rasional)
| ID | Klaim yang diperiksa | Perhitungan/argumen | Hasil statis |
|---|---|---|---|
| M01 | f(x)=2/(x−1)+3, domain real | x≠1 karena penyebut tidak boleh nol | Konsisten |
| M02 | Contoh domain diskret {−1,0,2,3} | f(−1)=2; f(0)=1; f(2)=5; f(3)=4 | Konsisten |
| M03 | Range domain diskret | {1,2,4,5} | Konsisten |
| M04 | Kodomain real dan range diskret | Kodomain ℝ berbeda dari himpunan hasil pada domain diskret | Konsisten |
| M05 | Range pada domain real | y−3=2/(x−1)≠0; untuk setiap y≠3, x=1+2/(y−3) ada di domain | Konsisten |
| M06 | Asimtot x=1, y=3 | x→1 menyebabkan nilai tak terbatas dari sisi yang sesuai; |x|→∞ menghasilkan 3 | Konsisten |
| M07 | Parameter umum a/(x−h)+k, a≠0 | Domain ℝ\\{h}; range ℝ\\{k}; asimtot x=h, y=k | Konsisten |

**Catatan pedagogis:** Penjelasan tentang asimtot harus membedakan *garis asimtot* dari larangan nilai domain/range; khusus keluarga shifted reciprocal ini grafik tidak berpotongan dengan kedua asimtot. Jangan menggeneralisasi ke semua jenis fungsi. Instruksi C45 dan keterangan C46 sudah menyatakan domain tampilan grafik bukan domain fungsi. Audit reviewer perlu memeriksa apakah siswa memahami perbedaan domain diskret vs real saat beralih antara tabel contoh dan eksplorasi parameter.

## 3. Paket tugas reviewer akademik (belum ditandatangani)
Reviewer yang independen dari penulis diminta:
- Verifikasi setiap M01–M07 dengan pembuktian atau contoh penyangkal, serta koreksi bila ada.
- Periksa definisi domain, kodomain, range, asimtot, dan ketepatan penggunaan istilah matematika SMA.
- Periksa kejelasan tahapan investigasi: pengamatan → dugaan → alasan → verifikasi, tanpa klaim bahwa panjang teks adalah bukti kebenaran.
- Periksa kecocokan terhadap matriks asesmen resmi untuk indikator yang relevan, dengan tautan indikator dan sumber resmi; jangan menyimpulkan 110 indikator telah lolos dari sampel rasional.
- Isi nama reviewer, tanggal, referensi versi/SHA, temuan, tingkat keparahan, rekomendasi dan keputusan secara terpisah.

Format temuan: `ID | file:baris/elemen | klaim | bukti matematis | severity (critical/major/minor) | tindakan | penanggung jawab | status | reviewer | tanggal`.

## 4. Matriks uji aksesibilitas manual (belum dilaksanakan)
| ID | Skenario | Kriteria penerimaan | Bukti yang harus dicatat |
|---|---|---|---|
| A01 | Keyboard Tab/Shift+Tab pada linear, kuadrat, rasional | Semua tombol, tautan, slider, textarea, checkbox dapat dicapai; fokus terlihat | browser/OS, urutan fokus, tangkapan layar |
| A02 | Aktivasi Enter/Space dan slider panah | Aksi dapat dilakukan tanpa pointer; status berubah sesuai interaksi | langkah reproduksi dan hasil |
| A03 | Zoom 200% | Tidak ada konten/fungsi yang hilang atau terpotong, reflow sesuai WCAG 1.4.10 bila relevan | viewport, screenshot |
| A04 | Zoom 400% / viewport sempit | Tidak ada scrolling horizontal dua dimensi untuk konten utama, kecuali pengecualian yang sah seperti tabel | ukuran viewport, screenshot |
| A05 | NVDA + Edge, heading/landmark | Heading dan landmark dapat dinavigasi secara logis | versi NVDA/Edge, catatan pembacaan |
| A06 | NVDA, kontrol dan petunjuk | Label slider, tombol investigasi aria-pressed, textarea, role=status diumumkan tepat | urutan interaksi dan ucapan |
| A07 | NVDA, SVG dan tabel | Grafik memiliki nama/deskripsi; tabel menyampaikan caption/header; informasi domain/range tersedia sebagai teks | pembacaan aktual |
| A08 | Status kesalahan dan feedback | Pesan kesalahan dapat ditemukan dan diumumkan; tidak mengandalkan warna saja | langkah reproduksi |

**Temuan potensial untuk verifikasi:** C46 membangun ulang seluruh grafik termasuk kontrol viewport ketika parameter berubah, sehingga fokus keyboard pada slider viewport dapat hilang; perlu pengujian nyata. Selain itu, label slider C47 menyebut huruf parameter dan nilai melalui elemen output, tetapi pembacaan nilai dinamis oleh NVDA belum dibuktikan. Kedua hal ini **risiko yang belum dikonfirmasi**, bukan kegagalan uji.

## 5. Kriteria keputusan
- **Academic gate:** semua klaim yang dipublikasikan diverifikasi independen; critical/major ditutup dan ditinjau ulang.
- **Accessibility gate:** A01–A08 dilaksanakan pada browser/alat nyata, bukti tercatat, temuan critical/major ditutup.
- **Technical gate:** hasil CI untuk SHA final PASS.
- **Release gate:** ketiganya wajib lulus; PR tetap draft dan branch main tidak disentuh sampai persetujuan eksplisit.

**Tidak ada pengesahan akademik, klaim NVDA PASS, ataupun freeze pada C61.**
