# Alur Project v2: Fine-tuning LLM Open Source untuk Terjemahan Abstrak Ilmiah Inggris→Indonesia

Draf awal, 9 November 2026. Menggantikan pendekatan lama (NMT Indonesia→Inggris dengan MarianMT/NLLB) sesuai arahan dosen. Bagian bertanda **[PUTUSKAN]** masih perlu keputusan kelompok atau konfirmasi dosen.

## Ringkasan

Abstrak berbahasa Inggris dari jurnal terindeks Scopus diterjemahkan ke bahasa Indonesia oleh LLM closed source yang kuat (guru, misalnya Claude Opus 5.5). Pasangan Inggris–Indonesia itu dipakai untuk fine-tuning LLM open source yang ringan (murid). Hasilnya dibandingkan dengan model yang sama sebelum tuning (baseline) dan dengan LLM closed source (batas atas). Pendekatan ini disebut *knowledge distillation*.

Tujuannya bukan mengalahkan LLM closed source, tapi mengukur **seberapa dekat model kecil yang gratis dan bisa dijalankan sendiri bisa menyamai kualitasnya** setelah dilatih dengan data abstrak ilmiah.

Fitur interpretasi abstrak (menjelaskan arti angka atau hasil di abstrak) bersifat opsional dan dikerjakan setelah mesin translator selesai.

## Rumusan masalah (draf)

1. Seberapa besar fine-tuning dengan data hasil distilasi meningkatkan kualitas terjemahan abstrak ilmiah Inggris→Indonesia pada LLM open source ringan?
2. Seberapa dekat kualitas model hasil tuning dengan LLM closed source?
3. Kesalahan apa yang masih sering muncul, dan apakah berkurang setelah tuning?

## Diagram alur

```mermaid
flowchart TD
    A[Scopus API<br/>abstrak bahasa Inggris] --> B[Cleaning<br/>dedup, buang abstrak rusak]
    B --> C[Guru: LLM closed source<br/>terjemahkan EN→ID]
    C --> D[QC otomatis + audit sampel]
    D --> E[Data latih + validasi]
    F[Abstrak SINTA dwibahasa<br/>terjemahan manusia] --> G[Data uji netral<br/>dicek tim]
    E --> H[Fine-tuning QLoRA<br/>LLM open source ringan]
    H --> I[Evaluasi]
    G --> I
    J[Model sebelum tuning] --> I
    K[LLM closed source] --> I
```

## Tahap 1. Pengumpulan abstrak dari Scopus

- Pakai **Scopus Search API** untuk mencari artikel, lalu **Abstract Retrieval API** untuk mengambil abstraknya. Library Python `pybliometrics` mempermudah keduanya.
- Filter pencarian (**diputuskan 15 Nov 2026, filter C**): artikel jurnal, bahasa Inggris, terbit 2022–2025, bidang Computer Science (`SUBJAREA(COMP)`). Jurnal yang juga dicap Engineering, Mathematics, atau Decision Sciences tetap masuk. Jurnal yang juga dicap bidang non-teknologi (medis, sosial, bisnis, kimia, fisika, material, dll.) dibuang. Hasilnya 583.939 artikel. Query di `UAS/scripts/sampel_harvest_scopus.py`. Query dasarnya **wajib dibungkus kurung**, karena di Scopus `AND NOT` diproses paling akhir.
- Simpan ke CSV: `doi`, `scopus_id`, `judul`, `jurnal`, `tahun`, `bidang`, `abstrak_en`.
- Target jumlah **[PUTUSKAN]**: beberapa ribu abstrak sudah cukup untuk fine-tuning LoRA. Sesuaikan dengan biaya tahap 3.

