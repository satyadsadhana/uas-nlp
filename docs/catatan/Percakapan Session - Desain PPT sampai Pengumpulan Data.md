# Percakapan Session: Desain konversi folder UAS ke PPT

Diekspor dari Claude Code (desktop app) pada 15 November 2026. Berisi seluruh pesan pengguna dan jawaban Claude. Output alat (hasil perintah, isi file, hasil pencarian) tidak disertakan; pemanggilan alat dicatat singkat di bawah tiap jawaban. Waktu dalam WIB.

File terkait: `UAS/Alur Project v2 - LLM Inggris ke Indonesia.md` (rencana terbaru), `UAS/Presentasi Progres UAS NMT Abstrak Ilmiah v2.pptx` (deck pendekatan lama), `UAS/scripts/tes_akses_scopus.py` (tes akses Scopus).

## Status terakhir (untuk session baru)

- **Pendekatan sekarang:** fine-tuning LLM open source ringan (QLoRA) untuk terjemahan abstrak ilmiah Inggris→Indonesia. Data latih diterjemahkan oleh Claude (Opus 5.5) lewat Claude Code, bukan API; prompt-nya dicatat di laporan. Pembanding utama: model yang sama sebelum tuning; LLM closed source sebagai batas atas.
- **Sudah diputuskan:** domain Computer Science saja (`SUBJAREA(COMP)`), tahun 2022–2025, semua artikel (tidak hanya open access), pengambilan proporsional per tahun dan acak per bulan dengan batas ±20 abstrak per jurnal, kumpulkan ±2.600 abstrak, terjemahkan bertahap minimal ±1.000 abstrak (target 2.000).
- **Usulan yang menunggu "gas" dari pengguna:** data uji ±80 abstrak SINTA dwibahasa 2025–2026 (input Inggris, kunci jawaban Indonesia asli; buang pasangan yang Inggrisnya salah makna); evaluasi per abstrak utuh (d-BLEU, chrF, COMET).
- **Akses:** API key Elsevier ada di `~/.config/pybliometrics.cfg`; tes 5/5 abstrak berhasil dari laptop. GPU: Kaggle T4×2 (pakai fp16, tanpa FlashAttention 2, model ≤3B seperti Qwen2.5-3B).
- **Langkah berikutnya:** (1) tes query Scopus hitung-saja per tahun/bulan, (2) harvesting ±2.600 abstrak ke `UAS/data/`, (3) harvesting data uji SINTA.

---

## Pengguna · 08 Nov 2026 19:05

aku mau jadiin isi folder UAS jadi ppt. coba rancang dulu bagusnya kek gimana

---

## Claude · 08 Nov 2026 19:05

Aku udah baca isi folder UAS. Isinya proposal penelitian (MT Indonesia→Inggris untuk abstrak jurnal informatika) plus CSV sampel korpus berisi 65 pasang kalimat dari 9 abstrak. Karena belum ada hasil eksperimen, deck-nya kurancang sebagai **presentasi proposal**. Alurnya kubikin seperti rantai pertanyaan: tiap bagian dibuka dengan satu pertanyaan, dan judul tiap slide berupa kalimat klaim, bukan cuma topik.

#### Alur slide (18 utama + backup)

**Babak 1: "Ada masalah apa?"**
1. **Judul**: judul, nama tim, mata kuliah.
2. **Hook**: contoh nyata dari CSV kalian. "Pemadam kebakaran" diterjemahkan penulisnya jadi *"fire extinguisher"* (alat pemadam, padahal maksudnya petugas). Ini pembuka yang kuat karena datanya dari korpus sendiri.
3. **Kenapa MT umum gagal di teks ilmiah**: 3 ciri teks ilmiah (istilah teknis, kalimat pasif panjang, register formal), ditambah angka 144 kesalahan di 15 abstrak hasil Google Translate.
4. **Rumusan masalah**: 4 kartu RQ.
5. **Urgensi**: 6 poin dipadatkan jadi 4 ikon (kebutuhan masif, data bilingual bermasalah, tren ke bahasa Inggris, belum ada korpus ID–EN).

**Babak 2: "Sudah ada yang ngerjain belum?"**
6. **Penelitian terkait sebagai matriks centang**: baris = 5 penelitian, kolom = domain ilmiah / ID→EN / NMT modern / error analysis. Cuma baris "Proyek ini" yang centang semua, jadi kebaruannya langsung kelihatan.
7. **Ruang lingkup**: satu strip berisi arah, domain, sumber, ukuran, model, dan unit terjemahan.

**Babak 3: "Datanya ada nggak?"** (bagian terkuat kalian, karena sudah ada uji coba nyata)
8. **Funnel**: 30 jurnal dites → 7 cocok, sisanya gugur karena cuma satu bahasa, HTTP 403/timeout, atau di luar bidang.
9. **Bar chart 7 jurnal**: JTIIK 1.280 … KOMPUTA 60, totalnya ±2.500 abstrak.
10. **3 temuan uji coba**: jurnal top beralih ke bahasa Inggris saja; abstrak ID dan EN campur dalam satu field; ±20% label `xml:lang` salah.
11. **Format dataset**: satu baris CSV asli ditampilkan sebagai kartu, kolom pentingnya diberi highlight.

**Babak 4: "Gimana caranya?"**
12. **Diagram pipeline 6 tahap** (slide utama bagian ini): Harvest → Lang-ID & cleaning → Alignment → Split → Modeling → Evaluasi.
13. **Zoom tahap data**: fastText lid.176 → Stanza → Bertalign + LaBSE → 3 filter (skor LaBSE, rasio panjang, kecocokan angka).
14. **Split anti-bocor**: split per abstrak, test set dari terbitan 2025–2026 dan dikoreksi manual.
15. **Desain eksperimen 2×2**: MarianMT vs NLLB-200, zero-shot vs fine-tuned.
16. **Evaluasi**: BLEU/chrF/COMET di kiri, error analysis MQM + Cohen's Kappa di kanan.

**Babak 5: "Realistis nggak?"**
17. **Gantt 14 hari** dengan penanda **Gate hari 6** yang mencolok, plus rencana cadangan kalau molor.
18. **Top 4 risiko + luaran**, lalu penutup.

**Backup** (setelah slide penutup, buat sesi tanya jawab): tabel risiko lengkap, daftar jurnal yang gugur, referensi.

#### Gaya visual
- **16:9, gaya akademik bersih**: background terang, warna utama navy, satu aksen saja (teal) untuk angka dan highlight.
- **Motif dwibahasa**: teks Indonesia dan Inggris selalu tampil berpasangan kiri–kanan. Motif ini dipakai konsisten di hook, kartu dataset, dan contoh error.
- **Font**: Plus Jakarta Sans untuk teks, monospace untuk endpoint dan nama model.
- **Maksimal ±30 kata per slide**. Penjelasan detail masuk speaker notes.

#### Yang perlu kamu konfirmasi
- **Durasi presentasi berapa menit?** Kalau 10 menit, slide 7, 11, dan 13 sebaiknya digabung atau dipindah ke backup.
- **Ada hasil eksperimen yang belum masuk folder?** Kalau ada, babak 4–5 kuganti jadi slide hasil.
- **Ada klaim yang menurut catatan kalian sendiri masih perlu dicek** sebelum masuk slide: kewajiban abstrak dua bahasa (ARJUNA), nama lengkap Herdawan, dan tahun paper Manarusana. Untuk sementara klaim kewajiban itu kutulis lebih lunak ("banyak jurnal mensyaratkan…").

<details><summary>Alat yang dipakai (3)</summary>

- `Bash`: List project and UAS folder files
- `Bash`: Read UAS markdown and peek at CSV
- `Bash`: Summarize CSV sample by journal and split

</details>

---

## Pengguna · 08 Nov 2026 19:07

coba cek file presentasi proposal, kita improve itu aja

---

## Claude · 08 Nov 2026 19:07

Isi PDF-nya berupa gambar, jadi aku render tiap halaman untuk dibaca.

Aku sudah buka [Presentasi Proposal NMT Abstrak Ilmiah.pdf](UAS/Presentasi%20Proposal%20NMT%20Abstrak%20Ilmiah.pdf) (12 slide) dan mencocokkannya dengan proposal .md serta CSV. Visualnya sudah oke: palet navy dan oranye konsisten, font rapi, slide pembuka dan penutup gelap. Masalah utamanya ada di isi, karena beberapa slide tidak cocok dengan proposal kalian sendiri.

#### Isi yang salah (wajib diperbaiki)
- **Slide 5, angka target korpus.** Di slide tertulis "6–10 jurnal SINTA 1 & 2, 3.500+ abstrak, 25.000 pasang kalimat". Proposal menulis 7 jurnal, ±2.500–2.900 abstrak, dan perkiraan 15–18 ribu pasang. Proposal juga sengaja *tidak* membatasi ke SINTA 1–2, karena jurnal peringkat atas sudah beralih ke abstrak bahasa Inggris saja.
- **Slide 7, daftar jurnal.** Slide menyebut "RESTI, JNTETI, JIKI UI, Kursor, JOIN". JOIN justru masuk daftar jurnal yang *tidak cocok* (cuma satu bahasa), sedangkan JIKI UI dan Kursor tidak dites sama sekali. Yang benar: JTIIK, RESTI, JNTETI, JuTISI, SISTEMASI, JIKA, KOMPUTA.
- **Slide 7, cara deteksi bahasa.** Slide bilang bahasa dipisahkan lewat `xml:lang`. Padahal temuan kalian sendiri: label itu salah di ±20% record, makanya dipakai fastText lid.176.
- **Slide 8 dan 9, contoh data.** Contoh output OAI dan tabel sampel (EfficientNet, SMOTE, dll.) dikarang. Padahal kalian punya CSV asli, dan isinya lebih menarik.
- **Slide 11, progress bar metrik.** Bar BLEU/chrF/COMET terlihat seperti skor hasil, padahal eksperimen belum dijalankan. Ini bisa dikritik dosen. Selain itu, slide menulis chrF++ sedangkan proposal menulis chrF.
- **Slide 12, timeline.** Jadwal di slide (fine-tuning hari 7–9, evaluasi 10–14) beda dengan proposal (7–10, 11–12, 13–14). Gate hari 6 juga tidak muncul.
- **Slide 6, pipeline.** Slide berisi 5 tahap, proposal 6 tahap. Tahap language identification hilang, dan ekspornya ditulis JSONL padahal dataset kalian CSV.
- **Slide 3.** Judulnya "Rumusan Masalah & Tujuan", tapi isinya cuma 3 tujuan. Rumusan masalahnya ada 4, dan RQ zero-shot tidak muncul.
- **Slide 2.** Klaim "Jurnal SINTA mewajibkan…" ditandai di proposal sebagai perlu dirujuk dulu. Data 144 kesalahan dari Herdawan, yang jadi bukti kuat, malah tidak dipakai.

#### Bagian proposal yang tidak masuk
- **Uji coba 30 jurnal → 7 cocok.** Ini bagian terkuat kalian karena membuktikan data benar-benar ada.
- **3 temuan uji coba**: jurnal top beralih ke abstrak Inggris saja, abstrak campur dalam satu field, label `xml:lang` salah.
- **Detail pipeline**: Stanza, Bertalign, filter kecocokan angka.
- **Evaluasi**: Cohen's Kappa dan tingkat keparahan MQM.
- **Lainnya**: urgensi, risiko dan mitigasi, nama anggota tim di slide judul.

#### Masalah desain
- Konten cuma mengisi pita tengah, jadi sepertiga atas slide kosong di bawah judul (slide 3, 5, 6, 7, 9).
- Judul slide berupa topik ("Cara Kerja Pengambilan Dataset"). Lebih kuat kalau berupa klaim, misalnya "Hanya 7 dari 30 jurnal yang menyediakan abstrak dwibahasa".
- Timeline dijejalkan jadi satu baris di slide penutup. Isinya cukup untuk satu slide Gantt sendiri.

#### Struktur revisi (16 slide, gaya visual tetap)
1. Judul + nama tim
2. **Baru: hook dari CSV.** "Pemadam kebakaran" diterjemahkan penulis jadi *"fire extinguisher"*.
3. Latar belakang (slide 2 diperbaiki, ditambah data 144 kesalahan)
4. 4 rumusan masalah
5. **Baru:** urgensi
6. Penelitian terkait (ditambah Dwiastuti)
7. **Baru:** funnel 30 → 7 jurnal + bar chart jumlah abstrak per jurnal
8. **Baru:** 3 temuan uji coba
9. Pipeline 6 tahap
10. Detail tahap data + split anti-bocor (gabungan slide 7 dan 8 lama)
11. Sampel korpus **asli** dari CSV, termasuk baris yang angkanya tidak cocok
12. Desain eksperimen 2×2: MarianMT/NLLB × zero-shot/fine-tuned
13. Evaluasi tanpa bar palsu, ditambah MQM dan Kappa
14. **Baru:** Gantt 14 hari dengan Gate hari 6
15. Top 4 risiko + luaran
16. Penutup

PDF ini berupa gambar, jadi tidak bisa diedit langsung. Revisinya harus dibangun ulang, atau diperbaiki dari file source-nya kalau kamu masih punya.

<details><summary>Alat yang dipakai (15)</summary>

- `Bash`: Search for proposal presentation files
- `Bash`: Extract text from the proposal PDF
- `Bash`: Render PDF pages to PNG images
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s01.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s02.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s03.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s04.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s05.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s06.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s07.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s08.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s09.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s10.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s11.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/slides/s12.png

</details>

---

## Pengguna · 08 Nov 2026 19:23

gate 6 hari gausah. isinya ini aja : 
jadi minggu depan itu presentasi progres ttg project UAS ini dan bikin ppt, isinya minimal memuat:
- gambaran umum ttg project sesuai topik kalian, bisa berisi usulan, problem, urgensi, metodologi, dll. nilainya 50%
- dataset yang sesuai project yang akan dibikin. nilainya 50%

---

## Claude · 08 Nov 2026 19:23

Oke, Gate hari 6 kuhapus. Karena rubriknya 50:50, deck-nya kubagi jadi dua bagian dengan bobot slide yang seimbang. Bagian dataset kuberi slide lebih banyak, karena di situ progres nyata kalian ada: uji coba 30 endpoint dan sampel korpus sudah jadi. Ini juga pas dengan konteks presentasi progres.

#### Rancangan revisi (17 slide)

**1. Judul**: judul project, nama anggota, NIM, kelas.

##### Bagian A: Gambaran Umum Project (50%)
2. **Hook**: kalimat asli dari CSV. "Pemadam kebakaran" diterjemahkan penulisnya jadi *"fire extinguisher"*. Pesannya: abstrak bahasa Inggris di jurnal nasional pun bisa salah.
3. **Problem**: kenapa MT umum gagal di teks ilmiah (istilah teknis, kalimat pasif panjang, register akademik), ditambah data 144 kesalahan di 15 abstrak hasil Google Translate.
4. **Rumusan masalah**: 4 kartu RQ (korpus, zero-shot, efek fine-tuning, pola kesalahan).
5. **Urgensi**: 4 poin. Kebutuhan masif, tren ke bahasa Inggris, belum ada korpus ID–EN untuk domain akademik, biaya rendah.
6. **Penelitian terkait & kebaruan**: tabel slide 4 lama, ditambah Dwiastuti. Baris "Proyek Kami" diberi highlight.
7. **Usulan & metodologi**: pipeline 6 tahap. Harvest OAI-PMH → Lang-ID & cleaning → Alignment → Split → Fine-tuning → Evaluasi.
8. **Modeling & evaluasi**: desain 2×2 (MarianMT/NLLB × zero-shot/fine-tuned), BLEU/chrF/COMET, error analysis MQM + Cohen's Kappa. Tanpa bar palsu.

##### Bagian B: Dataset (50%)
9. **Sumber data**: OAI-PMH jurnal OJS. Ditampilkan satu contoh request asli dan field metadata yang diambil.
10. **Uji coba 30 jurnal → 7 cocok**: funnel dengan alasan gugur (cuma satu bahasa, HTTP 403/timeout, di luar bidang).
11. **7 jurnal terpilih**: bar chart jumlah abstrak dwibahasa, JTIIK ±1.280 sampai KOMPUTA ±60, total ±2.500. Format field tiap jurnal (terpisah/campur) ditandai.
12. **3 temuan uji coba**: jurnal top beralih ke abstrak Inggris saja; ID dan EN campur dalam satu field; ±20% label `xml:lang` salah.
13. **Pembentukan korpus**: fastText lid.176 → Stanza → Bertalign + LaBSE → 3 filter (skor LaBSE, rasio panjang, kecocokan angka).
14. **Struktur dataset**: tabel kolom CSV (`pair_id`, `src_text`, `tgt_text`, `tgt_text_terkoreksi`, `labse_score`, `angka_cocok`, …) dan fungsi tiap kolom.
15. **Sampel korpus asli**: 3–4 baris dari CSV. Satu pasangan bagus, satu referensi yang salah makna lalu dikoreksi manual, satu yang angkanya tidak cocok (koma desimal `91,48%`).
16. **Progres & statistik saat ini**: sampel 65 pasang kalimat dari 9 abstrak di 6 jurnal, split 39 train / 16 validation / 10 test. Ditambah target korpus penuh (±2.500 abstrak) dan rencana split (test dari terbitan 2025–2026, dibagi per abstrak).

