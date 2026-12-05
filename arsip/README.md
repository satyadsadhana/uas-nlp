# arsip/

Percobaan yang **tidak dipakai di hasil akhir**. Disimpan sebagai jejak proses, dan sebagian dirujuk di catatan.

## uji_coba_batch01/: uji coba QLoRA pertama (16 Nov 2026)

Bukti konsep sebelum memutuskan lima model. Qwen2.5-1.5B-Instruct, 4-bit, dilatih pada 80 abstrak batch01 dan diuji
pada 20 abstrak dengan acuan terjemahan guru. Hasilnya BLEU 26,16 → 41,67 dan chrF 59,05 → 70,90, dengan 20/20 abstrak
membaik. Hasil ini menunjukkan pendekatan distilasi + QLoRA layak diteruskan.

| Folder | Isi |
|---|---|
| `notebook/` | Notebook + `kernel-metadata.json` (dibuat `scripts/4_training/buat_notebook_qlora.py`) |
| `dataset/` 🔒 | `batch01_paralel.csv` + metadata dataset Kaggle |
| `output/` | Report (`report_uji_coba_qlora_batch01.md`), skor, log kernel, adapter 🔒, hasil uji 🔒 |

## smoke_test/: uji singkat notebook lima model

Sebelum run penuh, tiap notebook dijalankan dalam mode `--smoke` (16 baris, 5 langkah) di Kaggle T4 untuk menangkap
error dan memperkirakan waktu. Keluaran lengkapnya (sekitar 2 GB, kebanyakan adapter dan zip) dihapus pada
2026-12-05. Yang disimpan:

| Isi | Keterangan |
|---|---|
| `log/<run>__*.log` | Log kernel tiap smoke run. Akhiran `-v2` menandai percobaan ulang setelah perbaikan, misalnya `gemma` gagal CUDA OOM di satu GPU, lalu `gemma-v2` lolos setelah model dibagi ke dua T4. |
| `log/<run>__info_run.json`, `log/<run>__skor.csv` | Konfigurasi dan skor smoke run. Angkanya tidak bermakna sebagai hasil, hanya bukti notebook jalan. |
| `log/diag__*.log`, `diag_sahabat/` | Skrip dan log diagnosis lambatnya generasi Sahabat-AI. Temuannya: `use_cache` bawaan mati. |

Notebook smoke-nya sendiri ada di `notebooks/kaggle/<model>_smoke/` karena dibuat oleh generator yang sama.

## data_proposal/: data proposal awal (ID→EN)

Korpus 20 abstrak dwibahasa jurnal nasional (per abstrak dan per kalimat) dari proposal pertama, sebelum arah proyek
diganti menjadi EN→ID dengan distilasi LLM. Lihat `docs/catatan/Proposal Awal v1 - Penerjemahan Mesin Indonesia-Inggris.md`.
