# Penerjemahan Mesin Indonesia–Inggris untuk Abstrak Ilmiah Berbasis Korpus Paralel Jurnal Nasional

Nov 7, 2026 · @satya

## Ringkasan

Proyek ini membangun korpus paralel Indonesia–Inggris dari abstrak jurnal nasional bidang informatika yang terakreditasi SINTA, lalu memakainya untuk fine-tuning model penerjemahan mesin (MT) pretrained pada arah Indonesia→Inggris. Hasilnya dibandingkan dengan performa zero-shot model yang sama dan dievaluasi dengan metrik otomatis (BLEU, chrF, COMET) serta error analysis manual. Target pengerjaan adalah 2 minggu.

## Latar Belakang

Banyak jurnal nasional mensyaratkan abstrak dalam dua bahasa, Indonesia dan Inggris. Dalam praktiknya, penulis sering menerjemahkan abstrak sendiri atau memakai mesin penerjemah umum seperti Google Translate. Kualitas abstrak bahasa Inggris yang dihasilkan pun sangat bervariasi. Studi kecil pada 15 abstrak hasil Google Translate, misalnya, menemukan 144 kesalahan yang didominasi kesalahan leksikal dan gramatikal (Herdawan, 2020).

Mesin penerjemah umum dilatih pada teks berdomain luas seperti berita, subtitle, dan web. Teks ilmiah punya ciri yang berbeda: terminologi spesifik bidang, kalimat pasif yang panjang, nominalisasi, dan register akademik yang formal. Akibatnya, terjemahan umum sering salah pada istilah teknis, mengubah struktur kalimat secara tidak wajar, atau menghasilkan register yang kurang akademik.

Di sisi lain, abstrak bilingual yang sudah terbit merupakan sumber data paralel yang besar dan tersedia terbuka melalui metadata OJS. Sumber ini belum banyak dimanfaatkan untuk melatih model MT domain ilmiah berbahasa Indonesia.

Catatan: klaim kewajiban abstrak dua bahasa perlu dirujuk ke pedoman akreditasi jurnal (ARJUNA/SINTA) atau author guidelines beberapa jurnal sebelum dipakai di slide.

## Rumusan Masalah

1. Bagaimana membangun korpus paralel Indonesia–Inggris yang bersih dan selaras pada level kalimat dari abstrak jurnal nasional bidang informatika?
2. Seberapa baik model MT pretrained (MarianMT dan NLLB-200) menerjemahkan abstrak ilmiah Indonesia→Inggris secara zero-shot?
3. Seberapa besar peningkatan kualitas terjemahan setelah model di-fine-tune dengan korpus abstrak tersebut?
4. Jenis kesalahan apa yang paling sering muncul pada terjemahan abstrak ilmiah, dan apakah fine-tuning mengurangi kesalahan tersebut?

## Urgensi

- **Kebutuhan nyata dan masif.** Banyak jurnal nasional mensyaratkan abstrak bahasa Inggris untuk setiap artikel, sementara banyak penulis tidak punya akses ke penerjemah profesional.
- **Kualitas data bilingual jurnal bermasalah.** Pada uji coba awal (lihat bagian Uji Coba Sumber Data), sekitar 20% record yang ditandai berbahasa Inggris ternyata berisi teks bahasa Indonesia.
- **Tren peralihan ke bahasa Inggris.** Uji coba menunjukkan banyak jurnal informatika peringkat atas kini hanya memuat abstrak bahasa Inggris (misalnya RESTI sejak 2025). Penulis Indonesia makin dituntut menghasilkan teks ilmiah bahasa Inggris yang baik.
- **Visibilitas riset Indonesia.** Abstrak bahasa Inggris yang buruk menurunkan keterbacaan dan peluang sitasi internasional, terutama untuk jurnal yang sedang mengejar indeksasi bereputasi.
- **Celah sumber daya.** Korpus abstrak paralel akademik yang sudah ada, seperti ACADATA, hanya mencakup bahasa Eropa. Belum ada korpus serupa yang terbuka untuk pasangan Indonesia–Inggris.
- **Biaya rendah.** Data tersedia terbuka dan model pretrained bisa di-fine-tune dengan GPU gratis, sehingga solusinya realistis untuk diadopsi institusi kecil.

