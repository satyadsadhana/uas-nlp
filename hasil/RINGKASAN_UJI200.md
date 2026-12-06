# Ringkasan uji 200 abstrak tes SINTA 2

Dijalankan 2026-12-05 dan 2026-12-06 di Kaggle (GPU T4). Tidak ada training ulang. Setiap notebook memasang adapter
LoRA hasil run training pada model dasar 4-bit, lalu menerjemahkan 200 abstrak tes. Terjemahan "sebelum tuning"
dibuat dengan adapter dimatikan, dan "sesudah tuning" dengan adapter aktif. Decoding greedy, `transformers` 5.24.0,
`peft` 0.22.0.

| | |
|---|---|
| Data tes | `data/sinta/test.csv`, 200 abstrak utama: putaran 1 (100 abstrak lama) + putaran 2 (100 abstrak baru) |
| Notebook | `notebooks/kaggle/<model>_uji2/` (dibuat `scripts/4_training/buat_notebook_uji_tambahan.py`) |
| Keluaran per model | `hasil/<model>/uji200/`: `prediksi_test.csv`, `info_uji200.json`, `kaggle_run.log` |
| Rekap | `hasil/rekap_uji200.csv`, `hasil/bootstrap_uji200.csv` (dibuat `scripts/5_evaluasi/evaluasi_uji200.py`) |

## Data tes

Kandidat pasangan dwibahasa dari JTIIK, JNTETI, dan RESTI (2022–2025) diverifikasi satu per satu. Dari 258
pasangan, 171 dinilai layak, 52 layak dengan catatan, dan 35 tidak layak. Data tes akhir berisi 200 abstrak: 171
layak dan 29 layak dengan catatan.

| Jurnal | 2022 | 2023 | 2024 | 2025 | Total |
|---|---|---|---|---|---|
| JTIIK | 23 | 19 | 26 | 26 | 94 |
| JNTETI | 20 | 21 | 23 | 23 | 87 |
| RESTI | 10 | 8 | 1 | 0 | 19 |
| Total | 53 | 48 | 50 | 49 | 200 |

## Skor (200 abstrak, sesudah tuning; sebelum tuning dalam kurung)

| Model | BLEU | chrF | ROUGE-1 | ROUGE-2 | ROUGE-L | Abstrak membaik (chrF) |
|---|---|---|---|---|---|---|
| Gemma 4 E4B | **50,96** (44,56) | **76,90** (75,67) | 79,28 | 57,83 | 74,96 | 126/200 |
| Sahabat-AI 8B | 50,81 (45,47) | 76,72 (73,39) | 79,06 | 57,68 | 74,83 | 171/200 |
| Qwen3.5-4B | 50,37 (42,46) | 76,54 (72,68) | 79,02 | 57,29 | 74,59 | 174/200 |
| Cendol-7B | 46,81 (0,15) | 74,59 (10,70) | 76,78 | 53,72 | 72,10 | 200/200 |
| mT5-XL | 43,87 (0,35) | 72,30 (7,44) | 73,71 | 49,93 | 68,97 | 200/200 |

BLEU dan chrF tingkat korpus (sacreBLEU). ROUGE adalah rata-rata F1 per abstrak × 100 (`rouge-score`, tanpa stemmer).

Skor per putaran (sesudah tuning, BLEU / chrF). Abstrak putaran 2 sedikit lebih sulit, sekitar 0,5–1,4 BLEU di bawah
putaran 1, dengan urutan model yang sama:

| Model | Putaran 1 (100 lama) | Putaran 2 (100 baru) |
|---|---|---|
| Gemma 4 E4B | 51,47 / 77,15 | 50,45 / 76,64 |
| Sahabat-AI 8B | 51,04 / 76,80 | 50,59 / 76,64 |
| Qwen3.5-4B | 50,82 / 76,70 | 49,93 / 76,40 |
| Cendol-7B | 47,37 / 74,71 | 46,27 / 74,46 |
| mT5-XL | 44,56 / 72,61 | 43,19 / 72,00 |

## Uji signifikansi (bootstrap berpasangan, 2.000 sampel ulang, seed 42, interval 95%)

