"""Pengurai penanda sitasi dan rujukan silang untuk content.py."""
import re
from references import REFS

BY = {r["key"]: r for r in REFS}
RE_CITE = re.compile(r"\{(n:)?([a-z0-9]+(?:; ?[a-z0-9]+)*)\}")
RE_REF = re.compile(r"\[\[([A-Z]+\d+)\]\]")


def _lbl(r, narrative):
    if r.get("cite"):  # label pembeda untuk penulis pertama dan tahun yang sama (APA 7)
        return r["cite"]
    s = r["surnames"]
    n = r["n_authors"]
    if n == 1:
        a = s[0]
    elif n == 2:
        a = f"{s[0]} dan {s[1]}" if narrative else f"{s[0]} & {s[1]}"
    else:
        a = f"{s[0]} et al."
    return a


def render_cite(m):
    narrative = bool(m.group(1))
    keys = [k.strip() for k in m.group(2).split(";")]
    for k in keys:
        if k not in BY:
            raise KeyError(k)
    if narrative:
        assert len(keys) == 1, m.group(0)
        r = BY[keys[0]]
        return f"{_lbl(r, True)} ({r['year']})"
    parts = []
    for k in sorted(keys, key=lambda k: (BY[k]["first_author"].lower(), BY[k]["year"])):
        r = BY[k]
        parts.append(f"{_lbl(r, False)}, {r['year']}")
    return "(" + "; ".join(parts) + ")"


def render(text, refnum=None):
    """Kembalikan teks dengan sitasi dan rujukan silang sudah diganti."""
    text = RE_CITE.sub(render_cite, text)
    if refnum is not None:
        text = RE_REF.sub(lambda m: refnum[m.group(1)], text)
    return text


def cited_keys(text):
    ks = []
    for m in RE_CITE.finditer(text):
        ks += [k.strip() for k in m.group(2).split(";")]
    return ks
