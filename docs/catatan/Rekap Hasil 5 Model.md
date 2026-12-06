# Rekap Hasil 5 Model (dicatat 2026-11-24)

Semua lima model sudah selesai dijalankan dengan notebook yang sama (QLoRA 4-bit, 2 epoch, 1.800 latih, 200 val, 100 tes SINTA 2). Angka diambil dari `skor.csv`, `skor_test.csv`, dan `info_run.json` (atau dari output notebook bila zip tidak ada).

## 1. Skor tes SINTA (hasil utama laporan; acuan = abstrak Indonesia tulisan penulis)

| Peringkat | Model | BLEU sebelum | BLEU sesudah | chrF sebelum | chrF sesudah | Abstrak membaik |
|---|---|---|---|---|---|---|
| 1 | Gemma 4 E4B | 45,19 | **51,43** | 76,14 | **77,15** | 61/100 |
| 2 | Sahabat-AI 8B | 46,41 | 51,06 | 73,78 | 76,81 | 86/100 |
| 3 | Qwen3.5-4B | 43,55 | 50,82 | 73,23 | 76,70 | 87/100 |
| 4 | Cendol-LLaMA2-7B | 0,16 | 47,33 | 11,21 | 74,67 | 100/100 |
| 5 | mT5-XL | 0,41 | 44,57 | 7,66 | 72,57 | 100/100 |

## 2. Skor val (acuan = terjemahan guru, jadi mengukur kedekatan dengan Claude)

| Model | BLEU sebelum | BLEU sesudah | chrF sebelum | chrF sesudah |
|---|---|---|---|---|
| Gemma 4 E4B | 54,24 | **73,47** | 82,39 | **88,17** |
| Qwen3.5-4B | 52,57 | 71,81 | 78,93 | 87,31 |
| Sahabat-AI 8B | 50,91 | 70,93 | 76,45 | 87,03 |
| Cendol-LLaMA2-7B | 1,29 | 64,96 | 16,66 | 83,86 |
| mT5-XL | 0,30 | 55,80 | 5,65 | 79,19 |

## 3. Waktu dan konfigurasi

| Model | GPU | Training | Total (termasuk tes) | LR | LoRA r | max_len | Presisi | Checkpoint terbaik |
|---|---|---|---|---|---|---|---|---|
| Gemma 4 E4B | T4 x2 | 117 mnt | 207 mnt (3,4 jam) | 2e-4 | 16 | 1536 | fp16 | 224 |
| mT5-XL | T4 | 225 mnt | 279 mnt (4,7 jam) | 5e-4 | 32 | 832 | fp32 | 226 |
| Sahabat-AI 8B | T4 | 254 mnt | 386 mnt (6,4 jam) | 2e-4 | 16 | 1664 | fp16 | 224 |
| Cendol-7B | T4 | 251 mnt | 395 mnt (6,6 jam) | 2e-4 | 16 | 2048 | fp16 | 226 |
| Qwen3.5-4B | T4 | 493 mnt | 626 mnt (10,4 jam) | 2e-4 | 16 | 1536 | fp32 | 226 |

Eval loss Cendol turun mulus 0,248 → 0,213 → 0,204 → 0,202 (step 56/112/168/224), mendatar. Eval loss mT5 0,664 → 0,449, juga mendatar.

## 4. Pengamatan

1. **Tiga teratas hampir seri di data tes.** Gemma (51,43), Sahabat (51,06), Qwen (50,82) hanya berbeda 0,6 BLEU dan 0,45 chrF. Dengan 100 abstrak, selisih sekecil itu hampir pasti tidak signifikan; jangan klaim "Gemma terbaik" tanpa bootstrap. Bootstrap berpasangan (2.000 resampel, lihat bagian 5b) memastikan: Gemma, Sahabat, dan Qwen **tidak berbeda signifikan** satu sama lain; ketiganya signifikan di atas Cendol, dan Cendol di atas mT5.
2. **Gemma paling efisien.** Skor tertinggi di val dan tes dengan waktu paling singkat (3,4 jam). Qwen hampir tiga kali lebih lama tetapi tidak lebih baik.
3. **Kenaikan akibat tuning di data tes kecil untuk model yang baseline-nya sudah bagus.** Gemma +6,24 BLEU / +1,01 chrF, Sahabat +4,65 / +3,03, Qwen +7,27 / +3,47. Pada Gemma hanya 61 dari 100 abstrak membaik (chrF) dan kenaikan chrF-nya tipis. Artinya tuning di data guru lebih banyak menyesuaikan gaya ke Claude (lihat kenaikan besar di val, +19–20 BLEU) daripada meningkatkan kualitas umum. Ini temuan penting untuk bagian diskusi laporan.
4. **Baseline Cendol dan mT5 tidak bermakna.** Cendol sebelum tuning menghasilkan sekitar 48 kata per abstrak (acuan 177), isinya melenceng; mT5 hanya `<extra_id>`. Kenaikan +64 / +55 BLEU pada keduanya bukan "kualitas model", jadi bandingkan skor akhir, bukan selisih.
5. **Gemma dan Sahabat memakai gaya keluaran berbeda sebelum tuning.** Baseline Gemma memakai LaTeX (`$N$`, `\epsilon`, `\triangleq`) dan kata "diskonto/imbalan"; Sahabat memakai "penghargaan/kesalahan/tindakan". Setelah tuning keduanya mengikuti gaya guru ("reward", "galat", "aproksimasi"). Bahan bagus untuk contoh kualitatif.
6. **Urutan val dan tes berbeda.** Val: Gemma > Qwen > Sahabat > Cendol > mT5. Tes: Gemma > Sahabat > Qwen > Cendol > mT5. Posisi Cendol dan mT5 di dua bawah konsisten di keduanya.

