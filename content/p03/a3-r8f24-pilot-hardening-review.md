# P03-A3-R8F24 — Penuntasan dua unit percontohan (review pengembangan)

**Status: IN_PROGRESS / DO_NOT_FREEZE / NO_GO.** Berkas ini adalah catatan peninjauan implementasi, bukan pengesahan akademik atau hasil uji siswa.

## Ruang lingkup
- SD: pecahan senilai; contoh enam dari delapan petak; latihan dua belas petak dengan sembilan bertanda.
- SMP: persamaan linear satu variabel melalui operasi setara.
- Pratinjau: `content/p03/a3-r8f5-visual-test-harness.html`; aset SVG berada di `content/p03/assets/`.

## Audit implementasi berbasis sumber halaman (pemeriksaan statis)
| ID | Kriteria | Hasil | Bukti/catatan |
|---|---|---|---|
| R24-01 | Pecahan senilai 6/8 = 3/4 | SOURCE_PRESENT | Penjelasan teks dan diagram pecahan pada panel SD. |
| R24-02 | Pecahan senilai 2/5 = 4/10 | SOURCE_PRESENT | Penjelasan teks dan diagram pecahan pada panel SD. |
| R24-03 | Contoh 6 dari 8 petak | SOURCE_PRESENT | Teks menyebut enam diarsir dan dua tidak. |
| R24-04 | Latihan 9 dari 12 petak tanpa jawaban sederhana | SOURCE_PRESENT | Instruksi meminta siswa menentukan pecahan dan menyederhanakan; jawaban tidak diberikan dalam teks. |
| R24-05 | Persamaan SMP mempertahankan operasi setara | SOURCE_PRESENT | 2x + 6 = 14 → 2x = 8 → x = 4, dengan penjelasan operasi di kedua ruas. |
| R24-06 | Label pembacaan pecahan | REMEDIATED_NOT_RETESTED | `role="math"` dan `aria-label` berbahasa Indonesia ditambahkan; efektivitas NVDA belum diverifikasi. |
| R24-07 | Navigasi keyboard | USER_REPORTED_PASS | K01–K05 dilaporkan lulus; bukti ada di `a3-r8f23-device-audit-session-sheet.md`. |
| R24-08 | Kelengkapan audit pembaca layar | INCOMPLETE | S01 PASS, S02 FAIL sebelum remediasi, S03–S05 belum diuji. |
| R24-09 | Kesesuaian terhadap matriks resmi per jenjang | PENDING_INDEPENDENT_REVIEW | Perlu verifikasi indikator, level kognitif, dan keterlacakan dokumen sumber resmi; keberadaan contoh tidak membuktikan alignment. |
| R24-10 | Kualitas pedagogis dan validasi ahli | PENDING | Telaah independen, bahasa sesuai usia, miskonsepsi, dan uji siswa belum dilakukan. |

## Perhitungan dan pemeriksaan konsep (belum pengesahan akademik)
- 6/8 = 3/4 karena pembilang dan penyebut dibagi 2.
- 2/5 = 4/10 karena pembilang dan penyebut dikali 2.
- 9/12 dapat disederhanakan menjadi 3/4; **jangan menampilkan hasil ini dalam panel latihan L2**.
- 2x + 6 = 14 → 2x = 8 (kurangi 6 di kedua ruas) → x = 4 (bagi 2 di kedua ruas). Substitusi: 2(4) + 6 = 14.

## Bukti otomatis
- Setelah perubahan aksesibilitas, commit `68303bf6b33608e6085c5abd880d43aaea91148d` memiliki 6 workflow `push` dan 10 workflow `pull_request` yang dilaporkan GitHub Actions selesai dengan `success`.
- Ini adalah **status workflow**, bukan verifikasi langsung terhadap hasil ucapan NVDA, pemahaman siswa, atau validasi akademik. Detail assertion dan artefak terbaru belum ditelaah satu per satu.

## Pekerjaan berikutnya dan kriteria gate
1. Tinjau kembali pengucapan pecahan dengan NVDA pada versi yang sudah diperbaiki; jangan ubah S02 menjadi PASS sebelum diuji.
2. Selesaikan Z01–Z06 dan S03–S05 yang masih tertunda sesuai lembar audit; jangan menandai pemeriksaan yang belum dilakukan sebagai lulus.
3. Cocokkan setiap unit dengan kompetensi/indikator resmi dalam matriks asesmen yang sudah diarsipkan proyek; dokumentasikan referensi dan reviewer.
4. Telaah matematis, pedagogis, dan desain asesmen oleh penelaah independen; catat keputusan dan perbaikan.
5. Lakukan uji coba terbatas dengan siswa dengan persetujuan yang sesuai dan tanpa menyimpan identitas peserta dalam repo publik.
6. Hanya setelah semua gate terpenuhi, ajukan keputusan freeze dan publikasi secara terpisah. Jangan merge ke `main` secara otomatis.
