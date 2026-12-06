# Referensi baru untuk revisi Progress 3

Semua entri di bawah sudah dicek ke sumber resminya pada 2026-12-05 (Crossref, ACL Anthology, PMLR, atau arXiv).
Judul, penulis, tahun, halaman, dan DOI diambil dari sumber itu, bukan dari ingatan. Formatnya APA 7.

## Hitungan

| | Jumlah |
|---|---|
| Referensi di paper sekarang | 42 |
| Yang terbit 2022–2026 | 32 (2022: 4, 2023: 10, 2024: 14, 2025: 4) |
| Referensi baru | 20 (19 di antaranya terbit 2022–2026) |
| **Total setelah revisi** | **62, dengan 51 terbit 2022–2026** |

Referensi lama (Papineni 2002, Koehn 2004, Kim & Rush 2016, Popović 2017, Post 2018, dan lima referensi 2021) tetap
dipakai karena merupakan sumber asli metode (BLEU, bootstrap, distilasi tingkat urutan, chrF, sacreBLEU, mT5, dan lainnya).
Lin (2004) untuk ROUGE ditambahkan dengan alasan yang sama.

## Daftar dan tempat sitasinya

### A. Urgensi: hambatan bahasa Inggris dalam sains (Pendahuluan, Abstrak)

| Kunci | APA 7 | Sumber | Dipakai untuk |
|---|---|---|---|
| amano2023 | Amano, T., Ramírez-Castañeda, V., Berdejo-Espinola, V., Borokini, I., Chowdhury, S., Golivets, M., González-Trujillo, J. D., Montaño-Centellas, F., Paudel, K., White, R. L., & Veríssimo, D. (2023). The manifold costs of being a non-native English speaker in science. *PLOS Biology, 21*(7), e3002184. https://doi.org/10.1371/journal.pbio.3002184 | Crossref | Peneliti yang bukan penutur asli bahasa Inggris menanggung beban tambahan (waktu dan usaha) saat membaca dan menulis literatur berbahasa Inggris |
| steigerwald2022 | Steigerwald, E., Ramírez-Castañeda, V., Brandt, D. Y. C., Báldi, A., Shapiro, J. T., Bowker, L., & Tarvin, R. D. (2022). Overcoming language barriers in academia: Machine translation tools and a vision for a multilingual future. *BioScience, 72*(10), 988–998. https://doi.org/10.1093/biosci/biac062 | Crossref | Terjemahan mesin sebagai alat untuk mengurangi hambatan bahasa di dunia akademik |

### B. Tren LLM untuk terjemahan mesin (Pendahuluan, Penelitian Terkait)

| Kunci | APA 7 | Sumber | Dipakai untuk |
|---|---|---|---|
| jiao2023 | Jiao, W., Wang, W., Huang, J., Wang, X., Shi, S., & Tu, Z. (2023). *Is ChatGPT a good translator? Yes with GPT-4 as the engine* (arXiv:2301.08745). arXiv. https://doi.org/10.48550/arXiv.2301.08745 | arXiv (pracetak) | Evaluasi awal ChatGPT/GPT-4 sebagai penerjemah |
| robinson2023 | Robinson, N., Ogayo, P., Mortensen, D. R., & Neubig, G. (2023). ChatGPT MT: Competitive for high- (but not low-) resource languages. In *Proceedings of the Eighth Conference on Machine Translation* (pp. 392–418). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.wmt-1.40 | ACL Anthology | LLM kuat untuk bahasa bersumber daya tinggi, lemah untuk bahasa bersumber daya rendah |
| lyu2024 | Lyu, C., Du, Z., Xu, J., Duan, Y., Wu, M., Lynn, T., Aji, A. F., Wong, D. F., & Wang, L. (2024). A paradigm shift: The future of machine translation lies with large language models. In *Proceedings of the 2024 Joint International Conference on Computational Linguistics, Language Resources and Evaluation (LREC-COLING 2024)* (pp. 1339–1352). ELRA and ICCL. https://aclanthology.org/2024.lrec-main.120/ | ACL Anthology | Pergeseran paradigma terjemahan mesin ke LLM |
| pang2025 | Pang, J., Ye, F., Wong, D. F., Yu, D., Shi, S., Tu, Z., & Wang, L. (2025). Salute the classic: Revisiting challenges of machine translation in the age of large language models. *Transactions of the Association for Computational Linguistics, 13*, 73–95. https://doi.org/10.1162/tacl_a_00730 | Crossref | Tantangan klasik terjemahan mesin (mis. ketidaksesuaian domain) masih ada di era LLM |

