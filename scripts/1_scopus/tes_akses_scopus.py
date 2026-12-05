"""Tes akses Scopus API: cari beberapa artikel, lalu cek apakah abstraknya bisa diambil.

API key dibaca dari env var ELSEVIER_API_KEY, atau dari config pybliometrics
(~/.config/pybliometrics.cfg). Key tidak pernah dicetak.

Pakai:
    python tes_akses_scopus.py            # 5 artikel
    python tes_akses_scopus.py 3          # jumlah artikel lain
"""
import configparser
import os
import sys
from pathlib import Path

import requests

N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
QUERY = 'TITLE-ABS-KEY("machine learning") AND SUBJAREA(COMP) AND LANGUAGE(english) AND DOCTYPE(ar) AND PUBYEAR > 2023'


def load_key():
    key = os.environ.get("ELSEVIER_API_KEY")
    if key:
        return key.strip(), "env ELSEVIER_API_KEY"
    cfg = Path.home() / ".config" / "pybliometrics.cfg"
    c = configparser.ConfigParser()
    c.read(cfg)
    key = c.get("Authentication", "APIKey", fallback="").split(",")[0].strip()
    if key:
        return key, str(cfg)
    sys.exit("API key tidak ditemukan.")


def main():
    key, src = load_key()
    headers = {"X-ELS-APIKey": key, "Accept": "application/json"}
    print(f"API key dari: {src}\n")

    r = requests.get(
        "https://api.elsevier.com/content/search/scopus",
        headers=headers,
        params={"query": QUERY, "count": N, "field": "eid,dc:title,prism:publicationName,prism:coverDate,prism:doi"},
        timeout=30,
    )
    print(f"[Search] HTTP {r.status_code} | sisa kuota: {r.headers.get('X-RateLimit-Remaining')} / {r.headers.get('X-RateLimit-Limit')}")
    if r.status_code != 200:
        print(r.text[:500])
        return
    res = r.json()["search-results"]
    print(f"Total hasil query: {res.get('opensearch:totalResults')}\n")
    entries = [e for e in res.get("entry", []) if "eid" in e]

    ok = 0
    for i, e in enumerate(entries, 1):
        a = requests.get(
            f"https://api.elsevier.com/content/abstract/eid/{e['eid']}",
            headers=headers,
            params={"view": "META_ABS"},
            timeout=30,
        )
        abstrak = None
        if a.status_code == 200:
            core = a.json().get("abstracts-retrieval-response", {}).get("coredata", {})
            abstrak = core.get("dc:description")
        ada = bool(abstrak)
        ok += ada
        print(f"{i}. {e.get('dc:title', '')[:90]}")
        print(f"   {e.get('prism:publicationName')} | {e.get('prism:coverDate')} | DOI {e.get('prism:doi')}")
        print(f"   [Abstract] HTTP {a.status_code} | abstrak: {'ADA' if ada else 'KOSONG'}")
        if ada:
            print(f"   {' '.join(abstrak.split())[:200]}...")
        elif a.status_code != 200:
            print(f"   {a.text[:200]}")
        print()

    print(f"Ringkasan: abstrak berhasil diambil {ok} dari {len(entries)} artikel.")


if __name__ == "__main__":
    main()