Yang perlu dicek dulu:
- **Akses abstrak.** API key saja biasanya hanya memberi metadata. Abstrak umumnya butuh request dari jaringan kampus atau VPN kampus, atau *institutional token*. Tes dulu dengan 1–2 DOI.
- **Kuota API.** Ada batas request per minggu dan per detik (lihat dashboard developer Elsevier). Skrip harus pakai jeda dan cache.
- **Aturan pemakaian.** Data Scopus untuk penelitian non-komersial, tapi teks abstrak umumnya tidak boleh disebarkan ulang. Yang bisa dibagikan: daftar DOI dan skrip.
- **API key jangan ditulis di kode atau chat.** Simpan sebagai environment variable `ELSEVIER_API_KEY`.

## Tahap 2. Cleaning

- Buang duplikat, abstrak kosong, atau abstrak yang terlalu pendek.
- Buang teks yang bukan bagian abstrak: copyright ("© 2025 Elsevier"), kata kunci, tag HTML.
- Unit terjemahan **[PUTUSKAN]**:
  - **Per abstrak utuh** (disarankan untuk LLM): konteksnya lengkap dan prosesnya lebih sederhana.
  - **Per kalimat**: lebih mudah dievaluasi, tapi konteks antarkalimat hilang.

## Tahap 3. Membuat data latih dengan LLM guru

- LLM closed source menerjemahkan abstrak Inggris ke bahasa Indonesia.
- Prompt yang konsisten: register akademik formal, istilah teknis yang lazim dibiarkan dalam bahasa Inggris (misalnya *machine learning*), angka dan satuan dipertahankan, format desimal Indonesia memakai koma.
- QC otomatis untuk setiap pasangan:
  - hasilnya benar-benar bahasa Indonesia (deteksi bahasa),
  - rasio panjang wajar,
  - angka di sumber muncul di terjemahan,
  - tidak ada bagian yang terpotong.
- Audit manual: ambil acak ±100 pasang, beri label baik / salah kecil / salah fatal, lalu laporkan persentasenya.

Yang perlu dicek dulu:
- **Biaya.** Hitung biaya per abstrak dengan sampel kecil (misalnya 20 abstrak) sebelum menerjemahkan semuanya. Kalau mahal, pakai model yang lebih murah dari keluarga yang sama untuk data latih.
- **Ketentuan layanan.** Beberapa penyedia membatasi pemakaian output untuk melatih model lain. Cek ketentuan penyedia yang dipakai dan konfirmasi ke dosen.

## Tahap 4. Data uji yang netral

Kunci jawaban data uji **tidak boleh buatan LLM guru**. Kalau buatan guru, guru otomatis menang karena dinilai dengan jawabannya sendiri, dan murid yang meniru guru ikut diuntungkan.

Pilihan **[PUTUSKAN]**:
- **A (disarankan): abstrak jurnal SINTA dwibahasa.** Sisi Inggris jadi input, sisi Indonesia (tulisan asli penulis) jadi kunci jawaban. Bisa memakai hasil harvesting OAI-PMH dari pendekatan lama (7 jurnal, terbitan 2025–2026). Keterbatasan: teks Inggris di jurnal itu sendiri terjemahan dari bahasa Indonesia.
- **B: abstrak Scopus yang diterjemahkan atau disunting manusia.** Hasil guru disunting ulang oleh tim. Masih sedikit menguntungkan guru, jadi sebutkan sebagai keterbatasan.

Ukuran: ±300–500 segmen, dicek manual oleh tim dan dibagi rata antaranggota. Data uji tidak boleh tumpang tindih dengan data latih.

## Tahap 5. Fine-tuning LLM open source ringan

