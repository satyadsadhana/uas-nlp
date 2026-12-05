# Panduan training (satu orang satu model)

| Notebook | Model | Perkiraan waktu di Kaggle T4 |
|---|---|---|
| `qlora_qwen35_4b.ipynb` | Qwen3.5-4B (float32, paling lambat) | 8,5–10,5 jam |
| `qlora_gemma4_e4b.ipynb` | Gemma 4 E4B (pakai 2 GPU) | 3,5–5,5 jam |
| `qlora_cendol_7b.ipynb` | Cendol-LLaMA2-7B-Instruct | 5,5–6 jam |
| `qlora_sahabatai_8b.ipynb` | Sahabat-AI 8B (Llama-3) | 5,5–6,5 jam |
| `qlora_mt5_xl.ipynb` | mT5-XL | 4–5 jam |

Perkiraan dihitung dari smoke test (16 data, 5 langkah) lalu dikalikan ke 1.800 data × 2 epoch (225 langkah), ditambah dua kali penerjemahan 200 abstrak validasi dan 100 abstrak tes. Waktu sebenarnya bisa meleset sekitar satu jam. Semua masih di bawah batas 12 jam per run. Qwen3.5-4B paling mepet, jadi jalankan paling awal.

Sekali jalan, notebook langsung melakukan semuanya: training, evaluasi validasi, lalu uji pada 100 abstrak tes SINTA (sebelum dan sesudah tuning). Skor tes ada di `skor_test.csv` di dalam zip hasil.

Catatan untuk mT5-XL: model ini model mentah yang belum pernah diajari menerjemahkan, jadi skor sebelum tuning memang hampir nol dan keluarannya berisi penanda `<extra_id_0>`. Itu normal. Kalau setelah tuning keluarannya masih berisi `<extra_id_…>`, kabari koordinator.

## Langkah
1. Buka kaggle.com → **Create → New Notebook → File → Import Notebook**, pilih file `.ipynb` bagianmu.
2. Panel kanan **Settings**: **Accelerator = GPU T4 x2**, **Internet = On** (perlu verifikasi nomor HP di akun Kaggle).
3. **Add Input → Datasets**: tambahkan dataset `uas-nlp-abstrak-en-id-final` (kalau sudah dibagikan ke akunmu), atau unggah sendiri `train.csv`, `val.csv`, dan `test.csv` dari `data/dataset_final/` sebagai dataset baru. Notebook mencari `train.csv`, `val.csv`, dan `test.csv` secara otomatis. Pastikan `test.csv` ikut ada.
4. Klik **Save Version → Save & Run All (Commit) → Save**. Notebook jalan di latar belakang; laptop boleh ditutup. Batas Kaggle 12 jam per run, kuota GPU 30 jam per minggu.
5. Setelah statusnya selesai, buka versi itu → tab **Output** → unduh **`hasil_<nama_model>.zip`** dan kirim ke koordinator.

Jangan mengubah kode, data, atau angka konfigurasi, supaya kelima model bisa dibandingkan dengan adil.
Kalau muncul error, kirim screenshot pesan error terakhir beserta nama notebooknya. Kalau yang gagal hanya bagian uji data tes (bagian 8), hasil training tetap aman di zip, jadi jangan menjalankan ulang seluruh notebook sebelum bertanya ke koordinator.
