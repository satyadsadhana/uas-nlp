"""Pilih kandidat putaran 2 untuk memperbesar data tes SINTA dari 100 menjadi 200 abstrak (sekitar 2.000 kalimat).

Masukan : data/sinta/pool_dwibahasa.csv, data/sinta/verifikasi_120.csv
Keluaran: data/sinta/kandidat_tes_putaran2.csv

Hanya mengambil pasangan yang lolos QC otomatis dan belum pernah diverifikasi. Kuota diarahkan ke JNTETI dan RESTI
agar data tes tidak didominasi JTIIK (putaran 1: JTIIK 50, JNTETI 37, RESTI 13). Di dalam tiap jurnal, kuota dibagi
rata per tahun. Kandidat dilebihkan sekitar 25% karena tingkat tolak verifikasi putaran 1 sekitar 18%.
Verifikasi manual dicatat dengan catat_verifikasi.py seperti putaran 1.
"""
from pathlib import Path
import pandas as pd

UAS = Path(__file__).resolve().parents[2]
S = UAS / "data" / "sinta"
KUOTA = {"resti": 9, "jnteti": 60, "jtiik": 56}  # 125 kandidat
SEED = 42

pool = pd.read_csv(S / "pool_dwibahasa.csv")
ver = pd.read_csv(S / "verifikasi_120.csv")
sisa = pool[pool.lolos_otomatis & ~pool.id.isin(ver.id)]

ambil = []
for kode, n in KUOTA.items():
    sub = sisa[sisa.kode == kode]
    if len(sub) <= n:
        ambil.append(sub)
        continue
    stok = sub.groupby("tahun").size().to_dict()
    per = {t: 0 for t in sorted(stok)}
    while sum(per.values()) < n:
        for t in per:
            if per[t] < stok[t] and sum(per.values()) < n:
                per[t] += 1
    ambil.append(pd.concat([sub[sub.tahun == t].sample(k, random_state=SEED) for t, k in per.items() if k]))

kand = pd.concat(ambil).sort_values("id").reset_index(drop=True)
kand.insert(1, "peran", "putaran2")
kand.to_csv(S / "kandidat_tes_putaran2.csv", index=False, encoding="utf-8")
print(f"{len(kand)} kandidat putaran 2")
print(kand.groupby(["kode", "tahun"]).size().unstack(fill_value=0))
