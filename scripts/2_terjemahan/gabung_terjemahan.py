"""Gabungkan file terjemahan (_tgt_XX.txt) dengan sumber Inggris, lalu QC otomatis.

Pakai:
    python gabung_terjemahan.py --batch batch01

Input  : data/terjemahan/<batch>/_tgt_*.txt  (format: "### SCO_xxxx" lalu teks terjemahan)
         data/scopus/scopus_abstrak_en_bersih.csv
Output : data/terjemahan/<batch>/<batch>_paralel.csv   (id, eid, tahun, jurnal, abstrak_en, abstrak_id, + kolom QC)
         data/terjemahan/<batch>/<batch>_qc.txt       (ringkasan QC)
"""
import argparse
import glob
import re
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"
DIR = DATA / "terjemahan"

# kata fungsi bahasa Indonesia dan Inggris untuk cek bahasa sederhana
ID_WORDS = {"yang", "dan", "dengan", "untuk", "dalam", "pada", "ini", "dari", "adalah", "kami", "tersebut", "serta"}
EN_WORDS = {"the", "and", "with", "for", "this", "that", "are", "is", "of", "we", "which", "these"}


def baca_tgt(folder):
    hasil = {}
    for f in sorted(glob.glob(str(folder / "_tgt_*.txt"))):
        teks = Path(f).read_text(encoding="utf-8")
        for blok in re.split(r"^### ", teks, flags=re.M):
            blok = blok.strip()
            if not blok:
                continue
            id_, _, isi = blok.partition("\n")
            hasil[id_.strip()] = isi.strip()
    return hasil


def angka(teks, sumber_en):
    """Ambil angka; di sisi Inggris desimal titik diubah ke koma, pemisah ribuan dibuang."""
    if sumber_en:
        teks = re.sub(r"(\d),(\d{3})\b", r"\1\2", teks)       # 7,000 -> 7000
        teks = re.sub(r"(\d)\.(\d)", r"\1,\2", teks)           # 0.95 -> 0,95
    else:
        teks = re.sub(r"(\d)\.(\d{3})\b", r"\1\2", teks)       # 7.000 -> 7000
    return re.findall(r"\d+(?:,\d+)?", teks)


def kata(t):
    return re.findall(r"[a-zA-Z]+", t.lower())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="batch01")
    args = ap.parse_args()

    src = pd.read_csv(DATA / "scopus" / "scopus_abstrak_en_bersih.csv")
    # tiap batch ada di foldernya sendiri (data/terjemahan/batchNN/)
    folder = DIR / args.batch if (DIR / args.batch).is_dir() else DIR
    daftar = pd.read_csv(folder / f"{args.batch}_daftar_id.csv")
    tgt = baca_tgt(folder)

    df = src[src.id.isin(daftar.id)].copy()
    df["abstrak_id"] = df.id.map(tgt)

    hilang = df[df.abstrak_id.isna()].id.tolist()
    lebih = sorted(set(tgt) - set(daftar.id))

    catatan = []
    rasio, ang_hilang, skor_id = [], [], []
    for _, r in df.iterrows():
        en, idn = r.abstrak_en, r.abstrak_id or ""
        rasio.append(round(len(idn) / len(en), 2) if idn else 0)
        a_en, a_id = angka(en, True), angka(idn, False)
        sisa = list(a_id)
        miss = []
        for a in a_en:
            if a in sisa:
                sisa.remove(a)
            elif a.replace(",", ".") in idn:
                # nomor versi, DOI, nama seperti "PM2.5" sengaja tetap memakai titik
                continue
            else:
                miss.append(a)
        ang_hilang.append(" ".join(miss))
        w = kata(idn)
        n_id = sum(x in ID_WORDS for x in w)
        n_en = sum(x in EN_WORDS for x in w)
        skor_id.append(round(n_id / max(1, n_id + n_en), 2))
    df["rasio_panjang"] = rasio
    df["angka_tidak_ditemukan"] = ang_hilang
    df["skor_bahasa_id"] = skor_id
    df["kalimat_en"] = df.abstrak_en.str.count(r"[.!?](?:\s|$)")
    df["kalimat_id"] = df.abstrak_id.fillna("").str.count(r"[.!?](?:\s|$)")

    flag = df[(df.rasio_panjang < 0.9) | (df.rasio_panjang > 1.6) | (df.angka_tidak_ditemukan != "")
              | (df.skor_bahasa_id < 0.8)]

    kolom = ["id", "eid", "tahun", "jurnal", "jumlah_kata", "abstrak_en", "abstrak_id",
             "rasio_panjang", "kalimat_en", "kalimat_id", "angka_tidak_ditemukan", "skor_bahasa_id"]
    out = folder / f"{args.batch}_paralel.csv"
    df[kolom].to_csv(out, index=False, encoding="utf-8")

    catatan.append(f"Batch: {args.batch}")
    catatan.append(f"Pasangan: {df.abstrak_id.notna().sum()} dari {len(daftar)}")
    catatan.append(f"ID tanpa terjemahan: {hilang or '-'}")
    catatan.append(f"Terjemahan tanpa ID di daftar: {lebih or '-'}")
    catatan.append(f"Rasio panjang karakter ID/EN: rata-rata {df.rasio_panjang.mean():.2f}, "
                   f"min {df.rasio_panjang.min()}, maks {df.rasio_panjang.max()}")
    catatan.append(f"Kalimat: EN {df.kalimat_en.sum()}, ID {df.kalimat_id.sum()}")
    catatan.append(f"Kata EN total: {df.jumlah_kata.sum()}, kata ID total: {df.abstrak_id.str.split().str.len().sum()}")
    catatan.append(f"Skor bahasa Indonesia minimum: {df.skor_bahasa_id.min()}")
    catatan.append(f"\nDitandai untuk dicek manual: {len(flag)}")
    for _, r in flag.iterrows():
        catatan.append(f"  {r.id}: rasio {r.rasio_panjang}, angka hilang [{r.angka_tidak_ditemukan}], "
                       f"skor_id {r.skor_bahasa_id}")
    teks = "\n".join(catatan)
    (folder / f"{args.batch}_qc.txt").write_text(teks, encoding="utf-8")
    print(teks)
    print(f"\nTersimpan: {out}")


if __name__ == "__main__":
    main()
