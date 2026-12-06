"""Split train/validasi dari dataset_final_paralel.csv + folder dataset Kaggle.

- Validasi: 200 abstrak (50 per tahun), tetap (seed 42). Data uji final = abstrak SINTA (terpisah, bukan dari sini).
- Latih: 1.800 abstrak (450 per tahun), dipakai penuh (tanpa subset).
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "terjemahan" / "dataset_final_paralel.csv"
OUT = ROOT / "data" / "dataset_final"
OUT.mkdir(parents=True, exist_ok=True)
SEED, N_VAL_PER_YEAR = 42, 50

df = pd.read_csv(SRC)
rng = np.random.default_rng(SEED)
kol = ["id", "tahun", "jurnal", "abstrak_en", "abstrak_id"]

val_idx, tr_parts = [], []
for th, g in df.groupby("tahun"):
    idx = rng.permutation(g.index.to_numpy())
    val_idx += list(idx[:N_VAL_PER_YEAR])
    tr = list(idx[N_VAL_PER_YEAR:])          # sudah acak
    tr_parts.append(pd.Series(range(len(tr)), index=tr))   # peringkat dalam tahun

val = df.loc[val_idx, kol].sort_values("id").reset_index(drop=True)
rank = pd.concat(tr_parts)
tr = df.loc[rank.index, kol].copy()
tr["peringkat_tahun"] = rank.values
# urutan global: bergantian antartahun supaya setiap awalan seimbang per tahun
tr = tr.sort_values(["peringkat_tahun", "tahun"]).reset_index(drop=True)
tr = tr.drop(columns="peringkat_tahun")

assert set(tr.id).isdisjoint(val.id) and len(tr) + len(val) == len(df) == 2000
tr.to_csv(OUT / "train.csv", index=False, encoding="utf-8")
val.to_csv(OUT / "val.csv", index=False, encoding="utf-8")
json.dump({"seed": SEED, "val_ids": val.id.tolist(), "train_ids_urut": tr.id.tolist()},
          open(OUT / "split_ids.json", "w"), indent=0)
json.dump({"title": "UAS NLP Abstrak EN-ID Final", "id": "iwayansatya/uas-nlp-abstrak-en-id-final",
           "licenses": [{"name": "other"}]}, open(OUT / "dataset-metadata.json", "w"), indent=2)
(OUT / "README.md").write_text(
"""# Dataset final EN→ID (2.000 abstrak Scopus Computer Science 2022–2025)

- `train.csv`: 1.800 pasang (450 per tahun), dipakai penuh.
- `val.csv`: 200 pasang (50 per tahun), dipakai untuk early stopping dan pemilihan checkpoint.
- Kolom: `id`, `tahun`, `jurnal`, `abstrak_en` (sumber), `abstrak_id` (terjemahan guru, Claude).
- Terjemahan guru, jadi skor pada `val.csv` mengukur kedekatan dengan guru, bukan kualitas mutlak.
- `test.csv`: data uji, 200 abstrak `utama` + 23 `cadangan` dari jurnal SINTA 2 (JTIIK 94, JNTETI 87, RESTI 19; terbit 2022–2025). Kolom `putaran` membedakan 100 abstrak pertama (putaran 1) dan 100 abstrak tambahan (putaran 2). `abstrak_en` adalah abstrak Inggris dari artikel, `abstrak_id` adalah abstrak Indonesia tulisan penulis (kunci jawaban, bukan terjemahan Claude). Setiap pasangan sudah diverifikasi manual kesetaraan isinya (kolom `verifikasi` dan `catatan_verifikasi`). Notebook hanya memakai baris berperan `utama`.
""", encoding="utf-8")

for nm, d in (("train", tr), ("val", val)):
    print(nm, len(d), d.groupby("tahun").size().to_dict(),
          "kata EN rata-rata", round(d.abstrak_en.str.split().str.len().mean(), 1))
print("jurnal val yang tak ada di latih:", len(set(val.jurnal) - set(tr.jurnal)), "dari", val.jurnal.nunique())
