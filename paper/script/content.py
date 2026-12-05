"""Isi paper (draf 1). Bahasa Indonesia, formal.

Penanda di dalam teks:
  {kunci}            sitasi dalam kurung, mis. (Zhu et al., 2024); beberapa: {a; b}
  {n:kunci}          sitasi naratif, mis. Zhu et al. (2024)
  [[G3]] / [[T2]]    rujukan ke Gambar / Tabel (nomor diisi otomatis menurut urutan muncul)
  *teks*             huruf miring (istilah asing pada kemunculan pertama)
Blok: ("h1", judul) ("h2", judul) ("h3", judul) ("p", teks) ("fig", id, berkas, keterangan)
      ("tab", id, keterangan, kolom, baris, catatan) ("pseudo", judul, baris) ("eq", teks, nomor)
"""

JUDUL = ("Machine Translation Abstrak Ilmiah Informatika Inggris–Indonesia dengan Distilasi LLM dan QLoRA: "
         "Perbandingan Lima Model Open-Weight")

PENULIS = ["Zahwa Mayriska Alifia", "Andi Marcella Caya", "I Wayan Satya Dharma Sadhana",
           "Hasna Salsabila", "Marcellius Billy Navyantama"]
AFILIASI = "Kelompok 9, Mata Kuliah Natural Language Processing"

ABSTRAK = [
    ("Latar Belakang",
     "Abstrak ilmiah bidang informatika sebagian besar ditulis dalam bahasa Inggris, sehingga pembaca Indonesia "
     "memerlukan terjemahan yang akurat. Model bahasa besar (*large language model*, LLM) tertutup menerjemahkan dengan baik "
     "tetapi mahal dan tidak dapat dijalankan sendiri, sedangkan model terbuka berukuran kecil masih lemah pada ragam ilmiah. "
     "Data paralel abstrak informatika Inggris–Indonesia yang siap pakai juga belum tersedia."),
    ("Tujuan",
     "Penelitian ini menguji apakah distilasi pengetahuan dari LLM guru ke model open-weight lewat QLoRA menghasilkan "
     "penerjemah abstrak yang layak, dan model mana yang paling efisien."),
    ("Metode",
     "Sebanyak 2.000 abstrak Scopus bidang Computer Science tahun 2022–2025 diterjemahkan oleh guru (Claude). "
     "Lima model (Gemma 4 E4B, Sahabat-AI 8B, Qwen3.5-4B, Cendol-7B, mT5-XL) di-fine-tune dengan QLoRA pada GPU T4 Kaggle, lalu diuji "
     "pada 100 abstrak jurnal SINTA 2 yang acuannya tulisan penulis, memakai BLEU, chrF, dan bootstrap berpasangan."),
    ("Hasil",
     "Tiga model teratas hampir sama pada data tes (BLEU 50,82–51,43; chrF 76,70–77,15) dan tidak berbeda signifikan, "
     "sedangkan Cendol-7B dan mT5-XL signifikan di bawahnya. Kenaikan akibat tuning besar pada data validasi "
     "(+19 sampai +20 BLEU) tetapi kecil pada data tes (+5 sampai +7 BLEU) untuk tiga model teratas."),
    ("Kesimpulan",
     "Tuning dengan data guru terutama menyesuaikan gaya terjemahan ke guru. Gemma 4 E4B menjadi pilihan paling efisien "
     "karena skornya setara dengan yang tertinggi dalam waktu total 3,4 jam."),
]
KATA_KUNCI = ["machine translation", "QLoRA", "distilasi pengetahuan", "abstrak ilmiah", "bahasa Indonesia"]

