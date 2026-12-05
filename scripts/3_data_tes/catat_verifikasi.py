"""Catat keputusan verifikasi kandidat data tes ke data/sinta/verifikasi_120.csv.

Pemakaian: python scripts/3_data_tes/catat_verifikasi.py <file_keputusan.txt>
Format tiap baris file keputusan:  SINTA_0001 | layak|catatan|tidak | alasan
Baris yang ID-nya sudah tercatat akan ditimpa.
"""
import sys
from pathlib import Path
import pandas as pd

F = Path(__file__).resolve().parents[2] / "data" / "sinta" / "verifikasi_120.csv"
KODE = {"layak": "layak", "catatan": "layak (catatan)", "tidak": "tidak layak"}

baru = []
for line in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    id_, kep, alasan = [x.strip() for x in line.split("|", 2)]
    baru.append({"id": id_, "keputusan": KODE[kep], "alasan": alasan})
lama = pd.read_csv(F) if F.exists() else pd.DataFrame(columns=["id", "keputusan", "alasan"])
lama = lama[~lama.id.isin([b["id"] for b in baru])]
df = pd.concat([lama, pd.DataFrame(baru)], ignore_index=True)
df.to_csv(F, index=False, encoding="utf-8")
print(f"Tercatat {len(df)} keputusan:", df.keputusan.value_counts().to_dict())