## 5. Lokasi data

| Model | Berkas |
|---|---|
| Qwen3.5-4B | `hasil/qwen35_4b/` (skor, prediksi, adapter, log kernel `kaggle_run.log`); kernel Kaggle `iwayansatya/uas-nlp-qlora-qwen35-4b`; notebook `notebooks/hasil_run/qlora_qwen35_4b_hasil.ipynb` |
| mT5-XL | `hasil/mt5_xl/` (diunduh dari Drive teman); notebook `notebooks/hasil_run/qlora_mt5_xl_hasil.ipynb` |
| Cendol-7B | `hasil/cendol_7b/` (lengkap: adapter, prediksi val dan tes, skor, log, loss.png); notebook `notebooks/hasil_run/qlora_cendol_7b_hasil.ipynb` |
| Gemma 4 E4B | `hasil/gemma4_e4b/` (lengkap); notebook `notebooks/hasil_run/qlora_gemma4_e4b_hasil.ipynb` |
| Sahabat-AI 8B | `hasil/sahabatai_8b/` (lengkap); notebook `notebooks/hasil_run/qlora_sahabatai_8b_hasil.ipynb` |

Skrip gabungan: `scripts/5_evaluasi/bandingkan_model.py` menghasilkan `hasil/rekap_skor.csv` dan `hasil/bootstrap_berpasangan.csv`. Angka di zip sudah dicocokkan dengan output notebook (sama persis). Zip asli dihapus saat perapian 2026-12-05 setelah dipastikan isinya sama dengan folder yang sudah diekstrak.

## 5b. Bootstrap berpasangan pada data tes (A − B; 2.000 resampel; interval 95%)

| A | B | Selisih BLEU (CI) | Selisih chrF (CI) | Signifikan? | A menang |
|---|---|---|---|---|---|
| Gemma | Sahabat | +0,37 (−0,32 s.d. 1,06) | +0,25 (−0,19 s.d. 0,68) | tidak | 59/100 |
| Gemma | Qwen | +0,61 (−0,12 s.d. 1,38) | +0,39 (−0,01 s.d. 0,80) | tidak | 59/100 |
| Sahabat | Qwen | +0,24 (−0,40 s.d. 0,89) | +0,14 (−0,26 s.d. 0,55) | tidak | 52/100 |
| Gemma | Cendol | +4,09 (3,17 s.d. 5,05) | +2,35 (1,81 s.d. 2,87) | ya | 83/100 |
| Sahabat | Cendol | +3,72 (2,92 s.d. 4,60) | +2,10 (1,57 s.d. 2,60) | ya | 86/100 |
| Qwen | Cendol | +3,48 (2,57 s.d. 4,36) | +1,96 (1,47 s.d. 2,43) | ya | 82/100 |
| Gemma | mT5 | +6,93 (5,78 s.d. 8,07) | +4,47 (3,71 s.d. 5,21) | ya | 88/100 |
| Sahabat | mT5 | +6,56 (5,36 s.d. 7,74) | +4,22 (3,43 s.d. 4,98) | ya | 88/100 |
| Qwen | mT5 | +6,32 (5,06 s.d. 7,58) | +4,08 (3,24 s.d. 4,87) | ya | 87/100 |
| Cendol | mT5 | +2,84 (1,77 s.d. 4,09) | +2,12 (1,32 s.d. 2,91) | ya | 70/100 |

Kesimpulan: ada tiga tingkat. (1) Gemma, Sahabat, Qwen seri; (2) Cendol di bawahnya; (3) mT5 paling bawah. Karena tiga teratas seri, pemilihan model prototipe sebaiknya berdasar waktu dan ukuran: Gemma (3,4 jam latih, 4B efektif) yang paling menguntungkan, dan Sahabat-AI tidak perlu dipakai (izin dosen belum ada, tidak lebih baik).

## 6. Yang masih perlu dilakukan

1. ~~Zip Gemma dan Sahabat~~ sudah masuk (2026-11-24), skrip penggabung dan bootstrap sudah dibuat.
2. ~~Contoh kualitatif~~ sudah ada di `Contoh Kualitatif Terjemahan.md` dan paper (Tabel 7).
3. Izin dosen untuk Sahabat-AI 8B (hasilnya sudah ada, tetapi dosen belum menyetujui).
4. Memilih model prototipe website: kandidat kuat Gemma 4 E4B (skor tertinggi, paling cepat dilatih); ukur kecepatan inferensi sebelum memutuskan.
5. ~~Validasi pakar atas terjemahan Claude~~ sudah dicantumkan di paper revisi (25 Nov). Masih terbuka: pemeriksaan manusia atas ±20 abstrak tes, dan pencatatan model Claude yang menerjemahkan batch 01–07 dan 13–20.
