# data/

Semua data dari panen mentah sampai dataset yang dipakai notebook. Tanda 🔒 berarti folder atau berkas itu **tidak di-commit**
karena memuat teks abstrak Scopus, yang hak ciptanya milik Elsevier. Lihat `.gitignore`.

```
data/
├── scopus/              🔒 panen Scopus (Elsevier API)
├── terjemahan/          terjemahan guru, 20 batch × 100 abstrak
├── sinta/               data tes: abstrak dwibahasa jurnal SINTA 2 (OAI-PMH, akses terbuka)
└── dataset_final/       train / val / test yang dibaca notebook Kaggle
```

## scopus/ 🔒

Dibuat oleh `scripts/1_scopus/`. Filter: SUBJAREA(COMP), artikel jurnal berbahasa Inggris, terbit 2022–2025.
Jumlahnya 583.939 artikel di Scopus. Dari situ diambil sampel berstrata per tahun (2.600 kandidat), lalu dibersihkan.

| Berkas | Isi |
|---|---|
| `scopus_raw.jsonl` | Semua record yang diambil, termasuk yang ditolak beserta alasannya |
| `scopus_raw_backup_sebelum_cap.jsonl` | Cadangan sebelum batas per tahun diterapkan |
| `scopus_abstrak_en.csv` | Semua record dalam bentuk tabel (mentah) |
| `scopus_abstrak_en_bersih.csv` | Record yang lolos pembersihan; **sumber terjemahan** |
| `scopus_strata.json`, `hitungan_scopus.json` | Hitungan populasi dan jendela per tahun |
| `sampel_scopus.csv`, `report_*.md`, `harvest_log.txt` | Uji akses awal dan log panen |

## terjemahan/

| Berkas / folder | Isi |
|---|---|
| `batch01/` … `batch20/` 🔒 | Per batch: `batchNN_daftar_id.csv` (100 ID, 25 per tahun), `_src_01..10.txt` (sumber, 10 abstrak per file), `_tgt_01..10.txt` (terjemahan guru), `batchNN_paralel.csv` (gabungan + kolom QC), `batchNN_qc.txt` (ringkasan QC) |
| `batch01/review_batch01.html` 🔒 | Tampilan tinjauan manual batch pertama |
| `pengganti/` 🔒 | Terjemahan abstrak cadangan yang menggantikan abstrak bermasalah |
| `penggantian.json` | Pemetaan `{id_diganti: id_pengganti}` |
| `cadangan_id.csv` | Abstrak cadangan per tahun yang tidak masuk batch |
| `dataset_final_paralel.csv` 🔒 | **2.000 pasang final** (500 per tahun), hasil `gabung_final.py` |
| `glosarium.md` | Daftar istilah: yang diterjemahkan dan yang tetap dalam bahasa Inggris |
| `catatan_terjemahan.md` | Catatan QC dan keputusan selama menerjemahkan |
| `contoh_label_jurnal.md` 🔒 | 29 abstrak dengan label *structured abstract* yang dibuang |
| `paket_teman/` 🔒 | Paket untuk anggota yang menerjemahkan batch 13–20 lewat chat Claude (lihat di bawah) |

Batch 01–12 diterjemahkan langsung dalam sesi Claude. Batch 13–20 dikerjakan empat anggota, masing-masing dua batch,
memakai `paket_teman/`:

- `PROMPT.md`: prompt penerjemahan yang sama untuk semua anggota.
- `kirim/orangN/`: paket yang dikirim (prompt + glosarium + contoh + sumber, satu file per 10 abstrak). Dibuat ulang
  dengan `scripts/2_terjemahan/buat_paket_teman.py`.
- `kembali/orangN/`: terjemahan yang dikembalikan anggota, sesudah perbaikan format.
- `kembali/orang3_versi_asli.zip`, `orang4_versi_asli.zip`: versi sebelum perbaikan. `orang1_batch13_bagian01_draf_lain.txt` adalah draf lain untuk file yang sama.
- `perbaikan_9_abstrak.txt`: paket untuk menerjemahkan ulang 9 abstrak yang gagal QC.

## sinta/

Data tes netral. Acuannya adalah abstrak bahasa Indonesia yang ditulis penulis artikel sendiri, bukan terjemahan guru.
Dibuat oleh `scripts/3_data_tes/`.

| Berkas | Isi |
|---|---|
| `raw_jtiik.jsonl`, `raw_jnteti.jsonl`, `raw_resti.jsonl` | Metadata OAI-PMH mentah tiga jurnal SINTA 2 |
| `state_*.json` | Status panen (agar bisa dilanjutkan) |
| `pool_dwibahasa.csv` | 780 pasangan dwibahasa 2022–2025 yang lolos QC otomatis |
| `ringkasan_pool.md` | Ringkasan pool per jurnal dan tahun |
| `kandidat_tes_120.csv`, `kandidat_tambahan.csv` | Kandidat yang diperiksa manual (125 pasangan) |
| `verifikasi_120.csv` | Hasil verifikasi: layak / layak (catatan) / tidak layak, beserta alasannya |
| `test.csv` | **200 abstrak utama + 23 cadangan**, kolom `putaran` membedakan putaran 1 (100 abstrak yang sudah dinilai: JTIIK 50, JNTETI 37, RESTI 13) dan putaran 2 (100 abstrak tambahan: JNTETI 50, JTIIK 44, RESTI 6). Total 2.189 kalimat Inggris. Tidak tumpang tindih dengan data latih |
| `test_putaran2.csv` | 100 abstrak utama putaran 2 saja, masukan notebook uji tambahan |
| `kandidat_tes_putaran2.csv`, `keputusan_putaran2.txt` | 125 kandidat putaran 2 dan keputusan verifikasinya (81 layak, 32 layak dengan catatan, 12 tidak layak) |
| `keputusan_pengganti.txt` | 8 abstrak "layak" (jurnal dan tahun sama) pengganti 8 abstrak putaran 2 yang istilah atau isi EN dan ID-nya berbeda; yang diganti menjadi cadangan |

## dataset_final/

Salinan yang diunggah ke dataset Kaggle privat `iwayansatya/uas-nlp-abstrak-en-id-final`.
Lihat `dataset_final/README.md`.

| Berkas | Isi |
|---|---|
| `train.csv` 🔒 | 1.800 pasang (450 per tahun) |
| `val.csv` 🔒 | 200 pasang (50 per tahun, seed 42) |
| `test.csv` | Sama dengan `sinta/test.csv` |
| `split_ids.json` | ID latih dan validasi, sehingga split bisa disusun ulang dari `dataset_final_paralel.csv` |
| `dataset-metadata.json` | Metadata untuk `kaggle datasets version` |
