"""Cek isi paper: sitasi, rujukan silang, jumlah kata, dan angka terhadap data."""
import re, sys
from pathlib import Path
import pandas as pd
import content as C
from cite import BY, RE_CITE, RE_REF, render, cited_keys

sys.stdout.reconfigure(encoding="utf-8")
UAS = Path(__file__).resolve().parents[2]


def teks_blok():
    """Semua string yang akan tampil di paper."""
    out = []
    for a, t in C.ABSTRAK:
        out.append(t)
    for b in C.SECTIONS:
        k = b[0]
        if k in ("h1", "h2", "h3", "p"):
            out.append(b[1])
        elif k == "fig":
            out.append(b[3])
        elif k == "tab":
            out.append(b[2])
            out += [c for r in b[4] for c in r]
            if b[5]:
                out.append(b[5])
        elif k == "pseudo":
            out.append(b[1]); out += b[2]
    return out


def main():
    ok = True
    all_t = teks_blok()
    # 1. kunci sitasi
    used = []
    for t in all_t:
        for k in cited_keys(t):
            if k not in BY:
                print("KUNCI TIDAK ADA:", k); ok = False
            used.append(k)
    belum = sorted(set(BY) - set(used))
    print(f"referensi dikutip: {len(set(used))}/{len(BY)}")
    if belum:
        print("BELUM DIKUTIP:", belum)
    # 2. rujukan silang
    defs = {}
    for b in C.SECTIONS:
        if b[0] in ("fig", "tab"):
            defs[b[1]] = b[0]
        if b[0] == "pseudo":
            defs["ALG1"] = "pseudo"
    refs = set()
    for t in all_t:
        refs |= set(RE_REF.findall(t))
    for r in sorted(refs - set(defs)):
        print("RUJUKAN TANPA OBJEK:", r); ok = False
    for d in sorted(set(defs) - refs):
        print("OBJEK TIDAK DIRUJUK:", d)
    # urutan muncul pertama (rujukan di teks harus mendahului/di dekat objek)
    order = []
    for b in C.SECTIONS:
        if b[0] == "p":
            for r in RE_REF.findall(b[1]):
                if r not in order: order.append(r)
        if b[0] in ("fig", "tab") and b[1] not in order:
            order.append(b[1])
    print("urutan:", order)
    # 3. render uji
    for t in all_t:
        try:
            render(t, {k: "0" for k in defs})
        except Exception as e:
            print("GAGAL RENDER:", e, t[:60]); ok = False
    # 4. kata
    body = sum(len(re.sub(r"\{[^}]*\}|\[\[[^\]]*\]\]", "X", b[1]).split()) for b in C.SECTIONS if b[0] == "p")
    abs_n = sum(len(t.split()) for _, t in C.ABSTRAK)
    print(f"kata abstrak: {abs_n}; kata badan (paragraf): {body}")
    # 5. angka terhadap data
    rk = pd.read_csv(UAS / "hasil" / "rekap_skor.csv").set_index("model")
    for m, r in rk.iterrows():
        print(f"{m}: tes BLEU {r.tes_BLEU_sebelum}->{r.tes_BLEU} (+{r.tes_BLEU-r.tes_BLEU_sebelum:.2f}) chrF {r.tes_chrF_sebelum}->{r.tes_chrF} (+{r.tes_chrF-r.tes_chrF_sebelum:.2f}) jam {r.menit_total/60:.1f}")
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
