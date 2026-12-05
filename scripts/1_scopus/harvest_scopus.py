"""Harvesting abstrak Scopus untuk data latih (filter C, 2022-2025).

Cara sampling (acak seragam per tahun, termasuk artikel tanpa bulan terbit):
  1. Tiap tahun dipecah ke jendela ORIG-LOAD-DATE (tanggal masuk Scopus) yang isinya < 5.000
     artikel, karena Search API hanya bisa membuka posisi 0-4.999 per query.
  2. Tiap pengambilan: pilih jendela dengan peluang sebanding ukurannya, lalu posisi acak di
     dalamnya. Hasilnya setara mengambil acak dari seluruh artikel tahun itu.
  3. Batas maksimal MAX_PER_JURNAL abstrak per jurnal (total semua tahun). Kalau penuh, diundi ulang.
  4. Tiap tahun dikumpulkan sampai TARGET_PER_TAHUN abstrak lolos filter dasar.

Bisa dilanjutkan: setiap record disimpan langsung ke data/scopus/scopus_raw.jsonl. Jalankan ulang
skripnya, record yang sudah ada dilewati.

Output:
  data/scopus/scopus_strata.json       hitungan jendela per tahun
  data/scopus/scopus_raw.jsonl         semua record yang diambil (termasuk yang ditolak + alasannya)
  data/scopus/scopus_abstrak_en.csv    mentah, semua record
  data/scopus/scopus_abstrak_en_bersih.csv   lolos cleaning

Pakai:
    python harvest_scopus.py                 # target default 650/tahun
    python harvest_scopus.py --per-tahun 5   # uji coba kecil
    python harvest_scopus.py --hanya-export  # bangun ulang CSV dari jsonl
"""
import argparse
import configparser
import csv
import datetime as dt
import json
import os
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

import requests

YEARS = [2022, 2023, 2024, 2025]
MAX_PER_JURNAL = 20
MIN_KATA, MAX_KATA = 80, 400
WINDOW_MAX = 4500  # di bawah batas 5.000 posisi Search API
NON_TECH = ("PHYS MATE SOCI CENG CHEM BIOC ENVI ENER MEDI BUSI NEUR AGRI ARTS HEAL "
            "PSYC EART ECON PHAR IMMU MULT DENT NURS").split()
# Dibungkus kurung: di Scopus AND NOT diproses paling akhir.
BASE = ("(SUBJAREA(COMP) AND LANGUAGE(english) AND DOCTYPE(ar) AND SRCTYPE(j) AND NOT ("
        + " OR ".join(f"SUBJAREA({a})" for a in NON_TECH) + "))")
LOAD_START, LOAD_END = dt.date(2019, 1, 1), dt.date(2027, 1, 1)

DATA = Path(__file__).resolve().parents[2] / "data" / "scopus"
STRATA_F = DATA / "scopus_strata.json"
RAW_F = DATA / "scopus_raw.jsonl"
SEARCH = "https://api.elsevier.com/content/search/scopus"
ABSTRACT = "https://api.elsevier.com/content/abstract/eid/{}"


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


SESSION = requests.Session()
QUOTA = {}


def get(url, params=None):
    for attempt in range(6):
        try:
            r = SESSION.get(url, params=params, timeout=40)
        except requests.RequestException as e:
            print(f"   ! koneksi gagal ({e.__class__.__name__}), coba lagi")
            time.sleep(5 * (attempt + 1))
            continue
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(5 * (attempt + 1))
            continue
        kind = "search" if url == SEARCH else "abstract"
        QUOTA[kind] = r.headers.get("X-RateLimit-Remaining")
        time.sleep(0.15)
        return r
    sys.exit("Berhenti: koneksi ke API gagal terus. Cek internet/VPN, lalu jalankan ulang (data aman).")


# ---------- strata ----------

def d2s(d):
    return d.strftime("%Y%m%d")


def window_query(year, a, b):
    # AFT/BEF eksklusif: jendela [a, b) = AFT (a-1) AND BEF b
    return (f"{BASE} AND PUBYEAR = {year} AND ORIG-LOAD-DATE AFT {d2s(a - dt.timedelta(days=1))}"
            f" AND ORIG-LOAD-DATE BEF {d2s(b)}")


