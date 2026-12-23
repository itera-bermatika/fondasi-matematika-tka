# P03-A3-R8F47 — Pilot Execution Preparation & Evidence Management

**Status: EXECUTION_PROTOCOL_PREPARED / NO_SESSIONS_CONDUCTED / NO_REVIEWER_ASSIGNED / DO_NOT_FREEZE / NO_GO**

## Tujuan dan batas
Menyiapkan pencatatan bukti untuk uji siswa SD/SMP **di kemudian hari**. Dokumen ini tidak menyatakan uji siswa telah dimulai, tidak meminta penguji menjalankan NVDA sekarang, dan tidak memberi izin publikasi. Penguji dan reviewer dipilih koordinator sendiri nanti.

## A. Prasyarat sebelum sesi siswa
- [ ] Koordinator mengonfirmasi tujuan, jadwal, fasilitator, sekolah/jenjang, dan prosedur izin/persetujuan yang berlaku.
- [ ] Validasi akademik independen kedua unit dan penutupan temuan mayor diputuskan secara tertulis; bila belum, sesi hanya boleh berstatus persiapan, bukan uji pilot resmi.
- [ ] SHA commit materi/HTML dan hasil CI pada **SHA tersebut** dicatat; baseline teknis R8F45 adalah `6f590715afd9a3102329dc96fdc2998a8bb83705`.
- [ ] Perangkat, browser, mode aksesibilitas, dan prosedur penghapusan catatan lokal disiapkan.
- [ ] Fasilitator memisahkan rubrik/kunci guru dari tampilan siswa dan tidak mengarahkan jawaban.
- [ ] Format pencatatan tanpa identitas siswa disiapkan; jangan unggah data pribadi, jawaban mentah, atau rekaman siswa ke repo publik.

## B. Rancangan alur sesi (belum dilaksanakan)
1. Konfirmasi izin dan kesiapan; beri kode sesi anonim di luar repositori.
2. Catat SHA, unit, perangkat dan browser.
3. Tunjukkan materi pratinjau R8F28; siswa membaca contoh dan mengerjakan latihan utama.
4. Fasilitator mengamati apakah instruksi, representasi dan interaksi dapat dipahami tanpa memberi jawaban.
5. Pengayaan SD-P03/SMP-P02 **opsional, belum diskor**; pisahkan dari tugas utama.
6. Bila ada hambatan, catat reproduksi, dampak, kategori, dan tindakan tanpa merekam identitas atau jawaban siswa.
7. Setelah sesi, tinjau temuan, tentukan pemilik perbaikan, dan jalankan ulang regresi untuk perubahan apa pun.

## C. Instrumen observasi (template, bukan hasil)
| Kode | Unit | Bukti yang diharapkan | Status awal |
|---|---|---|---|
| OBS-SD-01 | SD | Dapat membedakan keseluruhan dan bagian diarsir | NOT_TESTED |
| OBS-SD-02 | SD | Menyatakan jumlah bagian dengan kata-kata dan menulis notasi | NOT_TESTED |
| OBS-SD-03 | SD | Memberi alasan faktor sama tanpa petunjuk jawaban | NOT_TESTED |
| OBS-SD-04 | SD | Memahami perbedaan nilai pecahan dan luas absolut pada pengayaan | NOT_TESTED |
| OBS-SMP-01 | SMP | Menjelaskan operasi sah pada kedua ruas | NOT_TESTED |
| OBS-SMP-02 | SMP | Mengidentifikasi langkah keliru dan memberi alasan | NOT_TESTED |
| OBS-SMP-03 | SMP | Menyelesaikan dan memverifikasi latihan utama | NOT_TESTED |
| OBS-SMP-04 | SMP | Menalar variabel pada kedua ruas pada pengayaan | NOT_TESTED |
| OBS-UI-01 | Keduanya | Navigasi, fokus, pembacaan instruksi, dan ekspor lokal berfungsi | NOT_TESTED |

Status yang diizinkan: `NOT_TESTED`, `PASS`, `FAIL`, `BLOCKED`. Jangan mengubahnya tanpa bukti sesi aktual. Hasil aksesibilitas manual yang terdahulu berada pada R8F23 dan **bukan** hasil uji siswa R8F47.

## D. Register bukti dan temuan
Gunakan `a3-r8f47-pilot-evidence-register.csv`. Dua baris `SESSION_PLAN` untuk SD/SMP hanya menunjukkan rencana; **tidak** mengklaim peserta atau pengujian. Tambahkan baris `OBSERVATION` dan `FINDING` hanya setelah bukti nyata tersedia.

Field:
- `record_type`: `SESSION_PLAN` / `OBSERVATION` / `FINDING`.
- `record_id`: kode unik nonidentitas, mis. `OBS-SD-01` atau `DEF-SD-001`.
- `unit`: SD/SMP; `session_code`: kode acak nonidentitas yang tidak memungkinkan penelusuran siswa.
- `baseline_commit`: SHA persis yang diuji.
- `observation_id`, `status`, `severity`, `description`, `evidence_reference`, `owner_role`, `fix_commit`, `retest_status`, `gate_decision`: hanya diisi dari hasil terverifikasi.
- `session_date`: tanggal sesi yang benar-benar terjadi, bukan tanggal rencana.
- `consent_confirmed`: `YES` hanya bila prosedur izin terpenuhi; tidak menyimpan identitas atau bukti persetujuan di repo.

Severity temuan: `BLOCKER` / `MAJOR` / `MINOR` / `ENHANCEMENT`. Temuan BLOCKER/MAJOR harus ditutup dan diuji ulang sebelum rekomendasi pilot; PASS CI tidak menggantikannya.

## E. Pengelolaan data dan eskalasi
- **Repositori publik:** hanya template, agregat anonim yang benar-benar aman, dan catatan teknis tanpa identitas.
- **Penyimpanan terbatas koordinator:** persetujuan, jadwal rinci, data peserta, jawaban mentah dan rekaman jika benar-benar diperlukan dan diizinkan.
- Jangan gunakan ID siswa, email, nomor induk, nama sekolah/kelas kecil, kutipan jawaban yang dapat mengidentifikasi, atau URL privat dalam register publik.
- Jika data tidak dapat dianonimkan dengan aman, simpan di lokasi terbatas dan catat hanya ringkasan yang aman.
- Lacak temuan akademik reviewer pada register R8F38; temuan observasi siswa pada register R8F47. Tautkan dengan kode isu tanpa memindahkan data pribadi.

## F. Status verifikasi teknis saat persiapan
Pada HEAD R8F46 `776decbb0ab77e76cbc59d69a14341e01eef41ca`, push **9/9 success**; PR **12/14 success**, dua workflow browser/visual masih `in_progress` saat diperiksa. Jangan mengklaim 14/14 PASS untuk snapshot tersebut sampai diverifikasi ulang. Baseline R8F45 yang sudah diverifikasi terpisah tetap berlaku pada SHA-nya.

## Keputusan
**Paket pencatatan dan SOP siap untuk persiapan**. Belum ada sesi siswa, reviewer, skor atau signoff. Pengujian NVDA tetap ditunda. PR #8 tetap draft, `main` tidak berubah. **DO_NOT_FREEZE / NO_GO**.
