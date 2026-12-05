"""Olah hasil panen OAI jurnal SINTA 2 menjadi kandidat data tes.

Masukan : data/sinta/raw_<kode>.jsonl  (dari harvest_sinta.py)
Keluaran:
  data/sinta/pool_dwibahasa.csv     semua artikel 2022-2025 yang punya abstrak Indonesia + Inggris, dengan tanda QC otomatis
  data/sinta/kandidat_tes_120.csv   sampel 120 (100 utama + 20 cadangan) dari yang lolos QC otomatis
  data/sinta/ringkasan_pool.md      hitungan per jurnal per tahun

Verifikasi manual (apakah isi Inggris dan Indonesia benar-benar sepadan) dilakukan SETELAH ini.
"""
import html, json, re, sys
from pathlib import Path
import pandas as pd

UAS = Path(__file__).resolve().parents[2]


SINTA = UAS / "data" / "sinta"
TAHUN = ("2022", "2023", "2024", "2025")
KUOTA = {"jtiik": 60, "jnteti": 40, "resti": 20}  # total 120 = 100 utama + 20 cadangan
N_UTAMA = 100
SEED = 42

ID_W = set("yang dan di dengan untuk dari dalam ini pada adalah dapat sebagai penelitian menggunakan tersebut "
           "hasil sistem metode data serta oleh akan telah bahwa nilai sehingga".split())
EN_W = set("the and of to in is for with this that are by on as using from results method system data "
           "which was were be an these based".split())


def bahasa(t):
    w = re.findall(r"[a-z]+", t.lower())
    i, e = sum(x in ID_W for x in w), sum(x in EN_W for x in w)
    if i + e < 5:
        return "?"
    return "id" if i > 2 * e else "en" if e > 2 * i else "campur"


def bersih(t):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = t.replace("\xa0", " ").replace("​", "").replace("﻿", "")
    t = re.sub(r"^\s*(Abstrak|ABSTRAK|Abstract|ABSTRACT|Intisari|INTISARI)\s*[:.\-–—]?\s*", "", t)
    # buang kata kunci di ekor
    t = re.split(r"\s*(?:Kata\s*[Kk]unci|KATA\s*KUNCI|Keywords?|KEYWORDS?|Index Terms)\s*[:\-–—]", t)[0]
    return re.sub(r"\s+", " ", t).strip()


# penanda awal abstrak Inggris di dalam satu field campur (JTIIK: "...Abstract<teks Inggris>")
PISAH = re.compile(r"(?:\s|^)(?:Abstract|ABSTRACT)\s*[:.\-–—]?\s*(?=[A-Z])")


def pisah_campur(t):
    """Field berisi Indonesia lalu 'Abstract' lalu Inggris -> (id, en)."""
    t2 = t.replace("\xa0", " ")
    m = list(PISAH.finditer(t2))
    if not m:
        # JTIIK kadang menempel: "...RASA. AbstractChatbots have ..."
        m = list(re.finditer(r"(?:Abstract|ABSTRACT)(?=[A-Z][a-z])", t2))
    if not m:
        return None
    k = m[-1]
    a, b = t2[:k.start()], t2[k.end():]
    return (a, b) if len(a) > 200 and len(b) > 200 else None


def ambil_abstrak(desc):
    """Kembalikan (abstrak_id, abstrak_en, cara) atau (None, None, alasan)."""
    teks = [d["teks"] for d in desc if len(d["teks"]) > 150]
    if not teks:
        return None, None, "tanpa abstrak"
    # 1) field campur (satu teks berisi dua bahasa)
    for t in teks:
        p = pisah_campur(t)
        if p:
            a, b = bersih(p[0]), bersih(p[1])
            if bahasa(a) == "id" and bahasa(b) == "en":
                return a, b, "campur"
    # 2) field terpisah
    uniq = list(dict.fromkeys(bersih(t) for t in teks))
    ids = [t for t in uniq if bahasa(t) == "id"]
    ens = [t for t in uniq if bahasa(t) == "en"]
    if ids and ens:
        return ids[0], ens[0], "terpisah"
    return None, None, "satu bahasa"


def tahun_terbit(rec):
    for d in rec["date"]:
        m = re.match(r"(20\d\d)", d["teks"])
        if m:
            return m[1]
    return None


def url_dan_doi(rec):
    url = doi = ""
    for x in rec["identifier"]:
        t = x["teks"]
        if t.startswith("http") and "/article/view/" in t and not url:
            url = t
        m = re.search(r"10\.\d{4,9}/\S+", t)
        if m and not doi:
            doi = m[0].rstrip(".")
    return url, doi


def qc(a_id, a_en):
    tanda = []
    wi, we = len(a_id.split()), len(a_en.split())
    if not (80 <= we <= 400):
        tanda.append(f"panjang EN {we} kata")
    if not (60 <= wi <= 450):
        tanda.append(f"panjang ID {wi} kata")
    r = len(a_id) / max(1, len(a_en))
    if r < 0.8 or r > 1.6:
        tanda.append(f"rasio ID/EN {r:.2f}")
    # bandingkan digitnya saja: penulis Indonesia sering memakai titik desimal ("0.180") di abstrak Indonesia
    def digit(t):
        return [re.sub(r"\D", "", x) for x in re.findall(r"\d+(?:[.,]\d+)*", t)]
    a_en_, a_id_ = digit(a_en), digit(a_id)
    sisa = list(a_id_)
    hilang = []
    for x in a_en_:
        if x in sisa:
            sisa.remove(x)
        else:
            hilang.append(x)
    if len(hilang) > 1:
        tanda.append(f"angka EN tak ada di ID {hilang[:5]}")
    if "�" in a_id + a_en:
        tanda.append("karakter rusak")
    if re.search(r"\b(dan|ialah|sebesar|adalah)\s*[.,]", a_id):
        tanda.append("kemungkinan rumus hilang")
    s_en = len(re.findall(r"[.!?](?:\s|$)", a_en))
    s_id = len(re.findall(r"[.!?](?:\s|$)", a_id))
    if abs(s_en - s_id) >= 3:
        tanda.append(f"jumlah kalimat EN{s_en}/ID{s_id}")
    return tanda, wi, we, r


