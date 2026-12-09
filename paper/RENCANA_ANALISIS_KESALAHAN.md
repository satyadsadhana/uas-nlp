# Rencana: Analisis Kesalahan (Error Analysis) dan Interpretasi Linguistik

Disusun 2026-12-09, skema disepakati kelompok pada hari yang sama.

Status (2026-12-09): sudah dieksekusi. Label diverifikasi kelompok dalam rapat Zoom, rekap final ada di
`hasil/analisis_kesalahan/rekap_kategori.csv`, dan paper di Google Docs sudah diperbarui. Di paper, tabelnya
bernomor Tabel 8 (rekap) dan Tabel 9 (contoh), menggantikan Tabel 8 dan 9 lama, jadi tidak perlu penomoran ulang.

## Kenapa dikerjakan

- Rubrik UAS (`Penilaian UAS NLP.pdf`): aspek berbobot 55% menyebut "kedalaman analisis kesalahan (error
  analysis) dan interpretasi linguistik terhadap hasil prediksi model". Sesi tanya jawab (20%) juga menilai
  "temuan analisis kesalahan".
- Arahan dosen: analisis kesalahan dilakukan sendiri oleh kelompok, dengan **sampel minimal 50**.
- Kondisi sekarang (subbab 4.7 di Google Docs, tab "Revisi 200 abstrak"): hanya dua contoh (Tabel 8 SINTA_0564,
  Tabel 9 SINTA_0522).
- Batasan: waktu kelompok sudah sempit, jadi pemeriksaan manual dibuat seringan mungkin.

## Skema yang disepakati

**50 kalimat yang sama untuk kelima model.**

1. Ambil 50 abstrak tes secara acak dari 200 (seed 42), proporsional per jurnal (JTIIK 94, JNTETI 87,
   RESTI 19 → kira-kira 23/22/5).
2. Dari setiap abstrak ambil **satu kalimat** (acak, seed 42).
3. Untuk setiap kalimat, jejerkan: kalimat sumber (Inggris), acuan penulis (Indonesia), dan terjemahan kelima
   model sesudah fine-tuning. Total 50 kalimat × 5 model = 250 terjemahan.
4. Claude mengisi **pra-label** kesalahan untuk ke-250 terjemahan, lengkap dengan alasan singkat.
5. Anggota kelompok **memverifikasi**: setuju, ganti label, atau hapus. Label akhir adalah keputusan kelompok.

Alasan memilih skema ini (bukan "10 abstrak berbeda per model" atau abstrak utuh):
- Semua model dinilai pada kalimat yang sama, jadi perbandingan antarmodel adil (prinsip yang sama dengan uji
  bootstrap berpasangan di paper).
- Sampelnya benar-benar 50 teks yang berbeda, sesuai arahan dosen.
- Beban baca kecil: 250 kalimat (±25 kata) ≈ 25 abstrak, bukan 50 abstrak utuh.

