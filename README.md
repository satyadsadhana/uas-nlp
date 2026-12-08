# Machine Translation Abstrak Ilmiah Informatika Inggris–Indonesia dengan Distilasi LLM dan QLoRA

Proyek UAS mata kuliah Natural Language Processing, **Kelompok 9**:
Zahwa Mayriska Alifia, Andi Marcella Caya, I Wayan Satya Dharma Sadhana, Hasna Salsabila, Marcellius Billy Navyantama.

## Ringkasan

Abstrak ilmiah informatika hampir semuanya berbahasa Inggris. Proyek ini menguji apakah terjemahan dari LLM guru
(Claude) bisa "didistilasi" ke model *open-weight* kecil lewat QLoRA, sehingga diperoleh penerjemah abstrak
Inggris → Indonesia yang ringan dan bisa dijalankan sendiri.

1. **Korpus latih**: 2.000 abstrak Scopus bidang Computer Science 2022–2025 (500 per tahun), diterjemahkan oleh guru
   lalu divalidasi ahli bahasa Inggris. Dibagi 1.800 latih / 200 validasi (seed 42).
2. **Data tes netral**: 200 abstrak jurnal SINTA 2 dwibahasa (JTIIK, JNTETI, RESTI) dengan acuan bahasa Indonesia
   tulisan penulisnya sendiri, diverifikasi kesetaraannya satu per satu.
3. **Lima model** di-fine-tune dengan notebook yang sama (QLoRA 4-bit NF4, 2 epoch, GPU T4 Kaggle):
   Gemma 4 E4B, Sahabat-AI 8B, Qwen3.5-4B, Cendol-LLaMA2-7B, mT5-XL.
4. **Evaluasi**: BLEU dan chrF (sacreBLEU) sebelum dan sesudah tuning, plus bootstrap berpasangan antarmodel.

## Hasil utama (data tes SINTA, 200 abstrak)

| Model | BLEU sebelum → sesudah | chrF sebelum → sesudah | Waktu run training di Kaggle |
|---|---|---|---|
| Gemma 4 E4B | 44,56 → **50,96** | 75,67 → **76,90** | 3,4 jam |
| Sahabat-AI 8B | 45,47 → 50,81 | 73,39 → 76,72 | 6,4 jam |
| Qwen3.5-4B | 42,46 → 50,37 | 72,68 → 76,54 | 10,4 jam |
| Cendol-7B | 0,15 → 46,81 | 10,70 → 74,59 | 6,6 jam |
| mT5-XL | 0,35 → 43,87 | 7,44 → 72,30 | 4,7 jam |

Tiga model teratas sangat dekat. Gemma dan Sahabat-AI **tidak berbeda signifikan**, begitu juga Sahabat-AI dan Qwen.
Gemma signifikan di atas Qwen, tetapi selisihnya tipis (+0,59 BLEU; bootstrap berpasangan, 2.000 sampel ulang,
interval 95%). Cendol signifikan di bawah ketiganya, dan mT5 paling bawah.

Kenaikan di data validasi (acuan guru) besar, +19 sampai +20 BLEU, sedangkan di data tes tiga model teratas hanya naik
+5,3 sampai +7,9 BLEU. Artinya tuning terutama menyesuaikan gaya terjemahan ke guru. Gemma 4 E4B paling efisien.

Rincian: [`hasil/RINGKASAN_UJI200.md`](hasil/RINGKASAN_UJI200.md), [`hasil/README.md`](hasil/README.md), dan paper di
[`paper/output/`](paper/output/).

## Struktur repositori

```
.
├── data/                  data mentah sampai dataset final        → data/README.md
│   ├── scopus/            panen Scopus (tidak di-commit, lisensi Elsevier)
│   ├── terjemahan/        20 batch terjemahan guru, QC, glosarium, paket untuk anggota
│   ├── sinta/             panen OAI-PMH jurnal SINTA, verifikasi, test.csv
│   └── dataset_final/     train / val / test yang dipakai notebook (= dataset Kaggle)
├── scripts/               pipeline, dikelompokkan per tahap          → scripts/README.md
│   ├── 1_scopus/  2_terjemahan/  3_data_tes/  4_training/  5_evaluasi/  6_demo/
├── notebooks/             notebook QLoRA                              → notebooks/README.md
│   ├── kaggle/<model>/    notebook final + kernel-metadata.json (hasil generator)
│   └── hasil_run/         notebook yang sudah dijalankan anggota, lengkap dengan output
├── hasil/                 keluaran training per model + rekap skor  → hasil/README.md
├── paper/                 generator paper (DOCX/PDF), figur, referensi → paper/README.md
├── docs/                  catatan proyek, presentasi, konsultasi dosen → docs/README.md
└── arsip/                 uji coba awal dan smoke test, tidak dipakai di hasil akhir → arsip/README.md
```

## Alur kerja singkat

