# P03-A3-R8F27 — Rencana telaah pedagogis, asesmen dan gate rilis

**Status: CONTENT_DRAFT_READY_FOR_REVIEW / NO_GO / DO_NOT_FREEZE.**

## Dasar
- Implementasi visual: `a3-r8f5-visual-test-harness.html`.
- Pemetaan awal: `a3-r8f25-academic-traceability-and-pedagogical-audit.md`.
- Draf naskah pembelajaran: `a3-r8f27-student-pilot-lessons.md`.
- Topik SD dan SMP dicocokkan pada level cakupan topik matriks Pusmendik dalam R8F26. Ini **bukan** validasi keseluruhan indikator kompetensi.

## Matriks rancangan pembelajaran dan asesmen
| ID | Unit | Sasaran operasional internal | Bukti aktivitas | Kriteria jawaban yang dinilai | Status |
|---|---|---|---|---|---|
| SD-P01 | SD | Menghubungkan model luas dengan pecahan senilai | Dua persegi panjang sama besar | Keseluruhan sama, bagian sama luas, nilai setara | DRAFT |
| SD-P02 | SD | Menjelaskan perkalian/pembagian pembilang dan penyebut dengan faktor sama | Penjelasan dan contoh | Operasi benar, faktor bukan nol, nilai tidak berubah | DRAFT |
| SD-C01 | SD | Membaca model 6 dari 8 petak | Contoh terbimbing | Menghubungkan jumlah diarsir dan total dengan notasi | DRAFT |
| SD-L02 | SD | Menyederhanakan pecahan dari 9/12 petak | Latihan mandiri L2 | Pecahan awal, bentuk sederhana, alasan faktor | DRAFT |
| SD-T01 | SD | Transfer ke model 4 dari 10 petak | Latihan transfer | Notasi, penyederhanaan, alasan | DRAFT |
| SMP-E01 | SMP | Menerapkan operasi setara | Contoh 2x + 6 = 14 | Operasi sama pada kedua ruas, solusi, substitusi | DRAFT |
| SMP-P01 | SMP | Menjelaskan prinsip kesetaraan dan mendiagnosis operasi sepihak | Pertanyaan alasan pengurangan 6 dan langkah keliru 2x+6=14 → 2x=14 | Menemukan operasi yang tidak dilakukan pada kedua ruas dan menjelaskan perbaikan | DRAFT |
| SMP-L01 | SMP | Menyelesaikan persamaan berbeda | Latihan 3x + 5 = 20 | Langkah operasi, hasil, pemeriksaan | DRAFT |
| SMP-T01 | SMP | Memodelkan situasi sederhana | Soal cerita 4 kali bilangan + 7 = 31 | Pemodelan, solusi, verifikasi | DRAFT |

## Rubrik generik latihan mandiri — untuk penelaah, bukan kunci siswa
**SD L2 / SD T1 (total 4 poin):**
- 1 poin: menyebutkan **secara verbal/tertulis dengan kata-kata** jumlah bagian diarsir dan total bagian, misalnya '... diarsir dari ... bagian sama luas'. **Tidak diberikan** bila hanya ada notasi pecahan tanpa uraian jumlah bagian.
- 1 poin: menuliskan notasi pecahan awal dengan pembilang/penyebut yang benar. **Tidak diberikan** hanya karena uraian jumlah bagian pada kriteria pertama benar.
- 1 poin: menuliskan bentuk pecahan paling sederhana yang benar.
- 1 poin: menjelaskan **pembagian pembilang dan penyebut oleh faktor sama** dan mengapa nilainya tetap; tidak cukup hanya menuliskan hasil akhir.

Setiap poin memerlukan **bukti jawaban berbeda**. Jika satu bukti hanya memenuhi satu kriteria, jangan memberikan skor ganda. Kriteria ini adalah rancangan internal dan masih menunggu validasi ahli.