**17. Penutup**: timeline 14 hari (tanpa gate), luaran, terima kasih.

Gaya visualnya tetap seperti deck lama (navy, aksen oranye, font yang sama). Perbaikannya ada tiga: konten mengisi ruang kosong di bawah judul, judul slide berupa klaim, dan semua angka mengikuti proposal serta CSV.

---

## Pengguna · 08 Nov 2026 19:25

Ya, bikin .pptx

---

## Claude · 08 Nov 2026 19:25

Tooling sudah siap (pptxgenjs terinstal, render cek pakai PowerPoint di laptopmu). Sekarang aku tulis script deck 19 slide-nya.

Now rendering via PowerPoint to check visually.

Render pertama sudah kucek, judul yang turun ke baris kedua dan beberapa tata letak sudah kuperbaiki. Sekarang cek ulang hasil render-nya.

Deck progresnya sudah jadi: [Presentasi Progres UAS NMT Abstrak Ilmiah.pptx](UAS/Presentasi%20Progres%20UAS%20NMT%20Abstrak%20Ilmiah.pptx). Isinya 19 slide yang bisa diedit di PowerPoint, dan file-nya lolos validasi. Semua slide sudah kucek lewat render PowerPoint di laptopmu. Ada dua judul yang tadinya turun ke baris kedua dan menabrak konten, sudah kubetulkan.

**Susunan slide (bobot dua bagian seimbang):**
- **Pembuka**: slide judul.
- **Bagian A, Gambaran Umum (7 slide konten):** contoh nyata "fire extinguisher" dari CSV, latar belakang (data 144 kesalahan), 4 rumusan masalah, urgensi, tabel penelitian terkait, pipeline 6 tahap, desain eksperimen 2×2 dan evaluasi.
- **Bagian B, Dataset (8 slide konten):**
  - Sumber OAI-PMH dengan contoh request asli.
  - Chart 30 → 7 jurnal.
  - Chart jumlah abstrak per jurnal.
  - 3 temuan uji coba.
  - Langkah pembentukan korpus dan split.
  - Tabel kolom CSV.
  - 3 baris sampel asli dari CSV.
  - Progres saat ini: 65 pasang kalimat, 9 abstrak, 6 jurnal, split 39/16/10.
- **Penutup**: timeline 14 hari tanpa gate, luaran, terima kasih.

Semua angka mengikuti proposal .md dan CSV. Chart-nya chart asli PowerPoint, jadi angkanya bisa kamu ubah langsung. Tiap slide sudah punya speaker notes berisi naskah singkat untuk presentasi.

**Yang perlu kamu cek atau lengkapi:**
- **Nama anggota.** Slide judul baru berisi nama dan NIM kamu. Tambahkan nama anggota lain.
- **Klaim yang masih perlu rujukan.** Di slide urgensi kutulis "banyak jurnal meminta abstrak bahasa Inggris", tidak "mewajibkan", karena rujukan ARJUNA/SINTA-nya belum ada. Nama lengkap Herdawan juga masih perlu dicek.
- **Kolom `labse_score` di CSV masih kosong.** Di slide progres kutulis jujur bahwa skor LaBSE baru dihitung saat harvesting penuh.
- **Font.** Deck ini pakai Calibri dan Consolas, bukan Plus Jakarta Sans seperti deck lama, karena font itu tidak terpasang di laptopmu. Warna dan nuansanya tetap sama.

<details><summary>Alat yang dipakai (22)</summary>

- `Skill`: anthropic-skills:pptx
- `Bash`: Check memory and available tooling
- `Bash`: Install pptxgenjs and look for PowerPoint
- `Bash`: Pull example rows and check fonts
- `Bash`: Inspect apply_theme dependencies
- `Write`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/build.js
- `Bash`: Build deck and validate it
- `PowerShell`: Export deck to PDF via PowerPoint and render PNGs
- `Bash`: Combine slide renders into 2x2 grids
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/grid1.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/grid2.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/grid3.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/grid4.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/grid5.png
- `Bash`: Apply layout fixes to build script
- `Bash`: Rebuild and validate deck
- `PowerShell`: Re-render changed slides into grids
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/qgrid1.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/qgrid2.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/qgrid3.png
- `Bash`: Render title and hook slides
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/hgrid.png

</details>

---

## Pengguna · 08 Nov 2026 19:46

Ada beberapa hal yang menurutku harus direvisi. Yang pertama, yang 4 pertanyaan yang ingin jawab project ini tuh, menurutku kebanyakan. Jadi pilih 3 aja. Yang membangun korpus tuh kayaknya nggak usah deh. Atau enggak yang pola kesalahan. Aku masih bingung mau yang mana. Terus yang zero shot nih buat apa coba? Seberapa baik Marian bla bla bla. Menerjemahkan abstrak ilmiah tanpa pelatihan tambahan. Itu menurutku kayak nggak usah sih. Jadi kayak perlu rumusan masalah yang kuat sama intinya kayak usulan, problem, urgensi, metodologi gitu-gitu loh. Kalau yang tadi itu kan research question, kayak enggak. Mending dibikin format yang spesifik kayak problem awalnya tuh apa, yang itu kan, yang fire extinguisher itu. Terus urgensinya apa? Urgensinya tuh kayak bla bla bla. Misal masih banyak yang masih pakai bahasa Indonesia atau masih banyak yang pakai Google Translate dan kualitasnya jelek. Misal itu urgensinya. Terus usulannya tuh yang itu tadi kita bikin mesin translator tuh usulan. Terus metodologinya itu sesuai dengan yang tadi kayak nyari data, bla bla bla bla bla, tuning, bla bla bla bla bla. Itu. Terus buat dataset menurutku kamu tuh terlalu spesifik ya. Maksudnya gara-gara kita udah nyari data informatika tuh kayak kita harus ngasih tahu gitu loh. Padahal kalau menurutku mending dijelasin aja kayak kita tuh pakai data dari abstrak jurnal, dari Sinta gitu aja. Terus dikasih contoh kayak yang tadi, satu baris bla bla bla ini sama sampel nyatanya ini. Itu udah bagus. Udah bagus ini ya. Contoh datasetnya. Menurutku udah itu aja sih, kayak kita nggak usah terlalu yang panjang banget loh, soalnya menurutku intinya tuh harus memuat yang aku mau tadi. Karena beberapa yang harus dimuatkan dan karena ini kayak masih progres awal, jadi lebih kerancangannya aja. Jadi nggak usah yang research question terlalu kompleks gitulah. Soalnya menurutku research question yang kamu kasih itu masih terlalu kompleks. Coba kamu pertimbangin dong. Aku soalnya juga masih bingung kan. Baiknya gimana? Soalnya yang kamu kasih itu agak terlalu kompleks gitu, dan aku masih belum paham.

---

## Claude · 08 Nov 2026 19:47

File lama sedang terbuka di PowerPoint, jadi revisinya kusimpan sebagai file baru (v2).

Setuju, versi kemarin terlalu kompleks untuk presentasi progres awal. Revisinya sudah jadi: [Presentasi Progres UAS NMT Abstrak Ilmiah v2.pptx](UAS/Presentasi%20Progres%20UAS%20NMT%20Abstrak%20Ilmiah%20v2.pptx), 12 slide (sebelumnya 19). File lama tidak berubah karena masih terbuka di PowerPoint, jadi v2 kusimpan sebagai file baru. File lolos validasi dan semua slide sudah kucek lewat render PowerPoint.

#### Rumusan masalah: pilihanku
Dari tiga opsi itu, yang kubuang **"membangun korpus"**, bukan pola kesalahan. Alasannya, mengumpulkan data itu langkah pengerjaan, bukan pertanyaan, jadi tempatnya di metodologi. Pola kesalahan tetap kupertahankan karena nyambung langsung dengan problem "fire extinguisher".

Soal zero-shot: kamu benar, dia tidak perlu jadi pertanyaan sendiri. Tapi pembandingnya tetap dibutuhkan. Kalau tidak ada model "sebelum dilatih", kalian tidak bisa membuktikan model kalian lebih bagus. Jadi kugabung ke pertanyaan nomor 2 dengan bahasa sederhana, dan istilah "zero-shot" tidak muncul lagi di slide.

Hasilnya 3 pertanyaan:
1. Bagaimana membangun mesin penerjemah Indonesia→Inggris khusus abstrak ilmiah dengan data abstrak jurnal SINTA?
2. Apakah hasilnya lebih baik dibandingkan model yang belum dilatih dengan data abstrak?
3. Kesalahan apa yang masih sering muncul, dan apakah berkurang setelah model dilatih?

#### Isi deck sekarang
- **Bagian A** (judul kecil di atas tiap slide sesuai format yang kamu mau):
  - **Problem**: contoh "fire extinguisher".
  - **Urgensi**: banyak penulis pakai Google Translate dan hasilnya jelek (144 kesalahan di 15 abstrak), jurnal makin menuntut abstrak Inggris, dan belum ada penerjemah khusus abstrak ilmiah.
  - **Rumusan masalah**: 3 pertanyaan di atas.
  - **Usulan**: abstrak Indonesia → mesin penerjemah hasil fine-tuning → draf abstrak Inggris.
  - **Metodologi**: 5 langkah (kumpulkan data → bersihkan → pasangkan kalimat → fine-tuning → evaluasi), plus satu baris "cara menguji: sebelum vs sesudah dilatih".
- **Bagian B**:
  - **Sumber data**: abstrak jurnal SINTA, diambil otomatis, lalu dipecah jadi pasangan kalimat. Target ±2.500 abstrak.
  - **Struktur dataset**: tabel kolom yang langsung berisi contoh satu baris asli.
  - **Sampel nyata**: tabel yang kamu bilang sudah bagus.
- **Penutup**: timeline 14 hari dan terima kasih.

**Yang kubuang:** tabel penelitian terkait, slide modeling dan evaluasi yang detail, uji coba 30 jurnal beserta chart-nya, 3 temuan uji coba, dan penekanan bidang informatika. Kalau dosen bertanya kenapa hanya 7 jurnal, penjelasannya ada di proposal .md dan bisa dijawab langsung saat tanya jawab.

Nama anggota lain masih perlu kamu tambahkan di slide judul.

<details><summary>Alat yang dipakai (9)</summary>

- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/build.js
- `Write`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/body2.js
- `Bash`: Build revised 12-slide deck and validate
- `Bash`: Build revised deck as v2 and validate
- `PowerShell`: Render v2 deck to grid images
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/vgrid1.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/vgrid2.png
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/vgrid3.png
- `Bash`: Tighten table rows and rebuild v2

</details>

---

## Pengguna · 08 Nov 2026 19:58

Terus aku mau nanya buat yang pertanyaan kedua yang sekarang. Kan itu apakah hasil terjemahannya lebih baik dibanding model penerjemah yang belum dilatih dengan data abstrak? Misal hasilnya lebih jelek, itu gimana? Apa kita harus improve terus apa gimana? Aku tuh kayak bingung gitu loh, kayak kira-kira misal kita lakuin ini apakah hasilnya udah pasti lebih bagus daripada model terjemahan yang belum dilatih dengan data abstrak? Itu yang dimaksud tuh kayak dibandingkan dengan pre-trainnya apa gimana? Coba kamu jawab dulu itu. Terus apa sih rencana ukuran data tuh kayaknya jangan dulu deh. Atauin aja gimana ya, aku masih bingung. Terus yang pasang kalimat uji itu juga masih bingung apakah udah bagusan gitu. Terus yang target teks terkoreksi ini buat apa? Buat data uji apa gimana? Terus yang ngoreksi siapa? Terus yang di bagian sampel nyata terus yang di koreksi manual itu maksudnya gimana? Kayak kita scraping dulu ntar baru dikoreksi apa gimana?

---

## Claude · 08 Nov 2026 19:59

Wajar kalau bingung, karena bagian ini memang belum dijelaskan di slide. Aku jawab satu per satu.

#### 1. Pertanyaan kedua: dibandingkan dengan apa?

Iya, maksudnya **dibandingkan dengan model pretrained-nya sendiri**. Kalian pakai model yang sudah ada di Hugging Face (MarianMT `opus-mt-id-en` dan NLLB-200), lalu:
- **Sebelum dilatih**: model dipakai apa adanya untuk menerjemahkan kalimat uji, lalu dinilai.
- **Sesudah dilatih**: model yang sama di-fine-tune dengan data abstrak, lalu menerjemahkan kalimat uji yang *sama* dan dinilai lagi.

Selisih nilainya itulah jawaban pertanyaan kedua.

**Apakah pasti lebih bagus?** Tidak pasti, tapi kemungkinannya besar. Melatih ulang model dengan data dari domain yang sama (domain adaptation) umumnya menaikkan kualitas, dan itu sudah banyak terbukti di penelitian MT. Hasilnya bisa saja tidak naik atau malah turun kalau:
- datanya terlalu sedikit,
- datanya kotor (banyak pasangan kalimat yang tidak cocok),
- latihannya kebanyakan epoch, sehingga model hafal data latih (overfitting).

**Kalau hasilnya lebih jelek?** Itu tetap hasil penelitian yang sah. Justru karena hasilnya belum pasti, bagian ini ditulis sebagai *pertanyaan* ("apakah…"), bukan klaim ("model kami lebih baik"). Kalian tidak wajib terus-menerus improve sampai menang. Langkah wajarnya dalam waktu 2 minggu:
1. Cek dulu kualitas data latih, karena ini penyebab yang paling sering.
2. Coba beberapa setting latihan: learning rate, jumlah epoch, early stopping.
3. Kalau tetap tidak naik, laporkan apa adanya dan analisis kenapa. Pertanyaan ketiga (pola kesalahan) membantu di sini, karena kalian bisa menunjukkan di mana model membaik dan di mana memburuk.

#### 2. "Rencana ukuran data"

Angka ±2.500 abstrak itu perkiraan kasar dari uji coba, bukan hasil pengumpulan, jadi memang berisiko kalau ditampilkan seperti janji. Saranku kartu itu diganti dengan data yang benar-benar sudah ada, misalnya: "Progres: 65 pasang kalimat sampel dari 9 abstrak. Jumlah final menyusul setelah pengumpulan penuh." Ini jujur dan pas untuk presentasi progres.

#### 3. "Pasang kalimat uji" itu apa?

Data dibagi jadi dua kelompok:
- **Data latih**: dipakai untuk mengajari model.
- **Data uji**: disimpan, tidak pernah dilihat model saat latihan, dan baru dipakai di akhir untuk mengetes.

Analoginya: data latih itu latihan soal, data uji itu ujian. Angka ±500 pasang dipilih karena cukup untuk mengetes tapi masih sanggup dicek manual. Data uji diambil dari abstrak terbitan 2025–2026 supaya kecil kemungkinan model pretrained pernah melihatnya. Kalau ternyata pernah, nilainya jadi terlalu bagus, seperti ujian dengan soal bocoran.

#### 4. `tgt_text_terkoreksi` untuk apa, dan siapa yang mengoreksi?

Metrik seperti BLEU, chrF, dan COMET menilai terjemahan model dengan cara **membandingkannya dengan kunci jawaban**. Kunci jawabannya adalah terjemahan Inggris dari penulis (`tgt_text`). Masalahnya, kunci jawaban itu bisa salah. Contoh: penulis menulis "fire extinguisher", lalu model menerjemahkan dengan benar jadi "firefighter". Model yang benar itu malah dinilai salah karena tidak cocok dengan kunci.

Karena itu **khusus data uji**, kunci jawabannya dicek dan dibetulkan. Hasil pembetulannya disimpan di `tgt_text_terkoreksi`, sedangkan `tgt_text` asli tetap disimpan.

- **Kenapa cuma data uji?** Data latih jumlahnya ribuan, jadi mustahil dicek satu-satu. Untuk data latih, kesalahan kecil ditoleransi dan disaring otomatis dengan filter.
- **Siapa yang mengoreksi?** Anggota kelompok sendiri. Proposal kalian juga menulis "semua anggota: cek manual test set". Kalau 500 pasang dibagi 4 orang, masing-masing sekitar 125 kalimat. Caranya: baca kalimat Indonesia dan Inggrisnya. Kalau Inggrisnya salah, tulis versi yang benar dan isi kolom `catatan_cek` dengan jenis kesalahannya.

#### 5. Urutan kerjanya: scraping dulu, baru dikoreksi?

Iya, betul:
1. Ambil abstrak otomatis (harvesting/scraping).
2. Bersihkan dan pasangkan kalimat secara otomatis.
3. Bagi jadi data latih dan data uji.
4. **Hanya data uji** yang dicek manual oleh tim, lalu kunci jawaban yang salah dibetulkan.
5. Latih model dengan data latih, lalu uji dengan data uji yang sudah dikoreksi.

Contoh "dikoreksi manual" di slide sampel nyata adalah hasil percobaan langkah 4 yang sudah kalian lakukan pada data sampel.

Kalau setuju, ada tiga perubahan yang bisa kuterapkan ke v2:
- Kartu "Rencana ukuran data" diganti dengan progres nyata (65 pasang kalimat).
- Catatan di slide sampel diperjelas jadi "dikoreksi oleh tim, khusus data uji".
- Speaker notes di slide metodologi ditambah penjelasan data latih vs data uji.

---

