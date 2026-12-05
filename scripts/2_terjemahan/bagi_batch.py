"""Bagi 1.900 abstrak yang belum diterjemahkan ke batch02..batch20 (100 per batch, 25 per tahun).

Output per batch di data/terjemahan/batchNN/:
  batchNN_daftar_id.csv, _src_01.txt .. _src_10.txt (10 abstrak per file)
Sisa abstrak (cadangan) disimpan di data/terjemahan/cadangan_id.csv.
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DIR = DATA / "terjemahan"
SEED = 2027

src = pd.read_csv(DATA / "scopus" / "scopus_abstrak_en_bersih.csv")
done = pd.read_csv(DIR / "batch01" / "batch01_daftar_id.csv")
sisa = src[~src.id.isin(done.id)]

batches = {n: [] for n in range(2, 21)}
cadangan = []
for y, g in sisa.groupby("tahun"):
    g = g.sample(frac=1, random_state=SEED)
    pilih, sisa_y = g.iloc[:475], g.iloc[475:]
    cadangan.append(sisa_y)
    for k, n in enumerate(range(2, 21)):
        batches[n].append(pilih.iloc[k * 25:(k + 1) * 25])

for n, parts in batches.items():
    b = pd.concat(parts).sample(frac=1, random_state=SEED + n)
    d = DIR / f"batch{n:02d}"
    d.mkdir(parents=True, exist_ok=True)
    b[["id", "tahun", "jurnal", "jumlah_kata"]].to_csv(d / f"batch{n:02d}_daftar_id.csv", index=False)
    for i in range(10):
        with open(d / f"_src_{i+1:02d}.txt", "w", encoding="utf-8") as f:
            for _, r in b.iloc[i * 10:(i + 1) * 10].iterrows():
                f.write(f"### {r.id}\n{r.abstrak_en}\n\n")

pd.concat(cadangan)[["id", "tahun", "jurnal"]].to_csv(DIR / "cadangan_id.csv", index=False)
print("batch02-20 dibuat; cadangan:", sum(len(c) for c in cadangan))