def norm_judul(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def main():
    latih = pd.read_csv(UAS / "data" / "terjemahan" / "dataset_final_paralel.csv")
    scopus = pd.read_csv(UAS / "data" / "scopus" / "scopus_abstrak_en_bersih.csv")
    kol_judul = next((c for c in scopus.columns if c.lower() in ("judul", "title", "dc:title")), None)
    judul_scopus = set(norm_judul(t) for t in scopus[kol_judul].dropna()) if kol_judul else set()
    awal_latih = set(re.sub(r"\s+", " ", t[:120]).lower() for t in latih.abstrak_en)

    baris, alasan = [], {}
    for f in sorted(SINTA.glob("raw_*.jsonl")):
        for line in f.open(encoding="utf-8"):
            rec = json.loads(line)
            if rec.get("status") == "deleted":
                continue
            th = tahun_terbit(rec)
            if th not in TAHUN:
                continue
            a_id, a_en, cara = ambil_abstrak(rec["description"])
            key = (rec["kode"], th)
            alasan.setdefault(key, {}).setdefault(cara, 0)
            alasan[key][cara] += 1
            if a_id is None:
                continue
            judul = next((t["teks"] for t in rec["title"] if t["lang"] in ("en", "en_US", "en-US")), None) \
                or (rec["title"][0]["teks"] if rec["title"] else "")
            judul_id = next((t["teks"] for t in rec["title"] if (t["lang"] or "").startswith("id")), "")
            url, doi = url_dan_doi(rec)
            tanda, wi, we, r = qc(a_id, a_en)
            if norm_judul(judul) in judul_scopus or norm_judul(judul_id) in judul_scopus \
                    or re.sub(r"\s+", " ", a_en[:120]).lower() in awal_latih:
                tanda.append("tumpang tindih data latih")
            baris.append(dict(oai_id=rec["oai_id"], kode=rec["kode"], jurnal=rec["jurnal"], sinta=rec["sinta"],
                              tahun=th, judul_en=judul, judul_id=judul_id, url=url, doi=doi, cara_ambil=cara,
                              kata_en=we, kata_id=wi, rasio=round(r, 2), tanda_qc="; ".join(tanda),
                              lolos_otomatis=not tanda, abstrak_en=a_en, abstrak_id=a_id))
    pool = pd.DataFrame(baris).drop_duplicates(subset=["abstrak_en"]).drop_duplicates(subset=["abstrak_id"])
    pool = pool.sort_values(["kode", "tahun", "oai_id"]).reset_index(drop=True)
    pool.insert(0, "id", [f"SINTA_{i + 1:04d}" for i in range(len(pool))])
    pool.to_csv(SINTA / "pool_dwibahasa.csv", index=False, encoding="utf-8")

    # sampel 120, seimbang per tahun di dalam tiap jurnal
    lolos = pool[pool.lolos_otomatis]
    ambil = []
    for kode, n in KUOTA.items():
        sub = lolos[lolos.kode == kode]
        if len(sub) <= n:
            ambil.append(sub); continue
        thn = sorted(sub.tahun.unique())
        per = {t: 0 for t in thn}
        # bagi kuota rata per tahun, sisa dialihkan ke tahun yang masih punya stok
        stok = sub.groupby("tahun").size().to_dict()
        while sum(per.values()) < n:
            for t in thn:
                if per[t] < stok[t] and sum(per.values()) < n:
                    per[t] += 1
        ambil.append(pd.concat([sub[sub.tahun == t].sample(k, random_state=SEED) for t, k in per.items() if k]))
    sampel = pd.concat(ambil).sample(frac=1, random_state=SEED).reset_index(drop=True)
    sampel.insert(1, "peran", ["utama" if i < N_UTAMA else "cadangan" for i in range(len(sampel))])
    sampel.to_csv(SINTA / "kandidat_tes_120.csv", index=False, encoding="utf-8")

    # ringkasan
    L = ["# Ringkasan pool abstrak dwibahasa SINTA 2 (2022–2025)", "",
         "| Jurnal | Tahun | Record artikel | Dwibahasa | Lolos QC otomatis |", "|---|---|---|---|---|"]
    for (kode, th), al in sorted(alasan.items()):
        n_rec = sum(al.values())
        p = pool[(pool.kode == kode) & (pool.tahun == th)]
        L.append(f"| {kode} | {th} | {n_rec} | {len(p)} | {int(p.lolos_otomatis.sum())} |")
    L += ["", f"Total pool: {len(pool)}, lolos QC otomatis: {int(pool.lolos_otomatis.sum())}.",
          f"Sampel kandidat: {len(sampel)} ({(sampel.peran == 'utama').sum()} utama, "
          f"{(sampel.peran == 'cadangan').sum()} cadangan); per jurnal: {sampel.kode.value_counts().to_dict()}; "
          f"per tahun: {dict(sorted(sampel.tahun.value_counts().to_dict().items()))}.", "",
          "Tanda QC yang paling sering (di pool):", ""]
    from collections import Counter
    c = Counter(re.sub(r"\s*[\[\d].*$", "", x).strip() for t in pool.tanda_qc if t for x in t.split("; "))
    L += [f"- {k}: {v}" for k, v in c.most_common()]
    (SINTA / "ringkasan_pool.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