### C. Teknik prompting untuk terjemahan (Metodologi: prompt)

| Kunci | APA 7 | Sumber | Dipakai untuk |
|---|---|---|---|
| schulhoff2024 | Schulhoff, S., Ilie, M., Balepur, N., Kahadze, K., Liu, A., Si, C., Li, Y., Gupta, A., Han, H., Schulhoff, S., Dulepet, P. S., Vidyadhara, S., Ki, D., Agrawal, S., Pham, C., Kroiz, G., Li, F., Tao, H., Srivastava, A., . . . Resnik, P. (2024). *The prompt report: A systematic survey of prompt engineering techniques* (arXiv:2406.06608). arXiv. https://doi.org/10.48550/arXiv.2406.06608 | arXiv (pracetak) | Taksonomi dan nama teknik: *role prompting*, *few-shot*, spesifikasi format keluaran |
| sahoo2024 | Sahoo, P., Singh, A. K., Saha, S., Jain, V., Mondal, S., & Chadha, A. (2024). *A systematic survey of prompt engineering in large language models: Techniques and applications* (arXiv:2402.07927). arXiv. https://doi.org/10.48550/arXiv.2402.07927 | arXiv (pracetak) | Definisi *zero-shot* dan *few-shot prompting* |
| vilar2023 | Vilar, D., Freitag, M., Cherry, C., Luo, J., Ratnakar, V., & Foster, G. (2023). Prompting PaLM for translation: Assessing strategies and performance. In *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 15406–15427). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.acl-long.859 | ACL Anthology | Strategi prompt untuk terjemahan; mutu contoh lebih penting daripada jumlahnya |
| zhang2023prompt | Zhang, B., Haddow, B., & Birch, A. (2023). Prompting large language model for machine translation: A case study. In *Proceedings of the 40th International Conference on Machine Learning* (Vol. 202, pp. 41092–41110). PMLR. https://proceedings.mlr.press/v202/zhang23m.html | PMLR | Pilihan templat prompt dan contoh memengaruhi mutu terjemahan, jadi templat perlu dibuat seragam |
| garcia2023 | Garcia, X., Bansal, Y., Cherry, C., Foster, G., Krikun, M., Johnson, M., & Firat, O. (2023). The unreasonable effectiveness of few-shot learning for machine translation. In *Proceedings of the 40th International Conference on Machine Learning* (Vol. 202, pp. 10867–10878). PMLR. https://proceedings.mlr.press/v202/garcia23a.html | PMLR | Sedikit contoh berkualitas sudah efektif untuk terjemahan |
| agrawal2023 | Agrawal, S., Zhou, C., Lewis, M., Zettlemoyer, L., & Ghazvininejad, M. (2023). In-context examples selection for machine translation. In *Findings of the Association for Computational Linguistics: ACL 2023* (pp. 8857–8873). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.findings-acl.564 | ACL Anthology | Pemilihan contoh dalam prompt memengaruhi mutu dan kesesuaian domain |
| ghazvininejad2023 | Ghazvininejad, M., Gonen, H., & Zettlemoyer, L. (2023). *Dictionary-based phrase-level prompting of large language models for machine translation* (arXiv:2302.07856). arXiv. https://doi.org/10.48550/arXiv.2302.07856 | arXiv (pracetak) | Menyertakan padanan kamus di dalam prompt membantu terjemahan kata langka (dasar pemakaian glosarium) |
| moslem2023adaptive | Moslem, Y., Haque, R., Kelleher, J. D., & Way, A. (2023). Adaptive machine translation with large language models. In *Proceedings of the 24th Annual Conference of the European Association for Machine Translation* (pp. 227–237). European Association for Machine Translation. https://aclanthology.org/2023.eamt-1.22/ | ACL Anthology | Adaptasi domain lewat konteks prompt (contoh dan terminologi) |
| moslem2023term | Moslem, Y., Romani, G., Molaei, M., Kelleher, J. D., Haque, R., & Way, A. (2023). Domain terminology integration into machine translation: Leveraging large language models. In *Proceedings of the Eighth Conference on Machine Translation* (pp. 902–911). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.wmt-1.82 | ACL Anthology | Integrasi glosarium istilah domain ke terjemahan LLM |
| bogoychev2023 | Bogoychev, N., & Chen, P. (2023). Terminology-aware translation with constrained decoding and large language model prompting. In *Proceedings of the Eighth Conference on Machine Translation* (pp. 890–896). Association for Computational Linguistics. https://doi.org/10.18653/v1/2023.wmt-1.80 | ACL Anthology | Prompt yang memuat terminologi menjaga konsistensi istilah |

