# Rekap validasi terjemahan guru

Sumber: `lembar_validasi_guru.xlsx`. Dinilai lengkap: 200 dari 200 abstrak sampel.

- Layak: **199 dari 200 (99,5%)**, interval Wilson 95% 97,2–99,9%
- Tidak layak: 1, diperbaiki validator: 1
- Semua aspek bernilai 5: 170 (85,0%)
- Baris dengan skor < 4 tanpa catatan kesalahan: 0

| Aspek | Rata-rata ± sd | Skor ≥ 4 | Skor < 3 |
|---|---|---|---|
| Ketepatan makna | 4,96 ± 0,29 | 99,0% | 1 |
| Kelancaran dan ragam ilmiah | 4,94 ± 0,23 | 100,0% | 0 |
| Istilah teknis | 4,93 ± 0,29 | 99,0% | 0 |
| Angka, satuan, nama, dan rumus | 4,98 ± 0,14 | 100,0% | 0 |

Sebaran skor per aspek ada di `rekap_aspek.csv`.

## Kesepakatan dengan pra-penilaian Claude

| Aspek | Skor identik | Selisih <= 1 |
|---|---|---|
| Ketepatan makna | 100,0% | 100,0% |
| Kelancaran dan ragam ilmiah | 100,0% | 100,0% |
| Istilah teknis | 100,0% | 100,0% |
| Angka, satuan, nama, dan rumus | 100,0% | 100,0% |

Keputusan layak/tidak layak sama pada 200 dari 200 abstrak (100,0%).

## Terjemahan tidak layak

- SCO_2108 (batch 06): Kalimat terakhir: "service blocking ratio has been improved by 34.32%" menjadi "rasio pemblokiran layanan meningkat sebesar 34,32%"; terbaca seolah pemblokiran bertambah, padahal yang dimaksud membaik (turun)