- **Keputusan model (22 November 2026): bandingkan 5 model open-weight** (arahan dosen: lima model open-source berukuran sekitar 3–7B; GPT/Gemini tidak dipakai). Utamanya tetap membandingkan model yang sama sebelum dan sesudah fine-tuning.

  | # | Model | Ukuran | Rilis | Peran dalam perbandingan |
  |---|---|---|---|---|
  | 1 | Qwen3.5-4B | 4B | Maret 2026 | LLM multibahasa terbaru, Apache 2.0, ada versi base |
  | 2 | Gemma 4 E4B | ~4B efektif | April 2026 | LLM Google terbaru, Apache 2.0 |
  | 3 | Cendol-LLaMA2-7B-Instruct | 7B | April 2024 | Model khusus bahasa Indonesia |
  | 4 | Sahabat-AI 8B (Llama-3) | 8B | November 2024 | Model Indonesia kedua (GoTo dan Indosat), dilatih lanjutan ~50B token berbahasa Indonesia dan daerah |
  | 5 | mT5-XL | ~3,7B | 2020/2021 | Pembanding seq2seq encoder-decoder (bukan LLM decoder) |

  Catatan keputusan:
  - Merak-7B tidak dipilih: proyek individu, basis lama (Llama-2/Mistral), hanya data Wikipedia Indonesia, dan lisensi non-komersial.
  - Sahabat-AI 8B sedikit di atas batas 7B; **perlu izin dosen**. Bila ditolak, ganti dengan Llama-3.2-3B atau Qwen3.5-9B (bukan Merak).
  - Belum dipastikan: dukungan library fine-tuning (Unsloth/TRL/transformers) untuk Qwen3.5 dan Gemma 4 di Kaggle T4 (tanpa bf16 penuh); uji satu run kecil dulu. Cadangan bila bermasalah: Llama-3.2-3B dan Qwen2.5-7B-Instruct. Klaim "201 bahasa" Qwen3.5 belum terverifikasi di model card resmi. Memori Gemma 4 E4B belum dicek (ukuran "efektif").
  - Urutan pengerjaan bila waktu mepet: Qwen3.5-4B, Gemma 4 E4B, Cendol, Sahabat-AI, terakhir mT5-XL.
  - Semua berstatus open-weight (bobot terbuka), bukan open-source penuh karena data latih umumnya tidak dipublikasikan. Gunakan istilah "open-weight" di laporan.
- Metode: **QLoRA** (LoRA di model 4-bit), misalnya dengan Unsloth atau Hugging Face TRL. Muat di GPU gratis Colab atau Kaggle (T4).
- Format data: instruksi, misalnya "Terjemahkan abstrak ilmiah berikut ke bahasa Indonesia:" diikuti abstrak Inggris, dengan jawaban berupa terjemahan guru.
- Simpan checkpoint per epoch, dan pakai early stopping berdasarkan data validasi.

## Tahap 6. Evaluasi

Sistem yang dibandingkan, semuanya pada data uji yang sama:

| Sistem | Peran |
|---|---|
| LLM open source sebelum tuning | Baseline (batas bawah) |
| LLM open source sesudah tuning | Model kami |
| LLM guru (closed source) | Batas atas |
| LLM closed source lain, misalnya GPT atau Gemini (opsional) | Pembanding tambahan |
| Google Translate (opsional) | Pembanding mesin penerjemah umum |

Metrik:
- **Otomatis:** BLEU (sacreBLEU), chrF, COMET.
- **Manual:** error analysis MQM ringkas pada ±100 segmen (terminologi, omisi/adisi, salah makna, grammar, register akademik; minor/mayor). Sekitar 50 segmen dinilai dua orang, lalu dihitung Cohen's Kappa.
- **Hasil utama, celah yang tertutup:** (skor sesudah tuning − skor sebelum tuning) ÷ (skor guru − skor sebelum tuning). Contoh: 80% berarti model kecil menutup 80% selisih dengan guru.

## Tahap 7 (opsional). Interpretasi abstrak

Setelah mesin translator selesai: model diberi abstrak, lalu menjelaskan arti angka atau hasil penting di dalamnya (misalnya "akurasi 91,48% berarti …"). Perlu dataset dan evaluasi tersendiri, jadi dikerjakan hanya kalau waktunya tersisa.

## Yang bisa dipakai ulang dari pendekatan lama

- Skema harvesting OAI-PMH dan daftar 7 jurnal SINTA yang memuat abstrak dwibahasa, untuk data uji pilihan A. Catatan: endpoint JuTISI terakhir diblokir Cloudflare untuk akses skrip, jadi perlu dites ulang.
- Rubrik error analysis MQM, Cohen's Kappa, dan metrik BLEU/chrF/COMET.
- Struktur deck presentasi: problem, urgensi, rumusan masalah, usulan, metodologi, dataset.