**SMP L1 (total 4 poin; persamaan sudah diberikan dalam soal):**
- 1 poin: menunjukkan operasi pengurangan yang sama dan sah pada **kedua ruas**, bukan sekadar menyalin persamaan awal.
- 1 poin: menunjukkan operasi pembagian yang sama dan sah pada **kedua ruas** dengan pembagi bukan nol.
- 1 poin: memperoleh nilai variabel yang memenuhi persamaan.
- 1 poin: memverifikasi nilai tersebut melalui substitusi pada **persamaan awal**.

**SMP T1 (total 4 poin; persamaan harus dimodelkan dari cerita):**
- 1 poin: mendefinisikan variabel dan membentuk persamaan awal yang sesuai dengan cerita.
- 1 poin: menunjukkan operasi yang sama dan sah pada kedua ruas dalam penyelesaian.
- 1 poin: memperoleh nilai variabel yang memenuhi model.
- 1 poin: memverifikasi melalui substitusi pada model dan menafsirkan hasil dalam konteks cerita.

**Aturan penskoran SMP:** tiap poin menilai bukti yang berbeda; menyalin persamaan yang sudah diberikan pada L1 tidak menghasilkan poin. Rubrik ini adalah rancangan internal yang masih memerlukan penelaahan ahli.

**Catatan keamanan konten:** rubrik umum ini tidak mencantumkan kunci numerik latihan. Jika repositori publik, kunci lengkap harus berada di penyimpanan privat guru; memisahkan ke berkas lain dalam repo publik **tidak cukup** untuk mencegah bocoran.

## Keterlacakan cakupan resmi vs indikator internal

| Butir internal | Cakupan resmi yang dirujuk | Sumber primer | Klasifikasi proses (internal, bukan kode TKA resmi) |
|---|---|---|---|
| SD-P01, SD-P02, SD-C01, SD-L02, SD-T01 | Bilangan → Bilangan Rasional → pecahan senilai menggunakan gambar dan simbol matematika | https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/sd/matematika | Pemahaman representasi, penerapan, dan alasan kesetaraan |
| SMP-E01, SMP-P01, SMP-L01, SMP-T01 | Aljabar → Persamaan dan Pertidaksamaan Linier → persamaan linear satu variabel | https://pusmendik.kemdikbud.go.id/tka/tka/view/mata-pelajaran-wajib/smp | Penerapan operasi setara, diagnosis kesalahan, pemodelan |

**Penting:** Rumusan sasaran dan kode butir di atas merupakan **kode internal proyek**, bukan kode kompetensi resmi. Pemetaan baru menunjukkan kesesuaian **topik**; kesesuaian kedalaman asesmen, level kognitif, dan tuntutan TKA belum disahkan ahli.

## Daftar telaah independen
- [ ] Kesetaraan luas keseluruhan terlihat jelas pada diagram SD.
- [ ] Urutan konkret → visual → simbol → alasan → latihan dapat dipahami pada jenjang SD.
- [ ] Notasi `6/8`, `3/4`, `2/5`, `4/10` konsisten pada teks dan SVG.
- [ ] Instruksi SD tidak menyamakan penyederhanaan dengan pengurangan.
- [ ] Operasi pada dua ruas persamaan SMP dijelaskan secara matematis.
- [ ] Latihan mandiri berbeda dari contoh, memiliki satu target jelas, dan dapat dinilai.
- [ ] Teks alternatif menyampaikan data gambar tanpa mengungkap hasil yang harus dicari siswa.
- [ ] Kompetensi, indikator dan level proses kognitif ditinjau dengan acuan resmi serta reviewer.
- [ ] Versi yang diujikan siswa cocok dengan versi yang diaudit.
- [ ] Semua temuan mayor aksesibilitas diselesaikan dan diuji ulang.

## Keputusan tahap
Draf pembelajaran dan rancangan rubrik tersedia. **Belum** ada pengujian langsung kepada siswa, penelaahan ahli, atau retest NVDA. Tidak ada dasar untuk mengubah status publikasi menjadi GO.
