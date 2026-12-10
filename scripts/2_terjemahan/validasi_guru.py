"""Validasi ahli terjemahan guru: sampel 200 dari 2.000 pasangan, lembar penilaian, dan rekap.

Skema:
  - Sampel acak terstratifikasi per batch: 10 abstrak dari setiap batch 01-20 (seed 42), total 200 (10%).
    Abstrak pengganti (batch "pengganti") dihitung ke batch abstrak yang digantikannya.
  - Satu validator membaca abstrak utuh (sumber dan terjemahan guru berdampingan) dan memberi skor 1-5 pada
    empat aspek: makna, kelancaran/ragam ilmiah, istilah teknis, angka/satuan/nama/rumus.
  - Layak = tidak ada aspek bernilai di bawah 3. Terjemahan tidak layak diberi catatan dan versi perbaikan.

Subperintah:
  python scripts/2_terjemahan/validasi_guru.py sampel  -> hasil/validasi_guru/sampel_200_id.csv (hanya ID, boleh di-commit)
                                                         data/terjemahan/validasi/lembar_validasi_guru.xlsx (berisi teks
                                                         Scopus, tidak di-commit)
  python scripts/2_terjemahan/validasi_guru.py rekap [path_xlsx]
                                                      -> hasil/validasi_guru/rekap_validasi.md dan rekap_aspek.csv
  python scripts/2_terjemahan/validasi_guru.py pra    -> menulis pra-penilaian Claude
                                                         (hasil/validasi_guru/pra_penilaian_claude.csv) ke sheet terpisah
                                                         "Pra-penilaian Claude"; kolom validator tidak disentuh

Pra-penilaian Claude hanya alat bantu. Validator mengisi sheet Penilaian lebih dulu tanpa membuka sheet pra-penilaian,
lalu boleh membandingkan. Rekap memakai skor validator saja dan melaporkan kesepakatan Claude-validator.

Lembar yang sudah ada tidak ditimpa kecuali diberi --timpa.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SUMBER = ROOT / "data" / "terjemahan" / "dataset_final_paralel.csv"
DIR_LEMBAR = ROOT / "data" / "terjemahan" / "validasi"
LEMBAR = DIR_LEMBAR / "lembar_validasi_guru.xlsx"
OUT = ROOT / "hasil" / "validasi_guru"
SEED = 42
PER_BATCH = 10
PRA = OUT / "pra_penilaian_claude.csv"
ASPEK = {
    "skor_makna": "Ketepatan makna",
    "skor_kelancaran": "Kelancaran dan ragam ilmiah",
    "skor_istilah": "Istilah teknis",
    "skor_angka": "Angka, satuan, nama, dan rumus",
}

PETUNJUK = [
    ("Tujuan", "Menilai mutu terjemahan guru (Claude) pada 200 abstrak sampel. Penilaian dilakukan sendiri, tanpa "
               "bantuan alat terjemahan atau AI."),
    ("Cara membaca", "Baca abstrak Inggris dan terjemahan Indonesia secara utuh dan berdampingan, lalu isi empat skor."),
    ("Skor 5", "Sempurna: tidak ada masalah pada aspek ini."),
    ("Skor 4", "Baik: ada masalah kecil yang tidak mengubah makna (pilihan kata kurang pas, gaya sedikit kaku)."),
    ("Skor 3", "Cukup: beberapa masalah kecil, tetapi pembaca tetap memahami isi dengan benar."),
    ("Skor 2", "Kurang: ada masalah yang mengubah atau mengaburkan makna pada sebagian kecil teks."),
    ("Skor 1", "Buruk: banyak masalah atau bagian penting salah, hilang, atau bertambah."),
    ("Ketepatan makna", "Tidak ada informasi yang hilang, bertambah, atau berubah dibandingkan sumber."),
    ("Kelancaran dan ragam ilmiah", "Bahasa Indonesia baku, wajar dibaca, dan sesuai ragam tulisan ilmiah."),
    ("Istilah teknis", "Istilah tepat dan konsisten. Istilah yang lazim dibiarkan dalam bahasa Inggris tidak dianggap salah."),
    ("Angka, satuan, nama, dan rumus", "Angka, satuan, nama metode/dataset, singkatan, dan rumus sama dengan sumber; "
                                       "desimal memakai koma."),
    ("Kolom layak", "Terisi otomatis: Layak bila semua skor >= 3."),
    ("Catatan kesalahan", "Tulis singkat masalah yang ditemukan, misalnya: kalimat 3 'recall' diterjemahkan 'ingatan'. "
                          "Wajib diisi bila ada skor di bawah 4."),
    ("Terjemahan perbaikan", "Hanya untuk yang Tidak layak: tulis versi terjemahan yang sudah diperbaiki."),
]


def batch_asal(d: pd.DataFrame) -> pd.Series:
    """Batch asal setiap baris; abstrak pengganti mengikuti batch abstrak yang digantikannya."""
    peta = {}
    for f in sorted((ROOT / "data" / "terjemahan").glob("batch*/batch*_daftar_id.csv")):
        nomor = f.parent.name.replace("batch", "")
        for i in pd.read_csv(f).id:
            peta[i] = nomor
    b = d.batch.astype(str).str.zfill(2)
    pengganti = d.batch.astype(str) == "pengganti"
    b[pengganti] = d.loc[pengganti, "menggantikan"].map(peta)
    assert b.notna().all() and b.str.fullmatch(r"\d\d").all(), "ada baris tanpa batch asal"
    return b


def pilih_sampel() -> pd.DataFrame:
    d = pd.read_csv(SUMBER, dtype={"batch": str})
    assert len(d) == 2000, len(d)
    d["batch_asal"] = batch_asal(d)
    rng = np.random.default_rng(SEED)
    bagian = []
    for b in sorted(d.batch_asal.unique()):
        g = d[d.batch_asal == b].sort_values("id")
        bagian.append(g.iloc[np.sort(rng.choice(len(g), PER_BATCH, replace=False))])
    s = pd.concat(bagian, ignore_index=True)
    assert len(s) == 20 * PER_BATCH and s.id.is_unique
    return s


def tulis_lembar(s: pd.DataFrame, path: Path):
    from openpyxl.formatting.rule import FormulaRule
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    lembar = pd.DataFrame({
        "no": range(1, len(s) + 1), "id": s.id, "batch": s.batch_asal, "jumlah_kata": s.jumlah_kata,
        "abstrak_en": s.abstrak_en, "terjemahan_guru": s.abstrak_id,
        **{k: "" for k in ASPEK}, "layak": "", "catatan_kesalahan": "", "terjemahan_perbaikan": "",
    })
    with pd.ExcelWriter(path, engine="openpyxl") as w:
        lembar.to_excel(w, sheet_name="Penilaian", index=False)
        pd.DataFrame(PETUNJUK, columns=["Bagian", "Penjelasan"]).to_excel(w, sheet_name="Petunjuk", index=False)
        ws = w.sheets["Penilaian"]
        lebar = {"A": 5, "B": 11, "C": 7, "D": 8, "E": 70, "F": 70, "G": 9, "H": 11, "I": 9, "J": 9,
                 "K": 11, "L": 40, "M": 60}
        for kol, x in lebar.items():
            ws.column_dimensions[kol].width = x
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="DDDDDD")
            c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.freeze_panes = "G2"
        n = ws.max_row
        for r in range(2, n + 1):
            ws.row_dimensions[r].height = 260
            for c in ws[r]:
                c.alignment = Alignment(wrap_text=True, vertical="top")
            ws[f"K{r}"] = (f'=IF(COUNT(G{r}:J{r})<4,"",IF(MIN(G{r}:J{r})>=3,"Layak","Tidak layak"))')
        dv = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=True,
                            showErrorMessage=True, errorTitle="Skor", error="Isi angka bulat 1 sampai 5.")
        ws.add_data_validation(dv)
        dv.add(f"G2:J{n}")
        merah = PatternFill("solid", fgColor="F8D7DA")
        ws.conditional_formatting.add(f"K2:K{n}", FormulaRule(formula=[f'K2="Tidak layak"'], fill=merah))
        wp = w.sheets["Petunjuk"]
        wp.column_dimensions["A"].width = 30
        wp.column_dimensions["B"].width = 110
        for row in wp.iter_rows():
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        for c in wp[1]:
            c.font = Font(bold=True)


def cmd_sampel(timpa: bool):
    if LEMBAR.exists() and not timpa:
        sys.exit(f"{LEMBAR} sudah ada; pakai --timpa bila memang ingin membuat ulang (isian akan hilang).")
    s = pilih_sampel()
    OUT.mkdir(parents=True, exist_ok=True)
    DIR_LEMBAR.mkdir(parents=True, exist_ok=True)
    s[["id", "batch_asal", "tahun", "jumlah_kata"]].rename(columns={"batch_asal": "batch"}).to_csv(
        OUT / "sampel_200_id.csv", index=False)
    tulis_lembar(s, LEMBAR)
    print(f"sampel: {len(s)} abstrak, {s.batch_asal.nunique()} batch, tahun {s.tahun.value_counts().sort_index().to_dict()}")
    print(f"rata-rata {s.jumlah_kata.mean():.1f} kata (korpus 194,2)")
    print(f"-> {OUT / 'sampel_200_id.csv'}\n-> {LEMBAR}")


def cmd_pra():
    from openpyxl import load_workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    pra = pd.read_csv(PRA, dtype=str).fillna("")
    lem = pd.read_excel(LEMBAR, sheet_name="Penilaian")
    assert pra.id.tolist() == lem.id.tolist(), "urutan ID pra-penilaian tidak sama dengan lembar"
    wb = load_workbook(LEMBAR)
    if "Pra-penilaian Claude" in wb.sheetnames:
        del wb["Pra-penilaian Claude"]
    ws = wb.create_sheet("Pra-penilaian Claude")
    ws.append(["Buka sheet ini SETELAH selesai mengisi sheet Penilaian. Skor di bawah adalah pra-penilaian Claude, "
               "bukan penilaian validator."])
    ws.merge_cells("A1:J1")
    ws["A1"].font = Font(bold=True, color="9C0006")
    kol = ["no", "id", "batch", "pra_skor_makna", "pra_skor_kelancaran", "pra_skor_istilah", "pra_skor_angka",
           "pra_layak", "pra_catatan", "pra_perbaikan"]
    ws.append(kol)
    for _, r in pra[kol].iterrows():
        ws.append([int(r.no), r.id, r.batch] + [int(r[k]) for k in kol[3:7]] + [r.pra_layak, r.pra_catatan,
                                                                                r.pra_perbaikan])
    for c in ws[2]:
        c.font = Font(bold=True)
        c.fill = PatternFill("solid", fgColor="DDDDDD")
    for kolom, x in zip("ABCDEFGHIJ", [5, 11, 7, 9, 11, 9, 9, 11, 70, 60]):
        ws.column_dimensions[kolom].width = x
    for row in ws.iter_rows(min_row=3):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A3"
    wb.move_sheet("Pra-penilaian Claude", offset=len(wb.sheetnames))
    wb.save(LEMBAR)
    print(f"pra-penilaian {len(pra)} baris ditulis ke sheet 'Pra-penilaian Claude' di {LEMBAR}")


def kesepakatan(d: pd.DataFrame) -> list[str]:
    """Kesepakatan skor dan keputusan layak antara validator dan pra-penilaian Claude."""
    if not PRA.exists():
        return []
    pra = pd.read_csv(PRA).set_index("id")
    baris = ["\n## Kesepakatan dengan pra-penilaian Claude\n",
             "| Aspek | Skor identik | Selisih <= 1 |", "|---|---|---|"]
    for k in ASPEK:
        a, b = d.set_index("id")[k], pra.loc[d.id, "pra_" + k].values
        baris.append(f"| {ASPEK[k]} | {koma(100 * (a.values == b).mean())}% | "
                     f"{koma(100 * (abs(a.values - b) <= 1).mean())}% |")
    v = d.layak_hitung.values
    c = (pra.loc[d.id, "pra_layak"] == "Layak").values
    baris.append(f"\nKeputusan layak/tidak layak sama pada {int((v == c).sum())} dari {len(d)} abstrak "
                 f"({koma(100 * (v == c).mean())}%).")
    return baris


def wilson(k: int, n: int, z: float = 1.96):
    p = k / n
    pusat = (p + z * z / (2 * n)) / (1 + z * z / n)
    lebar = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return pusat - lebar, pusat + lebar


def koma(x, d=1):
    return f"{x:.{d}f}".replace(".", ",")


def cmd_rekap(path: Path):
    d = pd.read_excel(path, sheet_name="Penilaian")
    for k in ASPEK:
        d[k] = pd.to_numeric(d[k], errors="coerce")
    bad = d[list(ASPEK)].stack().dropna()
    bad = bad[(bad < 1) | (bad > 5) | (bad % 1 != 0)]
    if len(bad):
        sys.exit(f"skor di luar 1-5 atau bukan bilangan bulat pada baris: {sorted({i + 2 for i, _ in bad.index})}")
    lengkap = d[list(ASPEK)].notna().all(axis=1)
    sebagian = d[list(ASPEK)].notna().any(axis=1) & ~lengkap
    if sebagian.any():
        print(f"PERINGATAN: {sebagian.sum()} baris terisi sebagian (no {d.no[sebagian].tolist()}); tidak dihitung.")
    d = d[lengkap].copy()
    n = len(d)
    if n == 0:
        sys.exit("belum ada baris yang dinilai lengkap")
    d["layak_hitung"] = d[list(ASPEK)].min(axis=1) >= 3
    k = int(d.layak_hitung.sum())
    lo, hi = wilson(k, n)
    tidak = d[~d.layak_hitung]
    diperbaiki = int(tidak.terjemahan_perbaikan.fillna("").astype(str).str.strip().ne("").sum())
    tanpa_catatan = int((d[list(ASPEK)].min(axis=1) < 4).sum()
                        - (d[d[list(ASPEK)].min(axis=1) < 4].catatan_kesalahan.fillna("").astype(str)
                           .str.strip().ne("").sum()))

    baris = []
    for kol, nama in ASPEK.items():
        x = d[kol]
        baris.append({"aspek": nama, "rata_rata": round(x.mean(), 2), "sd": round(x.std(ddof=1), 2) if n > 1 else 0,
                      "persen_skor_ge4": round(100 * (x >= 4).mean(), 1), "jumlah_skor_lt3": int((x < 3).sum()),
                      **{f"skor_{v}": int((x == v).sum()) for v in range(1, 6)}})
    tab = pd.DataFrame(baris)
    OUT.mkdir(parents=True, exist_ok=True)
    tab.to_csv(OUT / "rekap_aspek.csv", index=False)
    sempurna = int((d[list(ASPEK)].min(axis=1) == 5).sum())

    md = [f"# Rekap validasi terjemahan guru\n",
          f"Sumber: `{path.name}`. Dinilai lengkap: {n} dari {len(lengkap)} abstrak sampel.\n",
          f"- Layak: **{k} dari {n} ({koma(100 * k / n)}%)**, interval Wilson 95% {koma(100 * lo)}–{koma(100 * hi)}%",
          f"- Tidak layak: {n - k}, diperbaiki validator: {diperbaiki}",
          f"- Semua aspek bernilai 5: {sempurna} ({koma(100 * sempurna / n)}%)",
          f"- Baris dengan skor < 4 tanpa catatan kesalahan: {tanpa_catatan}\n",
          "| Aspek | Rata-rata ± sd | Skor ≥ 4 | Skor < 3 |", "|---|---|---|---|"]
    for r in baris:
        md.append(f"| {r['aspek']} | {koma(r['rata_rata'], 2)} ± {koma(r['sd'], 2)} | "
                  f"{koma(r['persen_skor_ge4'])}% | {r['jumlah_skor_lt3']} |")
    md.append("\nSebaran skor per aspek ada di `rekap_aspek.csv`.")
    md += kesepakatan(d)
    if len(tidak):
        md.append("\n## Terjemahan tidak layak\n")
        for _, r in tidak.iterrows():
            md.append(f"- {r.id} (batch {int(r.batch):02d}): {str(r.catatan_kesalahan).strip() if pd.notna(r.catatan_kesalahan) else '-'}")
    (OUT / "rekap_validasi.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2 or sys.argv[1] not in {"sampel", "rekap", "pra"}:
        sys.exit(__doc__)
    if sys.argv[1] == "sampel":
        cmd_sampel("--timpa" in sys.argv)
    elif sys.argv[1] == "pra":
        cmd_pra()
    else:
        cmd_rekap(Path(sys.argv[2]) if len(sys.argv) > 2 else LEMBAR)
