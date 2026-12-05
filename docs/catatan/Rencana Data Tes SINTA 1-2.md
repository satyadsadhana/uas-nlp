# Rencana Data Tes: Abstrak Jurnal SINTA 1–2

Disusun 22 November 2026. Data tes dipakai sekali jalan bersama training: setiap notebook melatih model, lalu langsung menguji model sebelum dan sesudah tuning pada data tes yang sama.

## Tujuan

Data tes harus netral. Kunci jawabannya adalah abstrak berbahasa Indonesia yang ditulis sendiri oleh penulis artikel, bukan terjemahan Claude. Inputnya adalah abstrak berbahasa Inggris dari artikel yang sama.

| Hal | Rencana |
|---|---|
| Sumber | Jurnal informatika/ilmu komputer terakreditasi SINTA 1 atau SINTA 2 |
| Syarat artikel | Punya abstrak bahasa Indonesia **dan** bahasa Inggris |
| Jumlah | **100 abstrak** (±700 kalimat) + 20 cadangan |
| Tahun terbit | Utama 2022–2025 (sama dengan data latih). Kalau kurang, longgarkan ke 2019–2025 |
| Satuan | Per abstrak utuh, sama dengan data latih dan validasi |
| File akhir | `test.csv`, ditambahkan ke dataset Kaggle yang sama |

Kenapa 100: waktu run Qwen3.5-4B sudah 8–9,5 jam. Menerjemahkan 100 abstrak dua kali (sebelum dan sesudah tuning) menambah kira-kira 1 jam, jadi masih di bawah batas 12 jam. 200 abstrak bisa membuat Qwen terlalu mepet.

## Kandidat jurnal

Dari uji coba endpoint OAI-PMH sebelumnya (lihat `Proposal Awal v1 - Penerjemahan Mesin Indonesia-Inggris.md`, bagian Uji Coba Sumber Data). Peringkat SINTA **wajib dicek manual** di sinta.kemdiktisaintek.go.id karena situsnya menolak akses skrip dan peringkat bisa berubah.

| Jurnal | Peringkat (perlu dicek) | Abstrak dwibahasa di metadata | Catatan |
|---|---|---|---|
| JNTETI (UGM) | SINTA 2 (terkonfirmasi di situs jurnal, berlaku s.d. 2027) | Ya, field terpisah | Dwibahasa dominan 2016–2021; cek apakah 2022–2025 masih ada |
| JTIIK (UB) | Diduga SINTA 2, belum terkonfirmasi | Ya, ±270 di 2025–2026 | Indonesia dan Inggris tercampur dalam satu field, perlu dipisah |
| JURNAL RESTI (IAII) | Diduga SINTA 2/1 | Hanya 2018–2021 | Sejak 2025 hanya bahasa Inggris |
| JOIN, JUITA, Khazanah Informatika, JITEKI, JANAPATI, Kinetik | Disebut SINTA 2 di daftar Unesa (belum tentu terbaru) | Belum dites | JOIN dulu hanya satu bahasa di metadata; sisanya perlu dites |

### Hasil cek jurnal SINTA 1 (22 November 2026)

Jurnal komputer SINTA 1 yang ditemukan: Register (Unipdu), CommIT (Binus), Journal of ICT Research and Applications (ITB), dan IJEECS/IJECE/TELKOMNIKA (terindeks Scopus). Hasil tes endpoint OAI-PMH (sampel record sejak 2023):

| Jurnal | Peringkat | Bahasa abstrak di metadata |
|---|---|---|
| Register | SINTA 1 (SK 2024), Scopus | Inggris saja (61/61) |
| CommIT | SINTA 1 | Inggris saja (99/99) |
| JIKI UI | SINTA 1 menurut daftar kampus | Inggris saja |
| JSI UI | Belum pasti | Inggris saja di metadata, padahal DOAJ menyebut naskah Indonesia juga diterima |
| Kinetik | SINTA 2 (SK 177/E/KPT/2024 s.d. 2028) | Inggris saja (100/100) |
| JTIIK | Belum pasti | Sebagian Indonesia dan Inggris dalam satu field (±37% sampel) |
| JNTETI, JITEKI, Lontar Komputer, JICTRA | – | Endpoint timeout atau menolak skrip, perlu dicoba lagi |

Kesimpulan:
- **SINTA 1 tidak bisa dipakai.** Semuanya hanya memuat abstrak bahasa Inggris, jadi tidak ada kunci jawaban Indonesia tulisan manusia.
- Banyak jurnal SINTA 1 juga terindeks Scopus, sehingga bisa tumpang tindih dengan data latih. Data latih kita sudah berisi 10 abstrak IJEECS. Pengecekan tumpang tindih lewat judul/DOI tetap wajib.
- Metadata OAI banyak jurnal hanya menyimpan satu abstrak. Abstrak Indonesia sering hanya ada di PDF, jadi untuk jurnal seperti itu abstrak harus diambil dari PDF artikel. Pekerjaannya lebih banyak, tetapi masih bisa dilakukan untuk 120 abstrak.

