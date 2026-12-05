"""Susun paper ke DOCX di atas template dosen, lalu (opsional) PDF lewat Word."""
import re, sys, copy, glob, os
import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import content as C
from cite import render
from references import REFS

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "output")
TEMPLATE = glob.glob(os.path.join(HERE, "..", "template", "*.docx"))[0]  # template dosen
os.makedirs(OUT, exist_ok=True)

# nomor otomatis menurut urutan blok
num, cnt = {}, {"G": 0, "T": 0}
for b in C.SECTIONS:
    if b[0] == "fig": cnt["G"] += 1; num[b[1]] = str(cnt["G"])
    if b[0] == "tab": cnt["T"] += 1; num[b[1]] = str(cnt["T"])
    if b[0] == "pseudo": num["ALG1"] = "1"
# rujukan "[[G2]]" -> "Gambar 2"
def R(t):
    t = render(t, {k: ("Algoritma 1" if k == "ALG1" else ("Gambar " if k[0] == "G" else "Tabel ") + v) for k, v in num.items()})
    return t

doc = docx.Document(TEMPLATE)
body = doc.element.body
for el in list(body):
    if el.tag != qn("w:sectPr"):
        body.remove(el)


def runs(p, text, size=None, bold=None, italic=None, font=None):
    for part in re.split(r"(\*[^*]+\*|`[^`]+`)", text):
        if not part: continue
        it, code = part.startswith("*"), part.startswith("`")
        r = p.add_run(part.strip("*`") if (it or code) else part)
        if size: r.font.size = Pt(size)
        r.bold = bold
        r.italic = (not italic) if it and italic else (True if it else italic)
        if code or font:
            r.font.name = "Consolas" if code else font
    return p


def para(text="", style=None, align=None, size=None, bold=None, italic=None, after=6, before=0, keep=False, indent=None):
    p = doc.add_paragraph(style=style)
    if text: runs(p, R(text), size, bold, italic)
    if align is not None: p.alignment = align
    pf = p.paragraph_format
    pf.space_after, pf.space_before = Pt(after), Pt(before)
    if keep: pf.keep_with_next = True
    if indent is not None: pf.left_indent = Inches(indent)
    return p


def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexcol); tcPr.append(sh)


# ---------------- judul, penulis, abstrak
para(C.JUDUL, align=AL.CENTER, size=16, bold=True, after=10)
para(", ".join(C.PENULIS), align=AL.CENTER, size=11, after=2)
para(C.AFILIASI, align=AL.CENTER, size=10, italic=True, after=12)
para("Abstrak", size=14, bold=True, after=4, keep=True)
for lab, t in C.ABSTRAK:
    p = doc.add_paragraph(style="JISEBI Abstract text")
    p.alignment = AL.JUSTIFY
    r = p.add_run(lab + ": "); r.bold = True
    runs(p, R(t))
    p.paragraph_format.space_after = Pt(4)
p = doc.add_paragraph(style="JISEBI Abstract keywords")
r = p.add_run("Kata kunci: "); r.bold = True; r.italic = True
r = p.add_run(", ".join(C.KATA_KUNCI)); r.italic = True
p.paragraph_format.space_after = Pt(12)

# ---------------- badan
h1n = h2n = h3n = 0
for b in C.SECTIONS:
    k = b[0]
    if k == "h1":
        h1n += 1; h2n = h3n = 0
        para(f"{h1n}. {b[1]}", size=14, bold=True, before=10, after=4, keep=True)
    elif k == "h2":
        h2n += 1; h3n = 0
        para(f"{h1n}.{h2n} {b[1]}", size=12, bold=True, before=6, after=3, keep=True)
    elif k == "h3":
        h3n += 1
        para(f"{h1n}.{h2n}.{h3n} {b[1]}", size=11, bold=True, italic=True, before=4, after=2, keep=True)
    elif k == "p":
        para(b[1], align=AL.JUSTIFY)
    elif k == "fig":
        p = doc.add_paragraph(); p.alignment = AL.CENTER
        p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
        p.add_run().add_picture(os.path.join(HERE, "figures", b[2]), width=Inches(6.0))
        para(f"Gambar {num[b[1]]}. {b[3]}", align=AL.CENTER, size=10, after=10)
    elif k == "tab":
        para(f"Tabel {num[b[1]]}. {b[2]}", align=AL.CENTER, size=10, after=3, keep=True, before=4)
        hdr, rows = b[3], b[4]
        t = doc.add_table(rows=1 + len(rows), cols=len(hdr)); t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for j, h in enumerate(hdr):
            c = t.rows[0].cells[j]; c.text = ""; shade(c, "E7E6E6")
            runs(c.paragraphs[0], R(h), 9, bold=True); c.paragraphs[0].alignment = AL.CENTER
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                c = t.rows[i + 1].cells[j]; c.text = ""
                runs(c.paragraphs[0], R(v), 9)
                c.paragraphs[0].alignment = AL.LEFT if (j < 3 and not v.replace(",", "").replace(".", "").isdigit()) else AL.CENTER
        for row in t.rows:
            trPr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); trPr.append(cs)
            for c in row.cells:
                c.paragraphs[0].paragraph_format.space_after = Pt(0)
        if b[5]: para(b[5], size=9, italic=True, after=8, before=2)
        else: para("", after=4)
    elif k == "pseudo":
        para(f"Algoritma {num['ALG1']}. {b[1].split('. ',1)[1]}", align=AL.CENTER, size=10, after=3, keep=True, before=4)
        t = doc.add_table(rows=1, cols=1); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]; c.text = ""
        for i, ln in enumerate(b[2]):
            p = c.paragraphs[0] if i == 0 else c.add_paragraph()
            ind = len(ln) - len(ln.lstrip())
            r = p.add_run(f"{i+1:>2}  " + ln.lstrip()); r.font.size = Pt(9); r.font.name = "Consolas"
            p.paragraph_format.left_indent = Inches(0.25 * (ind // 4)); p.paragraph_format.space_after = Pt(0)
        para("", after=6)

# ---------------- daftar pustaka
para("Daftar Pustaka", size=14, bold=True, before=10, after=4, keep=True)
for r in REFS:
    p = para(r["apa"], size=10, after=4)
    p.paragraph_format.left_indent = Inches(0.5); p.paragraph_format.first_line_indent = Inches(-0.5)

out = os.path.join(OUT, "paper.docx")
doc.save(out); print("DOCX:", out)
if "--pdf" in sys.argv:
    from docx2pdf import convert
    convert(out, os.path.join(OUT, "paper.pdf")); print("PDF ok")
