# Contoh Kualitatif Terjemahan (data tes SINTA)

Diambil dari `prediksi_test.csv` kelima model (semua keluaran sesudah tuning kecuali disebut lain). Dua contoh dipilih sengaja berbeda: satu abstrak pendek yang khas (JTIIK 2024, `SINTA_0564`) dan satu abstrak yang skornya paling rendah di Gemma (`SINTA_0522`, JTIIK 2024), supaya terlihat apa yang diukur skor dan apa yang tidak.

## Contoh 1: abstrak khas (`SINTA_0564`, 83 kata)

**Sumber (Inggris):** This research implements the flocking method to simulate crowd behavior on NPCs in the game "Introduction to UIN Malang" to create realistic crowding behavior. Although NPC crowding without a method has a faster travel time, NPC crowding with the flocking method provides interactive swarming behavior with a good level of usability. Evaluation results using System Usability Testing show adequate usability scores. [...]

**Acuan (tulisan penulis):** Penelitian ini mengimplementasikan metode flocking untuk mensimulasikan perilaku kerumunan pada NPC dalam game "Pengenalan UIN Malang" untuk menciptakan perilaku berkerumun yang realistis. Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku berkerumun yang interaktif dengan tingkat usability yang baik. Hasil evaluasi menggunakan System Usability Testing menunjukkan skor usability yang memadai. [...]

| Model | chrF | Kalimat 2 hasil terjemahan |
|---|---|---|
| Sahabat-AI | 86,6 | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku bergerombol yang interaktif dengan tingkat kegunaan yang baik. |
| Cendol | 85,2 | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku kerumunan interaktif dengan tingkat kebergunaan yang baik. |
| Qwen | 84,8 | Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku swarming yang interaktif dengan tingkat kegunaan yang baik. |
| Gemma | 83,3 | Meskipun **kepadatan** NPC tanpa metode memiliki waktu tempuh yang lebih cepat, **kepadatan** NPC dengan metode flocking memberikan perilaku **kawanan** interaktif dengan tingkat kegunaan yang baik. |
| mT5 | 71,2 | Meskipun **NPC crowding** tanpa metode memiliki waktu **perjalanan** yang lebih cepat, **NPC crowding** dengan metode flocking menyediakan perilaku swarming interaktif dengan tingkat kegunaan yang baik. |

**Sebelum tuning:**
- **Gemma:** menerjemahkan dengan benar tetapi memakai tanda markdown (`*flocking*`, `*swarming*`, `*System Usability Testing*`) dan "kepadatan" untuk *crowding*. Setelah tuning tanda markdown hilang (mengikuti gaya acuan guru), tetapi "kepadatan" bertahan.
- **Cendol:** keluarannya masih Inggris ("This research implemented the flocking method..."), jadi baseline-nya tidak menerjemahkan.
- **mT5:** keluaran tidak berhubungan dengan sumber ("`<extra_id_0>`. Posted by : aditya at : 10:45 AM No comments...").

**Pengamatan:** kelima model menangkap isi dengan benar. Perbedaan yang terlihat hanya pilihan istilah untuk *crowding* dan *usability*. Model yang skornya tinggi (Sahabat, Cendol, Qwen) kebetulan memilih "kerumunan", sama dengan penulis; Gemma memilih "kepadatan", yang secara makna kurang tepat (kerumunan berbeda dari kepadatan). mT5 membiarkan *crowding* dalam bahasa Inggris dan memakai "waktu perjalanan", sehingga skornya turun jauh.

## Contoh 2: skor rendah yang bukan kesalahan terjemahan (`SINTA_0522`, 180 kata)

**Sumber:** TikTok is currently a widely popular social media platform among users and is also a media where various forms of cyberbullying are encountered. [...] a digital forensics phase, consisting of these stages: planning, reconnaissance, collection, transport, examination, identification, analysis, classification, reporting, and presentation. [...] this study achieved a 68.8% match between the initial scenario data and the data retrieved through digital forensics [...]

**Acuan (tulisan penulis):** Berisi satu kalimat pembuka yang tidak ada di versi Inggris ("TikTok merupakan media sosial yang populer digunakan pada masa kini."), memakai "cyberbullying" tanpa diterjemahkan, dan mempertahankan tahapan forensik dalam bahasa Inggris (*planning, reconnaissance, collection, transport...*).

