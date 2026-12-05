"""Gabung final: 20 batch + abstrak pengganti dari cadangan -> data/terjemahan/dataset_final_paralel.csv"""
import glob, json, re, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
T = ROOT / "data" / "terjemahan"

# gabung semua batch utama (20 batch) + batch pengganti
frames = []
for f in sorted(T.glob("batch*/batch*_paralel.csv")):
    d = pd.read_csv(f)
    d["batch"] = re.search(r"batch(\d+)", f.name).group(1)
    frames.append(d)
utama = pd.concat(frames, ignore_index=True)
pick = json.loads((T / "penggantian.json").read_text(encoding="utf-8"))  # {id_diganti: id_pengganti}
peng = pd.read_csv(T / "pengganti" / "pengganti_paralel.csv")
peng["batch"] = "pengganti"
peng["menggantikan"] = peng["id"].map({v: k for k, v in pick.items()})
utama = utama[~utama["id"].isin(pick)].copy()
utama["menggantikan"] = ""
df = pd.concat([utama, peng], ignore_index=True)

# pembersihan sisi Inggris (label di tengah teks, ekor figure, mojibake, spasi rusak)
def bersih(t):
    t = re.sub(r"\s*Graphical [Aa]bstract:\s*(?:\[Figure not available: see fulltext\.\]|\(Figure presented\.\))\.?\s*$", "", t)
    t = re.sub(r"\s*\[Figure not available: see fulltext\.\]\.?\s*$", "", t)
    for lab in ["Results and discussion:", "Originality/value:", "Discussion:", "Summary:", "Objective:", "Approach:", "Implications:"]:
        t = t.replace(" " + lab + " ", " ")
    t = t.replace("Â€Â™", "'").replace("algorithmâ's", "algorithm's")
    t = t.replace("ARIMA2013 Decision", "ARIMA–Decision")
    t = re.sub(r"\b([Pp]r) edict", r"\1edict", t)
    t = re.sub(r"\br emain", "remain", t)
    return t.strip()

df["abstrak_en"] = df["abstrak_en"].map(bersih)
df = df.sort_values("id").reset_index(drop=True)
assert df["id"].is_unique and len(df) == 2000, (len(df), df["id"].is_unique)
kol = ["id", "eid", "tahun", "jurnal", "jumlah_kata", "abstrak_en", "abstrak_id", "rasio_panjang", "kalimat_en", "kalimat_id", "skor_bahasa_id", "batch", "menggantikan"]
df[kol].to_csv(T / "dataset_final_paralel.csv", index=False, encoding="utf-8")
print("tersimpan:", len(df), "baris;", df.groupby("tahun").size().to_dict())
