"""Buat figur G1-G10 untuk paper dari data hasil. Keluaran: figures/G*.png (300 dpi).

Jalankan: python -I figures.py   (dari folder script)
Semua label berbahasa Indonesia, desimal memakai koma, satu palet untuk kelima model.
Setelah menggambar, tiap figur dicek tumpang tindih teks (cek_label)."""
import itertools
import json
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.ticker import FuncFormatter, MaxNLocator

sys.stdout.reconfigure(encoding="utf-8")
UAS = Path(__file__).resolve().parents[2]
OUT = Path(__file__).with_name("figures")
OUT.mkdir(exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "DejaVu Serif"],
    "font.size": 9, "axes.titlesize": 10, "axes.labelsize": 9,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "#e3e3e3", "grid.linewidth": 0.6, "axes.axisbelow": True,
    "figure.dpi": 100, "savefig.dpi": 300, "savefig.bbox": "tight", "savefig.pad_inches": 0.05,
    "axes.unicode_minus": False,
})

# ---- palet (Okabe-Ito, aman untuk buta warna) ----
MODELS = ["Gemma 4 E4B", "Sahabat-AI 8B", "Qwen3.5-4B", "Cendol-7B", "mT5-XL"]
COL = {"Gemma 4 E4B": "#0072B2", "Sahabat-AI 8B": "#E69F00", "Qwen3.5-4B": "#009E73",
       "Cendol-7B": "#D55E00", "mT5-XL": "#CC79A7"}
GRAY, DARK = "#b8b8b8", "#333333"
C_EN, C_ID = "#0072B2", "#D55E00"
LBL = {"Gemma 4 E4B": "Gemma\n4 E4B", "Sahabat-AI 8B": "Sahabat-AI\n8B", "Qwen3.5-4B": "Qwen3.5-\n4B", "Cendol-7B": "Cendol-\n7B", "mT5-XL": "mT5-\nXL"}
W = 6.5  # lebar teks halaman (inci): 21,59 cm - 2 x 2,54 cm


def koma(x, _=None, d=0):
    return f"{x:.{d}f}".replace(".", ",")


def fmt_koma(d=0):
    return FuncFormatter(lambda v, p: koma(v, d=d))


def ribu(x, _=None):
    return f"{int(round(x)):,}".replace(",", ".")


def panel(ax, huruf):
    ax.text(-0.02, 1.04, f"({huruf})", transform=ax.transAxes, fontweight="bold", fontsize=10, va="bottom", ha="right")


