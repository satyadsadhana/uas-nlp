# Rencana Terjemahan 2.000 Abstrak (Data Latih)

Draf 20 November 2026. Belum dikerjakan; menunggu persetujuan.

## 1. Ringkasan

| | |
|---|---|
| Target | 2.000 abstrak terjemahan (sudah ada 100 di batch 1, kurang **1.900**) |
| Penerjemah | Claude Opus 5.5 di Claude Code, dengan prompt yang sama seperti batch 1 |
| Validasi | QC otomatis tiap batch + **expert judgment** (penilai ELPT/TOEFL ≥ 600) pada sampel |
| Unit kerja | Batch berisi 100 abstrak (25 per tahun) → **batch 02 sampai batch 20** |
| Perkiraan ukuran | ±386 ribu kata Inggris, ±16 ribu kalimat |

## 2. Pemilihan abstrak

- Sumber: 2.500 abstrak yang belum diterjemahkan (625 per tahun).
- Diambil **1.900 secara acak, 475 per tahun** (seed tetap), lalu diacak ke 19 batch. Setiap batch berisi 25 abstrak per tahun.
- Karena tiap batch adalah sampel acak, batch-batch awal bisa langsung dipakai untuk **kurva jumlah data**: 100 (batch 1), 500 (batch 1–5), 1.000 (batch 1–10), 2.000 (semua).
- **Sisa 600 abstrak** jadi cadangan: pengganti abstrak yang gagal QC atau ditolak penilai.
- Abstrak yang rumusnya hilang tanpa penanda (seperti SCO_1461) ditandai saat QC dan diganti dari cadangan. Abstrak dengan "(Formula presented.)" tetap dipakai, sesuai keputusan sebelumnya.

## 3. Pembagian data

| Bagian | Jumlah | Keterangan |
|---|---|---|
| Latih | ±1.800 | Untuk fine-tuning kelima model |
| Validasi | ±200 | Untuk early stopping dan memilih checkpoint; diambil acak 10 per batch |
| Uji | ±80 | **Bukan dari sini**, tetapi dari abstrak SINTA 1–2 (terjemahan manusia) |

## 4. Alur per batch

1. **Siapkan:** skrip membuat `batchNN_daftar_id.csv` dan 10 file sumber berisi 10 abstrak.
2. **Terjemahkan:** Claude menerjemahkan 10 abstrak per file dengan prompt standar dan glosarium (bagian 5), lalu hasilnya disimpan ke `_tgt_XX.txt`.
3. **Gabung dan QC otomatis** (`gabung_terjemahan.py`): pasangan lengkap, angka cocok, rasio panjang 0,9–1,6, terdeteksi bahasa Indonesia.
4. **Perbaiki:** abstrak yang ditandai dicek ulang dan diterjemahkan ulang bila memang salah.
5. **Simpan:** `batchNN_paralel.csv` dan halaman review `review_batchNN.html` untuk penilai.

Setiap batch disimpan di foldernya sendiri (`data/terjemahan/batchNN/`), supaya file batch yang berbeda tidak tercampur. Skrip gabung perlu sedikit diubah untuk ini.

## 5. Menjaga konsistensi

- **Prompt tetap sama** untuk semua batch, yaitu prompt di lampiran rencana project.
- **Glosarium istilah** dibuat dari batch 1 dan ditambah tiap batch. Contoh: performance → kinerja, image → citra, noise → derau, framework → kerangka, error → galat; dataset, baseline, state-of-the-art, real-time tetap dalam bahasa Inggris.
- **Cek konsistensi otomatis** tiap 5 batch: menghitung variasi istilah (misalnya "kinerja" vs "performa"), lalu menyeragamkan yang menyimpang.

## 6. Expert judgment (validasi penilai ahli)

Sesuai arahan dosen: terjemahan Claude divalidasi oleh penilai dengan skor ELPT/TOEFL ≥ 600.

| | |
|---|---|
| Penilai | Minimal 1, idealnya 2 orang dengan skor ELPT/TOEFL ≥ 600 (nama dan skor dicatat untuk paper) |
| Sampel | **10% = 200 abstrak**, diambil acak dari tiap batch (10 per batch) |
| Rubrik per abstrak | **Baik** (tidak ada salah makna) / **Salah kecil** (istilah atau tata bahasa, makna tetap) / **Salah fatal** (makna berubah, ada kalimat hilang atau tambahan) |
| Catatan | Jenis kesalahan dan bagian yang salah |
| Kesepakatan | 50 abstrak dinilai dua penilai → dihitung **Cohen's Kappa** |
| Batas lolos | Batch lolos kalau ≥ 90% sampelnya "Baik" atau "Salah kecil", dan tidak ada pola kesalahan berulang |
| Kalau gagal | Prompt atau glosarium diperbaiki, lalu batch itu diterjemahkan ulang |

Untuk mempermudah penilai, disediakan **formulir penilaian** (halaman berdampingan EN–ID dengan pilihan rubrik), hasilnya bisa diekspor ke CSV.

Kalimat untuk paper: *"Data latih diterjemahkan oleh Claude Opus 5.5 dan divalidasi melalui expert judgment oleh penilai dengan skor ELPT di atas 600 pada 10% sampel acak."*

## 7. Jadwal

Kapasitas realistis: **±3–5 batch per sesi kerja** (300–500 abstrak).

| Tahap | Batch | Kumulatif | Kegunaan |
|---|---|---|---|
| Tahap A | 02–05 | 500 | Titik kurva 500; mulai expert judgment |
| Tahap B | 06–10 | 1.000 | Titik kurva 1.000 |
| Tahap C | 11–15 | 1.500 | |
| Tahap D | 16–20 | 2.000 | Data latih penuh |

Estimasi total 5–7 sesi. Supaya lebih cepat, batch yang berbeda bisa dikerjakan **paralel di beberapa sesi Claude** sekaligus, karena tiap batch berdiri sendiri. Penilai bisa mulai menilai Tahap A sementara Tahap B diterjemahkan.

## 8. Yang perlu disiapkan sebelum mulai

1. Persetujuan rencana ini.
2. Ubah `gabung_terjemahan.py` agar bekerja per folder batch.
3. Skrip pembagi 1.900 abstrak ke batch 02–20.
4. Glosarium awal dari batch 1.
5. Formulir penilaian expert judgment.
6. Nama penilai dengan ELPT/TOEFL ≥ 600 dari kelompok.
