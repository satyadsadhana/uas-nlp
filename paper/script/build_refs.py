"""Bangun references.py dari metadata terverifikasi (Crossref untuk DOI, DataCite untuk arXiv).
Judul ditulis manual dalam sentence case (aturan APA 7) lalu dicocokkan dengan judul dari API;
jika beda (setelah normalisasi huruf), skrip melaporkannya sehingga tidak ada judul yang dikarang."""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
H = {"User-Agent": "refcheck (academic reference verification)"}


def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=40).read().decode("utf-8")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>", "", s).lower())


# (key, kelompok, judul sentence case, sumber, venue)
# sumber = ("doi", doi) | ("arxiv", id) | ("manual", None)
R = [
 # A. LLM untuk MT
 ("zhu2024", "A", "Multilingual machine translation with large language models: Empirical results and analysis", ("doi", "10.18653/v1/2024.findings-naacl.176"), "proc:Findings of the Association for Computational Linguistics: NAACL 2024"),
 ("hendy2023", "A", "How good are GPT models at machine translation? A comprehensive evaluation", ("arxiv", "2302.09210"), "arxiv"),
 ("xu2024alma", "A", "A paradigm shift in machine translation: Boosting translation performance of large language models", ("arxiv", "2309.11674"), "conf:The Twelfth International Conference on Learning Representations (ICLR 2024)"),
 ("alves2024tower", "A", "Tower: An open multilingual large language model for translation-related tasks", ("arxiv", "2402.17733"), "conf:First Conference on Language Modeling (COLM 2024)"),
 ("kocmi2024findings", "A", "Findings of the WMT24 general machine translation shared task: The LLM era is here but MT is not solved yet", ("doi", "10.18653/v1/2024.wmt-1.1"), "proc:Proceedings of the Ninth Conference on Machine Translation"),
 ("xu2024cpo", "A", "Contrastive preference optimization: Pushing the boundaries of LLM performance in machine translation", ("arxiv", "2401.08417"), "conf:Proceedings of the 41st International Conference on Machine Learning (ICML 2024)"),
 ("guerreiro2023hall", "A", "Hallucinations in large multilingual translation models", ("doi", "10.1162/tacl_a_00615"), "jour"),
 # B. Distilasi dan data sintetis
 ("kim2016", "B", "Sequence-level knowledge distillation", ("doi", "10.18653/v1/D16-1139"), "proc:Proceedings of the 2016 Conference on Empirical Methods in Natural Language Processing"),
 ("hsieh2023", "B", "Distilling step-by-step! Outperforming larger language models with less training data and smaller model sizes", ("doi", "10.18653/v1/2023.findings-acl.507"), "proc:Findings of the Association for Computational Linguistics: ACL 2023"),
 ("wang2023selfinstruct", "B", "Self-Instruct: Aligning language models with self-generated instructions", ("doi", "10.18653/v1/2023.acl-long.754"), "proc:Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)"),
 ("zhou2023lima", "B", "LIMA: Less is more for alignment", ("arxiv", "2305.11206"), "conf:Advances in Neural Information Processing Systems 36 (NeurIPS 2023)"),
 ("xu2024kd", "B", "A survey on knowledge distillation of large language models", ("arxiv", "2402.13116"), "arxiv"),
 # C. Fine-tuning hemat parameter
 ("hu2022lora", "C", "LoRA: Low-rank adaptation of large language models", ("arxiv", "2106.09685"), "conf:International Conference on Learning Representations (ICLR 2022)"),
 ("dettmers2023qlora", "C", "QLoRA: Efficient finetuning of quantized LLMs", ("arxiv", "2305.14314"), "conf:Advances in Neural Information Processing Systems 36 (NeurIPS 2023)"),
 ("aghajanyan2021", "C", "Intrinsic dimensionality explains the effectiveness of language model fine-tuning", ("doi", "10.18653/v1/2021.acl-long.568"), "proc:Proceedings of the 59th Annual Meeting of the Association for Computational Linguistics and the 11th International Joint Conference on Natural Language Processing (Volume 1: Long Papers)"),
 ("biderman2024", "C", "LoRA learns less and forgets less", ("arxiv", "2405.09673"), "arxiv"),
 ("han2024peft", "C", "Parameter-efficient fine-tuning for large models: A comprehensive survey", ("arxiv", "2403.14608"), "arxiv"),
 # D. MT dan LLM Indonesia / Asia Tenggara
 ("cahyawijaya2021", "D", "IndoNLG: Benchmark and resources for evaluating Indonesian natural language generation", ("doi", "10.18653/v1/2021.emnlp-main.699"), "proc:Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing"),
 ("cahyawijaya2024", "D", "Cendol: Open instruction-tuned generative large language models for Indonesian languages", ("doi", "10.18653/v1/2024.acl-long.796"), "proc:Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)"),
 ("winata2023", "D", "NusaX: Multilingual parallel sentiment dataset for 10 Indonesian local languages", ("doi", "10.18653/v1/2023.eacl-main.57"), "proc:Proceedings of the 17th Conference of the European Chapter of the Association for Computational Linguistics"),
 ("cahyawijaya2023crowd", "D", "NusaCrowd: Open source initiative for Indonesian NLP resources", ("doi", "10.18653/v1/2023.findings-acl.868"), "proc:Findings of the Association for Computational Linguistics: ACL 2023"),
 ("lovenia2024", "D", "SEACrowd: A multilingual multimodal data hub and benchmark suite for Southeast Asian languages", ("doi", "10.18653/v1/2024.emnlp-main.296"), "proc:Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing"),
 ("ng2025sealion", "D", "SEA-LION: Southeast Asian languages in one network", ("arxiv", "2504.05747"), "arxiv"),
 # E. Teks ilmiah / domain khusus
 ("zheng2024", "E", "Fine-tuning large language models for domain-specific machine translation", ("arxiv", "2402.15061"), "arxiv"),
 ("kleidermacher2025", "E", "Science across languages: Assessing LLM multilingual translation of scientific papers", ("arxiv", "2502.17882"), "arxiv"),
 ("wu2024doc", "E", "Adapting large language models for document-level machine translation", ("arxiv", "2401.06468"), "arxiv"),
 ("saunders2022", "E", "Domain adaptation and multi-domain adaptation for neural machine translation: A survey", ("doi", "10.1613/jair.1.13566"), "jour"),
 # F. Metrik dan uji statistik
 ("papineni2002", "F", "Bleu: A method for automatic evaluation of machine translation", ("doi", "10.3115/1073083.1073135"), "proc:Proceedings of the 40th Annual Meeting of the Association for Computational Linguistics"),
 ("post2018", "F", "A call for clarity in reporting BLEU scores", ("doi", "10.18653/v1/W18-6319"), "proc:Proceedings of the Third Conference on Machine Translation: Research Papers"),
 ("popovic2017", "F", "chrF++: Words helping character n-grams", ("doi", "10.18653/v1/W17-4770"), "proc:Proceedings of the Second Conference on Machine Translation"),
 ("koehn2004", "F", "Statistical significance tests for machine translation evaluation", ("manual", None), "proc:Proceedings of the 2004 Conference on Empirical Methods in Natural Language Processing"),
 ("rei2022comet", "F", "COMET-22: Unbabel-IST 2022 submission for the metrics shared task", ("doi", "10.18653/v1/2022.wmt-1.52"), "proc:Proceedings of the Seventh Conference on Machine Translation (WMT)"),
 ("guerreiro2024xcomet", "F", "xCOMET: Transparent machine translation evaluation through fine-grained error detection", ("doi", "10.1162/tacl_a_00683"), "jour"),
 ("freitag2023", "F", "Results of WMT23 metrics shared task: Metrics might be guilty but references are not innocent", ("doi", "10.18653/v1/2023.wmt-1.51"), "proc:Proceedings of the Eighth Conference on Machine Translation"),
 ("freitag2022", "F", "Results of WMT22 metrics shared task: Stop using BLEU – neural metrics are better and more robust", ("doi", "10.18653/v1/2022.wmt-1.2"), "proc:Proceedings of the Seventh Conference on Machine Translation (WMT)"),
 ("kocmi2021", "F", "To ship or not to ship: An extensive evaluation of automatic metrics for machine translation", ("manual", None), "proc:Proceedings of the Sixth Conference on Machine Translation"),
 ("kocmi2023", "F", "Large language models are state-of-the-art evaluators of translation quality", ("manual", None), "proc:Proceedings of the 24th Annual Conference of the European Association for Machine Translation"),
 # G. Model yang dipakai
 ("xue2021mt5", "G", "mT5: A massively multilingual pre-trained text-to-text transformer", ("doi", "10.18653/v1/2021.naacl-main.41"), "proc:Proceedings of the 2021 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies"),
 ("yang2025qwen3", "G", "Qwen3 technical report", ("arxiv", "2505.09388"), "arxiv"),
 ("gemma2025", "G", "Gemma 3 technical report", ("arxiv", "2503.19786"), "arxiv"),
 ("grattafiori2024llama3", "G", "The Llama 3 herd of models", ("arxiv", "2407.21783"), "arxiv"),
]

