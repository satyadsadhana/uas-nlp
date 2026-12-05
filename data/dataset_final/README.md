# Dataset final EN→ID (2.000 abstrak Scopus Computer Science 2022–2025)

- `train.csv`: 1.800 pasang (450 per tahun), dipakai penuh.
- `val.csv`: 200 pasang (50 per tahun), dipakai untuk early stopping dan pemilihan checkpoint.
- Kolom: `id`, `tahun`, `jurnal`, `abstrak_en` (sumber), `abstrak_id` (terjemahan guru, Claude).
- Terjemahan guru, jadi skor pada `val.csv` mengukur kedekatan dengan guru, bukan kualitas mutlak.
- `test.csv`: data uji, 100 abstrak `utama` + 2 `cadangan` dari jurnal SINTA 2 (JTIIK 50, JNTETI 37, RESTI 13; terbit 2022–2025). `abstrak_en` adalah abstrak Inggris dari artikel, `abstrak_id` adalah abstrak Indonesia tulisan penulis (kunci jawaban, bukan terjemahan Claude). Setiap pasangan sudah diverifikasi manual kesetaraan isinya (kolom `verifikasi` dan `catatan_verifikasi`). Notebook hanya memakai baris berperan `utama`.
