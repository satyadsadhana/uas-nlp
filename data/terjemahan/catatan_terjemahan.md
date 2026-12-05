# Catatan Proses Terjemahan

Hal yang perlu ditangani saat menyusun dataset final (gabungan semua batch).

## Perbaikan sumber Inggris
- **Label "Abstract:" di awal abstrak** belum terbuang oleh cleaning (contoh: SCO_0524, SCO_1861). Terjemahannya sudah tanpa label, jadi label ini harus dibuang juga dari sisi Inggris sebelum training. Tambahkan "Abstract" ke daftar label di `harvest_scopus.py` lalu jalankan `--hanya-export`, atau bersihkan saat menggabung.
- **Mojibake** (karakter rusak hasil salah encoding, misalnya "algorithmâÂ€Â™s") di SCO_1741. Terjemahannya sudah bersih; sisi Inggris perlu diperbaiki ("algorithm's").
- **Rumus hilang tanpa penanda** (SCO_1461 di batch 1): kalimat bolong. Pertimbangkan diganti dari cadangan.

- **Label di tengah teks** yang belum terbuang: "Results and discussion:" (SCO_1897), "Originality/value:" setelah "(Formula presented.)" (SCO_1231), serta ekor "Graphical abstract: (Figure presented.)" (SCO_1527). Terjemahannya sudah tanpa label/ekor ini; sisi Inggris perlu dibersihkan saat penggabungan final.
- **Rumus hilang + mojibake** di SCO_1052 (batch 03): kalimat bolong dan nama "ErdÅ s". Disarankan diganti dari cadangan.

