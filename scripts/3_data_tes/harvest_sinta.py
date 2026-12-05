"""Panen metadata artikel jurnal SINTA 2 lewat OAI-PMH (untuk data tes).

Jurnal: JTIIK (UB), JNTETI (UGM), RESTI (IAII), semuanya SINTA 2 (dicek di sinta.kemdiktisaintek.go.id
pada 22 November 2026). Menyimpan setiap record mentah ke data/sinta/raw_<kode>.jsonl.

Pemakaian:
    python scripts/harvest_sinta.py            # semua jurnal
    python scripts/harvest_sinta.py jnteti     # satu jurnal

Bisa dilanjutkan: halaman terakhir yang berhasil (resumptionToken) disimpan di data/sinta/state_<kode>.json.
Kalau token sudah kedaluwarsa, hapus file state dan raw jurnal itu, lalu jalankan ulang.
"""
import json, sys, time
from pathlib import Path
import requests
import xml.etree.ElementTree as ET

UAS = Path(__file__).resolve().parents[2]
OUT = UAS / "data" / "sinta"
OUT.mkdir(parents=True, exist_ok=True)

JURNAL = {
    "jtiik": dict(nama="Jurnal Teknologi Informasi dan Ilmu Komputer (JTIIK)", sinta="S2",
                  oai="https://jtiik.ub.ac.id/index.php/jtiik/oai"),
    "jnteti": dict(nama="Jurnal Nasional Teknik Elektro dan Teknologi Informasi (JNTETI)", sinta="S2",
                   oai="https://jurnal.ugm.ac.id/v3/JNTETI/oai"),
    "resti": dict(nama="Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi)", sinta="S2",
                  oai="https://jurnal.iaii.or.id/index.php/RESTI/oai"),
}
NS = {"oai": "http://www.openarchives.org/OAI/2.0/", "dc": "http://purl.org/dc/elements/1.1/"}
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
H = {"User-Agent": "Mozilla/5.0 (academic test-set harvester; UAS NLP)"}
JEDA = 1.5  # detik antarhalaman, supaya tidak membebani server jurnal


def ambil(url, params, coba=6):
    for i in range(coba):
        try:
            r = requests.get(url, params=params, headers=H, timeout=120)
            if r.status_code == 200:
                return ET.fromstring(r.content)
            print(f"   HTTP {r.status_code}, coba lagi", flush=True)
        except (requests.RequestException, ET.ParseError) as e:
            print(f"   {type(e).__name__}, coba lagi ({i + 1}/{coba})", flush=True)
        time.sleep(10 * (i + 1))
    raise RuntimeError("gagal setelah beberapa kali coba")


def rekam(rec):
    h = rec.find("oai:header", NS)
    md = rec.find(".//{http://www.openarchives.org/OAI/2.0/oai_dc/}dc")
    if md is None:
        return None
    def semua(tag):
        return [{"teks": (x.text or "").strip(), "lang": x.get(XML_LANG)} for x in md.findall(f"dc:{tag}", NS)
                if (x.text or "").strip()]
    return {
        "oai_id": h.findtext("oai:identifier", namespaces=NS),
        "datestamp": h.findtext("oai:datestamp", namespaces=NS),
        "set": [s.text for s in h.findall("oai:setSpec", NS)],
        "status": h.get("status"),
        **{k: semua(k) for k in ["title", "creator", "subject", "description", "date", "type",
                                 "identifier", "source", "language", "relation", "rights", "publisher"]},
    }


def panen(kode):
    j = JURNAL[kode]
    raw, state = OUT / f"raw_{kode}.jsonl", OUT / f"state_{kode}.json"
    st = json.loads(state.read_text()) if state.exists() else {"token": None, "halaman": 0, "record": 0, "selesai": False}
    if st["selesai"]:
        print(f"{kode}: sudah selesai ({st['record']} record)"); return
    params = ({"verb": "ListRecords", "resumptionToken": st["token"]} if st["token"]
              else {"verb": "ListRecords", "metadataPrefix": "oai_dc"})
    with raw.open("a", encoding="utf-8") as f:
        while True:
            root = ambil(j["oai"], params)
            err = root.find("oai:error", NS)
            if err is not None:
                raise RuntimeError(f"OAI error {err.get('code')}: {err.text}")
            n = 0
            for rec in root.findall(".//oai:record", NS):
                d = rekam(rec)
                if d:
                    d.update(jurnal=j["nama"], kode=kode, sinta=j["sinta"])
                    f.write(json.dumps(d, ensure_ascii=False) + "\n"); n += 1
            f.flush()
            tok = root.find(".//oai:resumptionToken", NS)
            st["halaman"] += 1; st["record"] += n
            st["token"] = (tok.text or "").strip() if tok is not None else ""
            total = tok.get("completeListSize") if tok is not None else "?"
            print(f"{kode}: halaman {st['halaman']}, +{n} record (total {st['record']} dari {total})", flush=True)
            if not st["token"]:
                st["selesai"] = True
            state.write_text(json.dumps(st))
            if st["selesai"]:
                break
            params = {"verb": "ListRecords", "resumptionToken": st["token"]}
            time.sleep(JEDA)
    print(f"{kode}: SELESAI, {st['record']} record -> {raw}", flush=True)


if __name__ == "__main__":
    for kode in (sys.argv[1:] or list(JURNAL)):
        panen(kode)
