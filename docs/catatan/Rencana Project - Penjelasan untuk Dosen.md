# Fine-tuning LLM Open Source Ringan untuk Terjemahan Abstrak Ilmiah Inggris→Indonesia

Rencana project UAS NLP, per 16 November 2026.

## 1. Project ini tentang apa?

Banyak mahasiswa dan peneliti Indonesia membaca jurnal internasional berbahasa Inggris. LLM besar seperti Claude, GPT, dan Gemini sudah bisa menerjemahkannya dengan bagus, tetapi modelnya tertutup, berbayar, dan datanya harus dikirim ke server luar.

Project ini mencoba **mengajari LLM open source yang kecil**, misalnya Qwen2.5 3B, supaya bisa menerjemahkan abstrak ilmiah bidang informatika dari bahasa Inggris ke bahasa Indonesia dengan kualitas mendekati LLM besar. Model kecil ini gratis dan bisa dijalankan sendiri.

Caranya disebut **knowledge distillation**:
- **Guru:** LLM tertutup yang kuat (Claude Opus 5.5) menerjemahkan ribuan abstrak.
- **Murid:** LLM open source kecil dilatih (fine-tuning QLoRA) dengan pasangan abstrak Inggris dan terjemahan guru.
- Yang diukur: **seberapa jauh murid membaik** dibanding sebelum dilatih, lalu posisinya dibandingkan dengan LLM tertutup lain (GPT dan Gemini) sebagai referensi.

Guru hanya dipakai untuk membuat data latih dan tidak ikut diuji. Dengan begitu tidak ada sistem yang diuntungkan karena dinilai dengan jawabannya sendiri.

## 2. Rumusan masalah

1. Seberapa besar fine-tuning meningkatkan kualitas terjemahan abstrak ilmiah Inggris→Indonesia pada LLM open source ringan?
2. Bagaimana kualitas model hasil fine-tuning dibandingkan dengan LLM tertutup (GPT dan Gemini)?
3. Kesalahan terjemahan apa yang masih sering muncul setelah fine-tuning?

## 3. Alur project

```mermaid
flowchart TD
    A[Scopus API<br/>2.600 abstrak Inggris] --> B[Preprocessing<br/>cleaning dan filter]
    B --> C[Guru: Claude Opus 5.5<br/>terjemahkan ke Indonesia]
    C --> D[QC otomatis + cek manual sampel]
    D --> E[Data latih dan validasi]
    E --> F[Fine-tuning QLoRA<br/>Qwen2.5 di Kaggle T4]
    G[Abstrak SINTA dwibahasa<br/>terjemahan manusia] --> H[Data uji netral]
    F --> I[Evaluasi]
    H --> I
    J[Model sebelum tuning] --> I
    K[LLM tertutup pembanding<br/>GPT dan Gemini] --> I
```

## 4. Dataset

| Bagian | Sumber | Jumlah | Status |
|---|---|---|---|
| Abstrak Inggris (sumber) | Scopus, bidang Computer Science, artikel jurnal 2022–2025 | 2.600 abstrak (650 per tahun, 663 jurnal) | **Fix** |
| Terjemahan Indonesia (data latih) | Diterjemahkan guru (Claude Opus 5.5) | Target 2.000 abstrak (minimal ±1.000) | Sedang dikerjakan |
| Data uji | Abstrak jurnal SINTA yang ditulis dua bahasa oleh penulisnya | ±80 abstrak (2025–2026) | Belum diambil |

**Kenapa jumlahnya segitu?** Penelitian sejenis (misalnya Vieira dkk., 2024, Llama 3 + QLoRA) menunjukkan fine-tuning penerjemahan mulai efektif di atas ±5.000 kalimat, dan bagus di sekitar 10.000–15.000 kalimat. Satu abstrak rata-rata 8,5 kalimat, jadi 2.000 abstrak ≈ 17.000 kalimat.

**Kenapa data uji dari SINTA, bukan terjemahan guru?** Kalau kunci jawabannya dibuat guru, guru otomatis menang karena dinilai dengan jawabannya sendiri. Abstrak SINTA dwibahasa punya versi Indonesia yang ditulis manusia, jadi penilaiannya netral.

**Cara sampling Scopus:**
- Populasi: 583.939 artikel Computer Science berbahasa Inggris, 2022–2025. Jurnal yang juga masuk bidang non-teknologi (medis, sosial, bisnis, dll.) dibuang.
- Diambil acak seragam per tahun, sehingga tiap tahun dapat 650 abstrak.
- Maksimal 20 abstrak per jurnal, supaya tidak didominasi beberapa jurnal besar.

## 5. Preprocessing (sudah dikerjakan)

Pada abstrak Inggris (skrip `UAS/scripts/harvest_scopus.py`):
1. Buang tag HTML dan kalimat hak cipta ("© 2024 Elsevier…", "This is an open access article…").
2. Buang label abstrak terstruktur ("Purpose:", "Findings:", dll.).
3. Sambung kata yang terpotong tanda hubung, misalnya "compu-tational" → "computational" (65 abstrak).
4. Filter: buang abstrak kosong, terlalu pendek (<80 kata), terlalu panjang (>400 kata), atau berisi karakter rusak.
5. Buang duplikat (berdasarkan ID Scopus dan judul).

Hasil: 2.753 artikel diambil, 153 ditolak, **2.600 abstrak bersih**.

Untuk tahap fine-tuning:
6. Ubah tiap pasangan ke format instruksi (chat template model): *"Terjemahkan abstrak ilmiah berikut ke bahasa Indonesia"* + abstrak Inggris → terjemahan Indonesia.
7. Cek panjang token, lalu bagi data menjadi latih dan validasi.

## 6. Algoritma utama: fine-tuning QLoRA