SECTIONS = [
    # ------------------------------------------------------------------ 1
    ("h1", "Pendahuluan"),
    ("p", "Abstrak adalah bagian artikel yang paling sering dibaca dan sering menjadi satu-satunya bagian yang dibaca penuh sebelum "
          "seseorang memutuskan membuka naskah lengkap. Di bidang informatika, hampir seluruh abstrak internasional berbahasa Inggris. "
          "Bagi mahasiswa, dosen, dan praktisi di Indonesia, hambatan bahasa ini memperlambat penelusuran literatur, "
          "terutama ketika istilah teknis harus dipahami dengan tepat. Terjemahan mesin menawarkan jalan keluar, dan LLM kini "
          "menjadi pendekatan yang paling kuat untuk tugas ini {hendy2023; zhu2024; kocmi2024findings}."),
    ("p", "Masalah muncul ketika terjemahan itu perlu dipakai dalam praktik. LLM tertutup memerlukan biaya per permintaan, "
          "mengharuskan teks dikirim ke pihak ketiga, dan versinya dapat berubah tanpa pemberitahuan. Model open-weight berukuran "
          "3–8 miliar parameter dapat dijalankan sendiri pada satu GPU, tetapi kualitasnya pada ragam ilmiah belum teruji. "
          "LLM juga dapat menghasilkan terjemahan yang tampak fasih tetapi menyimpang dari sumber {guerreiro2023hall}. "
          "Di sisi data, sumber daya terjemahan untuk bahasa Indonesia banyak berfokus pada ragam umum atau tugas lain "
          "{cahyawijaya2021; winata2023}, sehingga pasangan abstrak informatika Inggris–Indonesia yang terstandar belum tersedia."),
    ("p", "Penelitian ini dilatarbelakangi kebutuhan untuk membangun penerjemah abstrak yang ringan, murah, dan dapat dijalankan "
          "mandiri, yang kelak dipakai pada prototipe situs penelusuran literatur. Pendekatan yang kami uji adalah distilasi pengetahuan: "
          "LLM tertutup yang kuat berperan sebagai guru yang menerjemahkan abstrak, lalu model open-weight yang lebih kecil dilatih "
          "meniru terjemahan tersebut {kim2016; hsieh2023; xu2024kd}. Karena memori GPU gratis terbatas, pelatihan dilakukan dengan "
          "QLoRA, yaitu LoRA di atas model yang dikuantisasi 4-bit {hu2022lora; dettmers2023qlora}."),
    ("p", "Penelitian terdahulu telah menunjukkan bahwa fine-tuning LLM dengan sedikit data paralel berkualitas dapat meningkatkan "
          "terjemahan secara berarti {xu2024alma; alves2024tower}, dan model regional untuk bahasa Indonesia telah tersedia "
          "{cahyawijaya2024; ng2025sealion}. Namun, sepengetahuan kami dari penelusuran literatur, belum ada perbandingan beberapa model "
          "open-weight, termasuk model regional Indonesia dan model sekuens-ke-sekuens, pada abstrak informatika yang diuji dengan "
          "acuan tulisan penulis manusia dan uji signifikansi antarmodel. Celah inilah yang diisi penelitian ini."),
    ("p", "Pertanyaan penelitian kami adalah: (1) seberapa besar fine-tuning dengan data hasil distilasi meningkatkan kualitas "
          "terjemahan abstrak pada tiap model; (2) apakah perbedaan kualitas antarmodel signifikan secara statistik; dan "
          "(3) model mana yang paling efisien untuk prototipe. Kontribusi kami ada tiga. Pertama, korpus 2.000 pasang abstrak "
          "Inggris–Indonesia hasil distilasi. Kedua, data tes 100 abstrak jurnal SINTA 2 dengan acuan tulisan penulis yang telah "
          "diperiksa kesetaraannya. Ketiga, perbandingan lima model dengan BLEU, chrF, dan bootstrap berpasangan."),
    ("p", "Sisa makalah disusun sebagai berikut. Bagian 2 meninjau penelitian terkait, Bagian 3 menguraikan data dan metode, "
          "Bagian 4 melaporkan hasil, Bagian 5 membahas temuan dan keterbatasan, dan Bagian 6 menyimpulkan."),

    # ------------------------------------------------------------------ 2
    ("h1", "Penelitian Terkait"),
    ("p", "Kami mengelompokkan penelitian terkait menjadi enam kelompok sesuai komponen penelitian ini; [[T5]] merangkum posisi penelitian ini terhadap penelitian-penelitian tersebut."),
    ("h2", "LLM untuk terjemahan mesin"),
    ("p", "{n:hendy2023} membandingkan model GPT dengan sistem terjemahan komersial dan riset, dan mendapati GPT bersaing untuk "
          "pasangan bahasa bersumber daya tinggi tetapi kurang kuat pada bahasa bersumber daya rendah. {n:zhu2024} menguji beberapa LLM "
          "pada banyak arah terjemahan dan melaporkan hasil empiris serta analisis kemampuan multibahasanya. "
          "Laporan WMT24 menyimpulkan bahwa era LLM telah tiba, namun terjemahan mesin belum terselesaikan {kocmi2024findings}."),
    ("p", "Sejumlah penelitian meningkatkan LLM terbuka melalui fine-tuning. ALMA menunjukkan bahwa penyesuaian dua tahap, "
          "dengan data paralel yang kecil tetapi berkualitas tinggi, sudah cukup untuk meningkatkan terjemahan LLM terbuka {xu2024alma}. "
          "Tower memperluasnya menjadi LLM terbuka untuk tugas terkait terjemahan {alves2024tower}, sedangkan {n:wu2024doc} "
          "mengadaptasi LLM untuk terjemahan tingkat dokumen. {n:xu2024cpo} menunjukkan bahwa pelatihan terawasi dibatasi oleh mutu "
          "acuan, dan mengusulkan optimasi preferensi sebagai pelengkap. Hal terakhir ini relevan dengan penelitian kami karena acuan "
          "yang dipakai sebagai target pelatihan adalah terjemahan guru, bukan terjemahan manusia."),
    ("h2", "Distilasi pengetahuan dan data sintetis"),
    ("p", "{n:kim2016} memperkenalkan distilasi tingkat urutan untuk terjemahan neural, yaitu model murid dilatih pada keluaran model "
          "guru sehingga dapat berukuran jauh lebih kecil. Untuk LLM, {n:hsieh2023} melatih model kecil dengan rasional dari model besar, "
          "dan Self-Instruct memanfaatkan keluaran model sendiri sebagai data instruksi {wang2023selfinstruct}. LIMA menunjukkan bahwa "
          "ribuan contoh terpilih sudah cukup untuk membuat model bersikap sebagai asisten, karena pengetahuan utama diperoleh saat pralatih "
          "{zhou2023lima}. Tinjauan {n:xu2024kd} merangkum algoritma, keterampilan yang didistilasi, dan penerapan vertikal distilasi LLM."),
    ("h2", "Fine-tuning hemat parameter"),
    ("p", "{n:aghajanyan2021} menunjukkan bahwa model pralatih memiliki dimensi intrinsik yang rendah, sehingga pembaruan pada subruang "
          "kecil sudah memadai. LoRA memanfaatkannya dengan menambahkan matriks berperingkat rendah dan membekukan bobot asli {hu2022lora}. "
          "QLoRA menggabungkan LoRA dengan kuantisasi 4-bit NormalFloat, kuantisasi ganda, dan *paged optimizer* sehingga model besar dapat "
          "dilatih pada satu GPU {dettmers2023qlora}. Tinjauan {n:han2024peft} memetakan keluarga metode ini. {n:biderman2024} mendapati "
          "bahwa LoRA mempelajari lebih sedikit daripada fine-tuning penuh pada domain target, tetapi melupakan lebih sedikit pengetahuan "
          "asal, temuan yang penting untuk menafsirkan hasil kami."),
    ("h2", "Terjemahan dan model bahasa untuk bahasa Indonesia"),
    ("p", "IndoNLG menyediakan tolok ukur pembangkitan teks Indonesia, termasuk terjemahan {cahyawijaya2021}. NusaX menyediakan data "
          "paralel sentimen untuk bahasa Indonesia, Inggris, dan sepuluh bahasa daerah {winata2023}. NusaCrowd dan SEACrowd mengumpulkan "
          "sumber daya bahasa Indonesia dan Asia Tenggara dalam satu akses {cahyawijaya2023crowd; lovenia2024}. Pada sisi model, Cendol "
          "adalah keluarga LLM instruksi terbuka untuk bahasa Indonesia dan bahasa daerah {cahyawijaya2024}, dan SEA-LION adalah keluarga "
          "LLM untuk bahasa Asia Tenggara {ng2025sealion}. Sumber daya ini bersifat umum; belum ada yang menargetkan abstrak ilmiah informatika."),
    ("h2", "Terjemahan teks ilmiah dan domain khusus"),
    ("p", "{n:saunders2022} meninjau metode adaptasi domain dan multi-domain pada terjemahan neural. "
          "{n:zheng2024} mengkaji fine-tuning LLM untuk terjemahan domain khusus, sedangkan {n:kleidermacher2025} menilai terjemahan LLM "
          "pada makalah ilmiah lintas bahasa. Penelitian-penelitian ini "
          "tidak mencakup pasangan Inggris–Indonesia pada abstrak informatika."),
    ("h2", "Metrik evaluasi dan uji statistik"),
    ("p", "BLEU mengukur kecocokan *n*-gram kata {papineni2002}, dan sacreBLEU menstandarkan pelaporannya {post2018}. chrF mengukur "
          "kecocokan *n*-gram karakter sehingga lebih toleran pada bentuk kata {popovic2017}. Metrik neural seperti COMET-22 dan xCOMET "
          "berkorelasi lebih baik dengan penilaian manusia {rei2022comet; guerreiro2024xcomet}, dan hasil bersama WMT menyarankan agar "
          "BLEU tidak lagi dipakai sendirian {freitag2022; kocmi2021}. Kualitas acuan pun memengaruhi seluruh metrik {freitag2023}. "
          "Penilaian oleh LLM juga dikaji sebagai alternatif {kocmi2023}. Untuk menguji apakah selisih skor berarti, "
          "{n:koehn2004} mengusulkan *bootstrap resampling*, yang kami pakai secara berpasangan."),
    ("tab", "T5", "Ringkasan penelitian terkait dan posisi penelitian ini.",
     ["Penelitian", "Fokus", "Perbedaan dengan penelitian ini"],
     [["{xu2024alma}", "Fine-tuning dua tahap LLM terbuka untuk terjemahan", "Bukan pasangan Inggris–Indonesia; bukan abstrak ilmiah"],
      ["{alves2024tower}", "LLM terbuka untuk tugas terkait terjemahan", "Cakupan bahasa tidak termasuk Indonesia (setahu kami); bukan domain ilmiah"],
      ["{cahyawijaya2024}", "LLM instruksi untuk bahasa Indonesia dan daerah", "Evaluasi umum; tidak menguji abstrak informatika"],
      ["{cahyawijaya2021}", "Tolok ukur NLG Indonesia, termasuk terjemahan", "Bukan teks ilmiah; tidak membandingkan LLM modern"],
      ["{kim2016}", "Distilasi tingkat urutan untuk terjemahan neural", "Model terjemahan kecil, bukan LLM; bukan bahasa Indonesia"],
      ["{zheng2024}", "Fine-tuning LLM untuk terjemahan domain khusus", "Bukan pasangan Inggris–Indonesia"],
      ["{kleidermacher2025}", "Penilaian terjemahan LLM pada makalah ilmiah", "Berfokus pada penilaian; tidak membandingkan model terbuka hasil distilasi"],
      ["Penelitian ini", "Distilasi + QLoRA, lima model open-weight, abstrak informatika EN→ID", "Acuan tes tulisan penulis dan uji signifikansi antarmodel"]],
     None),

    # ------------------------------------------------------------------ 3
    ("h1", "Metode"),
    ("p", "Bagian ini menguraikan data yang dipakai dan metodologi penelitian. Subbab Material menjelaskan korpus latih hasil distilasi "
          "dan data tes yang netral, sedangkan subbab Metodologi menjelaskan alur penelitian, kelima model, konfigurasi QLoRA, prompt, "
          "dan prosedur evaluasi."),
    ("h2", "Material"),
    ("h3", "Korpus latih dari Scopus"),
    ("p", "Sumber data latih adalah abstrak artikel jurnal berbahasa Inggris bidang Computer Science yang terbit pada 2022–2025 "
          "di Scopus. Jurnal yang juga dicap bidang non-teknologi (misalnya medis, sosial, atau kimia) dikeluarkan, sedangkan jurnal "
          "yang juga dicap Engineering, Mathematics, atau Decision Sciences dipertahankan. Setelah penyaringan terdapat 583.939 artikel. "
          "Dari populasi ini kami mengambil sampel acak seragam per tahun (650 per tahun, total 2.600 abstrak) dengan batas 20 abstrak per jurnal "
          "agar tidak didominasi satu penerbit, lalu menyaring abstrak yang panjangnya di luar 80–400 kata. Dari sampel itu 2.000 abstrak "
          "(500 per tahun) diterjemahkan dan menjadi korpus; sisanya disimpan sebagai cadangan pengganti. Korpus dibagi acak (*seed* 42) "
          "menjadi 1.800 abstrak latih dan 200 abstrak validasi; keduanya memuat 565 dan 154 jurnal berbeda ([[T1]])."),
    ("h3", "Terjemahan guru dan pengendalian mutu"),
    ("p", "Terjemahan Inggris→Indonesia dibuat oleh model Claude (Anthropic) sebagai guru, per abstrak utuh, dengan satu prompt yang sama: "
          "ragam ilmiah formal, istilah teknis yang lazim dibiarkan berbahasa Inggris, angka dan nama metode dipertahankan, dan desimal ditulis "
          "dengan koma. Glosarium istilah dijaga konsisten (misalnya *performance* → kinerja, *image* → citra, *noise* → derau, "
          "*error* → galat). Setiap batch 100 abstrak melewati pemeriksaan otomatis: pasangan lengkap, angka di sumber muncul "
          "di terjemahan, rasio panjang wajar, dan teks terdeteksi berbahasa Indonesia. Abstrak yang ternyata bukan abstrak (misalnya pemberitahuan "
          "penarikan artikel), terpotong, atau kehilangan rumus diganti dengan abstrak cadangan; sebanyak 17 abstrak diganti dengan cara ini. "
          "Rasio jumlah kata Indonesia terhadap Inggris pada korpus latih rata-rata 0,92 (rentang 0,70–1,17). "
          "Versi model Claude tercatat untuk sebagian batch saja; hal ini dibahas pada bagian keterbatasan."),
    ("h3", "Data tes dari jurnal SINTA 2"),
    ("p", "Acuan tes harus netral: bila acuan dibuat oleh guru, guru dan murid yang meniru guru otomatis diuntungkan. Karena itu data tes "
          "memakai pasangan abstrak dwibahasa dari jurnal terakreditasi SINTA 2, dengan sisi Indonesia yang ditulis penulis artikel. "
          "Jurnal SINTA 1 bidang informatika yang kami periksa hanya memuat abstrak berbahasa Inggris, sehingga tidak dapat dipakai. "
          "Tiga jurnal dipilih: JTIIK (Universitas Brawijaya), JNTETI (UGM), dan RESTI (IAII). Abstrak dipanen lewat OAI-PMH "
          "dan menghasilkan 780 pasangan dwibahasa tahun 2022–2025, dengan 712 lolos pemeriksaan otomatis (kedua sisi ada, panjang 80–400 kata, "
          "rasio panjang wajar, angka sumber muncul di acuan, tidak tumpang tindih dengan data latih). Dari 125 pasangan yang diperiksa satu "
          "per satu, 82 dinilai layak, 20 layak dengan catatan, dan 23 tidak layak (kalimat hilang atau bertambah di salah satu sisi, angka "
          "berbeda, teks rusak, atau acuan hasil mesin). Data tes akhir terdiri atas 100 abstrak: JTIIK 50, JNTETI 37, RESTI 13, dengan "
          "27, 25, 24, dan 24 abstrak untuk tahun 2022 sampai 2025 ([[G2]]). Acuan Indonesia tidak diubah sama sekali. "
          "Pemeriksaan kesetaraan ini dilakukan oleh Claude, bukan penutur manusia, dan dicatat sebagai keterbatasan."),
    ("fig", "G2", "G2_corong_data_tes.png", "Penyaringan data tes dari 780 pasangan dwibahasa SINTA 2 menjadi 100 abstrak."),
    ("tab", "T1", "Statistik dataset (panjang dalam jumlah kata per abstrak).",
     ["Bagian", "Jumlah", "Rata-rata kata EN", "Rata-rata kata ID", "Rentang kata EN", "Jurnal"],
     [["Latih (Scopus)", "1.800", "194,4", "179,5", "80–395", "565"],
      ["Validasi (Scopus)", "200", "191,3", "177,4", "81–390", "154"],
      ["Tes (SINTA 2)", "100", "235,2", "212,6", "83–384", "3"]],
     "Sumber: perhitungan penulis dari berkas data akhir."),
    ("h2", "Metodologi"),
    ("h3", "Alur penelitian"),
    ("p", "Alur penelitian ditunjukkan pada [[G1]]. Abstrak Scopus disampel, diterjemahkan guru, diperiksa mutunya, lalu dibagi menjadi data latih dan "
          "validasi. Kelima model dilatih dengan QLoRA pada data yang sama, kemudian dievaluasi sebelum dan sesudah tuning pada data validasi "
          "dan data tes SINTA, dan perbedaan antarmodel diuji dengan bootstrap berpasangan."),
    ("fig", "G1", "G1_alur_penelitian.png", "Alur penelitian, dari pengumpulan data hingga uji signifikansi antarmodel."),
    ("h3", "Lima model open-weight"),
    ("p", "Kami membandingkan lima model open-weight yang mewakili empat kelompok: LLM multibahasa terbaru (Qwen3.5-4B dan Gemma 4 E4B, "
          "kelanjutan keluarga Qwen {yang2025qwen3} dan Gemma {gemma2025}), model yang dilatih lanjut untuk bahasa Indonesia "
          "(Cendol-LLaMA2-7B-Instruct {cahyawijaya2024} dan Sahabat-AI 8B yang berbasis Llama 3 {grattafiori2024llama3}), dan satu model "
          "sekuens-ke-sekuens (mT5-XL {xue2021mt5}) sebagai pembanding arsitektur encoder–decoder. Kami memakai istilah open-weight karena bobot "
          "tersedia tetapi data latih umumnya tidak dipublikasikan. Sahabat-AI 8B sedikit lebih besar daripada keempat model lain, "
          "sehingga perbandingan ukuran perlu dibaca hati-hati ([[T2]])."),
    ("tab", "T2", "Lima model dan konfigurasi QLoRA. LR = laju belajar; r = peringkat LoRA.",
     ["Model", "Parameter", "Arsitektur", "Pengembang (rilis)", "LR", "r", "Presisi"],
     [["Qwen3.5-4B", "4 miliar", "Decoder-only", "Alibaba (Maret 2026)", "2e-4", "16", "fp32"],
      ["Gemma 4 E4B", "≈4 miliar efektif", "Decoder-only", "Google (April 2026)", "2e-4", "16", "fp16"],
      ["Cendol-LLaMA2-7B", "7 miliar", "Decoder-only", "IndoNLP (2024)", "2e-4", "16", "fp16"],
      ["Sahabat-AI 8B", "8 miliar", "Decoder-only (Llama 3)", "GoTo dan Indosat (2024)", "2e-4", "16", "fp16"],
      ["mT5-XL", "≈3,7 miliar", "Encoder–decoder", "Google (2021)", "5e-4", "32", "fp32"]],
     "Presisi adalah presisi komputasi; bobot dasar dimuat 4-bit NF4 pada semuanya."),
    ("h3", "Konfigurasi QLoRA"),
    ("p", "Semua model dimuat dalam kuantisasi 4-bit NF4 dengan kuantisasi ganda, lalu adapter LoRA (α = 2r, dropout 0,05) dipasang pada "
          "seluruh proyeksi linear lapisan perhatian dan jaringan maju. Pelatihan berlangsung 2 epoch dengan ukuran batch efektif 16, jadwal "
          "laju belajar kosinus dengan pemanasan 5%, dan optimizer *paged AdamW* 8-bit. Loss hanya dihitung pada bagian terjemahan. Loss validasi "
          "dihitung tiap setengah epoch (56 langkah), dan checkpoint dengan loss validasi terendah dipakai; hasilnya jatuh pada langkah 224–226 "
          "untuk kelima model. Panjang masukan maksimum disesuaikan dengan panjang token tiap model (832–2.048 token) agar tidak ada pasangan "
          "terpotong. Model Qwen3.5-4B harus dijalankan pada presisi fp32 karena fp16 menghasilkan gradien NaN, sedangkan Gemma 4 E4B dibagi "
          "ke dua GPU. Seluruh pelatihan memakai GPU NVIDIA T4 di Kaggle."),
    ("h3", "Prompt penerjemahan"),
    ("p", "Instruksi yang sama dipakai untuk kelima model, baik sebelum maupun sesudah tuning: \"Terjemahkan abstrak ilmiah bidang informatika "
          "berikut ke bahasa Indonesia baku dengan ragam ilmiah formal. Istilah teknis yang lazim dalam bahasa Inggris boleh dipertahankan. "
          "Pertahankan semua angka, singkatan, nama metode, dan nama dataset; desimal ditulis dengan koma. Keluarkan hanya terjemahannya.\" "
          "Model berbasis percakapan memakai *chat template* bawaan; Cendol memakai format instruksi teks; mT5 memakai awalan "
          "\"translate English to Indonesian:\"."),
    ("h3", "Evaluasi"),
    ("p", "Keluaran dibangkitkan secara deterministik (*greedy*, penalti pengulangan 1,05). Skor model sebelum tuning diperoleh dari model yang sama dengan "
          "adapter dimatikan, sehingga tidak ada pemuatan ulang. Kami melaporkan BLEU dan chrF tingkat korpus memakai sacreBLEU dengan pengaturan "
          "bawaan {post2018}, pada data validasi (acuan: guru) dan data tes (acuan: penulis). Skor tes adalah hasil utama karena acuannya netral. "
          "Untuk menguji perbedaan antarmodel, kami melakukan *bootstrap* berpasangan {koehn2004}: pada tiap dari 2.000 resampel "
          "(abstrak diambil dengan pengembalian, *seed* 42), selisih chrF rata-rata per abstrak dan selisih BLEU korpus antara dua model dihitung pada "
          "abstrak yang sama. Selisih disebut signifikan bila interval persentil 95% tidak memuat nol. [[ALG1]] merangkum prosedurnya."),
    ("pseudo", "Algoritma 1. Pelatihan dan evaluasi per model",
     ["masukan: D_latih (1.800), D_val (200), D_tes (100), model M",
      "muat M dalam 4-bit NF4; pasang adapter LoRA",
      "skor_val_sebelum ← EVAL(M dengan adapter dimatikan, D_val)",
      "skor_tes_sebelum ← EVAL(M dengan adapter dimatikan, D_tes)",
      "untuk epoch = 1 .. 2 lakukan",
      "    latih adapter pada D_latih (loss hanya pada token terjemahan)",
      "    tiap 56 langkah: hitung loss validasi, simpan checkpoint terbaik",
      "pakai checkpoint dengan loss validasi terendah",
      "skor_val_sesudah, skor_tes_sesudah ← EVAL(M dengan adapter, D_val / D_tes)",
      "untuk setiap pasangan model (A, B), ulangi 2.000 kali:",
      "    ambil indeks abstrak tes dengan pengembalian",
      "    simpan selisih chrF dan BLEU (A − B)",
      "signifikan jika interval persentil 95% selisih tidak memuat nol"]),

    # ------------------------------------------------------------------ 4
    ("h1", "Hasil"),
    ("h2", "Mekanisme eksperimen"),
    ("p", "Kelima model dilatih dengan notebook yang sama (hanya konfigurasi pada [[T2]] yang berbeda), masing-masing dijalankan oleh satu "
          "anggota kelompok di Kaggle dengan GPU T4. Waktu total mencakup pengukuran baseline, pelatihan, evaluasi validasi, dan pengujian "
          "pada data tes. Gemma 4 E4B memerlukan 3,4 jam (pelatihan 117 menit), mT5-XL 4,7 jam (225 menit), Sahabat-AI 8B 6,4 jam (254 menit), "
          "Cendol-7B 6,6 jam (251 menit), dan Qwen3.5-4B 10,4 jam (493 menit)."),
    ("h2", "Analisis data eksploratif"),
    ("p", "[[G3]] memperlihatkan sebaran panjang abstrak. Abstrak latih dan validasi sangat mirip: rata-rata sekitar 191–194 kata Inggris dan 177–180 "
          "kata Indonesia, dengan terjemahan sekitar 8% lebih pendek daripada sumber. Abstrak tes lebih panjang (rata-rata 235 kata Inggris dan 213 kata "
          "Indonesia, sekitar 10,6 kalimat dibandingkan 8,5 kalimat pada data latih), sehingga tes memberi beban yang sedikit lebih berat. Dari sisi "
          "sebaran waktu dan sumber ([[G4]]), korpus Scopus seimbang 500 abstrak per tahun, sedangkan data tes didominasi JTIIK (50 dari 100) "
          "dan hanya memuat 1 abstrak RESTI untuk 2024 serta tidak ada untuk 2025."),
    ("fig", "G3", "G3_panjang_abstrak.png", "Distribusi panjang abstrak (kata) pada data latih, validasi, dan tes. Garis putus-putus menandai rata-rata."),
    ("fig", "G4", "G4_per_tahun_jurnal.png", "Sebaran abstrak per tahun terbit pada korpus Scopus (a) dan per tahun serta jurnal pada data tes (b)."),
    ("h2", "Kurva pelatihan"),
    ("p", "Loss validasi menurun pada kelima model dan mendatar menjelang akhir epoch kedua ([[G5]]): Gemma 0,204→0,191, Sahabat-AI 0,197→0,173, "
          "Qwen 0,259→0,235, Cendol 0,248→0,202, dan mT5 0,664→0,449. Karena tiap model memakai *tokenizer* berbeda, nilai loss tidak "
          "dapat dibandingkan antarmodel; kurva hanya dipakai untuk memeriksa bahwa pelatihan stabil dan tidak berlebih."),
    ("fig", "G5", "G5_kurva_eval_loss.png", "Loss validasi lima model selama dua epoch pelatihan."),
    ("h2", "Perbandingan model"),
    ("p", "[[T3]] merangkum skor kelima model. Pada data tes, Gemma 4 E4B tertinggi (BLEU 51,43; chrF 77,15), diikuti Sahabat-AI 8B "
          "(51,06; 76,81) dan Qwen3.5-4B (50,82; 76,70). Cendol-7B (47,33; 74,67) dan mT5-XL (44,57; 72,57) berada di bawahnya. "
          "Urutan pada data validasi berbeda sedikit: Gemma, Qwen, Sahabat, Cendol, mT5, tetapi Cendol dan mT5 tetap di dua posisi terbawah."),
    ("tab", "T3", "Comparison Method: BLEU dan chrF sebelum → sesudah tuning pada data validasi dan data tes, serta waktu total.",
     ["No", "Model", "BLEU val", "chrF val", "BLEU tes", "chrF tes", "Waktu (jam)"],
     [["1", "Gemma 4 E4B", "54,24 → 73,47", "82,39 → 88,17", "45,19 → 51,43", "76,14 → 77,15", "3,4"],
      ["2", "Sahabat-AI 8B", "50,91 → 70,93", "76,45 → 87,03", "46,41 → 51,06", "73,78 → 76,81", "6,4"],
      ["3", "Qwen3.5-4B", "52,57 → 71,81", "78,93 → 87,31", "43,55 → 50,82", "73,23 → 76,70", "10,4"],
      ["4", "Cendol-7B", "1,29 → 64,96", "16,66 → 83,86", "0,16 → 47,33", "11,21 → 74,67", "6,6"],
      ["5", "mT5-XL", "0,30 → 55,80", "5,65 → 79,19", "0,41 → 44,57", "7,66 → 72,57", "4,7"]],
     "Nilai kiri sebelum tuning, kanan sesudah tuning. Val: acuan guru (200 abstrak). Tes: acuan penulis (100 abstrak SINTA 2)."),
    ("p", "Kenaikan akibat tuning sangat berbeda antara kedua data. Pada validasi, tiga model teratas naik sekitar 19–20 BLEU "
          "(Gemma +19,23; Qwen +19,24; Sahabat +20,02). Pada tes, kenaikannya jauh lebih kecil: Gemma +6,24 BLEU dan +1,01 chrF, Sahabat-AI "
          "+4,65 BLEU dan +3,03 chrF, Qwen +7,27 BLEU dan +3,47 chrF ([[G6]], [[G7]]). Pada Gemma hanya 61 dari 100 abstrak tes yang chrF-nya "
          "membaik, sedangkan pada Sahabat-AI dan Qwen masing-masing 86 dan 87. Baseline Cendol dan mT5 hampir nol (BLEU 0,16 dan 0,41) sehingga "
          "kenaikan +47 dan +44 BLEU tidak mencerminkan peningkatan kualitas, melainkan perolehan kemampuan menerjemahkan dari nol."),
    ("fig", "G6", "G6_skor_tes_sebelum_sesudah.png", "BLEU (a) dan chrF (b) pada data tes sebelum dan sesudah tuning."),
    ("fig", "G7", "G7_skor_val_vs_tes.png", "Skor setelah tuning pada data validasi (acuan guru) dan data tes (acuan penulis)."),
    ("h2", "Uji signifikansi"),
    ("p", "[[T4]] dan [[G8]] menunjukkan hasil bootstrap berpasangan. Gemma, Sahabat-AI, dan Qwen tidak berbeda signifikan satu sama lain pada BLEU "
          "maupun chrF; selisih terbesar (Gemma dan Qwen) adalah +0,61 BLEU dengan interval −0,12 sampai 1,38, dan +0,39 chrF dengan interval "
          "−0,01 sampai 0,80. Ketiganya signifikan di atas Cendol (selisih 3,48–4,09 BLEU), dan Cendol signifikan di atas mT5 (+2,84 BLEU; "
          "+2,12 chrF)."),
    ("tab", "T4", "Bootstrap berpasangan pada data tes (selisih A − B; 2.000 resampel; interval 95%). Tanda * menandai selisih signifikan.",
     ["Model A", "Model B", "Selisih BLEU (interval)", "Selisih chrF (interval)", "A lebih baik (abstrak)"],
     [["Gemma", "Sahabat-AI", "+0,37 (−0,32; 1,06)", "+0,25 (−0,19; 0,68)", "59"],
      ["Gemma", "Qwen", "+0,61 (−0,12; 1,38)", "+0,39 (−0,01; 0,80)", "59"],
      ["Gemma", "Cendol", "+4,09* (3,17; 5,05)", "+2,35* (1,81; 2,87)", "83"],
      ["Gemma", "mT5", "+6,93* (5,78; 8,07)", "+4,47* (3,71; 5,21)", "88"],
      ["Sahabat-AI", "Qwen", "+0,24 (−0,40; 0,89)", "+0,14 (−0,26; 0,55)", "52"],
      ["Sahabat-AI", "Cendol", "+3,72* (2,92; 4,60)", "+2,10* (1,57; 2,60)", "86"],
      ["Sahabat-AI", "mT5", "+6,56* (5,36; 7,74)", "+4,22* (3,43; 4,98)", "88"],
      ["Qwen", "Cendol", "+3,48* (2,57; 4,36)", "+1,96* (1,47; 2,43)", "82"],
      ["Qwen", "mT5", "+6,32* (5,06; 7,58)", "+4,08* (3,24; 4,87)", "87"],
      ["Cendol", "mT5", "+2,84* (1,77; 4,09)", "+2,12* (1,32; 2,91)", "70"]],
     None),
    ("fig", "G8", "G8_bootstrap_berpasangan.png", "Selisih BLEU (a) dan chrF (b) antarmodel pada data tes; bintang menandai selisih signifikan."),
    ("h2", "Hasil kualitatif"),
    ("p", "[[G10]] membandingkan terjemahan kalimat kedua abstrak SINTA_0564 (83 kata). Kelima model menangkap isi dengan benar. Perbedaan terlihat pada "
          "pilihan istilah: Sahabat-AI dan Cendol memakai \"kerumunan\" atau \"bergerombol\" yang dekat dengan acuan, Qwen membiarkan *swarming* dalam bahasa Inggris, Gemma memilih \"kepadatan\" "
          "yang maknanya kurang tepat untuk *crowding*, dan mT5 membiarkan *crowding* dalam bahasa Inggris serta memakai \"waktu perjalanan\". Skor chrF kalimat ini 71,2 pada mT5 dan 83,3–86,6 pada keempat model lain. "
          "Contoh kedua, SINTA_0522 (180 kata), memperlihatkan sisi lain. Keempat model selain mT5 menerjemahkan dengan benar dan fasih, tetapi "
          "chrF abstrak itu hanya 58,6–60,8 karena penulis mempertahankan istilah Inggris (*cyberbullying* dan nama tahapan forensik "
          "seperti *reconnaissance*) dan menambahkan satu kalimat pembuka yang tidak ada pada versi Inggris, sedangkan model menerjemahkan "
          "istilah tersebut menjadi \"perundungan siber\" atau \"pengintaian\". mT5 menghasilkan kesalahan kosakata yang nyata "
          "(misalnya \"rekayasa\" untuk *reconnaissance*, \"prosekusi\", dan \"senario\"), yang tidak muncul pada model lain."),
    ("fig", "G10", "G10_contoh_kualitatif.png", "Contoh kualitatif pada abstrak SINTA_0564: sumber, acuan penulis, dan keluaran lima model."),

    # ------------------------------------------------------------------ 5
    ("h1", "Pembahasan"),
    ("h2", "Tuning menyesuaikan gaya ke guru"),
    ("p", "Temuan paling jelas adalah celah antara validasi dan tes. Pada validasi, acuannya adalah terjemahan guru, sehingga skor mengukur "
          "kedekatan dengan gaya guru; model naik sekitar 19–20 BLEU. Pada tes yang acuannya tulisan penulis, kenaikan hanya 5–7 BLEU dan, "
          "untuk Gemma, 1,01 chrF. Sebelum tuning, Gemma menulis rumus dengan LaTeX dan memakai \"diskonto\" atau \"imbalan\", sedangkan "
          "Sahabat-AI memakai \"penghargaan\", \"kesalahan\", dan \"tindakan\"; sesudah tuning keduanya mengikuti guru (\"reward\", \"galat\"). Dengan kata lain, "
          "sebagian besar kenaikan adalah penyesuaian format dan pilihan istilah, bukan peningkatan kemampuan dasar. Hal ini sejalan dengan "
          "hipotesis LIMA bahwa pengetahuan utama sudah ada sejak pralatih dan penyesuaian lanjutan terutama mengatur gaya keluaran {zhou2023lima}, "
          "serta dengan temuan bahwa LoRA mengubah model lebih sedikit daripada fine-tuning penuh {biderman2024}. Bagi aplikasi, ini kabar baik "
          "sekaligus pembatas: gaya yang konsisten dengan glosarium tercapai, tetapi kualitas dasar tetap ditentukan oleh model pralatih."),
    ("h2", "Baseline Cendol dan mT5 tidak bermakna"),
    ("p", "Sebelum tuning, Cendol-7B menghasilkan rata-rata sekitar 38 kata per abstrak tes (acuan 213) dengan isi yang melenceng atau masih berbahasa "
          "Inggris, dan mT5-XL hanya mengeluarkan penanda *span* (`<extra_id_0>`) karena merupakan model pralatih mentah. Kenaikan +47 dan +44 BLEU "
          "pada kedua model tidak boleh dibaca sebagai \"tuning sangat efektif\"; yang dapat dibandingkan adalah skor akhirnya. Pada skor akhir pun, "
          "Cendol dan mT5 signifikan di bawah tiga model teratas, sehingga pada kondisi ini model dengan kemampuan multibahasa yang lebih "
          "luas dan lebih baru lebih unggul daripada model regional yang lebih lama atau arsitektur sekuens-ke-sekuens. Dugaan ini perlu diuji "
          "pada data lebih besar sebelum dijadikan klaim umum."),
    ("h2", "Keterbatasan metrik berbasis string"),
    ("p", "Contoh SINTA_0522 menunjukkan bahwa BLEU dan chrF menghukum terjemahan yang benar bila gayanya berbeda dari satu acuan. Gejala ini sudah "
          "dibahas pada literatur: kualitas acuan memengaruhi semua metrik {freitag2023}, dan BLEU sendirian tidak lagi dianjurkan untuk menilai sistem "
          "yang baik {freitag2022; kocmi2021}. Metrik neural seperti COMET-22 dan xCOMET dapat memberikan sinyal yang lebih sejalan dengan penilaian "
          "manusia, termasuk penandaan kesalahan per rentang kata {rei2022comet; guerreiro2024xcomet}, dan LLM sebagai penilai merupakan alternatif "
          "yang sedang berkembang {kocmi2023}. Penelitian ini belum memakai satu pun dari itu, sehingga selisih kecil antara tiga model teratas "
          "dapat saja menyembunyikan perbedaan mutu yang nyata. Penilaian manusia atas sampel kecil juga diperlukan, terutama karena terjemahan "
          "LLM dapat fasih tetapi menyimpang dari sumber {guerreiro2023hall}."),
    ("h2", "Efisiensi dan pemilihan model untuk prototipe"),
    ("p", "Gemma 4 E4B memiliki skor tes tertinggi dengan waktu total terpendek (3,4 jam), sedangkan Qwen3.5-4B memerlukan hampir tiga kali "
          "lebih lama dengan skor yang tidak lebih tinggi ([[G9]]). Perbedaan waktu ini sebagian besar merupakan faktor implementasi, bukan sifat bawaan "
          "model: Qwen harus dijalankan pada fp32 dan kernel *linear attention*-nya tidak terpasang, dan Sahabat-AI memiliki konfigurasi bawaan "
          "*use_cache* yang dimatikan sehingga harus diaktifkan secara eksplisit saat pembangkitan (sekitar 12–18 kali lebih cepat). Waktu juga "
          "diukur pada GPU T4 yang dibagi lewat antrean Kaggle, dan kecepatan inferensi per abstrak belum diukur terpisah. Dengan "
          "catatan itu, mengingat tiga model teratas tidak dapat dibedakan secara statistik, Gemma 4 E4B adalah kandidat yang rasional untuk prototipe "
          "karena kualitasnya setara dengan yang tertinggi dengan biaya pelatihan terendah."),
    ("fig", "G9", "G9_skor_vs_waktu.png", "Skor tes sesudah tuning terhadap waktu total di Kaggle."),
    ("h2", "Keterbatasan"),
    ("p", "Pertama, data tes hanya 100 abstrak dari tiga jurnal nasional, sehingga interval bootstrap lebar dan hasil belum tentu "
          "berlaku untuk gaya penulisan lain. Kedua, sisi Inggris pada jurnal SINTA umumnya terjemahan penulis dari versi Indonesia, jadi arah "
          "asli datanya Indonesia→Inggris, berlawanan dengan arah yang diuji; acuan Indonesia tetap tulisan manusia sehingga netral antarmodel. "
          "Ketiga, kesetaraan pasangan tes diperiksa oleh Claude, bukan penutur manusia, dan validasi pakar atas terjemahan guru yang direncanakan "
          "belum dilaksanakan. Keempat, versi Claude yang menerjemahkan batch 01–07 dan 13–20 tidak tercatat, sehingga mutu guru dapat tidak seragam. "
          "Kelima, tiap model hanya dilatih satu kali (satu *seed*), jadi variasi antarpelatihan tidak diketahui. Keenam, tidak ada COMET atau penilaian "
          "manusia. Untuk mengatasinya, penelitian lanjutan dapat memakai metrik neural dan LLM sebagai penilai {rei2022comet; guerreiro2024xcomet; kocmi2023}, "
          "data paralel yang lebih besar dan lebih beragam sebagaimana diulas pada adaptasi domain {saunders2022}, serta optimasi preferensi "
          "untuk melampaui mutu acuan {xu2024cpo}. Terakhir, abstrak Scopus berasal dari Elsevier; paper ini hanya menampilkan potongan pendek dan statistik, "
          "bukan korpus lengkap."),

    # ------------------------------------------------------------------ 6
    ("h1", "Kesimpulan"),
    ("p", "Penelitian ini menguji distilasi LLM guru ke lima model open-weight lewat QLoRA untuk menerjemahkan abstrak informatika "
          "Inggris→Indonesia. Jawaban atas pertanyaan penelitian adalah sebagai berikut. Pertama, tuning menaikkan skor pada semua model, "
          "tetapi pada data tes yang netral kenaikannya hanya 5–7 BLEU untuk tiga model teratas, dibandingkan 19–20 BLEU pada validasi, sehingga "
          "sebagian besar kenaikan adalah penyesuaian gaya ke guru. Kedua, Gemma 4 E4B, Sahabat-AI 8B, dan Qwen3.5-4B tidak berbeda signifikan, "
          "sedangkan Cendol-7B dan mT5-XL signifikan di bawahnya. Ketiga, Gemma 4 E4B paling efisien dengan waktu total 3,4 jam, dan menjadi "
          "rekomendasi untuk prototipe situs penelusuran literatur."),
    ("p", "Pekerjaan lanjutan meliputi pengukuran kecepatan inferensi dan pembangunan prototipe situs, evaluasi dengan COMET dan penilaian manusia pada "
          "sampel kecil, pelatihan berulang dengan beberapa *seed*, penambahan data latih dan variasi sumber tes, serta validasi pakar atas terjemahan guru."),
]
