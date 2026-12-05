# Panduan Presentasi: File yang Dibuka dan Cara Menjelaskannya

Urutannya mengikuti alur project. Untuk tiap tahap ada **file yang dibuka**, **bagian yang ditunjuk**, dan **kalimat penjelasan**. Nomor baris bisa diklik di VS Code (Ctrl+G → ketik nomor baris).

---

## 0. Pembuka: gambaran besar
**Buka:** `UAS/Rencana Project - Penjelasan untuk Dosen.md`
**Tunjuk:** bagian 1 (Project ini tentang apa) dan bagian 3 (diagram alur).

> "Alurnya: ambil abstrak Inggris dari Scopus, dibersihkan, diterjemahkan oleh LLM guru, lalu dipakai untuk fine-tuning model kecil Qwen, dan dievaluasi sebelum vs sesudah tuning."

---

## 1. Pengambilan data (scraping lewat API Scopus)
**Buka:** `UAS/scripts/harvest_scopus.py`

| Baris | Isi | Cara menjelaskan |
|---|---|---|
| 1–20 | Docstring: ringkasan cara kerja skrip | "Di atas ada ringkasan cara kerjanya." |
| 40–49 | `YEARS`, `MAX_PER_JURNAL = 20`, `NON_TECH`, `BASE` | "Ini query-nya: bidang Computer Science, bahasa Inggris, artikel jurnal, 2022–2025. Jurnal yang juga masuk bidang non-teknologi seperti medis atau bisnis dibuang. Maksimal 20 abstrak per jurnal." |
| 54–55 | Alamat `SEARCH` dan `ABSTRACT` | "Pakai dua API resmi Elsevier: Search API untuk mencari artikel, Abstract API untuk mengambil abstraknya. Jadi ini bukan scraping halaman web, tapi lewat API resmi." |
| 58 | `load_key()` | "API key dibaca dari file konfigurasi, tidak ditulis di kode." |
| 98–144 | `window_query`, `split_window`, `build_strata` | "Search API hanya bisa mengakses 5.000 hasil pertama per query, padahal satu tahun ada sekitar 150 ribu artikel. Jadi tiap tahun dipecah menjadi jendela-jendela tanggal yang isinya di bawah 4.500 artikel, supaya semua artikel punya peluang terambil." |
| 218–233 | `fetch_one` | "Ini sampling acaknya: pilih jendela secara acak sebanding ukurannya, lalu ambil satu artikel di posisi acak." |
| 266 | Cek batas per jurnal | "Kalau jurnalnya sudah 20 abstrak, artikel itu dilewati dan diundi ulang." |
| 269 | Panggil Abstract API | "Di sini abstraknya diambil. Aksesnya butuh VPN kampus." |
| 273–274 | Berhenti otomatis setelah 15 kali HTTP 401 | "Kalau VPN putus, skrip berhenti sendiri dan bisa dilanjutkan tanpa kehilangan data." |

**Hasilnya buka:** `UAS/data/report_harvest_scopus.md` (ringkasan angka) dan `UAS/data/scopus_abstrak_en_bersih.csv` (dataset 2.600 abstrak).

---

## 2. Preprocessing
**Masih di file yang sama:** `UAS/scripts/harvest_scopus.py`

| Baris | Isi | Cara menjelaskan |
|---|---|---|
| 149–159 | Daftar label terstruktur + pola © dan "open access" | "Ini pola teks yang dibuang: label seperti 'Purpose:' dan 'Findings:', kalimat hak cipta, dan kalimat open access." |
| 162–168 | `basic_clean` | "Fungsi cleaning: buang tag HTML, rapikan spasi, buang teks hak cipta dan label." |
| 171–184 | `reject_reason` | "Fungsi filter: abstrak ditolak kalau kosong, kurang dari 80 kata, lebih dari 400 kata, bukan teks Latin, atau ada karakter rusak." |
| 187–199 | `dehyphenate` | "Menyambung kata yang terpotong tanda hubung, misalnya 'compu-tational' jadi 'computational'. Disambung hanya kalau bentuk sambungnya memang ada di kosakata korpus." |
| 204–207 | `norm_jurnal` | "Menyamakan nama jurnal, karena dua API menulis nama yang sama dengan tanda baca berbeda." |
| 328 | Pemanggilan `dehyphenate` saat export | "Penyambungan kata dilakukan di akhir, saat dataset bersih disimpan." |

**Preprocessing tahap training** ada di notebook, bagian 2 (lihat poin 4).

---

## 3. Data latih: terjemahan oleh guru + QC
**Buka:** `UAS/Rencana Project - Penjelasan untuk Dosen.md`, bagian **Lampiran** → prompt terjemahan.