# Tanpa DOI; datanya dari ACL Anthology (sudah dicek di refs_raw/bib_*.bib)
MANUAL = {
 "koehn2004": dict(authors=[("Koehn", "Philipp")], year=2004, pages="388–395", url="https://aclanthology.org/W04-3250/", publisher="Association for Computational Linguistics"),
 "kocmi2021": dict(authors=[("Kocmi", "Tom"), ("Federmann", "Christian"), ("Grundkiewicz", "Roman"), ("Junczys-Dowmunt", "Marcin"), ("Matsushita", "Hitokazu"), ("Menezes", "Arul")], year=2021, pages="478–494", url="https://aclanthology.org/2021.wmt-1.57/", publisher="Association for Computational Linguistics"),
 "kocmi2023": dict(authors=[("Kocmi", "Tom"), ("Federmann", "Christian")], year=2023, pages="193–203", url="https://aclanthology.org/2023.eamt-1.19/", publisher="European Association for Machine Translation"),
}


YEAR = {"papineni2002": 2002, "hu2022lora": 2022, "xu2024alma": 2024}  # tahun publikasi venue (API memberi tahun pracetak/proceedings online)


# koreksi manual atas keluaran API (sudah dicek ke sumber aslinya)
AUTH = {"gemma2025": [("Gemma Team", "")],  # penulis kelompok
        "rei2022comet": [("Rei", "Ricardo"), ("de Souza", "José G. C."), ("Alves", "Duarte"), ("Zerva", "Chrysoula"), ("Farinha", "Ana C."), ("Glushkova", "Taisiya"), ("Lavie", "Alon"), ("Coheur", "Luisa"), ("Martins", "André F. T.")]}
