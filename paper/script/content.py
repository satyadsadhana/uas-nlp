"""Isi paper, revisi Progress 3 (feedback dosen + data tes 200 abstrak). Bahasa Indonesia, formal.

Dasar teks: tab "Salinan Rapi" di Google Docs (versi kelompok), ditambah draf di revisi_progress3/BAHAN_REVISI.md.
Angka tes diambil dari hasil/rekap_uji200.csv dan hasil/bootstrap_uji200.csv (200 abstrak SINTA 2).

Penanda di dalam teks:
  {kunci}            sitasi dalam kurung, mis. (Zhu et al., 2024); beberapa: {a; b}
  {n:kunci}          sitasi naratif, mis. Zhu et al. (2024)
  [[G3]] / [[T2]]    rujukan ke Gambar / Tabel (nomor diisi otomatis menurut urutan muncul)
  *teks*             huruf miring; **teks** huruf tebal
Blok: ("h1", judul) ("h2", judul) ("h3", judul) ("p", teks) ("fig", id, berkas, keterangan)
      ("tab", id, keterangan, kolom, baris, catatan)
"""
from pathlib import Path

import pandas as pd

_UAS = Path(__file__).resolve().parents[2]
_MODEL = ["Gemma 4 E4B", "Sahabat-AI 8B", "Qwen3.5-4B", "Cendol-7B", "mT5-XL"]
_PENDEK = {"Gemma 4 E4B": "Gemma", "Sahabat-AI 8B": "Sahabat-AI", "Qwen3.5-4B": "Qwen", "Cendol-7B": "Cendol",
           "mT5-XL": "mT5"}
_JAM = {"Gemma 4 E4B": "3,4", "Sahabat-AI 8B": "6,4", "Qwen3.5-4B": "10,4", "Cendol-7B": "6,6", "mT5-XL": "4,7"}


def _k(x, d=2):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


def _tanda(x):
    return ("+" if x > 0 else "") + _k(x)


_rk = pd.read_csv(_UAS / "hasil/rekap_skor.csv").set_index("model")       # validasi (run training)
_u = pd.read_csv(_UAS / "hasil/rekap_uji200.csv").set_index("model")      # tes 200 abstrak
_rg = pd.read_csv(_UAS / "hasil/rouge_skor.csv").set_index("model")       # ROUGE validasi
_bt = pd.read_csv(_UAS / "hasil/bootstrap_uji200.csv")

_val_sebelum = {"Gemma 4 E4B": (54.24, 82.39), "Sahabat-AI 8B": (50.91, 76.45), "Qwen3.5-4B": (52.57, 78.93),
                "Cendol-7B": (1.29, 16.66), "mT5-XL": (0.30, 5.65)}  # hasil/<model>/skor.csv

BARIS_T_SKOR = [[str(i + 1), m,
                 f"{_k(_val_sebelum[m][0])} → {_k(_rk.loc[m, 'val_BLEU'])}",
                 f"{_k(_val_sebelum[m][1])} → {_k(_rk.loc[m, 'val_chrF'])}",
                 f"{_k(_u.loc[m, 'BLEU_sebelum'])} → {_k(_u.loc[m, 'BLEU_sesudah'])}",
                 f"{_k(_u.loc[m, 'chrF_sebelum'])} → {_k(_u.loc[m, 'chrF_sesudah'])}", _JAM[m]]
                for i, m in enumerate(_MODEL)]
BARIS_T_ROUGE = [[m] + [f"{_k(_u.loc[m, f'{r}_sebelum'])} → {_k(_u.loc[m, f'{r}_sesudah'])}" for r in ("R1", "R2", "RL")]
                 + [f"{_k(_rg.loc[m, 'val_RL_sebelum'])} → {_k(_rg.loc[m, 'val_RL_sesudah'])}"]
                 for m in _MODEL]


def _sel(r, met):
    bintang = "*" if r[f"{met}_signifikan"] == "ya" else ""
    return f"{_tanda(r[f'selisih_{met}'])}{bintang} ({_k(r[f'{met}_CI_bawah'])}; {_k(r[f'{met}_CI_atas'])})"


BARIS_T_BOOT = [[_PENDEK[r.model_A], _PENDEK[r.model_B], _sel(r, "BLEU"), _sel(r, "chrF"), _sel(r, "RL"),
                 str(r.A_menang_chrF)] for _, r in _bt.iterrows()]

JUDUL = ("Machine Translation Abstrak Ilmiah Informatika Inggris–Indonesia dengan Distilasi LLM dan QLoRA: "
         "Perbandingan Lima Open-Source LLM")

PENULIS = ["Zahwa Mayriska Alifia", "Andi Marcella Caya", "I Wayan Satya Dharma Sadhana",
           "Hasna Salsabila", "Marcellius Billy Navyantama"]
AFILIASI = "Kelompok 9, Mata Kuliah Natural Language Processing"

ABSTRAK = [
    ("Latar Belakang",
     "Sebagian besar publikasi ilmiah bidang informatika ditulis dalam bahasa Inggris sehingga pembaca yang bukan "
     "penutur asli memerlukan waktu dan usaha lebih untuk memahami literatur. Perkembangan *large language model* (LLM) "
     "membuat terjemahan mesin berkualitas tinggi semakin mudah diakses, dan banyak penelitian telah memanfaatkan LLM "
     "untuk penerjemahan. Namun, *closed-source LLM* berbayar untuk setiap permintaan dan mengharuskan teks dikirim ke "
     "pihak ketiga, sedangkan *open-source LLM* berukuran kecil yang dapat dijalankan sendiri belum teruji pada ragam "
     "ilmiah. Selain itu, data paralel abstrak informatika Inggris–Indonesia yang siap pakai belum tersedia."),
    ("Tujuan",
     "Penelitian ini menguji apakah distilasi pengetahuan dari *closed-source LLM* sebagai guru ke *open-source LLM* "
     "melalui QLoRA menghasilkan penerjemah abstrak yang layak, serta menentukan model yang paling efisien."),
    ("Metode",
     "Sebanyak 2.000 abstrak Scopus bidang *Computer Science* tahun 2022–2025 diterjemahkan oleh Claude sebagai guru, "
     "lalu divalidasi oleh ahli bahasa Inggris. Lima *open-source LLM* (Gemma 4 E4B, Sahabat-AI 8B, Qwen3.5-4B, "
     "Cendol-7B, dan mT5-XL) dilatih lanjut dengan QLoRA pada GPU T4 di Kaggle. Model diuji pada 200 abstrak jurnal "
     "SINTA 2 yang acuannya ditulis oleh penulis artikel, dengan metrik BLEU, chrF, dan ROUGE serta uji bootstrap "
     "berpasangan."),
    ("Hasil",
     "Tiga model teratas memperoleh skor yang hampir sama pada data tes (BLEU 50,37–50,96; chrF 76,54–76,90; "
     "ROUGE-L 74,59–74,96) dengan selisih paling besar 0,59 BLEU, sedangkan Cendol-7B dan mT5-XL berada signifikan di "
     "bawahnya. Kenaikan skor akibat *fine-tuning* besar pada data validasi (+19 sampai +20 BLEU), tetapi kecil pada "
     "data tes (+5,3 sampai +7,9 BLEU) untuk ketiga model teratas."),
    ("Kesimpulan",
     "*Fine-tuning* dengan data guru terutama menyesuaikan gaya terjemahan dengan gaya guru. Gemma 4 E4B menjadi "
     "pilihan paling efisien karena memperoleh skor tertinggi dengan waktu total 3,4 jam."),
]
KATA_KUNCI = ["machine translation", "QLoRA", "distilasi pengetahuan", "open-source LLM", "abstrak ilmiah",
              "bahasa Indonesia"]