def cek_label(fig, nama):
    """Laporkan pasangan teks yang bertumpuk (kotak pembatas beririsan > 4 px)."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    items = []
    skip = set()  # label tick di luar batas sumbu tidak digambar
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            lo, hi = sorted(axis.get_view_interval())
            for tk in axis.get_major_ticks():
                if not (lo - 1e-9 <= tk.get_loc() <= hi + 1e-9):
                    skip.update([id(tk.label1), id(tk.label2)])
    for t in fig.findobj(matplotlib.text.Text):
        if id(t) in skip:
            continue
        if t.get_visible() and t.get_text().strip() and t.get_window_extent(r).width > 0:
            items.append((t.get_text().replace("\n", " ")[:28], t.get_window_extent(r)))
    bad = []
    for (a, ba), (b, bb) in itertools.combinations(items, 2):
        w = min(ba.x1, bb.x1) - max(ba.x0, bb.x0)
        h = min(ba.y1, bb.y1) - max(ba.y0, bb.y0)
        if w > 4 and h > 4:
            bad.append((a, b))
    print(f"  [cek] {nama}: {len(items)} teks, {'tidak ada tumpang tindih' if not bad else str(len(bad)) + ' bertumpuk: ' + str(bad[:6])}")
    return bad


def simpan(fig, nama):
    bad = cek_label(fig, nama)
    fig.savefig(OUT / f"{nama}.png")
    plt.close(fig)
    return bad


# ---- data ----
# skor validasi dan waktu dari run training; skor tes dari uji 200 abstrak (hasil/<model>/uji200)
rekap = pd.read_csv(UAS / "hasil/rekap_skor.csv").set_index("model").loc[MODELS]
_u = pd.read_csv(UAS / "hasil/rekap_uji200.csv").set_index("model").loc[MODELS]
for _m in ("BLEU", "chrF"):
    rekap[f"tes_{_m}"], rekap[f"tes_{_m}_sebelum"] = _u[f"{_m}_sesudah"], _u[f"{_m}_sebelum"]
boot = pd.read_csv(UAS / "hasil/bootstrap_uji200.csv")
train = pd.read_csv(UAS / "data/dataset_final/train.csv")
val = pd.read_csv(UAS / "data/dataset_final/val.csv")
test = pd.read_csv(UAS / "data/sinta/test.csv")
# EDA hanya untuk abstrak tes yang sudah punya prediksi model, supaya gambar selalu sejalan dengan skor
_dinilai = set(pd.read_csv(UAS / "hasil/gemma4_e4b/uji200/prediksi_test.csv").id)
test = test[(test.peran == "utama") & test.id.isin(_dinilai)].copy()
assert len(test) == len(_dinilai) and len(train) == 1800 and len(val) == 200
LOGS = {
    "Gemma 4 E4B": UAS / "hasil/gemma4_e4b/log_training.csv",
    "Sahabat-AI 8B": UAS / "hasil/sahabatai_8b/log_training.csv",
    "Qwen3.5-4B": UAS / "hasil/qwen35_4b/log_training.csv",
    "Cendol-7B": UAS / "hasil/cendol_7b/log_training.csv",
    "mT5-XL": UAS / "hasil/mt5_xl/log_training.csv",
}
JURNAL_PENDEK = {"Jurnal Nasional Teknik Elektro dan Teknologi Informasi (JNTETI)": "JNTETI",
                 "Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi)": "RESTI",
                 "Jurnal Teknologi Informasi dan Ilmu Komputer (JTIIK)": "JTIIK"}
test["jurnal_s"] = test.jurnal.map(JURNAL_PENDEK)
nw = lambda s: s.fillna("").astype(str).str.split().str.len()


# ================= G1 flowchart =================
def g1():
    fig, ax = plt.subplots(figsize=(W, 4.1))
    ax.set_xlim(0, 100); ax.set_ylim(0, 62); ax.axis("off"); ax.grid(False)

    def box(x, y, w, h, txt, fc="#eef4fa", ec="#0072B2", bold=False, fs=8):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.25,rounding_size=1.2", fc=fc, ec=ec, lw=1.1))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", color=DARK, linespacing=1.25)

    def arrow(p, q, rad=0.0):
        ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=9, lw=1.0, color="#555555", connectionstyle=f"arc3,rad={rad}", shrinkA=0, shrinkB=0))

    # baris 1: data latih
    y1, h = 44, 13
    box(1, y1, 17.6, h, "Korpus Scopus CS\n2022–2025\n583.939 artikel", fs=7.5)
    box(21.1, y1, 17.6, h, "Sampel bertingkat\n2.600 abstrak\n(→ 2.000 lolos QC)", fs=7.5)
    box(41.2, y1, 17.6, h, "Terjemahan guru\n(Claude)\n+ pemeriksaan QC", fs=7.5)
    box(61.3, y1, 17.6, h, "Validasi ahli\nbahasa Inggris", fs=7.5)
    box(81.4, y1, 17.6, h, "Pembagian data\n1.800 latih\n200 validasi", fs=7.5)
    for a, b in [(18.6, 21.1), (38.7, 41.2), (58.8, 61.3), (78.9, 81.4)]:
        arrow((a + 0.4, y1 + h / 2), (b - 0.4, y1 + h / 2))
    # baris 2: model
    y2 = 25
    box(1, y2, 46, 13, "Lima model open-weight\nGemma 4 E4B · Sahabat-AI 8B · Qwen3.5-4B\nCendol-7B · mT5-XL", fc="#fdf3e1", ec="#E69F00")
    box(53, y2, 46, 13, "Fine-tuning QLoRA (NF4, 2 epoch)\nprompt seragam, GPU T4 di Kaggle\npilih checkpoint dari eval loss", fc="#fdf3e1", ec="#E69F00")
    arrow((89, y1 - 0.4), (89, y2 + 13 + 0.4))
    arrow((47 + 0.4, y2 + 6.5), (53 - 0.4, y2 + 6.5))
    # baris 3: evaluasi
    y3 = 4
    box(71, y3, 28, 13, "Data tes: 100 abstrak\nSINTA 2 (tulisan penulis)\n780 → 125 → 100", fc="#e8f5ef", ec="#009E73")
    box(36, y3, 28, 13, "Evaluasi sebelum dan\nsesudah tuning\nBLEU dan chrF (sacreBLEU)", fc="#e8f5ef", ec="#009E73")
    box(1, y3, 28, 13, "Bootstrap berpasangan\n2.000 resampel\nuji signifikansi antarmodel", fc="#e8f5ef", ec="#009E73")
    arrow((89, y2 - 0.4), (89, y3 + 13 + 0.4))
    arrow((71 - 0.4, y3 + 6.5), (64 + 0.4, y3 + 6.5))
    arrow((36 - 0.4, y3 + 6.5), (29 + 0.4, y3 + 6.5))
    # label tahap
    for y, t in [(y1 + h + 1.4, "Tahap data"), (y2 + 13 + 1.4, "Tahap pelatihan"), (y3 + 13 + 1.4, "Tahap evaluasi")]:
        ax.text(0.5, y, t, fontsize=7.5, color="#666666", style="italic", va="bottom")
    return simpan(fig, "G1_alur_penelitian")


# ================= G2 corong data tes =================
def g2():
    tahap = ["Abstrak dwibahasa\nSINTA 2 (3 jurnal)", "Lolos QC otomatis", "Diperiksa satu per satu", "Dinilai layak", "Dipakai sebagai data tes"]
    n = [780, 712, 258, 223, 200]
    ket = ["", "", "35 dinilai tidak layak", "171 layak + 52 layak dengan catatan", "23 abstrak menjadi cadangan"]
    fig, ax = plt.subplots(figsize=(W, 2.9))
    y = np.arange(len(n))[::-1]
    cols = ["#9bc3de", "#6aa7cf", "#3a86bd", "#1f6ea5", "#0a4f7d"]
    for yi, ni, c in zip(y, n, cols):
        ax.barh(yi, ni, left=-ni / 2, height=0.7, color=c)
    for yi, ni, t, k in zip(y, n, tahap, ket):
        ax.text(-420, yi, t, ha="right", va="center", fontsize=8.5)
        ax.text(0, yi, ribu(ni), ha="center", va="center", color="white", fontweight="bold", fontsize=9)
        if k:
            ax.text(ni / 2 + 12, yi, k, ha="left", va="center", fontsize=7.5, color="#444444")
    ax.set_xlim(-860, 780 + 330)
    ax.set_xlim(-700, 780)
    ax.set_ylim(-0.6, len(n) - 0.4)
    ax.axis("off")
    ax.set_title("Penyaringan data tes SINTA 2", loc="center", x=0.5, fontsize=10)
    return simpan(fig, "G2_corong_data_tes")


# ================= G3 distribusi panjang =================
def g3():
    sets = [("Latih (n = 1.800)", train), ("Validasi (n = 200)", val), ("Tes SINTA (n = 200)", test)]
    fig, axs = plt.subplots(1, 3, figsize=(W, 2.5), sharey=False)
    hi = int(max(nw(d.abstrak_en).max() for _, d in sets) // 50 * 50 + 50)
    bins = np.linspace(0, min(hi, 500), 26)
    for ax, (nm, d), h in zip(axs, sets, "abc"):
        en, idn = nw(d.abstrak_en), nw(d.abstrak_id)
        ax.hist(en.clip(upper=bins[-1]), bins=bins, color=C_EN, alpha=0.55, label="Inggris")
        ax.hist(idn.clip(upper=bins[-1]), bins=bins, color=C_ID, alpha=0.55, label="Indonesia")
        ax.axvline(en.mean(), color=C_EN, lw=1.2, ls="--"); ax.axvline(idn.mean(), color=C_ID, lw=1.2, ls="--")
        ax.set_title(nm, fontsize=9); ax.set_xlabel("Jumlah kata"); ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: ribu(v)))
        ax.text(0.97, 0.95, f"rata-rata\nEN {koma(en.mean())}\nID {koma(idn.mean())}", transform=ax.transAxes, ha="right", va="top", fontsize=7.5)
        panel(ax, h)
        print(f"  G3 {nm}: EN rata {en.mean():.1f} (maks {en.max()}), ID rata {idn.mean():.1f} (maks {idn.max()})")
    axs[0].set_ylabel("Jumlah abstrak")
    axs[0].legend(loc="upper center", bbox_to_anchor=(0.5, -0.32), ncol=2, frameon=False) if False else None
    h, l = axs[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.08))
    fig.tight_layout(w_pad=1.2)
    return simpan(fig, "G3_panjang_abstrak")


# ================= G4 per tahun dan jurnal =================
def g4():
    fig, (a, b) = plt.subplots(1, 2, figsize=(W, 2.6), gridspec_kw={"width_ratios": [1, 1.15]})
    tv = pd.concat([train.assign(s="Latih"), val.assign(s="Validasi")])
    tab = tv.groupby(["tahun", "s"]).size().unstack(fill_value=0)
    a.bar(tab.index.astype(str), tab["Latih"], color="#0072B2", label="Latih", width=0.6)
    a.bar(tab.index.astype(str), tab["Validasi"], bottom=tab["Latih"], color="#56B4E9", label="Validasi", width=0.6)
    for i, (t, r) in enumerate(tab.iterrows()):
        a.text(i, r.sum() + 6, f"{r.sum()}", ha="center", fontsize=8)
    a.set_ylim(0, 640); a.set_xlabel("Tahun terbit"); a.set_ylabel("Jumlah abstrak")
    a.set_title("Korpus Scopus (2.000)", fontsize=9); a.legend(frameon=False, loc="upper center", ncol=2, fontsize=7.5)
    panel(a, "a")
    tab2 = test.groupby(["tahun", "jurnal_s"]).size().unstack(fill_value=0)[["JTIIK", "JNTETI", "RESTI"]]
    cj = {"JTIIK": "#009E73", "JNTETI": "#E69F00", "RESTI": "#CC79A7"}
    bot = np.zeros(len(tab2))
    for j in tab2.columns:
        b.bar(tab2.index.astype(str), tab2[j], bottom=bot, color=cj[j], label=j, width=0.6)
        bot += tab2[j].values
    for i, v in enumerate(bot):
        b.text(i, v + 0.6, f"{int(v)}", ha="center", fontsize=8)
    b.set_ylim(0, 66); b.set_xlabel("Tahun terbit"); b.set_ylabel("Jumlah abstrak")
    b.set_title("Data tes SINTA 2 (200)", fontsize=9); b.legend(frameon=False, loc="upper left", ncol=3, fontsize=7.5, columnspacing=0.8, handlelength=1.2)
    panel(b, "b")
    fig.tight_layout(w_pad=1.5)
    return simpan(fig, "G4_per_tahun_jurnal")


# ================= G5 kurva eval loss =================
def g5():
    fig, ax = plt.subplots(figsize=(W * 0.82, 3.0))
    for m in MODELS:
        d = pd.read_csv(LOGS[m]).dropna(subset=["eval_loss"]).drop_duplicates("step", keep="first")
        d = d[~(d.epoch.diff(-1).abs() < 0.05)]
        ax.plot(d.epoch, d.eval_loss, "-o", ms=3.2, lw=1.4, color=COL[m], label=m)
        print(f"  G5 {m}: eval_loss {d.eval_loss.iloc[0]:.3f} -> {d.eval_loss.iloc[-1]:.3f} ({len(d)} titik)")
    ax.set_xlabel("Epoch"); ax.set_ylabel("Eval loss (validasi)")
    ax.yaxis.set_major_formatter(fmt_koma(2)); ax.xaxis.set_major_formatter(fmt_koma(1))
    ax.set_xlim(0, 2.05)
    ax.legend(frameon=False, ncol=1, loc="upper right")
    ax.text(0.99, 0.36, "nilai loss tiap model dihitung\ndengan tokenizer masing-masing,\njadi tidak sebanding antarmodel", transform=ax.transAxes, fontsize=7, ha="right", va="center", color="#666666", style="italic")
    return simpan(fig, "G5_kurva_eval_loss")


# ================= G5b loss latih dan validasi per langkah (revisi feedback dosen) =================
LANGKAH_PER_EPOCH = 1800 / 16  # 1.800 data latih / batch efektif 16 = 112,5 langkah


def g5b():
    fig, axs = plt.subplots(2, 3, figsize=(W, 4.3))
    axs = axs.ravel()
    for ax, m in zip(axs, MODELS):
        d = pd.read_csv(LOGS[m])
        tr = d.dropna(subset=["loss"]).copy()
        ev = d.dropna(subset=["eval_loss"]).drop_duplicates("step", keep="first")
        ev = ev[ev.step <= 224]
        catatan = ""
        if m == "mT5-XL":  # loss latih tercatat 16x (= gradient accumulation), lihat catatan di bahan revisi
            tr["loss"] = tr.loss / 16; catatan = " (loss latih ÷16)"
        ax.plot(tr.step, tr.loss, "-", lw=1.2, color=COL[m], alpha=0.55, label="Loss latih")
        ax.plot(ev.step, ev.eval_loss, "o-", ms=3.5, lw=1.5, color=COL[m], label="Loss validasi")
        ax.axvline(LANGKAH_PER_EPOCH, color="#888888", ls="--", lw=0.8)
        ax.set_title(m + catatan, fontsize=8.5)
        ax.set_xlim(0, 230); ax.set_xticks([0, 56, 112, 168, 224])
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(nbins=4, steps=[1, 2, 5, 10]))
        ax.yaxis.set_major_formatter(fmt_koma(2))
        lo = min(tr.loss[tr.step >= 30].min(), ev.eval_loss.min())
        hi = max(tr.loss[tr.step >= 30].max(), ev.eval_loss.max())
        ax.set_ylim(lo - (hi - lo) * 0.15, hi + (hi - lo) * 0.25)
        ax.text(LANGKAH_PER_EPOCH / 2, 0.97, "epoch 1", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7, color="#666666")
        ax.text(LANGKAH_PER_EPOCH * 1.5, 0.97, "epoch 2", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7, color="#666666")
    for ax in axs[3:5]:
        ax.set_xlabel("Langkah pelatihan (step)")
    for ax in (axs[0], axs[3]):
        ax.set_ylabel("Loss")
    axs[5].axis("off")
    from matplotlib.lines import Line2D
    axs[5].legend([Line2D([], [], color=DARK, lw=1.2, alpha=0.55), Line2D([], [], color=DARK, marker="o", ms=3.5, lw=1.5),
                   Line2D([], [], color="#888888", ls="--", lw=0.8)],
                  ["Loss latih (tiap 10 langkah)", "Loss validasi (tiap 56 langkah)", "Batas epoch 1 / epoch 2\n(112,5 langkah per epoch)"],
                  loc="center", frameon=False, fontsize=7.5)
    fig.tight_layout(h_pad=1.2, w_pad=0.8)
    return simpan(fig, "G5b_loss_latih_validasi")


# ================= G6 tes sebelum vs sesudah =================
def g6():
    fig, axs = plt.subplots(1, 2, figsize=(W, 2.9))
    x = np.arange(len(MODELS)); w = 0.38
    for ax, met, h, lab in zip(axs, ["BLEU", "chrF"], "ab", ["BLEU (tes)", "chrF (tes)"]):
        sb, sa = rekap[f"tes_{met}_sebelum"], rekap[f"tes_{met}"]
        ax.bar(x - w / 2, sb, w, color=GRAY, label="Sebelum tuning")
        ax.bar(x + w / 2, sa, w, color=[COL[m] for m in MODELS], label="Sesudah tuning")
        for xi, s1, s2 in zip(x, sb, sa):
            ax.text(xi - w / 2, s1 + 1, koma(s1, d=1), ha="center", fontsize=6.5, rotation=90, va="bottom")
            ax.text(xi + w / 2, s2 + 1, koma(s2, d=1), ha="center", fontsize=6.5, rotation=90, va="bottom")
        ax.set_xticks(x); ax.set_xticklabels([LBL[m] for m in MODELS], fontsize=7.5)
        ax.set_ylabel(lab); ax.set_ylim(0, 100); ax.yaxis.set_major_formatter(fmt_koma(0))
        panel(ax, h)
    from matplotlib.patches import Patch
    fig.legend([Patch(fc=GRAY), Patch(fc="#555555")], ["Sebelum fine-tuning", "Sesudah fine-tuning (warna model)"], loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.07))
    fig.tight_layout(w_pad=1.4)
    return simpan(fig, "G6_skor_tes_sebelum_sesudah")


# ================= G7 val vs tes =================
def g7():
    fig, axs = plt.subplots(1, 2, figsize=(W, 2.8))
    x = np.arange(len(MODELS)); w = 0.38
    for ax, met, h in zip(axs, ["BLEU", "chrF"], "ab"):
        v, t = rekap[f"val_{met}"], rekap[f"tes_{met}"]
        ax.bar(x - w / 2, v, w, color="#4a4a4a", label="Validasi (acuan: guru)")
        ax.bar(x + w / 2, t, w, color="#9aa7b4", label="Tes SINTA (acuan: penulis)")
        for xi, a_, b_ in zip(x, v, t):
            ax.text(xi - w / 2, a_ + 1, koma(a_, d=1), ha="center", fontsize=6.5, rotation=90, va="bottom")
            ax.text(xi + w / 2, b_ + 1, koma(b_, d=1), ha="center", fontsize=6.5, rotation=90, va="bottom")
        ax.set_xticks(x); ax.set_xticklabels([LBL[m] for m in MODELS], fontsize=7.5)
        ax.set_ylabel(f"{met} sesudah fine-tuning"); ax.set_ylim(0, 105); ax.yaxis.set_major_formatter(fmt_koma(0))
        panel(ax, h)
    h_, l_ = axs[0].get_legend_handles_labels()
    fig.legend(h_, l_, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.07))
    fig.tight_layout(w_pad=1.4)
    return simpan(fig, "G7_skor_val_vs_tes")


# ================= G8 heatmap bootstrap =================
def g8():
    urut = MODELS
    fig, axs = plt.subplots(1, 2, figsize=(W, 3.1))
    for ax, met, h in zip(axs, ["BLEU", "chrF"], "ab"):
        M = np.full((5, 5), np.nan); S = np.zeros((5, 5), bool)
        for _, r in boot.iterrows():
            i, j = urut.index(r.model_A), urut.index(r.model_B)
            d, s = r[f"selisih_{met}"], r[f"{met}_signifikan"] == "ya"
            M[i, j], S[i, j] = d, s
            M[j, i], S[j, i] = -d, s
        im = ax.imshow(M, cmap="RdBu", vmin=-8, vmax=8)
        for i in range(5):
            for j in range(5):
                if i == j:
                    ax.text(j, i, "–", ha="center", va="center", color="#888888"); continue
                v = M[i, j]
                tx = ("+" if v > 0 else "−" if v < 0 else "") + koma(abs(v), d=2) + ("*" if S[i, j] else "")
                ax.text(j, i, tx, ha="center", va="center", fontsize=7, color="white" if abs(v) > 4.5 else DARK, fontweight="bold" if S[i, j] else "normal")
        lab = [LBL[m] for m in urut]
        ax.set_xticks(range(5)); ax.set_xticklabels(lab, fontsize=6.5); ax.set_yticks(range(5)); ax.set_yticklabels(lab, fontsize=6.5)
        ax.xaxis.tick_top(); ax.grid(False)
        for s in ax.spines.values(): s.set_visible(False)
        ax.set_xlabel(f"Selisih {met} (baris − kolom)", fontsize=8, labelpad=6)
        ax.text(-0.02, 1.2, f"({h})", transform=ax.transAxes, fontweight="bold", fontsize=10, ha="right")
    fig.text(0.5, -0.03, "* selisih signifikan (interval kepercayaan 95% bootstrap tidak memuat nol)", ha="center", fontsize=7.5)
    fig.tight_layout(w_pad=1.0)
    return simpan(fig, "G8_bootstrap_berpasangan")


# ================= G9 skor vs waktu =================
def g9():
    fig, axs = plt.subplots(1, 2, figsize=(W, 2.9), sharex=True)
    off = {  # (dx, dy) titik, per panel
        "BLEU": {"Gemma 4 E4B": (0, 9), "Sahabat-AI 8B": (0, -15), "Qwen3.5-4B": (0, -15), "Cendol-7B": (6, 8), "mT5-XL": (6, -4)},
        "chrF": {"Gemma 4 E4B": (0, 9), "Sahabat-AI 8B": (0, -15), "Qwen3.5-4B": (0, -15), "Cendol-7B": (6, 8), "mT5-XL": (6, -4)},
    }
    for ax, met, h in zip(axs, ["BLEU", "chrF"], "ab"):
        for m in MODELS:
            xv, yv = rekap.loc[m, "menit_total"] / 60, rekap.loc[m, f"tes_{met}"]
            ax.scatter(xv, yv, s=55, color=COL[m], zorder=3, edgecolor="white", lw=0.8)
            dx, dy = off[met][m]
            ax.annotate(m, (xv, yv), xytext=(dx, dy), textcoords="offset points", fontsize=7.5, ha="left" if dx > 3 else "center")
        ax.set_xlabel("Waktu total di Kaggle (jam)"); ax.set_ylabel(f"{met} tes (sesudah fine-tuning)")
        ax.set_xlim(2, 12); ax.xaxis.set_major_formatter(fmt_koma(0)); ax.yaxis.set_major_formatter(fmt_koma(0))
        lo = 43 if met == "BLEU" else 71.5
        ax.set_ylim(lo, rekap[f"tes_{met}"].max() + (2.2 if met == "BLEU" else 1.4))
        panel(ax, h)
    fig.tight_layout(w_pad=1.6)
    return simpan(fig, "G9_skor_vs_waktu")


# ================= G10 contoh kualitatif =================
def g10():
    src = "Although NPC crowding without a method has a faster travel time, NPC crowding with the flocking method provides interactive swarming behavior with a good level of usability."
    ref = "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku berkerumun yang interaktif dengan tingkat usability yang baik."
    out = [
        ("Sahabat-AI 8B", "86,6", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking menghasilkan perilaku bergerombol yang interaktif dengan tingkat kegunaan yang baik."),
        ("Cendol-7B", "85,2", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku kerumunan interaktif dengan tingkat kebergunaan yang baik."),
        ("Qwen3.5-4B", "84,8", "Meskipun kerumunan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kerumunan NPC dengan metode flocking memberikan perilaku swarming yang interaktif dengan tingkat kegunaan yang baik."),
        ("Gemma 4 E4B", "83,3", "Meskipun kepadatan NPC tanpa metode memiliki waktu tempuh yang lebih cepat, kepadatan NPC dengan metode flocking memberikan perilaku kawanan interaktif dengan tingkat kegunaan yang baik."),
        ("mT5-XL", "71,2", "Meskipun NPC crowding tanpa metode memiliki waktu perjalanan yang lebih cepat, NPC crowding dengan metode flocking menyediakan perilaku swarming interaktif dengan tingkat kegunaan yang baik."),
    ]
    fig, ax = plt.subplots(figsize=(W, 4.3))
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off"); ax.grid(False)
    wrap = lambda s, n: "\n".join(textwrap.wrap(s, n))
    y = 98
    rows = [("Sumber (Inggris)", None, src, "#f2f2f2", "#777777"), ("Acuan (penulis)", None, ref, "#f2f2f2", "#777777")] + \
           [(m, c, t, "#ffffff", COL[m]) for m, c, t in out]
    for lab, chrf, txt, bg, colr in rows:
        t = wrap(txt, 76)
        nl = t.count("\n") + 1
        hh = nl * 4.1 + 3.4
        ax.add_patch(FancyBboxPatch((0.3, y - hh), 99.4, hh - 0.7, boxstyle="round,pad=0.1,rounding_size=0.8", fc=bg, ec="#cccccc", lw=0.7))
        ax.add_patch(plt.Rectangle((0.3, y - hh + 0.2), 1.1, hh - 1.1, fc=colr, ec="none"))
        ax.text(3, y - hh / 2 - 0.3, lab, fontsize=7.5, fontweight="bold", va="center", color=DARK)
        if chrf:
            ax.text(3, y - hh / 2 - 3.6, f"chrF {chrf}", fontsize=7, va="center", color="#555555")
        ax.text(22, y - hh / 2 - 0.3, t, fontsize=7.5, va="center", linespacing=1.3)
        y -= hh + 1.0
    ax.text(0.5, y - 1.2, "Kalimat kedua abstrak SINTA_0564 (JTIIK 2024). Nilai chrF dihitung pada seluruh abstrak.", fontsize=7, color="#555555", style="italic", va="top")
    ax.set_ylim(y - 4, 100)
    return simpan(fig, "G10_contoh_kualitatif")


if __name__ == "__main__":
    pilih = set(sys.argv[1:])
    semua = {"G1": g1, "G2": g2, "G3": g3, "G4": g4, "G5": g5, "G5b": g5b, "G6": g6, "G7": g7, "G8": g8, "G9": g9, "G10": g10}
    total = {}
    for k, f in semua.items():
        if pilih and k not in pilih:
            continue
        print(k)
        total[k] = f()
    n = sum(len(v) for v in total.values())
    print("selesai;", n, "pasangan teks bertumpuk")