## Pengguna · 08 Nov 2026 20:01

Boleh nggak kalau jangan ditulis dulu, buat rencana ukuran datanya? Tapi aku takut ditanyain juga sih sama dosen besok. Jadi mendingan tulis apa enggak? Terus yang udah tahu di tadi kan kamu bilangnya udah di chat. Itu maksudnya udah dicek tuh gimana? Oh, berarti yang target tekstur koreksi itu buat yang tes aja. Jadi kolom yang trend itu pasti kosong semua, gitu kah?

---

## Claude · 08 Nov 2026 20:01

Aku cek dulu CSV-nya supaya jawabannya pasti.

#### 1. Ukuran data: ditulis atau tidak?

Saranku: **jangan tulis target angka di slide, tapi siapkan jawabannya.** Caranya:
- **Di slide:** tulis yang sudah pasti saja, yaitu "Progres: 65 pasang kalimat sampel dari 9 abstrak. Jumlah final menyusul setelah pengumpulan penuh."
- **Di speaker notes (jawaban kalau dosen bertanya):** "Dari uji coba ke 30 jurnal, ada 7 jurnal yang memuat abstrak dua bahasa, perkiraannya sekitar 2.500 abstrak. Angka pastinya baru diketahui setelah pengumpulan penuh."

Dengan begitu kalian tidak terlihat menjanjikan angka, tapi tetap siap kalau ditanya. Menurutku ini aman karena memang masih tahap progres.

#### 2. Maksud "sudah dicek" tadi

Kesimpulanku itu kuambil dari isi CSV, bukan dari pengetahuan tentang siapa yang mengerjakannya. Di file [korpus_paralel_abstrak_id_en.csv](UAS/korpus_paralel_abstrak_id_en.csv), 10 baris data uji sudah punya isian `tgt_text_terkoreksi` dan `catatan_cek`. Contohnya:
- DOC_08_S02: "Salah istilah: 'pemadam kebakaran' (orang) diterjemahkan 'fire extinguisher' (alat)"
- DOC_08_S03: "Salah terjemah: 'teknologi informasi' menjadi 'technological information'"
- DOC_09_S01: "Sudah benar"

Artinya, pengecekan manual untuk data uji sudah dicoba pada sampel ini. **Siapa yang mengisinya aku tidak tahu**, bisa kamu sendiri, teman sekelompok, atau tool yang dipakai saat membuat file ini. Sebelum presentasi, sebaiknya tanyakan ke kelompok siapa yang mengoreksi. Kalau dosen bertanya, kalian harus bisa menjawab "kami yang mengecek". Kalau ternyata belum ada yang benar-benar mengecek, cek ulang 10 baris itu bersama-sama dulu. Isinya sedikit, jadi cepat.

#### 3. Kolom `tgt_text_terkoreksi` di data train kosong semua?

Iya, betul. Di CSV sekarang:

| Split | Jumlah baris | `tgt_text_terkoreksi` terisi |
|---|---|---|
| train | 39 | 0 (kosong semua) |
| validation | 16 | 0 (kosong semua) |
| test | 10 | 10 (terisi semua) |

Satu detail penting: di data uji, kolom ini **diisi untuk semua baris, termasuk yang sudah benar**. Kalau terjemahan penulis sudah benar, isinya disalin sama persis dan catatannya "Sudah benar" (ada 3 baris seperti ini). Dengan begitu, waktu evaluasi semua kalimat uji punya kunci jawaban di kolom yang sama.

Kalau setuju, perubahan ini bisa kumasukkan ke v2 sekaligus:
- Kartu angka target diganti dengan progres nyata.
- Jawaban soal perkiraan ukuran data ditaruh di speaker notes.
- Keterangan di slide struktur dan sampel diperjelas jadi "diisi untuk semua data uji, dicek oleh tim".

<details><summary>Alat yang dipakai (1)</summary>

- `Bash`: Check which rows have corrected references

</details>

---

## Pengguna · 08 Nov 2026 20:02

Ya udah, perbaikan aja itu.

---

## Claude · 08 Nov 2026 20:02

Perbaikannya sudah masuk ke [Presentasi Progres UAS NMT Abstrak Ilmiah v2.pptx](UAS/Presentasi%20Progres%20UAS%20NMT%20Abstrak%20Ilmiah%20v2.pptx). File lolos validasi dan slide yang berubah sudah kucek lewat render, tidak ada teks yang terpotong.

**Yang berubah di slide:**
- **Sumber data:** kartu "Rencana ukuran data" diganti jadi "Progres saat ini": 65 pasang kalimat sampel dari 9 abstrak, dan 10 pasang kalimat uji yang sudah dicek manual oleh tim.
- **Struktur dataset:** isi `tgt_text_terkoreksi` sekarang "Kunci jawaban yang dicek tim, diisi untuk semua data uji". Di bawah tabel ada catatan bahwa kolom ini kosong di data latih dan validasi.
- **Sampel data:** catatan baris kedua jadi "Salah makna, dikoreksi tim (data uji)". Ditambah satu baris alur: data dikumpulkan otomatis dulu, lalu khusus data uji dicek manual oleh tim.

**Yang ditambah di speaker notes:**
- **Slide sumber data:** jawaban kalau dosen bertanya soal ukuran data. Isinya perkiraan ±2.500 abstrak dari 7 jurnal hasil uji coba, angka final menyusul setelah pengumpulan penuh, dan rencana data uji ±500 pasang.
- **Slide metodologi:** penjelasan data latih vs data uji, dan jawaban kalau hasilnya ternyata tidak lebih baik.
- **Slide struktur:** kenapa kunci jawaban data uji perlu dicek.

Slide sumber data sekarang menulis bahwa 10 kalimat uji "sudah dicek manual oleh tim". Sebelum presentasi, pastikan memang ada anggota kelompok yang mengecek 10 baris itu, atau cek ulang bersama-sama. Nama anggota lain juga masih perlu ditambahkan di slide judul.

<details><summary>Alat yang dipakai (4)</summary>

- `Bash`: Apply text revisions to deck script
- `Bash`: Rebuild v2 deck and validate
- `PowerShell`: Render changed slides to a grid
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/wgrid.png

</details>

---

## Pengguna · 08 Nov 2026 20:07

Bisa nggak bagian awal setelah cover itu diganti sama hook yang menarik itu, kayak pertanyaan mungkin? Pernah nggak sih kalian nyoba translate tulisan ilmiah di Google Translate itu hasilnya jelek banget kan? Seperti itulah. Tapi kayak di pertanyaan nggak usah yang spesifik gini, ntar buat yang ngomong spesifiknya bakal aku atau kelompokku gitu. Jadi cuma pertanyaan hook aja.

---

## Claude · 08 Nov 2026 20:07

Sisa satu perbaikan kecil: memaksa pertanyaan hook pindah baris di tempat yang pas (sed sempat menyisipkan newline asli). Lagi kubetulkan.

Deck sudah ter-build ulang. Tinggal render sekali lagi untuk memastikan slide hook-nya rapi.

Bisa, slide hook-nya sudah kutambahkan tepat setelah cover di [Presentasi Progres UAS NMT Abstrak Ilmiah v2.pptx](UAS/Presentasi%20Progres%20UAS%20NMT%20Abstrak%20Ilmiah%20v2.pptx). Sekarang deck-nya 13 slide. File lolos validasi dan slide-nya sudah kucek lewat render PowerPoint.

Isi slide-nya:
- **Pertanyaan utama** (besar, background gelap): "Pernah coba translate tulisan ilmiah pakai Google Translate?"
- **Pertanyaan susulan** (kecil, di bawahnya): "Hasilnya sudah layak dipakai?"
- **Tanda tanya besar warna oranye** di sisi kanan sebagai visual.

Pertanyaannya sengaja kubuat umum, tanpa contoh atau angka. Penjelasan detailnya diserahkan ke yang presentasi. Di speaker notes ada saran alur bicaranya: lempar pertanyaan ke audiens, beri jeda, ceritakan pengalaman atau contoh umum, lalu masuk ke contoh "fire extinguisher" di slide Problem.

Kalau pertanyaan susulannya terasa berlebihan, kamu bisa langsung hapus teks kecil itu di PowerPoint.

<details><summary>Alat yang dipakai (13)</summary>

- `Bash`: Add hook slide and rebuild deck
- `PowerShell`: Render the new hook slide
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/hook.png
- `Bash`: Force line break in hook question and rebuild
- `Bash`: Insert line break in hook title and rebuild
- `Bash`: Fix newline escape and rebuild deck
- `Bash`: Inspect the broken lines
- `Bash`: Join broken line with escaped newline and rebuild
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/build2.js
- `Edit`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/build2.js
- `Bash`: Rebuild deck and validate
- `PowerShell`: Render the updated hook slide
- `Read`: C:/Users/iws/AppData/Local/Temp/claude/323bef85d4040148/b58fd620-9d5a-4adb-ad34-755c60197db6/scratchpad/build/hook2.png

</details>

---

## Pengguna · 09 Nov 2026 14:16

sup, gimana ya mau lanjutin ininya

---

## Claude · 09 Nov 2026 14:16

Tergantung yang mau dilanjutin yang mana. Aku jawab dua-duanya ya.

#### Kalau maksudnya PPT-nya
Deck v2 sudah lengkap untuk presentasi minggu ini. Sebelum tampil, tinggal tiga hal:
1. **Tambahkan nama anggota lain** di slide judul.
2. **Pastikan 10 kalimat uji di CSV benar-benar sudah dicek tim**, karena slide sumber data menulis "sudah dicek manual oleh tim".
3. **Latihan pakai speaker notes.** Jawaban cadangan soal ukuran data, data latih vs data uji, dan "kalau hasilnya jelek" sudah ada di notes.

#### Kalau maksudnya project UAS-nya
Urutannya mengikuti metodologi di slide. Yang paling kritis adalah data, karena modeling baru bisa jalan setelah data siap.

1. **Pengumpulan data (paling dekat).** Bikin skrip harvesting OAI-PMH untuk 7 jurnal yang sudah dites. Skripnya mengikuti `resumptionToken` sampai habis, pakai retry dan checkpoint, lalu menyimpan abstrak ID dan EN beserta metadatanya.
2. **Cleaning dan pemasangan kalimat.** Cek bahasa dengan fastText, pisahkan abstrak yang campur dalam satu field, pecah per kalimat dengan Stanza, pasangkan dengan Bertalign + LaBSE, lalu filter. Hasilnya CSV dengan format yang sama seperti sampel sekarang.
3. **Split dan koreksi data uji.** Data uji ±500 pasang dari terbitan 2025–2026, dibagi rata ke anggota untuk dicek manual.
4. **Fine-tuning di Colab/Kaggle.** Mulai dari MarianMT dulu karena ringan, baru NLLB-200.
5. **Evaluasi.** BLEU, chrF, COMET untuk model sebelum vs sesudah dilatih, lalu error analysis.

Saranku mulai dari langkah 1. Aku bisa bikinkan skrip harvesting-nya di folder UAS, lalu kita tes ke satu jurnal dulu (misalnya JuTISI yang kecil) sebelum dijalankan ke ketujuh jurnal. Mau mulai dari situ, atau ada bagian lain yang mau dikerjakan duluan?

---

## Pengguna · 09 Nov 2026 14:50

kita ada file contoh datanya ga

---

## Claude · 09 Nov 2026 14:51

Ada, namanya [korpus_paralel_abstrak_id_en.csv](UAS/korpus_paralel_abstrak_id_en.csv) di folder UAS. Menurut proposal .md, file ini hasil uji coba harvesting. Contoh-contoh di slide (fire extinguisher, koma desimal 91,48%, dan lain-lain) juga diambil dari file ini.

**Isinya:**
- **65 baris** (65 pasang kalimat) dari **9 abstrak** di **6 jurnal**: RESTI, JNTETI, JTIIK, JuTISI, JIKA, KOMPUTA. SISTEMASI belum ada di sampel.
- **Split:** 39 train, 16 validation, 10 test. Data test diambil dari JTIIK dan JuTISI terbitan 2025.
- **16 kolom**, sesuai format di proposal: `pair_id`, `article_id`, `jurnal`, `sinta`, `tahun`, `split`, `format_asal`, `src_text`, `tgt_text`, `tgt_text_terkoreksi`, `catatan_cek`, `labse_score`, `len_ratio`, `angka_cocok`, `oai_identifier`, `url`.

**Kolom yang masih kosong atau belum lengkap:**
- `labse_score` kosong semua, karena alignment otomatis dengan Bertalign/LaBSE belum dijalankan.
- `sinta` kosong, karena peringkat SINTA tiap jurnal belum dicek manual.
- `tgt_text_terkoreksi` dan `catatan_cek` hanya terisi di 10 baris test, sesuai rencana.
- Ada beberapa karakter rusak di teks (misalnya "Na�ve" di DOC_02), jadi tahap cleaning memang diperlukan.

Jadi file ini sudah cukup sebagai **contoh format dan bahan presentasi**, tapi belum bisa dipakai untuk melatih model karena isinya cuma 65 pasang. Untuk fine-tuning butuh ribuan pasang dari harvesting penuh. Kalau mau, skrip harvesting-nya bisa kubuat supaya hasilnya langsung keluar dalam format CSV yang sama dengan file ini.

---

## Pengguna · 09 Nov 2026 14:54

coba bikinin diagram alurnya dong

---

## Claude · 09 Nov 2026 14:54

Itu diagram alur project-nya dari awal sampai akhir. Warna hijau toska untuk tahap dataset, ungu untuk tahap model.

Cara membacanya:
- **Jalur tengah** adalah pembentukan dataset: data diambil dari jurnal, dibersihkan, lalu dipasangkan per kalimat.
- **Setelah split, alurnya bercabang dua.** Data latih langsung dipakai untuk fine-tuning. Data uji dicek manual dulu oleh tim supaya kunci jawabannya benar.
- **Kedua cabang bertemu lagi di evaluasi.** Model sebelum dan sesudah dilatih sama-sama diuji dengan data uji yang sudah dicek.

Setiap kotak bisa diklik kalau mau penjelasan lebih detail untuk tahap itu. Diagram ini juga bisa kumasukkan sebagai slide di deck v2, misalnya menggantikan atau melengkapi slide Metodologi.

<details><summary>Alat yang dipakai (2)</summary>

- `read_me`
- `show_widget`: alur_project_nmt_abstrak

</details>

---

## Pengguna · 09 Nov 2026 14:57

kenapa data uji nya harus yang terbitan 2025-2026?

---

## Claude · 09 Nov 2026 14:57

Alasannya supaya ujiannya adil, tidak seperti ujian dengan soal bocoran.

**Masalahnya: model pretrained mungkin pernah "melihat" soalnya.** MarianMT (OPUS-MT) dan NLLB-200 dilatih dengan data teks dalam jumlah sangat besar yang dikumpulkan dari internet. Abstrak jurnal yang terbit beberapa tahun lalu bisa saja ikut terambil sebagai data latih mereka. Kalau kalimat uji kalian ternyata pernah dilihat model saat pretraining:
- Model "sebelum dilatih" bisa mendapat nilai terlalu tinggi, karena sebagian jawabannya sudah dihafal, bukan benar-benar diterjemahkan.
- Perbandingan sebelum vs sesudah fine-tuning jadi tidak adil, sehingga jawaban rumusan masalah nomor 2 bisa menyesatkan.

Masalah ini disebut *data contamination* atau kebocoran data uji.

**Kenapa 2025–2026?** Kedua model itu dirilis jauh sebelum 2025. OPUS-MT sekitar 2020, NLLB-200 tahun 2022. Abstrak yang terbit 2025–2026 belum ada saat model itu dilatih, jadi hampir pasti belum pernah dilihat. Hasil ujinya pun lebih jujur mengukur kemampuan model menerjemahkan teks baru. Ini juga sama dengan pemakaian nyatanya nanti: model dipakai untuk menerjemahkan abstrak baru, bukan abstrak lama.

**Beberapa catatan:**
- **Ini bukan aturan wajib**, tapi praktik yang baik dan alasannya mudah dijelaskan kalau dosen bertanya.
- **Jumlah datanya cukup.** Dari uji coba, masih ada sekitar 400 abstrak dwibahasa terbitan 2025–2026 (terutama dari JTIIK, JuTISI, KOMPUTA, dan JIKA). Itu cukup untuk sekitar 500 pasang kalimat uji.
- **Tidak berlaku untuk LLM baru.** Kalau nanti kalian menambah pembanding seperti ChatGPT atau Gemini versi terbaru, model itu mungkin sudah melihat data 2025. Jadi untuk LLM, cara ini tidak sepenuhnya menjamin, dan sebaiknya disebut sebagai keterbatasan di laporan.

Kalimat singkat untuk presentasi: "Data uji diambil dari terbitan terbaru supaya model belum pernah melihatnya saat pretraining, jadi perbandingannya adil."

---

## Pengguna · 09 Nov 2026 15:03

ada opsi model lain ga selain 2 itu? kalo yang MarianMT kan itu untuk english indo, kalo yang NLLB itu banyak bahasa kan?

---

## Claude · 09 Nov 2026 15:03

Ada beberapa. Tapi satu koreksi kecil dulu: MarianMT yang kita pakai, `Helsinki-NLP/opus-mt-id-en`, khusus untuk arah **Indonesia → Inggris**. Arah sebaliknya model lain lagi, yaitu `opus-mt-en-id`. Setiap model MarianMT hanya untuk satu arah dan satu pasangan bahasa. NLLB-200 memang satu model untuk 200 bahasa.

