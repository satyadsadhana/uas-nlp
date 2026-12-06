# Bahan Revisi Paper Progress 3

Disiapkan 2026-12-05 berdasarkan `paper/FEEDBACK_DOSEN_Progress3.md`. Revisi dikerjakan langsung di docx
`paper/output/Kelompok I_Progress 3_Machine Translation (revisi validasi ahli).docx`.

> **Catatan 2026-12-06:** angka tes di dokumen ini masih dari 100 abstrak. Semua draf sudah dimasukkan ke
> `paper/script/content.py` dengan angka 200 abstrak (lihat `hasil/RINGKASAN_UJI200.md`).

Isi dokumen ini:

| Bagian | Isi | Feedback yang dijawab |
|---|---|---|
| 0 | Struktur bab baru | hasil + pembahasan digabung, bab Diskusi baru |
| 1 | Abstrak baru | urgensi, istilah *closed-source LLM* / *open-source LLM* |
| 2 | Pendahuluan baru | urgensi ber-referensi, metode dan LLM yang dipakai penelitian lain, hapus paragraf sistematika |
| 3 | Material | alasan pemilihan subjek, hanya deskripsi material |
| 4 | Metodologi | diagram Mulai/Selesai, tahap awal pengumpulan data, teknik prompting + referensi, ROUGE |
| 5 | Hasil dan Pembahasan | penjelasan tiap gambar, EDA, loss latih + validasi, ROUGE, Tabel 7 diperbaiki |
| 6 | Diskusi | insight, keterbatasan, perbaikan |
| 7 | Kesimpulan | jawaban pertanyaan penelitian + *future work* |
| 8 | Referensi | lihat `referensi_baru.md` (total 62, 51 terbit 2022–2026) |

Berkas pendukung:

| Berkas | Keterangan |
|---|---|
| `paper/script/figures/G1_alur_penelitian_revisi.png` | Gambar 1 baru (dibuat `g1_revisi.py`) |
| `paper/script/figures/G5b_loss_latih_validasi.png` | Gambar loss baru, pengganti Gambar 4 (fungsi `g5b` di `figures.py`) |
| `hasil/rouge_skor.csv`, `hasil/rouge_bootstrap.csv` | ROUGE (dibuat `scripts/5_evaluasi/hitung_rouge.py`) |
| `paper/revisi_progress3/referensi_baru.md` | 16 referensi baru yang sudah diverifikasi |

Konvensi: teks di blok kutipan (`>`) adalah **draf siap tempel**. Kata bertanda `*...*` dicetak miring.
Sitasi ditulis seperti di paper, misalnya (Vilar et al., 2023).

---

## 0. Struktur bab baru

| Sekarang | Sesudah revisi |
|---|---|
| Abstrak | Abstrak (ditulis ulang, §1) |
| 1. Pendahuluan | 1. Pendahuluan (ditulis ulang, paragraf sistematika dihapus, §2) |
| 2. Penelitian Terkait | 2. Penelitian Terkait (tambah 2.x teknik prompting untuk terjemahan; sisanya tetap) |
| 3.1 Material (3.1.1–3.1.4 berisi proses) | 3.1 Material: hanya *apa* dan *mengapa* (§3) |
| 3.2 Metodologi | 3.2 Metodologi: alur baru, pengumpulan data, terjemahan guru dan teknik prompting, QC dan validasi ahli, seleksi data tes, pembagian data, model, QLoRA, prompt murid, evaluasi (§4) |
| 4. Hasil | **4. Hasil dan Pembahasan**: setiap hasil langsung diikuti pembahasannya (§5) |
| 5. Pembahasan | **5. Diskusi**: insight lintas hasil, keterbatasan, dan perbaikannya (§6) |
| 6. Kesimpulan | 6. Kesimpulan + *future work* yang mengikuti daftar perbaikan di Diskusi (§7) |

Pemindahan isi dari Material:

| Isi | Dari | Ke |
|---|---|---|
| Pengambilan sampel 2.600, batas 20 per jurnal, filter 80–400 kata | 3.1.1 | 3.2.2 Pengumpulan data |
| Split 1.800/200 | 3.1.1 | 3.2.6 Pembagian data |
| Tabel 2 (statistik data) | 3.1.1 | 4.2 EDA (statistik adalah hasil) |
| Terjemahan guru, glosarium, QC otomatis, penggantian 17 abstrak | 3.1.2 | 3.2.3 dan 3.2.4 |
| Validasi ahli | 3.1.3 | 3.2.4 |
| Panen OAI-PMH, Tabel 3 (penyaringan 780 → 100) | 3.1.4 | 3.2.5 Seleksi data tes |
| "Pemeriksaan kesetaraan oleh Claude" sebagai keterbatasan | 3.1.4 | 5. Diskusi |

Istilah: dosen meminta *closed-source LLM* dan *open-source LLM* tidak diterjemahkan. Supaya konsisten, pakai
*open-source LLM* di seluruh paper. Kalau kata *open-weight* tetap mau dipakai, cukup jelaskan sekali di 3.2.7:
"bobotnya terbuka, tetapi data latihnya umumnya tidak dipublikasikan".

---

## 1. Abstrak

**Masalah yang disorot dosen:** urgensinya terasa aneh karena abstrak langsung membahas LLM untuk terjemahan, tanpa
lebih dulu menjelaskan bahwa LLM makin berkembang dan sudah banyak dipakai untuk menerjemahkan. Kebutuhan akan
terjemahan juga belum terlihat. Istilah "model bahasa besar tertutup/terbuka" sebaiknya diganti *closed-source LLM*
dan *open-source LLM*.

> **Latar Belakang:** Sebagian besar publikasi ilmiah bidang informatika ditulis dalam bahasa Inggris sehingga
> pembaca yang bukan penutur asli memerlukan waktu dan usaha lebih untuk memahami literatur. Perkembangan *large
> language model* (LLM) membuat terjemahan mesin berkualitas tinggi semakin mudah diakses, dan banyak penelitian telah
> memanfaatkan LLM untuk penerjemahan. Namun, *closed-source LLM* berbayar untuk setiap permintaan dan mengharuskan
> teks dikirim ke pihak ketiga, sedangkan *open-source LLM* berukuran kecil yang dapat dijalankan sendiri belum teruji
> pada ragam ilmiah. Selain itu, data paralel abstrak informatika Inggris–Indonesia yang siap pakai belum tersedia.
>
> **Tujuan:** Penelitian ini menguji apakah distilasi pengetahuan dari *closed-source LLM* sebagai guru ke
> *open-source LLM* melalui QLoRA menghasilkan penerjemah abstrak yang layak, serta menentukan model yang paling efisien.
>
> **Metode:** Sebanyak 2.000 abstrak Scopus bidang *Computer Science* tahun 2022–2025 diterjemahkan oleh Claude
> sebagai guru, lalu divalidasi oleh ahli bahasa Inggris. Lima *open-source LLM* (Gemma 4 E4B, Sahabat-AI 8B,
> Qwen3.5-4B, Cendol-7B, dan mT5-XL) dilatih lanjut dengan QLoRA pada GPU T4 di Kaggle. Model diuji pada 100 abstrak
> jurnal SINTA 2 yang acuannya ditulis oleh penulis artikel, dengan metrik BLEU, chrF, dan ROUGE serta uji bootstrap
> berpasangan.
>
> **Hasil:** Tiga model teratas memperoleh skor yang hampir sama pada data tes (BLEU 50,82–51,43; chrF 76,70–77,15;
> ROUGE-L 74,97–75,22) dan tidak berbeda signifikan, sedangkan Cendol-7B dan mT5-XL berada signifikan di bawahnya.
> Kenaikan skor akibat *fine-tuning* besar pada data validasi (+19 sampai +20 BLEU), tetapi kecil pada data tes
> (+4,7 sampai +7,3 BLEU) untuk ketiga model teratas.
>
> **Kesimpulan:** *Fine-tuning* dengan data guru terutama menyesuaikan gaya terjemahan dengan gaya guru. Gemma 4 E4B
> menjadi pilihan paling efisien karena skornya setara dengan model tertinggi dengan waktu total 3,4 jam.