def count(q):
    r = get(SEARCH, {"query": q, "count": 1, "field": "eid"})
    if r.status_code != 200:
        raise RuntimeError(f"count gagal HTTP {r.status_code}: {r.text[:200]}")
    return int(r.json()["search-results"]["opensearch:totalResults"])


def split_window(year, a, b, out):
    n = count(window_query(year, a, b))
    if n == 0:
        return
    if n <= WINDOW_MAX or (b - a).days <= 1:
        out.append({"a": a.isoformat(), "b": b.isoformat(), "n": n})
        return
    mid = a + (b - a) / 2
    split_window(year, a, mid, out)
    split_window(year, mid, b, out)


def build_strata():
    if STRATA_F.exists():
        return json.loads(STRATA_F.read_text(encoding="utf-8"))
    strata = {}
    for y in YEARS:
        total = count(f"{BASE} AND PUBYEAR = {y}")
        wins = []
        # tail sebelum LOAD_START dan sesudah LOAD_END
        before = count(f"{BASE} AND PUBYEAR = {y} AND ORIG-LOAD-DATE BEF {d2s(LOAD_START)}")
        after = count(f"{BASE} AND PUBYEAR = {y} AND ORIG-LOAD-DATE AFT {d2s(LOAD_END - dt.timedelta(days=1))}")
        d = LOAD_START
        while d < LOAD_END:
            nxt = (d.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
            split_window(y, d, nxt, wins)
            d = nxt
        covered = sum(w["n"] for w in wins)
        strata[str(y)] = {"total": total, "covered": covered, "tail_before": before,
                          "tail_after": after, "windows": wins}
        print(f"Strata {y}: total {total:,} | tercakup jendela {covered:,} "
              f"({covered / total:.1%}) | {len(wins)} jendela | di luar rentang {before + after}")
    STRATA_F.write_text(json.dumps(strata, indent=1), encoding="utf-8")
    return strata


# ---------- cleaning ----------

STRUCT_LABELS = [
    "Purpose", "Design/methodology/approach", "Design/Methodology/Approach", "Methodology",
    "Findings", "Originality/value", "Originality/Value", "Research limitations/implications",
    "Practical implications", "Social implications", "Background", "Objective", "Objectives",
    "Methods", "Method", "Results", "Conclusions", "Conclusion", "Context", "Aims", "Aim",
    "Problem", "Motivation", "Significance", "Introduction", "Abstract",
]
STRUCT_RE = re.compile(r"(?:(?<=^)|(?<=[.!?]\s))(?:" + "|".join(re.escape(l) for l in STRUCT_LABELS)
                       + r")\s*:\s*")
COPY_RE = re.compile(r"\s*(?:©|\(c\)\s*\d{4}|Copyright\s*(?:©|\d{4})).*$", re.I | re.S)
OA_LINE_RE = re.compile(r"\s*This is an open access article.*$", re.I | re.S)


def basic_clean(text):
    t = re.sub(r"<[^>]+>", " ", text or "")
    t = " ".join(t.split())
    t = COPY_RE.sub("", t)
    t = OA_LINE_RE.sub("", t)
    t = STRUCT_RE.sub("", t)
    return t.strip()


def reject_reason(t):
    if not t:
        return "abstrak kosong"
    n = len(t.split())
    if n < MIN_KATA:
        return f"terlalu pendek ({n} kata)"
    if n > MAX_KATA:
        return f"terlalu panjang ({n} kata)"
    letters = [c for c in t if c.isalpha()]
    if letters and sum(c.isascii() for c in letters) / len(letters) < 0.95:
        return "bukan teks Inggris / banyak karakter non-latin"
    if "�" in t:
        return "karakter rusak"
    return ""


def dehyphenate(texts):
    """Sambung kata yang terpotong tanda hubung (technol-ogy) memakai kosakata seluruh korpus."""
    vocab = Counter(w.lower() for t in texts for w in re.findall(r"[A-Za-z]+", re.sub(r"\w+-\w+", " ", t)))
    pat = re.compile(r"\b([A-Za-z]+)-([a-z]+)\b")

    def fix(m):
        a, b = m.group(1), m.group(2)
        joined = (a + b).lower()
        if vocab[joined] and (not vocab[a.lower()] or not vocab[b.lower()]):
            return a + b
        return m.group(0)

    return [pat.sub(fix, t) for t in texts]


# ---------- harvesting ----------

def norm_jurnal(nama):
    """Nama jurnal di Search API dan Abstract API bisa beda tanda baca
    ("Electronics Switzerland" vs "Electronics (Switzerland)"), jadi dibandingkan tanpa tanda baca."""
    return re.sub(r"[^a-z0-9]", "", (nama or "").lower())


def load_raw():
    recs = []
    if RAW_F.exists():
        with open(RAW_F, encoding="utf-8") as f:
            recs = [json.loads(l) for l in f if l.strip()]
    return recs


def fetch_one(year, wins, rng):
    w = rng.choices(wins, weights=[x["n"] for x in wins])[0]
    pos = rng.randrange(w["n"])
    q = window_query(year, dt.date.fromisoformat(w["a"]), dt.date.fromisoformat(w["b"]))
    r = get(SEARCH, {"query": q, "start": pos, "count": 1,
                     "field": "eid,dc:title,prism:publicationName,prism:coverDate,prism:doi,prism:issn"})
    if r.status_code != 200:
        return None
    entries = [e for e in r.json()["search-results"].get("entry", []) if "eid" in e]
    if not entries:
        return None
    e = entries[0]
    return {"tahun": year, "window": f"{w['a']}..{w['b']}", "pos": pos, "eid": e["eid"],
            "jurnal": e.get("prism:publicationName", ""), "judul": e.get("dc:title", ""),
            "doi": e.get("prism:doi", ""), "tanggal": e.get("prism:coverDate", ""),
            "issn": e.get("prism:issn", "")}


def harvest(per_tahun, seed):
    DATA.mkdir(parents=True, exist_ok=True)
    strata = build_strata()
    recs = load_raw()
    # Record yang gagal karena HTTP (mis. 401 saat akses VPN putus) dibuang dari jsonl
    # supaya artikelnya bisa diundi lagi.
    gagal_http = [r for r in recs if r["alasan_tolak"].startswith("HTTP")]
    if gagal_http:
        recs = [r for r in recs if not r["alasan_tolak"].startswith("HTTP")]
        with open(RAW_F, "w", encoding="utf-8") as f:
            for r in recs:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"{len(gagal_http)} record gagal HTTP dibuang dari jsonl, akan diundi ulang.")
    seen = {r["eid"] for r in recs}
    beruntun_401 = 0
    seen_titles = {r["judul"].lower().strip() for r in recs if r.get("judul")}
    per_jurnal = Counter(norm_jurnal(r["jurnal"]) for r in recs if not r["alasan_tolak"])
    ok_year = Counter(r["tahun"] for r in recs if not r["alasan_tolak"])
    rng = random.Random(seed + len(recs))
    t0 = time.time()

    with open(RAW_F, "a", encoding="utf-8") as out:
        for y in YEARS:
            wins = strata[str(y)]["windows"]
            draws_skipped = 0
            while ok_year[y] < per_tahun:
                hit = fetch_one(y, wins, rng)
                if not hit or hit["eid"] in seen:
                    draws_skipped += 1
                    continue
                if per_jurnal[norm_jurnal(hit["jurnal"])] >= MAX_PER_JURNAL:
                    draws_skipped += 1
                    continue
                a = get(ABSTRACT.format(hit["eid"]), {"view": "META_ABS"})
                core = {}
                if a.status_code == 200:
                    core = a.json().get("abstracts-retrieval-response", {}).get("coredata", {}) or {}
                beruntun_401 = beruntun_401 + 1 if a.status_code == 401 else 0
                if beruntun_401 >= 15:
                    sys.exit("Berhenti: 15 abstrak beruntun HTTP 401, kemungkinan akses institusi/VPN putus. "
                             "Sambungkan ulang VPN kampus lalu jalankan ulang skripnya (data aman).")
                raw = core.get("dc:description") or ""
                bersih = basic_clean(raw)
                alasan = reject_reason(bersih) if a.status_code == 200 else f"HTTP {a.status_code}"
                judul = core.get("dc:title") or hit["judul"]
                if not alasan and judul.lower().strip() in seen_titles:
                    alasan = "duplikat judul"
                doi = core.get("prism:doi") or hit["doi"]
                rec = {
                    **hit,
                    "judul": judul,
                    "doi": doi,
                    "jurnal": core.get("prism:publicationName") or hit["jurnal"],
                    "issn": core.get("prism:issn") or hit["issn"],
                    "tanggal": core.get("prism:coverDate") or hit["tanggal"],
                    "open_access": core.get("openaccess", ""),
                    "abstrak_en_mentah": raw,
                    "abstrak_en": bersih,
                    "jumlah_kata": len(bersih.split()),
                    "alasan_tolak": alasan,
                    "url": f"https://doi.org/{doi}" if doi else "",
                    "diambil": dt.datetime.now().isoformat(timespec="seconds"),
                }
                out.write(json.dumps(rec, ensure_ascii=False) + "\n")
                out.flush()
                seen.add(rec["eid"])
                if not alasan:
                    seen_titles.add(judul.lower().strip())
                    per_jurnal[norm_jurnal(rec["jurnal"])] += 1
                    ok_year[y] += 1
                done = sum(min(ok_year[x], per_tahun) for x in YEARS)
                if done % 25 == 0 and not alasan or per_tahun <= 10:
                    el = time.time() - t0
                    print(f"[{y}] lolos {ok_year[y]}/{per_tahun} | total {done}/{per_tahun * len(YEARS)} | "
                          f"{el / 60:.1f} mnt | kuota search {QUOTA.get('search')} abstract {QUOTA.get('abstract')}",
                          flush=True)
            print(f"Tahun {y} selesai: {ok_year[y]} lolos, {draws_skipped} undian diulang (duplikat/jurnal penuh).",
                  flush=True)


