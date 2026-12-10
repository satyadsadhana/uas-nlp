# Validasi ahli terjemahan guru

Rencana dan draf teks untuk validasi 2.000 terjemahan guru oleh satu validator. Semua `[...]` diisi dari
`hasil/validasi_guru/rekap_validasi.md` setelah lembar penilaian selesai. Jangan mengisi angka sebelum penilaian
benar-benar dilakukan.

## Alur kerja

1. Sampel dan lembar sudah dibuat:
   - `hasil/validasi_guru/sampel_200_id.csv`: 200 ID (10 per batch, seed 42). Boleh di-commit.
   - `data/terjemahan/validasi/lembar_validasi_guru.xlsx`: lembar untuk validator. Berisi teks Scopus, **tidak
     di-commit** dan hanya dibagikan ke validator.
   - Membuat ulang: `python scripts/2_terjemahan/validasi_guru.py sampel --timpa` (isian lama hilang).
2. Validator mengisi sheet *Penilaian* (petunjuk ada di sheet *Petunjuk*): empat skor 1–5, catatan kesalahan bila ada
   skor di bawah 4, dan terjemahan perbaikan untuk yang tidak layak. Kolom *layak* terisi otomatis.
3. Rekap: `python scripts/2_terjemahan/validasi_guru.py rekap` menghasilkan `rekap_validasi.md` dan
   `rekap_aspek.csv` di `hasil/validasi_guru/`.
4. Salin angka ke paper (tab "Revisi 200 abstrak").

### Pra-penilaian Claude

Ke-200 terjemahan sudah dinilai lebih dulu oleh Claude (`hasil/validasi_guru/pra_penilaian_claude.csv`, juga di sheet
*Pra-penilaian Claude* pada lembar). Ringkasannya: 199 layak, 1 tidak layak (SCO_2108, "blocking ratio improved"
diterjemahkan "meningkat"), 170 sempurna di keempat aspek, 30 diberi catatan.

Aturan pemakaiannya:
- Claude adalah guru yang menerjemahkan abstrak ini, jadi pra-penilaiannya menilai hasil sendiri dan **tidak boleh
  dilaporkan sebagai validasi**. Angka di paper harus dari kolom validator (sheet *Penilaian*).
- Validator mengisi sheet *Penilaian* dulu tanpa membuka sheet *Pra-penilaian Claude*, lalu boleh membandingkan dan
  merevisi skornya sendiri bila setuju dengan catatan Claude. Catatan Claude membantu menemukan kesalahan yang
  mungkin terlewat, tetapi keputusan tetap di validator.
- `rekap` melaporkan kesepakatan validator dengan pra-penilaian ini (persen skor identik dan keputusan layak sama).
- Paper wajib menyebut bantuan ini, sama seperti analisis kesalahan: "pra-penilaian disusun dengan bantuan Claude,
  kemudian seluruh skor ditetapkan oleh validator".

Keputusan yang perlu dicatat: apakah terjemahan perbaikan dimasukkan ke korpus latih. Model sudah dilatih, jadi
pilihan yang jujur adalah **hanya dicatat**, dan paper menyebut bahwa koreksi tidak dipakai untuk pelatihan ulang.

## Draf teks

### 3.2.4 (mengganti dua paragraf terakhir tentang validator)

> Pemeriksaan otomatis hanya menangkap kesalahan yang bersifat formal, misalnya angka yang hilang atau teks yang tidak
> berbahasa Indonesia, padahal LLM dapat menghasilkan terjemahan yang lancar tetapi menyimpang dari makna sumber
> (Guerreiro et al., 2023). Oleh karena itu, mutu terjemahan guru juga dinilai oleh seorang validator, yaitu
> [kualifikasi sebenarnya, misalnya lulusan Sastra Inggris / skor IELTS x,x] yang merupakan penutur bahasa Indonesia
> dan bukan anggota kelompok. Penilaian dilakukan pada sampel acak terstratifikasi per batch, yaitu 10 abstrak dari
> setiap batch (seed 42), sehingga terpilih 200 dari 2.000 terjemahan (10%).
>
> Validator membaca abstrak sumber dan terjemahan guru secara utuh dan berdampingan, lalu menilai empat aspek pada
> skala 1–5, yaitu (1) ketepatan makna, yakni tidak ada informasi yang hilang, bertambah, atau berubah, (2) kelancaran
> dan kesesuaian dengan ragam ilmiah bahasa Indonesia baku, (3) ketepatan dan konsistensi istilah teknis, serta (4)
> kebenaran angka, satuan, nama metode, dan rumus. Penilaian per aspek oleh penilai ahli ini mengikuti praktik evaluasi
> manusia pada terjemahan mesin (Freitag et al., 2021). Sebuah terjemahan dinyatakan layak apabila tidak ada aspek yang
> bernilai di bawah 3. Terjemahan yang tidak layak dicatat beserta kesalahannya dan diperbaiki oleh validator, tetapi
> perbaikan tersebut tidak dipakai untuk melatih ulang model. Untuk mempercepat pemeriksaan, Claude menyusun
> pra-penilaian beserta catatan kesalahan. Validator menilai lebih dulu tanpa melihat pra-penilaian tersebut, kemudian
> menetapkan skor akhir. Karena Claude juga berperan sebagai guru, hanya skor validator yang dilaporkan, sedangkan
> kesepakatan keduanya dilaporkan sebagai pelengkap ([x]% keputusan layak sama).

### Hasil (subbab baru di 4.2, setelah statistik data)

> Penilaian validator menunjukkan bahwa [k] dari 200 terjemahan guru layak ([p]%, interval Wilson 95% [a]–[b]%). Rata-
> rata skor per aspek ditunjukkan pada Tabel [n]. Aspek dengan skor terendah adalah [aspek] ([m]), dan kesalahan yang
> paling sering dicatat berupa [jenis kesalahan dari catatan]. [Bila ada yang tidak layak: Sebanyak [y] terjemahan
> tidak layak, terutama karena [alasan].] Dengan demikian, data latih umumnya bermutu baik, tetapi model murid juga
> mempelajari [y/200 ≈ ...%] terjemahan yang bermasalah.

Tabel [n]. Hasil validasi terjemahan guru pada 200 abstrak sampel (skala 1–5).

| Aspek | Rata-rata ± sd | Skor ≥ 4 | Skor < 3 |
|---|---|---|---|
| Ketepatan makna | [ ] | [ ]% | [ ] |
| Kelancaran dan ragam ilmiah | [ ] | [ ]% | [ ] |
| Istilah teknis | [ ] | [ ]% | [ ] |
| Angka, satuan, nama, dan rumus | [ ] | [ ]% | [ ] |

### Baris baru Tabel 10 (keterbatasan)

| Keterbatasan | Dampak pada hasil | Perbaikan yang diusulkan | Rujukan |
|---|---|---|---|
| Validasi terjemahan guru oleh satu validator dan hanya pada sampel 200 dari 2.000 abstrak | Kesepakatan antarpenilai tidak dapat diukur, dan sebagian penilaian dapat bersifat subjektif | Libatkan minimal dua validator independen dan hitung weighted kappa atau Krippendorff's alpha | (Freitag et al., 2021) |

Catatan: klaim "tiga penilai per butir" dan "±20–30%" tidak dipakai karena belum dicek di makalah Freitag et al. (2021).