- **Bukan abstrak / perlu diganti dari cadangan (batch 04):** SCO_0847 adalah pemberitahuan penarikan artikel (retraction), bukan abstrak. SCO_0122 berisi paragraf yang terulang dua kali di sumbernya.
- **Noise kecil di sumber (batch 04):** SCO_1677 diawali "Dear Editor,"; SCO_1267 kehilangan ligatur ("Te", "difcult", "Tis"); SCO_1349 diakhiri angka ISSN "1545-5971". Terjemahan sudah mengikuti makna yang benar.
- **Sumber rusak (batch 05):** SCO_2003 kalimat pertamanya terpotong ("a non-iterative sensitivity-based zsolve ..."), nama metode NSSE hilang; terjemahan menyusun kalimat yang utuh. SCO_1874 berbahasa Inggris buruk ("quantitative and quantitative", "nonlinear linear"); terjemahan mengikuti sumber apa adanya. Keduanya disarankan diganti dari cadangan.
- **Label di tengah teks (batch 05):** "Discussion:" di SCO_2380. Terjemahan sudah tanpa label.
- **Batch 06:** SCO_2388 berisi mojibake "ARIMA2013 Decision Tree" (seharusnya "ARIMA–Decision Tree", kode U+2013); terjemahan sudah benar, sisi Inggris perlu diperbaiki. QC menandainya karena angka "2013" (alarm palsu). SCO_0174 diakhiri ekor "Graphical abstract: [Figure not available: see fulltext.]"; terjemahan sudah tanpa ekor ini.
- **Batch 07:** SCO_1937 berisi simbol rusak dari sumber ("1:5n" = 1,5n, "n=2" = n/2, "&lE;" = ≤); terjemahan menyalin token apa adanya, disarankan diganti dari cadangan. SCO_2407 urutan angka di sumber tertukar ("accuracy and 0.999 AUC of 0.985"); terjemahan menuliskan akurasi 0,985 dan AUC 0,999. SCO_2061 kehilangan ligatur ("fnal", "feld"); terjemahan sudah benar. QC menandai SCO_1505 (rasio 0,86), sudah dicek manual: lengkap 7 kalimat, alarm palsu.
- **Batch 08 (diterjemahkan oleh Claude Sonnet 5.5; batch 01–07 mungkin oleh model lain, catat model teacher per batch untuk laporan):** SCO_0849 bukan abstrak (catatan editorial IEEE Software, berisi mojibake "Â'o" dan alamat email); diterjemahkan apa adanya, disarankan diganti dari cadangan. SCO_0598 simbol matematika hilang dari sumber. SCO_0809 sumber banyak typo; token disalin apa adanya. SCO_2589 sumber ada typo ("Imageto- Speech", "Tacotorn2"). SCO_2490 bahasa Inggris sumber buruk ("suffem lung diseases"); terjemahan mengikuti sumber. SCO_2423 berisi kalimat terulang di sumber; terjemahan mengikuti sumber. SCO_1203 berisi label bagian (Background/Objective) yang dibuang di terjemahan. SCO_0404 ada tanda kutip nyasar di sumber.
- **Batch 09 (Claude Sonnet 5.5):** SCO_1530 sumber berisi spasi rusak di dalam kata ("r emaining", "pr edicting", hasil OCR); terjemahan sudah benar, sisi Inggris perlu dibersihkan. SCO_0065 berisi placeholder "(Formula presented.)" empat kali; disalin apa adanya, disarankan diganti dari cadangan. SCO_0686 ada artefak LaTeX "$\geq$≥"; disalin. SCO_0036 ada artefak "GF(2^8)GF(28)"; disalin. SCO_1232 diawali tanda "– " dari sumber; dipertahankan. SCO_1787 abstrak sangat pendek (4 kalimat). QC: 0 item ditandai.
- **Batch 10 (Claude Sonnet 5.5):** SCO_2527 berisi placeholder "(Formula presented.)" lima kali; disalin apa adanya, disarankan diganti dari cadangan. SCO_0547 sumber punya kata menempel ("asthe", "controllersto"); terjemahan sudah benar. SCO_0634 typo "vise vesa"; terjemahan mengikuti makna. SCO_1275 ada " . ." (titik ganda) di sumber; dipertahankan. SCO_1934 berisi label "Results and discussion:" di tengah teks; label dibuang di terjemahan, sisi Inggris perlu dibersihkan. SCO_2489 abstrak berisi kalimat yang terulang (parafrase) di bagian akhir; terjemahan mengikuti sumber. SCO_0986 bahasa Inggris sumber janggal; terjemahan mengikuti makna. QC menandai SCO_0249 ("1st pixel" → "piksel pertama"), alarm palsu.
### Batch 11 (Claude Sonnet 5.5)
- SCO_1339: bukan abstrak, melainkan pemberitahuan penarikan (retraction) artikel. Diterjemahkan apa adanya; **ganti dengan abstrak cadangan** (`cadangan_id.csv`) saat penggabungan final.
- SCO_2316: sumber memuat label "Results and discussion:" di tengah teks (dihapus pada terjemahan; sisi Inggris perlu dibersihkan).
- SCO_0334: artefak LaTeX (`\mathbf {[{0,1}]}`, `\mathbf {[-0.5,1]}`, `\mathbf {90\times }`) disalin apa adanya.
- SCO_0001 dan SCO_1389: simbol matematika/satuan rusak (mis. "H2O2g-") disalin apa adanya.
- SCO_0039: ekspresi matematika rusak ("t|x i(t)-x j(t)|2=") disalin apa adanya.
- SCO_0312 ("programmingin-the-large") dan SCO_2287 ("demonstrationvideo"): spasi hilang di sumber; dipertahankan.
- SCO_0642: artefak tanda hubung "authenticat-ing" dan kalimat tidak gramatikal di sumber.
- SCO_0078: sumber tidak konsisten (73 vs 65 makalah ditinjau). SCO_2208: salah ketik sumber "FCFGNet" vs "FCEGNet" (dipertahankan di satu tempat). SCO_1736: titik hilang sebelum "Furthermore".
- SCO_0739: bahasa Inggris sumber janggal; terjemahan mengikuti sumber.
- QC: 1 item ditandai (SCO_0962, rasio 0,89), diperiksa manual: alarm palsu, angka lengkap.

### Batch 12 (Claude Sonnet 5.5)
- SCO_1072: sumber berbahasa Inggris sangat janggal (kalimat terpotong dan tidak gramatikal, mirip terjemahan mesin); terjemahan mengikuti sumber. Disarankan diganti dari cadangan.
- SCO_0762: sumber tidak gramatikal (kalimat tanpa subjek, "2 curved pipe fittings"); terjemahan mengikuti sumber.
- SCO_0505, SCO_1217, SCO_0479: placeholder "(Formula presented.)" disalin apa adanya (2 kali di SCO_0505 dan SCO_1217, 1 kali di SCO_0479).
- SCO_0939: ekor "[Figure not available: see fulltext.]" dibuang di terjemahan (sisi Inggris perlu dibersihkan). SCO_2347: label "Discussion:" dan "Summary:" di tengah teks dibuang di terjemahan (sisi Inggris perlu dibersihkan).
- SCO_1047: artefak LaTeX "$500 \mu \text{s}$" disalin apa adanya. SCO_1155: pecahan rusak "Δ = wmax wmin" disalin apa adanya. SCO_1779: notasi kompleksitas rusak (mis. "O(lognloglogn)", "(√nlogn)", "O(n1.5)") disalin apa adanya.
- SCO_0653: typo sumber "respectivel y" (spasi dalam kata). SCO_2071 dan SCO_2372: tidak ada masalah berarti; SCO_2372 menyebut "fitur wajah autistik" tanpa penjelasan (mengikuti sumber).
- SCO_0746: sumber berulang dan bertele-tele; terjemahan mengikuti sumber. SCO_2006: "owl: same As" (spasi rusak) dan "resuts" (typo) di sumber.
- QC: 0 item ditandai.

