"""Sampel analisis kesalahan: 50 kalimat dari 50 abstrak tes, sama untuk kelima model.

Skema (paper/RENCANA_ANALISIS_KESALAHAN.md):
  1. Ambil 50 abstrak acak (seed 42) dari 200 abstrak tes, proporsional per jurnal (JTIIK 94, JNTETI 87, RESTI 19).
  2. Dari tiap abstrak ambil satu kalimat acak (seed 42). Syarat: jumlah kalimat sumber dan kelima keluaran
     (pred_tuning) sama; abstrak yang tidak memenuhi dilewati dan diganti abstrak lain dari jurnal yang sama.
     Acuan penulis hanya sejajar per urutan pada sekitar separuh abstrak (jumlah kalimat Indonesia sering berbeda dari
     Inggris); bila jumlahnya berbeda, kalimat acuan dipilih sebagai kalimat acuan dengan chrF rata-rata
     tertinggi terhadap kelima keluaran dan diberi tanda "chrF" di kolom acuan_sejajar agar pemeriksa
     mengeceknya. Acuan hanya pembanding; label kesalahan menilai terjemahan terhadap kalimat sumber.
  3. Tulis daftar sampel dan lembar verifikasi (satu baris per kalimat x model).

Subperintah:
  python scripts/5_evaluasi/sampel_kesalahan.py sampel    -> sampel_50.csv, lembar_verifikasi.xlsx (pra_label kosong)
  python scripts/5_evaluasi/sampel_kesalahan.py isi_label -> menempelkan hasil/analisis_kesalahan/pra_label.csv
                                                              ke lembar_verifikasi.xlsx
  python scripts/5_evaluasi/sampel_kesalahan.py rekap     -> rekap_kategori.csv dari label akhir (setelah verifikasi)

Keluaran di hasil/analisis_kesalahan/.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sacrebleu.metrics import CHRF

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "hasil" / "analisis_kesalahan"
MODEL = {"Gemma": "gemma4_e4b", "Sahabat-AI": "sahabatai_8b", "Qwen": "qwen35_4b",
         "Cendol": "cendol_7b", "mT5": "mt5_xl"}
KUOTA = {"JTIIK": 23, "JNTETI": 22, "RESTI": 5}
SEED = 42
MIN_KATA, MAX_KATA = 10, 45          # panjang kalimat sumber yang dipertimbangkan
RASIO = (0.4, 2.5)                   # rasio kata keluaran/sumber; di luar ini dianggap tidak sejajar

KATEGORI = ["Salah makna", "Informasi terlewat", "Informasi bertambah", "Istilah tidak diterjemahkan",
            "Bentuk kata/imbuhan tidak lazim", "Susunan frasa mengikuti Inggris", "Serapan tidak baku",
            "Angka/ejaan/tanda baca"]

SINGKATAN = ["et al.", "e.g.", "i.e.", "etc.", "vs.", "Fig.", "Dr.", "Prof.", "No.", "dkk.", "dsb.", "dst.",
             "yaitu.", "mis.", "Tbk.", "Ir.", "St.", "Jr.", "approx.", "cf.", "al."]


def pecah_kalimat(teks: str) -> list[str]:
    """Pecah teks menjadi kalimat; titik pada singkatan, desimal, dan inisial tidak memutus kalimat."""
    t = re.sub(r"\s+", " ", str(teks)).strip()
    for s in SINGKATAN:
        t = t.replace(s, s.replace(".", "<DOT>"))
    t = re.sub(r"(?<=\d)\.(?=\d)", "<DOT>", t)              # 0.95, 3.2.10
    t = re.sub(r"\b([A-Z])\.(?=\s?[A-Z]\.)", r"\1<DOT>", t)  # inisial berurutan: U.S.A.
    bagian = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(\[0-9])", t)
    return [b.replace("<DOT>", ".").strip() for b in bagian if b.strip()]


def muat():
    data = {n: pd.read_csv(ROOT / "hasil" / f / "uji200" / "prediksi_test.csv") for n, f in MODEL.items()}
    dasar = next(iter(data.values()))
    for n, d in data.items():
        assert d.id.tolist() == dasar.id.tolist(), f"urutan id berbeda pada {n}"
        assert (d.abstrak_en == dasar.abstrak_en).all()
    return data, dasar


def jurnal_pendek(j: str) -> str:
    for k in KUOTA:
        if k in j:
            return k
    raise ValueError(j)


def pilih_sampel():
    data, dasar = muat()
    rng = np.random.default_rng(SEED)
    baris, dilewati = [], []
    for kode, kuota in KUOTA.items():
        idx = [i for i, j in enumerate(dasar.jurnal) if jurnal_pendek(j) == kode]
        rng.shuffle(idx)
        terpilih = 0
        for i in idx:
            if terpilih == kuota:
                break
            sumber = pecah_kalimat(dasar.abstrak_en[i])
            acuan = pecah_kalimat(dasar.abstrak_id[i])
            pred = {n: pecah_kalimat(d.pred_tuning[i]) for n, d in data.items()}
            n_kal = len(sumber)
            if any(len(p) != n_kal for p in pred.values()):
                dilewati.append((dasar.id[i], "jumlah kalimat keluaran tidak sama dengan sumber"))
                continue
            kandidat = []
            for k in range(n_kal):
                nk = len(sumber[k].split())
                if not MIN_KATA <= nk <= MAX_KATA:
                    continue
                rasio = [len(p[k].split()) / nk for p in pred.values()]
                if all(RASIO[0] <= r <= RASIO[1] for r in rasio):
                    kandidat.append(k)
            if not kandidat:
                dilewati.append((dasar.id[i], "tidak ada kalimat sejajar"))
                continue
            k = int(rng.choice(kandidat))
            if len(acuan) == n_kal:
                ka, sejajar = k, "urutan"
            else:
                skor = [np.mean([CHRF().sentence_score(p[k], [a]).score for p in pred.values()]) for a in acuan]
                ka, sejajar = int(np.argmax(skor)), "chrF"
            baris.append({"id": dasar.id[i], "jurnal": kode, "tahun": int(dasar.tahun[i]), "idx_kalimat": k,
                          "n_kalimat": n_kal, "sumber": sumber[k], "acuan": acuan[ka], "acuan_sejajar": sejajar,
                          "n_kalimat_acuan": len(acuan),
                          **{f"pred_{n}": pred[n][k] for n in MODEL}})
            terpilih += 1
        assert terpilih == kuota, f"{kode}: hanya {terpilih} dari {kuota}"
    sampel = pd.DataFrame(baris).sort_values("id").reset_index(drop=True)
    sampel.insert(0, "no_kalimat", range(1, len(sampel) + 1))
    return sampel, dilewati


def lembar_dari(sampel: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for _, r in sampel.iterrows():
        for n in MODEL:
            rows.append({"no_kalimat": r.no_kalimat, "id": r.id, "jurnal": r.jurnal, "tahun": r.tahun,
                         "sumber": r.sumber, "acuan": r.acuan, "acuan_sejajar": r.acuan_sejajar, "model": n, "terjemahan": r[f"pred_{n}"],
                         "pra_label": "", "keparahan": "", "alasan": "", "keputusan": "", "label_akhir": "",
                         "keparahan_akhir": "", "catatan": "", "pemeriksa": ""})
    return pd.DataFrame(rows)


def tulis_xlsx(lembar: pd.DataFrame, path: Path):
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation
    with pd.ExcelWriter(path, engine="openpyxl") as w:
        lembar.to_excel(w, index=False, sheet_name="verifikasi")
        pd.DataFrame({"kategori": KATEGORI}).to_excel(w, index=False, sheet_name="kategori")
        ws = w.sheets["verifikasi"]
        lebar = {"A": 6, "B": 11, "C": 8, "D": 6, "E": 45, "F": 45, "G": 10, "H": 11, "I": 45, "J": 30, "K": 9,
                 "L": 40, "M": 11, "N": 30, "O": 9, "P": 25, "Q": 12}
        for k, v in lebar.items():
            ws.column_dimensions[k].width = v
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="DDDDDD")
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes = "A2"
        dv = DataValidation(type="list", formula1='"setuju,ganti,hapus"', allow_blank=True)
        ws.add_data_validation(dv)
        dv.add(f"M2:M{len(lembar) + 1}")
        dv2 = DataValidation(type="list", formula1='"minor,mayor"', allow_blank=True)
        ws.add_data_validation(dv2)
        dv2.add(f"K2:K{len(lembar) + 1}")
        dv2.add(f"O2:O{len(lembar) + 1}")


def cegah_timpa():
    """Jangan menimpa lembar yang kolom keputusannya sudah terisi (draf maupun hasil verifikasi)."""
    path = OUT / "lembar_verifikasi.xlsx"
    if path.exists() and "--paksa" not in sys.argv:
        lama = pd.read_excel(path, sheet_name="verifikasi", dtype=str).fillna("")
        if (lama.keputusan.str.strip() != "").any():
            sys.exit("lembar_verifikasi.xlsx sudah berisi keputusan; tidak ditimpa. Tambahkan --paksa kalau memang "
                     "mau menimpanya (salin dulu filenya).")


def cmd_sampel():
    cegah_timpa()
    OUT.mkdir(parents=True, exist_ok=True)
    sampel, dilewati = pilih_sampel()
    sampel.to_csv(OUT / "sampel_50.csv", index=False, encoding="utf-8")
    tulis_xlsx(lembar_dari(sampel), OUT / "lembar_verifikasi.xlsx")
    print(f"{len(sampel)} kalimat dari {sampel.id.nunique()} abstrak;", sampel.jurnal.value_counts().to_dict())
    print(f"abstrak dilewati karena tidak sejajar: {len(dilewati)}")
    print("kata sumber per kalimat: rata-rata", round(sampel.sumber.str.split().str.len().mean(), 1))


def cmd_isi_label():
    """Tempelkan pra_label.csv (kolom no_kalimat, model, pra_label, keparahan, alasan) ke lembar verifikasi."""
    cegah_timpa()
    sampel = pd.read_csv(OUT / "sampel_50.csv")
    lembar = lembar_dari(sampel)
    lab = pd.read_csv(OUT / "pra_label.csv", dtype=str).fillna("")
    assert len(lab) == len(lembar) and not lab.duplicated(["no_kalimat", "model"]).any()
    lab["no_kalimat"] = lab.no_kalimat.astype(int)
    kunci = ["no_kalimat", "model"]
    lembar = lembar.drop(columns=["pra_label", "keparahan", "alasan"]).merge(lab[kunci + ["pra_label", "keparahan", "alasan"]],
                                                                             on=kunci, how="left", validate="1:1")
    lembar = lembar[["no_kalimat", "id", "jurnal", "tahun", "sumber", "acuan", "acuan_sejajar", "model", "terjemahan", "pra_label",
                     "keparahan", "alasan", "keputusan", "label_akhir", "keparahan_akhir", "catatan", "pemeriksa"]]
    tulis_xlsx(lembar, OUT / "lembar_verifikasi.xlsx")
    print("lembar diisi:", len(lembar), "baris")


def label_efektif(r):
    """Label yang berlaku: pra-label bila 'setuju' atau kosong, label_akhir bila 'ganti', kosong bila 'hapus'."""
    ket = str(r.get("keputusan", "") or "").strip().lower()
    if ket == "hapus":
        return ""
    if ket == "ganti":
        return str(r.get("label_akhir", "") or "")
    return str(r.get("pra_label", "") or "")


def cmd_rekap(sementara=False):
    lembar = pd.read_excel(OUT / "lembar_verifikasi.xlsx", sheet_name="verifikasi", dtype=str).fillna("")
    if not sementara:
        belum = lembar[lembar.keputusan.str.strip() == ""]
        if len(belum):
            sys.exit(f"{len(belum)} baris belum diverifikasi (kolom keputusan kosong); pakai 'rekap_sementara' "
                     "untuk melihat hitungan dari pra-label.")
        draf = lembar[lembar.pemeriksa.str.contains("draf Claude", case=False)]
        if len(draf):
            sys.exit(f"{len(draf)} baris masih berstatus 'draf Claude' di kolom pemeriksa; ganti dengan nama pemeriksa "
                     "setelah dicek kelompok.")
    lembar["label"] = lembar.apply(label_efektif, axis=1)
    hitung = {m: {k: 0 for k in KATEGORI} for m in MODEL}
    bersih = {m: 0 for m in MODEL}
    for _, r in lembar.iterrows():
        daftar = [x.strip() for x in re.split(r"[;|]", r.label) if x.strip()]
        for x in daftar:
            assert x in KATEGORI, f"kategori tidak dikenal: {x!r} (kalimat {r.no_kalimat}, {r.model})"
            hitung[r.model][x] += 1
        bersih[r.model] += not daftar
    rekap = pd.DataFrame(hitung).loc[KATEGORI]
    rekap.loc["Total kesalahan"] = rekap.sum()
    rekap.loc["Kalimat tanpa kesalahan"] = pd.Series(bersih)
    rekap.index.name = "kategori"
    nama = "rekap_kategori_sementara.csv" if sementara else "rekap_kategori.csv"
    rekap.to_csv(OUT / nama, encoding="utf-8")
    print(rekap.to_string())


if __name__ == "__main__":
    perintah = sys.argv[1] if len(sys.argv) > 1 else "sampel"
    {"sampel": cmd_sampel, "isi_label": cmd_isi_label, "rekap": cmd_rekap,
     "rekap_sementara": lambda: cmd_rekap(True)}[perintah]()