def export():
    recs = load_raw()
    if not recs:
        print("Belum ada data.")
        return
    cols = ["eid", "doi", "judul", "jurnal", "issn", "tahun", "tanggal", "open_access",
            "jumlah_kata", "alasan_tolak", "abstrak_en_mentah", "abstrak_en", "url", "window", "pos"]
    with open(DATA / "scopus_abstrak_en.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(recs)
    ok = [r for r in recs if not r["alasan_tolak"]]
    # label terstruktur dibuang ulang di sini supaya aturan baru (mis. "Abstract:") ikut berlaku
    fixed = dehyphenate([STRUCT_RE.sub("", r["abstrak_en"]).strip() for r in ok])
    n_fix = sum(a != b for a, b in zip(fixed, (r["abstrak_en"] for r in ok)))
    cols_b = ["id", "eid", "doi", "judul", "jurnal", "issn", "tahun", "tanggal", "open_access",
              "jumlah_kata", "abstrak_en", "url"]
    with open(DATA / "scopus_abstrak_en_bersih.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols_b, extrasaction="ignore")
        w.writeheader()
        for i, (r, t) in enumerate(sorted(zip(ok, fixed), key=lambda x: (x[0]["tahun"], x[0]["eid"])), 1):
            w.writerow({**r, "id": f"SCO_{i:04d}", "abstrak_en": t, "jumlah_kata": len(t.split())})
    print(f"Export: {len(recs)} mentah, {len(ok)} bersih, {n_fix} abstrak disambung tanda hubungnya.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-tahun", type=int, default=650)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--hanya-export", action="store_true")
    args = ap.parse_args()
    SESSION.headers.update({"X-ELS-APIKey": load_key(), "Accept": "application/json"})
    if not args.hanya_export:
        harvest(args.per_tahun, args.seed)
    export()


if __name__ == "__main__":
    main()