### Batch 13–20 (diterjemahkan oleh teman-teman lewat Claude gratis; model belum dicatat, tanyakan ke mereka untuk laporan)
- Pembagian: orang 1 = batch 13–14, orang 2 = 15–16, orang 3 = 17–18, orang 4 = 19–20. Hasil dicek dengan skrip pembanding terhadap sumber (ID, urutan, rasio panjang, angka, bahasa, kalimat, label, ekor figure): 800/800 abstrak lengkap, istilah konsisten (kami, makalah, citra, derau, kinerja, galat).
- 9 abstrak awalnya hilang atau terpotong dari hasil teman (batch18 bagian 07: SCO_0607, SCO_1885, SCO_1321, SCO_2585, SCO_0284; batch19 bagian 05: SCO_0705 terpotong, SCO_1266, SCO_2461, SCO_0378) dan dilengkapi oleh Claude Sonnet 5.5.
- QC otomatis: batch 13, 14, 16, 18, 19, 20 = 0 ditandai. Batch 15 = 2 ditandai (SCO_0820 skor bahasa 0,78 karena banyak istilah Inggris dipertahankan; SCO_0973 rasio 0,89), keduanya dicek manual: alarm palsu. Batch 17 = 1 ditandai (SCO_0652, angka "70100"/"4740" di sumber bermasalah), alarm palsu.
- Belum dibaca baris per baris: pengecekan terbatas pada QC otomatis dan sampel manual. Sumber bermasalah (bukan abstrak, retraction, dsb.) di batch 13–20 belum diperiksa satu per satu; lakukan saat penggabungan final.

- **Pemeriksaan sumber batch 13–20 (2026-11-22, pemindaian otomatis 800 sumber + baca manual yang ditandai):** tidak ada retraction/pemberitahuan editorial, tidak ada paragraf terulang, tidak ada mojibake. Yang perlu ditangani:
  - **Disarankan diganti dari cadangan:** SCO_0964 (batch 14, 13 placeholder "(Figure presented.)" sehingga rumus/angka hilang), SCO_0242 (batch 18, sumber rusak parah: awal kalimat terpotong "We present a mu \text{m}$ -thin-profile", artefak LaTeX; terjemahan menyalin artefak), SCO_0150 (batch 14, 4 "(Formula presented.)" menggantikan nama mode antena).
  - **Boleh dipertahankan:** SCO_2355 (1 placeholder rumus), SCO_2476 (2 placeholder rumus), SCO_0228 dan SCO_0420 (LaTeX ringan "$10^5$", "$3.3\times $", disalin apa adanya).
  - **Sisi Inggris perlu dibersihkan saat gabung final:** label "Abstract:" di SCO_1865 dan SCO_1285 (batch 16, 18); ekor "Graphical abstract: [Figure not available: see fulltext.]" di SCO_0929, SCO_0925 (batch 14), SCO_0286 (batch 18), SCO_1049 (batch 19). Terjemahan sudah tanpa label/ekor ini.
  - **Catatan kecil:** tanda "—" di awal sumber SCO_1846, SCO_0878, SCO_1629, SCO_1322; terjemahan tidak konsisten (SCO_1846 dan SCO_1629 membuangnya, SCO_0878 dan SCO_1322 mempertahankannya), sebaiknya dibuang di kedua sisi. SCO_0450 dan SCO_0608 ada " . ." / ". .Also" di sumber (dipertahankan). SCO_0876 diawali huruf kecil ("pddl+"). SCO_0201 dan SCO_0488 sumber berakhir tanpa titik. Sumber memuat URL GitHub di SCO_2343, SCO_2038, SCO_1330, SCO_1963, SCO_0830, SCO_0748, SCO_1094, SCO_1076; URL tidak diterjemahkan.
- Saat penggabungan final, sebaiknya cari pola serupa di seluruh 2.600 abstrak ("Retraction", "Dear Editor", paragraf berulang) dan ganti dengan cadangan.

