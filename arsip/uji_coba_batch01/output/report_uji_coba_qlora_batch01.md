# Report Uji Coba QLoRA Batch 1

Tanggal: 16 November 2026 · Notebook: `UAS/notebooks/uji_coba_qlora_batch01.ipynb` (Kaggle, Tesla T4)

## Setup
| | |
|---|---|
| Model | Qwen2.5-1.5B-Instruct, 4-bit NF4 (QLoRA) |
| Data | 100 abstrak batch 1: 80 latih, 20 uji (seed 42) |
| LoRA | rank 16, alpha 32, dropout 0,05, semua layer linear; 18,5 juta parameter dilatih (1,18% dari 1,56 miliar) |
| Training | 3 epoch, learning rate 2e-4 (cosine), batch efektif 4, fp16; waktu 287 detik |
| Memori GPU | model 4-bit hanya 1,15 GB |
| Acuan uji | Terjemahan guru (sementara; data uji final dari SINTA) |

## Hasil

| Sistem | BLEU | chrF |
|---|---|---|
| Qwen2.5-1.5B sebelum tuning | 26,16 | 59,05 |
| Qwen2.5-1.5B sesudah QLoRA (80 abstrak) | **41,67** | **70,90** |
| Selisih | +15,51 | +11,85 |

- **20 dari 20 abstrak uji membaik** (chrF per abstrak).
- Panjang keluaran rata-rata: sebelum tuning 167 kata, sesudah 182 kata, acuan 186 kata.

## Temuan dari contoh
1. **Sebelum tuning, model sering meringkas dan menulis ulang**, bukan menerjemahkan. Contoh SCO_0185 (chrF 26,3) dan SCO_2092 (38,9): kalimat pembuka sumber dilewati dan isi dipadatkan. Sesudah tuning, model menerjemahkan kalimat demi kalimat, sehingga skornya naik ke 68,5 dan 71,8.
2. **Kesalahan kosakata masih ada sesudah tuning.** Contohnya "rice" diterjemahkan "kedelai" (SCO_2115), ada kata yang tidak ada di KBBI seperti "dipelopotkan" (SCO_0185), dan campuran Inggris-Indonesia seperti "Robots mobile" dan "localisasi" (SCO_2092).
3. Kenaikan terbesar ada pada **format dan kelengkapan** terjemahan. Kenaikan kualitas kosakata diharapkan datang dari data yang lebih banyak dan model 3B.

## Catatan untuk interpretasi
- Data uji hanya 20 abstrak dan acuannya dibuat guru, sehingga skor ini mengukur kedekatan dengan gaya guru. Ini **belum** hasil akhir.
- Hasil ini tidak bertentangan dengan Vieira dkk. (2024): di sana data kecil merugikan model 8B yang sudah kuat menerjemahkan, sedangkan di sini baseline 1,5B masih lemah dalam mengikuti instruksi "terjemahkan", jadi sedikit data sudah membantu.

## File
- `skor_batch01.csv`: tabel skor
- `hasil_uji_batch01.csv`: 20 abstrak uji dengan sumber, acuan, terjemahan sebelum/sesudah, chrF per abstrak
- `adapter_qlora_batch01/`: adapter LoRA hasil training
- `uas-nlp-uji-coba-qlora-batch01.log`: log run Kaggle