| A − B | BLEU (interval) | chrF (interval) | ROUGE-L (interval) | A lebih baik (chrF, abstrak) |
|---|---|---|---|---|
| Gemma − Sahabat-AI | +0,15 (−0,35; 0,67) | +0,12 (−0,17; 0,44) | +0,12 (−0,22; 0,49) | 109 |
| Gemma − Qwen | +0,59* (0,04; 1,15) | +0,31* (0,02; 0,62) | +0,38* (0,03; 0,74) | 114 |
| Sahabat-AI − Qwen | +0,44 (−0,03; 0,94) | +0,19 (−0,10; 0,48) | +0,26 (−0,06; 0,58) | 110 |
| Gemma − Cendol | +4,15* (3,53; 4,79) | +2,23* (1,85; 2,61) | +2,86* (2,41; 3,31) | 164 |
| Sahabat-AI − Cendol | +4,00* (3,38; 4,62) | +2,11* (1,76; 2,47) | +2,73* (2,35; 3,14) | 167 |
| Qwen − Cendol | +3,56* (2,88; 4,26) | +1,92* (1,57; 2,30) | +2,48* (2,06; 2,92) | 161 |
| Gemma − mT5 | +7,11* (6,19; 8,06) | +4,56* (3,95; 5,21) | +5,98* (5,20; 6,83) | 174 |
| Sahabat-AI − mT5 | +6,96* (6,14; 7,86) | +4,44* (3,88; 5,02) | +5,86* (5,13; 6,65) | 179 |
| Qwen − mT5 | +6,51* (5,61; 7,46) | +4,24* (3,65; 4,88) | +5,60* (4,86; 6,44) | 175 |
| Cendol − mT5 | +2,95* (2,20; 3,79) | +2,32* (1,77; 2,95) | +3,12* (2,39; 3,92) | 146 |

`*` = signifikan (interval tidak memuat nol).

## Temuan

1. **Tiga model teratas tetap sangat dekat.** Gemma dan Sahabat-AI tidak berbeda signifikan, begitu pula Sahabat-AI
   dan Qwen. Gemma kini signifikan di atas Qwen, tetapi selisihnya tipis (+0,59 BLEU, batas bawah interval 0,04).
   Pada 100 abstrak sebelumnya, selisih ini tidak signifikan (+0,61 BLEU, interval −0,12 sampai 1,38). Jadi
   tambahan data mempersempit interval, bukan mengubah besar selisih.
2. **Cendol dan mT5 tetap di bawah tiga model teratas.** Semua pasangan yang melibatkan Cendol atau mT5 signifikan
   pada ketiga metrik, dan Cendol signifikan di atas mT5.
3. **Efek tuning terkecil pada Gemma.** Sesudah tuning, hanya 126 dari 200 abstrak yang chrF-nya membaik, dibanding
   171 pada Sahabat-AI dan 174 pada Qwen. Gemma sudah kuat sebelum tuning (chrF 75,67).
4. **Baseline Cendol dan mT5 tidak bermakna** (BLEU 0,15 dan 0,35). Kenaikannya adalah perolehan kemampuan
   menerjemahkan, bukan peningkatan mutu.

## Kecocokan dengan run training (100 abstrak putaran 1)

Keluaran inferensi ulang dibandingkan dengan prediksi run training pada 100 abstrak yang sama:

| Model | Sama persis (sebelum tuning) | Sama persis (sesudah tuning) |
|---|---|---|
| Qwen3.5-4B | 100/100 | 100/100 |
| Cendol-7B | 100/100 | 98/100 |
| mT5-XL | 100/100 | 99/100 |
| Gemma 4 E4B | 95/100 | 95/100 |
| Sahabat-AI 8B | 97/100 | 93/100 |

Selisih skor pada 100 abstrak itu paling besar sekitar 0,05 BLEU. Perbedaan kecil ini berasal dari pembulatan
numerik GPU saat decoding, jadi skor 200 abstrak sebanding dengan run training.

## Waktu inferensi (200 abstrak, sebelum + sesudah tuning)

| Model | Menit |
|---|---|
| mT5-XL | 40,2 |
| Gemma 4 E4B | 61,7 |
| Qwen3.5-4B | 89,5 |
| Cendol-7B | 95,7 |
| Sahabat-AI 8B | 95,7 |
