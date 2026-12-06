# notebooks/

```
notebooks/
├── PANDUAN.md              panduan menjalankan notebook di Kaggle (dibagikan ke anggota)
├── kaggle/
│   ├── <model>/            notebook final + kernel-metadata.json, siap `kaggle kernels push`
│   └── <model>_smoke/      versi uji singkat (16 baris, 5 langkah) untuk mengecek notebook sebelum run penuh
└── hasil_run/              notebook yang sudah dijalankan anggota di Kaggle, lengkap dengan output
```

Notebook di `kaggle/` **dibuat oleh generator** `scripts/4_training/buat_notebook_5model.py`, jadi jangan diedit
langsung. Ubah generatornya, lalu jalankan:

```bash
python scripts/4_training/buat_notebook_5model.py            # lima notebook final
python scripts/4_training/buat_notebook_5model.py --smoke    # lima notebook smoke test
python scripts/4_training/buat_notebook_5model.py --model gemma4_e4b
```

## Lima model

| Folder | Model Hugging Face | Kernel Kaggle | Catatan teknis |
|---|---|---|---|
| `gemma4_e4b` | `google/gemma-4-E4B-it` | `iwayansatya/uas-nlp-qlora-gemma4-e4b` | Multimodal; dibagi ke dua T4 dengan `max_memory={0:"7GiB",1:"13GiB"}` supaya tidak OOM |
| `sahabatai_8b` | `GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct` | `iwayansatya/uas-nlp-qlora-sahabatai-8b` | `generation_config` bawaan `use_cache: false`; `generate(..., use_cache=True)` wajib (12–18× lebih cepat) |
| `qwen35_4b` | `Qwen/Qwen3.5-4B` | `iwayansatya/uas-nlp-qlora-qwen35-4b` | Wajib fp32 (fp16 menghasilkan gradien NaN); lambat karena kernel linear attention tidak terpasang |
| `cendol_7b` | `indonlp/cendol-llama2-7b-inst` | `iwayansatya/uas-nlp-qlora-cendol-7b` | – |
| `mt5_xl` | `google/mt5-xl` | `iwayansatya/uas-nlp-qlora-mt5-xl` | Model span-corruption mentah; sebelum tuning hanya mengeluarkan `<extra_id_N>` |

Konfigurasi bersama: QLoRA 4-bit NF4, 2 epoch, batch efektif 16, checkpoint terbaik dipilih dari eval loss, prompt
terjemahan yang sama. LR, rank LoRA, `max_len`, dan presisi per model ada di `hasil/README.md`.

## Isi satu notebook

1. Data: `train.csv` dan `val.csv` dari dataset Kaggle `iwayansatya/uas-nlp-abstrak-en-id-final`
2. Prompt terjemahan (sama untuk lima model)
3. Muat model 4-bit
4. Baseline: terjemahkan 200 abstrak validasi sebelum tuning
5. Fine-tuning QLoRA (2 epoch)
6. Terjemahkan validasi sesudah tuning
7. Bandingkan skor, lalu simpan adapter, log, `loss.png`, dan `hasil_<model>.zip`
8. Uji 100 abstrak tes SINTA, sebelum tuning (`model.disable_adapter()`) dan sesudahnya. Bagian ini dibungkus try/except supaya hasil training tetap aman kalau gagal.

## Menjalankan di Kaggle

```bash
kaggle kernels push -p notebooks/kaggle/<model>
bash scripts/4_training/tunggu_kernel.sh uas-nlp-qlora-<model>
kaggle kernels output iwayansatya/uas-nlp-qlora-<model> -p hasil/<model>
```

CLI Kaggle tidak punya perintah *cancel*. Kalau kernel lama tertahan di status QUEUED, hapus dengan
`kaggle kernels delete <id> -y`, lalu push ulang. Unduhan besar kadang terputus, jadi tunggu sampai berkas
`.kaggle-partial` hilang.

## hasil_run/

| Notebook | Dijalankan oleh |
|---|---|
| `qlora_gemma4_e4b_hasil.ipynb` | anggota pemegang Gemma |
| `qlora_sahabatai_8b_hasil.ipynb` | anggota pemegang Sahabat-AI |
| `qlora_cendol_7b_hasil.ipynb` | anggota pemegang Cendol |
| `qlora_mt5_xl_hasil.ipynb` | anggota pemegang mT5 |
| `qlora_qwen35_4b_hasil.ipynb` | koordinator (kernel `iwayansatya/uas-nlp-qlora-qwen35-4b`), diunduh dari halaman versi di Kaggle |

Log Qwen juga ada di `hasil/qwen35_4b/kaggle_run.log`.

`hasil_run/uji2/` berisi notebook uji ulang 200 abstrak tes (`uji2_<model>_hasil.ipynb`) yang sudah dijalankan di Kaggle, lengkap dengan output. Sumbernya ada di `kaggle/<model>_uji2/`, log dan prediksinya di `hasil/<model>/uji200/`.
