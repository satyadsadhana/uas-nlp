# Konteks Session: dari Notebook 5 Model sampai Hasil Qwen dan mT5

Diperbarui 2026-11-24. Lanjutan dari `Percakapan Session - Desain PPT sampai Pengumpulan Data.md`. Rencana besar ada di `Alur Project v2 - LLM Inggris ke Indonesia.md`; rencana data tes di `Rencana Data Tes SINTA 1-2.md`.

## 1. Tujuan proyek

UAS NLP kelompok: terjemahan abstrak ilmiah Scopus (Computer Science, 2022–2025) dari Inggris ke Indonesia.
- Guru (Claude) menerjemahkan 2.000 abstrak. Lima model open-weight di-fine-tune dengan QLoRA di Kaggle T4, satu model per anggota.
- Perbandingan utama: model yang sama sebelum vs sesudah tuning, lalu antarmodel.
- Evaluasi di dua tempat: `val.csv` (acuan guru, 200 abstrak) dan `test.csv` (abstrak SINTA 2 tulisan penulis, 100 abstrak). Skor tes adalah hasil utama laporan karena acuannya netral.
- Dosen mewajibkan: validasi pakar atas terjemahan Claude (teman dengan ELPT/TOEFL ≥600), dan izin untuk Sahabat-AI 8B (sedikit di atas batas 3–7B; cadangan Llama-3.2-3B atau Qwen3.5-9B).

## 2. Lima model dan catatan teknis

| Model | Catatan |
|---|---|
| Qwen3.5-4B | Wajib fp32 (fp16 menghasilkan gradien NaN). Lambat karena kernel linear-attention (flash-linear-attention, causal_conv1d) tidak terpasang. Diputuskan tetap dipakai apa adanya. |
| Gemma 4 E4B | Multimodal; dibagi dua GPU dengan `max_memory={0:"7GiB",1:"13GiB"}` supaya tidak OOM. |
| Cendol-LLaMA2-7B-Instruct | Model 7B. |
| Sahabat-AI 8B (Llama-3) | `generation_config` bawaannya `use_cache: false`; harus `generate(..., use_cache=True)` eksplisit (sekitar 12–18x lebih cepat). Izin dosen masih terbuka. |
| mT5-XL | Model span-corruption mentah; baseline-nya hanya menghasilkan `<extra_id_N>`. |

Generator notebook: `scripts/buat_notebook_5model.py` (`--smoke` untuk uji 16 baris/5 langkah). Notebook final: `pembagian/notebook_training/` + `PANDUAN.md`, zip `pembagian/notebook_training.zip` (sudah dikirim ke teman).

Konfigurasi umum: 2 epoch, batch efektif 16, QLoRA 4-bit NF4, checkpoint terbaik berdasar eval loss, 1.800 latih / 200 val / 100 tes. Bagian 8 notebook: uji tes dengan `model.disable_adapter()` untuk baseline (tanpa memuat ulang), hanya memakai baris `peran == "utama"`, dibungkus try/except. Semua notebook sudah lulus smoke test di Kaggle T4, dan bagian 8 kini terbukti jalan di GPU sungguhan (Qwen dan mT5).

## 3. Data

- Terjemahan: `data/terjemahan/dataset_final_paralel.csv` (2.000 baris, 500 per tahun). Split: `kaggle/dataset_final/` (train 1.800, val 200 seed 42). Dataset Kaggle privat: `iwayansatya/uas-nlp-abstrak-en-id-final` (train, val, test, README, split_ids).
- Zip untuk teman: `kaggle/dataset_final_untuk_teman.zip`.
- Hal yang belum diketahui: model Claude yang menerjemahkan batch 01–07 dan 13–20 (batch 13–20 dikerjakan teman lewat chat gratis).

### Data tes SINTA (`data/sinta/test.csv`)
- Sumber: jurnal SINTA 2 dwibahasa (JTIIK UB, JNTETI UGM, RESTI IAII), dipanen lewat OAI-PMH (`scripts/harvest_sinta.py`). Jurnal SINTA 1 informatika yang dicek hanya berbahasa Inggris. JUITA ditolak karena abstrak Indonesianya berbeda dari Inggrisnya.
- Pembersihan dan QC otomatis: `scripts/olah_sinta.py` (pool 780 pasangan dwibahasa 2022–2025, 120 kandidat).
- Verifikasi manual oleh Claude terhadap 125 pasangan: 82 layak, 20 layak dengan catatan, 23 tidak layak. Hasil: 100 abstrak utama + 2 cadangan. JTIIK 50, JNTETI 37, RESTI 13; tahun merata (24–27 per tahun); tidak tumpang tindih dengan train/val.
- Keputusan 100 abstrak sudah final (200 ditolak). Keterbatasan: verifikasi dilakukan Claude sendiri, jadi tim sebaiknya memeriksa ulang sekitar 20 abstrak acak untuk laporan.
- Skrip pendukung: `scripts/catat_verifikasi.py`, `scripts/buat_test_sinta.py`, `data/sinta/verifikasi_120.csv`.

## 4. Hasil sejauh ini

### Qwen3.5-4B (dijalankan sendiri di Kaggle; keluaran di `kaggle/hasil_qwen/`)
| Data | Kondisi | BLEU | chrF |
|---|---|---|---|
| Val | sebelum | 52,57 | 78,93 |
| Val | sesudah | 71,81 | 87,31 |
| Tes SINTA | sebelum | 43,55 | 73,23 |
| Tes SINTA | sesudah | 50,82 | 76,70 |

Total 626 menit (~10,4 jam; training 493, baseline 43, evaluasi 42, tes 47). Checkpoint terbaik step 226. Tidak ada error di bagian 8.