SECTIONS = [
    # ================================================================== 1
    ("h1", "Pendahuluan"),
    ("p", "Bahasa Inggris mendominasi publikasi ilmiah, termasuk di bidang informatika. Bagi peneliti yang bukan "
          "penutur asli, dominasi ini menimbulkan beban nyata: membaca dan menulis artikel berbahasa Inggris memerlukan "
          "waktu dan usaha yang lebih besar, dan hambatan tersebut ikut membatasi akses terhadap pengetahuan terbaru "
          "{amano2023}. Terjemahan mesin dipandang sebagai salah satu alat untuk mengurangi hambatan bahasa di dunia "
          "akademik, selama mutunya dapat diandalkan {steigerwald2022}. Abstrak adalah titik masuk yang wajar untuk upaya "
          "ini. Pembaca biasanya menilai relevansi sebuah artikel dari abstraknya sebelum memutuskan membaca naskah "
          "lengkap, sehingga terjemahan abstrak yang akurat sudah membantu proses penelusuran literatur."),
    ("p", "Dalam beberapa tahun terakhir, *large language model* (LLM) mengubah cara terjemahan mesin dikerjakan. Model "
          "GPT terbukti bersaing dengan sistem terjemahan komersial untuk pasangan bahasa bersumber daya tinggi "
          "{hendy2023; jiao2023}, meskipun kinerjanya menurun pada bahasa bersumber daya rendah {robinson2023}. Evaluasi "
          "pada banyak arah terjemahan menunjukkan kemampuan multibahasa LLM yang luas {zhu2024}, sehingga sejumlah "
          "peneliti menilai bahwa masa depan terjemahan mesin terletak pada LLM {lyu2024}. Meskipun demikian, laporan "
          "WMT24 menyimpulkan bahwa terjemahan mesin belum terselesaikan {kocmi2024findings}, dan tantangan klasik "
          "seperti ketidaksesuaian domain masih muncul pada LLM {pang2025}."),
    ("p", "Penelitian terdahulu memakai beberapa pendekatan. Pendekatan pertama adalah *prompting* tanpa pelatihan ulang, "
          "baik *zero-shot* maupun *few-shot*, seperti pada PaLM {vilar2023} dan GLM-130B {zhang2023prompt}. Pendekatan "
          "kedua adalah *fine-tuning* LLM terbuka dengan sedikit data paralel berkualitas, misalnya ALMA dan Tower yang "
          "berbasis LLaMA-2 {alves2024tower; xu2024alma}. Pendekatan ketiga adalah distilasi pengetahuan, yaitu model "
          "kecil dilatih meniru keluaran model besar {kim2016; xu2024kd}. Agar pelatihan muat di satu GPU, banyak "
          "penelitian memakai metode hemat parameter seperti LoRA dan QLoRA {dettmers2023qlora; hu2022lora}. Untuk "
          "bahasa Indonesia, tersedia tolok ukur IndoNLG {cahyawijaya2021} serta LLM regional seperti Cendol "
          "{cahyawijaya2024} dan SEA-LION {ng2025sealion}."),
    ("p", "Pilihan model yang tersedia masih memiliki kekurangan untuk kebutuhan ini. *Closed-source LLM* menerjemahkan "
          "dengan baik, tetapi membebankan biaya pada setiap permintaan, mengharuskan teks dikirim ke pihak ketiga, dan "
          "versinya dapat berubah tanpa pemberitahuan. *Open-source LLM* berukuran 3–8 miliar parameter dapat dijalankan "
          "sendiri, tetapi mutunya pada ragam ilmiah belum teruji. LLM juga dapat menghasilkan terjemahan yang lancar "
          "tetapi menyimpang dari sumber {guerreiro2023hall}. Dari sisi data, sumber daya bahasa Indonesia sebagian besar "
          "berfokus pada ragam umum atau tugas lain {cahyawijaya2021; winata2023}, sehingga pasangan abstrak informatika "
          "Inggris–Indonesia yang terstandar belum tersedia."),
    ("p", "Penelitian ini menggabungkan ketiga pendekatan di atas. *Closed-source LLM* (Claude) berperan sebagai guru "
          "yang menerjemahkan abstrak, kemudian lima *open-source LLM* dilatih meniru terjemahan tersebut dengan QLoRA. "
          "Sepengetahuan penulis berdasarkan penelusuran literatur, belum ada penelitian yang membandingkan beberapa "
          "*open-source LLM*, termasuk LLM regional Indonesia dan model *sequence-to-sequence*, pada abstrak informatika "
          "dengan acuan tulisan penulis manusia dan uji signifikansi antarmodel."),
    ("p", "Pertanyaan penelitian ini adalah (1) seberapa besar *fine-tuning* dengan data hasil distilasi meningkatkan "
          "kualitas terjemahan abstrak pada setiap model, (2) apakah perbedaan kualitas antarmodel signifikan secara "
          "statistik, dan (3) model mana yang paling efisien untuk prototipe situs penelusuran literatur. Kontribusi "
          "penelitian ini ada tiga. Pertama, korpus 2.000 pasang abstrak Inggris–Indonesia hasil distilasi. Kedua, data "
          "tes berisi 200 abstrak jurnal SINTA 2 dengan acuan tulisan penulis yang telah diperiksa kesetaraannya. "
          "Ketiga, perbandingan lima model menggunakan BLEU, chrF, ROUGE, dan bootstrap berpasangan."),

    # ================================================================== 2
    ("h1", "Penelitian Terkait"),
    ("p", "Penelitian terkait dikelompokkan menjadi tujuh sesuai dengan komponen penelitian ini. [[T1]] merangkum posisi "
          "penelitian ini terhadap penelitian-penelitian tersebut."),
    ("h2", "LLM untuk terjemahan mesin"),
    ("p", "{n:hendy2023} membandingkan model GPT dengan sistem terjemahan komersial dan sistem riset. Hasilnya, GPT "
          "bersaing untuk pasangan bahasa bersumber daya tinggi, tetapi kurang kuat pada bahasa bersumber daya rendah. "
          "{n:zhu2024} menguji beberapa LLM pada banyak arah terjemahan dan melaporkan hasil empiris serta analisis "
          "kemampuan multibahasanya. Adapun laporan WMT24 menyimpulkan bahwa era LLM telah tiba, tetapi terjemahan mesin "
          "belum terselesaikan {kocmi2024findings}."),
    ("p", "Sejumlah penelitian meningkatkan LLM terbuka melalui *fine-tuning*. ALMA menunjukkan bahwa penyesuaian dua "
          "tahap dengan data paralel yang sedikit tetapi berkualitas tinggi sudah cukup untuk meningkatkan kemampuan "
          "terjemahan LLM terbuka {xu2024alma}. Tower memperluas pendekatan ini menjadi LLM terbuka untuk tugas-tugas "
          "terkait terjemahan {alves2024tower}, sedangkan {n:wu2024doc} mengadaptasi LLM untuk terjemahan tingkat "
          "dokumen. {n:xu2024cpo} menunjukkan bahwa pelatihan terawasi dibatasi oleh mutu acuan dan mengusulkan optimasi "
          "preferensi sebagai pelengkap. Temuan terakhir ini relevan dengan penelitian ini karena acuan yang menjadi "
          "target pelatihan adalah terjemahan guru, bukan terjemahan manusia."),
    ("h2", "Teknik prompting untuk terjemahan"),
    ("p", "Survei teknik *prompting* mengelompokkan teknik yang umum dipakai, antara lain *role prompting*, instruksi "
          "*zero-shot*, contoh *few-shot*, dan spesifikasi format keluaran {sahoo2024; schulhoff2024}. Pada terjemahan, "
          "{n:vilar2023} mendapati bahwa mutu contoh di dalam prompt lebih penting daripada jumlahnya, dan "
          "{n:zhang2023prompt} menunjukkan bahwa pilihan templat prompt memengaruhi mutu terjemahan. Sedikit contoh "
          "berkualitas sudah efektif {garcia2023}, dan pemilihan contoh memengaruhi kesesuaian domain {agrawal2023}. "
          "Untuk istilah, padanan kamus atau glosarium di dalam prompt membantu LLM menerjemahkan kata langka dan menjaga "
          "konsistensi istilah domain {bogoychev2023; ghazvininejad2023; moslem2023term}, termasuk melalui adaptasi "
          "domain berbasis konteks prompt {moslem2023adaptive}."),
    ("h2", "Distilasi pengetahuan dan data sintetis"),
    ("p", "{n:kim2016} memperkenalkan distilasi tingkat urutan (*sequence-level distillation*) untuk terjemahan neural, "
          "yakni model murid dilatih pada keluaran model guru sehingga dapat berukuran jauh lebih kecil. Pada LLM, "
          "{n:hsieh2023} melatih model kecil dengan penjelasan penalaran (*rationale*) dari model besar, dan "
          "Self-Instruct memanfaatkan keluaran model itu sendiri sebagai data instruksi {wang2023selfinstruct}. LIMA "
          "menunjukkan bahwa ribuan contoh terpilih sudah cukup untuk membuat model berperilaku sebagai asisten karena "
          "pengetahuan utamanya diperoleh saat pralatihan {zhou2023lima}. Tinjauan {n:xu2024kd} merangkum algoritma, "
          "keterampilan yang didistilasi, dan penerapan vertikal distilasi LLM."),
    ("h2", "Fine-tuning hemat parameter"),
    ("p", "{n:aghajanyan2021} menunjukkan bahwa model pralatih memiliki dimensi intrinsik yang rendah sehingga pembaruan "
          "pada subruang kecil sudah memadai. LoRA memanfaatkan temuan ini dengan menambahkan matriks berperingkat rendah "
          "dan membekukan bobot asli {hu2022lora}. QLoRA menggabungkan LoRA dengan kuantisasi 4-bit NormalFloat, "
          "kuantisasi ganda, dan *paged optimizer* sehingga model besar dapat dilatih pada satu GPU {dettmers2023qlora}. "
          "{n:han2024peft} memetakan keluarga metode ini dalam sebuah tinjauan. {n:biderman2024} mendapati bahwa LoRA "
          "mempelajari lebih sedikit daripada *fine-tuning* penuh pada domain target, tetapi juga melupakan lebih sedikit "
          "pengetahuan asal. Temuan ini penting untuk menafsirkan hasil penelitian ini."),
    ("h2", "Terjemahan dan model bahasa untuk bahasa Indonesia"),
    ("p", "IndoNLG menyediakan tolok ukur (*benchmark*) pembangkitan teks bahasa Indonesia, termasuk terjemahan "
          "{cahyawijaya2021}. NusaX menyediakan data paralel sentimen untuk bahasa Indonesia, bahasa Inggris, dan sepuluh "
          "bahasa daerah {winata2023}. NusaCrowd dan SEACrowd menghimpun sumber daya bahasa Indonesia dan bahasa Asia "
          "Tenggara dalam satu akses {cahyawijaya2023crowd; lovenia2024}. Dari sisi model, Cendol adalah keluarga LLM "
          "instruksi terbuka untuk bahasa Indonesia dan bahasa daerah {cahyawijaya2024}, sedangkan SEA-LION adalah "
          "keluarga LLM untuk bahasa-bahasa Asia Tenggara {ng2025sealion}. Sumber daya tersebut bersifat umum dan belum "
          "ada yang menyasar abstrak ilmiah informatika."),
    ("h2", "Terjemahan teks ilmiah dan domain khusus"),
    ("p", "{n:saunders2022} meninjau metode adaptasi domain dan adaptasi multidomain pada terjemahan mesin neural. "
          "{n:zheng2024} mengkaji *fine-tuning* LLM untuk terjemahan domain khusus, sedangkan {n:kleidermacher2025} "
          "menilai terjemahan LLM pada makalah ilmiah lintas bahasa. Namun, penelitian-penelitian tersebut tidak mencakup "
          "pasangan Inggris–Indonesia pada abstrak informatika."),
    ("h2", "Metrik evaluasi dan uji statistik"),
    ("p", "BLEU mengukur kecocokan *n*-gram kata {papineni2002}, dan sacreBLEU menstandarkan pelaporannya {post2018}. "
          "chrF mengukur kecocokan *n*-gram karakter sehingga lebih toleran terhadap variasi bentuk kata {popovic2017}. "
          "ROUGE mengukur tumpang tindih unigram, bigram, dan *longest common subsequence* antara keluaran dan acuan "
          "{lin2004}. Metrik neural seperti COMET-22 dan xCOMET berkorelasi lebih baik dengan penilaian manusia "
          "{guerreiro2024xcomet; rei2022comet}, dan hasil bersama WMT menyarankan agar BLEU tidak lagi digunakan sendirian "
          "{freitag2022; kocmi2021}. Kualitas acuan juga memengaruhi seluruh metrik {freitag2023}, dan penilaian oleh LLM "
          "dikaji sebagai alternatif {kocmi2023}. Untuk menguji apakah selisih skor bermakna, {n:koehn2004} mengusulkan "
          "*bootstrap resampling*, yang dalam penelitian ini diterapkan secara berpasangan."),
    ("tab", "T1", "Ringkasan penelitian terkait dan posisi penelitian ini.",
     ["Penelitian", "Fokus", "Perbedaan dengan penelitian ini"],
     [["{xu2024alma}", "*Fine-tuning* dua tahap LLM terbuka untuk terjemahan", "Bukan pasangan Inggris–Indonesia dan bukan abstrak ilmiah"],
      ["{alves2024tower}", "LLM terbuka untuk tugas terkait terjemahan", "Cakupan bahasa tidak mencakup bahasa Indonesia (sepengetahuan penulis); bukan domain ilmiah"],
      ["{vilar2023}", "Strategi *prompting* LLM untuk terjemahan", "Tanpa pelatihan ulang; tidak menguji model kecil yang dapat dijalankan sendiri"],
      ["{cahyawijaya2024}", "LLM instruksi untuk bahasa Indonesia dan bahasa daerah", "Evaluasi bersifat umum; tidak menguji abstrak informatika"],
      ["{cahyawijaya2021}", "Tolok ukur pembangkitan teks bahasa Indonesia, termasuk terjemahan", "Bukan teks ilmiah; tidak membandingkan LLM modern"],
      ["{kim2016}", "Distilasi tingkat urutan untuk terjemahan neural", "Model terjemahan kecil, bukan LLM; bukan bahasa Indonesia"],
      ["{zheng2024}", "*Fine-tuning* LLM untuk terjemahan domain khusus", "Bukan pasangan Inggris–Indonesia"],
      ["{kleidermacher2025}", "Penilaian terjemahan LLM pada makalah ilmiah", "Berfokus pada penilaian; tidak membandingkan model terbuka hasil distilasi"],
      ["Penelitian ini", "Distilasi dan QLoRA, lima *open-source LLM*, abstrak informatika Inggris–Indonesia", "Acuan tes tulisan penulis, tiga metrik, dan uji signifikansi antarmodel"]],
     None),

    # ================================================================== 3
    ("h1", "Metode"),
    ("p", "Bagian ini terdiri atas dua subbab. Subbab Material menjelaskan dua sumber teks yang dipakai beserta alasan "
          "pemilihannya, sedangkan subbab Metodologi menjelaskan tahapan penelitian dari pengumpulan data hingga evaluasi."),
    ("h2", "Material"),
    ("p", "Penelitian ini memakai dua material teks berikut. Kelima model yang dilatih dijelaskan pada subbab Metodologi."),
    ("h3", "Abstrak artikel jurnal bidang Computer Science (Scopus, 2022–2025)"),
    ("p", "Material pertama adalah abstrak berbahasa Inggris dari artikel jurnal bidang *Computer Science* yang terindeks "
          "Scopus dan terbit pada 2022–2025. Populasinya berjumlah 583.939 artikel setelah jurnal yang juga ditandai "
          "bidang nonteknologi (misalnya medis, sosial, atau kimia) dikeluarkan, sedangkan jurnal yang juga ditandai "
          "*Engineering*, *Mathematics*, atau *Decision Sciences* dipertahankan. Bidang ini dipilih karena istilahnya "
          "berkembang cepat, sehingga glosarium dan model terjemahan umum mudah tertinggal, dan karena hampir seluruh "
          "publikasinya berbahasa Inggris. Rentang 2022–2025 dipilih agar istilah yang dipelajari model mencerminkan "
          "literatur terkini. Scopus dipilih karena merupakan indeks bereputasi dengan metadata yang seragam. Abstrak ini "
          "menjadi teks sumber korpus latih dan validasi. Karena abstrak Scopus berasal dari Elsevier, makalah ini hanya "
          "menampilkan kutipan pendek dan statistik, bukan korpus lengkap."),
    ("h3", "Abstrak dwibahasa jurnal SINTA 2"),
    ("p", "Material kedua adalah pasangan abstrak Inggris–Indonesia dari tiga jurnal informatika terakreditasi SINTA 2, "
          "yaitu JTIIK (Universitas Brawijaya), JNTETI (Universitas Gadjah Mada), dan RESTI (Ikatan Ahli Informatika "
          "Indonesia), yang terbit pada 2022–2025. Material ini dipilih karena sisi bahasa Indonesianya ditulis sendiri "
          "oleh penulis artikel, bukan oleh guru. Jika acuan dibuat oleh guru, guru dan murid yang meniru guru akan "
          "otomatis diuntungkan. Dengan demikian, acuan ini netral bagi semua model. Jurnal SINTA 1 bidang informatika "
          "yang diperiksa hanya memuat abstrak berbahasa Inggris sehingga tidak dapat digunakan."),

    ("h2", "Metodologi"),
    ("h3", "Alur penelitian"),
    ("p", "Alur penelitian ditunjukkan pada [[G1]]. Penelitian dimulai dengan pengumpulan data dari dua sumber, yaitu "
          "abstrak Scopus sebagai sumber korpus latih dan abstrak dwibahasa SINTA 2 sebagai sumber data tes. Abstrak "
          "Scopus diterjemahkan oleh guru, diperiksa mutunya secara otomatis dan oleh ahli bahasa Inggris, lalu dibagi "
          "menjadi data latih dan validasi. Abstrak SINTA diseleksi secara terpisah menjadi data tes. Kelima model dilatih "
          "dengan QLoRA pada data latih yang sama, kemudian model awal dan model hasil *fine-tuning* dievaluasi dengan "
          "BLEU, chrF, dan ROUGE pada data validasi dan data tes. Perbedaan antarmodel diuji dengan bootstrap berpasangan, "
          "dan penelitian selesai."),
    ("fig", "G1", "G1_alur_penelitian_revisi.png", "Alur penelitian, dari pengumpulan data hingga uji signifikansi antarmodel."),
    ("h3", "Pengumpulan data"),
    ("p", "Abstrak Scopus diambil melalui Scopus API. Dari populasi 583.939 artikel diambil sampel acak seragam per tahun "
          "sebanyak 650 abstrak (total 2.600) dengan batas 20 abstrak per jurnal agar tidak didominasi satu penerbit, lalu "
          "abstrak di luar rentang 80–400 kata disaring. Dari sampel itu, 2.000 abstrak (500 per tahun) diterjemahkan dan "
          "menjadi korpus, sedangkan sisanya disimpan sebagai cadangan pengganti. Abstrak SINTA 2 dipanen melalui "
          "protokol OAI-PMH dari ketiga jurnal dan menghasilkan 780 pasangan dwibahasa tahun 2022–2025."),
    ("h3", "Terjemahan guru dan teknik prompting"),
    ("p", "Seluruh 2.000 terjemahan dibuat oleh Claude (Anthropic) sebagai guru; tidak ada terjemahan yang dibuat dengan "
          "model atau layanan lain. Prompt guru disusun dengan menggabungkan beberapa teknik *prompting* yang dikelompokkan "
          "dalam survei teknik *prompting* {sahoo2024; schulhoff2024}. Pertama, *role prompting*: model diberi peran "
          "sebagai penerjemah akademik agar keluarannya memakai ragam ilmiah. Kedua, instruksi *zero-shot* dengan aturan "
          "eksplisit, yaitu ragam bahasa Indonesia baku, angka dan nama metode dipertahankan, desimal memakai koma, "
          "singkatan dipertahankan, serta larangan menambah atau meringkas isi. Ketiga, glosarium istilah disertakan di "
          "dalam prompt. Teknik ini mengikuti temuan bahwa padanan kamus atau terminologi di dalam prompt membantu LLM "
          "menerjemahkan istilah langka dan menjaga konsistensi istilah domain "
          "{bogoychev2023; ghazvininejad2023; moslem2023term}. Keempat, format keluaran ditetapkan (penanda `### ID` per "
          "abstrak) agar hasil dapat dipasangkan dan diperiksa secara otomatis."),
    ("p", "Untuk batch 13–20, yang diterjemahkan anggota kelompok melalui antarmuka percakapan, prompt ditambah dua "
          "pasangan contoh sumber–terjemahan (*few-shot*), karena contoh berkualitas di dalam prompt terbukti meningkatkan "
          "mutu dan kesesuaian domain terjemahan LLM {agrawal2023; garcia2023; moslem2023adaptive; vilar2023}. Glosarium "
          "dijaga agar konsisten, misalnya *performance* → kinerja, *image* → citra, *noise* → derau, dan *error* → galat."),
    ("h3", "Pengendalian mutu dan validasi ahli"),
    ("p", "Setiap batch berisi 100 abstrak melewati pemeriksaan otomatis, yaitu kelengkapan pasangan, kemunculan angka "
          "sumber pada terjemahan, kewajaran rasio panjang, dan deteksi bahasa Indonesia pada teks terjemahan. Abstrak yang "
          "ternyata bukan abstrak (misalnya pemberitahuan penarikan artikel), terpotong, atau kehilangan rumus diganti "
          "dengan abstrak cadangan. Penggantian ini dilakukan pada 17 abstrak."),
    ("p", "Pemeriksaan otomatis hanya menangkap kesalahan yang bersifat formal, misalnya angka yang hilang atau teks yang "
          "tidak berbahasa Indonesia, padahal LLM dapat menghasilkan terjemahan yang lancar tetapi menyimpang dari makna "
          "sumber {guerreiro2023hall}. Oleh karena itu, setelah seluruh batch lolos pemeriksaan otomatis, terjemahan guru "
          "divalidasi oleh ahli bahasa Inggris. Validator yang dilibatkan memiliki kemampuan bahasa Inggris tinggi yang "
          "dibuktikan dengan skor IELTS minimal 7,0 atau berlatar pendidikan Sastra Inggris, serta merupakan penutur "
          "bahasa Indonesia sehingga dapat menilai kedua sisi pasangan."),
    ("p", "Validator membaca abstrak sumber dan terjemahan guru secara berdampingan, lalu menilai empat aspek pada skala "
          "1–5, yaitu (1) ketepatan makna, yakni tidak ada informasi yang hilang, bertambah, atau berubah; (2) kelancaran "
          "dan kesesuaian dengan ragam ilmiah bahasa Indonesia baku; (3) ketepatan dan konsistensi istilah teknis sesuai "
          "glosarium; serta (4) kebenaran angka, satuan, nama metode, dan rumus. Penilaian per aspek oleh penilai ahli ini "
          "mengikuti praktik evaluasi manusia pada terjemahan mesin, yang menunjukkan bahwa penilai ahli lebih andal "
          "daripada penilai awam {freitag2021}. Sebuah terjemahan dinyatakan layak apabila tidak ada aspek yang bernilai "
          "di bawah 3. Terjemahan yang tidak layak dicatat beserta jenis kesalahannya, lalu diperbaiki oleh validator."),
    ("h3", "Seleksi data tes"),
    ("p", "Dari 780 pasangan dwibahasa SINTA 2, sebanyak 712 lolos pemeriksaan otomatis, yaitu kedua sisi tersedia, "
          "panjang 80–400 kata, rasio panjang wajar, angka sumber muncul pada acuan, dan tidak tumpang tindih dengan data "
          "latih. Kandidat kemudian diperiksa satu per satu untuk memastikan bahwa sisi Inggris dan Indonesia setara isinya. "
          "Pemeriksaan dilakukan dalam dua putaran. Putaran pertama memeriksa 125 kandidat dan menghasilkan 100 abstrak "
          "tes. Putaran kedua menambah 100 abstrak dari sisa kandidat agar interval uji signifikansi lebih sempit, dengan "
          "kuota diarahkan ke JNTETI dan RESTI supaya sebaran jurnal lebih seimbang. Pada putaran kedua, 8 abstrak yang "
          "istilah atau isinya kurang setara diganti dengan abstrak layak dari jurnal dan tahun yang sama. Tahapan ini "
          "dirangkum pada [[T2]]. Data tes akhir terdiri atas 200 abstrak, yaitu JTIIK 94, JNTETI 87, dan RESTI 19, dengan "
          "53, 48, 50, dan 49 abstrak untuk tahun 2022 sampai 2025. Acuan bahasa Indonesia tidak diubah sama sekali."),
    ("tab", "T2", "Tahap penyaringan data tes SINTA 2.",
     ["Tahap", "Jumlah", "Keterangan"],
     [["Terkumpul dari tiga jurnal", "780", "Pasangan abstrak dwibahasa tahun 2022–2025"],
      ["Lolos pemeriksaan otomatis", "712", "Kedua sisi tersedia, panjang 80–400 kata, rasio panjang wajar, angka sumber muncul pada acuan, dan tidak tumpang tindih dengan data latih"],
      ["Diperiksa satu per satu", "258", "Putaran 1: 125 kandidat; putaran 2: 125 kandidat dan 8 pengganti"],
      ["Dinilai layak", "223", "171 layak dan 52 layak dengan catatan"],
      ["Dinilai tidak layak", "35", "Kalimat hilang atau bertambah pada salah satu sisi, angka berbeda, teks rusak, atau acuan hasil mesin"],
      ["Dipakai sebagai data tes", "200", "171 layak dan 29 layak dengan catatan; 23 pasangan layak lainnya menjadi cadangan"]],
     None),
    ("h3", "Pembagian data"),
    ("p", "Sebanyak 2.000 abstrak terjemahan (500 per tahun) dibagi secara acak (*seed* 42) menjadi 1.800 abstrak latih "
          "dan 200 abstrak validasi. Data validasi dipakai untuk memilih *checkpoint*, sedangkan data tes SINTA hanya "
          "dipakai pada evaluasi akhir."),
    ("h3", "Lima open-source LLM"),
    ("p", "Penelitian ini membandingkan lima model yang mewakili tiga kelompok. Kelompok pertama adalah LLM multibahasa "
          "terbaru, yaitu Qwen3.5-4B dan Gemma 4 E4B, yang masing-masing melanjutkan keluarga Qwen {yang2025qwen3} dan "
          "Gemma {gemma2025}. Kelompok kedua adalah model yang dilatih lanjut untuk bahasa Indonesia, yaitu "
          "Cendol-LLaMA2-7B-Instruct {cahyawijaya2024} dan Sahabat-AI 8B yang berbasis Llama 3 {grattafiori2024llama3}. "
          "Kelompok ketiga adalah model *sequence-to-sequence* mT5-XL {xue2021mt5} sebagai pembanding arsitektur "
          "*encoder–decoder*. Istilah *open-source LLM* di sini berarti bobot modelnya terbuka, tetapi data latihnya "
          "umumnya tidak dipublikasikan. Sahabat-AI 8B sedikit lebih besar daripada keempat model lain sehingga "
          "perbandingan ukuran perlu dibaca dengan hati-hati ([[T3]])."),
    ("tab", "T3", "Lima model dan konfigurasi QLoRA. LR = laju belajar (*learning rate*); r = peringkat LoRA.",
     ["Model", "Parameter", "Arsitektur", "Pengembang (rilis)", "LR", "r", "Presisi komputasi"],
     [["Qwen3.5-4B", "4 miliar", "Decoder-only", "Alibaba (Maret 2026)", "2e-4", "16", "fp32"],
      ["Gemma 4 E4B", "≈4 miliar efektif", "Decoder-only", "Google (April 2026)", "2e-4", "16", "fp16"],
      ["Cendol-LLaMA2-7B", "7 miliar", "Decoder-only", "IndoNLP (2024)", "2e-4", "16", "fp16"],
      ["Sahabat-AI 8B", "8 miliar", "Decoder-only (Llama 3)", "GoTo dan Indosat (2024)", "2e-4", "16", "fp16"],
      ["mT5-XL", "≈3,7 miliar", "Encoder–decoder", "Google (2021)", "5e-4", "32", "fp32"]],
     None),
    ("h3", "Konfigurasi QLoRA"),
    ("p", "Semua model dimuat dengan kuantisasi 4-bit NF4 dan kuantisasi ganda, kemudian adapter LoRA (α = 2r, dropout "
          "0,05) dipasang pada seluruh proyeksi linear lapisan perhatian dan jaringan maju. Pelatihan berlangsung selama "
          "2 epoch dengan ukuran batch efektif 16, sehingga satu epoch setara dengan 112,5 langkah (*step*). Jadwal laju "
          "belajar memakai kosinus dengan pemanasan (*warmup*) 5% dan optimizer paged AdamW 8-bit. Loss hanya dihitung "
          "pada bagian terjemahan. Loss validasi dihitung setiap 56 langkah (setengah epoch), dan *checkpoint* dengan "
          "loss validasi terendah yang dipakai. *Checkpoint* tersebut berada pada langkah 224–226 untuk kelima model. "
          "Panjang masukan maksimum disesuaikan dengan panjang token setiap model (832–2.048 token) agar tidak ada "
          "pasangan yang terpotong. Qwen3.5-4B harus dijalankan pada presisi fp32 karena fp16 menghasilkan gradien NaN, "
          "sedangkan Gemma 4 E4B dibagi ke dua GPU. Seluruh pelatihan menggunakan GPU NVIDIA T4 di Kaggle."),
    ("h3", "Prompt penerjemahan model"),
    ("p", "Kelima model memakai instruksi *zero-shot* yang sama, baik sebelum maupun sesudah *fine-tuning*: "
          "“Terjemahkan abstrak ilmiah bidang informatika berikut ke bahasa Indonesia baku dengan ragam ilmiah formal. "
          "Istilah teknis yang lazim dalam bahasa Inggris boleh dipertahankan. Pertahankan semua angka, singkatan, nama "
          "metode, dan nama dataset; desimal ditulis dengan koma. Keluarkan hanya terjemahannya.” Instruksi dibuat "
          "seragam karena pilihan templat prompt memengaruhi mutu terjemahan LLM {zhang2023prompt}, sehingga perbedaan "
          "skor antarmodel tidak boleh berasal dari perbedaan prompt. Contoh (*few-shot*) tidak disertakan karena setelah "
          "*fine-tuning* pola terjemahan sudah dipelajari dari data latih, sebagaimana pada pendekatan *fine-tuning* "
          "terjemahan dengan instruksi sederhana {xu2024alma}, dan contoh tambahan akan memperpanjang masukan di GPU T4 "
          "yang memorinya terbatas. Model berbasis percakapan memakai *chat template* bawaan, Cendol memakai format "
          "instruksi teks, dan mT5 memakai awalan “translate English to Indonesian:”."),
    ("h3", "Evaluasi"),
    ("p", "Keluaran dibangkitkan secara deterministik (*greedy*, penalti pengulangan 1,05). Skor model sebelum "
          "*fine-tuning* diperoleh dari model yang sama dengan adapter dimatikan sehingga tidak diperlukan pemuatan ulang. "
          "BLEU dan chrF tingkat korpus dilaporkan menggunakan sacreBLEU dengan pengaturan bawaan {post2018} pada data "
          "validasi (acuan terjemahan guru) dan data tes (acuan abstrak tulisan penulis artikel). Selain itu, dihitung "
          "ROUGE-1, ROUGE-2, dan ROUGE-L {lin2004}. Nilai ROUGE yang dilaporkan adalah rata-rata F1 per abstrak "
          "menggunakan implementasi `rouge-score` tanpa *stemmer*, karena *stemmer* bawaannya hanya untuk bahasa Inggris. "
          "Skor tes menjadi hasil utama karena acuannya netral."),
    ("p", "Perbedaan antarmodel diuji dengan bootstrap berpasangan {koehn2004}. Pada setiap dari 2.000 sampel ulang "
          "(abstrak diambil dengan pengembalian, *seed* 42), dihitung selisih BLEU korpus serta selisih rata-rata chrF dan "
          "ROUGE-L per abstrak antara dua model pada abstrak yang sama. Selisih dinyatakan signifikan apabila interval "
          "persentil 95% tidak memuat nol."),

    # ================================================================== 4
    ("h1", "Hasil dan Pembahasan"),
    ("p", "Bagian ini menyajikan setiap hasil beserta pembahasannya, mulai dari mekanisme eksperimen, karakteristik data, "
          "kurva pelatihan, perbandingan skor, uji signifikansi, efisiensi, hingga analisis kualitatif."),
    ("h2", "Mekanisme eksperimen"),
    ("p", "Kelima model dilatih dengan notebook yang sama; hanya konfigurasi pada [[T3]] yang berbeda. Setiap model "
          "dijalankan oleh satu anggota kelompok di Kaggle dengan GPU T4. Waktu total mencakup pengukuran baseline, "
          "pelatihan, evaluasi validasi, dan pengujian pada 100 abstrak tes putaran pertama. Waktu total terpendek dicapai "
          "Gemma 4 E4B (3,4 jam), diikuti mT5-XL (4,7 jam), Sahabat-AI 8B (6,4 jam), Cendol-7B (6,6 jam), dan Qwen3.5-4B "
          "(10,4 jam). Lama pelatihan saja berturut-turut 117, 225, 254, 251, dan 493 menit."),
    ("p", "Setelah data tes diperluas menjadi 200 abstrak, pengujian dijalankan ulang tanpa pelatihan ulang. Notebook "
          "inferensi memasang adapter hasil pelatihan pada model dasar 4-bit dengan versi pustaka yang dikunci sama "
          "(transformers 5.24.0 dan peft 0.22.0), lalu menerjemahkan ke-200 abstrak sebelum dan sesudah *fine-tuning*. "
          "Pada 100 abstrak putaran pertama, 93–100 keluaran per model identik dengan keluaran saat pelatihan, dan selisih "
          "skornya tidak lebih dari 0,05 BLEU. Perbedaan kecil ini berasal dari pembulatan numerik GPU, sehingga hasil "
          "200 abstrak sebanding dengan hasil pelatihan. Seluruh skor tes pada bagian ini berasal dari 200 abstrak."),
    ("h2", "Analisis data eksploratif"),
    ("p", "[[T4]] merangkum karakteristik ketiga bagian data. Data latih dan validasi hampir identik, dengan rata-rata "
          "191–194 kata Inggris, yang wajar karena keduanya diambil secara acak dari korpus yang sama. Jumlah kalimat "
          "Inggris dan Indonesia sama (8,5), yang menunjukkan bahwa guru menerjemahkan kalimat demi kalimat tanpa "
          "meringkas, sesuai aturan prompt. Data latih berasal dari 565 jurnal, dan tidak ada jurnal yang menyumbang lebih "
          "dari 17 abstrak, sehingga model tidak belajar dari gaya satu penerbit saja."),
    ("tab", "T4", "Statistik data (panjang dalam jumlah kata per abstrak).",
     ["", "Latih (Scopus)", "Validasi (Scopus)", "Tes (SINTA 2)"],
     [["Jumlah abstrak", "1.800", "200", "200"],
      ["Kata Inggris: rata-rata (median; sd)", "194,4 (192; 52,2)", "191,3 (188; 52,0)", "236,6 (239; 44,6)"],
      ["Rentang kata Inggris", "80–395", "81–390", "83–384"],
      ["Kata Indonesia: rata-rata (median)", "179,5 (176)", "177,4 (173)", "215,0 (215)"],
      ["Rasio kata Indonesia/Inggris: rata-rata (rentang)", "0,92 (0,70–1,17)", "0,93 (0,79–1,14)", "0,91 (0,71–1,16)"],
      ["Kalimat per abstrak (Inggris / Indonesia)", "8,5 / 8,5", "8,5 / 8,5", "10,9 / 10,9"],
      ["Jumlah jurnal", "565", "154", "3"]],
     None),
    ("p", "[[G2]] memperlihatkan sebaran panjang abstrak. Pada ketiga bagian data, histogram bahasa Indonesia (jingga) "
          "bergeser ke kiri dari histogram bahasa Inggris (biru). Artinya, terjemahan konsisten sekitar 8% lebih pendek "
          "daripada sumber (rasio 0,91–0,93). Pola ini juga muncul pada abstrak tes yang ditulis manusia (rasio 0,91), "
          "sehingga panjang terjemahan guru wajar dan tidak menunjukkan ringkasan maupun penambahan. Abstrak tes rata-rata "
          "42 kata lebih panjang (236,6 kata) dan memuat lebih banyak kalimat (10,9) daripada data latih. Dengan demikian, "
          "data tes sedikit lebih berat daripada data yang dilihat model saat pelatihan, dan skor tes dapat dianggap batas "
          "bawah yang konservatif."),
    ("fig", "G2", "G3_panjang_abstrak.png", "Distribusi panjang abstrak (kata) pada data latih, validasi, dan tes. Garis putus-putus menandai rata-rata."),
    ("p", "[[G3]](a) menunjukkan bahwa korpus Scopus seimbang, dengan 500 abstrak per tahun (450 latih dan 50 validasi), "
          "sehingga tidak ada tahun yang istilahnya lebih dominan. [[G3]](b) menunjukkan bahwa data tes seimbang antartahun "
          "(48–53 abstrak per tahun), tetapi tidak seimbang antarjurnal. JTIIK dan JNTETI menyumbang 181 dari 200 abstrak, "
          "sedangkan RESTI hanya 19 abstrak, yaitu 1 abstrak pada 2024 dan tidak ada pada 2025. Hal ini terjadi karena dari "
          "780 pasangan dwibahasa hasil panen, RESTI hanya memiliki 4 pasangan tahun 2024 dan tidak memiliki pasangan tahun "
          "2025. Akibatnya, skor tes lebih mencerminkan gaya penulisan JTIIK dan JNTETI, dan hal ini dicatat sebagai "
          "keterbatasan pada Diskusi."),
    ("fig", "G3", "G4_per_tahun_jurnal.png", "Sebaran abstrak per tahun terbit pada korpus Scopus (a) dan per tahun serta jurnal pada data tes (b)."),
    ("h2", "Kurva loss pelatihan"),
    ("p", "[[G4]] menampilkan loss latih dan loss validasi kelima model terhadap langkah pelatihan. Satu epoch setara "
          "dengan 112,5 langkah (1.800 data dengan batch efektif 16), dan garis putus-putus menandai batas epoch pertama "
          "dan kedua. Pada epoch pertama, loss latih dan loss validasi turun bersama sehingga model belajar pola yang juga "
          "berlaku pada data yang tidak dilatihkan. Pada awal epoch kedua, loss latih tiga model teratas turun tajam "
          "(misalnya Gemma dari sekitar 0,19 menjadi 0,14), sedangkan loss validasinya hampir datar. Loss validasi Gemma "
          "pada akhir epoch pertama dan kedua sama-sama 0,191, Sahabat-AI 0,177 → 0,173, dan Qwen 0,238 → 0,235. "
          "Penurunan tajam loss latih terjadi saat model melihat data yang sama untuk kedua kalinya, sehingga epoch kedua "
          "lebih banyak menambah hafalan daripada kemampuan umum. Meskipun demikian, loss validasi tidak naik, sehingga "
          "tidak terjadi *overfitting* yang merusak, dan *checkpoint* terbaik tetap berada di akhir pelatihan."),
    ("p", "Pola berbeda tampak pada Cendol dan mT5, yang loss validasinya masih turun pada epoch kedua (Cendol "
          "0,213 → 0,202 dan mT5 0,501 → 0,449). Kedua model ini mulai dari kemampuan menerjemahkan yang lebih rendah, "
          "sehingga masih mendapat manfaat dari epoch tambahan. Nilai loss tidak dibandingkan antarmodel karena setiap "
          "model memakai tokenizer yang berbeda. Loss latih mT5 ditampilkan setelah dibagi 16, karena nilai yang tercatat "
          "merupakan jumlah dari 16 langkah akumulasi gradien; setelah dibagi, perbandingan loss latih dan validasinya "
          "(0,74) sejalan dengan empat model lain (0,61–0,73)."),
    ("fig", "G4", "G5b_loss_latih_validasi.png", "Loss latih dan loss validasi lima model terhadap langkah pelatihan; garis putus-putus menandai batas epoch 1 dan epoch 2."),
    ("h2", "Perbandingan model: BLEU, chrF, dan ROUGE"),
    ("p", "[[T5]] merangkum BLEU dan chrF kelima model. Pada data tes, Gemma 4 E4B memperoleh skor tertinggi (BLEU 50,96; "
          "chrF 76,90), diikuti Sahabat-AI 8B (50,81; 76,72) dan Qwen3.5-4B (50,37; 76,54). Cendol-7B (46,81; 74,59) dan "
          "mT5-XL (43,87; 72,30) berada di bawahnya. Urutan pada data validasi sedikit berbeda, yaitu Gemma, Qwen, "
          "Sahabat-AI, Cendol, dan mT5, tetapi Cendol dan mT5 tetap berada di dua posisi terbawah."),
    ("tab", "T5", "Perbandingan model (*comparison method*): BLEU dan chrF sebelum → sesudah *fine-tuning* pada data validasi dan data tes, serta waktu total.",
     ["No", "Model", "BLEU validasi", "chrF validasi", "BLEU tes", "chrF tes", "Waktu (jam)"],
     BARIS_T_SKOR,
     "Validasi: 200 abstrak, acuan terjemahan guru. Tes: 200 abstrak SINTA 2, acuan tulisan penulis."),
    ("p", "[[T6]] menunjukkan ROUGE pada data tes. Ketiga metrik memberi urutan yang sama pada data tes: Gemma, "
          "Sahabat-AI, dan Qwen di posisi teratas dengan selisih yang sangat kecil (ROUGE-L 74,59–74,96), diikuti Cendol "
          "dan mT5. Kesesuaian urutan antara metrik berbasis karakter (chrF) dan metrik berbasis kata (BLEU, ROUGE) "
          "menunjukkan bahwa peringkat model tidak bergantung pada satu metrik tertentu. ROUGE juga memperlihatkan pola "
          "yang sama dengan chrF untuk Gemma. Kenaikan ROUGE-L-nya pada data tes hanya +0,77 dan hanya 119 dari 200 "
          "abstrak yang membaik, sedangkan Sahabat-AI dan Qwen naik +4,23 dan +5,38 dengan 173 dan 176 abstrak membaik. "
          "Hal ini terjadi karena Gemma sudah menerjemahkan dengan baik sebelum *fine-tuning* (ROUGE-L 74,19, tertinggi di "
          "antara model awal), sehingga ruang perbaikannya kecil. ROUGE-2 selalu jauh lebih rendah daripada ROUGE-1 "
          "(sekitar 58 dibandingkan 79) karena kecocokan pasangan kata lebih sulit dicapai daripada kecocokan kata "
          "tunggal; variasi susunan frasa yang sah antara model dan penulis sudah cukup menurunkan ROUGE-2."),
    ("tab", "T6", "ROUGE (F1 × 100, rata-rata per abstrak) sebelum → sesudah *fine-tuning*.",
     ["Model", "ROUGE-1 tes", "ROUGE-2 tes", "ROUGE-L tes", "ROUGE-L validasi"],
     BARIS_T_ROUGE, None),
    ("p", "[[G5]] memperlihatkan dua kelompok model. Gemma, Sahabat-AI, dan Qwen sudah menerjemahkan dengan baik sebelum "
          "*fine-tuning* (BLEU 42,46–45,47), sehingga batang abu-abu dan batang berwarna hanya berbeda sedikit. Kenaikan "
          "BLEU tesnya +6,40 untuk Gemma, +5,34 untuk Sahabat-AI, dan +7,91 untuk Qwen. Pada Gemma, hanya 126 dari 200 "
          "abstrak tes yang chrF-nya membaik, sedangkan pada Sahabat-AI dan Qwen masing-masing 171 dan 174 abstrak. "
          "Sebaliknya, Cendol dan mT5 hampir nol sebelum *fine-tuning* (BLEU 0,15 dan 0,35). Cendol menghasilkan rata-rata "
          "hanya sekitar 37 kata per abstrak (acuan 215 kata) dengan isi yang melenceng atau masih berbahasa Inggris, "
          "sedangkan mT5 hanya mengeluarkan penanda `<extra_id_0>` karena merupakan model pralatih mentah. Bagi kedua model "
          "ini, *fine-tuning* mengajarkan tugas terjemahan dari awal, sehingga kenaikan +46,66 dan +43,52 BLEU tidak boleh "
          "dibaca sebagai bukti bahwa *fine-tuning* sangat efektif; yang layak dibandingkan adalah skor akhirnya."),
    ("fig", "G5", "G6_skor_tes_sebelum_sesudah.png", "BLEU (a) dan chrF (b) pada data tes sebelum dan sesudah *fine-tuning*."),
    ("p", "[[G6]] membandingkan skor sesudah *fine-tuning* pada data validasi dan data tes. Pada semua model, skor validasi "
          "lebih tinggi daripada skor tes, dan pada tiga model teratas selisihnya 20,1–22,5 BLEU (misalnya Gemma 73,47 "
          "dibandingkan 50,96). Selisih ini terjadi karena acuan validasi adalah terjemahan guru, sehingga model yang meniru "
          "guru otomatis mendapat skor tinggi, sedangkan acuan tes ditulis manusia dengan gaya yang berbeda. Pada data "
          "validasi, tiga model teratas naik sekitar 19–20 BLEU (Gemma +19,23; Qwen +19,24; Sahabat-AI +20,02), jauh lebih "
          "besar daripada kenaikan pada data tes. Gambar ini menjadi dasar temuan utama pada Diskusi bahwa *fine-tuning* "
          "terutama menyesuaikan gaya terjemahan dengan gaya guru."),
    ("fig", "G6", "G7_skor_val_vs_tes.png", "Skor sesudah *fine-tuning* pada data validasi (acuan guru) dan data tes (acuan penulis)."),
    ("h2", "Uji signifikansi"),
    ("p", "[[T7]] dan [[G7]] menunjukkan hasil bootstrap berpasangan. Gemma dan Sahabat-AI tidak berbeda signifikan pada "
          "ketiga metrik (+0,15 BLEU, interval −0,35 sampai 0,67), begitu pula Sahabat-AI dan Qwen (+0,44 BLEU, interval "
          "−0,03 sampai 0,94). Gemma signifikan di atas Qwen, tetapi selisihnya tipis: +0,59 BLEU dengan batas bawah "
          "interval 0,04, +0,31 chrF, dan +0,38 ROUGE-L, dan Gemma lebih baik hanya pada 114 dari 200 abstrak. Ketiga "
          "model tersebut signifikan di atas Cendol (selisih 3,56–4,15 BLEU), dan Cendol signifikan di atas mT5 (+2,95 "
          "BLEU; +2,32 chrF; +3,12 ROUGE-L)."),
    ("tab", "T7", "Bootstrap berpasangan pada data tes (selisih A − B; 2.000 sampel ulang; interval 95%).",
     ["Model A", "Model B", "Selisih BLEU (interval)", "Selisih chrF (interval)", "Selisih ROUGE-L (interval)", "A lebih baik (abstrak, chrF)"],
     BARIS_T_BOOT,
     "Catatan: tanda * menandai selisih signifikan (interval tidak memuat nol)."),
    ("p", "[[G7]] menyajikan selisih skor antarmodel dalam bentuk matriks. Sel biru berarti model di baris lebih unggul "
          "daripada model di kolom, sel merah berarti sebaliknya, dan tanda bintang menandai selisih yang signifikan. Pada "
          "blok kiri atas, yaitu antara Gemma, Sahabat-AI, dan Qwen, semua sel berwarna pucat (selisih paling besar 0,59 "
          "BLEU dan 0,31 chrF), dan hanya pasangan Gemma–Qwen yang bertanda bintang. Sebaliknya, kolom Cendol dan mT5 "
          "seluruhnya bertanda bintang dengan warna pekat, sehingga kedua model ini secara meyakinkan berada di bawah tiga "
          "model teratas. Pada 100 abstrak tes pertama, selisih Gemma–Qwen hampir sama besarnya (+0,61 BLEU) tetapi belum "
          "signifikan (interval −0,12 sampai 1,38). Penambahan data tes mempersempit interval, bukan mengubah besar "
          "selisih. Karena nilai p bergantung pada ukuran data tes, besar selisih perlu dibaca bersama intervalnya "
          "{kocmi2024maze}: selisih di bawah 1 BLEU di antara tiga model teratas terlalu kecil untuk dijadikan dasar "
          "pemilihan model. Karena itu, pemilihan model untuk prototipe juga harus mempertimbangkan efisiensi."),
    ("fig", "G7", "G8_bootstrap_berpasangan.png", "Selisih BLEU (a) dan chrF (b) antarmodel pada data tes; tanda bintang menandai selisih signifikan."),
    ("h2", "Efisiensi"),
    ("p", "[[G8]] memetakan skor tes terhadap waktu total di Kaggle. Model terbaik berada di kiri atas, yaitu skor tinggi "
          "dengan waktu singkat. Gemma 4 E4B menempati posisi tersebut (BLEU 50,96 dalam 3,4 jam). Qwen3.5-4B mencapai skor "
          "yang hampir sama, tetapi memerlukan 10,4 jam, atau tiga kali lebih lama. Sahabat-AI dan Cendol memerlukan waktu "
          "yang hampir sama (6,4 dan 6,6 jam), tetapi skor Sahabat-AI 4,00 BLEU lebih tinggi. mT5 cukup cepat (4,7 jam), "
          "tetapi skornya paling rendah. Perbedaan waktu ini sebagian besar merupakan faktor implementasi, bukan sifat "
          "bawaan model. Qwen harus dijalankan pada fp32 dan kernel *linear attention*-nya tidak terpasang, sedangkan pada "
          "Sahabat-AI konfigurasi bawaan `use_cache` dalam keadaan mati sehingga harus diaktifkan secara eksplisit saat "
          "pembangkitan, yang membuat proses sekitar 12–18 kali lebih cepat."),
    ("p", "Pengujian ulang 200 abstrak juga memberi gambaran kasar kecepatan inferensi. Untuk 400 terjemahan (200 abstrak "
          "sebelum dan sesudah *fine-tuning*), mT5-XL memerlukan 40,2 menit, Gemma 4 E4B 61,7 menit, Qwen3.5-4B 89,5 "
          "menit, serta Cendol-7B dan Sahabat-AI 8B masing-masing 95,7 menit, atau sekitar 6–14 detik per abstrak. Angka "
          "ini diukur pada GPU T4 yang dibagi melalui antrean Kaggle sehingga hanya bersifat indikatif."),
    ("fig", "G8", "G9_skor_vs_waktu.png", "Skor tes sesudah *fine-tuning* terhadap waktu total di Kaggle: BLEU (a) dan chrF (b)."),
    ("h2", "Analisis kualitatif"),
    ("p", "[[T8]] membandingkan terjemahan kalimat kedua pada abstrak SINTA_0564 (83 kata). Untuk setiap model, kata yang "
          "salah atau kurang tepat dicetak tebal, dan alasannya dijelaskan pada kolom keterangan. Baris terjemahan yang "
          "dianjurkan menunjukkan padanan yang tepat untuk istilah yang bermasalah."),
    ("tab", "T8", "Contoh terjemahan kalimat kedua abstrak SINTA_0564 (JTIIK 2024); kesalahan dicetak tebal. Nilai chrF dan ROUGE-L dihitung pada seluruh abstrak.",
     ["Sumber atau model", "Kalimat", "Keterangan", "chrF", "ROUGE-L"],
     [["Sumber (Inggris)", "Although NPC crowding without a method has a faster travel time, NPC crowding with the flocking method provides interactive swarming behavior with a good level of usability.", "–", "–", "–"],
      ["Acuan (penulis)", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku berkerumun yang interaktif dengan tingkat usability yang baik.", "Acuan resmi", "–", "–"],
      ["Terjemahan yang dianjurkan", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku berkerumun yang interaktif dengan tingkat kegunaan (*usability*) yang baik.", "*crowding* = kerumunan; *travel time* = waktu tempuh; *swarming behavior* = perilaku berkerumun", "–", "–"],
      ["Sahabat-AI 8B", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku bergerombol yang interaktif dengan tingkat kegunaan yang baik.", "Benar; “bergerombol” sinonim yang sah untuk *swarming*", "86,6", "86,8"],
      ["Cendol-7B", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan **perilaku kerumunan** interaktif dengan tingkat **kebergunaan** yang baik.", "“Perilaku kerumunan” kurang tepat (seharusnya “perilaku berkerumun”); “kebergunaan” tidak lazim (seharusnya “kegunaan”)", "85,2", "86,1"],
      ["Qwen3.5-4B", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku **swarming** yang interaktif dengan tingkat kegunaan yang baik.", "*Swarming* dibiarkan dalam bahasa Inggris (seharusnya “berkerumun”)", "84,8", "86,3"],
      ["Gemma 4 E4B", "Meskipun **kepadatan** NPC tanpa metode memiliki waktu tempuh yang lebih cepat, **kepadatan** NPC dengan metode flocking memberikan perilaku **kawanan** interaktif dengan tingkat kegunaan yang baik.", "“Kepadatan” salah makna (*crowding* di sini berarti kerumunan, bukan *density*); “perilaku kawanan” kurang tepat untuk *swarming behavior*", "83,3", "84,2"],
      ["mT5-XL", "Meskipun **NPC crowding** tanpa metode memiliki waktu **perjalanan** yang lebih cepat, **NPC crowding** dengan metode flocking **menyediakan** perilaku **swarming** interaktif dengan tingkat kegunaan yang baik.", "*Crowding* dan *swarming* tidak diterjemahkan dan susunan frasanya masih Inggris; “waktu perjalanan” kurang tepat (istilahnya “waktu tempuh”); “menyediakan” kaku untuk *provides*", "71,2", "72,4"]],
     None),
    ("p", "Kelima model menangkap isi kalimat dengan benar. Perbedaannya terletak pada pilihan istilah untuk *crowding* dan "
          "*swarming*. Model dengan skor tertinggi pada abstrak ini (Sahabat-AI, Cendol, dan Qwen) memilih “kerumunan”, "
          "sama dengan penulis. Gemma memilih “kepadatan” yang salah makna. Kesalahan ini tetap ada sesudah "
          "*fine-tuning*, yang menunjukkan bahwa *fine-tuning* tidak memperbaiki semua pilihan kosakata dasar model. mT5 "
          "membiarkan dua istilah dalam bahasa Inggris dan mempertahankan susunan frasa Inggris (“NPC crowding”), sehingga "
          "skornya turun paling jauh."),
    ("p", "Contoh kedua, SINTA_0522 (180 kata), memperlihatkan sisi lain ([[T9]]). Keempat model selain mT5 menerjemahkan "
          "dengan benar dan lancar, tetapi chrF abstrak tersebut hanya 58,6–60,8. Penyebabnya, penulis mempertahankan "
          "istilah Inggris (*cyberbullying* dan nama tahapan forensik seperti *reconnaissance*) dan menambahkan satu "
          "kalimat pembuka yang tidak ada pada versi Inggris. mT5 justru mendapat chrF tertinggi pada abstrak ini (63,3) "
          "karena membiarkan *cyberbullying* dalam bahasa Inggris seperti penulis, padahal kesalahan kosakatanya paling "
          "banyak. Kasus ini menunjukkan keterbatasan metrik berbasis kecocokan teks yang dibahas pada Diskusi."),
    ("tab", "T9", "Kesalahan istilah pada abstrak SINTA_0522 (JTIIK 2024).",
     ["Istilah sumber", "mT5-XL", "Seharusnya", "Model lain"],
     [["*reconnaissance*", "**rekayasa**", "pengintaian", "pengintaian"],
      ["*prosecution*", "**prosekusi**", "penuntutan", "dituntut / penuntutan"],
      ["*scenario*", "skenario-**senario**", "skenario", "skenario"],
      ["*submitted*", "**disubmisikan**", "diajukan / diserahkan", "–"],
      ["*cyberbullying*", "cyberbullying", "perundungan siber (atau dibiarkan dalam bahasa Inggris, seperti penulis)", "perundungan siber / perundungan daring / **penindasan siber** (Cendol, janggal)"]],
     None),

    # ================================================================== 5
    ("h1", "Diskusi"),
    ("p", "Bab sebelumnya membahas setiap hasil secara terpisah. Bab ini menarik benang merah lintas hasil, "
          "menghubungkannya dengan literatur, lalu merangkum keterbatasan beserta perbaikannya."),
    ("h2", "Fine-tuning menyesuaikan gaya ke guru, bukan menambah kemampuan dasar"),
    ("p", "Bukti dari tiga arah menunjukkan hal yang sama. Kenaikan skor di data validasi jauh lebih besar daripada di "
          "data tes ([[G6]]). Loss validasi mendatar sejak akhir epoch pertama, sementara loss latih terus turun ([[G4]]). "
          "Pada model yang sudah kuat sebelum *fine-tuning*, kenaikan di data tes kecil, misalnya Gemma hanya +0,77 ROUGE-L "
          "dan +1,23 chrF. Contoh kualitatif juga menunjukkan bahwa *fine-tuning* menyeragamkan format dan istilah sesuai "
          "glosarium guru. Sebelum *fine-tuning*, Gemma menulis rumus dengan LaTeX serta memakai “diskonto” atau “imbalan”, "
          "sedangkan Sahabat-AI memakai “penghargaan”, “kesalahan”, dan “tindakan”; sesudahnya keduanya mengikuti guru "
          "(“*reward*” dan “galat”). Namun, kesalahan makna seperti “kepadatan” pada Gemma tidak diperbaiki. Temuan ini "
          "sejalan dengan hipotesis LIMA bahwa pengetahuan utama diperoleh saat pralatihan dan penyesuaian lanjutan "
          "terutama mengatur gaya keluaran {zhou2023lima}, serta dengan temuan bahwa LoRA mengubah model lebih sedikit "
          "daripada *fine-tuning* penuh {biderman2024}."),
    ("h2", "Kemampuan model dasar lebih menentukan daripada fine-tuning"),
    ("p", "Peringkat akhir mengikuti kemampuan model sebelum *fine-tuning*. Tiga model yang sudah mampu menerjemahkan sejak "
          "awal tetap berada di atas, sedangkan Cendol (berbasis LLaMA-2) dan mT5 (model pralatih mentah) tidak dapat "
          "menyusul meskipun kenaikannya besar. Model regional Indonesia generasi lama tidak otomatis lebih unggul untuk "
          "ragam ilmiah, sedangkan Sahabat-AI yang berbasis Llama 3 setara dengan model multibahasa terbaru. Dengan kata "
          "lain, pemilihan model dasar adalah keputusan yang paling berpengaruh, dan *fine-tuning* dengan data guru tidak "
          "dapat menutup selisih kemampuan dasar tersebut."),
    ("h2", "Satu epoch mungkin cukup untuk model yang kuat"),
    ("p", "Pada tiga model teratas, epoch kedua hanya menurunkan loss validasi 0,000–0,004. Untuk prototipe, pelatihan satu "
          "epoch dapat menghemat sekitar separuh waktu pelatihan tanpa kehilangan mutu yang berarti, tetapi hal ini perlu "
          "diuji langsung. Sebaliknya, Cendol dan mT5 masih membaik pada epoch kedua, sehingga keduanya mungkin memerlukan "
          "lebih banyak epoch."),
    ("h2", "Metrik berbasis string menghukum perbedaan gaya"),
    ("p", "BLEU, chrF, dan ROUGE sepakat dalam urutan model, tetapi ketiganya mengukur kecocokan teks dengan satu acuan. "
          "Pada SINTA_0522, terjemahan yang benar mendapat skor rendah karena penulis mempertahankan istilah Inggris, "
          "sementara mT5 yang paling banyak salah kosakata justru mendapat chrF tertinggi karena membiarkan "
          "*cyberbullying* tidak diterjemahkan. Kualitas acuan memengaruhi semua metrik {freitag2023}, dan BLEU tidak lagi "
          "dianjurkan sebagai satu-satunya ukuran {freitag2022; kocmi2021}. Metrik neural seperti COMET-22 dan xCOMET lebih "
          "sejalan dengan penilaian manusia {guerreiro2024xcomet; rei2022comet}, dan LLM sebagai penilai merupakan "
          "alternatif yang sedang berkembang {kocmi2023}. Penelitian ini belum memakai satu pun dari metrik tersebut "
          "sehingga selisih kecil antara tiga model teratas dapat menyembunyikan perbedaan mutu yang nyata."),
    ("h2", "Efisiensi ditentukan oleh implementasi"),
    ("p", "Selisih waktu antarmodel lebih banyak disebabkan faktor implementasi (fp32 pada Qwen, `use_cache` pada "
          "Sahabat-AI) daripada ukuran model. Dengan mutu yang setara atau sedikit lebih tinggi, serta waktu pelatihan dan "
          "inferensi yang termasuk paling singkat, Gemma 4 E4B adalah pilihan paling rasional untuk prototipe."),
    ("h2", "Keterbatasan dan perbaikannya"),
    ("p", "[[T10]] merangkum keterbatasan penelitian, dampaknya, dan perbaikan yang diusulkan beserta penelitian yang dapat "
          "dijadikan rujukan. Perbaikan ini menjadi dasar penelitian lanjutan pada bab Kesimpulan."),
    ("tab", "T10", "Keterbatasan, dampak, dan perbaikan.",
     ["No", "Keterbatasan", "Dampak pada hasil", "Perbaikan yang diusulkan", "Rujukan"],
     [["1", "Data tes 200 abstrak dari 3 jurnal; RESTI hanya 19 abstrak dan kosong pada 2025", "Selisih di bawah sekitar 0,5 BLEU belum dapat dibedakan dengan yakin; hasil belum tentu berlaku untuk gaya penulisan jurnal lain", "Perbesar data tes dari lebih banyak jurnal dengan kuota seimbang per tahun, dan laporkan besar selisih bersama interval", "{kocmi2022wmt; kocmi2024maze}"],
      ["2", "Arah asli abstrak SINTA umumnya Indonesia → Inggris, berlawanan dengan arah yang diuji", "Sisi Inggris bisa berupa *translationese* sehingga lebih mudah atau lebih sulit diterjemahkan balik", "Tambahkan data tes dari abstrak Inggris asli yang diterjemahkan penerjemah profesional (*source-original*), dan catat arah asli tiap pasangan", "{kocmi2022wmt; ni2022}"],
      ["3", "Kesetaraan pasangan tes diperiksa oleh Claude, bukan manusia", "Pasangan yang tidak setara bisa lolos dan menurunkan skor semua model", "Periksa ulang minimal 20 abstrak acak oleh validator manusia, lalu laporkan tingkat kesepakatannya", "{freitag2021}"],
      ["4", "Versi model Claude untuk batch 01–07 dan 13–20 tidak tercatat", "Mutu dan gaya guru bisa tidak seragam antarbatch", "Catat versi model dan tanggal untuk setiap batch, atau pakai satu versi untuk seluruh data", "–"],
      ["5", "Setiap model hanya dilatih satu kali (satu *seed*)", "Variasi antarpelatihan tidak diketahui; selisih kecil bisa berasal dari keacakan", "Ulangi pelatihan dengan 3 *seed* dan laporkan rata-rata serta simpangan baku", "{bui2025}"],
      ["6", "Hanya metrik berbasis string (BLEU, chrF, ROUGE) dengan satu acuan", "Terjemahan benar dengan gaya berbeda dihukum (SINTA_0522)", "Tambahkan COMET-22/xCOMET dan penilaian manusia berbasis kategori kesalahan pada sampel kecil", "{freitag2021; guerreiro2024xcomet; rei2022comet}"],
      ["7", "Model murid belajar dari acuan guru, termasuk kesalahannya", "Mutu murid dibatasi mutu guru", "Optimasi preferensi seperti CPO untuk melampaui mutu acuan", "{xu2024cpo}"],
      ["8", "Loss latih mT5 tercatat ×16 (artefak pencatatan akumulasi gradien)", "Kurva latih mT5 tidak dapat dibaca langsung", "Hitung ulang loss latih per langkah dengan *callback* sendiri pada pelatihan berikutnya", "–"],
      ["9", "Kecepatan inferensi baru diukur kasar pada GPU T4 bersama", "Pemilihan model prototipe belum didasarkan pada pengukuran inferensi yang terkendali", "Ukur waktu terjemahan per abstrak dan memori GPU saat inferensi pada perangkat yang sama", "–"]],
     None),

    # ================================================================== 6
    ("h1", "Kesimpulan"),
    ("p", "Penelitian ini menguji distilasi *closed-source LLM* sebagai guru ke lima *open-source LLM* melalui QLoRA untuk "
          "menerjemahkan abstrak informatika Inggris–Indonesia. Jawaban atas pertanyaan penelitian adalah sebagai berikut. "
          "Pertama, *fine-tuning* menaikkan skor pada semua model, tetapi pada data tes yang netral kenaikannya hanya "
          "+5,3 sampai +7,9 BLEU untuk tiga model teratas, dibandingkan sekitar +19 sampai +20 BLEU pada data validasi, "
          "sehingga sebagian besar kenaikan merupakan penyesuaian gaya terhadap guru. Kedua, pada 200 abstrak tes, Gemma "
          "4 E4B, Sahabat-AI 8B, dan Qwen3.5-4B hampir setara pada BLEU, chrF, dan ROUGE-L. Hanya selisih Gemma 4 E4B dan "
          "Qwen3.5-4B yang signifikan, itu pun tipis (+0,59 BLEU), sedangkan Cendol-7B dan mT5-XL signifikan di bawah "
          "ketiganya. Ketiga, Gemma 4 E4B paling efisien, dengan skor tertinggi dan waktu total 3,4 jam, sehingga "
          "direkomendasikan untuk prototipe situs penelusuran literatur."),
    ("p", "Penelitian lanjutan diarahkan untuk mengatasi keterbatasan pada [[T10]]. Pertama, data tes diperbesar dan "
          "diperluas ke lebih banyak jurnal, termasuk abstrak Inggris asli dengan terjemahan profesional. Kedua, evaluasi "
          "dilengkapi COMET dan penilaian manusia pada sampel kecil. Ketiga, pelatihan diulang dengan beberapa *seed* dan "
          "dibandingkan antara satu dan dua epoch untuk menguji apakah satu epoch sudah cukup. Keempat, optimasi preferensi "
          "dicoba untuk melampaui mutu guru. Kelima, kecepatan inferensi diukur secara terkendali sebelum Gemma 4 E4B "
          "dipakai pada prototipe situs penelusuran literatur."),
]
