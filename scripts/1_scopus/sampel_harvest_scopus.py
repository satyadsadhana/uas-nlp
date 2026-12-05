"""Uji coba harvesting Scopus dengan query final (sebelum pengambilan ±2.600 abstrak).

1. Hitung jumlah artikel per tahun (2022-2025) dan per bulan (cek filter PUBDATETXT jalan).
2. Ambil N abstrak contoh dari tahun/bulan acak, posisi acak di hasil pencarian.
3. Simpan ke UAS/data/scopus/sampel_scopus.csv (UTF-8) dan hitungan ke UAS/data/scopus/hitungan_scopus.json.

API key dibaca dari env ELSEVIER_API_KEY atau ~/.config/pybliometrics.cfg. Key tidak dicetak.

Pakai:
    python sampel_harvest_scopus.py        # 5 abstrak
    python sampel_harvest_scopus.py 3
"""
import configparser
import csv
import json
import os
import random
import re
import sys
import time
from pathlib import Path

import requests

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
# Filter C: Computer Science, boleh menempel Engineering/Mathematics/Decision Sciences,
# tapi buang jurnal yang juga dicap bidang non-teknologi (medis, sosial, bisnis, kimia, dll.).
NON_TECH = ("PHYS MATE SOCI CENG CHEM BIOC ENVI ENER MEDI BUSI NEUR AGRI ARTS HEAL "
            "PSYC EART ECON PHAR IMMU MULT DENT NURS").split()
# Dibungkus kurung: di Scopus AND NOT diproses paling akhir, jadi tanpa kurung
# filter tahun/bulan yang ditambahkan setelahnya ikut masuk ke bagian NOT.
BASE = ("(SUBJAREA(COMP) AND LANGUAGE(english) AND DOCTYPE(ar) AND SRCTYPE(j) AND NOT ("
        + " OR ".join(f"SUBJAREA({a})" for a in NON_TECH) + "))")
YEARS = [2022, 2023, 2024, 2025]
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]
OUT = Path(__file__).resolve().parents[2] / "data" / "scopus"
SEARCH = "https://api.elsevier.com/content/search/scopus"
random.seed(42)


def load_key():
    key = os.environ.get("ELSEVIER_API_KEY")
    if key:
        return key.strip()
    c = configparser.ConfigParser()
    c.read(Path.home() / ".config" / "pybliometrics.cfg")
    key = c.get("Authentication", "APIKey", fallback="").split(",")[0].strip()
    if not key:
        sys.exit("API key tidak ditemukan.")
    return key


HEADERS = {"X-ELS-APIKey": load_key(), "Accept": "application/json"}


def get(url, params=None):
    for attempt in range(3):
        r = requests.get(url, headers=HEADERS, params=params, timeout=30)
        if r.status_code == 429:
            time.sleep(5 * (attempt + 1))
            continue
        time.sleep(0.2)
        return r
    return r


def count(query):
    r = get(SEARCH, {"query": query, "count": 1, "field": "eid"})
    if r.status_code != 200:
        return None, r.status_code
    return int(r.json()["search-results"]["opensearch:totalResults"]), r


def clean_abstract(text):
    t = " ".join(text.split())
    # buang kalimat hak cipta di akhir/awal
    t = re.sub(r"\s*(©|\(c\)|Copyright)\s*\d{4}.*$", "", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "", t)
    return t.strip()


def main():
    OUT.mkdir(parents=True, exist_ok=True)

    # 1. Hitungan per tahun dan per bulan
    hitungan = {}
    print("== Hitungan artikel ==")
    for y in YEARS:
        total, r = count(f"{BASE} AND PUBYEAR = {y}")
        bulan = {}
        for m in MONTHS:
            c, _ = count(f"{BASE} AND PUBYEAR = {y} AND PUBDATETXT({m} {y})")
            bulan[m] = c
        jumlah_bulan = sum(v for v in bulan.values() if v)
        hitungan[y] = {"total": total, "per_bulan": bulan, "jumlah_per_bulan": jumlah_bulan}
        print(f"{y}: total {total:,} | jumlah 12 bulan {jumlah_bulan:,} "
              f"({jumlah_bulan / total:.0%} dari total)")
        print("   " + " ".join(f"{m[:3]}={bulan[m]:,}" if bulan[m] is not None else f"{m[:3]}=ERR"
                             for m in MONTHS))
    quota = r.headers.get("X-RateLimit-Remaining") if hasattr(r, "headers") else None
    (OUT / "hitungan_scopus.json").write_text(json.dumps(hitungan, indent=2), encoding="utf-8")

    # 2. Ambil N abstrak dari tahun/bulan acak (satu per tahun dulu, sisanya acak)
    print("\n== Contoh abstrak ==")
    picks = [YEARS[i % len(YEARS)] for i in range(N)]
    rows, n_abs_req = [], 0
    for i, y in enumerate(picks, 1):
        m = random.choice(MONTHS)
        c = hitungan[y]["per_bulan"][m] or 0
        start = random.randrange(min(c, 5000)) if c else 0
        r = get(SEARCH, {"query": f"{BASE} AND PUBYEAR = {y} AND PUBDATETXT({m} {y})",
                         "start": start, "count": 1,
                         "field": "eid,dc:title,prism:publicationName,prism:coverDate,prism:doi"})
        e = r.json()["search-results"]["entry"][0]
        a = get(f"https://api.elsevier.com/content/abstract/eid/{e['eid']}", {"view": "META_ABS"})
        n_abs_req += 1
        core = a.json().get("abstracts-retrieval-response", {}).get("coredata", {}) if a.status_code == 200 else {}
        raw = core.get("dc:description") or ""
        bersih = clean_abstract(raw)
        row = {
            "eid": e["eid"],
            "doi": core.get("prism:doi", e.get("prism:doi", "")),
            "judul": core.get("dc:title", e.get("dc:title", "")),
            "jurnal": core.get("prism:publicationName", ""),
            "issn": core.get("prism:issn", ""),
            "tanggal": core.get("prism:coverDate", ""),
            "tahun_query": y,
            "bulan_query": m,
            "open_access": core.get("openaccess", ""),
            "jumlah_kata": len(bersih.split()),
            "abstrak_en_mentah": raw,
            "abstrak_en": bersih,
            "url": f"https://doi.org/{core['prism:doi']}" if core.get("prism:doi") else "",
        }
        rows.append(row)
        print(f"{i}. [{y} {m}, posisi {start}] HTTP {a.status_code} | {row['jumlah_kata']} kata | "
              f"{row['jurnal']}")
        print(f"   {row['judul'][:100]}")

    with open(OUT / "sampel_scopus.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"\nTersimpan: {OUT / 'sampel_scopus.csv'} dan hitungan_scopus.json")
    print(f"Sisa kuota search: {quota}")


if __name__ == "__main__":
    main()
