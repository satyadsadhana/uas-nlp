"""Lembar validasi kesetaraan pasangan EN-ID data tes SINTA.

Keputusan awal (Claude) diisikan dulu; validator memeriksa dan mengubah bila tidak setuju.
  python scripts/3_data_tes/validasi_sinta.py lembar   -> buat xlsx
  python scripts/3_data_tes/validasi_sinta.py rekap    -> rekap hasil validator
"""
import sys
from pathlib import Path
import pandas as pd
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[2]
SINTA = ROOT / "data" / "sinta"
XLSX = ROOT / "data" / "terjemahan" / "validasi" / "lembar_validasi_sinta.xlsx"
OUT = ROOT / "hasil" / "validasi_sinta"
OPSI = ["layak", "layak (catatan)", "tidak layak"]
KOLOM = ["no", "id", "status", "jurnal", "tahun", "abstrak_en", "abstrak_id",
         "keputusan", "catatan"]


def data():
    v = pd.read_csv(SINTA / "verifikasi_120.csv")
    pool = pd.read_csv(SINTA / "pool_dwibahasa.csv").set_index("id")
    t = pd.read_csv(SINTA / "test.csv").set_index("id")
    rows = []
    for i, r in enumerate(v.itertuples(), 1):
        p = pool.loc[r.id]
        status = t.loc[r.id, "peran"] if r.id in t.index else "ditolak"
        rows.append([i, r.id, status, p.kode, int(p.tahun), p.abstrak_en,
                     p.abstrak_id, r.keputusan, r.alasan])
    return rows


def lembar():
    if XLSX.exists() and "--timpa" not in sys.argv:
        sys.exit(f"{XLSX} sudah ada; pakai --timpa untuk menimpa.")
    wb = Workbook()
    ws = wb.active
    ws.title = "Penilaian"
    ws.append(KOLOM)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="305496")
    for r in data():
        ws.append(r)
    for col, w in zip("ABCDEFGHI", [5, 12, 10, 8, 7, 70, 70, 16, 50]):
        ws.column_dimensions[col].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    dv = DataValidation(type="list", formula1='"' + ",".join(OPSI) + '"')
    ws.add_data_validation(dv)
    dv.add(f"H2:H{ws.max_row}")
    ws.freeze_panes = "F2"
    p = wb.create_sheet("Petunjuk")
    for line in [
        "Tugas: periksa apakah abstrak ID setara isinya dengan abstrak EN (untuk data tes).",
        "Kolom keputusan & catatan sudah berisi catatan awal. Ubah bila tidak setuju.",
        "layak = isi setara; layak (catatan) = setara dengan perbedaan kecil;",
        "tidak layak = ada kalimat/informasi yang ditambah, dihapus, atau berbeda makna.",
        "status: utama = dipakai di data tes (200), cadangan = pengganti, ditolak = tidak dipakai.",
        "Bila mengubah keputusan, tulis alasannya di kolom catatan.",
    ]:
        p.append([line])
    p.column_dimensions["A"].width = 110
    XLSX.parent.mkdir(parents=True, exist_ok=True)
    wb.save(XLSX)
    print(f"Ditulis {XLSX} ({ws.max_row - 1} pasangan)")


def rekap():
    awal = pd.DataFrame(data(), columns=KOLOM).set_index("id")
    val = pd.read_excel(XLSX, sheet_name="Penilaian").set_index("id")
    ubah = awal.keputusan != val.keputusan.reindex(awal.index)
    OUT.mkdir(parents=True, exist_ok=True)
    L = ["# Rekap validasi kesetaraan data tes SINTA", "",
         f"Pasangan diperiksa: {len(val)}", "", "## Keputusan akhir validator", ""]
    tab = pd.crosstab(val.status, val.keputusan, margins=True, margins_name="total")
    L += [tab.to_markdown(), "", f"Keputusan diubah validator: {int(ubah.sum())}", ""]
    if ubah.any():
        d = pd.DataFrame({"status": awal.status, "awal": awal.keputusan,
                          "akhir": val.keputusan, "catatan": val.catatan})[ubah]
        L += [d.to_markdown(), ""]
    bad = val[(val.status == "utama") & (val.keputusan == "tidak layak")]
    L += [f"Data tes utama yang dinyatakan tidak layak: {len(bad)}"
          + (" -> perlu diganti dari cadangan dan skor dihitung ulang." if len(bad) else "")]
    (OUT / "rekap_validasi_sinta.md").write_text("\n".join(L), encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    {"lembar": lembar, "rekap": rekap}[sys.argv[1]]()
