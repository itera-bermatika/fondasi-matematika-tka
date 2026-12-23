# P03-C26 — Standardisasi Komponen Pembelajaran Fungsi Linear dan Kuadrat SMA

**Status: IMPLEMENTED / C26_CI_PENDING / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Baseline terverifikasi
GitHub Actions **P03 C24 linear functional validation**, run **51301165229**, pada commit `4b7410111f8a890084d68573387aadcd2724642f` selesai **SUCCESS: 11/11 tes Chromium PASS**. Ini merupakan baseline C25, bukan verifikasi otomatis C26.

## Implementasi C26
1. Menambahkan kontrak deklaratif `c26-shared-learning-component-contract.json` yang mendefinisikan empat tahap bersama: eksplorasi, guided learning, evaluasi formatif dugaan–bukti–revisi, dan refleksi. Kontrak memuat tiga kolom penalaran, empat kriteria refleksi, larangan skor/keputusan otomatis, dan daftar aturan matematis yang tetap spesifik topik.
2. Menyamakan navigasi laboratorium fungsi linear dengan empat tahap pada fungsi kuadrat. Navigasi memindahkan fokus keyboard dan mempertahankan catatan; tidak mengunci progres.
3. Menyamakan redaksi indikator refleksi fungsi linear dengan kerangka bersama.
4. Menambahkan dua tes browser fungsi linear untuk navigasi/fokus dan redaksi refleksi, serta empat tes statis kontrak bersama. Workflow CI khusus menguji kontrak lintas unit.

## Keputusan arsitektur
**Standardisasi kontrak, bukan penggabungan mesin matematika.** Kedua laboratorium tetap merupakan HTML mandiri yang dapat dibuka secara offline. Kontrak JSON merupakan spesifikasi bersama untuk pengembangan dan pengujian; prototipe tidak melakukan fetch JSON saat runtime, sehingga tidak memerlukan server dan tidak tergantung jaringan. Belum ada satu pustaka JavaScript runtime bersama; klaim bahwa kode kedua topik telah sepenuhnya direfaktor menjadi satu komponen akan tidak tepat.

Matematika tetap terpisah: linear `f(x)=mx+k` (gradien, intersep, range fungsi konstan); kuadrat (titik puncak, sumbu simetri, arah buka, range). Tidak boleh menerapkan heuristik miskonsepsi parabola pada garis linear tanpa validasi tersendiri.

## Pengujian
- Suite linear: target **13 tes Chromium** (11 baseline + 2).
- Kontrak bersama: **4 tes Python**.
- Total target **17 pemeriksaan baru/berjalan** untuk dua jalur CI; jangan menyatakan PASS sebelum kedua workflow selesai.
- Regresi kuadrat tetap ditangani workflow tersendiri; tidak ada perubahan kode kuadrat pada C26.

## Batas
Review akademik independen tetap ditunda sesuai keputusan pengguna. Belum ada uji siswa, NVDA manual, validasi psikometrik, atau persetujuan pilot. PR #8 tetap draft; tidak ada merge, freeze, publikasi, atau perubahan pada main dan baseline SD/SMP.
