"""Bangun test.csv (data tes SINTA 2) dari kandidat yang lolos verifikasi manual.

Masukan : data/sinta/kandidat_tes_120.csv, data/sinta/kandidat_tambahan.csv, data/sinta/verifikasi_120.csv
Keluaran: data/sinta/test.csv  (100 utama + sisa yang lolos sebagai cadangan)
          data/dataset_final/test.csv (salinan untuk dataset Kaggle)
Urutan prioritas: kandidat berperan "utama" yang lolos, lalu cadangan yang lolos, lalu kandidat tambahan;
di dalam tiap kelompok, "layak" didahulukan sebelum "layak (catatan)".
"""
import shutil
from pathlib import Path
import pandas as pd

UAS = Path(__file__).resolve().parents[2]
S = UAS / "data" / "sinta"
N = 100

kand = pd.read_csv(S / "kandidat_tes_120.csv")
tamb = pd.read_csv(S / "kandidat_tambahan.csv")
tamb.insert(1, "peran", "tambahan")
semua = pd.concat([kand, tamb], ignore_index=True)
ver = pd.read_csv(S / "verifikasi_120.csv")
d = semua.merge(ver, on="id", how="inner")
lolos = d[d.keputusan != "tidak layak"].copy()
lolos["_p1"] = lolos.peran.map({"utama": 0, "cadangan": 1, "tambahan": 2})
lolos["_p2"] = (lolos.keputusan != "layak").astype(int)
lolos = lolos.sort_values(["_p1", "_p2", "id"]).reset_index(drop=True)
lolos["peran"] = ["utama" if i < N else "cadangan" for i in range(len(lolos))]
kolom = ["id", "peran", "jurnal", "sinta", "tahun", "judul_en", "judul_id", "url", "doi",
         "abstrak_en", "abstrak_id", "keputusan", "alasan"]
test = lolos[kolom].rename(columns={"keputusan": "verifikasi", "alasan": "catatan_verifikasi"})
test = test.sort_values(["peran", "id"], ascending=[False, True]).reset_index(drop=True)
test.to_csv(S / "test.csv", index=False, encoding="utf-8")
shutil.copy(S / "test.csv", UAS / "data" / "dataset_final" / "test.csv")

u = test[test.peran == "utama"]
print(f"test.csv: {len(test)} baris ({len(u)} utama, {len(test) - len(u)} cadangan)")
print("utama per jurnal:", u.jurnal.str.extract(r"\((\w+)\)")[0].fillna("RESTI").value_counts().to_dict())
print("utama per tahun:", u.tahun.value_counts().sort_index().to_dict())
print("utama per verifikasi:", u.verifikasi.value_counts().to_dict())
print("kata EN rata-rata:", round(u.abstrak_en.str.split().str.len().mean()), "| ID:", round(u.abstrak_id.str.split().str.len().mean()))