#### Opsi lain yang bisa di-fine-tune

| Model | Ukuran | Catatan |
|---|---|---|
| `facebook/m2m100_418M` | 418 jt | Multibahasa (100 bahasa) seperti NLLB tapi lebih kecil. Ringan di GPU gratis. |
| `facebook/mbart-large-50-many-to-many-mmt` | ±610 jt | Multibahasa (50 bahasa, termasuk Indonesia). Ukurannya mirip NLLB-600M. |
| `indobenchmark/indobart-v2` | ±130 jt | Dilatih khusus untuk bahasa Indonesia (dari benchmark IndoNLG). Menarik karena "lokal", tapi dokumentasinya lebih sedikit. |
| NLLB-200 versi besar (1.3B, 3.3B) | 1,3–3,3 M | Kualitasnya biasanya lebih bagus, tapi berat untuk T4. Perlu LoRA dan waktu lebih lama. |
| LLM (Qwen, Llama, Sailor/SEA-LION, Komodo-7B) | 7 M ke atas | Bisa menerjemahkan tanpa dilatih. Fine-tuning-nya berat untuk project 2 minggu. Lebih cocok sebagai pembanding opsional. |

#### Pembanding yang menurutku paling berguna: Google Translate

Ini bukan model yang di-fine-tune, tapi **pembanding**. Hook dan problem di slide kalian justru tentang Google Translate. Jadi kalau evaluasinya bisa bilang "model kami vs Google Translate pada kalimat uji yang sama", ceritanya nyambung dari awal sampai akhir. DeepL juga bisa, karena sudah mendukung bahasa Indonesia. Google Cloud Translation dan DeepL API sama-sama punya kuota gratis bulanan. Jumlahnya cek dulu di situs mereka, tapi 500 kalimat uji biasanya masih jauh di bawah kuota itu.

#### Saranku
- **Tetap pakai MarianMT dan NLLB-200-600M sebagai model utama.** Keduanya muat di GPU gratis dan realistis untuk 2 minggu. Isinya juga saling melengkapi: satu model khusus ID→EN yang ringan, satu model multibahasa yang lebih besar.
- **Tambahkan Google Translate sebagai pembanding tanpa training.** Usahanya kecil, tapi dampaknya besar ke cerita project.
- **Model ketiga (M2M-100 atau mBART-50) cukup opsional**, hanya kalau waktunya tersisa setelah dua model utama selesai.

Kalau Google Translate jadi ditambahkan, slide Metodologi dan rumusan masalah nomor 2 di deck v2 perlu sedikit penyesuaian. Mau kuubah sekalian?

---

## Pengguna · 09 Nov 2026 15:06

nah kan kemarin ada penelitian dari UGM buat ngeliat hasil google translate sama deepL apa chatgpt lupa, nah itu hasilnya gimana

---

## Claude · 09 Nov 2026 15:06

Itu penelitian Nugraheni (UGM, 2024) yang ada di tabel penelitian terkait. Hasil detailnya tidak ada di proposal, jadi aku cari dulu ringkasannya.

Halaman itu ternyata langsung berupa file PDF (1,4 MB). Aku ekstrak teksnya untuk dibaca.

File itu ternyata cuma halaman sampul dan pengesahan, belum ada abstraknya. Aku cari halaman detail tesisnya.

Penelitiannya: **Yulia Milka Nugraheni (Magister Linguistik UGM, 2024)**, "Analisis Kesalahan dan Evaluasi Mesin Penerjemah ChatGPT dan DeepL pada Terjemahan Abstrak dari Bahasa Inggris ke dalam Bahasa Indonesia". Satu klarifikasi dulu: yang dibandingkan **ChatGPT dan DeepL, bukan Google Translate**. Penelitian tentang Google Translate yang ada di slide kalian adalah Herdawan (2020), sumber angka 144 kesalahan.

#### Hasilnya

**Yang sudah kupastikan dari halaman repositori UGM:**
- **Metode:** analisis kesalahan pakai teori Koponen (2010), dinilai oleh lima evaluator. Kesepakatan antarpenilai dihitung dengan *percent agreement*. Skor BLEU dipakai sebagai pembanding otomatis.
- **Temuan:** DeepL menghasilkan **lebih sedikit kesalahan** dibanding ChatGPT, dan **skor BLEU-nya juga lebih tinggi**.

**Yang belum bisa kupastikan:** ringkasan hasil pencarian menyebut versi jurnalnya ("DeepL vs. ChatGPT: Machine Translation Evaluation", *Prologue*, Vol. 10 No. 2, 2024) mencatat **25 kesalahan untuk DeepL dan 26 untuk ChatGPT**, dengan BLEU **0,9447 vs 0,9212**. Halaman jurnal dan PDF-nya menolak diakses (HTTP 403), jadi aku tidak bisa mengecek angka ini langsung. PDF yang terunduh dari repositori UGM juga cuma berisi halaman sampul dan pengesahan. Jangan masukkan angka ini ke slide sebelum dicek sendiri di artikelnya. Skor BLEU 0,94 juga sangat tinggi untuk ukuran BLEU, jadi kemungkinan datanya kecil atau cara hitungnya berbeda. Itu perlu dilihat di paper aslinya.

#### Artinya untuk project kalian
- **Arahnya terbalik.** Penelitian itu Inggris → Indonesia, project kalian Indonesia → Inggris.
- **Tidak membangun model.** Nugraheni hanya mengevaluasi alat yang sudah ada. Kalian melatih model sendiri. Ini memperkuat kebaruan yang ada di tabel penelitian terkait.
- **Selisih DeepL dan ChatGPT ternyata tipis.** Kalau angka 25 vs 26 benar, keduanya sama-sama masih membuat kesalahan pada abstrak. Ini mendukung argumen bahwa mesin penerjemah umum belum cukup untuk teks ilmiah.
- **Metode evaluasinya mirip rencana kalian.** Beberapa penilai manusia ditambah ukuran kesepakatan antarpenilai, dan rencana kalian memakai Cohen's Kappa. Penelitian ini bisa dikutip sebagai contoh bahwa cara evaluasi seperti itu sudah dipakai.
- **DeepL layak jadi pembanding.** Kalau kalian menambah pembanding tanpa training, DeepL bisa dipakai selain Google Translate.

