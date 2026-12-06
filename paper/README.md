# paper/

Paper UAS: *Machine Translation Abstrak Ilmiah Informatika Inggris–Indonesia dengan Distilasi LLM dan QLoRA:
Perbandingan Lima Model Open-Weight*. Isinya ditulis sebagai kode Python, lalu dirakit menjadi DOCX di atas template
dosen.

```
paper/
├── RANCANGAN.md              rencana awal: alur, isi tiap bagian, daftar visual, keputusan
├── FEEDBACK_DOSEN_Progress3.md   feedback dosen atas Progress 3 (apa adanya)
├── revisi_progress3/
│   ├── BAHAN_REVISI.md       draf siap tempel per feedback + checklist
│   └── referensi_baru.md     16 referensi baru yang sudah diverifikasi (APA 7)
├── template/
│   └── Format UAS FP Paper.docx   template dari dosen (Letter, satu kolom)
├── output/
│   ├── paper.docx, paper.pdf      hasil build.py (draf 1, 24 Nov)
│   └── Kelompok I_Progress 3_Machine Translation (revisi validasi ahli).docx   ← versi TERBARU (25 Nov), diedit manual
└── script/
    ├── content.py            isi paper: abstrak, bab, gambar, tabel (dengan penanda sitasi)
    ├── references.py         daftar pustaka terverifikasi, APA 7 (dihasilkan build_refs.py)
    ├── build_refs.py         ambil metadata dari Crossref/DataCite dan cocokkan judulnya
    ├── refs_raw/             bib ACL Anthology dan XML arXiv mentah + skrip unduhnya
    ├── cite.py               pengurai {sitasi} dan [[G1]]/[[T1]]
    ├── figures.py            G1–G10 dari data di hasil/ dan data/ (+ G5b: loss latih dan validasi per langkah)
    ├── g1_hitamputih.py      G1 (alur penelitian) versi hitam putih, termasuk langkah validasi ahli
    ├── g1_revisi.py          G1 revisi: Mulai/Selesai, diawali pengumpulan data, evaluasi + ROUGE
    ├── figures/              PNG 300 dpi
    ├── check_content.py      cek sitasi, rujukan silang, jumlah kata, dan angka terhadap hasil/rekap_skor.csv
    └── build.py              rakit DOCX (dan PDF lewat Word dengan --pdf)
```

## Versi terbaru

`script/content.py` memuat revisi Progress 3 (2026-12-06): teks tab "Salinan Rapi" di Google Docs, semua draf di
`revisi_progress3/BAHAN_REVISI.md`, dan skor tes 200 abstrak (`hasil/rekap_uji200.csv`, `hasil/bootstrap_uji200.csv`).
Tabel skor, ROUGE, dan bootstrap dibaca langsung dari CSV itu. `build.py` menghasilkan
`output/Kelompok I_Progress 3_Machine Translation (revisi).docx` (+ `.pdf` dengan `--pdf`). Daftar pustaka hanya
memuat referensi yang dikutip.

## Penanda di content.py

| Penanda | Hasil |
|---|---|
| `{zhu2024}` / `{a; b}` | sitasi dalam kurung: (Zhu et al., 2024) |
| `{n:zhu2024}` | sitasi naratif: Zhu et al. (2024) |
| `[[G3]]`, `[[T2]]` | "Gambar 3", "Tabel 2"; nomor dihitung otomatis menurut urutan muncul |
| `*teks*` | huruf miring (istilah asing pada kemunculan pertama) |

Kunci sitasi harus ada di `references.py`. Kalau tidak ada, `check_content.py` melaporkannya.

## Membangun ulang

```bash
cd paper/script
python figures.py          # gambar G2–G10 dan G5b (data tes dari hasil/*/uji200)
python g1_revisi.py        # G1 revisi (Mulai/Selesai)
python check_content.py    # cek sebelum build
python build.py            # output/Kelompok I_Progress 3_Machine Translation (revisi).docx
python build.py --pdf      # + PDF (butuh Microsoft Word dan docx2pdf)
```

`build.py` memakai template dosen di `template/`.