### Hitungan abstrak dwibahasa per tahun (panen OAI-PMH penuh, 22 November 2026)

Situs SINTA hanya menyimpan profil jurnal (nama, peringkat, ISSN, tautan situs), bukan abstrak. Jadi SINTA dipakai untuk **memilih jurnal dan memastikan peringkat**, lalu abstraknya dipanen dari endpoint OAI-PMH situs jurnal masing-masing. robots.txt SINTA tidak melarang apa pun (`Disallow:` kosong). Daftar jurnal bisa dicari di `sinta.kemdiktisaintek.go.id/journals?q=<kata kunci>`, dan filter peringkat dikirim lewat formulir (`filter_accreditation[1]`, `filter_accreditation[2]`).

| Jurnal | Peringkat (dicek di SINTA) | 2022 | 2023 | 2024 | 2025 | Bentuk |
|---|---|---|---|---|---|---|
| JTIIK (UB) | S2 | ±190 | ±159 | ±150 | ±149 | Indonesia + Inggris dalam satu field (97 dari 100 sampel) |
| JNTETI (UGM) | S2 | 40 | 43 | 34 | 1 | Field terpisah (panen sempat timeout, angka bisa sedikit kurang) |
| RESTI (IAII) | S2 | 16 | 24 | 4 | 0 | Field terpisah |
| JUITA (UMP) | S2 | 0 | 0 | 0 | 10 | Field terpisah, tetapi ada contoh isi Indonesia yang berbeda dari versi Inggris |
| JOIN (UIN SGD) | **S1**, Scopus | 0 | 5 | 0 | 0 | Hampir semua Inggris saja |

Angka JTIIK adalah jumlah artikel berbahasa Indonesia (dari kolom `dc:language`), dan hampir semuanya memuat kedua abstrak dalam satu field. Kesimpulan:
- **2022–2025 tetap cukup** tanpa melonggarkan tahun. JTIIK saja punya ±650 abstrak, ditambah JNTETI ±118 dan RESTI ±44.
- **SINTA 1 praktis tidak menyumbang.** Data tes akan hampir seluruhnya dari SINTA 2. Ini ditulis jujur di laporan, dengan alasan bahwa jurnal SINTA 1 informatika memakai abstrak bahasa Inggris saja.
- Supaya tidak didominasi satu jurnal, sampel 120 dibagi kira-kira: JTIIK 60, JNTETI 40, RESTI 20 (seimbang per tahun bila memungkinkan).

Temuan lama yang perlu diingat: banyak jurnal peringkat atas, terutama SINTA 1, sudah beralih ke abstrak bahasa Inggris saja (misalnya IJCCS, RESTI sejak 2025). Jadi kemungkinan besar sumber utamanya jurnal SINTA 2. Kalau total abstrak yang lolos kurang dari 120, pilihannya melonggarkan tahun, bukan menurunkan peringkat.

## Langkah

1. **Cek peringkat dan kelayakan jurnal** (manual, ±1 jam). Buka profil tiap kandidat di situs SINTA dan catat peringkat serta masa berlakunya. Buka 2–3 artikel 2022–2025 dan pastikan ada abstrak Indonesia dan Inggris. Hasilnya tabel final 3–6 jurnal.
2. **Harvest metadata lewat OAI-PMH** (skrip, aku yang buat: `scripts/harvest_sinta.py`). Ambil `ListRecords` dengan `oai_dc`, ikuti `resumptionToken`, simpan checkpoint, dan catat jurnal, peringkat, tahun, judul, serta URL. Kalau endpoint menolak skrip, ambil abstrak dari halaman artikel secara manual atau ganti jurnal.
3. **Pisahkan bahasa dan bersihkan.** Untuk field terpisah, label bahasanya tetap dicek ulang karena dulu ±20% label `en` ternyata berisi teks Indonesia. Untuk field campur, pisahkan dengan deteksi bahasa. Buang bagian "Kata kunci"/"Keywords", label struktur, dan sisa HTML.
4. **Saring otomatis.**
   - Kedua sisi ada, panjang 80–400 kata.
   - Rasio panjang Indonesia/Inggris wajar.
   - Angka di sisi Inggris muncul juga di sisi Indonesia.
   - Tidak ada duplikat.
   - Tidak tumpang tindih dengan data latih Scopus (cek judul dan DOI).
