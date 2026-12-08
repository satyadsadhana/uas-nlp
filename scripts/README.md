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
| 4 | `buat_test_sinta.py` | Susun 200 utama (putaran 1 tetap sama, putaran 2 ditambahkan) + cadangan, salin ke dataset final | `data/sinta/test.csv`, `test_putaran2.csv`, `data/dataset_final/test.csv` |
| 5 | `pilih_kandidat_putaran2.py` | Pilih 125 kandidat baru dari sisa pool (kuota diarahkan ke JNTETI dan RESTI); keputusan verifikasinya dicatat dengan `catat_verifikasi.py` sebelum langkah 4 | `data/sinta/kandidat_tes_putaran2.csv` |

## 4_training/ – notebook Kaggle

| Skrip | Fungsi |
|---|---|
| `buat_notebook_5model.py [--smoke] [--model ...]` | Generator lima notebook QLoRA ke `notebooks/kaggle/<model>/`. Konfigurasi per model ada di dict `MODELS`. `--smoke` membuat versi uji 16 baris / 5 langkah. |
| `buat_notebook_uji_tambahan.py [--siapkan-dataset]` | Notebook inferensi saja (tanpa training) untuk 200 abstrak tes: memasang adapter hasil run sebelumnya, versi `transformers` 5.24.0 dan `peft` 0.22.0 dikunci, lalu membandingkan 100 abstrak putaran 1 dengan prediksi run training. `--siapkan-dataset` menyusun folder unggahan Kaggle di `data/kaggle_uji_tambahan/` (diabaikan git). |
| `tunggu_kernel.sh <slug...>` | Tunggu sampai kernel Kaggle selesai (polling `kaggle kernels status`). |
| `buat_notebook_qlora.py` | Generator notebook uji coba batch01 (arsip, tidak dipakai di hasil akhir). |

## 5_evaluasi/

| Skrip | Fungsi | Keluaran |
|---|---|---|
| `bandingkan_model.py` | Baca `hasil/<model>/info_run.json` dan `prediksi_test.csv`, susun tabel skor, lalu hitung bootstrap berpasangan (2.000 resampel, seed 42) | `hasil/rekap_skor.csv`, `hasil/bootstrap_berpasangan.csv` |
| `evaluasi_uji200.py` | BLEU, chrF, ROUGE-1/2/L sebelum/sesudah tuning pada 200 abstrak tes (`hasil/<model>/uji200/`), plus bootstrap berpasangan BLEU, chrF, dan ROUGE-L | `hasil/rekap_uji200.csv`, `hasil/bootstrap_uji200.csv` |
| `hitung_rouge.py` | ROUGE-1/2/L (F1 rata-rata per abstrak, tanpa stemmer) sebelum/sesudah tuning pada val dan tes, plus bootstrap ROUGE-L | `hasil/rouge_skor.csv`, `hasil/rouge_bootstrap.csv` |

## 6_demo/ – web demo (Gemma 4 E4B)

| Skrip | Fungsi |
|---|---|
| `ui.py` | Tampilan web (Gradio), dipakai pratinjau lokal dan notebook Kaggle. Tabel skornya disalin dari `hasil/RINGKASAN_UJI200.md`. |
| `pratinjau.py` | Menjalankan web di laptop tanpa GPU dengan terjemahan tersimpan (`hasil/gemma4_e4b/uji200/`). Hanya contoh data tes. Pakai `.venv-demo/`. |
| `buat_notebook_demo.py` | Generator `notebooks/kaggle/gemma4_e4b_demo/`. Butuh dataset Kaggle privat `iwayansatya/uas-nlp-demo-gemma4` (folder unggahannya `data/kaggle_demo/`, diabaikan git). |

Menyiapkan lingkungan pratinjau:

```bash
python -m venv .venv-demo
.venv-demo/Scripts/python -m pip install gradio==6.33.0 pandas sacrebleu
.venv-demo/Scripts/python scripts/6_demo/pratinjau.py     # buka http://127.0.0.1:7860
```

## Verifikasi setelah perapian folder (2026-12-05)

Skrip-skrip berikut dijalankan ulang setelah dipindah, dan keluarannya identik byte per byte dengan sebelum perapian:
`bandingkan_model.py`, `gabung_final.py`, `buat_split_final.py`, `buat_test_sinta.py`, `buat_paket_teman.py`,
`buat_notebook_5model.py`, serta `paper/script/figures.py` (11 gambar identik per piksel).
Skrip panen (`1_scopus/`, `harvest_sinta.py`, `olah_sinta.py`) tidak dijalankan ulang karena butuh akses jaringan
dan akan menimpa data mentah. Path-nya sudah disesuaikan dan lolos kompilasi.
