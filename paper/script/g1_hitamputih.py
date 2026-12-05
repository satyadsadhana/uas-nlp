"""Gambar 1 (alur penelitian) versi hitam putih, meniru diagram di Google Docs, plus langkah validasi ahli.
Jalankan: python g1_hitamputih.py  ->  figures/G1_alur_penelitian_bw.png
Teks bertanda *...* dicetak miring."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

OUT = Path(__file__).parent / "figures" / "G1_alur_penelitian_bw.png"
W_PX, H_PX, DPI = 966, 585, 300
plt.rcParams["font.family"] = "Times New Roman"
fig = plt.figure(figsize=(W_PX / 100, H_PX / 100), dpi=DPI)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W_PX); ax.set_ylim(H_PX, 0); ax.axis("off")
R = fig.canvas.get_renderer()
PX = W_PX / (fig.get_figwidth() * DPI)  # data unit per display pixel
LW = 1.1


def rich_line(cx, y, s, size, bold=False):
    segs, it = [], False
    for part in s.split("*"):
        if part:
            segs.append((part, it))
        it = not it
    arts = [ax.text(0, y, t, fontsize=size, fontweight="bold" if bold else "normal",
                    style="italic" if i else "normal", va="center", ha="left") for t, i in segs]
    widths = [a.get_window_extent(R).width * PX for a in arts]
    x = cx - sum(widths) / 2
    for a, w in zip(arts, widths):
        a.set_x(x); x += w


def node(x0, x1, y0, y1, title, lines, shape="rect"):
    if shape == "para":
        k = 16
        ax.add_patch(Polygon([(x0 + k, y0), (x1, y0), (x1 - k, y1), (x0, y1)], closed=True, fc="white", ec="black", lw=LW))
    else:
        ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="white", ec="black", lw=LW))
    cx, n = (x0 + x1) / 2, len(lines)
    y = (y0 + y1) / 2 - (14 + 12 * n) / 2 + 7
    rich_line(cx, y, title, 9, bold=True)
    for i, l in enumerate(lines):
        rich_line(cx, y + 15 + 12 * i, l, 7.6)


def panel(y0, y1, label):
    ax.add_patch(Rectangle((4, y0), W_PX - 8, y1 - y0, fc="none", ec="#888888", lw=0.9, ls=(0, (4, 3))))
    ax.text(W_PX - 12, y0 + 12, label, fontsize=8.5, style="italic", ha="right", va="center")


def arrow(pts, label=None, lpos=None):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color="black", lw=LW, solid_capstyle="butt")
    ax.annotate("", xy=pts[-1], xytext=pts[-2],
                arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28", color="black", lw=LW, shrinkA=0, shrinkB=0))
    if label:
        ax.text(*lpos, label, fontsize=7.6, style="italic", ha="center", va="center", backgroundcolor="white")


# panel tahap
panel(6, 160, "Tahap data"); panel(210, 370, "Tahap pelatihan"); panel(420, 579, "Tahap evaluasi")

# tahap data: lima kotak
ya, yb = 45, 128
B = [(18, 182), (208, 368), (394, 572), (598, 758), (784, 948)]
node(*B[0], ya, yb, "Korpus Scopus", ["Bidang *Computer Science*,", "2022–2025", "(583.939 artikel)"], "para")
node(*B[1], ya, yb, "Pengambilan sampel", ["2.600 abstrak, dipilih", "acak per tahun"])
node(*B[2], ya, yb, "Terjemahan oleh LLM guru", ["2.000 abstrak diterjemahkan", "lalu diperiksa mutunya"])
node(*B[3], ya, yb, "Validasi ahli", ["Terjemahan guru divalidasi", "oleh ahli bahasa Inggris"])
node(*B[4], ya, yb, "Pembagian data", ["1.800 latih dan", "200 validasi"])
ym = (ya + yb) / 2
for (a0, a1), (b0, b1) in zip(B, B[1:]):
    arrow([(a1 - (8 if a0 == 18 else 0), ym), (b0, ym)])

# tahap pelatihan
yc, yd = 255, 340
node(60, 440, yc, yd, "Lima model *open-weight*", ["Gemma 4 E4B, Sahabat-AI 8B, Qwen3.5-4B, Cendol-7B, mT5-XL"], "para")
node(520, 945, yc, yd, "*Fine-tuning* QLoRA",
     ["4-bit NF4, 2 *epoch*, *prompt* seragam, GPU T4 di Kaggle; *checkpoint* dipilih dari",
      "*loss* validasi terendah"])
arrow([(866, yb), (866, 185), (240, 185), (240, yc)])
arrow([(432, (yc + yd) / 2), (520, (yc + yd) / 2)])

# tahap evaluasi
ye, yf = 462, 545
node(20, 290, ye, yf, "Data tes independen", ["100 abstrak SINTA 2 (tulisan penulis);", "seleksi 780 → 125 → 100"], "para")
node(350, 690, ye, yf, "Evaluasi BLEU dan chrF",
     ["Skor sebelum dan sesudah *fine-tuning* (sacreBLEU) pada", "data validasi dan data tes"])
node(720, 940, ye, yf, "*Bootstrap* berpasangan", ["2.000 sampel ulang untuk uji", "signifikansi antarmodel"])
arrow([(240, yd), (240, 405), (410, 405), (410, ye)], "model awal", (325, 405))
arrow([(720, yd), (720, 405), (590, 405), (590, ye)], "model hasil fine-tuning", (655, 405))
yg = (ye + yf) / 2
arrow([(282, yg), (350, yg)])
arrow([(690, yg), (720, yg)])

fig.savefig(OUT, dpi=DPI, facecolor="white")
print(OUT)