## Ukuran data latih: dasar dari literatur (riset 15 November 2026)

Belum ditemukan penelitian yang persis sama (LLM open source + distilasi + abstrak ilmiah + Inggris→Indonesia). Penelitian terdekat dan jumlah datanya:

| Penelitian | Setup | Jumlah data latih | Temuan |
|---|---|---|---|
| Vieira dkk. (AMTA 2024) | Llama 3 8B Instruct, QLoRA (r=64), EN→5 bahasa, domain software | Diuji 1k, 2k, 5k, 10k, 14,7k, 100k+ segmen | 1k dan 2k **lebih buruk** dari baseline. Mulai naik di **≥5k**. 14,7k: +4,8 BLEU, +16,9 COMET rata-rata. 100k+: +13,7 BLEU, +25 COMET. |
| Paper Arab–Rusia ilmiah (arXiv 2606.30943) | Qwen2.5-7B QLoRA (r=8); sisi Rusia **dibuat LLM** (Gemma-3-4B, LLaMA-3.1-8B) | 12.000 pasang ilmiah + 14.878 umum; uji 1.500 | BLEU 18,79 → 23,15 (+4,36). Few-shot tanpa tuning tidak membantu. |
| LLM multi-domain (arXiv 2410.02631) | LLaMA-2-7B, LoRA (dim 8) | 10.000 contoh per domain | Fine-tuning menaikkan kualitas in-domain. |
| ALMA (ICLR 2024) | LLaMA-2-7B | Ablasi 10K–20M; resep akhir 58K contoh untuk 10 arah | 10K–100K sudah cukup; data terlalu banyak (5M–20M) justru menurunkan kualitas. |
| ACADATA (2025) | LLM 2B dan 7B | ±1,5 juta paragraf abstrak, 96 arah | +12,4 / +6,1 d-BLEU. Skala jauh di atas kemampuan project kita. |

Satuan di penelitian-penelitian ini umumnya **segmen atau kalimat**, bukan abstrak. Sampel CSV kita rata-rata ±7 kalimat per abstrak (65 pasang dari 9 abstrak).

**Usulan angka:**
- Data latih: **±2.000 abstrak ≈ 13.000–14.000 pasang kalimat**, setara dengan rentang 10k–15k yang terbukti efektif. Batas bawah aman: **800 abstrak (≈5.000 kalimat)**. Di bawah itu, kualitas berisiko malah turun.
- Validasi: ±200 abstrak.
- Data uji: 300–500 pasang kalimat dari abstrak SINTA (terjemahan manusia).
- Guru diminta menerjemahkan per kalimat dengan konteks abstrak utuh (output bernomor), supaya pasangan kalimatnya langsung selaras.
- Opsional, menambah nilai penelitian: latih dengan 1k, 2,5k, 5k, 10k, dan semua data, lalu buat kurva ukuran data vs kualitas.

## Daftar keputusan sebelum mulai

1. Bidang: tetap informatika atau dibuka?
2. Unit terjemahan: per abstrak atau per kalimat?
3. LLM guru: model apa, dan berapa anggarannya?
4. Data uji: **diputuskan 22 November 2026**, pilihan A dengan jurnal SINTA 1–2 saja, ±100 abstrak, diuji sekali jalan bersama training. Rencana lengkap di `Rencana Data Tes SINTA 1-2.md`.
5. Model murid: **diputuskan 22 November 2026**, lima model (lihat Tahap 5). Sisa: izin dosen untuk Sahabat-AI 8B dan uji kelayakan di Kaggle.
6. Apakah akses abstrak Scopus berhasil dari jaringan kampus? (tes skrip kecil)
7. Konfirmasi ke dosen: maksud "ambil dokumennya" itu abstrak saja atau teks lengkap?