## QC otomatis
- Pengecekan angka sekarang mengabaikan angka bertitik yang memang tetap memakai titik di terjemahan (nomor versi "4.0", "v1.1", "PM2.5", DOI).
- Alarm palsu yang tersisa dan sudah dicek manual: SCO_0406 ("1st/2nd" → "pertama/kedua"), SCO_0591 ("2-level" → "tingkat kedua"), SCO_1861 (rasio 0,86 karena label "Abstract:" dibuang).


## Gabung final dan penggantian dari cadangan (2026-11-22)
- Skrip: `scripts/gabung_final.py` menghasilkan `dataset_final_paralel.csv` (2.000 baris: 500 per tahun). Kolom tambahan `batch` dan `menggantikan` (ID asli yang digantikan).
- 17 abstrak bermasalah diganti dengan abstrak dari `cadangan_id.csv` pada tahun yang sama (dipilih dari cadangan yang bersih: tanpa placeholder/mojibake/label, 130–230 kata, jurnal yang belum banyak terwakili). Sumber dan terjemahan penggantinya ada di `pengganti/` (diterjemahkan Claude Sonnet 5.5; QC 0 ditandai); pemetaan di `penggantian.json`.
- Alasan penggantian: retraction/bukan abstrak (SCO_0847, SCO_1339, SCO_0849), paragraf terulang (SCO_0122), sumber rusak/terpotong (SCO_1052, SCO_2003, SCO_1874, SCO_1937, SCO_1461, SCO_1072, SCO_0242), banyak placeholder rumus (SCO_0065, SCO_2527, SCO_0150, SCO_2554, SCO_0545, SCO_0964).
- Pembersihan sisi Inggris otomatis: label di tengah teks (Results and discussion, Originality/value, Discussion, Summary, Objective, Approach, Implications), ekor "Graphical abstract: ..." / "[Figure not available...]", mojibake SCO_1741, "ARIMA2013 Decision" di SCO_2388, spasi rusak "r emaining/Pr edicting" di SCO_1530.
- Yang sengaja dipertahankan: 9 abstrak dengan 1–2 placeholder "(Formula presented.)"/"(Figure presented.)", artefak LaTeX ringan, salam "Dear Editor," di SCO_1677 (terjemahan "Yth. Editor,"), typo sumber lain (terjemahan mengikuti sumber).
- Pemeriksaan akhir: 2.000 ID unik, tanpa nilai kosong, rasio panjang ID/EN 0,86–1,22 (rata-rata 1,05), tidak ada label/ekor/mojibake tersisa.

| ID diganti | ID pengganti |
|---|---|
| SCO_1461 | SCO_1446 |
| SCO_1052 | SCO_0951 |
| SCO_0847 | SCO_0794 |
| SCO_0122 | SCO_0255 |
| SCO_2003 | SCO_2519 |
| SCO_1874 | SCO_1571 |
| SCO_1937 | SCO_1477 |
| SCO_0849 | SCO_0727 |
| SCO_0065 | SCO_0483 |
| SCO_2527 | SCO_2406 |
| SCO_1339 | SCO_1762 |
| SCO_1072 | SCO_0838 |
| SCO_0964 | SCO_1102 |
| SCO_0242 | SCO_0094 |
| SCO_0150 | SCO_0005 |
| SCO_2554 | SCO_2141 |
| SCO_0545 | SCO_0328 |

## Progres
| Batch | Status | Ditandai QC |
|---|---|---|
| 01 | Selesai | 1 (alarm palsu) |
| 02 | Selesai | 2 (alarm palsu) |
| 03 | Selesai | 0 |
| 04 | Selesai | 1 (SCO_0847, retraction notice) |
| 05 | Selesai | 0 |
| 06 | Selesai | 1 (SCO_2388, alarm palsu karena mojibake) |
| 07 | Selesai | 1 (SCO_1505, alarm palsu) |
| 08 | Selesai | 0 (masalah sumber dicatat manual, lihat catatan Batch 08) |
| 09 | Selesai | 0 (masalah sumber dicatat manual, lihat catatan Batch 09) |
| 10 | Selesai | 1 (SCO_0249, alarm palsu "1st") |
| 11 | Selesai | 1 (SCO_0962, alarm palsu rasio 0,89); SCO_1339 = retraction, perlu cadangan |
| 12 | Selesai | 0 (masalah sumber dicatat manual, lihat catatan Batch 12) |
| 13 | Selesai | 0 |
| 14 | Selesai | 0 |
| 15 | Selesai | 2 (alarm palsu: SCO_0820, SCO_0973) |
| 16 | Selesai | 0 |
| 17 | Selesai | 1 (SCO_0652, alarm palsu) |
| 18 | Selesai | 0 |
| 19 | Selesai | 0 |
| 20 | Selesai | 0 |