| Model | chrF | Cuplikan hasil |
|---|---|---|
| mT5 | 63,3 | "...berbagai bentuk **cyberbullying** ditemukan"; tahapan: "perencanaan, **rekayasa**, pengumpulan, transportasi..."; "**prosekusi** hukum", "skenario-**senario**", "**disubmisikan** ke fase forensik" |
| Gemma | 60,8 | "...bentuk **perundungan siber (cyberbullying)** ditemui"; "perencanaan, pengintaian (*reconnaissance*), pengumpulan, pengangkutan..." |
| Sahabat-AI | 60,3 | "**perundungan daring**"; "perencanaan, pengintaian, pengumpulan, transportasi..." |
| Qwen | 59,4 | "**perundungan siber (cyberbullying)**"; "...memuat fakta kasus perundungan siber" |
| Cendol | 58,6 | "**penindasan siber**"; "dapat **dituntut** secara hukum"; "menjadi subjek fase forensik digital" |

**Sebelum tuning:** Gemma menerjemahkan isi dengan baik tetapi memberi tanda markdown dan menyertakan istilah Inggris dalam kurung untuk setiap tahap. Cendol hanya menghasilkan "68.8%". mT5 menghasilkan "`<extra_id_0>` - a comparative study of digital evidence..." diikuti tanda `-` berulang.

**Pengamatan:**
1. Terjemahan keempat model (kecuali mT5) benar dan fasih, tetapi **skornya rendah (59–61)** karena penulis menyimpan istilah Inggris (*cyberbullying*, nama tahapan forensik) dan menambah kalimat, sedangkan model menerjemahkannya ("perundungan siber", "pengintaian"). Metrik berbasis kecocokan teks menghukum terjemahan yang benar bila gayanya berbeda dari acuan. Ini keterbatasan evaluasi yang perlu disebut di laporan.
2. Pilihan istilah *cyberbullying* berbeda di tiap model dan belum ada yang sepakat dengan penulis: "perundungan siber", "perundungan daring", "penindasan siber", atau dibiarkan Inggris. "Penindasan siber" (Cendol) terasa paling janggal untuk bahasa akademik. Selaras dengan temuan bootstrap, perbedaan antar-model kecil karena semua mengambil keputusan serupa.
3. Angka terjaga di semua model: 68,8% ditulis "68,8%" dengan koma desimal, sesuai instruksi.
4. mT5 mengandung kesalahan kosakata yang nyata dan tidak ditemukan di model lain: "rekayasa" untuk *reconnaissance*, "prosekusi", "senario", "disubmisikan", "laporkan". Ini sejalan dengan skornya yang paling rendah di seluruh tes.

## Pola umum yang bisa dipakai di laporan

- **Tuning mengubah gaya, bukan kemampuan dasar,** untuk model yang baseline-nya sudah baik (Gemma, Sahabat, Qwen): tanda markdown hilang, istilah teknis seperti *reward* dan *reconnaissance* dipertahankan atau dipasangkan dengan padanan, dan format keluaran seragam.
- **Untuk Cendol dan mT5, tuning mengubah fungsi:** baseline mereka tidak menerjemahkan (keluaran Inggris, atau sampah), jadi hasil tuning sebenarnya adalah mengajari tugas terjemahan.
- **Perbedaan antar-model terlihat di pilihan kosakata,** bukan di struktur kalimat atau kesalahan fatal. Itu sebabnya skor tiga model teratas tidak berbeda signifikan.
- **Skor rendah pada abstrak tertentu sering disebabkan perbedaan gaya penulis (istilah Inggris dipertahankan, kalimat ditambah),** bukan kesalahan model. Saran: sebut ini sebagai keterbatasan dan, bila sempat, lakukan penilaian manusia atas sampel kecil.

## Cara mengambil contoh lain

Semua keluaran per abstrak ada di `prediksi_test.csv` tiap model (kolom `pred_baseline`, `pred_tuning`, `chrF_base`, `chrF_tune`, `abstrak_en`, `abstrak_id`). Lokasi tiap model ada di `Rekap Hasil 5 Model.md`.