> "Terjemahan dibuat Claude Opus 5.5 dengan prompt ini. Aturannya: bahasa baku ragam ilmiah, istilah teknis yang lazim tetap bahasa Inggris, angka dipertahankan dengan desimal koma, tidak boleh menambah atau meringkas."

**Buka:** `UAS/scripts/gabung_terjemahan.py`

| Bagian | Cara menjelaskan |
|---|---|
| `baca_tgt` | "Menggabungkan file terjemahan dengan abstrak sumbernya berdasarkan ID." |
| `angka` dan loop di `main` | "QC otomatis: mengecek semua angka di sumber muncul di terjemahan, rasio panjang wajar, dan teksnya benar-benar bahasa Indonesia." |

**Hasilnya buka:**
- `UAS/data/terjemahan/batch01_qc.txt`: ringkasan QC (100/100, rasio 1,06).
- `UAS/data/terjemahan/review_batch01.html`: tampilan berdampingan Inggris–Indonesia, kalau dosen ingin melihat contoh.

---

## 4. Algoritma utama: fine-tuning QLoRA
**Buka:** notebook di Kaggle, https://www.kaggle.com/code/iwayansatya/uas-nlp-uji-coba-qlora-batch01
(salinan lokal: `UAS/notebooks/uji_coba_qlora_batch01.ipynb`)

| Bagian notebook | Cara menjelaskan |
|---|---|
| Cell konfigurasi | "Model Qwen2.5-1.5B-Instruct, rank LoRA 16, 3 epoch, learning rate 2e-4." |
| **1. Data** | "100 abstrak dibagi 80 latih dan 20 uji." |
| **2. Preprocessing: format instruksi** | "Tiap pasangan diubah ke format chat: perintah + abstrak Inggris, jawabannya terjemahan Indonesia. Output cell ini menunjukkan bentuk prompt-nya dan panjang token." |
| **3. Muat model 4-bit** | "Model dimuat dalam 4-bit, jadi hanya makan 1,15 GB memori GPU." |
| **4. Baseline** | "Model sebelum dilatih menerjemahkan 20 abstrak uji: BLEU 26, chrF 59." |
| **5. Fine-tuning QLoRA** | "Loss hanya dihitung di bagian terjemahan. Yang dilatih cuma adapter LoRA, 1,2% dari parameter model." Tunjuk **grafik loss** yang menurun. |
| **6–7. Sesudah tuning dan perbandingan** | "Sesudah tuning: BLEU 42, chrF 71, dan 20 dari 20 abstrak membaik." Tunjuk contoh berdampingan sumber, acuan, sebelum, sesudah. |

**Ringkasan hasil:** `UAS/kaggle/output_batch01/report_uji_coba_qlora_batch01.md`

---

## Kalau dosen minta kodenya dijalankan langsung
Dua perintah ini aman dijalankan di laptop: tidak butuh VPN atau API, dan cepat.

```bash
cd "D:/Tugas Kuliah/Tugas Kuliah Sem 5/NLP/UAS/scripts"
python gabung_terjemahan.py --batch batch01
```
Menampilkan ringkasan QC terjemahan.

```bash
python harvest_scopus.py --hanya-export
```
Menyusun ulang dataset bersih dari data mentah yang sudah ada, termasuk menyambung kata, lalu menampilkan ringkasannya.

**Jangan** menjalankan `harvest_scopus.py` tanpa `--hanya-export` saat presentasi. Perintah itu akan menghubungi API Scopus, butuh VPN kampus, dan memakai kuota.

Untuk notebook, cukup tunjukkan output yang sudah ada di Kaggle. Menjalankan ulang butuh waktu ±15 menit.

---

## Pertanyaan yang mungkin muncul tentang kode

| Pertanyaan | Jawaban |
|---|---|
| "Ini scraping?" | "Bukan scraping halaman web. Datanya diambil lewat API resmi Elsevier/Scopus dengan API key." |
| "Kenapa tidak ambil 2.600 artikel teratas saja?" | "Supaya sampelnya mewakili populasi. Kalau ambil teratas, hasilnya bias ke artikel tertentu, jadi kami ambil acak per tahun." |
| "Kenapa ada batas 20 per jurnal?" | "Supaya data tidak didominasi beberapa jurnal besar." |
| "Kenapa dipotong 80–400 kata?" | "Di bawah 80 kata biasanya bukan abstrak lengkap. Di atas 400 kata terlalu panjang untuk diproses model kecil." |
| "QLoRA itu apa?" | "Model dikompres jadi 4-bit supaya muat di GPU kecil, lalu yang dilatih hanya adapter kecil (LoRA), bukan seluruh model." |
| "BLEU dan chrF itu apa?" | "Ukuran kemiripan terjemahan model dengan terjemahan acuan. BLEU menghitung kecocokan kata, chrF menghitung kecocokan karakter. Makin tinggi makin mirip." |
