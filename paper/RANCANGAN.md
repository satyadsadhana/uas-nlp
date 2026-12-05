# Rancangan Paper UAS NLP Kelompok 9 (belum ditulis, hanya rencana)

Dibuat 2026-11-24. Dasar: `Format UAS FP Paper (1).docx` dari dosen, hasil di `UAS/Rekap Hasil 5 Model.md`, `UAS/Contoh Kualitatif Terjemahan.md`, dan `UAS/Konteks Session - Training sampai Hasil Qwen dan mT5.md`.

## 1. Keputusan

| Hal | Keputusan |
|---|---|
| Judul | **Machine Translation Abstrak Ilmiah Informatika Inggris–Indonesia dengan Distilasi LLM dan QLoRA: Perbandingan Lima Model Open-Weight** |
| Penulis | Zahwa Mayriska Alifia, Andi Marcella Caya, I Wayan Satya Dharma Sadhana, Hasna Salsabila, Marcellius Billy Navyantama (Kelompok 9) |
| Bahasa | Indonesia, tanpa abstrak Inggris. Istilah teknis yang lazim tetap Inggris dan dicetak miring saat pertama muncul. |
| Gaya | Formal akademik. Em dash tetap boleh (tidak dipilih "tanpa em dash"), tidak ada humanize otomatis. |
| Template | Isi di atas `Format UAS FP Paper (1).docx` (Letter 21,59 × 27,94 cm, margin 2,54 cm, satu kolom, judul 16 pt tengah, judul bab 14 pt tebal, style `JISEBI Abstract text/keywords`). |
| Visual | Banyak, tiap bab utama punya visual. |
| Referensi | Dicari dan diverifikasi lewat web search, APA 7, minimal 30 bahasa Inggris, maksimal 5 yang lebih tua dari 3–5 tahun. |
| Bentuk | Draf dulu. Belum ada paper final. |

Catatan template: nama bagian di template berbahasa Inggris (Abstract, Introduction, Related Works, Methods, Result, Discussion, Conclusion, References). Karena paper berbahasa Indonesia, nama bagian diterjemahkan: **Abstrak, Pendahuluan, Penelitian Terkait, Metode, Hasil, Pembahasan, Kesimpulan, Daftar Pustaka**. Label abstrak: **Latar Belakang, Tujuan, Metode, Hasil, Kesimpulan**. Template tidak memakai style Heading, jadi judul bab dibuat sebagai Normal tebal 14 pt seperti di file aslinya.

## 2. Alur dan isi tiap bagian

### Abstrak (±200 kata, format 5 label, 5 kata kunci)
Kata kunci: *machine translation*, QLoRA, distilasi pengetahuan, abstrak ilmiah, bahasa Indonesia.
- **Latar Belakang:** abstrak ilmiah didominasi bahasa Inggris, LLM tertutup mahal dan tidak bisa dijalankan sendiri, model terbuka kecil lemah di ragam ilmiah, data paralel abstrak informatika Inggris–Indonesia nyaris tidak ada.
- **Tujuan:** menguji apakah distilasi dari LLM guru ke model open-weight lewat QLoRA menghasilkan penerjemah abstrak yang layak, dan model mana yang paling efisien.
- **Metode:** 2.000 abstrak Scopus Computer Science 2022–2025 diterjemahkan guru, lima model di-fine-tune dengan QLoRA di Kaggle T4, diuji pada 100 abstrak SINTA 2 tulisan penulis dengan BLEU, chrF, dan bootstrap berpasangan.
- **Hasil:** skor tes tiga teratas hampir sama (BLEU 50,8–51,4; chrF 76,7–77,2), tidak berbeda signifikan; Cendol dan mT5 signifikan di bawahnya. Kenaikan di val besar (+19 sampai +20 BLEU) tapi di tes kecil (+5 sampai +7).
- **Kesimpulan:** tuning terutama menyesuaikan gaya ke guru, dan Gemma 4 E4B paling efisien (3,4 jam).