Yang **tidak** dikerjakan (karena waktu): deteksi otomatis pada 200 abstrak, anotasi abstrak utuh, dan
kesepakatan antarpenilai (Cohen's kappa). Kappa tetap dicatat sebagai keterbatasan (Tabel 10 no. 3 sudah ada).

## Data

- Keluaran model: `hasil/<model>/uji200/prediksi_test.csv` untuk `gemma4_e4b`, `sahabatai_8b`, `qwen35_4b`,
  `cendol_7b`, `mt5_xl`.
- Kolom yang dipakai: `id`, `jurnal`, `tahun`, `abstrak_en` (sumber), `abstrak_id` (acuan penulis),
  `pred_tuning` (terjemahan sesudah fine-tuning).

### Pemecahan dan penyejajaran kalimat
- Pecah sumber, acuan, dan kelima keluaran menjadi kalimat. Hati-hati dengan titik pada singkatan dan
  desimal (misalnya "et al.", "0.95", "e.g.").
- Jumlah kalimat Inggris dan Indonesia rata-rata sama (10,9), jadi penyejajaran per urutan kalimat biasanya
  aman.
- Kalau jumlah kalimat salah satu keluaran berbeda dari sumber, pilih kalimat lain di abstrak yang sama yang
  sejajar untuk semua; kalau tidak ada, sejajarkan manual dan beri catatan.
- Simpan daftar sampel (`id`, indeks kalimat) agar bisa diulang.

## Kategori kesalahan

Skema MQM yang disederhanakan, mengacu pada Freitag et al. (2021) yang sudah ada di daftar pustaka.

| Kategori | Contoh dari data |
|---|---|
| Salah makna | *crowding* → "kepadatan" (Gemma, SINTA_0564) |
| Informasi terlewat | |
| Informasi bertambah | |
| Istilah tidak diterjemahkan | *swarming* dibiarkan (Qwen, mT5) |
| Bentuk kata/imbuhan tidak lazim | "kebergunaan" (Cendol), "skenario-senario" (mT5) |
| Susunan frasa mengikuti Inggris | "NPC crowding" alih-alih "kerumunan NPC" (mT5) |
| Serapan tidak baku | "disubmisikan", "prosekusi" (mT5) |
| Angka/ejaan/tanda baca | desimal titik, angka berubah |

Aturan pelabelan:
- Tingkat keparahan: **minor** (makna tetap tersampaikan) atau **mayor** (makna berubah atau menyesatkan).
- Satu terjemahan boleh punya lebih dari satu kesalahan.
- Istilah Inggris yang **juga dibiarkan oleh acuan penulis** (misalnya *cyberbullying*) tidak dihitung sebagai
  kesalahan.
- Perbedaan gaya yang tetap benar (misalnya "bergerombol" vs "berkerumun") tidak dihitung sebagai kesalahan.

## Lembar verifikasi

File `hasil/analisis_kesalahan/lembar_verifikasi.xlsx`, satu baris per kalimat × model:

| Kolom | Isi |
|---|---|
| no_kalimat, id, jurnal, tahun | Identitas sampel |
| sumber, acuan | Kalimat Inggris dan acuan penulis |
| model, terjemahan | Model dan keluarannya |
| pra_label, keparahan, alasan | Diisi Claude |
| keputusan | Diisi anggota: setuju / ganti / hapus |
| label_akhir, keparahan_akhir, catatan | Diisi anggota kalau mengganti |
| pemeriksa | Nama anggota |

Pembagian kerja: 5 anggota × 10 kalimat (masing-masing 50 terjemahan). Perkiraan 20–30 detik per terjemahan,
jadi sekitar 25 menit per orang.

## Yang tampil di paper

### Tabel 11: rekap jumlah kesalahan
Bukti bahwa 50 sampel benar-benar diperiksa. Isinya hanya jumlah, tanpa statistik tambahan.

**Tabel 11. Jumlah kesalahan per kategori pada 50 kalimat sampel.**

| Kategori kesalahan | Gemma | Sahabat-AI | Qwen | Cendol | mT5 |
|---|---|---|---|---|---|
| Salah makna | … | … | … | … | … |
| Informasi terlewat | … | … | … | … | … |
| Informasi bertambah | … | … | … | … | … |
| Istilah tidak diterjemahkan | … | … | … | … | … |
| Bentuk kata/imbuhan tidak lazim | … | … | … | … | … |
| Susunan frasa mengikuti Inggris | … | … | … | … | … |
| Serapan tidak baku | … | … | … | … | … |
| Angka/ejaan/tanda baca | … | … | … | … | … |
| **Total kesalahan** | … | … | … | … | … |
| **Kalimat tanpa kesalahan (dari 50)** | … | … | … | … | … |

Paragraf di bawahnya menjelaskan kategori yang paling sering per model, misalnya "Kesalahan paling sering pada
mT5 adalah istilah yang tidak diterjemahkan (… dari 50 kalimat), sedangkan pada Gemma …".

### Tabel 12: contoh kesalahan dan interpretasi linguistik
Menggantikan Tabel 8 dan Tabel 9 yang sekarang. Berisi 5–10 baris yang diambil **dari 50 sampel di atas**,
utamakan kategori yang paling sering. Kata yang salah dicetak tebal.

**Tabel 12. Contoh kesalahan dan interpretasi linguistiknya.**

| No | Model | Sumber | Keluaran model (kesalahan tebal) | Seharusnya | Kategori | Interpretasi linguistik |
|---|---|---|---|---|---|---|
| 1 | Gemma | *NPC crowding without a method* | **kepadatan** NPC tanpa metode | kerumunan NPC | Salah makna | Polisemi: *crowding* bisa berarti "kerumunan" atau "kepadatan"; konteks perilaku NPC menuntut "kerumunan" |
| 2 | mT5 | *NPC crowding with the flocking method* | **NPC crowding** dengan metode *flocking* | kerumunan NPC | Tidak diterjemahkan; susunan Inggris | Bahasa Inggris berpola menerangkan–diterangkan, bahasa Indonesia diterangkan–menerangkan; model menyalin urutan sumber |
| 3 | Cendol | *a good level of usability* | tingkat **kebergunaan** yang baik | tingkat kegunaan | Bentuk kata tidak lazim | Konfiks ke-an ditempel ke bentuk berimbuhan "berguna"; bentuk bakunya "kegunaan" dari kata dasar "guna" |
| 4 | Qwen | *interactive swarming behavior* | perilaku **swarming** yang interaktif | perilaku berkerumun | Tidak diterjemahkan | Padanan ber- + kata dasar ("berkerumun") tersedia, tetapi model mempertahankan istilah Inggris |
| 5 | mT5 | *was submitted to* | **disubmisikan** ke | diajukan ke | Serapan tidak baku | Kata Inggris *submit* diserap lalu diberi imbuhan di-…-kan, padahal padanan bakunya sudah ada |

Baris di atas hanya contoh format dari data yang sudah ada. Baris akhir diambil dari 50 sampel; kalau
SINTA_0564 atau SINTA_0522 tidak terambil sebagai sampel, contohnya diganti dengan kalimat dari sampel.

### Tataran interpretasi linguistik
Gunakan tataran berikut di kolom interpretasi dan paragraf pembahasan:
- **Sintaksis**: pola diterangkan–menerangkan (Indonesia) vs menerangkan–diterangkan (Inggris).
- **Morfologi**: konfiks ke-an, awalan ber-, reduplikasi yang salah.
- **Leksikal/semantik**: polisemi dan pemilihan padanan menurut konteks.
- **Serapan**: serapan langsung dari bahasa Inggris padahal padanan bakunya sudah ada.

Kaitkan dengan temuan yang sudah ada di Discussion 5.1: fine-tuning menyeragamkan istilah sesuai glosarium guru,
tetapi kesalahan makna dasar (misalnya "kepadatan") tetap ada.

Template mewajibkan referensi berbahasa Inggris, idealnya 2022–2026. Kalau perlu rujukan tata bahasa
Indonesia, cari sumber berbahasa Inggris dan perhatikan batas jumlah referensi lama.

## Perubahan di paper

Edit di Google Docs, tab **"Revisi 200 abstrak"** (dokumen `1qWLmUabIzre3xYco1UqnDX8WTBcQu_ns4jxoku4FQzY`):

- **4.7 Analisis kualitatif** → ganti isinya menjadi analisis kesalahan: prosedur singkat, Tabel 11, paragraf
  rekap, Tabel 12, dan paragraf interpretasi linguistik. Tabel 8 dan 9 lama dihapus (digantikan Tabel 12).
  Paragraf SINTA_0522 tentang keterbatasan metrik boleh dipertahankan sebagai satu paragraf tanpa tabel,
  karena dirujuk di Discussion 5.4.
- **3.2.10 Evaluasi** → tambah satu paragraf: 50 kalimat dari 50 abstrak acak, kategori MQM sederhana,
  pra-label LLM yang diverifikasi anggota kelompok.
- **Discussion** → satu paragraf temuan kesalahan; perbarui Tabel 10 no. 6 (penilaian manusia sudah
  dilakukan secara terbatas), no. 3 tetap (kappa belum diukur).
- **Abstrak dan Conclusion** → satu kalimat temuan utama kesalahan.
- Nomor tabel bergeser karena Tabel 8 dan 9 diganti; periksa semua rujukan "Tabel N" di teks.
- Lampiran: sebut bahwa lembar verifikasi lengkap tersedia di repo GitHub.

Gaya yang harus diikuti (sudah diseragamkan di tab itu): istilah asing miring, label "Tabel N."/"Gambar N."
tebal, caption 10 pt, isi tabel 10 pt, paragraf isi 12 pt, sitasi APA 7, judul bab berbahasa Inggris.

Catatan: `paper/script/content.py` belum mengikuti perubahan terbaru di Docs (judul bab berbahasa Inggris,
dosen sebagai penulis, sitasi "H. Xu", urutan Kocmi, ukuran font). Sinkronkan dulu kalau DOCX mau dibangun
ulang dari skrip.

## Keluaran yang diharapkan

1. Skrip `scripts/5_evaluasi/sampel_kesalahan.py`: memilih sampel, memecah dan menyejajarkan kalimat, membuat
   lembar verifikasi, dan setelah verifikasi menghitung rekap Tabel 11.
2. Folder `hasil/analisis_kesalahan/`: `sampel_50.csv`, `lembar_verifikasi.xlsx`, `rekap_kategori.csv`.
3. Perubahan paper seperti di atas.

## Urutan kerja

1. Jalankan skrip pemilihan sampel dan buat lembar verifikasi; cek penyejajaran kalimat.
2. Claude mengisi pra-label dan alasannya untuk 250 terjemahan.
3. Bagikan lembar ke 5 anggota (10 kalimat per orang) untuk diverifikasi.
4. Hitung rekap Tabel 11 dari label akhir.
5. Pilih 5–10 contoh untuk Tabel 12 dan tulis interpretasi linguistiknya.
6. Tulis perubahan di Google Docs (4.7, 3.2.10, Discussion, Tabel 10, abstrak, Conclusion) dan periksa
   nomor tabel.
7. Cek ulang angka di teks terhadap `rekap_kategori.csv`.