### D. Metrik tambahan (Metodologi: evaluasi)

| Kunci | APA 7 | Sumber | Dipakai untuk |
|---|---|---|---|
| lin2004 | Lin, C.-Y. (2004). ROUGE: A package for automatic evaluation of summaries. In *Text Summarization Branches Out* (pp. 74–81). Association for Computational Linguistics. https://aclanthology.org/W04-1013/ | ACL Anthology | Definisi ROUGE-1, ROUGE-2, ROUGE-L (sumber asli metode; terbit sebelum 2022) |

### E. Rujukan perbaikan keterbatasan (Diskusi, Tabel 8)

Ditambahkan 2026-12-06. Dicek di halaman ACL Anthology masing-masing.

| Kunci | APA 7 | Sumber | Dipakai untuk |
|---|---|---|---|
| kocmi2022wmt | Kocmi, T., Bawden, R., Bojar, O., Dvorkovich, A., Federmann, C., Fishel, M., Gowda, T., Graham, Y., Grundkiewicz, R., Haddow, B., Knowles, R., Koehn, P., Monz, C., Morishita, M., Nagata, M., Nakazawa, T., Novák, M., Popel, M., & Popović, M. (2022). Findings of the 2022 Conference on Machine Translation (WMT22). In *Proceedings of the Seventh Conference on Machine Translation* (pp. 1–45). Association for Computational Linguistics. https://doi.org/10.18653/v1/2022.wmt-1.1 | ACL Anthology | Butir 1 dan 2: data tes WMT dibuat dari beberapa domain, sekitar 2.000 kalimat, dan berupa teks asli bahasa sumber (*source-original*) untuk menghindari efek *translationese* |
| kocmi2024maze | Kocmi, T., Zouhar, V., Federmann, C., & Post, M. (2024). Navigating the metrics maze: Reconciling score magnitudes and accuracies. In *Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)* (pp. 1999–2014). Association for Computational Linguistics. https://doi.org/10.18653/v1/2024.acl-long.110 | ACL Anthology | Butir 1: nilai p bergantung pada ukuran data tes, sehingga besar selisih skor juga perlu dilaporkan bersama interval |
| ni2022 | Ni, J., Jin, Z., Freitag, M., Sachan, M., & Schölkopf, B. (2022). Original or translated? A causal analysis of the impact of translationese on machine translation performance. In *Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies* (pp. 5303–5320). Association for Computational Linguistics. https://doi.org/10.18653/v1/2022.naacl-main.389 | ACL Anthology | Butir 2: arah terjemahan manusia pada data memengaruhi kinerja terjemahan mesin, sehingga arah asli data tes perlu dicatat dan dipisahkan |
| bui2025 | Bui, N. T., Savova, G. K., & Wang, L. (2025). Assessing the macro and micro effects of random seeds on fine-tuning large language models. In *Proceedings of the 14th International Joint Conference on Natural Language Processing and the 4th Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics* (pp. 41–46). Association for Computational Linguistics. https://doi.org/10.18653/v1/2025.ijcnlp-short.3 | ACL Anthology | Butir 5: *random seed* menimbulkan variasi skor yang berarti pada *fine-tuning* LLM, termasuk dengan LoRA, sehingga pelatihan perlu diulang dengan beberapa *seed* |

Catatan sitasi: sudah ada Kocmi, Avramidis, et al. (2024) untuk laporan WMT24. Karena ada dua karya Kocmi tahun 2024,
tulis "Kocmi, Avramidis, et al., 2024" (WMT24) dan "Kocmi, Zouhar, et al., 2024" (*metrics maze*), termasuk di P2
Pendahuluan yang sekarang menulis "Kocmi et al., 2024". Kocmi et al. (2022) dan Kocmi et al. (2021) cukup dibedakan
dengan tahun.

## Catatan

- Empat entri berstatus **pracetak arXiv** (jiao2023, schulhoff2024, sahoo2024, ghazvininejad2023). Keempatnya banyak
  dirujuk, tetapi belum terbit di jurnal atau konferensi menurut data arXiv. Kalau dosen hanya menerima publikasi
  *peer-reviewed*, keempatnya bisa dibuang dan total 2022–2026 tetap 43.
- Schulhoff et al. punya 31 penulis. Sesuai APA 7, entri di atas memuat 19 penulis pertama, lalu ". . .", lalu
  penulis terakhir (Resnik, P.).
- Garcia et al. (2023) di PMLR mencantumkan 7 penulis. Versi arXiv-nya mencantumkan 8 (ada Fangxiaoyu Feng). Ikuti versi PMLR.
