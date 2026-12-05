# docs/

Catatan kerja, presentasi, dan bahan konsultasi. Isinya bukan kode, tetapi menjelaskan *mengapa* keputusan proyek
diambil.

> Catatan di `catatan/` ditulis sebelum perapian folder (2026-12-05). Path yang disebut di dalamnya bisa saja path
> lama. Tabel di bawah memetakan path lama ke path baru.

## catatan/ (urut kronologis)

| Berkas | Isi |
|---|---|
| `Proposal Awal v1 - Penerjemahan Mesin Indonesia-Inggris.md` | Proposal pertama (7 Nov): arah ID→EN, korpus dari jurnal SINTA, uji coba sumber data OAI-PMH |
| `Rencana Project - Penjelasan untuk Dosen.md` | Pivot ke distilasi LLM EN→ID, penjelasan untuk dosen |
| `Panduan Presentasi - File yang Dibuka.md` | Urutan file yang dibuka saat presentasi progres 16 Nov |
| `Rencana Prototype Website.md` | Rencana prototipe penerjemah berbasis web |
| `Percakapan Session - Desain PPT sampai Pengumpulan Data.md` | Log sesi kerja: desain slide sampai panen Scopus |
| `Rencana Terjemahan 2000 Abstrak.md` | Rencana pembagian 20 batch terjemahan guru |
| `Alur Project v2 - LLM Inggris ke Indonesia.md` | Rencana besar versi 2 dan keputusan yang masih terbuka |
| `Rencana Data Tes SINTA 1-2.md` | Rencana dan hasil verifikasi data tes SINTA |
| `Konteks Session - Training sampai Hasil Qwen dan mT5.md` | Ringkasan teknis training lima model, kendala per model |
| `Rekap Hasil 5 Model.md` | **Rekap angka final**, bootstrap, pengamatan, sisa pekerjaan |
| `Contoh Kualitatif Terjemahan.md` | Contoh terjemahan per model untuk paper (SINTA_0564, SINTA_0522) |

## presentasi/

| Berkas | Isi |
|---|---|
| `Proposal Penerjemahan Mesin Abstrak Ilmiah.pptx`, `Presentasi Proposal NMT Abstrak Ilmiah.pdf` | Presentasi proposal |
| `Presentasi Progres UAS NMT Abstrak Ilmiah.pptx`, `... v2.pptx` | Draf slide progres |
| `Progres UAS NLP Kelompok 9.pptx`, `NLP Progress UAS_Kelompok 9.pdf` | Slide progres yang dipresentasikan |

## konsultasi_dosen/ (tidak di-commit)

Rekaman dan transkrip otomatis konsultasi progres dengan dosen tanggal 16 November 2026. Salah satu yang dibahas:
data uji sebaiknya memakai abstrak SINTA tulisan manusia, bukan terjemahan Claude. Transkripnya kasar karena
dibuat otomatis. Folder ini disimpan lokal saja karena memuat suara dan ucapan dosen.

## Peta path lama → baru

| Lama | Baru |
|---|---|
| `kaggle/dataset_final/` | `data/dataset_final/` |
| `kaggle/notebook_<model>[_smoke]/` | `notebooks/kaggle/<model>[_smoke]/` |
| `kaggle/hasil_qwen/hasil_qwen35_4b/` | `hasil/qwen35_4b/` |
| `kaggle/hasil_mt5/hasil_mt5_xl/` | `hasil/mt5_xl/` |
| `hasil/hasil_gemma4_e4b/hasil_gemma4_e4b/` | `hasil/gemma4_e4b/` |
| `hasil/hasil_sahabatai_8b/`, `hasil/hasil_cendol_7b/` | `hasil/sahabatai_8b/`, `hasil/cendol_7b/` |
| `hasil/*.ipynb` (notebook anggota) | `notebooks/hasil_run/qlora_<model>_hasil.ipynb` |
| `pembagian/notebook_training/` | `notebooks/kaggle/` + `notebooks/PANDUAN.md` |
| `pembagian/orangN/`, `pembagian/hasil/orangN/` | `data/terjemahan/paket_teman/kirim/orangN/`, `.../kembali/orangN/` |
| `pembagian/PROMPT.md` | `data/terjemahan/paket_teman/PROMPT.md` |
| `data/scopus_*`, `data/hitungan_scopus.json`, ... | `data/scopus/` |
| `data/terjemahan/_src_*.txt`, `batch01_*` | `data/terjemahan/batch01/` |
| `scripts/<skrip>.py` | `scripts/<tahap>/<skrip>.py` (lihat `scripts/README.md`) |
| `notebooks/uji_coba_qlora_batch01.ipynb`, `kaggle/*batch01*` | `arsip/uji_coba_batch01/` |
| `kaggle/smoke_out/` | dihapus; log dan skornya di `arsip/smoke_test/log/` |
| `contoh_label_jurnal.md` | `data/terjemahan/contoh_label_jurnal.md` |
| `*.md`, `*.pptx`, `*.pdf` di root | `docs/catatan/`, `docs/presentasi/` |