| Tahap | Skrip | Keluaran |
|---|---|---|
| 1. Panen Scopus | `scripts/1_scopus/harvest_scopus.py` | `data/scopus/scopus_abstrak_en_bersih.csv` |
| 2. Terjemahan guru | `scripts/2_terjemahan/bagi_batch.py` → (terjemahkan) → `gabung_terjemahan.py` → `gabung_final.py` → `buat_split_final.py` | `data/dataset_final/train.csv`, `val.csv` |
| 3. Data tes SINTA | `scripts/3_data_tes/harvest_sinta.py` → `olah_sinta.py` → `catat_verifikasi.py` → `buat_test_sinta.py` | `data/sinta/test.csv` |
| 4. Training | `scripts/4_training/buat_notebook_5model.py` → jalankan di Kaggle | `hasil/<model>/` |
| 5. Evaluasi | `scripts/5_evaluasi/evaluasi_uji200.py` (200 abstrak tes); `bandingkan_model.py` (run training) | `hasil/rekap_uji200.csv`, `hasil/bootstrap_uji200.csv`; `hasil/rekap_skor.csv`, `hasil/bootstrap_berpasangan.csv` |
| 6. Paper | `paper/script/figures.py` → `build.py` | `paper/output/paper.docx`, `paper.pdf` |

Semua skrip memakai path relatif terhadap root repositori, jadi bisa dijalankan dari folder mana pun.

## Menjalankan

```bash
pip install -r requirements.txt
export PYTHONIOENCODING=utf-8          # Windows: wajib untuk teks bahasa Indonesia di konsol
python scripts/5_evaluasi/bandingkan_model.py
cd paper/script && python figures.py && python build.py   # tambah --pdf untuk PDF (butuh Microsoft Word)
```

Training sendiri tidak dijalankan lokal. Notebook di `notebooks/kaggle/` di-push ke Kaggle (GPU T4) dengan
`kaggle kernels push -p notebooks/kaggle/<model>`. Panduannya ada di [`notebooks/README.md`](notebooks/README.md).

## Web demo

Web untuk mencoba penerjemah **Gemma 4 E4B + adapter QLoRA**: tempel abstrak berbahasa Inggris atau pilih contoh dari
data tes, lalu lihat terjemahan sebelum dan sesudah tuning berdampingan dengan kata yang berbeda disorot. Ada juga tab
skor lima model pada 200 abstrak tes. Tampilannya paling lengkap di Chrome atau Edge.

### Di Kaggle (model asli)

Model butuh GPU, jadi dijalankan di Kaggle dan webnya dibuka lewat link `gradio.live`.

1. Impor [`demo_gemma4_e4b.ipynb`](notebooks/kaggle/gemma4_e4b_demo/demo_gemma4_e4b.ipynb) ke Kaggle.
2. Pasang **GPU T4 x2**, **Internet On**, dan dataset privat `iwayansatya/uas-nlp-demo-gemma4`.
3. Klik **Save Version → Save & Run All** (atau *Run All* di editor).
4. Cari baris `BUKA LINK INI:` di log, lalu buka link itu.
5. Selesai, **Cancel run**. Selama belum dibatalkan, kuota GPU terus terpakai.

Run bisa antre dulu sebelum mulai, jadi jalankan jauh sebelum presentasi. Link-nya bisa dibuka siapa saja yang
memilikinya, jadi jangan disebar.

### Di laptop (pratinjau tanpa GPU)

Menampilkan web yang sama dengan terjemahan yang sudah tersimpan di `hasil/gemma4_e4b/uji200/`. Hanya contoh data tes
yang bisa diterjemahkan, cocok untuk cadangan kalau Kaggle atau internet bermasalah.

```bash
python -m venv .venv-demo
.venv-demo/Scripts/python -m pip install gradio==6.33.0 pandas sacrebleu    # Linux/macOS: .venv-demo/bin/python
.venv-demo/Scripts/python scripts/6_demo/pratinjau.py                       # buka http://127.0.0.1:7860
```

Tampilan diubah di `scripts/6_demo/ui.py`, lalu notebook dibuat ulang dengan
`python scripts/6_demo/buat_notebook_demo.py`.

## Data yang tidak ada di repositori

| Tidak di-commit | Alasan | Cara mendapatkan |
|---|---|---|
| Teks abstrak Scopus (`data/scopus/`, batch terjemahan, `train.csv`, `val.csv`, `prediksi_val.csv`) | Hak cipta Elsevier, tidak boleh disebarkan ulang | Dataset Kaggle privat `iwayansatya/uas-nlp-abstrak-en-id-final` (minta akses ke anggota) |
| Bobot adapter LoRA (`hasil/*/adapter/`) | 120–290 MB per model | Output kernel Kaggle tiap anggota |
| Folder unggahan dataset demo (`data/kaggle_demo/`) | Berisi adapter Gemma | Dataset Kaggle privat `iwayansatya/uas-nlp-demo-gemma4` |
| Rekaman konsultasi dosen (`docs/konsultasi_dosen/`) | Privasi | Arsip lokal kelompok |
| Arsip `*.zip` | Duplikat folder yang sudah diekstrak | – |

Kunci API tidak pernah disimpan di repositori. Skrip Scopus membaca `ELSEVIER_API_KEY` dari variabel lingkungan
atau `~/.config/pybliometrics.cfg`, dan CLI Kaggle membaca `~/.kaggle/kaggle.json`.