### 1. Pendahuluan
1. Masalah umum: akses pembaca Indonesia ke literatur Inggris.
2. Masalah khusus: LLM tertutup (biaya, privasi, tidak dapat dijalankan sendiri), model terbuka kecil lemah pada istilah teknis, data paralel domain ini tidak tersedia.
3. Urgensi: kebutuhan penerjemah ringan yang bisa dipakai di website prototipe.
4. Celah penelitian dan posisi: belum ada perbandingan lima model open-weight (termasuk model regional Indonesia) untuk abstrak informatika dengan acuan tes tulisan manusia.
5. Pertanyaan penelitian dan kontribusi (korpus 2.000 pasang, data tes SINTA 100 abstrak terverifikasi, perbandingan dengan uji signifikansi).
6. Sistematika singkat.

### 2. Penelitian Terkait
Enam kelompok, ±30 referensi:
| Kelompok | Isi | Perkiraan jumlah ref |
|---|---|---|
| A | LLM untuk machine translation dan evaluasinya | 5 |
| B | Distilasi pengetahuan dan data sintetis dari LLM untuk MT | 5 |
| C | Fine-tuning hemat parameter: LoRA, QLoRA | 4 |
| D | MT bahasa Indonesia dan LLM regional (Cendol, SEA-LION/Sahabat-AI, IndoNLG, NusaX) | 6 |
| E | Penerjemahan teks ilmiah/domain khusus, korpus abstrak | 5 |
| F | Metrik dan uji statistik (BLEU, chrF, sacreBLEU, COMET, bootstrap) | 6 |

Ditutup dengan tabel ringkas "penelitian ↔ metode ↔ keterbatasan ↔ posisi penelitian ini".

### 3. Metode
Kalimat pengantar, lalu:
- **3.1 Material:** korpus Scopus (sampel stratifikasi, 583.939 → 2.600 → 2.000, 500 per tahun), terjemahan guru dan QC, pembagian 1.800/200 (seed 42), data tes SINTA 2 (JTIIK, JNTETI, RESTI; 780 → 125 diperiksa → 100), statistik panjang abstrak. Tabel statistik dataset.
- **3.2 Metodologi:** 3.2.1 alur penelitian (flowchart); 3.2.2 lima model (tabel: parameter, arsitektur, asal, alasan, penyesuaian); 3.2.3 konfigurasi QLoRA (NF4, r, LR, 2 epoch, batch efektif 16, pemilihan checkpoint dari eval loss); 3.2.4 prompt penerjemahan seragam; 3.2.5 evaluasi (BLEU/chrF sacreBLEU, baseline lewat `disable_adapter`, bootstrap berpasangan 2.000 resampel); pseudocode.
- Prompt guru dan glosarium dirujuk ke lampiran (atau tautan repositori bila dosen mengizinkan).

### 4. Hasil
1. Mekanisme eksperimen (lingkungan, waktu, pembagian kerja).
2. EDA (grafik di bagian 3 di bawah).
3. Kurva loss lima model.
4. **Tabel 1. Comparison Method (wajib):** kolom diganti dari P/R/F1 menjadi No | Model | BLEU val (sebelum→sesudah) | chrF val | BLEU tes | chrF tes | Waktu total.
5. **Tabel 2:** bootstrap berpasangan (selisih, interval, signifikan).
6. Hasil kualitatif (dua contoh).

### 5. Pembahasan
Lima butir: (1) kenaikan val besar vs tes kecil, tuning menyesuaikan gaya; (2) baseline Cendol dan mT5 tidak bermakna; (3) metrik berbasis string menghukum terjemahan benar (contoh SINTA_0522), dukung dengan paper COMET dan penilaian manusia; (4) efisiensi (kernel Qwen, `use_cache` Sahabat) dan implikasinya untuk pemilihan model prototipe; (5) keterbatasan: tes 100 abstrak, verifikasi oleh Claude saja, satu seed, model Claude batch 01–07 dan 13–20 tidak tercatat, tanpa COMET/penilaian manusia. Tiap kekurangan diberi rujukan paper yang mengatasinya.

### 6. Kesimpulan
Jawaban pertanyaan penelitian, rekomendasi Gemma 4 E4B, future work (prototipe website, COMET, penilaian manusia, multi-seed, data lebih besar).

### Daftar Pustaka
APA 7, urut abjad, ≥ 30 berbahasa Inggris.

## 3. Daftar visual (±10)

