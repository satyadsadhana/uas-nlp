# Koreksi pra-label

Peninjauan ulang ke-250 pra-label (50 kalimat × 5 model) sebelum lembar verifikasi dibagikan, 2026-12-09. Setiap terjemahan dibaca ulang terhadap kalimat sumber dengan aturan di `paper/RENCANA_ANALISIS_KESALAHAN.md`. Ada dua aturan tambahan:

- Kesalahan yang sama dan berulang dalam satu kalimat dihitung sekali.
- Istilah yang diterjemahkan setengah (hibrida, misalnya "sensing spektrum") dimasukkan ke kategori "Istilah tidak diterjemahkan".

Jumlah baris yang diubah: 33.

| No | Model | Label lama | Keparahan lama | Label baru | Keparahan baru | Alasan koreksi |
|---|---|---|---|---|---|---|
| 1 | mT5 | Salah makna | minor | - | - | Dihapus: "keadaan tetap" adalah varian sah untuk steady-state (tunak = tetap), bukan salah makna. |
| 5 | Cendol | Angka/ejaan/tanda baca | minor | - | - | Dihapus: "pengindraan" mengikuti bentuk baku KBBI "indra"; bukan kesalahan ejaan. |
| 5 | mT5 | Istilah tidak diterjemahkan | minor | Istilah tidak diterjemahkan | minor | Alasan diperjelas: yang salah adalah hibrida setengah terjemahan, bukan istilah Inggrisnya. |
| 7 | mT5 | Salah makna;Istilah tidak diterjemahkan | minor | Bentuk kata/imbuhan tidak lazim;Istilah tidak diterjemahkan | minor | Kategori "Parametrik" diganti dari salah makna ke bentuk kata. |
| 8 | mT5 | Salah makna | minor | - | - | Dihapus: "daya yang disediakan generator" tetap mempertahankan makna supplied. |
| 9 | mT5 | Salah makna;Salah makna | minor | Salah makna | minor | Label "pictures" → "citra" dihapus: citra lazim di bidang informatika. |
| 12 | Sahabat-AI | - | - | Informasi terlewat | minor | Ditambahkan: kesalahan yang terlewat di pra-label awal. |
| 14 | Cendol | Bentuk kata/imbuhan tidak lazim;Informasi terlewat | minor | Bentuk kata/imbuhan tidak lazim;Informasi terlewat;Informasi terlewat | minor | Ditambahkan satu kesalahan terlewat: kata "listrik" hilang. |
| 15 | Cendol | Serapan tidak baku;Susunan frasa mengikuti Inggris | minor | Salah makna;Susunan frasa mengikuti Inggris | minor | Kategori "instans" diganti dari serapan tidak baku ke salah makna (kata baku, maknanya salah konteks). |
| 17 | mT5 | Salah makna | minor | - | - | Dihapus: "Breast Cancer Wisconsin" adalah nama resmi dataset UCI; maknanya tidak berubah. |
| 19 | Sahabat-AI | Angka/ejaan/tanda baca | minor | - | - | Dihapus: acuan penulis juga memakai istilah Inggris "stopword"; bentuk jamak bukan kesalahan yang berarti. |
| 19 | mT5 | Salah makna | minor | Salah makna;Bentuk kata/imbuhan tidak lazim | minor | Ditambahkan: "praprosesan" terlewat di pra-label awal. |
| 21 | mT5 | Salah makna | minor | Informasi bertambah | minor | Kategori diganti dari salah makna ke informasi bertambah. |
| 25 | Qwen | Salah makna;Informasi terlewat | minor | Salah makna | minor | Label "informasi terlewat" dihapus: sumber sendiri cacat ("convenience and convenience"). |
| 27 | Cendol | Salah makna;Salah makna | mayor | Salah makna | mayor | Label "promoted" → "didukung" dihapus: maknanya masih wajar. |
| 28 | Cendol | Informasi terlewat;Informasi bertambah | minor | Informasi terlewat | minor | Digabung menjadi satu kesalahan (glosa bukan tambahan informasi). |
| 28 | Gemma | Salah makna | minor | - | - | Dihapus: "pengajar" terjemahan sah untuk lecturer; perbedaan gaya, bukan salah makna. |
| 28 | Qwen | Salah makna | minor | - | - | Dihapus: "pengajar" terjemahan sah untuk lecturer; perbedaan gaya, bukan salah makna. |
| 28 | Sahabat-AI | Salah makna | minor | - | - | Dihapus: "pengajar" terjemahan sah untuk lecturer; perbedaan gaya, bukan salah makna. |
| 28 | mT5 | Informasi bertambah;Salah makna | mayor | Informasi bertambah;Salah makna | minor | Keparahan diturunkan dari mayor ke minor: inti kalimat tetap tersampaikan. |
| 30 | Cendol | Bentuk kata/imbuhan tidak lazim;Salah makna | minor | Salah makna | minor | Label "Seni Berperang" dihapus: judul itu juga dipakai pada terjemahan The Art of War. |
| 33 | mT5 | - | - | Salah makna | minor | Ditambahkan: kesalahan yang terlewat di pra-label awal. |
| 34 | Cendol | Bentuk kata/imbuhan tidak lazim | minor | Bentuk kata/imbuhan tidak lazim;Bentuk kata/imbuhan tidak lazim | minor | Ditambahkan "perilaku kerumunan" agar sejalan dengan Tabel 8 di paper. |
| 34 | mT5 | Istilah tidak diterjemahkan;Istilah tidak diterjemahkan;Susunan frasa mengikuti Inggris | minor | Istilah tidak diterjemahkan;Istilah tidak diterjemahkan;Susunan frasa mengikuti Inggris;Salah makna | minor | Ditambahkan "waktu perjalanan" agar sejalan dengan Tabel 8 di paper. |
| 37 | mT5 | Istilah tidak diterjemahkan;Istilah tidak diterjemahkan | minor | Istilah tidak diterjemahkan | minor | Kesalahan yang sama dalam satu kalimat dihitung sekali. |
| 41 | mT5 | - | - | Salah makna | minor | Ditambahkan: kesalahan yang terlewat di pra-label awal. |
| 42 | Sahabat-AI | Salah makna;Salah makna | mayor | Salah makna | mayor | Kesalahan yang sama dalam satu kalimat dihitung sekali. |
| 46 | Cendol | Salah makna | minor | - | - | Dihapus: struktur sumber sendiri janggal ("to be developed to detect"); terjemahan Cendol mengikuti sumber. |
| 48 | Gemma | Istilah tidak diterjemahkan | minor | - | - | Dihapus: acuan penulis membiarkan "Financial Mobile Application" dalam bahasa Inggris. |
| 48 | mT5 | Istilah tidak diterjemahkan;Istilah tidak diterjemahkan | minor | Istilah tidak diterjemahkan | minor | Label "Financial Mobile Applications" dihapus: acuan penulis juga membiarkannya dalam bahasa Inggris. |
| 49 | Qwen | - | - | Susunan frasa mengikuti Inggris | minor | Ditambahkan: kesalahan struktur yang terlewat di pra-label awal. |
| 49 | Sahabat-AI | - | - | Susunan frasa mengikuti Inggris | minor | Ditambahkan: kesalahan struktur yang terlewat di pra-label awal. |
| 49 | mT5 | Salah makna | minor | Bentuk kata/imbuhan tidak lazim;Susunan frasa mengikuti Inggris | minor | Kategori "peta" diganti ke bentuk kata; ditambahkan kesalahan struktur klausa "yang". |

Catatan untuk pemeriksa: pada no. 29 kalimat acuan yang dipilih otomatis (chrF) bukan pasangan kalimat sumber. Label tetap dinilai terhadap kalimat sumber, jadi tidak memengaruhi hasil, tetapi acuannya jangan dijadikan pembanding.

## Draf keputusan untuk rapat verifikasi

`lembar_verifikasi.xlsx` sudah diisi draf oleh Claude (kolom `pemeriksa` = "draf Claude"):

- 221 baris berisi keputusan "setuju", dengan catatan singkat.
- 29 baris yang layak didebatkan, keputusannya dikosongkan dan catatannya diawali "BAHAS".

Langkah saat rapat kelompok:

1. Putuskan ke-29 baris BAHAS (setuju / ganti / hapus; kalau "ganti", isi `label_akhir` dan `keparahan_akhir`).
2. Cek ulang baris "setuju", terutama yang berlabel (78 baris), lalu ubah kalau tidak sepakat.
3. Ganti isi kolom `pemeriksa` dengan nama anggota yang memeriksa.
4. Jalankan `python scripts/5_evaluasi/sampel_kesalahan.py rekap`. Perintah ini menolak berjalan selama masih ada
   keputusan kosong atau baris berstatus "draf Claude".