PAGES = {"papineni2002": "311–318"}


def initials(given):
    out = []
    for part in re.split(r"\s+", given.strip()):
        if not part:
            continue
        out.append("-".join(s[0].upper() + "." for s in part.split("-") if s))
    return " ".join(out)


def fmt_authors(a):
    n = [f"{f}, {initials(g)}" if g else f for f, g in a]
    if len(n) == 1:
        return n[0] if a[0][1] else n[0] + "."
    if len(n) <= 20:
        return ", ".join(n[:-1]) + ", & " + n[-1]
    return ", ".join(n[:19]) + ", . . . " + n[-1]


def fix_pages(p):
    return p.replace("-", "–") if p else p


def fetch(src):
    kind, val = src
    if kind == "doi":
        m = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(val)))["message"]
        au = [(x.get("family", x.get("name", "")), x.get("given", "")) for x in m["author"]]
        d = m.get("issued", {}).get("date-parts", [[None]])[0][0]
        return dict(title=m["title"][0], authors=au, year=d, pages=fix_pages(m.get("page")), vol=m.get("volume"),
                    container=(m.get("container-title") or [""])[0], publisher=m.get("publisher"), doi=val)
    a = json.loads(get("https://api.datacite.org/dois/10.48550/arxiv." + val))["data"]["attributes"]
    au = []
    for c in a["creators"]:
        if c.get("familyName"):
            au.append((c["familyName"], c.get("givenName", "")))
        else:
            au.append((c["name"], ""))
    return dict(title=a["titles"][0]["title"], authors=au, year=int(a["publicationYear"]),
                doi="10.48550/arXiv." + val, arxiv=val)


out, bad = [], []
for key, grp, title, src, venue in R:
    if src[0] == "manual":
        meta = dict(title=title, doi=None, **MANUAL[key])
    else:
        meta = fetch(src)
        time.sleep(0.4)
        if norm(meta["title"]) != norm(title):
            bad.append((key, meta["title"], title))
    yr = YEAR.get(key, meta["year"])
    if key in AUTH:
        meta["authors"] = AUTH[key]
    if key in PAGES:
        meta["pages"] = PAGES[key]
    au = fmt_authors(meta["authors"])
    link = f"https://doi.org/{meta['doi']}" if meta.get("doi") else meta.get("url")
    if venue == "arxiv":
        s = f"{au} ({yr}). *{title}* (arXiv:{meta['arxiv']}). arXiv. {link}"
    elif venue.startswith("conf:"):
        s = f"{au} ({yr}). {title}. In *{venue[5:]}*. {link}"
    elif venue.startswith("proc:"):
        pg = f" (pp. {meta['pages']})" if meta.get("pages") else ""
        s = f"{au} ({yr}). {title}. In *{venue[5:]}*{pg}. {meta.get('publisher') or ''}. {link}"
    else:
        vol = f", *{meta['vol']}*" if meta.get("vol") else ""
        pg = f", {meta['pages']}" if meta.get("pages") else ""
        s = f"{au} ({yr}). {title}. *{meta['container']}*{vol}{pg}. {link}"
    out.append(dict(key=key, group=grp, year=yr, first_author=meta["authors"][0][0],
                    n_authors=len(meta["authors"]), surnames=[x[0] for x in meta["authors"][:2]], apa=s, link=link))
    print("ok", key, yr, meta["authors"][0][0], len(meta["authors"]))
if bad:
    print("\nJUDUL TIDAK COCOK:")
    for b in bad:
        print(" ", b)
out.sort(key=lambda r: (r["first_author"].lower(), r["year"]))
Path(__file__).with_name("references.py").write_text(
    '"""Daftar pustaka terverifikasi (dihasilkan build_refs.py). Format APA 7; *teks* = italik."""\n'
    "REFS = " + json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(out), "referensi ditulis")