## Tujuan dan Manfaat

Tujuan:

1. Menyusun korpus paralel abstrak ilmiah bidang informatika Indonesia–Inggris yang selaras pada level kalimat.
2. Mengukur performa zero-shot MarianMT dan NLLB-200 pada domain abstrak ilmiah informatika.
3. Mengukur dampak fine-tuning terhadap kualitas terjemahan.
4. Mengidentifikasi pola kesalahan terjemahan pada teks ilmiah.

Manfaat:

- **Akademik:** korpus dan hasil benchmark yang bisa dipakai penelitian MT domain ilmiah berikutnya.
- **Praktis:** model yang bisa membantu penulis dan pengelola jurnal menyusun draf abstrak bahasa Inggris, dengan tetap disunting manusia.

## Penelitian Terkait dan Kebaruan

Belum ditemukan penelitian yang membangun korpus abstrak jurnal nasional untuk fine-tuning NMT Indonesia→Inggris. Penelitian terdekat berbeda di satu atau dua aspek:

| Penelitian | Domain | Arah | Pendekatan | Perbedaan dengan proyek ini |
| --- | --- | --- | --- | --- |
| [ACADATA (2025)](https://arxiv.org/pdf/2510.12621) | Abstrak akademik | 12 bahasa Eropa | Korpus via OAI-PMH + fine-tuning LLM | Tidak mencakup bahasa Indonesia |
| [Al Rody & Walid (UNNES, 2026)](https://journal.unnes.ac.id/journals/ujm/article/view/27293) | Umum (\~45 ribu pasang kalimat) | ID–EN | Fine-tuning PEGASUS, T5, Komodo-7B | Bukan domain ilmiah |
| [Dwiastuti (2019)](https://invenio.nusl.cz/record/405089) | TED talks | EN↔ID | Transformer + domain adaptation | Domain lisan, bukan ilmiah |
| [Nugraheni (UGM, 2024)](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1388128) | Abstrak | EN→ID | Error analysis ChatGPT dan DeepL | Hanya evaluasi, tanpa membangun model |
| [Manarusana dkk. (Telkom University)](https://repositori.telkomuniversity.ac.id/pustaka/files/91259/resume/implementasi-mesin-translasi-inggris-indonesia-berbasis-statistik-untuk-literatur-karya-ilmiah-teknik-telekomunikasi-.pdf) | Literatur teknik telekomunikasi | EN→ID | SMT | Metode statistik lama, data kecil |

Kebaruan proyek ini ada pada kombinasi empat hal: korpus dari jurnal nasional bidang informatika yang dibangun sendiri, arah Indonesia→Inggris sesuai kebutuhan penulis, fine-tuning model NMT modern, dan error analysis berbasis kategori kesalahan.

Catatan: penelusuran belum menyeluruh. Perlu dicek ulang di Google Scholar dan Garuda sebelum proposal final.

## Ruang Lingkup dan Batasan

- **Arah terjemahan:** Indonesia→Inggris saja.
- **Domain:** satu bidang, yaitu informatika dan teknologi informasi. Tim memahami istilah bidang ini, sehingga pengecekan test set, glosarium, dan error analysis lebih akurat.
- **Sumber data:** jurnal OJS terakreditasi SINTA bidang informatika yang terbukti menyediakan abstrak dua bahasa di metadata OAI-PMH (lihat bagian Uji Coba Sumber Data). Jurnal dipilih berdasarkan hasil tes endpoint, bukan peringkat SINTA, karena banyak jurnal peringkat atas sudah beralih ke abstrak bahasa Inggris saja. Peringkat SINTA tiap jurnal tetap dicatat di metadata.
- **Ukuran target:** sekitar 2.500–3.000 abstrak dari 7 jurnal yang sudah diuji. Dengan asumsi sekitar 6 kalimat per abstrak, ini setara dengan perkiraan kasar 15–18 ribu pasang kalimat. Angka final bisa lebih kecil setelah alignment dan filtering, jadi angka di slide harus diambil dari data yang benar-benar terkumpul.
- **Model:** fine-tuning model pretrained, tanpa training dari nol.
- **Unit terjemahan:** kalimat, bukan dokumen utuh.
- **Batasan utama:** abstrak bahasa Inggris dari penulis dipakai sebagai referensi, padahal sebagian mungkin hasil mesin penerjemah atau mengandung kesalahan. Hal ini dimitigasi lewat pengecekan manual test set dan dilaporkan sebagai limitasi.

## Uji Coba Sumber Data

Uji coba dilakukan pada endpoint OAI-PMH 30 jurnal (29 bidang informatika dan 1 bidang elektro) untuk memastikan abstrak dua bahasa benar-benar tersedia. Setiap record diklasifikasikan per tahun terbit menjadi: paralel di field terpisah, campur dalam satu field, hanya satu bahasa, atau kosong.

### Jurnal yang bisa dipakai

| Jurnal | Endpoint OAI-PMH | Abstrak dwibahasa | Tahun dominan | Format |
| --- | --- | --- | --- | --- |
| JTIIK (UB) | `https://jtiik.ub.ac.id/index.php/jtiik/oai` | ±1.280 (dari 1.456 record) | 2014–2026, termasuk ±270 di 2025–2026 | Mayoritas campur dalam satu field (Indonesia lalu Inggris) |
| JURNAL RESTI (IAII) | `https://jurnal.iaii.or.id/index.php/RESTI/oai` | ±470 (dari 1.202 record) | 2018–2021; tidak ada di 2025–2026 | Field terpisah |
| JNTETI (UGM) | `https://jurnal.ugm.ac.id/v3/JNTETI/oai` | ≥330 dari ±370 record yang sudah terbaca (total 790 record) | 2016–2021 | Field terpisah |
| JuTISI (Maranatha) | `https://journal.maranatha.edu/index.php/jutisi/oai` | ±170 (dari 538 record) | 2022–2026, termasuk ±65 di 2025–2026 | Field terpisah |
| SISTEMASI | `https://sistemasi.ftik.unisi.ac.id/index.php/stmsi/oai` | ±85 (dari 1.252 record) | 2020–2021 | Mayoritas campur dalam satu field |
| JIKA (IPB) | `https://journal.ipb.ac.id/index.php/jika/oai` | ±80 (dari 167 record) | 2022–2026, termasuk ±25 di 2025–2026 | Field terpisah |
| KOMPUTA (Unikom) | `https://ojs.unikom.ac.id/index.php/komputa/oai` | ±60 (dari 288 record) | 2023–2026, termasuk ±37 di 2025–2026 | Field terpisah |

Total sekitar 2.500 abstrak dwibahasa, dan bisa mendekati 2.900 setelah JNTETI dibaca penuh. Sekitar 400 di antaranya terbit 2025–2026, cukup untuk mengambil test set ±500 pasang kalimat.

### Jurnal yang tidak cocok

- **Hanya satu bahasa di metadata:** IJCCS (UGM), MIB dan JURIKOM (STMIK Budi Darma), BITS, JUTIF (Unsoed), KLIK, JOIN (UIN SGD), Sisfokom, JSINBIS (Undip), Jurnal Informatika Mulawarman.
- **Endpoint menolak akses skrip (HTTP 403) atau timeout:** JEPIN dan JustIN (Untan), Techno.Com (Udinus), JPIT (Poltek Tegal), MATRIK (Bumigora), JUST IT (UMJ), JTSiskom (Undip), JIK dan Lontar Komputer (Udayana), Jurnal Linguistik Komputasional, JSI (Unsri), Jurnal Komputasi (Unila). Beberapa di antaranya mungkin masih bisa diakses lewat browser, tetapi tidak dipakai agar harvesting tetap otomatis.
- **Di luar bidang:** Jurnal Teknologi Elektro (Udayana) ikut dites tetapi tidak dihitung.

### Kesimpulan

- Jurnal peringkat atas cenderung beralih ke abstrak bahasa Inggris saja. Contohnya, RESTI tidak punya abstrak dwibahasa lagi sejak 2025, dan IJCCS (SINTA 2) sepenuhnya berbahasa Inggris. Karena itu, sumber data tidak dibatasi pada SINTA 1–2.
- Banyak jurnal (JTIIK, SISTEMASI) menggabungkan abstrak Indonesia dan Inggris dalam satu field, sehingga perlu pemisah berbasis language identification.
- Label `xml:lang` tidak selalu benar. Pada sampel awal RESTI, sekitar 20% record berlabel `en` ternyata berisi teks bahasa Indonesia.
- Angka di atas dihitung dengan heuristik sederhana (hitungan kata fungsi) dan dibulatkan. Angka final harus dikonfirmasi saat harvesting penuh. Peringkat SINTA tiap jurnal perlu dicek manual karena situs SINTA menolak akses skrip.

## Format Dataset

Korpus disimpan dalam format CSV (UTF-8), satu baris per pasang kalimat. Contoh nyata dari hasil uji coba harvesting ada di file `korpus_paralel_abstrak_id_en.csv`.

| Kolom | Isi |
| --- | --- |
| `pair_id` | ID pasangan kalimat, misalnya `DOC_01_S03` |
| `article_id` | ID abstrak asal; dipakai agar split dilakukan per abstrak |
| `jurnal`, `sinta`, `tahun` | Metadata sumber |
| `split` | `train`, `validation`, atau `test` |
| `format_asal` | `field_terpisah` atau `campur_satu_field` |
| `src_text` | Kalimat sumber bahasa Indonesia |
| `tgt_text` | Kalimat bahasa Inggris dari penulis artikel |
| `tgt_text_terkoreksi` | Khusus test set: referensi yang sudah dikoreksi manual, dipakai untuk evaluasi |
| `catatan_cek` | Khusus test set: jenis koreksi yang dilakukan |
| `labse_score` | Skor kemiripan LaBSE hasil alignment |
| `len_ratio` | Rasio jumlah kata Inggris terhadap Indonesia |
| `angka_cocok` | Apakah angka di kedua sisi cocok (filter kecocokan angka) |
| `oai_identifier`, `url` | Pelacakan ke artikel asli |

Temuan dari contoh nyata yang memperkuat metodologi:

- Referensi Inggris dari penulis bisa salah makna atau salah istilah. Contohnya, "pemadam kebakaran" diterjemahkan menjadi "fire extinguisher" (alat), padahal yang dimaksud adalah petugasnya. Ini alasan test set harus dikoreksi manual.
- Ada format angka yang tidak konsisten, misalnya penulis tetap memakai koma desimal di abstrak bahasa Inggris (`91,48%`). Filter kecocokan angka menandai kasus ini.
- JNTETI juga memuat artikel teknik elektro, sehingga perlu penyaringan topik agar korpus tetap berdomain informatika.

## Metodologi

Alur penelitian terdiri dari enam tahap berurutan, dengan tahap data sebagai titik paling kritis.

1. **Pengumpulan data.** Abstrak diambil lewat endpoint OAI-PMH jurnal OJS (`?verb=ListRecords&metadataPrefix=oai_dc`), dengan mengikuti `resumptionToken` sampai habis. Skrip harvesting memakai retry saat timeout dan menyimpan checkpoint per halaman, karena token bisa kedaluwarsa dan server jurnal sering lambat. Setiap abstrak disimpan bersama judul, nama jurnal, peringkat SINTA, dan tahun terbit.
2. **Pemisahan bahasa dan cleaning.**
   - Jika abstrak Indonesia dan Inggris ada di field terpisah, label `xml:lang` tetap diverifikasi ulang dengan language identification fastText `lid.176`.
   - Jika keduanya tercampur dalam satu field (seperti JTIIK dan SISTEMASI), teks dipecah per paragraf atau kalimat lalu dipisahkan berdasarkan hasil language identification.
   - Hapus tag HTML, kata kunci yang ikut masuk, dan karakter rusak; buang abstrak yang salah satu versinya kosong atau terlalu pendek; buang duplikat.
   - Untuk jurnal yang juga memuat bidang lain (misalnya JNTETI dengan artikel teknik elektro), saring artikel berdasarkan kata kunci topik informatika di judul dan abstrak.
   - Tidak dilakukan lowercasing, stopword removal, atau stemming. Berbeda dengan klasifikasi teks, model MT harus belajar dari teks utuh, termasuk kapitalisasi istilah teknis dan singkatan.
3. **Segmentasi dan sentence alignment.**
   - Segmentasi kalimat memakai Stanza (punya model bahasa Indonesia) ditambah pengecualian regex untuk singkatan ilmiah seperti `dkk.`, `et al.`, `No.`, `Vol.`, `Gambar 1.`, dan angka desimal. spaCy tidak dipakai karena tidak punya model segmentasi terlatih untuk bahasa Indonesia.
   - Kalimat diselaraskan dengan Bertalign berbasis embedding LaBSE, yang juga menangani pasangan 1–2 kalimat sehingga kesalahan segmentasi kecil masih bisa ditoleransi.
   - Filter pasangan: skor kemiripan LaBSE rendah, rasio panjang ekstrem, dan ketidakcocokan angka. Angka di kalimat Indonesia harus muncul di kalimat Inggris, dengan memperhatikan konversi desimal (`0,85` ↔ `0.85`).
4. **Split data.** Pembagian dilakukan per abstrak, bukan per kalimat, agar kalimat dari abstrak yang sama tidak bocor ke train dan test. Test set (sekitar 500 pasang kalimat) diambil dari abstrak terbitan 2025–2026 (terutama JTIIK, JuTISI, KOMPUTA, dan JIKA) untuk mengurangi kemungkinan data sudah dilihat model pretrained, lalu dicek dan dikoreksi manual. Sisanya dibagi menjadi train dan validation (sekitar 90:10).
5. **Modeling.**
   - Baseline zero-shot: `Helsinki-NLP/opus-mt-id-en` (MarianMT) dan `facebook/nllb-200-distilled-600M`.
   - Fine-tuning kedua model dengan data train menggunakan Hugging Face `Seq2SeqTrainer` di Google Colab atau Kaggle (GPU T4/P100). Hyperparameter awal: learning rate 2e-5 sampai 5e-5, 3–5 epoch, early stopping berdasarkan validation loss.
   - Pengaturan memori untuk NLLB-200: `fp16=True` (GPU T4 dan P100 tidak mendukung BF16), batch kecil dengan `gradient_accumulation_steps`, dan optimizer Adafactor bila memori kurang. Jika loss menjadi NaN dengan fp16, turunkan learning rate atau kembali ke fp32. NLLB-600M masih bisa di-fine-tune penuh di GPU 16 GB, sehingga LoRA/PEFT hanya dipakai bila memakai model yang lebih besar. MarianMT (±77 juta parameter) tidak memerlukan pengaturan khusus.
   - Opsional: satu LLM zero-shot sebagai pembanding. Mitigasi test set 2025–2026 tidak sepenuhnya berlaku untuk LLM yang dirilis lebih baru, karena LLM tersebut mungkin sudah melihat data 2025. Hal ini dilaporkan sebagai limitasi.
6. **Evaluasi.**
   - Metrik otomatis: sacreBLEU, chrF, dan COMET (`Unbabel/wmt22-comet-da`).
   - Error analysis manual pada sekitar 100 kalimat test, membandingkan output zero-shot dan fine-tuned. Rubrik anotasi memakai MQM versi ringkas: kategori terminologi, omisi atau adisi, salah terjemah makna, grammar, dan register akademik, masing-masing dengan tingkat keparahan minor atau mayor.
   - Anotasi ganda: minimal 50 kalimat dianotasi oleh dua anggota secara terpisah, lalu kesepakatannya diukur dengan Cohen's Kappa pada level kalimat (kategori kesalahan utama dan tingkat keparahan).
   - Analisis tambahan: performa per jurnal, per subtopik informatika (misalnya AI, jaringan, sistem informasi), per peringkat SINTA, dan per panjang kalimat.

## Timeline dan Pembagian Peran

| Tahap | Hari | Kegiatan | Output |
| --- | --- | --- | --- |
| 1. Persiapan | 1–2 | Konfirmasi 7 endpoint yang sudah dites, cek peringkat SINTA tiap jurnal secara manual, kunci scope | Daftar jurnal final |
| 2. Data | 3–6 | Harvesting, cleaning, language identification, sentence alignment, split, cek manual test set | Korpus train/validation/test |
| **Gate** | **6** | **Korpus harus siap sebelum lanjut ke modeling** | Statistik dataset |
| 3. Modeling | 7–10 | Inferensi zero-shot, fine-tuning MarianMT dan NLLB-200 | Checkpoint model |
| 4. Evaluasi | 11–12 | BLEU, chrF, COMET, error analysis, analisis per jurnal dan subtopik | Tabel skor dan kategori kesalahan |
| 5. Pelaporan | 13–14 | Laporan akhir dan slide | Laporan dan PPT |

Modeling baru bisa dimulai setelah korpus siap. Jika tahap data molor lewat hari 6, kurangi jumlah jurnal dan fokus ke MarianMT saja.

| Peran | Tugas utama | Tahap |
| --- | --- | --- |
| Data collection | Daftar jurnal, scraping OAI-PMH, penyimpanan metadata | Persiapan, Data |
| Cleaning dan alignment | Cleaning, language identification, sentence alignment, split | Data |
| Modeling | Inferensi zero-shot, fine-tuning, simpan checkpoint | Modeling |
| Evaluasi | Metrik otomatis, error analysis, anotasi ganda, analisis per jurnal dan subtopik | Evaluasi |
| Semua anggota | Cek manual test set, laporan, slide | Data, Pelaporan |

Pembagian ini mengasumsikan 4 anggota. Untuk 3 anggota, gabungkan peran data collection dengan cleaning dan alignment.

## Risiko dan Mitigasi

| Risiko | Dampak | Mitigasi |
| --- | --- | --- |
| Abstrak dwibahasa tidak tersedia di banyak jurnal (terbukti di uji coba: hanya 7 dari 30 jurnal yang cocok) | Data kurang, jadwal mundur | Pakai 7 endpoint yang sudah terbukti; tambah jurnal lain hanya setelah endpoint-nya dites |
| Abstrak Indonesia dan Inggris tercampur dalam satu field | Pasangan tidak bisa dibentuk | Pemisah berbasis language identification per paragraf atau kalimat |
| Endpoint menolak akses atau timeout saat harvesting | Data terputus di tengah | Retry, jeda antar request, dan checkpoint per halaman `resumptionToken` |
| Abstrak terbaru (2025–2026) terbatas karena banyak jurnal beralih ke bahasa Inggris saja | Test set kecil | Ambil test set dari JTIIK, JuTISI, KOMPUTA, dan JIKA yang masih dwibahasa |
| Label `xml:lang` salah (sekitar 20% di sampel uji coba) | Teks Indonesia masuk sebagai referensi Inggris | Language identification per sisi, buang pasangan yang kedua sisinya berbahasa sama |
| Referensi Inggris berkualitas rendah atau hasil mesin | Skor metrik bias, model belajar dari kesalahan | Filter similarity LaBSE, cek manual test set, laporkan sebagai limitasi |
| Data contamination pada model pretrained | Skor zero-shot terlalu tinggi | Test set dari abstrak terbitan 2025–2026 |
| GPU terbatas atau sesi Colab terputus | Fine-tuning NLLB gagal selesai | Prioritaskan MarianMT; simpan checkpoint per epoch; batasi panjang input 128–256 token |
| Alignment kalimat tidak akurat | Pasangan noisy masuk ke train | Pakai threshold similarity; cek sampel 50 pasang secara manual |
| Scope melebar | Tidak selesai dalam 2 minggu | Kunci scope di hari 2: satu arah, satu bidang (informatika), 2 model |

## Luaran yang Diharapkan

- Korpus paralel abstrak ilmiah Indonesia–Inggris (format CSV/JSONL) beserta skrip pengumpulan dan cleaning.
- Model MarianMT dan NLLB-200 hasil fine-tuning (bisa diunggah ke Hugging Face Hub).
- Tabel perbandingan skor BLEU, chrF, dan COMET antara zero-shot dan fine-tuned.
- Hasil error analysis per kategori kesalahan, lengkap dengan contoh kalimat.
- Laporan akhir dan slide presentasi.

## Referensi

- Lacunza dkk. (2025). [ACADATA: Parallel Dataset of Academic Data for Machine Translation](https://arxiv.org/pdf/2510.12621). arXiv:2510.12621.
- Al Rody, M. I. K., & Walid (2026). [Fine-Tuning Transformer Models for Indonesian Text Summarization and Translation](https://journal.unnes.ac.id/journals/ujm/article/view/27293). UNNES Journal of Mathematics, 15(1).
- Dwiastuti, M. (2019). [Indonesian-English Neural Machine Translation](https://invenio.nusl.cz/record/405089). Tesis magister, Charles University.
- Nugraheni, Y. M. (2024). [Analisis Kesalahan dan Evaluasi Mesin Penerjemahan ChatGPT dan DeepL pada Terjemahan Abstrak](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1388128). Tesis, Universitas Gadjah Mada.
- Manarusana, L., Ramdhani, M., & Usman, K. (tahun perlu dicek). [Implementasi Mesin Translasi Inggris-Indonesia Berbasis Statistik untuk Literatur Karya Ilmiah Teknik Telekomunikasi](https://repositori.telkomuniversity.ac.id/pustaka/files/91259/resume/implementasi-mesin-translasi-inggris-indonesia-berbasis-statistik-untuk-literatur-karya-ilmiah-teknik-telekomunikasi-.pdf). Telkom University.
- Larasati, S. D. (2012). [IDENTIC Corpus: Morphologically Enriched Indonesian-English Parallel Corpus](https://aclanthology.org/L12-1374/). LREC 2012.
- Herdawan (2020; nama lengkap penulis perlu dicek). [An Analysis on Indonesian-English Abstract Translation by Google Translate](https://ejournal.radenintan.ac.id/index.php/ENGEDU/article/view/7701). English Education: Jurnal Tadris Bahasa Inggris, UIN Raden Intan Lampung.

Referensi metode (format sitasi dan detail terbitan perlu dicek ulang ke sumbernya):

- Junczys-Dowmunt, M., dkk. (2018). Marian: Fast Neural Machine Translation in C++. ACL 2018 System Demonstrations.
- Tiedemann, J., & Thottingal, S. (2020). OPUS-MT: Building Open Translation Services for the World. EAMT 2020.
- NLLB Team (2022). [No Language Left Behind: Scaling Human-Centered Machine Translation](https://arxiv.org/abs/2207.04672). arXiv:2207.04672.
- Feng, F., dkk. (2022). Language-agnostic BERT Sentence Embedding (LaBSE). ACL 2022.
- Liu, L., & Zhu, M. (2023). Bertalign: Improved Word Embedding-based Sentence Alignment for Chinese–English Parallel Corpora of Literary Texts. Digital Scholarship in the Humanities.
- Qi, P., dkk. (2020). Stanza: A Python Natural Language Processing Toolkit for Many Human Languages. ACL 2020 System Demonstrations.
- Joulin, A., dkk. (2017). Bag of Tricks for Efficient Text Classification. EACL 2017. (dasar model fastText `lid.176`)
- Post, M. (2018). A Call for Clarity in Reporting BLEU Scores. WMT 2018. (sacreBLEU)
- Popović, M. (2015). chrF: Character n-gram F-score for Automatic MT Evaluation. WMT 2015.
- Rei, R., dkk. (2022). COMET-22: Unbabel-IST 2022 Submission for the Metrics Shared Task. WMT 2022.
- Lommel, A., Uszkoreit, H., & Burchardt, A. (2014). Multidimensional Quality Metrics (MQM): A Framework for Declaring and Describing Translation Quality Metrics. Tradumàtica, 12.
- Cohen, J. (1960). A Coefficient of Agreement for Nominal Scales. Educational and Psychological Measurement, 20(1).
