"""Evaluasi lima model pada 200 abstrak tes SINTA (hasil notebook uji2 di hasil/<model>/uji200/).

Menghitung BLEU dan chrF tingkat korpus (sacreBLEU, pengaturan bawaan) serta ROUGE-1/2/L (rata-rata F1 per abstrak
x 100, rouge-score tanpa stemmer) sebelum dan sesudah tuning, lalu bootstrap berpasangan antarmodel sesudah tuning
(2.000 sampel ulang, seed 42, interval persentil 95%) untuk BLEU korpus, chrF rata-rata per abstrak, dan ROUGE-L.

Keluaran: hasil/rekap_uji200.csv dan hasil/bootstrap_uji200.csv
Jalankan dari root proyek:  python scripts/5_evaluasi/evaluasi_uji200.py
"""
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from rouge_score import rouge_scorer
from sacrebleu.metrics import BLEU, CHRF

ROOT = Path(__file__).resolve().parents[2]
MODEL = {"Gemma 4 E4B": "gemma4_e4b", "Sahabat-AI 8B": "sahabatai_8b", "Qwen3.5-4B": "qwen35_4b",
         "Cendol-7B": "cendol_7b", "mT5-XL": "mt5_xl"}
N_BOOT, SEED = 2000, 42

scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=False)
bleu = BLEU()
data = {n: pd.read_csv(ROOT / "hasil" / f / "uji200" / "prediksi_test.csv") for n, f in MODEL.items()}
acuan_df = next(iter(data.values()))
ids, ref = acuan_df.id.tolist(), acuan_df.abstrak_id.tolist()

rekap, rl, stat_bleu, chrf_abs = [], {}, {}, {}
for n, d in data.items():
    assert d.id.tolist() == ids and d.abstrak_id.tolist() == ref and d.pred_tuning.notna().all()
    o = {"model": n}
    for kol, tahap in (("pred_baseline", "sebelum"), ("pred_tuning", "sesudah")):
        hip = d[kol].fillna("").tolist()
        r = np.array([[v.fmeasure * 100 for v in scorer.score(a, h).values()] for a, h in zip(ref, hip)])
        o[f"BLEU_{tahap}"] = round(bleu.corpus_score(hip, [ref]).score, 2)
        o[f"chrF_{tahap}"] = round(CHRF().corpus_score(hip, [ref]).score, 2)
        for j, nama in enumerate(("R1", "R2", "RL")):
            o[f"{nama}_{tahap}"] = round(r[:, j].mean(), 2)
        if tahap == "sesudah":
            rl[n] = r[:, 2]
            stat_bleu[n] = np.array(bleu._extract_corpus_statistics(hip, [ref]))
            chrf_abs[n] = d.chrF_tune.values
    o["chrF_abstrak_membaik"] = int((d.chrF_tune > d.chrF_base).sum())
    rekap.append(o)

rekap = pd.DataFrame(rekap).sort_values("BLEU_sesudah", ascending=False)
rekap.to_csv(ROOT / "hasil" / "rekap_uji200.csv", index=False)
print(rekap.to_string(index=False))

idx = np.random.default_rng(SEED).integers(0, len(ids), (N_BOOT, len(ids)))
skor_bleu = lambda s: bleu._compute_score_from_stats(list(s.sum(0))).score  # noqa: E731
out = []
for a, b in itertools.combinations(rekap.model, 2):
    selisih = {"BLEU": np.array([skor_bleu(stat_bleu[a][i]) - skor_bleu(stat_bleu[b][i]) for i in idx]),
               "chrF": (chrf_abs[a] - chrf_abs[b])[idx].mean(1),
               "RL": (rl[a] - rl[b])[idx].mean(1)}
    o = {"model_A": a, "model_B": b}
    for nama, v in selisih.items():
        lo, hi = np.percentile(v, [2.5, 97.5])
        o.update({f"selisih_{nama}": round(v.mean(), 2), f"{nama}_CI_bawah": round(lo, 2),
                  f"{nama}_CI_atas": round(hi, 2), f"{nama}_signifikan": "ya" if lo > 0 or hi < 0 else "tidak"})
    o["A_menang_chrF"] = int((chrf_abs[a] > chrf_abs[b]).sum())
    out.append(o)
boot = pd.DataFrame(out)
boot.to_csv(ROOT / "hasil" / "bootstrap_uji200.csv", index=False)
print(boot.to_string(index=False))
