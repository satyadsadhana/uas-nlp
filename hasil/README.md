# hasil/

> **Hasil terbaru: uji 200 abstrak tes.** Lihat [`RINGKASAN_UJI200.md`](RINGKASAN_UJI200.md), `rekap_uji200.csv`,
> `bootstrap_uji200.csv`, dan `<model>/uji200/`. Tabel di bawah adalah hasil run training pada 100 abstrak tes pertama.

Keluaran run Kaggle untuk lima model. Struktur tiap folder sama, karena semuanya berasal dari `hasil_<model>.zip`
yang dibuat notebook.

```
hasil/
├── rekap_skor.csv               tabel skor lima model (dibuat 5_evaluasi/bandingkan_model.py)
├── bootstrap_berpasangan.csv    uji signifikansi antarmodel pada data tes
├── rouge_skor.csv               ROUGE-1/2/L sebelum/sesudah (dibuat 5_evaluasi/hitung_rouge.py)
├── rouge_bootstrap.csv          bootstrap berpasangan ROUGE-L pada data tes
└── <model>/
    ├── info_run.json            konfigurasi, waktu per tahap, skor val & tes sebelum/sesudah
    ├── log_training.csv         loss latih dan eval per langkah
    ├── loss.png                 kurva loss
    ├── skor.csv                 BLEU/chrF validasi (sebelum vs sesudah)
    ├── skor_test.csv            BLEU/chrF tes SINTA (sebelum vs sesudah)
    ├── prediksi_val.csv  🔒     terjemahan 200 abstrak validasi (memuat teks Scopus, tidak di-commit)
    ├── prediksi_test.csv        terjemahan 100 abstrak tes + chrF per abstrak
    └── adapter/          🔒     bobot LoRA + tokenizer (120–290 MB, tidak di-commit)
```

Tambahan: `qwen35_4b/kaggle_run.log` (log kernel lengkap) dan `gemma4_e4b/kaggle_extra/` (gambar output notebook dan
daftar repo Hugging Face yang diunduh).

## Konfigurasi dan waktu (Kaggle T4)

| Model | GPU | LR | LoRA r | max_len | Presisi | Checkpoint terbaik | Training | Total |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 E4B | T4 ×2 | 2e-4 | 16 | 1536 | fp16 | 224 | 117 mnt | 207 mnt (3,4 jam) |
| mT5-XL | T4 | 5e-4 | 32 | 832 | fp32 | 226 | 225 mnt | 279 mnt (4,7 jam) |
| Sahabat-AI 8B | T4 | 2e-4 | 16 | 1664 | fp16 | 224 | 254 mnt | 386 mnt (6,4 jam) |
| Cendol-7B | T4 | 2e-4 | 16 | 2048 | fp16 | 226 | 251 mnt | 395 mnt (6,6 jam) |
| Qwen3.5-4B | T4 | 2e-4 | 16 | 1536 | fp32 | 226 | 493 mnt | 626 mnt (10,4 jam) |

## Skor

Data **tes** SINTA (acuan tulisan penulis, hasil utama):

| Model | BLEU sebelum → sesudah | chrF sebelum → sesudah | Abstrak membaik (chrF) |
|---|---|---|---|
| Gemma 4 E4B | 45,19 → 51,43 | 76,14 → 77,15 | 61/100 |
| Sahabat-AI 8B | 46,41 → 51,06 | 73,78 → 76,81 | 86/100 |
| Qwen3.5-4B | 43,55 → 50,82 | 73,23 → 76,70 | 87/100 |
| Cendol-7B | 0,16 → 47,33 | 11,21 → 74,67 | 100/100 |
| mT5-XL | 0,41 → 44,57 | 7,66 → 72,57 | 100/100 |

Data **validasi** (acuan terjemahan guru, jadi mengukur kedekatan dengan gaya guru):

| Model | BLEU sebelum → sesudah | chrF sebelum → sesudah |
|---|---|---|
| Gemma 4 E4B | 54,24 → 73,47 | 82,39 → 88,17 |
| Qwen3.5-4B | 52,57 → 71,81 | 78,93 → 87,31 |
| Sahabat-AI 8B | 50,91 → 70,93 | 76,45 → 87,03 |
| Cendol-7B | 1,29 → 64,96 | 16,66 → 83,86 |
| mT5-XL | 0,30 → 55,80 | 5,65 → 79,19 |

Bootstrap berpasangan (2.000 resampel, interval 95%) membagi model ke tiga tingkat:
**Gemma ≈ Sahabat-AI ≈ Qwen** (tidak berbeda signifikan) > **Cendol** > **mT5**. Rinciannya ada di
`bootstrap_berpasangan.csv` dan `docs/catatan/Rekap Hasil 5 Model.md`.

Baseline Cendol dan mT5 tidak bermakna. Cendol menghasilkan teks pendek yang melenceng, dan mT5 hanya `<extra_id>`.
Karena itu, bandingkan skor akhirnya, bukan besar kenaikannya.

## Membuat ulang tabel

```bash
PYTHONIOENCODING=utf-8 python scripts/5_evaluasi/bandingkan_model.py
```