| No | Bagian | Visual | Sumber data |
|---|---|---|---|
| G1 | Metode | Flowchart alur penelitian (pengumpulan → guru → QC → split → 5 model → val/tes → bootstrap) | digambar dari kode |
| G2 | Metode | Corong penyaringan data tes SINTA (780 → 125 → 100) | `data/sinta/` |
| G3 | Hasil/EDA | Distribusi panjang abstrak Inggris vs Indonesia (train, val, tes) | `kaggle/dataset_final/*.csv`, `data/sinta/test.csv` |
| G4 | Hasil/EDA | Sebaran abstrak per tahun dan per jurnal tes | idem |
| G5 | Hasil | Kurva loss lima model (eval loss) | `log_training.csv` tiap model |
| G6 | Hasil | Bar chart skor tes sebelum vs sesudah (BLEU dan chrF) | `rekap_skor.csv` |
| G7 | Hasil | Bar chart skor val vs tes (menunjukkan celah) | idem |
| G8 | Hasil | Heatmap bootstrap berpasangan | `bootstrap_berpasangan.csv` |
| G9 | Pembahasan | Skor vs waktu latih (efisiensi) | `rekap_skor.csv` |
| G10 | Hasil | Kotak contoh kualitatif (sumber, acuan, hasil model) | `Contoh Kualitatif Terjemahan.md` |

Palet satu set di semua gambar, label tidak boleh bertumpuk (dicek `checks.py`).

## 4. Tabel

1. Statistik dataset (jumlah, panjang rata-rata, tahun, jurnal).
2. Lima model (parameter, arsitektur, konfigurasi).
3. **Comparison Method** (wajib, di bagian Hasil).
4. Bootstrap berpasangan.
5. Ringkasan penelitian terkait.

## 5. Rencana kerja

| Tahap | Isi | Keluaran |
|---|---|---|
| 1 | Cari dan verifikasi referensi (≥30), simpan di `references.py` | daftar APA terverifikasi |
| 2 | Buat figur dari data | `figures/*.png` |
| 3 | Tulis draf `content.py` per bagian | isi paper |
| 4 | Bangun DOCX di atas template, konversi PDF | `output/*.docx`, `*.pdf` |
| 5 | Render check (gambar, PDF per halaman, DOCX identik) | laporan cek |
| 6 | Tinjau bersama kelompok | revisi |

Struktur akhir: `UAS/paper/{README.md, output/, script/{build.py, content.py, figures.py, references.py, checks.py, template/, figures/, requirements.txt}}`.
Alat: python-docx, matplotlib, PyMuPDF sudah ada; Microsoft Word terpasang di `C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE`, jadi konversi DOCX→PDF lewat `docx2pdf` (perlu `pip install docx2pdf`). LibreOffice tidak ada.

## 6. Risiko dan hal yang perlu diputuskan

1. **Panjang halaman:** template tidak menyebut batas. Perlu konfirmasi ke dosen (perkiraan 8–12 halaman dengan 10 gambar).
2. **Referensi:** ≥ 30 referensi nyata butuh banyak pencarian; tidak boleh ada yang dikarang. Bila ada topik yang tidak ketemu, kuberitahu.
3. **Sahabat-AI:** izin dosen belum ada. Rencana: tetap dilaporkan, dengan catatan di Metode.
4. **Verifikasi data tes oleh Claude:** harus disebut sebagai keterbatasan, dan idealnya ada pemeriksaan manusia ±20 abstrak sebelum paper final.
5. **Model Claude pada batch terjemahan:** perlu dikonfirmasi ke anggota yang mengerjakan batch 13–20 (dan 01–07).
6. **Tabel Comparison Method:** kolom template P/R/F1 tidak cocok untuk MT; perlu dipastikan dosen setuju dengan penggantian ke BLEU/chrF.
7. **Etika data:** abstrak Scopus (Elsevier) tidak dipublikasikan; paper hanya menampilkan potongan pendek dan statistik.
8. **Penulis dan urutan nama:** urutan di slide progres dipakai; perlu konfirmasi.

## 7. Pertanyaan sebelum menulis

1. Apakah semua lima penulis dicantumkan, dengan urutan seperti di slide?
2. Apakah kolom Tabel 1 boleh diganti ke BLEU/chrF?
3. Sahabat-AI tetap dimasukkan?
4. Mau ditambah evaluasi COMET (butuh GPU kecil atau CPU lambat) atau penilaian manusia sampel kecil agar Pembahasan lebih kuat, atau cukup ditulis sebagai keterbatasan?