5. **Ambil sampel 120** secara acak dan seimbang per jurnal dan per tahun: 100 utama dan 20 cadangan.
6. **Cek manual oleh tim**, dibagi rata antaranggota.
   - Pastikan isi Inggris dan Indonesia memang satu abstrak yang sama, tidak ada kalimat yang hilang di salah satu sisi.
   - Kunci jawaban Indonesia **tidak boleh diubah**, karena itu tulisan asli penulis.
   - Abstrak yang tidak cocok dibuang dan diganti dari cadangan.
7. **Simpan `test.csv`** dengan kolom: `id, jurnal, sinta, tahun, judul, url, abstrak_en, abstrak_id`. Unggah sebagai versi baru dataset Kaggle `uas-nlp-abstrak-en-id-final` dan perbarui `dataset_final_untuk_teman.zip`.
8. **Tambah sel tes di kelima notebook** (aku yang kerjakan). Sel ini membaca `test.csv` kalau ada, menerjemahkan dengan model sebelum dan sesudah tuning, lalu menyimpan `skor_test.csv` dan `prediksi_test.csv` ke zip hasil. Setelah itu jalankan smoke test singkat, baru kirim notebook ke teman.

## Perkiraan waktu

| Langkah | Siapa | Waktu |
|---|---|---|
| 1. Cek peringkat jurnal | Tim (browser) | ±1 jam |
| 2–5. Harvest, bersihkan, saring, sampel | Claude | ±0,5–1 hari, tergantung endpoint |
| 6. Cek manual 120 abstrak | Tim, dibagi 5 orang | ±1–2 jam per orang |
| 7–8. `test.csv`, sel tes, smoke test | Claude | ±0,5 hari |

Notebook final baru dikirim ke teman setelah langkah 8 selesai.

## Keterbatasan yang ditulis di laporan

- Di jurnal SINTA, abstrak Inggris biasanya terjemahan penulis dari versi Indonesia, kadang dibantu mesin penerjemah. Artinya arah aslinya Indonesia→Inggris, sedangkan kita menguji Inggris→Indonesia. Kunci jawabannya tetap tulisan asli manusia, jadi netral untuk semua model.
- Kualitas bahasa Inggris penulis bervariasi, sehingga skor absolut bisa lebih rendah dibanding validasi. Yang dibandingkan adalah selisih antarmodel dan antara sebelum dan sesudah tuning.
- Kunci jawaban hanya satu versi terjemahan, sehingga BLEU cenderung rendah untuk terjemahan yang benar tetapi berbeda kata. chrF dan (kalau sempat) COMET membantu menutupi ini.
- Data tes berasal dari jurnal nasional, sedangkan data latih dari Scopus internasional. Ini justru menguji apakah model bisa digeneralisasi ke gaya penulisan lain.

## Yang perlu diputuskan

1. Jumlah: 100 abstrak (disarankan) atau lebih?
2. Tahun: 2022–2025 ternyata cukup (lihat hitungan di atas), jadi tidak perlu dilonggarkan.
3. Siapa saja yang mengecek manual (langkah 1 dan 6)?

## Hasil verifikasi (22 November 2026)

Setiap pasangan dibaca utuh dan dinilai kesetaraan isinya (kalimat per kalimat, angka, istilah). Keputusan per abstrak ada di `data/sinta/verifikasi_120.csv`, dicatat dengan `scripts/catat_verifikasi.py`.

| Keputusan | Jumlah (125 diperiksa: 120 kandidat + 5 tambahan JTIIK) |
|---|---|
| layak | 82 |
| layak (catatan): salah ketik, satu frasa kecil berbeda, pemisah angka tidak konsisten | 20 |
| tidak layak: kalimat hilang/bertambah, angka berbeda, teks rusak, atau kunci jawaban hasil mesin | 23 |

Alasan tidak layak yang paling sering: ID menambah atau menghilangkan satu kalimat utuh (±12), angka berbeda antarbahasa (4: 3.2 vs 3,22; 79 vs 80; 99.9 vs 99; 77.22 vs 77,72 di pool), teks EN terpotong/rusak (2), dan satu abstrak ID yang jelas hasil mesin penerjemah. RESTI paling banyak gugur (7 dari 20), JNTETI paling bersih (3 dari 40).

`test.csv` (`scripts/buat_test_sinta.py`): 100 utama (82 layak + 18 layak dengan catatan; JTIIK 50, JNTETI 37, RESTI 13; 2022: 27, 2023: 25, 2024: 24, 2025: 24) + 2 cadangan. Sudah diunggah sebagai versi baru dataset Kaggle `iwayansatya/uas-nlp-abstrak-en-id-final` dan dimasukkan ke `kaggle/dataset_final_untuk_teman.zip`. Tidak ada tumpang tindih dengan train/val.

Verifikasi ini dilakukan oleh Claude. Untuk laporan, sebaiknya tim memeriksa ulang sampel kecil (misalnya 20 abstrak) agar ada pemeriksaan manusia.
