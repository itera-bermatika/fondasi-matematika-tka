# P03-C42 — Verifikasi Gate Terpadu dan Prototipe Unit Fungsi Rasional

**Status: C41_GATE_QUEUED / RATIONAL_PROTOTYPE_ONLY / REVIEW_DEFERRED / NOT_FOR_STUDENT_PILOT / DO_NOT_FREEZE / NO_GO**

## Audit gate C41
GitHub Actions run **51311194337** memiliki dua job: `browser-regression` job **158510499336** dan `math-smoke` job **158510500304**. Keduanya masih **QUEUED** pada pemeriksaan C42. Dengan demikian belum ada bukti 72/72 PASS pada satu SHA. C35–C38 sukses pada SHA historis masing-masing, sebagaimana dicatat C41.

## Perancangan materi berikutnya: fungsi rasional
Untuk melanjutkan cakupan fungsi dalam matriks TKA SMA matematika wajib, dipilih **prototipe fungsi rasional** yang sempit:
\[
f(x)=\frac{a}{x-h}+k,\quad a\ne0.
\]
- Domain real: \(\mathbb R\setminus\{h\}\).
- Kodomain: \(\mathbb R\).
- Range real: \(\mathbb R\setminus\{k\}\).
- Asimtot tegak: \(x=h\); asimtot datar: \(y=k\). Asimtot tidak berarti titik terlarang untuk semua jenis fungsi rasional; aturan ini berlaku khusus model di atas.
- Contoh: \(f(x)=2/(x-1)+3\); domain diskret \(\{-1,0,2,3\}\); tabel \((-1,2),(0,1),(2,5),(3,4)\); range diskret \(\{1,2,4,5\}\). Domain real mengecualikan 1, range real mengecualikan 3.

## Implementasi terisolasi
- `assets/c42-rational-prototype-oracle.js`: validator khusus `kind:'shifted-reciprocal'` untuk domain finite dan real-except. Menguji pole, range, tabel, dan koefisien. Tidak didaftarkan ke template C30 atau facade C36.
- `tests/p03/test_c42_rational_prototype.cjs`: 10 tes Node independen.
- `.github/workflows/p03-c42-rational-prototype.yml`: workflow terpisah untuk prototipe.

**Alasan isolasi:** C33/C34 hanya menerima linear dan kuadrat; memaksa fungsi rasional ke validator polinomial akan melanggar kontrak. Integrasi ke UI baru boleh dilakukan setelah gate C41 terverifikasi dan kontrak validator multi-jenis dirancang dengan pengujian regresi.

## Batas
Validator numerik bukan pembuktian simbolik; belum mendukung rasional umum \((ax+b)/(cx+d)\), lubang akibat penyederhanaan faktor, interval terbatas, atau analisis limit formal. Belum ada materi siswa yang dipublikasikan, review akademik independen, NVDA manual, pilot siswa, merge, freeze, atau perubahan main. PR #8 tetap draft. **DO_NOT_FREEZE / NO_GO**.