Sumber:
- [Halaman tesis di repositori ETD UGM](https://etd.repository.ugm.ac.id/penelitian/detail/241712)
- [File PDF repositori UGM (halaman awal tesis)](https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1388128)
- [Artikel jurnal Prologue: DeepL vs. ChatGPT](https://prologue.sastra.uniba-bpn.ac.id/index.php/jurnal_prologue/article/view/174) (tidak bisa kuakses)

<details><summary>Alat yang dipakai (7)</summary>

- `ToolSearch`: select:WebSearch,WebFetch
- `WebFetch`: https://etd.repository.ugm.ac.id/home/detail_pencarian_downloadfiles/1388128
- `Bash`: Extract text from the downloaded UGM thesis PDF
- `WebSearch`: Nugraheni 2024 "Analisis Kesalahan dan Evaluasi Mesin Penerjemah ChatGPT dan DeepL" abstrak UGM
- `WebFetch`: https://etd.repository.ugm.ac.id/penelitian/detail/241712
- `WebFetch`: https://prologue.sastra.uniba-bpn.ac.id/index.php/jurnal_prologue/article/view/174
- `WebFetch`: https://prologue.sastra.uniba-bpn.ac.id/index.php/jurnal_prologue/article/download/174/134

</details>

---

## Pengguna · 09 Nov 2026 15:10

oiya kan kalo kita ambil dari abstrak itu, pasti ada yang salah. nah pengecekannya gimana bahwa dataset train itu valid apa ngga.

---

## Claude · 09 Nov 2026 15:11

Betul, data latih pasti tidak 100% bersih, dan itu wajar. Kuncinya: data latih tidak dicek satu per satu, tapi **disaring otomatis lalu diaudit lewat sampel**. Yang dicek total satu per satu cuma data uji.

#### 1. Saringan otomatis (untuk semua pasangan)

Setiap pasangan kalimat diberi skor, dan yang mencurigakan dibuang. Kolom-kolomnya sudah ada di CSV kalian:

| Cek | Yang ditangkap | Kolom di CSV |
|---|---|---|
| Deteksi bahasa (fastText) | Sisi "Inggris" ternyata bahasa Indonesia (±20% kasus di RESTI) | (dicek saat cleaning) |
| Kemiripan makna LaBSE | Kalimat yang tidak saling menerjemahkan, misalnya salah pasang atau kalimat ucapan terima kasih | `labse_score` |
| Rasio panjang | Satu sisi jauh lebih panjang, tanda ada bagian yang hilang atau tambahan | `len_ratio` |
| Kecocokan angka | Angka di kalimat Indonesia tidak muncul di kalimat Inggris | `angka_cocok` |
| Duplikat, teks terlalu pendek, karakter rusak | Sampah teknis (misalnya "Na�ve") | (dicek saat cleaning) |

Ambang batasnya, misalnya LaBSE minimal sekitar 0,7–0,8 atau rasio panjang 0,5–2, **jangan ditebak**. Tentukan dari langkah 2.

#### 2. Audit sampel acak (manual, tapi sedikit)

Ambil secara acak sekitar 100 pasang dari data latih yang lolos saringan. Tim memberi label tiap pasangan:
- **Baik**: terjemahan benar.
- **Salah kecil**: grammar atau typo, maknanya masih benar.
- **Salah fatal**: salah pasang atau salah makna.

Hasilnya jadi angka yang bisa dilaporkan, misalnya "dari 100 sampel, 85 baik, 10 salah kecil, 5 salah fatal". Artinya diperkirakan sekitar 5% data latih masih bermasalah berat. Kalau angkanya terlalu tinggi, perketat ambang LaBSE lalu audit lagi. Proposal kalian juga sudah menyebut "cek sampel 50 pasang secara manual" untuk alignment, jadi langkah ini sejalan.

#### 3. Yang perlu diterima apa adanya
- **Saringan otomatis jago menangkap salah pasang, tapi lemah menangkap salah istilah halus.** Contohnya "fire extinguisher": maknanya masih mirip, jadi skor LaBSE-nya kemungkinan tetap tinggi dan lolos. Kesalahan seperti ini akan tetap ada di data latih.
- **Itu tidak apa-apa.** Model belajar dari ribuan pasangan. Kalau mayoritas benar, sedikit noise tidak merusak hasil secara signifikan. Data uji lah yang wajib bersih, karena itu kunci jawaban penilaian.
- **Validitas data latih juga terbukti di hasil akhir.** Kalau model sesudah fine-tuning lebih baik dari sebelumnya, berarti datanya cukup layak untuk dipakai belajar.
- **Tulis sebagai keterbatasan di laporan:** "referensi dari penulis bisa mengandung kesalahan; dimitigasi dengan filter otomatis, audit sampel, dan koreksi manual data uji."

Jawaban singkat kalau dosen bertanya: "Data latih tidak kami cek satu per satu karena jumlahnya ribuan. Kami saring otomatis dengan deteksi bahasa, kemiripan LaBSE, rasio panjang, dan kecocokan angka, lalu kami audit sampel acak untuk mengukur berapa persen yang masih salah. Yang kami cek total hanya data uji."

---

## Pengguna · 09 Nov 2026 15:13

slide ini tuh teksnya darimana?

_[1 gambar dilampirkan]_

---

## Claude · 09 Nov 2026 15:13

Teksnya dari baris `DOC_08_S02` di CSV. Aku cek juga ke artikel aslinya supaya pasti.

Teks di slide itu diambil dari **baris `DOC_08_S02` di [korpus_paralel_abstrak_id_en.csv](UAS/korpus_paralel_abstrak_id_en.csv)**. Kolom `src_text` jadi kotak Indonesia, dan kolom `tgt_text` jadi kotak Inggris. Teksnya dipotong dengan "…" supaya muat di slide.

Data baris itu:
- **Jurnal:** JuTISI (Universitas Kristen Maranatha), terbit 2025
- **Artikel asli:** https://journal.maranatha.edu/index.php/jutisi/article/view/8514
- **Split:** test (data uji)
- **Catatan cek di CSV:** "Salah istilah: 'pemadam kebakaran' (orang) diterjemahkan 'fire extinguisher' (alat); spasi hilang 'toprovide'"

**Aku belum bisa memastikan teksnya sama persis dengan artikel aslinya.** Halaman artikel dan endpoint OAI JuTISI sekarang diblokir Cloudflare untuk akses skrip ("Attention Required"). Sebelum presentasi, buka link di atas lewat browser dan cocokkan abstraknya. Kalau dosen bertanya "ini dari mana?", kalian bisa langsung tunjukkan artikelnya.

Ada satu temuan penting dari pengecekan ini: di proposal, JuTISI tercatat sebagai endpoint yang bisa diakses skrip, tapi hari ini endpoint itu memblokir akses otomatis. Ini bisa mengganggu harvesting nanti, padahal JuTISI termasuk sumber data uji 2025–2026. Ada dua kemungkinan: blokirnya hanya sementara, atau JuTISI harus dipindah ke daftar jurnal yang menolak akses skrip. Perlu dites ulang saat mulai harvesting.

Dua catatan kecil soal desain slide versimu:
- **Warnanya terbalik.** "firefighter" (yang benar) diberi merah, sedangkan "fire extinguisher" (yang salah) diberi hijau. Biasanya merah berarti salah dan hijau berarti benar, jadi sebaiknya ditukar.
- **Teks rata kiri-kanan (justify) di kotak Indonesia** bikin jarak antar kata jadi renggang, misalnya "Pentingnya      memahami      tugas". Lebih rapi kalau diubah ke rata kiri.

<details><summary>Alat yang dipakai (4)</summary>

- `Bash`: Look up source metadata for the slide example
- `WebFetch`: https://journal.maranatha.edu/index.php/jutisi/article/view/8514
- `Bash`: Fetch the article metadata from the journal OAI endpoint
- `Bash`: Show the raw OAI response

</details>

---

## Pengguna · 09 Nov 2026 15:25

aku ditanyain dosenku, trus kenapa ga pake google translate aja?

---

## Claude · 09 Nov 2026 15:26

Pertanyaan ini wajar, dan jawaban terbaiknya justru: **"Google Translate akan kami jadikan pembanding."** Berikut argumen yang bisa dipakai, dari yang paling kuat.

#### 1. Google Translate itulah masalah yang mau diperbaiki
Google Translate dilatih untuk teks umum: berita, web, percakapan. Untuk teks ilmiah, hasilnya terbukti masih banyak salah, misalnya 144 kesalahan pada 15 abstrak (Herdawan, 2020). Project kalian menguji apakah model yang dilatih khusus dengan abstrak ilmiah bisa lebih tepat di istilah teknis dan gaya akademik.

#### 2. Jawaban jujurnya: belum tentu menang, makanya diukur
Google Translate adalah sistem raksasa, jadi jangan klaim pasti lebih bagus. Bilang saja kalian akan membandingkan hasil model dengan Google Translate pada kalimat uji yang sama.
- **Kalau model kalian lebih baik di abstrak ilmiah**, itu bukti bahwa pelatihan khusus domain berguna.
- **Kalau Google Translate tetap lebih baik**, kalian tetap dapat temuan: seberapa jauh selisihnya dan di jenis kesalahan apa. Rumusan masalah nomor 3 (pola kesalahan) menjawab bagian ini.

#### 3. Kelebihan yang tidak dimiliki Google Translate
- **Privasi naskah.** Naskah yang belum terbit tidak perlu dikirim ke server pihak luar. Model bisa dijalankan sendiri oleh kampus atau pengelola jurnal.
- **Bisa disesuaikan.** Model terbuka bisa dilatih ulang untuk bidang lain atau ditambah istilah khusus. Google Translate tidak bisa diatur seperti itu oleh pengguna biasa.
- **Gratis dan bisa direproduksi.** Hasil Google Translate bisa berubah sewaktu-waktu karena sistemnya diperbarui diam-diam. Model sendiri hasilnya tetap sama, jadi penelitiannya bisa diulang.

#### 4. Kontribusinya bukan cuma model
Korpus paralel abstrak ilmiah Indonesia–Inggris yang kalian bangun belum ada versi terbukanya. Korpus ini tetap berguna untuk penelitian lain, apa pun hasil perbandingannya dengan Google Translate.

#### Versi singkat untuk menjawab dosen
"Google Translate justru masalah yang mau kami uji, Pak/Bu. Dia dilatih untuk teks umum, dan untuk abstrak ilmiah masih banyak salah istilah. Kami melatih model khusus dengan abstrak jurnal, lalu membandingkannya langsung dengan Google Translate pada kalimat uji yang sama. Selain itu, model kami terbuka, bisa dipakai tanpa mengirim naskah ke pihak luar, dan korpusnya bisa dipakai penelitian lain."

Supaya jawaban ini konsisten dengan isi presentasi, Google Translate sebaiknya ditambahkan sebagai pembanding di slide Metodologi, dan rumusan masalah nomor 2 disesuaikan sedikit. Mau kuubah deck v2-nya sekarang?

---

## Pengguna · 09 Nov 2026 15:27

nah tapi, barusan aku coba google translate sekarang tuh udah bagus hasilnya. jadi ngga se jelek yang ada di jurnal itu.

---

## Claude · 09 Nov 2026 15:27

Temuan ini penting, dan kamu benar. Studi Herdawan itu dari **2020**. Sejak itu Google Translate sudah banyak berkembang, jadi angka 144 kesalahan tidak bisa dipakai untuk menggambarkan Google Translate hari ini. Kalau tetap dipakai sebagai argumen utama, dosen bisa membantah dengan mencobanya langsung seperti yang kamu lakukan.

Project-nya tetap layak, tapi **sudut pandang problem-nya perlu digeser**.

#### 1. Problem: abstrak yang sudah terbit masih salah, bukan "Google Translate jelek"
Bukti terkuat kalian justru data sendiri, dan datanya baru. Dari 10 kalimat uji di CSV (JTIIK dan JuTISI 2025), hanya **3 yang sudah benar**. **7 lainnya perlu dikoreksi**:
- 3 salah makna atau istilah ("fire extinguisher", "technological information", "do not exist in")
- 4 salah kecil (spasi hilang, grammar minor)

Siapa penyebabnya, apakah penulis atau alat yang dipakai, kita tidak tahu. Tapi faktanya abstrak Inggris di jurnal 2025 masih bermasalah. Ini lebih sulit dibantah daripada studi 2020.

Catatan: sampelnya baru 10 kalimat, jadi sebut sebagai **temuan awal**, bukan kesimpulan.

#### 2. Usulan: model terbuka yang bisa menyaingi Google Translate
Pertanyaannya jadi lebih realistis dan tetap menarik: **apakah model kecil yang terbuka, setelah dilatih dengan abstrak ilmiah, bisa mendekati atau menyamai kualitas Google Translate?** Kalau bisa, kalian punya alternatif yang:
- gratis dan bisa dijalankan sendiri oleh kampus atau pengelola jurnal,
- tidak perlu mengirim naskah yang belum terbit ke pihak luar,
- hasilnya stabil dan bisa direproduksi,
- bisa dilatih ulang untuk bidang lain.

Google Translate tetap masuk sebagai **pembanding**, bukan sebagai pihak yang dianggap jelek.

#### 3. Ukur sendiri, jangan pakai klaim lama
Cara paling cepat: masukkan 10 kalimat uji dari CSV ke Google Translate secara manual, lalu bandingkan dengan kunci jawaban yang sudah dikoreksi. Kalau kamu tempel hasilnya ke sini, aku bantu nilai mana yang benar, salah istilah, atau salah grammar. Hasil ini bisa jadi bahan presentasi: "kami sudah mencoba Google Translate pada data uji kami, hasilnya …". Apa pun hasilnya, itu argumen yang jujur dan baru.

Aku tidak menjalankan Google Translate lewat skrip, karena itu butuh API resmi dengan kunci akun. Untuk 10 kalimat, cara manual sudah cukup.

#### Yang perlu diubah di deck v2
- **Hook:** "Pernah coba translate pakai Google Translate?" bisa jadi bumerang kalau audiens merasa hasilnya sudah bagus. Ganti dengan pertanyaan yang tidak bergantung pada Google Translate, misalnya "Yakin abstrak bahasa Inggris di jurnal sudah benar?"
- **Urgensi:** angka 144 kesalahan (2020) diganti atau dilengkapi dengan temuan data kalian sendiri (7 dari 10 kalimat uji perlu koreksi). Poin "penulis mengandalkan Google Translate" diganti jadi "belum ada penerjemah terbuka khusus abstrak ilmiah".
- **Rumusan masalah no. 2:** jadi "Seberapa dekat kualitas model kami dengan Google Translate, dan seberapa besar peningkatannya dibanding sebelum dilatih?"
- **Metodologi:** Google Translate ditambahkan sebagai pembanding di tahap evaluasi.

---

## Pengguna · 09 Nov 2026 15:30

oiya kita kemarin kan udah coba coba tuh, dapet berapa abstrak di jurnal? trus kira kira bakal jadi berapa data

---

## Claude · 09 Nov 2026 15:30

Angkanya dari bagian "Uji Coba Sumber Data" di proposal .md. Uji coba itu hanya membaca metadata dan menghitung berapa record yang punya abstrak dwibahasa. Abstraknya belum diambil semua.

#### Hasil uji coba: berapa abstrak

Dari 30 jurnal yang dites, **7 yang bisa dipakai**:

| Jurnal | Abstrak dwibahasa | Dari total record |
|---|---|---|
| JTIIK (UB) | ±1.280 | 1.456 |
| JURNAL RESTI | ±470 | 1.202 |
| JNTETI (UGM) | ≥330 | baru terbaca ±370 dari 790 |
| JuTISI (Maranatha) | ±170 | 538 |
| SISTEMASI | ±85 | 1.252 |
| JIKA (IPB) | ±80 | 167 |
| KOMPUTA (Unikom) | ±60 | 288 |
| **Total** | **±2.500** | bisa ±2.900 kalau JNTETI dibaca penuh |

Sekitar **400 abstrak** di antaranya terbit 2025–2026, dan itu calon sumber data uji. Angka ini dihitung dengan heuristik sederhana lalu dibulatkan, jadi masih perkiraan.

#### Kira-kira jadi berapa pasang kalimat

Hitungan kasarnya:
1. **Kalimat per abstrak.** Proposal mengasumsikan ±6 kalimat per abstrak. Sampel CSV kalian ternyata 65 pasang dari 9 abstrak, rata-rata **±7 kalimat**. Jadi asumsi itu masuk akal.
2. **Sebelum disaring:** 2.500 × 6–7 ≈ **15.000–18.000 pasang kalimat**.
3. **Setelah disaring** (LaBSE, rasio panjang, angka, duplikat): pasti berkurang, tapi berapa banyak belum diketahui. Kalau misalnya 70–85% lolos, hasilnya sekitar **10.000–15.000 pasang**. Persentase lolos ini tebakanku, bukan hasil uji, dan baru bisa diketahui setelah alignment dijalankan.
4. **Pembagian:** sekitar 500 pasang untuk data uji (dari terbitan 2025–2026), sisanya dibagi train : validasi = 90 : 10.

Untuk fine-tuning MarianMT dan NLLB, beberapa ribu sampai belasan ribu pasang kalimat dari domain yang sama sudah cukup untuk melihat ada atau tidaknya peningkatan.

#### Yang bisa mengubah angka ini
- **JuTISI sekarang diblokir Cloudflare untuk akses skrip**, seperti yang kutemukan tadi. Kalau blokirnya permanen, total abstrak berkurang ±170, dan sumber data uji 2025–2026 juga berkurang.
- **RESTI** cuma punya abstrak dwibahasa terbitan 2018–2021, jadi tidak bisa jadi sumber data uji.
- **JNTETI** juga memuat artikel teknik elektro, jadi sebagian akan tersaring keluar kalau kalian tetap fokus ke informatika.

Kalau dosen bertanya saat presentasi: "Dari uji coba ke 30 jurnal, ada 7 yang memuat abstrak dua bahasa, sekitar 2.500 abstrak. Perkiraan kasarnya belasan ribu pasang kalimat sebelum disaring. Angka pastinya baru diketahui setelah pengumpulan penuh."

---

## Pengguna · 09 Nov 2026 15:40

metric evaluasinya gimana?

---

## Claude · 09 Nov 2026 15:40

Evaluasinya ada dua lapis: **metrik otomatis** (dihitung komputer) dan **penilaian manual** (dinilai tim). Semuanya dihitung pada data uji, dengan `tgt_text_terkoreksi` sebagai kunci jawaban.

#### 1. Metrik otomatis

Semua metrik ini membandingkan terjemahan model dengan kunci jawaban, lalu memberi skor:

| Metrik | Cara kerja (sederhananya) | Rentang | Kelebihan / kelemahan |
|---|---|---|---|
| **BLEU** (sacreBLEU) | Menghitung berapa banyak potongan kata (1–4 kata berurutan) yang sama dengan kunci jawaban | 0–100 | Paling umum dan mudah dibandingkan dengan penelitian lain. Tapi kaku: sinonim yang benar tetap dianggap salah. |
| **chrF** | Sama seperti BLEU, tapi per potongan huruf, bukan per kata | 0–100 | Lebih toleran pada perbedaan imbuhan atau bentuk kata, misalnya "classify" vs "classification". |
| **COMET** (`Unbabel/wmt22-comet-da`) | Model neural yang menilai kesamaan *makna* antara kalimat sumber, terjemahan, dan kunci jawaban | kira-kira 0–1 | Paling mendekati penilaian manusia. Tapi butuh GPU dan skornya lebih sulit dijelaskan. |

Contoh kenapa perlu lebih dari satu metrik: kalau model menulis "Firefighters are responsible for…" dan kunci jawabannya "Firefighters have the responsibility for…", BLEU akan rendah karena kata-katanya beda. COMET tetap tinggi karena maknanya sama.

**Cara membaca skornya:**
- Fokus ke **selisih antar sistem pada data uji yang sama**, bukan angka mutlaknya. BLEU 30-an sudah wajar untuk terjemahan yang cukup baik. Skor BLEU dari penelitian lain dengan data uji berbeda tidak bisa dibandingkan langsung.
- **Yang dibandingkan:** model sebelum dilatih, model sesudah dilatih, dan Google Translate kalau jadi ditambahkan. Semuanya diuji dengan kalimat uji yang sama.
- **Opsional:** sacreBLEU punya uji signifikansi *paired bootstrap* untuk memastikan selisih skor bukan kebetulan.

**Tools:** library `sacrebleu` untuk BLEU dan chrF, `unbabel-comet` untuk COMET. Keduanya bisa jalan di Colab.

#### 2. Penilaian manual (error analysis)

Angka tidak menjelaskan *jenis* kesalahannya, jadi tim menilai sekitar **100 kalimat uji** secara manual dengan rubrik **MQM ringkas**:

| Kategori | Contoh |
|---|---|
| Terminologi | "pemadam kebakaran" jadi "fire extinguisher" |
| Omisi / adisi | Ada bagian kalimat yang hilang atau ditambah |
| Salah makna | "tidak ada hubungannya dengan" jadi "do not exist in" |
| Grammar | Artikel atau preposisi hilang |
| Register akademik | Terlalu santai, tidak terdengar ilmiah |

Setiap kesalahan diberi tingkat **minor** atau **mayor**. Hasilnya menjawab rumusan masalah nomor 3, misalnya "setelah fine-tuning, kesalahan terminologi turun dari X jadi Y".

**Supaya penilaiannya bisa dipercaya:** sekitar 50 kalimat dinilai oleh dua orang secara terpisah, lalu kesepakatannya diukur dengan **Cohen's Kappa**. Kappa mendekati 1 berarti penilaian kedua orang konsisten. Kappa mendekati 0 berarti rubriknya perlu diperjelas.

#### Hubungannya dengan rumusan masalah
- **RQ2 (lebih baik atau tidak):** dijawab dengan BLEU, chrF, dan COMET (sebelum vs sesudah, dan vs Google Translate).
- **RQ3 (pola kesalahan):** dijawab dengan error analysis MQM.

Jawaban singkat untuk presentasi: "Kami pakai tiga metrik otomatis: BLEU dan chrF untuk kecocokan kata dan huruf, COMET untuk kecocokan makna. Lalu kami cek manual 100 kalimat untuk melihat jenis kesalahannya, dengan dua penilai supaya objektif."

---

## Pengguna · 09 Nov 2026 15:42

ini kan contoh yang salah, bisa ga diganti sama data yang bener. coba kasih data yang bener nya. soalnya buat target text terkoreksi mau aku hapus. jadi cuma source dan target.

_[1 gambar dilampirkan]_

---

## Claude · 09 Nov 2026 15:43

Bisa. Ini contoh baris yang terjemahannya sudah benar, menurut kolom `catatan_cek` di CSV ("Sudah benar"). Saranku pakai yang ini, karena kalimatnya pendek, topiknya informatika, dan terbitannya terbaru:

| Kolom | Isi | Contoh |
|---|---|---|
| pair_id | ID pasangan kalimat | DOC_09_S04 |
| jurnal · tahun | Sumber artikel | JTIIK · 2026 |
| src_text | Kalimat bahasa Indonesia | Hasil simulasi menunjukkan peningkatan yang signifikan dalam deteksi ancaman … |
| tgt_text | Kalimat bahasa Inggris dari penulis | Simulation results show significant improvements in threat detection … |
| split | Data latih, validasi, atau uji | test |
| url | Tautan ke artikel asli | jtiik.ub.ac.id/… |

Kalimat lengkapnya, kalau mau ditampilkan tanpa dipotong:
- **ID:** Hasil simulasi menunjukkan peningkatan yang signifikan dalam deteksi ancaman, pencegahan akses tidak sah, dan ketahanan sistem secara keseluruhan
- **EN:** Simulation results show significant improvements in threat detection, unauthorized access prevention, and overall system resilience.
- **Artikel:** https://jtiik.ub.ac.id/index.php/jtiik/article/view/10585

**Alternatif kalau mau contoh dari data latih (split = train):** DOC_01_S01, JURNAL RESTI 2020, https://jurnal.iaii.or.id/index.php/RESTI/article/view/1279
- **ID:** Keselarasan strategis bisnis dan Teknologi Informasi (TI) merupakan elemen penting bagi suatu organisasi …
- **EN:** The strategic alignment of business and Information Technology (IT) is an important element for an organization …

Satu hal soal menghapus `tgt_text_terkoreksi`: kalau yang dihapus cuma barisnya di slide, tidak masalah, slide jadi lebih sederhana. Tapi **jangan hapus kolom itu dari CSV**, karena evaluasi data uji butuh kunci jawaban yang sudah dikoreksi. Kalau sampai ditanya dosen, kalian bisa jelaskan bahwa "khusus data uji, terjemahan penulis dicek dan dikoreksi tim". Slide sampel nyata (baris "salah makna, dikoreksi tim") dan speaker notes masih menyebut koreksi ini, jadi penjelasannya tetap nyambung.

<details><summary>Alat yang dipakai (1)</summary>

- `Bash`: Find correct example pairs in the CSV

</details>

---

## Pengguna · 09 Nov 2026 16:02

metric nya apa aja?

---

## Claude · 09 Nov 2026 16:02

Metriknya ada empat. Tiga otomatis, satu manual:

**Otomatis:**
1. **BLEU** (pakai sacreBLEU): menghitung kecocokan potongan kata dengan kunci jawaban. Skornya 0–100.
2. **chrF**: menghitung kecocokan potongan huruf, jadi lebih toleran pada beda imbuhan atau bentuk kata. Skornya 0–100.
3. **COMET** (`Unbabel/wmt22-comet-da`): menilai kesamaan makna dengan model neural. Skornya kira-kira 0–1.

**Manual:**
4. **Error analysis MQM** pada ±100 kalimat uji. Kesalahan dikelompokkan jadi terminologi, omisi/adisi, salah makna, grammar, dan register akademik, masing-masing minor atau mayor. Supaya objektif, ±50 kalimat dinilai dua orang dan kesepakatannya diukur dengan **Cohen's Kappa**.

Ketiga metrik otomatis menjawab rumusan masalah nomor 2 (lebih baik atau tidak). Error analysis menjawab nomor 3 (jenis kesalahan apa yang muncul).

---

## Pengguna · 09 Nov 2026 17:07

aku mau ganti pendekatan topik. nanti batnu aku

---

## Claude · 09 Nov 2026 17:07

Oke, siap bantu. Biar aku bisa bantu dengan tepat, ceritakan dulu:

1. **Pendekatan barunya mau ke arah mana?** Misalnya tetap penerjemahan abstrak tapi caranya beda (pakai LLM, arah Inggris→Indonesia, fokus ke deteksi kesalahan abstrak), atau topiknya benar-benar ganti.
2. **Kenapa mau ganti?** Misalnya karena masukan dosen, Google Translate ternyata sudah bagus, atau datanya susah diambil. Alasannya menentukan bagian mana yang perlu diubah.
3. **Ada batasan dari dosen?** Misalnya harus tetap memuat gambaran umum dan dataset, atau tenggatnya tetap.

Beberapa hal dari pekerjaan sejauh ini kemungkinan masih bisa dipakai:
- **Data abstrak jurnal SINTA dan cara pengambilannya lewat OAI-PMH**, termasuk hasil uji coba 30 jurnal. Ini berguna untuk hampir semua topik yang berhubungan dengan teks ilmiah.
- **Contoh kesalahan nyata di CSV**, seperti "fire extinguisher" dan "technological information".
- **Struktur deck v2** (problem, urgensi, rumusan masalah, usulan, metodologi, dataset), tinggal isinya disesuaikan.

Kalau sudah ada gambaran pendekatannya, kirim saja dan nanti kita susun bareng.

---

## Pengguna · 09 Nov 2026 18:26

Oke, jadi pendekatan yang dibilang sama dosenku tadi itu, kita disuruh pakai LLM. Nah, arahnya tuh diganti jadi Inggris ke Indonesia. Jadi ibaratnya kayak kita ngebuat model sendiri, terus nanti dibandingin sama model LLM yang closed source. Misal, kita ambil datanya tuh dari Scopus dulu. Jurnal yang berbahasa Inggris. Terus kita translate yang bagus. Nah, hasil translate-nya itu kita jadiin dataset. Nah, datasetnya itu kita pakai buat tuning LLM open source, tapi yang ringan-ringan aja soalnya tahulah ada batasan biaya komputasi gitu-gitu kan. Terus ada hal yang opsional. Jadi kan nanti bentuknya mesin translator gitu. Tapi kata dosenku, bisa juga ditambahin sama interpretasinya. Misal di abstrak suatu jurnal, nanti itu baru keluar interpretasi. Jadi misal angka ini itu fungsinya untuk apa, gitu. Tapi itu opsional. Jadi untuk sekarang, lebih fokus ke mesin translatornya dulu. Kamu udah paham belum kalau dari penjelasanku yang itu?

---

## Claude · 09 Nov 2026 18:26

Paham. Aku rangkum dulu supaya kita sepakat:

**Pemahamanku:**
1. **Arah terjemahan diganti jadi Inggris → Indonesia.**
2. **Data sumber:** abstrak berbahasa Inggris dari jurnal yang terindeks Scopus.
3. **Abstrak itu diterjemahkan ke bahasa Indonesia dengan kualitas bagus**, lalu pasangan Inggris–Indonesia itu jadi dataset.
4. **Dataset dipakai untuk fine-tuning LLM open source yang ringan**, karena komputasinya terbatas.
5. **Hasilnya dibandingkan dengan LLM closed source** seperti GPT, Gemini, atau Claude.
6. **Opsional, nanti:** fitur interpretasi abstrak, misalnya menjelaskan arti angka atau hasil di abstrak. Untuk sekarang fokus ke mesin translatornya dulu.

Konsepnya masuk akal. Tapi ada tiga hal yang perlu diputuskan dulu, karena menentukan apakah hasil penelitiannya valid.

**1. "Ditranslate yang bagus" itu oleh siapa?** Ini yang paling penting.
- **Kalau oleh LLM closed source** (misalnya GPT), dataset kalian jadi data sintetis. Model kecil kalian belajar meniru GPT. Masalahnya, kalau nanti dibandingkan dengan GPT juga, perbandingannya berputar-putar: murid dibandingkan dengan gurunya sendiri, dan kunci jawabannya juga buatan si guru. Hasilnya hampir pasti "GPT menang", dan itu tidak membuktikan apa-apa.
- **Solusi yang umum dipakai:** data latih boleh dibuat oleh LLM, tapi **data uji (sekitar 200–500 kalimat) harus dicek atau diterjemahkan manusia**. Sebaiknya juga dibandingkan dengan LLM closed source **yang berbeda** dari yang membuat data latih. Contoh: data latih dari GPT, pembandingnya GPT dan Gemini, kunci jawaban data uji dicek tim.

**2. Akses data Scopus.** Scopus sendiri bukan sumber teks bebas. Mengambil abstrak dalam jumlah banyak butuh API key Elsevier, biasanya lewat langganan kampus, dan ada aturan pemakaiannya. Alternatifnya:
- **Jurnal open access yang juga terindeks Scopus**, abstraknya diambil dari situs jurnalnya langsung atau lewat OAI-PMH, seperti cara kemarin.
- **Sumber terbuka** seperti arXiv atau OpenAlex.

Perlu dicek dulu apakah kampus kalian punya akses API Scopus.

**3. Model ringannya.** Beberapa yang realistis di-fine-tune dengan LoRA/QLoRA di Colab atau Kaggle gratis:
- Qwen2.5 (1.5B / 3B)
- Llama 3.2 (1B / 3B)
- Gemma 2 2B
- Sailor atau SEA-LION, yang dilatih khusus untuk bahasa Asia Tenggara termasuk Indonesia

Model 7B masih mungkin dengan QLoRA, tapi lebih lambat.

**Bonus:** data yang sudah dikumpulkan kemarin masih bisa dipakai. Abstrak Inggris di jurnal SINTA punya pasangan Indonesia yang ditulis manusia, jadi bisa jadi **data uji buatan manusia** untuk arah Inggris→Indonesia. Catatannya: teks Inggris di sana sendiri hasil terjemahan dari bahasa Indonesia, jadi ini perlu disebut sebagai keterbatasan.

Untuk langkah berikutnya, aku perlu tahu tiga hal:
- Terjemahan "yang bagus" untuk dataset rencananya dibuat pakai apa?
- Kampus kalian punya akses API Scopus atau tidak?
- Bidangnya masih informatika, atau dibuka ke bidang lain?

---

## Pengguna · 09 Nov 2026 18:28

Nah ya di translate yang bagus tuh aku juga bingung. Kayak misal kita translate-nya pakai Opus 5,5 gitu. Itu kan hasilnya bakal bagus kan, dan pasti GPT udah menang. Nah, perbandingan antara LLM yang udah dituning sama yang belum dituning itu gimana juga nggak tahu. Soalnya tadi dosenku juga ngasih kejelasan, dan pada saat aku presentasi itu aku nggak kepikiran soal pertanyaan itu. Jadi menurutmu gimana? Apakah dikasih pendekatan kayak dibandinginnya sama LLM itu sendiri, tapi yang belum tuning? Paham nggak?

---

## Claude · 09 Nov 2026 18:29

Paham. Menurutku iya: **pembanding utamanya memang LLM yang sama sebelum di-tuning.** LLM closed source tetap dipakai, tapi perannya beda. Dia bukan lawan yang harus dikalahkan, tapi patokan kualitas tertinggi.

#### Ubah cara pandangnya: ini *distillation*, bukan lomba

Pendekatan kalian sebenarnya punya nama: **knowledge distillation**. Model besar dan mahal (guru, misalnya Opus 5.5) membuatkan contoh terjemahan. Model kecil yang gratis (murid) belajar dari contoh itu.

Jadi wajar kalau Opus menang, dan itu bukan kegagalan. Pertanyaan penelitiannya: **seberapa dekat murid bisa menyamai guru setelah dilatih?**

#### Desain perbandingan yang kusarankan

| Sistem | Peran | Ekspektasi |
|---|---|---|
| LLM open source **sebelum** tuning (misal Qwen2.5-3B) | Baseline, batas bawah | Paling rendah |
| LLM open source **sesudah** tuning | Model kalian | Naik dari baseline |
| Opus 5.5 (guru) | Batas atas | Paling tinggi |
| GPT atau Gemini (opsional) | Pembanding closed source lain | Sebagai patokan tambahan |

Hasil utamanya bisa dihitung sebagai **seberapa besar celah yang tertutup**:

> (skor sesudah tuning − skor sebelum tuning) ÷ (skor Opus − skor sebelum tuning)

Contoh: sebelum tuning BLEU 20, sesudah 32, Opus 35. Artinya model kecil kalian menutup 80% selisih dengan Opus, padahal gratis, ringan, dan bisa dijalankan sendiri. Itu temuan yang bagus, walaupun Opus tetap menang.

#### Yang wajib dijaga: kunci jawaban data uji jangan buatan Opus

Kalau kunci jawaban data uji juga hasil Opus, Opus otomatis dapat nilai hampir sempurna karena dia dinilai dengan jawabannya sendiri. Murid yang meniru Opus juga ikut diuntungkan. Ada dua pilihan:

1. **Paling kuat: pakai terjemahan manusia sebagai kunci jawaban.** Abstrak jurnal SINTA dwibahasa yang sudah kalian kumpulkan bisa dipakai: sisi Inggris sebagai input, sisi Indonesia (asli tulisan penulis) sebagai kunci jawaban. Tidak ada sistem yang membuatnya, jadi adil untuk semua. Catatannya: teks Inggris di sana sendiri terjemahan dari bahasa Indonesia, dan ini perlu disebut sebagai keterbatasan.
2. **Alternatif:** hasil Opus untuk data uji disunting ulang oleh tim. Ini masih sedikit menguntungkan Opus, jadi juga perlu disebut sebagai keterbatasan.

Data latih boleh 100% buatan Opus. Yang harus "netral" hanya data uji.

#### Hal praktis
- **Ketentuan layanan.** Beberapa penyedia LLM membatasi pemakaian output mereka untuk melatih model lain, terutama model pesaing. Cek ketentuan penyedia yang kalian pakai, dan tanyakan ke dosen apakah perlu disebut di laporan.
- **Biaya.** Model kelas Opus mahal per token. Menerjemahkan ribuan abstrak bisa jadi biaya yang lumayan. Hitung dulu dengan sampel kecil. Kalau perlu, data latih bisa dibuat dengan model yang lebih murah dari keluarga yang sama.

#### Jawaban kalau dosen bertanya "kalau Opus pasti menang, terus apa gunanya?"
"Tujuan kami bukan mengalahkan Opus, Pak/Bu. Kami ingin melihat seberapa jauh model kecil yang gratis dan bisa dijalankan sendiri bisa mendekati kualitas Opus setelah dilatih dengan data abstrak ilmiah. Pembanding utamanya model yang sama sebelum dilatih. Opus kami pakai sebagai batas atas, dan data ujinya memakai terjemahan manusia supaya penilaiannya adil."

---

## Pengguna · 09 Nov 2026 18:29

Oke, terus buat akses yang Scopus itu, tadi itu sebenarnya dosenku nyuruhnya kayak ambil dokumennya gitu loh. Tapi menurutku kan agak ribet ya, misal satu-satu manual. Nah, aku tuh punya API key Elsevier. Itu kira-kira bisa dipakai apa enggak ya?

---

## Claude · 09 Nov 2026 18:30

Bisa, dan justru itu cara yang benar. Ambil satu-satu manual memang tidak perlu. API key Elsevier bisa dipakai untuk mengambil data Scopus secara otomatis lewat skrip. Tapi ada beberapa syarat yang menentukan apakah **abstraknya** ikut terambil.

#### Yang bisa dipakai dari API Elsevier
- **Scopus Search API:** mencari artikel berdasarkan kata kunci, bidang, tahun, atau bahasa, lalu dapat daftar artikel beserta DOI, judul, jurnal, dan tahunnya.
- **Scopus Abstract Retrieval API:** mengambil detail satu artikel berdasarkan DOI atau Scopus ID, **termasuk abstraknya**.
- **Library Python `pybliometrics`:** membungkus kedua API itu supaya lebih mudah dipakai, termasuk cache otomatis.

Alurnya: cari artikel (misalnya bidang informatika, bahasa Inggris, tahun tertentu) → dapat daftar DOI → ambil abstrak tiap DOI → simpan ke CSV.

#### Syarat yang perlu dicek
1. **Akses abstrak butuh hak akses institusi.** API key saja biasanya hanya memberi metadata dasar seperti judul, penulis, dan DOI. Supaya abstrak ikut keluar, request umumnya harus dikirim dari **jaringan kampus yang berlangganan Scopus** (atau lewat VPN kampus), atau memakai *institutional token* dari pustakawan kampus. Kalau dijalankan dari wifi rumah, kemungkinan abstraknya kosong.
2. **Ada kuota.** API Elsevier punya batas jumlah request per minggu dan per detik. Angka pastinya bisa dilihat di dashboard developer Elsevier. Untuk beberapa ribu abstrak biasanya masih cukup, tapi skripnya harus pakai jeda dan cache.
3. **Aturan pemakaian data.** Data dari Scopus boleh dipakai untuk penelitian non-komersial, tapi **umumnya tidak boleh disebarkan ulang**. Artinya, rencana luaran "korpus terbuka" perlu diubah. Kalian bisa membagikan daftar DOI dan skripnya, tapi bukan teks abstraknya. Cek ketentuan di akun developer kalian dan sebutkan di laporan.
4. **"Ambil dokumennya" maksudnya apa?** Untuk mesin translator abstrak, abstraknya saja sudah cukup. Kalau dosen maksudnya teks lengkap (full text), itu API lain (ScienceDirect, hanya untuk jurnal terbitan Elsevier) dan aksesnya lebih ketat. Sebaiknya dikonfirmasi ke dosen.

#### Cara cepat mengecek apakah key kamu bisa ambil abstrak
Aku bisa buatkan skrip tes kecil yang mengambil abstrak dari 1–2 DOI, lalu menampilkan apakah abstraknya terisi atau kosong.
- **Jangan tempel API key di chat.** Simpan sebagai environment variable `ELSEVIER_API_KEY`, nanti skripnya membaca dari situ.
- **Jalankan dari jaringan kampus atau VPN kampus** supaya hasilnya mencerminkan akses penuh.

Kalau tesnya berhasil, skrip yang sama tinggal diperluas untuk mengambil ribuan abstrak.

---

## Pengguna · 09 Nov 2026 18:30

Oke, kalau gitu buatin alurnya sekarang. Kayak kan itu aku udah berubah kan alurnya. Coba bikinin. Soalnya kayak aku nggak tahu harus apa yang bagusnya kayak gimana. Yang penting bikinin dulu deh alurnya. Biar nanti lebih enak lagi revisi-revisiannya. Soalnya abis ini mau aku tinggal dulu. Aku mau ngerjain tugas yang lain dulu. Jadi ini kayak ku pending sampai besok atau 2 hari lagi.

---

## Claude · 09 Nov 2026 18:31

Diagramnya sudah jadi. Sekarang aku simpan perubahan arah project ini ke memori, supaya waktu kamu lanjut besok atau lusa konteksnya tidak hilang.

Alurnya sudah jadi dan kusimpan di [Alur Project v2 - LLM Inggris ke Indonesia.md](UAS/Alur%20Project%20v2%20-%20LLM%20Inggris%20ke%20Indonesia.md), jadi besok atau lusa tinggal dibuka dan direvisi.

**Isi dokumennya:**
- **Ringkasan pendekatan:** model distillation. LLM closed source jadi guru yang membuatkan data latih, LLM open source ringan jadi murid. Tujuannya mengukur seberapa dekat murid bisa menyamai guru, bukan mengalahkannya.
- **Draf 3 rumusan masalah:** peningkatan setelah tuning, seberapa dekat dengan LLM closed source, dan pola kesalahan.
- **7 tahap kerja:**
  1. Ambil abstrak dari Scopus API.
  2. Cleaning.
  3. Terjemahan oleh LLM guru, lalu QC.
  4. Data uji netral dari abstrak SINTA dwibahasa.
  5. Fine-tuning QLoRA.
  6. Evaluasi.
  7. Opsional: interpretasi abstrak.
- **Tabel pembanding:** model sebelum tuning, sesudah tuning, LLM guru, dan opsional GPT/Gemini atau Google Translate. Ada juga rumus "celah yang tertutup".
- **Hal yang perlu dicek di tiap tahap:** akses abstrak Scopus, kuota API, aturan pemakaian data, biaya, dan ketentuan layanan LLM.
- **Bagian lama yang masih bisa dipakai:** harvesting SINTA, rubrik MQM, metrik evaluasi, dan struktur deck.

**Kalau lanjut nanti, mulai dari "Daftar keputusan sebelum mulai" di bagian paling bawah dokumen.** Ada 7 hal yang perlu diputuskan atau ditanyakan ke dosen. Dua yang paling mendesak:
- **Tes apakah API key Elsevier bisa mengambil abstrak dari jaringan kampus.** Ini menentukan apakah sumber data Scopus bisa dipakai.
- **Konfirmasi ke dosen maksud "ambil dokumennya":** abstrak saja atau teks lengkap.

Konteks perubahan arah project ini sudah kusimpan di memori, jadi di sesi berikutnya aku tetap tahu alurnya sudah berubah. Semangat ngerjain tugas yang lain dulu!

<details><summary>Alat yang dipakai (4)</summary>

- `Write`: D:/Tugas Kuliah/Tugas Kuliah Sem 5/NLP/UAS/Alur Project v2 - LLM Inggris ke Indonesia.md
- `show_widget`: alur_project_v2_llm_en_id
- `Write`: C:/Users/iws/.claude/projects/D--Tugas-Kuliah-Tugas-Kuliah-Sem-5-NLP/memory/uas-nlp-llm-en-id-pivot.md
- `Bash`: Add memory pointer to the index

</details>

---

## Pengguna · 15 Nov 2026 19:44

yo, aku baru kelar lomba lomba, jadi bisa lanjut kerja sekarang. yang kamu butuhin apa aja? cek juga di environment laptop ini aku udah pernah pasang elsevier api key apa belom yak, lupa

---

## Claude · 15 Nov 2026 19:44

Ada file config pybliometrics. Aku cek isinya tanpa menampilkan key-nya.

Selamat sudah kelar lombanya!

#### Cek API key Elsevier: sudah terpasang
Kamu pernah memasangnya, tapi bukan sebagai environment variable. Key-nya ada di **file config pybliometrics** `C:\Users\iws\.config\pybliometrics.cfg`, dibuat 4 Mei 2026.
- **API key:** ada, panjangnya 32 karakter (format standar key Elsevier). Nilainya tidak kutampilkan.
- **Institutional token:** tidak ada. Jadi akses abstrak bergantung pada jaringan yang dipakai saat request (jaringan kampus atau VPN kampus).
- **Library `pybliometrics` 4.4.1:** sudah terinstal, dan otomatis membaca key dari file config itu.
- **Riwayat pemakaian:** cache pybliometrics masih kosong, jadi key ini sepertinya belum pernah dipakai untuk mengambil data. Belum diketahui apakah abstraknya bisa keluar.

Tes paling cepat: ambil 1–2 artikel lewat API, lalu lihat apakah abstraknya terisi atau kosong. Kalau kamu sekarang di rumah dan hasilnya kosong, itu belum tentu gagal. Coba lagi dari jaringan kampus.

#### Yang kubutuhkan untuk lanjut
Diurutkan dari yang paling menentukan:

1. **Hasil tes akses abstrak Scopus.** Ini menentukan apakah sumber data utama bisa dipakai.
2. **Jawaban dosen soal "ambil dokumennya":** abstrak saja atau teks lengkap?
3. **Bidang jurnal:** tetap informatika atau dibuka ke bidang lain? Ini menentukan query pencarian Scopus.
4. **LLM guru dan anggarannya.** Untuk menerjemahkan ribuan abstrak lewat API, kalian butuh API key penyedia LLM (misalnya Anthropic) dengan saldo. Kalau ada anggaran, berapa kira-kira? Nanti kuhitung biaya per abstrak dari sampel kecil.
5. **GPU untuk fine-tuning:** sudah punya akun Colab atau Kaggle? Kaggle memberi kuota GPU gratis mingguan.
6. **Data uji:** setuju pakai abstrak SINTA dwibahasa (terjemahan manusia) sebagai kunci jawaban?
7. **Model murid:** mau kupilihkan 1–2 kandidat, atau ada preferensi dari dosen?
8. **Tenggat dan pembagian kerja kelompok:** kapan UAS dikumpulkan, dan berapa orang anggotanya?

Poin 1 bisa kita kerjakan sekarang juga. Poin 2–8 cukup kamu jawab sebisanya, sisanya kupakai default dari dokumen [Alur Project v2](UAS/Alur%20Project%20v2%20-%20LLM%20Inggris%20ke%20Indonesia.md).

<details><summary>Alat yang dipakai (3)</summary>

- `PowerShell`: Look for Elsevier key env vars and config files without printing values
- `Bash`: Inspect pybliometrics config with key values masked
- `Bash`: Check cached Scopus results for past abstract access

</details>

---

## Pengguna · 15 Nov 2026 19:49

tes aja ambil 1-5 gitu.

---

## Claude · 15 Nov 2026 19:49

Kabar baik: **API key-mu bisa mengambil abstrak Scopus, bahkan dari jaringan yang kamu pakai sekarang.** Tesnya berhasil untuk 5 dari 5 artikel.

**Hasil tes** (skrip: [tes_akses_scopus.py](UAS/scripts/tes_akses_scopus.py)):
- **Search API:** HTTP 200. Query uji "machine learning", bidang ilmu komputer, bahasa Inggris, artikel jurnal, terbitan setelah 2023, menghasilkan **105.771 artikel**. Sumber datanya jauh lebih dari cukup.
- **Abstract Retrieval API:** kelima artikel mengembalikan abstrak lengkap. Contohnya dari *Future Generation Computer Systems*, *Computers and Operations Research*, dan *Journal of Computer Virology and Hacking Techniques*.
- **Kuota Search:** 20.000 request per minggu, dan belum terpakai. Kuota Abstract Retrieval terpisah dan belum kucek angkanya. Mengambil beberapa ribu abstrak tetap realistis, asal skripnya pakai jeda dan cache.

**Catatan dari hasil tes, untuk tahap cleaning nanti:**
- Ada karakter rusak di judul dan abstrak, misalnya tanda pisah di "production�distribution". Kemungkinan ini cuma masalah tampilan encoding di terminal Windows. Saat menyimpan ke file harus dipastikan pakai UTF-8, lalu dicek ulang.
- Ada teks asli yang memang kotor, misalnya spasi nyasar di "specialize i n". Ini bagian dari pembersihan biasa.
- Beberapa tanggal terbit tercatat 2027, karena artikel itu sudah online tapi masuk edisi jurnal yang akan datang. Kalau nanti memfilter berdasarkan tahun, perlu diperhatikan.

**Artinya untuk alur project:** tahap 1 (pengumpulan abstrak dari Scopus) sudah terbukti bisa jalan. Hambatan terbesar sekarang tinggal keputusan desain:
- **Bidang jurnal:** tetap informatika atau dibuka. Ini menentukan query pencarian.
- **Jumlah abstrak yang mau diambil.**
- **LLM guru dan anggarannya** untuk menerjemahkan abstrak.

Kalau dua hal pertama sudah kamu putuskan, aku bisa langsung bikin skrip pengambilan data skala besar. Skripnya akan punya jeda antar-request, cache, bisa dilanjutkan kalau terputus, dan menyimpan hasilnya ke CSV UTF-8.

<details><summary>Alat yang dipakai (2)</summary>

- `Write`: D:/Tugas Kuliah/Tugas Kuliah Sem 5/NLP/UAS/scripts/tes_akses_scopus.py
- `Bash`: Run Scopus access test on 5 articles

</details>

---

## Pengguna · 15 Nov 2026 20:15

oke kalo gitu, gimana lanjutan yang bisa kita lakuin

---

## Claude · 15 Nov 2026 20:16

Aksesnya sudah aman, jadi kita bisa mulai mengerjakan bagian data. Saranku: **jangan langsung skala penuh. Jalankan pilot kecil dulu dari ujung ke ujung**, misalnya 50–200 abstrak. Dengan pilot, kita bisa tahu biaya, waktu, dan masalah di tiap tahap sebelum mengeluarkan uang untuk ribuan abstrak.

#### Urutan kerja yang kusarankan

**Bisa langsung dikerjakan sekarang:**
1. **Skrip harvesting Scopus.** Mengambil abstrak bidang informatika dan menyimpannya ke CSV UTF-8, dengan jeda, cache, dan bisa dilanjutkan kalau terputus. Pilot 200 abstrak dulu.
2. **Menyiapkan data uji dari jurnal SINTA dwibahasa.** Arahnya sekarang dibalik: sisi Inggris jadi input, sisi Indonesia (tulisan asli penulis) jadi kunci jawaban. CSV lama baru punya 65 pasang, sedangkan target data uji ±300–500 pasang dari terbitan 2025–2026. Endpoint JuTISI perlu dites ulang karena kemarin diblokir Cloudflare.

**Setelah itu:**

3. **Pilot terjemahan oleh LLM guru (±20 abstrak).** Tujuannya menghitung biaya per abstrak dan mengecek kualitas prompt. Ini butuh API key penyedia LLM yang punya saldo.
4. **Baseline.** Jalankan model murid sebelum tuning (misalnya Qwen2.5-3B) pada data uji di Colab atau Kaggle untuk mendapat skor awal.
5. **Fine-tuning QLoRA**, lalu evaluasi dengan BLEU, chrF, COMET, dan perbandingan dengan LLM guru.

**Paralel, untuk presentasi atau laporan:** perbarui deck dan proposal ke pendekatan baru.

#### Default yang kusarankan, supaya tidak perlu menunggu keputusan

- **Bidang: tetap informatika.** Alasannya teknis: data uji dari jurnal SINTA kita bidangnya informatika. Kalau data latih dari bidang lain, model dilatih di satu domain tapi diuji di domain berbeda, dan hasilnya jadi tidak adil.
- **Unit terjemahan: per abstrak utuh**, karena LLM lebih bagus dengan konteks lengkap.
- **Target akhir data latih: ±2.000–3.000 abstrak.** Angka pastinya disesuaikan dengan biaya dari hasil pilot di langkah 3.

Kalau setuju, aku mulai dari langkah 1 (skrip harvesting Scopus, pilot 200 abstrak informatika), lalu lanjut ke langkah 2. Gas?

---

## Pengguna · 15 Nov 2026 20:24

coba lakuin riset dulu, ada ga orang yang selama ini pernah ngelakuin riset yang sama kaya kita. jika ada, coba cari berapa jumlah abstrak paper yang mereka pakai untuk tuning llm nya. soalnya butuh angka pasti berapa yang akan kita pakai.

---

## Claude · 15 Nov 2026 20:25

Ketemu beberapa yang dekat. Sekarang aku verifikasi angka pasti jumlah data di paper aslinya.

Paper Vieira (2024) sudah memberi angka tegas: minimal sekitar 5 ribu contoh. Sekarang aku cek paper ALMA, yang juga melatih LLM untuk terjemahan dengan data paralel sedikit.

Risetnya sudah selesai, dan hasilnya sudah kutambahkan ke [Alur Project v2](UAS/Alur%20Project%20v2%20-%20LLM%20Inggris%20ke%20Indonesia.md).

**Penelitian yang persis sama belum ada.** Aku tidak menemukan penelitian yang sekaligus memakai LLM open source, data hasil distilasi LLM, abstrak ilmiah, dan arah Inggris→Indonesia. Itu bagus untuk kebaruan project kalian. Tapi ada beberapa penelitian yang cukup dekat, dan angkanya sudah kucek langsung dari paper aslinya.

#### Penelitian terdekat dan jumlah datanya

| Penelitian | Kemiripan dengan kita | Jumlah data latih | Hasil |
|---|---|---|---|
| **Vieira dkk. (2024)** | Llama 3 8B + QLoRA, sengaja menguji berbagai ukuran data | 1k, 2k, 5k, 10k, 14,7k, 100k+ kalimat | **1k dan 2k malah lebih buruk** dari model sebelum tuning. Mulai membaik di **≥5k**. Di 14,7k naik +4,8 BLEU. |
| **Korpus ilmiah Arab–Rusia (2026)** | Paling mirip: teks ilmiah, sisi terjemahannya **dibuat LLM**, Qwen2.5-7B + QLoRA | **12.000 pasang ilmiah** + 14.878 umum; uji 1.500 | BLEU naik dari 18,79 ke 23,15 (+4,36) |
| **LLM multi-domain (2024)** | LLaMA-2-7B + LoRA, terjemahan domain khusus | **10.000 contoh per domain** | Kualitas in-domain naik |
| **ALMA (ICLR 2024)** | LLaMA-2-7B, studi ukuran data | Ablasi 10K–20M kalimat | **10K–100K sudah cukup.** Data terlalu banyak justru menurunkan kualitas. |
| **ACADATA (2025)** | Abstrak akademik, LLM 2B dan 7B | ±1,5 juta paragraf, 96 arah bahasa | +12,4 dan +6,1 d-BLEU, tapi skalanya jauh di atas project kita |

**Penting:** satuan di penelitian-penelitian ini umumnya **kalimat**, bukan abstrak. Satu abstrak di sampel CSV kalian rata-rata berisi ±7 kalimat.

#### Usulan angka untuk project kita
- **Data latih: ±2.000 abstrak ≈ 13.000–14.000 pasang kalimat.** Ini masuk rentang 10–15 ribu yang terbukti efektif di Vieira, paper Arab–Rusia, dan paper multi-domain.
- **Batas bawah: 800 abstrak (≈5.000 kalimat).** Di bawah itu ada risiko model justru memburuk, sesuai temuan Vieira untuk 1k–2k.
- **Validasi:** ±200 abstrak. **Data uji:** 300–500 pasang kalimat dari abstrak SINTA (terjemahan manusia).
- **Tips teknis:** minta LLM guru menerjemahkan per kalimat dengan konteks abstrak utuh dan hasil bernomor. Dengan begitu pasangan kalimatnya langsung selaras tanpa perlu alignment lagi.
- **Opsional, menambah nilai penelitian:** latih model dengan beberapa ukuran data (1k, 2,5k, 5k, 10k, semua), lalu buat kurva ukuran data vs kualitas. Fine-tuning QLoRA model kecil itu murah, jadi ini realistis.

**Catatan keterbatasan:** semua penelitian di atas memakai model 7–8B, sedangkan kalian kemungkinan memakai model 1,5–3B. Model kecil bisa saja butuh data sedikit lebih banyak. Eksperimen kurva ukuran data di atas sekaligus menjawab ketidakpastian ini.

**Kalimat untuk dosen:** "Kami memakai ±2.000 abstrak, sekitar 13 ribu pasang kalimat, mengacu pada Vieira dkk. (2024) yang menunjukkan fine-tuning LLM untuk terjemahan baru efektif mulai 5 ribu contoh, dan penelitian sejenis yang memakai 10–12 ribu pasang kalimat ilmiah."

Sumber:
- [Vieira dkk. 2024, How Much Data is Enough Data? (ACL Anthology)](https://aclanthology.org/2024.amta-research.20/) · [arXiv 2409.03454](https://arxiv.org/abs/2409.03454)
- [Bridging Scientific Heritage: Arabic–Russian Parallel Corpus and LLM Benchmark (arXiv 2606.30943)](https://arxiv.org/abs/2606.30943)
- [Large Language Model for Multi-Domain Translation (arXiv 2410.02631)](https://arxiv.org/pdf/2410.02631)
- [ALMA: A Paradigm Shift in Machine Translation (arXiv 2309.11674)](https://arxiv.org/abs/2309.11674v1)
- [ACADATA: Parallel Dataset of Academic Data for Machine Translation (arXiv 2510.12621)](https://arxiv.org/pdf/2510.12621)

<details><summary>Alat yang dipakai (21)</summary>

- `WebSearch`: fine-tuning LLM translation scientific abstracts parallel corpus distillation
- `WebSearch`: "How Much Data is Enough Data" fine-tuning large language models in-house translation Vieira 2024
- `WebSearch`: English Indonesian machine translation fine-tuning LLM LoRA scientific domain academic text
- `WebFetch`: https://arxiv.org/abs/2510.12621
- `WebFetch`: https://arxiv.org/abs/2409.03454
- `WebFetch`: https://arxiv.org/abs/2606.30943
- `WebFetch`: https://arxiv.org/abs/2605.20912
- `WebFetch`: https://aclanthology.org/2024.amta-research.20.pdf
- `WebSearch`: ALMA "A Paradigm Shift in Machine Translation" small high-quality parallel data number of examples fine-tuning LLaMA-2
- `WebSearch`: fine-tuning large language models domain-specific machine translation LoRA number of training sentences medical legal 2024 2025
- `Bash`: Extract method and size details from the Vieira paper
- `Bash`: Read the results section of the Vieira paper
- `Bash`: Read the results section with UTF-8 output
- `Bash`: Find per-size results in the Vieira paper
- `WebFetch`: https://arxiv.org/pdf/2309.11674
- `WebFetch`: https://arxiv.org/pdf/2410.02631
- `Bash`: Extract data-size details from ALMA and multi-domain papers
- `Bash`: Read ALMA data-quantity observations
- `WebFetch`: https://arxiv.org/html/2606.30943
- `Bash`: Find ALMA data-size conclusions
- `Edit`: D:/Tugas Kuliah/Tugas Kuliah Sem 5/NLP/UAS/Alur Project v2 - LLM Inggris ke Indonesia.md

</details>

---

## Pengguna · 15 Nov 2026 20:29

di riset riset itu dikasih tau ga itu tuning nya berapa lama? soalnya aku terbatas waktu juga. kek cuma sisa 2 minggu lagi

---

## Claude · 15 Nov 2026 20:29

Vieira menyebut 2,3 jam untuk data terbesar. Aku cek Appendix A-nya untuk waktu per ukuran data.

Ada, tapi tidak semua. Hanya satu paper yang mencatat waktu tuning per ukuran data. Masalahnya, semua paper itu memakai GPU kelas server yang jauh lebih kencang dari GPU gratis.

#### Yang dilaporkan di paper

| Penelitian | Hardware | Waktu tuning |
|---|---|---|
| **Vieira dkk. (2024)**, Llama 3 8B + QLoRA | 4× A100 80GB | 5k kalimat: **±5 menit** · 10k: **±9 menit** · 14,7k: **±14 menit** · 100k+: ±2,3 jam |
| **ALMA (2024)**, LLaMA-2-7B, tahap data paralel 58K | 16× AMD MI200 | ±1 jam (2 epoch, full fine-tuning) |
| **LLM multi-domain (2024)**, LLaMA-2-7B + LoRA | 2× A100 | Tidak dilaporkan (1 epoch) |
| **Arab–Rusia (2026)**, Qwen2.5-7B + QLoRA | Tidak disebut | Tidak dilaporkan (3 epoch, maksimal 3.050 step) |

#### Perkiraan untuk kalian (GPU gratis T4)

Angka di bawah ini **perkiraanku**, bukan dari paper:
- **Kenapa lebih lama:** satu T4 jauh lebih lambat dari empat A100, mungkin puluhan kali lipat untuk training. Jadi 14 menit di setup Vieira bisa jadi berjam-jam di T4.
- **Kenapa tetap realistis:** kalian memakai model 1,5–3B, bukan 8B, jadi jauh lebih ringan. Library seperti Unsloth juga mempercepat QLoRA di GPU kecil.
- **Perkiraan kasar:** model 3B, ±13 ribu pasang kalimat, 1–2 epoch di T4, sekitar **1–4 jam per kali tuning**. Masih muat dalam satu sesi Kaggle (maksimal 12 jam per sesi, kuota GPU sekitar 30 jam per minggu, cek di akun).
- **Cara memastikan:** jalankan tuning sebentar (misalnya 50–100 step), catat waktu per step, lalu kalikan dengan jumlah step total. Ini bisa dilakukan di hari pertama tahap modeling.

#### Untuk sisa 2 minggu: training bukan bagian yang paling lama

Yang paling makan waktu justru tahap data dan evaluasi:

| Hari | Kegiatan |
|---|---|
| 1–2 | Harvesting Scopus (±2.000 abstrak) + data uji SINTA |
| 3–4 | Terjemahan oleh LLM guru lewat API, lalu QC dan audit sampel |
| 5 | Baseline: model sebelum tuning diuji di data uji |
| 6–8 | Fine-tuning QLoRA (1 model dulu, model kedua kalau sempat) |
| 9–10 | Evaluasi BLEU, chrF, COMET + error analysis |
| 11–14 | Laporan dan slide |

**Supaya aman dengan waktu yang sempit:**
- Mulai dengan **1 model murid saja** (misalnya Qwen2.5-3B), model kedua opsional.
- Eksperimen kurva ukuran data (1k, 2,5k, 5k, …) **dijalankan hanya kalau waktunya tersisa**. Tiap ukuran berarti satu kali tuning lagi.
- **Inferensi juga perlu waktu.** Menerjemahkan 300–500 kalimat uji dengan beberapa sistem di T4 bisa makan sekitar satu jam per sistem. Masukkan ke jadwal evaluasi.

Sumber:
- [Vieira dkk. 2024, Appendix A (waktu training per ukuran data)](https://aclanthology.org/2024.amta-research.20/)
- [ALMA, arXiv 2309.11674 (bagian 6.1)](https://arxiv.org/abs/2309.11674v1)
- [LLM multi-domain, arXiv 2410.02631](https://arxiv.org/pdf/2410.02631)
- [Korpus ilmiah Arab–Rusia, arXiv 2606.30943](https://arxiv.org/abs/2606.30943)

<details><summary>Alat yang dipakai (3)</summary>

- `Bash`: Search downloaded papers for training time details
- `WebFetch`: https://arxiv.org/html/2606.30943
- `Bash`: Read the Vieira appendix on training time

</details>

---

## Pengguna · 15 Nov 2026 20:32

nah, masalahnya aku cuma punya GPU kaggle, T4x2. sedangkan itu arsitektur lama. menurutmu baiknya gimana? perlu dipusingin juga sih itu

---

## Claude · 15 Nov 2026 20:32

Tidak perlu terlalu dipusingkan. T4 memang arsitektur lama (Turing, 2018), tapi justru GPU inilah yang paling sering dipakai untuk fine-tuning QLoRA gratis di Colab dan Kaggle. Model 1,5–3B dengan QLoRA muat dengan nyaman di 16 GB. Yang perlu diperhatikan cuma beberapa pengaturan.

#### Batasan T4 yang perlu diatur

| Batasan | Dampak | Solusi |
|---|---|---|
| **Tidak mendukung bf16** | Setting bawaan banyak tutorial (`bf16=True`) akan error atau lambat | Pakai `fp16=True`, dan compute dtype 4-bit `float16` |
| **Tidak mendukung FlashAttention 2** (butuh GPU Ampere ke atas) | Tutorial yang memakai `attn_implementation="flash_attention_2"` akan gagal | Pakai `sdpa` (bawaan PyTorch), atau Unsloth yang sudah otomatis menyesuaikan dengan T4 |
| **Beberapa model kurang stabil di fp16** | Loss bisa jadi NaN, terutama keluarga Gemma 2 yang dilatih dengan bf16 | Pilih **Qwen2.5 (1.5B/3B)** atau **Llama 3.2 3B**. Kalau loss tetap NaN, turunkan learning rate. |
| **VRAM 16 GB per GPU** | Model 7B masih muat dengan QLoRA, tapi lambat | Tetap di **≤3B**. Untuk 2 minggu, ini pilihan paling aman. |

#### Manfaatkan 2 GPU sebagai 2 pekerjaan paralel, bukan 1 training gabungan

Membagi satu training ke dua GPU (multi-GPU/DDP) di Kaggle cenderung ribet, dan Unsloth versi gratis fokus ke satu GPU. Lebih praktis:
- **GPU 0:** fine-tuning.
- **GPU 1:** pekerjaan lain secara bersamaan, misalnya inferensi baseline (model sebelum tuning) di data uji, menghitung COMET, atau melatih model kedua.

Dengan begitu kalian dapat waktu dua kali lipat tanpa pusing konfigurasi multi-GPU.

#### Pengaturan yang menghemat waktu
- **Latih per kalimat, bukan per abstrak utuh.** Pasangan kalimat pendek (±60–100 token), jadi training jauh lebih cepat daripada abstrak utuh (±300–700 token).
- **Pakai "Save Version → Run All" di Kaggle.** Notebook tetap jalan di background walaupun browser ditutup, dan hasilnya tersimpan di output. Ini penting karena satu sesi interaktif bisa terputus.
- **Simpan checkpoint per epoch ke `/kaggle/working`**, supaya kalau ada yang terputus kalian tidak mulai dari nol.
- **Jaga kuota GPU mingguan Kaggle** (sekitar 30 jam). Jangan biarkan notebook idle dengan GPU menyala.

#### Cara memastikan, bukan menebak
Langkah pertama di Kaggle sebaiknya **smoke test singkat**: muat Qwen2.5-3B dalam 4-bit, jalankan 50 step training dengan data contoh, lalu catat **detik per step dan pemakaian VRAM**. Dari situ kita bisa hitung berapa lama tuning penuh dan apakah jadwal 2 minggu aman. Data contohnya bisa pakai 65 pasang kalimat dari CSV lama (dibalik jadi Inggris→Indonesia), jadi tidak perlu menunggu data Scopus.

Mau kubuatkan notebook smoke test-nya sekarang, supaya bisa langsung kamu upload dan jalankan di Kaggle?

---

## Pengguna · 15 Nov 2026 20:37

yaudah biarin dulu kalo gitu. biar besok tetep ada progress. gimana kalo kita kumpulin datanya dulu? jangan langsung kerjakan, konfirmasi ke aku dulu apa aja yang dibutuhin dan gimana. kemarin dosenku mintanya domain teknologi aja

---

## Claude · 15 Nov 2026 20:37

Oke, belum kujalankan apa-apa. Ini rencana pengumpulan datanya. Bagian yang perlu kamu konfirmasi kutandai **[KONFIRMASI]**, lengkap dengan default yang kusarankan.

#### A. Data latih: abstrak bahasa Inggris dari Scopus

**Apa yang diambil:**
- **Query:** artikel jurnal, bahasa Inggris, bidang teknologi.
- **[KONFIRMASI] Arti "teknologi" di Scopus.** Default-ku: **Computer Science (`SUBJAREA(COMP)`) saja**, karena data uji dari jurnal SINTA juga bidang informatika, jadi domain latih dan uji sama. Alternatifnya menambah **Engineering (`ENGI`)**, tapi topiknya jadi melebar (teknik sipil, mesin, dan lain-lain).
- **[KONFIRMASI] Tahun terbit:** default **2022–2025**, supaya topiknya relatif baru.
- **[KONFIRMASI] Jumlah:** target **2.200 abstrak bersih** (2.000 latih + 200 validasi). Yang diambil **±2.600**, karena sebagian akan terbuang saat cleaning.
- **Supaya datanya beragam:** dibagi rata per tahun (±650 per tahun) dan **maksimal ±20 abstrak per jurnal**, supaya tidak didominasi satu-dua jurnal besar.
- **[KONFIRMASI] Open access saja atau semua?** Default: **semua**. Datanya hanya dipakai internal untuk penelitian, tidak disebarkan.

**Yang disimpan per abstrak:** `eid`, `doi`, `judul`, `jurnal`, `issn`, `tahun`, `bidang`, `open_access`, `abstrak_en`, `url`.

**Cleaning otomatis:**
- Buang kalimat hak cipta ("© 2025 Elsevier …"), kata kunci yang ikut masuk, dan tag HTML.
- Buang abstrak yang terlalu pendek (<80 kata) atau terlalu panjang (>400 kata).
- Buang duplikat.
- Pastikan teksnya bahasa Inggris.

**Cara jalannya:** skrip dijalankan dari laptopmu, karena aksesnya sudah terbukti jalan di sini. API key dibaca dari config pybliometrics yang sudah ada. Skripnya punya jeda antar-request, cache, dan bisa dilanjutkan kalau terputus. Jumlah request sekitar 2.600 untuk abstrak plus beberapa puluh untuk pencarian, masih jauh di bawah kuota mingguan. Perkiraan waktu: **±30–60 menit**.

**Output:** `UAS/data/scopus_abstrak_en.csv` (mentah) dan `UAS/data/scopus_abstrak_en_bersih.csv`.

#### B. Data uji: abstrak SINTA dwibahasa (terjemahan manusia)

**Apa yang diambil:**
- Abstrak dari **7 jurnal SINTA informatika** hasil uji coba kemarin, lewat OAI-PMH. Prioritas terbitan **2025–2026**, jadi tidak tumpang tindih dengan data Scopus.
- Sisi Inggris jadi input, sisi Indonesia (tulisan asli penulis) jadi kunci jawaban.
- **Target: ±80 abstrak** (sekitar 500 kalimat).
- **JuTISI kemarin diblokir Cloudflare.** Akan kutes ulang. Kalau tetap diblokir, dilewati saja.

**[KONFIRMASI] Satuan evaluasi:**
- **Opsi 1 (default, lebih cepat):** evaluasi per **abstrak utuh**. Model menerjemahkan kalimat demi kalimat, hasilnya digabung, lalu dibandingkan dengan abstrak Indonesia asli. Tidak perlu menyelaraskan kalimat, jadi hemat waktu.
- **Opsi 2:** evaluasi per **kalimat**. Lebih detail, tapi perlu alignment kalimat Indonesia–Inggris (Bertalign/LaBSE) dan pengecekan tambahan. Lebih makan waktu.

**Pengecekan manual oleh tim:** pastikan abstrak Indonesia dan Inggrisnya memang saling terjemahan dan tidak rusak. Untuk 80 abstrak, kalau dibagi ke anggota kelompok, ini bisa selesai dalam sehari.

**Output:** `UAS/data/sinta_uji_en_id.csv`.

#### C. Yang belum masuk tahap ini
- **Terjemahan oleh LLM guru.** Ini tahap berikutnya, dan butuh API key penyedia LLM dengan saldo. Belum perlu disiapkan sekarang.
- **Smoke test GPU Kaggle.** Ditunda sesuai keputusanmu.

#### Yang perlu kamu jawab
1. Teknologi = Computer Science saja, atau ditambah Engineering?
2. Tahun 2022–2025, oke?
3. Target 2.200 abstrak bersih, oke?
4. Semua artikel, atau open access saja?
5. Evaluasi per abstrak utuh (Opsi 1) atau per kalimat (Opsi 2)?

Kalau semua default sudah oke, cukup balas "oke default" dan aku mulai dari bagian A.

---

## Pengguna · 15 Nov 2026 20:42

computer science aja. boleh 2022-2025, tapi cara kamu kumpulin datanya gimana? apakah dimulai dari yang paling terbaru dulu baru menurun, atau dibuat proporsi? kenapa 2200? buat test nya gimana? semua sih, kan emang gabakal disebarkan juga, cuma tugas uas. satuan evaluasinya aku masih bingung. kalo data test nya abstrak sinta dwibahasa tetep aja jelek gasih soalnya kan ada yang bikin abstrak sinta itu pure pake gtranslate, atau bisa bagus hasilnya? LLM guru itu emang gabisa langsung aku gitu yang run di claudecode, gausah pake api, nanti di laporan kasih tau aja prompt nya kaya gimana. jadi buat sekarang fokus ke pengumpulan data dulu.

---

## Claude · 15 Nov 2026 20:43

Siap, fokus ke pengumpulan data dulu dan belum ada yang kujalankan. Ini jawaban untuk pertanyaan-pertanyaanmu.

#### 1. Cara mengumpulkan: proporsional per tahun, bukan dari yang terbaru

Saranku **dibuat proporsional**, bukan diurutkan dari yang terbaru lalu turun:
- **Kalau mulai dari yang terbaru,** data akan menumpuk di akhir 2025 dan banyak artikel "in press" yang tanggalnya aneh (seperti tahun 2027 yang kemarin muncul). Tahun 2022–2023 bisa hampir tidak terwakili.
- **Proporsional:** jumlahnya dibagi rata per tahun (±650 abstrak per tahun untuk 2022, 2023, 2024, 2025). Di dalam setiap tahun, artikel diambil **acak dan tersebar ke semua bulan**, tidak hanya dari bulan tertentu.
- **Batas per jurnal:** maksimal ±20 abstrak per jurnal, supaya jurnal besar (misalnya *IEEE Access*) tidak mendominasi dan topiknya beragam.

Sebelum pengambilan besar, aku tes dulu dengan beberapa query yang hanya menghitung jumlah hasil, untuk memastikan cara membagi per bulan di Scopus berjalan. Tes ini cuma beberapa request.

#### 2. Kenapa 2.200, dan perlu disesuaikan

Angka itu dari riset kemarin: 2.000 abstrak latih ≈ 13–14 ribu kalimat, masuk rentang 10–15 ribu yang terbukti efektif. Ditambah 200 abstrak validasi (sekitar 10%).

**Karena terjemahan guru dikerjakan lewat Claude Code (bukan API), ada konsekuensinya.** Menerjemahkan 2.000 abstrak (±500 ribu kata) di Claude Code memakan banyak sesi kerja, karena harus dikerjakan bertahap per batch. Usulku:
- **Kumpulkan tetap ±2.600 abstrak,** karena ini murah dan cepat lewat API Scopus.
- **Terjemahkan bertahap, target minimal ±1.000 abstrak** (≈7.000 kalimat, sudah di atas batas aman 5 ribu dari Vieira). Kalau waktunya cukup, naikkan ke 2.000.

Dengan begitu, jumlah data latih bisa menyesuaikan waktu tanpa mengulang pengumpulan.

Satu catatan: di laporan, sebutkan bahwa data latih diterjemahkan oleh Claude (Opus 5.5) lewat Claude Code beserta prompt-nya. Cek juga apakah ketentuan layanan Anthropic membolehkan output-nya dipakai untuk melatih model lain, lalu sebutkan di bagian etika atau keterbatasan.

#### 3. Data uji SINTA: apakah tetap jelek kalau penulisnya pakai Google Translate?

Justru untuk arah baru (Inggris→Indonesia), masalahnya terbalik dan lebih aman:
- Di jurnal SINTA, **penulis biasanya menulis abstrak Indonesia dulu**, baru membuat versi Inggris, kadang dengan Google Translate.
- Untuk data uji kalian, **kunci jawabannya adalah sisi Indonesia**, yaitu tulisan asli penulis. Kualitasnya bagus karena ditulis langsung oleh orang Indonesia, bukan hasil mesin.
- Yang berpotensi jelek adalah **sisi Inggris (input)**, karena bisa hasil Google Translate yang kaku atau salah makna, seperti contoh "fire extinguisher" kemarin.

**Solusinya:** tim mengecek setiap pasangan dan **membuang abstrak yang versi Inggrisnya salah makna** dibanding versi Indonesianya. Bahasa Inggris yang kaku tapi maknanya benar boleh tetap dipakai. Sebutkan juga di laporan sebagai keterbatasan: input uji sebagian kemungkinan hasil terjemahan mesin.

#### 4. Satuan evaluasi, versi sederhana

Model menerjemahkan **per kalimat**. Pertanyaannya: hasilnya dinilai per kalimat atau per abstrak?
- **Per kalimat:** setiap kalimat Inggris harus dipasangkan dengan kalimat Indonesia yang tepat. Di abstrak SINTA, jumlah kalimatnya sering tidak sama, karena penulis menggabung atau memecah kalimat saat menerjemahkan. Jadi perlu alignment dan pengecekan tambahan, dan itu makan waktu.
- **Per abstrak (saranku):** kalimat-kalimat hasil terjemahan model digabung jadi satu abstrak, lalu dibandingkan dengan abstrak Indonesia asli secara utuh. Tidak perlu alignment. Cara ini juga dipakai ACADATA (skor d-BLEU). BLEU, chrF, dan COMET tetap bisa dihitung, karena panjang abstrak rata-rata masih dalam batas COMET.

#### Rencana yang akan kujalankan setelah kamu oke
1. **Tes query Scopus** (hanya menghitung jumlah): Computer Science, artikel jurnal, bahasa Inggris, 2022–2025, dibagi per tahun dan bulan.
2. **Pengambilan ±2.600 abstrak Scopus** dengan proporsi rata per tahun, acak per bulan, maksimal ±20 per jurnal, semua artikel (tidak hanya open access). Lalu cleaning, dan hasilnya disimpan ke `UAS/data/`.
3. **Pengambilan data uji SINTA:** ±80 abstrak 2025–2026 dari 7 jurnal (JuTISI dites ulang), dipisahkan sisi Inggris dan Indonesianya, lalu disiapkan untuk dicek tim.

Kalau rencana ini sudah oke, balas "gas" dan aku mulai dari langkah 1.

---

## Pengguna · 15 Nov 2026 20:45

Coba simpan dulu seluruh percakapan kita di session ini. Soalnya aku mau pindah session. simpen pakai .md.

---

## Claude · 15 Nov 2026 20:45

<details><summary>Alat yang dipakai (2)</summary>

- `ToolSearch`: select:mcp__ccd_session_mgmt__export_transcript
- `export_transcript`

</details>

---

