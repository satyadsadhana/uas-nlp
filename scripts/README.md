# scripts/

Pipeline proyek, dikelompokkan per tahap dan diurutkan sesuai urutan menjalankannya. Semua path dihitung dari root
repositori (`Path(__file__).resolve().parents[2]`), jadi skrip bisa dijalankan dari folder mana pun.

Di Windows, set `PYTHONIOENCODING=utf-8` dulu supaya teks bahasa Indonesia tercetak dengan benar.

## 1_scopus/ – panen abstrak sumber

Butuh kunci Elsevier di env `ELSEVIER_API_KEY` atau `~/.config/pybliometrics.cfg`, dan jaringan kampus/institusi
yang berlangganan Scopus.

| Urutan | Skrip | Fungsi | Keluaran |
|---|---|---|---|
| 1 | `tes_akses_scopus.py` | Cek apakah API bisa mengambil abstrak | (cetak ke konsol) |
| 2 | `sampel_harvest_scopus.py` | Hitung populasi per tahun/bulan dan ambil beberapa contoh | `data/scopus/hitungan_scopus.json`, `sampel_scopus.csv` |
| 3 | `harvest_scopus.py` | Panen berstrata per tahun (jendela ORIG-LOAD-DATE), bisa dilanjutkan, lalu bersihkan | `data/scopus/scopus_raw.jsonl`, `scopus_abstrak_en*.csv` |

## 2_terjemahan/ – korpus latih dari guru

| Urutan | Skrip | Fungsi | Keluaran |
|---|---|---|---|
| 1 | `bagi_batch.py` | Bagi abstrak ke batch02–batch20 (100 per batch, 25 per tahun) + cadangan | `data/terjemahan/batchNN/_src_*.txt`, `cadangan_id.csv` |
| 2 | `buat_paket_teman.py` | Paket satu-file (prompt + glosarium + contoh + sumber) untuk batch 13–20 | `data/terjemahan/paket_teman/kirim/` |
| – | *(menerjemahkan)* | Guru mengisi `_tgt_*.txt` per batch | `data/terjemahan/batchNN/_tgt_*.txt` |
| 3 | `gabung_terjemahan.py --batch batchNN` | Pasangkan sumber + terjemahan, QC otomatis (rasio panjang, angka, bahasa) | `batchNN_paralel.csv`, `batchNN_qc.txt` |
| 4 | `gabung_final.py` | Gabung 20 batch + pengganti | `data/terjemahan/dataset_final_paralel.csv` |
| 5 | `buat_split_final.py` | Split 1.800/200 (seed 42) + metadata Kaggle | `data/dataset_final/` |

## 3_data_tes/ – data tes SINTA 2

| Urutan | Skrip | Fungsi | Keluaran |
|---|---|---|---|
| 1 | `harvest_sinta.py` | Panen OAI-PMH JTIIK, JNTETI, RESTI | `data/sinta/raw_*.jsonl` |
| 2 | `olah_sinta.py` | Bersihkan, QC otomatis, buang yang tumpang tindih dengan data latih, pilih 120 kandidat | `pool_dwibahasa.csv`, `kandidat_tes_120.csv`, `ringkasan_pool.md` |
| 3 | `catat_verifikasi.py <file>` | Catat keputusan verifikasi manual (`ID | layak/catatan/tidak | alasan`) | `verifikasi_120.csv` |
| 4 | `buat_test_sinta.py` | Susun 100 utama + cadangan, salin ke dataset final | `data/sinta/test.csv`, `data/dataset_final/test.csv` |

## 4_training/ – notebook Kaggle

| Skrip | Fungsi |
|---|---|
| `buat_notebook_5model.py [--smoke] [--model ...]` | Generator lima notebook QLoRA ke `notebooks/kaggle/<model>/`. Konfigurasi per model ada di dict `MODELS`. `--smoke` membuat versi uji 16 baris / 5 langkah. |
| `tunggu_kernel.sh <slug...>` | Tunggu sampai kernel Kaggle selesai (polling `kaggle kernels status`). |
| `buat_notebook_qlora.py` | Generator notebook uji coba batch01 (arsip, tidak dipakai di hasil akhir). |

## 5_evaluasi/

| Skrip | Fungsi | Keluaran |
|---|---|---|
| `bandingkan_model.py` | Baca `hasil/<model>/info_run.json` dan `prediksi_test.csv`, susun tabel skor, lalu hitung bootstrap berpasangan (2.000 resampel, seed 42) | `hasil/rekap_skor.csv`, `hasil/bootstrap_berpasangan.csv` |
| `hitung_rouge.py` | ROUGE-1/2/L (F1 rata-rata per abstrak, tanpa stemmer) sebelum/sesudah tuning pada val dan tes, plus bootstrap ROUGE-L | `hasil/rouge_skor.csv`, `hasil/rouge_bootstrap.csv` |

## Verifikasi setelah perapian folder (2026-12-05)

Skrip-skrip berikut dijalankan ulang setelah dipindah, dan keluarannya identik byte per byte dengan sebelum perapian:
`bandingkan_model.py`, `gabung_final.py`, `buat_split_final.py`, `buat_test_sinta.py`, `buat_paket_teman.py`,
`buat_notebook_5model.py`, serta `paper/script/figures.py` (11 gambar identik per piksel).
Skrip panen (`1_scopus/`, `harvest_sinta.py`, `olah_sinta.py`) tidak dijalankan ulang karena butuh akses jaringan
dan akan menimpa data mentah. Path-nya sudah disesuaikan dan lolos kompilasi.