Kalimat pertama dan kedua di bagian Latar Belakang tidak diberi sitasi karena abstrak biasanya tanpa sitasi.
Rujukannya ada di Pendahuluan.

---

## 2. Pendahuluan

**Masalah yang disorot dosen:** (a) hambatan dan urgensi wajib ber-referensi; (b) metode yang dipakai penelitian lain
harus dijelaskan dengan referensinya; (c) LLM yang sudah dipakai peneliti lain juga harus dijelaskan, sehingga
alasan memilih metode tertentu terlihat; (d) paragraf "Makalah ini disusun sebagai berikut..." dihapus.

Alur baru: hambatan bahasa → LLM mengubah terjemahan mesin → metode dan LLM yang dipakai penelitian lain → masalah
yang tersisa → celah dan usulan → pertanyaan penelitian dan kontribusi.

> **P1 (hambatan dan urgensi).** Bahasa Inggris mendominasi publikasi ilmiah, termasuk di bidang informatika.
> Bagi peneliti yang bukan penutur asli, dominasi ini menimbulkan beban nyata: membaca dan menulis artikel berbahasa
> Inggris memerlukan waktu dan usaha yang lebih besar, dan hambatan tersebut ikut membatasi akses terhadap pengetahuan
> terbaru (Amano et al., 2023). Terjemahan mesin dipandang sebagai salah satu alat untuk mengurangi hambatan bahasa di
> dunia akademik, selama mutunya dapat diandalkan (Steigerwald et al., 2022). Abstrak adalah titik masuk yang wajar
> untuk upaya ini. Pembaca biasanya menilai relevansi sebuah artikel dari abstraknya sebelum memutuskan membaca naskah
> lengkap, sehingga terjemahan abstrak yang akurat sudah membantu proses penelusuran literatur.
>
> **P2 (LLM untuk terjemahan).** Dalam beberapa tahun terakhir, *large language model* (LLM) mengubah cara terjemahan
> mesin dikerjakan. Model GPT terbukti bersaing dengan sistem terjemahan komersial untuk pasangan bahasa bersumber daya
> tinggi (Hendy et al., 2023; Jiao et al., 2023), meskipun kinerjanya menurun pada bahasa bersumber daya rendah
> (Robinson et al., 2023). Evaluasi pada banyak arah terjemahan menunjukkan kemampuan multibahasa LLM yang luas
> (Zhu et al., 2024), sehingga sejumlah peneliti menilai bahwa masa depan terjemahan mesin terletak pada LLM
> (Lyu et al., 2024). Meskipun demikian, laporan WMT24 menyimpulkan bahwa terjemahan mesin belum terselesaikan
> (Kocmi, Avramidis, et al., 2024), dan tantangan klasik seperti ketidaksesuaian domain masih muncul pada LLM (Pang et al., 2025).
>
> **P3 (metode dan LLM yang dipakai penelitian lain).** Penelitian terdahulu memakai beberapa pendekatan. Pendekatan
> pertama adalah *prompting* tanpa pelatihan ulang, baik *zero-shot* maupun *few-shot*, seperti pada PaLM
> (Vilar et al., 2023) dan GLM-130B (Zhang et al., 2023). Pendekatan kedua adalah *fine-tuning* LLM terbuka dengan
> sedikit data paralel berkualitas, misalnya ALMA dan Tower yang berbasis LLaMA-2 (Alves et al., 2024;
> Xu, Kim, et al., 2024). Pendekatan ketiga adalah distilasi pengetahuan, yaitu model kecil dilatih meniru keluaran
> model besar (Kim & Rush, 2016; X. Xu et al., 2024). Agar pelatihan muat di satu GPU, banyak penelitian memakai
> metode hemat parameter seperti LoRA dan QLoRA (Dettmers et al., 2023; Hu et al., 2022). Untuk bahasa Indonesia,
> tersedia tolok ukur IndoNLG (Cahyawijaya et al., 2021) serta LLM regional seperti Cendol (Cahyawijaya et al., 2024)
> dan SEA-LION (Ng et al., 2025).
>
> **P4 (masalah yang tersisa).** Pilihan model yang tersedia masih memiliki kekurangan untuk kebutuhan ini.
> *Closed-source LLM* menerjemahkan dengan baik, tetapi membebankan biaya pada setiap permintaan, mengharuskan teks
> dikirim ke pihak ketiga, dan versinya dapat berubah tanpa pemberitahuan. *Open-source LLM* berukuran 3–8 miliar
> parameter dapat dijalankan sendiri, tetapi mutunya pada ragam ilmiah belum teruji. LLM juga dapat menghasilkan
> terjemahan yang lancar tetapi menyimpang dari sumber (Guerreiro et al., 2023). Dari sisi data, sumber daya bahasa
> Indonesia sebagian besar berfokus pada ragam umum atau tugas lain (Cahyawijaya et al., 2021; Winata et al., 2023),
> sehingga pasangan abstrak informatika Inggris–Indonesia yang terstandar belum tersedia.
>
> **P5 (celah dan usulan).** Penelitian ini menggabungkan ketiga pendekatan di atas. *Closed-source LLM* (Claude)
> berperan sebagai guru yang menerjemahkan abstrak, kemudian lima *open-source LLM* dilatih meniru terjemahan tersebut
> dengan QLoRA. Sepengetahuan penulis berdasarkan penelusuran literatur, belum ada penelitian yang membandingkan
> beberapa *open-source LLM*, termasuk LLM regional Indonesia dan model *sequence-to-sequence*, pada abstrak
> informatika dengan acuan tulisan penulis manusia dan uji signifikansi antarmodel.
>
> **P6 (pertanyaan dan kontribusi).** *(pakai paragraf pertanyaan penelitian dan kontribusi yang sekarang; ganti
> "BLEU, chrF, dan bootstrap berpasangan" menjadi "BLEU, chrF, ROUGE, dan bootstrap berpasangan".)*

Hapus paragraf "Makalah ini disusun sebagai berikut. Bagian 2 meninjau ...".

Catatan:

- Kalimat P1 tentang abstrak sebagai titik masuk tidak diberi angka atau klaim "paling sering dibaca", karena belum
  ada referensi terverifikasi untuk klaim itu. Kalimat lama ("Abstrak merupakan bagian artikel yang paling sering
  dibaca...") sebaiknya tidak dipakai lagi tanpa referensi.
- Semua nama model di P3 (PaLM, GLM-130B, LLaMA-2 untuk ALMA dan Tower) sesuai dengan isi paper yang dirujuk.

---

## 3. Material

**Masalah yang disorot dosen:** harus ada alasan mengapa subjek itu dipilih (urgensinya). Material hanya
menjelaskan *apa* materialnya. Proses masuk ke Metodologi, dan hasil masuk ke bab Hasil.

> **3.1 Material**
>
> Penelitian ini memakai dua material teks berikut. Kelima model yang dilatih dijelaskan pada 3.2.7.
>
> **3.1.1 Abstrak artikel jurnal bidang Computer Science (Scopus, 2022–2025).** Material pertama adalah abstrak
> berbahasa Inggris dari artikel jurnal bidang *Computer Science* yang terindeks Scopus dan terbit pada 2022–2025.
> Populasinya berjumlah 583.939 artikel setelah jurnal yang juga ditandai bidang nonteknologi dikeluarkan. Bidang ini
> dipilih karena istilahnya berkembang cepat, sehingga glosarium dan model terjemahan umum mudah tertinggal, dan
> karena hampir seluruh publikasinya berbahasa Inggris. Rentang 2022–2025 dipilih agar istilah yang dipelajari model
> mencerminkan literatur terkini. Scopus dipilih karena merupakan indeks bereputasi dengan metadata yang seragam.
> Abstrak ini menjadi teks sumber korpus latih dan validasi. Karena abstrak Scopus berasal dari Elsevier, makalah ini
> hanya menampilkan kutipan pendek dan statistik.
>
> **3.1.2 Abstrak dwibahasa jurnal SINTA 2.** Material kedua adalah pasangan abstrak Inggris–Indonesia dari tiga jurnal
> informatika terakreditasi SINTA 2, yaitu JTIIK (Universitas Brawijaya), JNTETI (Universitas Gadjah Mada), dan RESTI
> (Ikatan Ahli Informatika Indonesia), yang terbit pada 2022–2025. Material ini dipilih karena sisi bahasa Indonesianya
> ditulis sendiri oleh penulis artikel, bukan oleh guru. Dengan demikian, acuan ini netral bagi semua model. Jurnal SINTA 1
> bidang informatika yang diperiksa hanya memuat abstrak berbahasa Inggris sehingga tidak dapat digunakan.

Yang **dihapus dari Material**: rincian sampling, split, Tabel 2, terjemahan guru, QC, validasi ahli, OAI-PMH, dan
Tabel 3. Semuanya dipindah sesuai tabel di §0.

---

## 4. Metodologi

### 4.1 Gambar 1 baru (Mulai/Selesai, diawali pengumpulan data)

**Masalah yang disorot dosen:** diagram wajib punya terminator Mulai dan Selesai, dan tahap pertamanya harus
pengumpulan data.

Ganti Gambar 1 dengan `paper/script/figures/G1_alur_penelitian_revisi.png`. Perubahannya:

- Ada terminator **Mulai** (kiri atas) dan **Selesai** (kanan bawah).
- Tahap pertama adalah **Pengumpulan data**, yang mencakup kedua sumber: Scopus API (583.939 → sampel 2.600) dan
  SINTA 2 lewat OAI-PMH (780 pasangan). Data SINTA bercabang ke "Seleksi data tes".
- Kotak "Validasi ahli" menjadi **Pengendalian mutu** (pemeriksaan otomatis + validasi ahli).
- Kotak evaluasi menjadi **Evaluasi BLEU, chrF, ROUGE**.

> **3.2.1 Alur penelitian.** Alur penelitian ditunjukkan pada Gambar 1. Penelitian dimulai dengan pengumpulan data
> dari dua sumber, yaitu abstrak Scopus sebagai sumber korpus latih dan abstrak dwibahasa SINTA 2 sebagai sumber data
> tes. Abstrak Scopus diterjemahkan oleh guru, diperiksa mutunya secara otomatis dan oleh ahli bahasa Inggris, lalu
> dibagi menjadi data latih dan validasi. Abstrak SINTA diseleksi secara terpisah menjadi data tes. Kelima model
> dilatih dengan QLoRA pada data latih yang sama, kemudian model awal dan model hasil *fine-tuning* dievaluasi dengan
> BLEU, chrF, dan ROUGE pada data validasi dan data tes. Perbedaan antarmodel diuji dengan bootstrap berpasangan,
> dan penelitian selesai.

### 4.2 Subbab baru hasil pemindahan dari Material

> **3.2.2 Pengumpulan data.** Abstrak Scopus diambil melalui Scopus API. Dari populasi pada 3.1.1 diambil sampel acak
> seragam per tahun sebanyak 650 abstrak (total 2.600) dengan batas 20 abstrak per jurnal agar tidak didominasi satu
> penerbit, lalu abstrak di luar rentang 80–400 kata disaring. Abstrak SINTA 2 dipanen melalui protokol OAI-PMH dari
> ketiga jurnal dan menghasilkan 780 pasangan dwibahasa tahun 2022–2025.

> **3.2.4 Pengendalian mutu dan validasi ahli.** *(isi 3.1.2 paragraf kedua + seluruh 3.1.3 lama, tanpa perubahan
> isi.)*

> **3.2.5 Seleksi data tes.** *(isi 3.1.4 lama mulai "Abstrak dipanen..." + Tabel 3. Kalimat "Pemeriksaan kesetaraan
> pasangan dilakukan oleh Claude..." dipindah ke Diskusi.)*

> **3.2.6 Pembagian data.** Sebanyak 2.000 abstrak terjemahan (500 per tahun) dibagi secara acak (seed 42) menjadi
> 1.800 abstrak latih dan 200 abstrak validasi. Data validasi dipakai untuk memilih checkpoint, sedangkan data tes
> SINTA hanya dipakai pada evaluasi akhir.

### 4.3 Teknik prompting (3.2.3 terjemahan guru, dan prompt murid)

**Masalah yang disorot dosen:** prompt wajib disusun berdasarkan teknik prompting tertentu dan wajib ada
referensinya.

Ada **dua prompt** dalam penelitian ini, dan keduanya perlu dijelaskan:

| | Prompt guru (Claude) | Prompt murid (5 model) |
|---|---|---|
| Fungsi | Membuat data latih 2.000 abstrak | Masukan saat *fine-tuning* dan evaluasi |
| Teknik | *Role prompting* + instruksi *zero-shot* dengan aturan eksplisit + glosarium istilah (*dictionary/terminology-based prompting*) + spesifikasi format keluaran; batch 13–20 ditambah dua contoh (*few-shot*) | Instruksi *zero-shot* yang seragam, dibungkus format bawaan tiap model |
| Isi (lihat `data/terjemahan/paket_teman/PROMPT.md` dan `docs/catatan/Rencana Project - Penjelasan untuk Dosen.md`) | "Kamu penerjemah akademik..." + 6–9 aturan (ragam baku, istilah, angka dan desimal, singkatan, jangan menambah/meringkas, placeholder rumus, keluarkan hanya terjemahan) + glosarium | "Terjemahkan abstrak ilmiah bidang informatika berikut ke bahasa Indonesia baku... Keluarkan hanya terjemahannya." |

> **3.2.3 Terjemahan guru dan teknik prompting.** Seluruh 2.000 terjemahan dibuat oleh Claude (Anthropic) sebagai
> guru. Prompt guru disusun dengan menggabungkan beberapa teknik *prompting* yang dikelompokkan dalam survei teknik
> *prompting* (Sahoo et al., 2024; Schulhoff et al., 2024). Pertama, *role prompting*: model diberi peran sebagai
> penerjemah akademik agar keluarannya memakai ragam ilmiah. Kedua, instruksi *zero-shot* dengan aturan eksplisit,
> yaitu ragam bahasa Indonesia baku, angka dan nama metode dipertahankan, desimal memakai koma, singkatan dipertahankan,
> serta larangan menambah atau meringkas isi. Ketiga, glosarium istilah disertakan di dalam prompt. Teknik ini
> mengikuti temuan bahwa padanan kamus atau terminologi di dalam prompt membantu LLM menerjemahkan istilah langka dan
> menjaga konsistensi istilah domain (Bogoychev & Chen, 2023; Ghazvininejad et al., 2023; Moslem, Romani, et al., 2023).
> Keempat, format keluaran ditetapkan (penanda `### ID` per abstrak) agar hasil dapat dipasangkan dan diperiksa secara
> otomatis. Untuk batch 13–20, yang diterjemahkan anggota kelompok melalui antarmuka percakapan, prompt ditambah dua
> pasangan contoh sumber–terjemahan (*few-shot*), karena contoh berkualitas di dalam prompt terbukti meningkatkan mutu
> dan kesesuaian domain terjemahan LLM (Agrawal et al., 2023; Garcia et al., 2023; Moslem, Haque, et al., 2023;
> Vilar et al., 2023). Glosarium dijaga agar konsisten, misalnya *performance* → kinerja, *image* → citra,
> *noise* → derau, dan *error* → galat.

> **Prompt murid (tambahkan ke 3.2.9 Prompt penerjemahan).** Kelima model memakai instruksi *zero-shot* yang sama,
> baik sebelum maupun sesudah *fine-tuning*: "Terjemahkan abstrak ilmiah ... Keluarkan hanya terjemahannya."
> Instruksi dibuat seragam karena pilihan templat prompt memengaruhi mutu terjemahan LLM (Zhang et al., 2023),
> sehingga perbedaan skor antarmodel tidak boleh berasal dari perbedaan prompt. Contoh (*few-shot*) tidak disertakan
> karena setelah *fine-tuning* pola terjemahan sudah dipelajari dari data latih, sebagaimana pada pendekatan
> *fine-tuning* terjemahan dengan instruksi sederhana (Xu, Kim, et al., 2024), dan contoh tambahan akan memperpanjang
> masukan di GPU T4 yang memorinya terbatas. Model berbasis percakapan memakai *chat template* bawaan, Cendol memakai
> format instruksi teks, dan mT5 memakai awalan "translate English to Indonesian:".

Catatan kejujuran: prompt batch 01–12 (lampiran rencana project) **tidak** memuat contoh; contoh hanya ada di paket
batch 13–20 (`buat_paket_teman.py` menyisipkan dua abstrak contoh). Draf di atas sudah menuliskannya apa adanya.

### 4.4 Evaluasi: tambahan ROUGE

> **3.2.10 Evaluasi** *(tambahkan setelah kalimat sacreBLEU).* Selain BLEU dan chrF, dihitung ROUGE-1, ROUGE-2, dan
> ROUGE-L (Lin, 2004). ROUGE mengukur tumpang tindih unigram, bigram, dan *longest common subsequence* antara keluaran
> dan acuan. Nilai yang dilaporkan adalah rata-rata F1 per abstrak menggunakan implementasi `rouge-score` tanpa
> *stemmer*, karena *stemmer* bawaannya hanya untuk bahasa Inggris. Bootstrap berpasangan juga diterapkan pada
> ROUGE-L dengan pengaturan yang sama.

---

## 5. Hasil dan Pembahasan

**Masalah yang disorot dosen:** EDA harus dijelaskan; setiap gambar wajib dijelaskan, bukan sekadar pajangan; loss
harus menampilkan latih dan validasi; ada "epoch 0,2" yang membingungkan; tambahkan ROUGE; Tabel 7 harus menunjukkan
terjemahan yang benar dan menebalkan kesalahan; hasil dan pembahasan digabung.

Pola untuk setiap gambar dan tabel: **(1) apa yang ditampilkan → (2) angka kunci → (3) artinya bagi penelitian.**

### 5.1 Mekanisme eksperimen

Tetap seperti 4.1 lama.

### 5.2 Analisis data eksploratif (EDA)

Pindahkan Tabel 2 (statistik data) ke sini. Angka berikut dihitung ulang dari data final dan cocok dengan Tabel 2.

| | Latih | Validasi | Tes SINTA |
|---|---|---|---|
| Jumlah abstrak | 1.800 | 200 | 100 |
| Kata Inggris: rata-rata (median; sd) | 194,4 (192; 52,2) | 191,3 (188; 52,0) | 235,2 (238; 48,7) |
| Rentang kata Inggris | 80–395 | 81–390 | 83–384 |
| Kata Indonesia: rata-rata (median) | 179,5 (176) | 177,4 (173) | 212,6 (215) |
| Rasio kata ID/EN: rata-rata (rentang) | 0,92 (0,70–1,17) | 0,93 (0,79–1,14) | 0,91 (0,71–1,16) |
| Kalimat per abstrak (EN / ID) | 8,5 / 8,5 | 8,5 / 8,5 | 10,7 / 10,6 |
| Jumlah jurnal | 565 | 154 | 3 |

> **Tabel 2** merangkum karakteristik ketiga bagian data. Data latih dan validasi hampir identik, dengan rata-rata
> 191–194 kata Inggris, yang wajar karena keduanya diambil secara acak dari korpus yang sama. Jumlah kalimat Inggris
> dan Indonesia sama (8,5), yang menunjukkan bahwa guru menerjemahkan kalimat demi kalimat tanpa meringkas, sesuai
> aturan prompt. Data latih berasal dari 565 jurnal, dan tidak ada jurnal yang menyumbang lebih dari 17 abstrak,
> sehingga model tidak belajar dari gaya satu penerbit saja.
>
> **Gambar 2** memperlihatkan sebaran panjang abstrak. Pada ketiga bagian data, histogram bahasa Indonesia (jingga)
> bergeser ke kiri dari histogram bahasa Inggris (biru). Artinya, terjemahan konsisten sekitar 8% lebih pendek
> daripada sumber (rasio 0,91–0,93). Pola ini juga muncul pada abstrak tes yang ditulis manusia (rasio 0,91), sehingga
> panjang terjemahan guru wajar dan tidak menunjukkan ringkasan maupun penambahan. Abstrak tes rata-rata 41 kata lebih
> panjang (235 kata) dan memuat lebih banyak kalimat (10,7) daripada data latih. Dengan demikian, data tes sedikit lebih
> berat daripada data yang dilihat model saat pelatihan, dan skor tes dapat dianggap batas bawah yang konservatif.
>
> **Gambar 3(a)** menunjukkan bahwa korpus Scopus seimbang, dengan 500 abstrak per tahun (450 latih dan 50 validasi),
> sehingga tidak ada tahun yang istilahnya lebih dominan. **Gambar 3(b)** menunjukkan bahwa data tes tidak seimbang
> antarjurnal. JTIIK menyumbang setengah data tes (50 dari 100), sedangkan RESTI hanya 13 abstrak, yaitu 1 abstrak pada
> 2024 dan tidak ada pada 2025. Hal ini terjadi karena dari 780 pasangan dwibahasa hasil panen, RESTI hanya memiliki
> 4 pasangan tahun 2024 dan tidak memiliki pasangan tahun 2025, dan sebagian kandidatnya tidak lolos verifikasi.
> Akibatnya, skor tes lebih mencerminkan gaya penulisan JTIIK dan JNTETI, dan hal ini dicatat sebagai keterbatasan
> pada Diskusi.

Alasan RESTI sudah dicek di `data/sinta/pool_dwibahasa.csv`. Jumlah pasangan dwibahasa RESTI per tahun adalah
2022: 16, 2023: 24, 2024: 4, 2025: 0. Dari kandidat RESTI yang diverifikasi, 7 dinyatakan tidak layak.

### 5.3 Kurva loss (pengganti Gambar 4)

#### Yang dipermasalahkan dosen (penjelasan poin 3)

Gambar 4 yang sekarang (`G5_kurva_eval_loss.png`) punya dua masalah.

1. **Hanya menampilkan loss validasi.** Loss latih tidak digambar, padahal perbandingan keduanya diperlukan untuk
   melihat *overfitting*. Data loss latihnya sebenarnya ada di `log_training.csv` (dicatat tiap 10 langkah), hanya
   tidak dipakai.
2. **Sumbu-x "Epoch" berisi 0,0; 0,2; 0,4; ... 2,0.** Dosen membaca ini seolah ada "epoch 0,2", padahal epoch adalah
   satu putaran penuh atas data latih (1, 2, ...). Yang sebenarnya terjadi:
   - 1 epoch = 1.800 data ÷ batch efektif 16 = **112,5 langkah** (*step*). Dua epoch = 225 langkah.
   - Loss validasi dihitung **tiap 56 langkah**, yaitu tiap setengah epoch, sehingga titiknya jatuh di epoch 0,5;
     1,0; 1,5; 2,0. Nilai 0,49 dan 1,99 di log berasal dari pembagian langkah 56/112,5 dan 224/112,5.
   - Label 0,2; 0,4; ... hanya hasil format sumbu otomatis matplotlib. Itu bukan titik data.

   Secara teknis grafiknya tidak salah, karena Trainer Hugging Face memang mencatat epoch sebagai pecahan. Masalahnya
   ada di cara menyajikan: pembaca mengira ada epoch pecahan, dan informasi loss latih tidak ditampilkan.

**Perbaikan:** `G5b_loss_latih_validasi.png`.

- Satu panel per model, karena skala loss tiap model berbeda (tokenizer berbeda).
- Sumbu-x memakai **langkah pelatihan (0–224)**, dengan garis putus-putus di langkah 112,5 sebagai batas
  **epoch 1 | epoch 2**. Dengan begitu, epoch tampil sebagai dua blok utuh.
- Loss latih (garis tipis, tiap 10 langkah) dan loss validasi (titik, tiap 56 langkah) ditampilkan bersama.
- **mT5-XL:** loss latih yang tercatat sekitar 16 kali lipat skala sebenarnya (100,8 → 5,3, sedangkan loss validasi
  0,66 → 0,45). Angka 16 sama dengan langkah akumulasi gradien. Bila dibagi 16, loss latih akhirnya 0,33, dan
  perbandingan latih/validasinya (0,74) sejalan dengan empat model lain (0,61–0,73). Ini konsisten dengan dugaan bahwa
  loss latih mT5 dijumlahkan, bukan dirata-rata, selama akumulasi gradien di transformers 5.x. Di panel mT5, loss
  latih sudah dibagi 16 dan diberi keterangan di judul panel. Kalau dosen menanyakan, jelaskan bahwa ini artefak
  pencatatan, bukan perbedaan pelatihan. Loss validasinya tidak terpengaruh.

Angka kunci (loss validasi di akhir epoch 1 → akhir epoch 2; loss latih akhir):

| Model | Val akhir epoch 1 (step 112) | Val akhir epoch 2 (step 224) | Penurunan val di epoch 2 | Loss latih akhir |
|---|---|---|---|---|
| Gemma 4 E4B | 0,191 | 0,191 | 0,000 | 0,136 |
| Sahabat-AI 8B | 0,177 | 0,173 | 0,004 | 0,106 |
| Qwen3.5-4B | 0,238 | 0,235 | 0,003 | 0,151 |
| Cendol-7B | 0,213 | 0,202 | 0,011 | 0,147 |
| mT5-XL | 0,501 | 0,449 | 0,052 | 0,333 (÷16) |

> **Gambar 4** menampilkan loss latih dan loss validasi kelima model terhadap langkah pelatihan. Satu epoch setara
> dengan 112,5 langkah (1.800 data dengan batch efektif 16), dan garis putus-putus menandai batas epoch pertama dan
> kedua. Pada epoch pertama, loss latih dan loss validasi turun bersama sehingga model belajar pola yang juga berlaku
> pada data yang tidak dilatihkan. Pada awal epoch kedua, loss latih tiga model teratas turun tajam (misalnya Gemma
> dari sekitar 0,19 menjadi 0,14), sedangkan loss validasinya hampir datar (perubahan 0,000–0,004). Penurunan tajam ini
> terjadi saat model melihat data yang sama untuk kedua kalinya, sehingga epoch kedua lebih banyak menambah hafalan
> daripada kemampuan umum. Meskipun demikian, loss validasi tidak naik, sehingga tidak terjadi *overfitting* yang
> merusak, dan checkpoint terbaik tetap berada di akhir pelatihan (langkah 224–226). Pola berbeda tampak pada Cendol
> dan mT5, yang loss validasinya masih turun pada epoch kedua (0,011 dan 0,052). Kedua model ini mulai dari kemampuan
> menerjemahkan yang lebih rendah, sehingga masih mendapat manfaat dari epoch tambahan. Nilai loss tidak dibandingkan
> antarmodel karena setiap model memakai tokenizer yang berbeda. Loss latih mT5 ditampilkan setelah dibagi 16, karena
> nilai yang tercatat merupakan jumlah dari 16 langkah akumulasi gradien.

### 5.4 Perbandingan model: BLEU, chrF, dan ROUGE

**Tabel 5 (diperluas):** tambahkan kolom ROUGE pada data tes. Supaya tabel tidak terlalu lebar, ROUGE bisa dibuat
tabel terpisah (Tabel 6), lalu nomor tabel bootstrap digeser.

Tabel ROUGE (F1 × 100, rata-rata per abstrak; sebelum → sesudah *fine-tuning*):

| Model | Tes ROUGE-1 | Tes ROUGE-2 | Tes ROUGE-L | Abstrak tes membaik (ROUGE-L) | Val ROUGE-L |
|---|---|---|---|---|---|
| Gemma 4 E4B | 79,02 → **79,45** | 57,50 → **58,33** | 74,64 → **75,22** | 59/100 | 80,84 → **87,11** |
| Sahabat-AI 8B | 75,46 → 79,27 | 52,47 → 58,14 | 71,00 → 75,00 | 88/100 | 72,65 → 85,58 |
| Qwen3.5-4B | 74,91 → 79,22 | 51,25 → 57,92 | 69,82 → 74,97 | 88/100 | 75,37 → 86,28 |
| Cendol-7B | 12,02 → 76,99 | 5,41 → 54,43 | 9,94 → 72,47 | 100/100 | 14,51 → 82,15 |
| mT5-XL | 2,91 → 74,10 | 0,42 → 50,88 | 2,22 → 69,52 | 100/100 | 1,66 → 76,55 |

Bootstrap berpasangan ROUGE-L (tes, 2.000 sampel ulang, interval 95%):

| A − B | Selisih ROUGE-L (interval) | Signifikan? |
|---|---|---|
| Gemma − Sahabat-AI | +0,22 (−0,28 s.d. 0,70) | tidak |
| Gemma − Qwen | +0,26 (−0,25 s.d. 0,75) | tidak |
| Sahabat-AI − Qwen | +0,04 (−0,39 s.d. 0,49) | tidak |
| Gemma − Cendol | +2,74 (2,11 s.d. 3,33) | ya |
| Sahabat-AI − Cendol | +2,52 (1,96 s.d. 3,07) | ya |
| Qwen − Cendol | +2,48 (1,92 s.d. 3,02) | ya |
| Gemma − mT5 | +5,70 (4,69 s.d. 6,73) | ya |
| Sahabat-AI − mT5 | +5,48 (4,49 s.d. 6,54) | ya |
| Qwen − mT5 | +5,44 (4,42 s.d. 6,52) | ya |
| Cendol − mT5 | +2,96 (1,91 s.d. 4,09) | ya |

> **Pembahasan Tabel 5 dan ROUGE.** Ketiga metrik memberi urutan yang sama pada data tes: Gemma, Sahabat-AI, dan Qwen
> di posisi teratas dengan selisih yang sangat kecil, diikuti Cendol dan mT5. Kesesuaian urutan antara metrik berbasis
> karakter (chrF) dan metrik berbasis kata (BLEU, ROUGE) menunjukkan bahwa peringkat model tidak bergantung pada satu
> metrik tertentu. ROUGE juga memperlihatkan pola yang sama dengan chrF untuk Gemma. Kenaikan ROUGE-L-nya pada data tes
> hanya +0,58 dan hanya 59 dari 100 abstrak yang membaik, sedangkan Sahabat-AI dan Qwen naik sekitar +4 sampai +5
> dengan 88 abstrak membaik. Hal ini terjadi karena Gemma sudah menerjemahkan dengan baik sebelum *fine-tuning*
> (ROUGE-L 74,64, tertinggi di antara model awal), sehingga ruang perbaikannya kecil. ROUGE-2 selalu jauh lebih rendah
> daripada ROUGE-1 (sekitar 58 dibandingkan 79) karena kecocokan pasangan kata lebih sulit dicapai daripada kecocokan
> kata tunggal. Variasi susunan frasa yang sah antara model dan penulis sudah cukup menurunkan ROUGE-2.

> **Gambar 5** *(skor tes sebelum dan sesudah)* memperlihatkan dua kelompok model. Gemma, Sahabat-AI, dan Qwen sudah
> menerjemahkan dengan baik sebelum *fine-tuning* (BLEU 43,55–46,41), sehingga batang abu-abu dan batang berwarna hanya
> berbeda sedikit. Sebaliknya, Cendol dan mT5 hampir nol sebelum *fine-tuning* (BLEU 0,16 dan 0,41) karena Cendol
> menghasilkan keluaran pendek yang melenceng atau masih berbahasa Inggris, sedangkan mT5 hanya mengeluarkan penanda
> `<extra_id_0>`. Bagi kedua model ini,
> *fine-tuning* mengajarkan tugas terjemahan dari awal, sehingga yang layak dibandingkan adalah skor akhirnya, bukan
> besar kenaikannya.

> **Gambar 6** *(validasi vs tes)* membandingkan skor sesudah *fine-tuning* pada kedua data. Pada semua model, skor
> validasi lebih tinggi daripada skor tes, dan pada tiga model teratas selisihnya 19,9–22,0 BLEU (misalnya Gemma 73,47
> dibandingkan 51,43). Selisih ini terjadi
> karena acuan validasi adalah terjemahan guru, sehingga model yang meniru guru otomatis mendapat skor tinggi,
> sedangkan acuan tes ditulis manusia dengan gaya yang berbeda. Gambar ini menjadi dasar temuan utama pada Diskusi
> bahwa *fine-tuning* terutama menyesuaikan gaya terjemahan dengan gaya guru.

Angka selisih validasi − tes dari `rekap_skor.csv`: Gemma 22,04; Sahabat-AI 19,87; Qwen 20,99; Cendol 17,63;
mT5 11,23 BLEU.

### 5.5 Uji signifikansi (Tabel bootstrap + Gambar 7)

> **Gambar 7** menyajikan selisih skor antarmodel dalam bentuk matriks. Sel biru berarti model di baris lebih unggul
> daripada model di kolom, sel merah berarti sebaliknya, dan tanda bintang menandai selisih yang signifikan. Pada blok
> kiri atas, yaitu antara Gemma, Sahabat-AI, dan Qwen, semua sel berwarna pucat tanpa bintang (selisih maksimum
> 0,61 BLEU dan 0,39 chrF). Artinya, ketiga model tidak dapat dibedakan dengan 100 abstrak tes. Sebaliknya, kolom
> Cendol dan mT5 seluruhnya bertanda bintang, sehingga kedua model ini secara meyakinkan berada di bawah tiga model
> teratas. Model terbagi menjadi tiga tingkat, dan pembagian yang sama juga muncul pada uji ROUGE-L. Karena itu,
> pemilihan model untuk prototipe tidak dapat didasarkan pada skor saja, dan harus mempertimbangkan efisiensi
> (Gambar 8).

### 5.6 Efisiensi (Gambar 8)

> **Gambar 8** memetakan skor tes terhadap waktu total di Kaggle. Model terbaik berada di kiri atas, yaitu skor tinggi
> dengan waktu singkat. Gemma 4 E4B menempati posisi tersebut (BLEU 51,43 dalam 3,4 jam). Qwen3.5-4B mencapai skor
> yang setara, tetapi memerlukan 10,4 jam, atau tiga kali lebih lama. Sahabat-AI dan Cendol memerlukan waktu yang hampir
> sama (6,4 dan 6,6 jam), tetapi skor Sahabat-AI hampir 4 BLEU lebih tinggi. mT5 cukup cepat (4,7 jam), tetapi skornya
> paling rendah. *(lanjutkan dengan penjelasan faktor implementasi dari 5.4 lama: fp32 Qwen, `use_cache` Sahabat-AI,
> antrean T4.)*

### 5.7 Analisis kualitatif (Tabel 7 diperbaiki)

**Masalah yang disorot dosen:** Tabel 7 hanya menampilkan keluaran. Harus ada terjemahan yang benar, kesalahan
dicetak **tebal**, atau kolom keterangan.

**Tabel 7 baru.** Kolom ditambah "Keterangan" dan "ROUGE-L"; kata yang salah atau kurang tepat dicetak tebal; baris
"Terjemahan yang dianjurkan" ditambahkan di bawah acuan.

| Sumber atau model | Kalimat kedua abstrak SINTA_0564 (kesalahan dicetak **tebal**) | Keterangan | chrF | ROUGE-L |
|---|---|---|---|---|
| Sumber (Inggris) | Although NPC crowding without a method has a faster travel time, NPC crowding with the flocking method provides interactive swarming behavior with a good level of usability. | – | – | – |
| Acuan (penulis) | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku berkerumun yang interaktif dengan tingkat usability yang baik. | Acuan resmi | – | – |
| Terjemahan yang dianjurkan | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku berkerumun yang interaktif dengan tingkat kegunaan (*usability*) yang baik. | *crowding* = kerumunan; *travel time* = waktu tempuh; *swarming behavior* = perilaku berkerumun | – | – |
| Sahabat-AI 8B | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku bergerombol yang interaktif dengan tingkat kegunaan yang baik. | Benar. "Bergerombol" sinonim yang sah untuk *swarming* | 86,6 | 86,8 |
| Cendol-7B | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan **perilaku kerumunan** interaktif dengan tingkat **kebergunaan** yang baik. | "Perilaku kerumunan" kurang tepat (seharusnya "perilaku berkerumun"); "kebergunaan" tidak lazim (seharusnya "kegunaan") | 85,2 | 86,1 |
| Qwen3.5-4B | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku **swarming** yang interaktif dengan tingkat kegunaan yang baik. | *Swarming* dibiarkan dalam bahasa Inggris (seharusnya "berkerumun") | 84,8 | 86,3 |
| Gemma 4 E4B | Meskipun **kepadatan** NPC tanpa metode memiliki waktu tempuh yang lebih cepat, **kepadatan** NPC dengan metode flocking memberikan perilaku **kawanan** interaktif dengan tingkat kegunaan yang baik. | "Kepadatan" salah makna (*crowding* di sini = kerumunan, bukan *density*); "perilaku kawanan" kurang tepat untuk *swarming behavior* | 83,3 | 84,2 |
| mT5-XL | Meskipun **NPC crowding** tanpa metode memiliki waktu **perjalanan** yang lebih cepat, **NPC crowding** dengan metode flocking **menyediakan** perilaku **swarming** interaktif dengan tingkat kegunaan yang baik. | *Crowding* dan *swarming* tidak diterjemahkan dan susunan frasanya masih Inggris; "waktu perjalanan" kurang tepat (istilahnya "waktu tempuh"); "menyediakan" kaku untuk *provides* | 71,2 | 72,4 |

Catatan: chrF dan ROUGE-L dihitung pada **seluruh abstrak**, bukan hanya kalimat ini (sebutkan di judul tabel).

**Tabel 7b (opsional, contoh kedua SINTA_0522).** Kesalahan mT5 yang tidak muncul di model lain:

| Istilah sumber | mT5-XL | Seharusnya | Model lain |
|---|---|---|---|
| *reconnaissance* | **rekayasa** | pengintaian | pengintaian |
| *prosecution* | **prosekusi** | penuntutan | dituntut / penuntutan |
| *scenario* | skenario-**senario** | skenario | skenario |
| *submitted* | **disubmisikan** | diajukan / diserahkan | – |
| *cyberbullying* | cyberbullying | perundungan siber (atau dibiarkan Inggris, seperti penulis) | perundungan siber / perundungan daring / **penindasan siber** (Cendol, janggal) |

> **Pembahasan Tabel 7.** Kelima model menangkap isi kalimat dengan benar. Perbedaannya terletak pada pilihan istilah
> untuk *crowding* dan *swarming*. Model dengan skor tertinggi pada abstrak ini (Sahabat-AI, Cendol, dan Qwen) memilih
> "kerumunan", sama dengan penulis. Gemma memilih "kepadatan" yang salah makna. Kesalahan ini tetap ada sesudah
> *fine-tuning*, yang menunjukkan bahwa *fine-tuning* tidak memperbaiki semua pilihan kosakata dasar model. mT5 membiarkan
> dua istilah dalam bahasa Inggris dan mempertahankan susunan frasa Inggris ("NPC crowding"), sehingga skornya turun
> paling jauh. Contoh kedua (SINTA_0522) memperlihatkan sisi lain. Keempat model selain mT5 menerjemahkan dengan benar,
> tetapi chrF-nya hanya 58,6–60,8 karena penulis mempertahankan istilah Inggris dan menambahkan satu kalimat pembuka.
> Kasus ini menunjukkan keterbatasan metrik berbasis kecocokan teks yang dibahas pada Diskusi.

Catatan: pada SINTA_0522, mT5 justru mendapat chrF tertinggi (63,3), karena membiarkan *cyberbullying* dalam bahasa
Inggris seperti penulis, meskipun kesalahan kosakatanya paling banyak. Ini contoh yang kuat untuk menunjukkan
kelemahan metrik string. Pertimbangkan menyebutnya di Diskusi.

---

## 6. Diskusi (bab baru)

**Masalah yang disorot dosen:** bab Diskusi belum ada. Isinya harus insight yang ditemukan, keterbatasan, dan apa
yang perlu diperbaiki, supaya bisa disambung ke *future work* di Kesimpulan.

Bedanya dengan bab 4: bab 4 menjelaskan **setiap hasil**. Bab 5 menarik **benang merah lintas hasil** dan
menghubungkannya dengan literatur.

> **5. Diskusi**
>
> **5.1 Fine-tuning menyesuaikan gaya ke guru, bukan menambah kemampuan dasar.** Bukti dari tiga arah menunjukkan hal
> yang sama. Kenaikan skor di data validasi jauh lebih besar daripada di data tes (Gambar 6). Loss validasi mendatar
> sejak akhir epoch pertama, sementara loss latih terus turun (Gambar 4). Pada model yang sudah kuat sebelum
> *fine-tuning*, kenaikan di data tes kecil, misalnya Gemma hanya +0,58 ROUGE-L dan +1,01 chrF. Contoh kualitatif juga
> menunjukkan bahwa *fine-tuning* menghilangkan tanda markdown dan menyeragamkan istilah sesuai glosarium guru
> ("*reward*", "galat"), tetapi tidak memperbaiki kesalahan makna seperti "kepadatan" pada Gemma. Temuan ini sejalan
> dengan hipotesis LIMA bahwa pengetahuan utama diperoleh saat pralatihan dan penyesuaian lanjutan terutama mengatur
> gaya keluaran (Zhou et al., 2023), serta dengan temuan bahwa LoRA mengubah model lebih sedikit daripada *fine-tuning*
> penuh (Biderman et al., 2024).
>
> **5.2 Kemampuan model dasar lebih menentukan daripada fine-tuning.** Peringkat akhir mengikuti kemampuan model
> sebelum *fine-tuning*. Tiga model yang sudah mampu menerjemahkan sejak awal tetap berada di atas, sedangkan Cendol
> (berbasis LLaMA-2) dan mT5 (model pralatih mentah) tidak dapat menyusul meskipun kenaikannya besar. Model regional
> Indonesia generasi lama tidak otomatis lebih unggul untuk ragam ilmiah, sedangkan Sahabat-AI yang berbasis Llama 3
> setara dengan model multibahasa terbaru. Dengan kata lain, pemilihan model dasar adalah keputusan yang paling
> berpengaruh, dan *fine-tuning* dengan data guru tidak dapat menutup selisih kemampuan dasar tersebut.
>
> **5.3 Satu epoch mungkin cukup untuk model yang kuat.** Pada tiga model teratas, epoch kedua hanya menurunkan loss
> validasi 0,000–0,004. Untuk prototipe, pelatihan satu epoch dapat menghemat sekitar separuh waktu pelatihan tanpa
> kehilangan mutu yang berarti, tetapi hal ini perlu diuji langsung. Sebaliknya, Cendol dan mT5 masih membaik pada
> epoch kedua, sehingga keduanya mungkin memerlukan lebih banyak epoch.
>
> **5.4 Metrik berbasis string menghukum perbedaan gaya.** BLEU, chrF, dan ROUGE sepakat dalam urutan model, tetapi
> ketiganya mengukur kecocokan teks dengan satu acuan. Pada SINTA_0522, terjemahan yang benar mendapat skor rendah
> karena penulis mempertahankan istilah Inggris, sementara mT5 yang paling banyak salah kosakata justru mendapat chrF
> tertinggi karena membiarkan *cyberbullying* tidak diterjemahkan. Kualitas acuan memengaruhi semua metrik
> (Freitag et al., 2023), dan BLEU tidak lagi dianjurkan sebagai satu-satunya ukuran (Freitag et al., 2022;
> Kocmi et al., 2021). Metrik neural seperti COMET-22 dan xCOMET lebih sejalan dengan penilaian manusia
> (Guerreiro et al., 2024; Rei et al., 2022).
>
> **5.5 Efisiensi ditentukan oleh implementasi.** Selisih waktu antarmodel lebih banyak disebabkan faktor
> implementasi (fp32 pada Qwen, `use_cache` pada Sahabat-AI) daripada ukuran model. Dengan mutu yang setara, Gemma
> 4 E4B adalah pilihan paling rasional untuk prototipe.
>
> **5.6 Keterbatasan dan perbaikannya.** Tabel 8 merangkum keterbatasan penelitian, dampaknya, dan perbaikan yang
> diusulkan. Perbaikan ini menjadi dasar penelitian lanjutan pada bab Kesimpulan.

**Tabel 8. Keterbatasan, dampak, dan perbaikan**

| No | Keterbatasan | Dampak pada hasil | Perbaikan yang diusulkan | Rujukan |
|---|---|---|---|---|
| 1 | Data tes hanya 100 abstrak dari 3 jurnal, didominasi JTIIK, dan RESTI kosong pada 2025 | Interval bootstrap lebar; hasil belum tentu berlaku untuk gaya penulisan jurnal lain | Perbesar data tes (≥ 300 abstrak) dari lebih banyak jurnal dengan kuota seimbang per tahun, dan laporkan besar selisih bersama interval | Kocmi et al. (2022); Kocmi, Zouhar, et al. (2024) |
| 2 | Arah asli abstrak SINTA umumnya Indonesia → Inggris, berlawanan dengan arah yang diuji | Sisi Inggris bisa berupa *translationese* sehingga lebih mudah atau lebih sulit diterjemahkan balik | Tambahkan data tes dari abstrak Inggris asli yang diterjemahkan penerjemah profesional (*source-original*), dan catat arah asli tiap pasangan | Kocmi et al. (2022); Ni et al. (2022) |
| 3 | Kesetaraan pasangan tes diperiksa oleh Claude, bukan manusia | Pasangan yang tidak setara bisa lolos dan menurunkan skor semua model | Periksa ulang minimal 20 abstrak acak oleh validator manusia, lalu laporkan tingkat kesepakatannya | Freitag et al. (2021) |
| 4 | Versi model Claude untuk batch 01–07 dan 13–20 tidak tercatat | Mutu dan gaya guru bisa tidak seragam antar-batch | Catat versi model dan tanggal untuk setiap batch, atau pakai satu versi untuk seluruh data | – |
| 5 | Setiap model hanya dilatih satu kali (satu *seed*) | Variasi antarpelatihan tidak diketahui; selisih kecil bisa berasal dari keacakan | Ulangi pelatihan dengan 3 *seed* dan laporkan rata-rata serta simpangan baku | Bui et al. (2025) |
| 6 | Hanya metrik berbasis string (BLEU, chrF, ROUGE) dengan satu acuan | Terjemahan benar dengan gaya berbeda dihukum (SINTA_0522) | Tambahkan COMET-22/xCOMET dan penilaian manusia berbasis kategori kesalahan pada sampel kecil | Rei et al. (2022); Guerreiro et al. (2024); Freitag et al. (2021) |
| 7 | Model murid belajar dari acuan guru, termasuk kesalahannya | Mutu murid dibatasi mutu guru | Optimasi preferensi seperti CPO untuk melampaui mutu acuan | Xu, Sharaf, et al. (2024) |
| 8 | Loss latih mT5 tercatat ×16 (artefak pencatatan akumulasi gradien) | Kurva latih mT5 tidak dapat dibaca langsung | Hitung ulang loss latih per langkah dengan *callback* sendiri pada pelatihan berikutnya | – |
| 9 | Kecepatan inferensi per abstrak belum diukur | Pemilihan model prototipe baru didasarkan pada waktu pelatihan | Ukur waktu terjemahan per abstrak dan memori GPU saat inferensi | – |

---

## 7. Kesimpulan dan future work

> **6. Kesimpulan.** *(paragraf jawaban tiga pertanyaan penelitian tetap. Tambahkan ROUGE pada jawaban kedua:
> "Gemma 4 E4B, Sahabat-AI 8B, dan Qwen3.5-4B tidak berbeda signifikan pada BLEU, chrF, maupun ROUGE-L".)*
>
> Penelitian lanjutan diarahkan untuk mengatasi keterbatasan pada Tabel 8. Pertama, data tes diperbesar dan diperluas
> ke lebih banyak jurnal, termasuk abstrak Inggris asli dengan terjemahan profesional. Kedua, evaluasi dilengkapi
> COMET dan penilaian manusia pada sampel kecil. Ketiga, pelatihan diulang dengan beberapa *seed* dan dibandingkan
> antara satu dan dua epoch untuk menguji apakah satu epoch sudah cukup. Keempat, optimasi preferensi dicoba untuk
> melampaui mutu guru. Kelima, kecepatan inferensi diukur sebelum Gemma 4 E4B dipakai pada prototipe situs penelusuran
> literatur.

---

## 8. Referensi

Lihat `referensi_baru.md`. Ringkasnya: 20 referensi baru (semuanya sudah dicek ke Crossref, ACL Anthology, PMLR,
atau arXiv), total menjadi 62, dengan 51 terbit 2022–2026. Referensi lama yang terkait metode tetap dipakai.

Referensi yang **wajib** ditambahkan karena dipakai di draf ini: amano2023, steigerwald2022, jiao2023, robinson2023,
lyu2024, pang2025, schulhoff2024, sahoo2024, vilar2023, zhang2023prompt, garcia2023, agrawal2023, ghazvininejad2023,
moslem2023adaptive, moslem2023term, bogoychev2023, lin2004, kocmi2022wmt, kocmi2024maze, ni2022, bui2025.

Dua karya Moslem tahun 2023 ditulis "Moslem, Haque, et al., 2023" dan "Moslem, Romani, et al., 2023", sesuai aturan
APA 7 untuk penulis pertama dan tahun yang sama.

---

## 9. Hasil pengecekan ulang (2026-12-06)

Draf dicek ulang terhadap feedback dosen, template `paper/template/Format UAS FP Paper.docx`, CSV di `hasil/`,
`log_training.csv`, dan isi docx Progress 3. Semua angka skor, ROUGE, bootstrap, loss, dan waktu di draf cocok dengan
data. Semua sitasi di draf ada di daftar referensi docx atau `referensi_baru.md`. Yang perlu diperhatikan saat
mengedit docx:

### 9.1 Kalimat pembuka Bab 3 (wajib menurut template)

Template meminta "kalimat awalan sebelum ke subbab". Paragraf lama ("Subbab Material menjelaskan korpus latih hasil
distilasi, validasi ahli ...") tidak cocok lagi dengan struktur baru. Ganti dengan:

> Bagian ini terdiri atas dua subbab. Subbab Material menjelaskan dua sumber teks yang dipakai beserta alasan
> pemilihannya, sedangkan subbab Metodologi menjelaskan tahapan penelitian dari pengumpulan data hingga evaluasi.

### 9.2 Paragraf lama yang harus diganti, bukan ditambah

| Paragraf lama | Alasan | Pengganti |
|---|---|---|
| "Seluruh 2.000 terjemahan ... dengan satu prompt yang sama ..." (3.1.2) | Bertentangan dengan fakta batch 13–20 memakai dua contoh (*few-shot*) | 3.2.3 di §4.3 |
| "Loss validasi menurun ... Gemma 0,204 → 0,191 ..." (Hasil) | Memakai langkah 56 → 224, sedangkan tabel baru memakai akhir epoch 1 → 2 | Paragraf Gambar 4 di §5.3 |
| Subbab "5.2 Baseline Cendol dan mT5 tidak bermakna" | Isinya sudah masuk paragraf Gambar 5 | Paragraf Gambar 5 di §5.4 |
| Paragraf "Penelitian ini memiliki beberapa keterbatasan ..." | Keenam butirnya sudah masuk Tabel 8 | Tabel 8 di §6 |

### 9.3 Penomoran tabel berubah

Tabel 2 pindah dari Material ke Hasil, dan ada tabel baru, jadi nomornya perlu diurutkan ulang:

| Isi | Nomor lama | Nomor baru |
|---|---|---|
| Penelitian terkait | 1 | 1 |
| Penyaringan data tes SINTA | 3 | 2 |
| Lima model dan konfigurasi QLoRA | 4 | 3 |
| Statistik data (EDA) | 2 | 4 |
| Perbandingan model BLEU/chrF | 5 | 5 |
| ROUGE (baru) | – | 6 |
| Bootstrap berpasangan | 6 | 7 |
| Contoh terjemahan SINTA_0564 | 7 | 8 |
| Contoh SINTA_0522 (opsional) | – | 9 |
| Keterbatasan dan perbaikan | – | 10 (atau 9 bila Tabel 7b tidak dipakai) |

Di draf ini tabel masih disebut dengan nomor kerjanya (Tabel 2, Tabel 7, Tabel 8). Sesuaikan semua rujukan "Tabel n"
di teks saat menempel. Nomor gambar tidak berubah (Gambar 1 di Metodologi, Gambar 2–8 di Hasil).

### 9.4 Istilah open-weight masih tersebar

Docx lama memuat "open-weight" 8 kali, "tertutup" 3 kali, dan "terbuka" 5 kali, **termasuk di judul**
("Perbandingan Lima Model Open-Weight"). Supaya sesuai permintaan dosen, ganti menjadi *open-source LLM* dan
*closed-source LLM*, misalnya judul menjadi "... Perbandingan Lima Open-Source LLM".

### 9.5 Diskusi: rujukan untuk perbaikan

Template meminta kekurangan di Diskusi diberi "paper lain yang dapat mengatasi kekurangan tersebut". Di Tabel 8,
baru butir 6 (Rei et al., 2022; Guerreiro et al., 2024) dan butir 7 (Xu, Sharaf, et al., 2024) yang punya rujukan.
Kolom "Rujukan" sudah ditambahkan. Butir 1, 2, dan 5 kini memakai empat referensi baru yang sudah diverifikasi
(bagian E di `referensi_baru.md`). Butir 4, 8, dan 9 bersifat teknis-administratif sehingga tidak memerlukan rujukan.

### 9.6 Referensi lama melebihi saran template

Template menyarankan referensi di luar 3–5 tahun terakhir "tidak lebih dari 5", kecuali metode utama. Saat ini ada
11 referensi sebelum 2022. Tujuh di antaranya metode utama (Papineni 2002, Lin 2004, Koehn 2004, Kim & Rush 2016,
Popović 2017, Post 2018, Xue 2021). Empat lainnya bisa dibuang beserta sitasinya bila ingin lebih dekat ke saran:
Aghajanyan 2021 (1 sitasi), Freitag 2021 (1), Kocmi 2021 (2), dan Cahyawijaya 2021 (2). Ini saran, bukan syarat
dosen; syarat dosen (≥ 30 referensi 2022–2026) sudah terpenuhi dengan 47.

---

## Checklist feedback dosen

| Feedback | Ditangani di | Status bahan |
|---|---|---|
| Abstrak: urgensi + konteks perkembangan LLM | §1 | draf siap |
| Abstrak: istilah *closed-source* / *open-source LLM* | §1, §0 | draf siap |
| Intro: hambatan/urgensi ber-referensi | §2 P1 | draf siap (Amano 2023, Steigerwald 2022) |
| Intro: metode penelitian lain + referensi | §2 P3 | draf siap |
| Intro: LLM yang dipakai orang lain | §2 P2–P3 | draf siap |
| Intro: hapus paragraf sistematika | §2 | instruksi |
| Material: alasan/urgensi subjek, hanya deskripsi | §3 | draf siap + tabel pemindahan |
| Metodologi: Mulai/Selesai, diawali pengumpulan data | §4.1 | gambar baru siap |
| Metodologi: teknik prompting + referensi | §4.3 | draf siap |
| Hasil: EDA dijelaskan | §5.2 | draf siap (cek satu kalimat RESTI) |
| Hasil: semua gambar dijelaskan | §5.2–5.6 | draf untuk Gambar 2–8 |
| Hasil: loss latih + validasi, masalah "epoch 0,2" | §5.3 | gambar baru + penjelasan |
| Hasil: tambah ROUGE | §5.4 | dihitung + tabel + bootstrap |
| Tabel 7: terjemahan benar, kesalahan tebal/keterangan | §5.7 | tabel baru siap |
| Hasil dan pembahasan digabung | §0, §5 | struktur |
| Diskusi: insight, keterbatasan, perbaikan → *future work* | §6, §7 | draf siap |
| Referensi ≥ 30 rentang 2022–2026 | §8 | 51 |
| Template: kalimat awalan Bab 3 | §9.1 | draf siap |
| Template: Diskusi memberi paper yang mengatasi kekurangan | §6 Tabel 8, §9.5 | draf siap (kolom Rujukan) |
| Konsistensi istilah *open-source LLM*, termasuk judul | §9.4 | instruksi |