### mT5-XL (dijalankan teman; keluaran di `kaggle/hasil_mt5/`)
| Data | Kondisi | BLEU | chrF |
|---|---|---|---|
| Val | sebelum | 0,30 | 5,65 |
| Val | sesudah | 55,80 | 79,19 |
| Tes SINTA | sebelum | 0,41 | 7,66 |
| Tes SINTA | sesudah | 44,57 | 72,57 |

Total 279 menit (~4,7 jam). Notebook teman identik konfigurasinya dengan yang kita kirim. Eval loss: 0,664 → 0,501 → 0,456 → 0,449 (step 56/112/168/224), sudah mendatar; step terbaik 226. Loss latih yang tercatat (100 → 5) berbeda skala dengan eval loss, kemungkinan artefak logging akumulasi gradien di transformers 5.x; pakai eval loss saja di laporan. Norma gradien awal 2.337 dan sempat 159 tetapi terhingga, tanpa NaN.

### Perbandingan Qwen vs mT5 (tes SINTA, bootstrap berpasangan)
- chrF per abstrak: Qwen − mT5 = +4,09 (interval 95% 3,28–4,93); Qwen menang di 87 dari 100 abstrak (5.000 resampel).
- BLEU korpus: +6,36 (interval 95% 5,28–7,60); Qwen menang di semua dari 200 resampel.
- Kesimpulan: Qwen lebih baik secara meyakinkan; kekalahan mT5 soal kapasitas, bukan kurang latihan. Tetapi mT5 jauh lebih cepat (4,7 jam vs 10,4 jam).
- Catatan laporan: baseline mT5 tidak bermakna (hanya `<extra_id>`), jadi jangan bandingkan "kenaikannya" dengan model lain; bandingkan skor akhir.

## 5. Kaggle: hal praktis

- CLI Kaggle 2.2.5, kredensial `~/.kaggle/kaggle.json` (username `iwayansatya`). Tidak ada perintah cancel; pakai `kaggle kernels delete <id> -y` lalu `kaggle kernels push -p <folder>`.
- Folder push: `kaggle/notebook_<model>/` (final) dan `kaggle/notebook_<model>_smoke/`. Kernel Qwen: `iwayansatya/uas-nlp-qlora-qwen35-4b`.
- Mengunduh output: `kaggle kernels output <id> -p <dir>`; berkas besar bisa terputus, jalankan di background dan tunggu `.kaggle-partial` hilang.
- Saat QUEUED: sesuai memori, langsung hapus dan push ulang. Namun kali ini Qwen baru jalan setelah beberapa kali ulang (antrean GPU Kaggle memang kadang ramai; kuota GPU sekitar 30 jam per minggu).
- Folder Drive teman mT5 diunduh dengan `python -m gdown --folder <url>` (publik).
- Kalau menjalankan Python di Windows: set `PYTHONIOENCODING=utf-8`. `pip install sacrebleu` dulu bila belum ada.

## 6. Pekerjaan tersisa

1. Menunggu `hasil_<model>.zip` dari teman untuk Gemma 4 E4B, Cendol-7B, dan Sahabat-AI 8B (Qwen dan mT5 sudah masuk).
2. Skrip penggabung: tabel gabungan skor val dan tes dari kelima zip, plus bootstrap berpasangan antarmodel (belum dibuat; sudah ditawarkan).
3. Izin dosen untuk Sahabat-AI 8B; jika ditolak, pakai cadangan.
4. Validasi pakar atas terjemahan Claude (teman ELPT/TOEFL ≥600).
5. Pemeriksaan manusia ±20 abstrak acak dari `test.csv`.
6. Menanyakan ke teman model Claude yang menghasilkan batch 13–20 (dan batch 01–07) untuk dicatat di laporan.
7. Memilih model teringan yang cukup baik untuk prototipe website setelah semua hasil masuk. Dari dua model yang sudah ada, mT5 jauh lebih cepat dilatih tetapi lebih rendah skornya; pertimbangan kecepatan inferensi belum diukur.
8. Laporan akhir: prompt guru, daftar istilah (`data/terjemahan/glosarium.md`), catatan QC (`catatan_terjemahan.md`), keterbatasan (verifikasi tes oleh Claude, skor val mengukur kedekatan dengan guru, Elsevier tidak dipublikasikan).

## 7. Batasan dan sikap yang harus dijaga

- Dataset Kaggle tetap privat; abstrak Elsevier tidak dipublikasikan.
- Jangan minta kunci API di chat; gunakan variabel lingkungan.
- Referensi tes harus netral (bukan buatan guru).
- Gunakan istilah "open-weight" di laporan.
- Permintaan Python `requests` ke situs SINTA pernah ditolak oleh pemeriksa keamanan; pakai browser bawaan, jangan dicari jalan lain.

## 8. Peta berkas penting

| Berkas | Isi |
|---|---|
| `scripts/buat_notebook_5model.py` | Generator notebook |
| `pembagian/notebook_training/`, `.zip` | Notebook final untuk teman |
| `kaggle/dataset_final/` | Dataset Kaggle (train, val, test) |
| `kaggle/hasil_qwen/`, `kaggle/hasil_mt5/` | Keluaran Qwen dan mT5 |
| `data/sinta/` | Data mentah, kandidat, verifikasi, `test.csv` |
| `data/terjemahan/` | Terjemahan, catatan, glosarium |
| `Rencana Data Tes SINTA 1-2.md` | Rencana dan hasil verifikasi data tes |
| `Alur Project v2 - LLM Inggris ke Indonesia.md` | Rencana besar dan keputusan terbuka |
| Memori Claude (`memory/`) | `uas-nlp-llm-en-id-pivot.md`, `kaggle-queued-cancel-rerun.md` |