- **Model murid:** Qwen2.5-3B-Instruct. Versi 1.5B dipakai untuk uji coba cepat.
- **Metode: QLoRA.** Model dimuat dalam 4-bit, lalu hanya adapter kecil (LoRA) yang dilatih. Cara ini membuat model miliaran parameter bisa dilatih di GPU gratis.
- **Hardware:** Kaggle, GPU T4 ×2 (16 GB).
- **Library:** Hugging Face Transformers, PEFT, bitsandbytes, sacreBLEU.
- **Hyperparameter awal:** rank LoRA 16, learning rate 2e-4, 3 epoch, panjang maksimal 1.536 token.

## 7. Evaluasi

| Sistem | Peran |
|---|---|
| Qwen2.5 sebelum fine-tuning | Baseline (batas bawah) |
| Qwen2.5 sesudah fine-tuning | Model kami |
| GPT dan Gemini | Pembanding LLM tertutup (referensi) |
| Google Translate (opsional) | Pembanding mesin penerjemah umum |

- Semua sistem diuji pada data uji SINTA yang sama, dengan kunci jawaban tulisan manusia. Claude (guru) tidak ikut diuji karena terjemahannya dipakai sebagai data latih.
- **Metrik otomatis:** BLEU, chrF, dan COMET, dihitung per abstrak utuh.
- **Hasil utama:** kenaikan skor model sesudah fine-tuning dibanding sebelumnya. Skor GPT dan Gemini dipakai untuk menunjukkan posisi model kecil kami dibanding LLM tertutup.
- **Analisis kesalahan manual** pada sampel: salah istilah, kalimat hilang/tambahan, salah makna, tata bahasa.

## 8. Progres dan rencana

| Tahap | Status |
|---|---|
| Penentuan topik dan desain | Selesai |
| Pengumpulan 2.600 abstrak Scopus | Selesai |
| Preprocessing abstrak | Selesai |
| Terjemahan oleh guru | Batch 1 selesai (100 abstrak, lolos QC otomatis) |
| Uji coba fine-tuning QLoRA (data kecil) | Selesai (lihat bagian 8a) |
| Pengumpulan data uji SINTA | Berikutnya |
| Fine-tuning penuh + evaluasi | Setelah terjemahan selesai |
| Laporan dan presentasi akhir | Terakhir |

## 8a. Hasil uji coba pertama (16 November 2026)

**Terjemahan batch 1:** 100 abstrak (25 per tahun, diambil acak) diterjemahkan guru dengan prompt di lampiran. Hasil QC otomatis:
- 100/100 abstrak punya pasangan terjemahan.
- Semua angka di sumber muncul di terjemahan.
- Rasio panjang Indonesia/Inggris rata-rata 1,06 (rentang 0,92–1,22).
- Semua terjemahan terdeteksi bahasa Indonesia.

**Uji coba algoritma utama:** Qwen2.5-1.5B-Instruct, QLoRA rank 16, 3 epoch, data 80 latih dan 20 uji. Dijalankan di Kaggle T4; training ±5 menit dan model 4-bit hanya memakai 1,15 GB memori GPU.

| Sistem | BLEU | chrF |
|---|---|---|
| Sebelum tuning | 26,16 | 59,05 |
| Sesudah QLoRA (80 abstrak) | **41,67** | **70,90** |

- Semua 20 abstrak uji membaik.
- Sebelum tuning, model sering meringkas atau menulis ulang abstrak, bukan menerjemahkannya. Sesudah tuning, model menerjemahkan kalimat demi kalimat.
- Kesalahan kosakata masih ada sesudah tuning, misalnya "rice" diterjemahkan "kedelai", kata yang tidak baku, dan campuran bahasa Inggris-Indonesia.
- Data uji ini masih sementara (20 abstrak, acuan buatan guru). Evaluasi final memakai data uji SINTA, data latih penuh, dan model 3B.

## 9. Keterbatasan

- Terjemahan data latih dibuat LLM, bukan manusia, sehingga kesalahan guru bisa ikut dipelajari murid. Ini dikurangi dengan QC otomatis dan pengecekan manual sampel.
- Abstrak Scopus hanya untuk penelitian internal dan tidak disebarkan ulang. Yang dibagikan hanya daftar DOI dan skrip.
- Versi Inggris di jurnal SINTA umumnya terjemahan dari bahasa Indonesia, jadi gayanya bisa sedikit berbeda dengan abstrak internasional.

## Lampiran: prompt terjemahan untuk guru

```
Kamu penerjemah akademik. Terjemahkan abstrak ilmiah bidang informatika berikut
dari bahasa Inggris ke bahasa Indonesia.

Aturan:
1. Gunakan bahasa Indonesia baku dengan ragam ilmiah formal, sesuai PUEBI/EYD.
2. Istilah teknis yang lazim dipakai dalam bahasa Inggris di kalangan informatika
   Indonesia (misalnya machine learning, deep learning, dataset, framework) tetap
   ditulis dalam bahasa Inggris tanpa format khusus. Istilah yang punya
   padanan baku dan lazim (misalnya "jaringan saraf", "akurasi") diterjemahkan.
3. Pertahankan semua angka, satuan, singkatan, nama metode, dan nama dataset.
   Desimal ditulis dengan koma (0.95 → 0,95).
   Jika sebuah singkatan berasal dari istilah Inggris yang diterjemahkan, tulis
   istilah Inggrisnya di dalam kurung pada kemunculan pertama, misalnya
   "jaringan pusat data (data center network, DCN)".
4. Jangan menambah, meringkas, atau menghilangkan informasi.
5. Placeholder "(Formula presented.)" disalin apa adanya.
6. Keluarkan hanya terjemahannya, tanpa komentar.
```
