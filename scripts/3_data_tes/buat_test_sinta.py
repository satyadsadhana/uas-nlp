"""Bangun test.csv (data tes SINTA 2) dari kandidat yang lolos verifikasi manual.

Masukan : data/sinta/kandidat_tes_120.csv, data/sinta/kandidat_tambahan.csv, data/sinta/kandidat_tes_putaran2.csv,
          data/sinta/verifikasi_120.csv (keputusan verifikasi putaran 1 dan 2)
Keluaran: data/sinta/test.csv              200 utama (putaran 1 + putaran 2) + sisa yang lolos sebagai cadangan
          data/sinta/test_putaran2.csv     hanya 100 utama putaran 2 (untuk inferensi tambahan)
          data/dataset_final/test.csv      salinan test.csv untuk dataset Kaggle

Putaran 1 (100 utama) dipertahankan persis seperti sebelumnya: kandidat "utama" yang lolos, lalu cadangan yang lolos,
lalu kandidat tambahan; di dalam tiap kelompok "layak" didahulukan sebelum "layak (catatan)".
Putaran 2 menambah 100 utama dari kandidat_tes_putaran2.csv: semua "layak" lebih dulu, lalu "layak (catatan)"
diambil acak (seed 42) sampai genap 100. Kolom "putaran" menandai asal tiap baris.
Setelah itu 8 abstrak putaran 2 yang catatannya menyangkut beda istilah atau isi EN-ID diganti (GANTI) dengan
abstrak "layak" dari jurnal dan tahun yang sama; yang diganti turun menjadi cadangan.
"""
import shutil
from pathlib import Path
import pandas as pd

UAS = Path(__file__).resolve().parents[2]
S = UAS / "data" / "sinta"
N1, N2, SEED = 100, 100, 42
GANTI = {"SINTA_0015": "SINTA_0035", "SINTA_0032": "SINTA_0010", "SINTA_0089": "SINTA_0114",
         "SINTA_0124": "SINTA_0152", "SINTA_0184": "SINTA_0297", "SINTA_0419": "SINTA_0385",
         "SINTA_0487": "SINTA_0493", "SINTA_0556": "SINTA_0500"}  # lama -> pengganti
KOLOM = ["id", "peran", "putaran", "jurnal", "sinta", "tahun", "judul_en", "judul_id", "url", "doi",
         "abstrak_en", "abstrak_id", "keputusan", "alasan"]

ver = pd.read_csv(S / "verifikasi_120.csv")

# putaran 1: urutan sama dengan versi sebelumnya
kand = pd.read_csv(S / "kandidat_tes_120.csv")
tamb = pd.read_csv(S / "kandidat_tambahan.csv")
tamb.insert(1, "peran", "tambahan")
p1 = pd.concat([kand, tamb], ignore_index=True).merge(ver, on="id", how="inner")
p1 = p1[p1.keputusan != "tidak layak"].copy()
p1["_p1"] = p1.peran.map({"utama": 0, "cadangan": 1, "tambahan": 2})
p1["_p2"] = (p1.keputusan != "layak").astype(int)
p1 = p1.sort_values(["_p1", "_p2", "id"]).reset_index(drop=True)
p1["peran"] = ["utama" if i < N1 else "cadangan" for i in range(len(p1))]
p1["putaran"] = 1

# putaran 2
k2 = pd.read_csv(S / "kandidat_tes_putaran2.csv").merge(ver, on="id", how="inner")
k2 = k2[k2.keputusan != "tidak layak"].copy()
layak = k2[k2.keputusan == "layak"].sort_values("id")
catatan = k2[k2.keputusan != "layak"].sample(frac=1, random_state=SEED)
p2 = pd.concat([layak, catatan], ignore_index=True)
p2["peran"] = ["utama" if i < N2 else "cadangan" for i in range(len(p2))]
p2["putaran"] = 2

pool = pd.read_csv(S / "pool_dwibahasa.csv")
baru = pool[pool.id.isin(GANTI.values())].merge(ver, on="id", how="inner")
assert len(baru) == len(GANTI) and (baru.keputusan == "layak").all()
for lama, ganti in GANTI.items():
    a, b = p2[p2.id == lama].iloc[0], baru[baru.id == ganti].iloc[0]
    assert a.peran == "utama" and (a.jurnal, a.tahun) == (b.jurnal, b.tahun), (lama, ganti)
p2.loc[p2.id.isin(GANTI), "peran"] = "cadangan"
p2 = pd.concat([p2, baru.assign(peran="utama", putaran=2)], ignore_index=True)
assert (p2.peran == "utama").sum() == N2

test = pd.concat([p1[KOLOM], p2[KOLOM]], ignore_index=True)
test = test.rename(columns={"keputusan": "verifikasi", "alasan": "catatan_verifikasi"})
test = test.sort_values(["peran", "putaran", "id"], ascending=[False, True, True]).reset_index(drop=True)
test.to_csv(S / "test.csv", index=False, encoding="utf-8")
test[(test.peran == "utama") & (test.putaran == 2)].to_csv(S / "test_putaran2.csv", index=False, encoding="utf-8")
shutil.copy(S / "test.csv", UAS / "data" / "dataset_final" / "test.csv")

u = test[test.peran == "utama"]
print(f"test.csv: {len(test)} baris ({len(u)} utama, {len(test) - len(u)} cadangan)")
for p, g in u.groupby("putaran"):
    print(f"putaran {p}: {len(g)} utama | per jurnal:",
          g.jurnal.str.extract(r"\((\w+)\)")[0].fillna("RESTI").value_counts().to_dict(),
          "| per tahun:", g.tahun.value_counts().sort_index().to_dict(),
          "| verifikasi:", g.verifikasi.value_counts().to_dict())
print("utama per jurnal (total):", u.jurnal.str.extract(r"\((\w+)\)")[0].fillna("RESTI").value_counts().to_dict())
print("kata EN rata-rata:", round(u.abstrak_en.str.split().str.len().mean()), "| ID:", round(u.abstrak_id.str.split().str.len().mean()))
