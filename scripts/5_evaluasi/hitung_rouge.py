"""Hitung ROUGE-1, ROUGE-2, dan ROUGE-L untuk lima model (sebelum dan sesudah tuning), plus bootstrap berpasangan ROUGE-L.

ROUGE dihitung per abstrak (F1) dengan implementasi resmi Google `rouge-score` 0.1.2, tanpa stemmer karena
Porter stemmer hanya untuk bahasa Inggris. Tokenizer bawaannya mengubah teks ke huruf kecil dan memecah pada karakter
non-alfanumerik. Skor korpus = rata-rata F1 per abstrak × 100. Bootstrap memakai pengaturan yang sama dengan
bandingkan_model.py (2.000 resampel, seed 42, interval 95%).

Keluaran: hasil/rouge_skor.csv, hasil/rouge_bootstrap.csv
Jalankan: PYTHONIOENCODING=utf-8 python scripts/5_evaluasi/hitung_rouge.py
"""
import itertools
from pathlib import Path

import numpy as np
import pandas as pd
from rouge_score import rouge_scorer

UAS = Path(__file__).resolve().parents[2]
MODEL = {"Gemma 4 E4B": "gemma4_e4b", "Sahabat-AI 8B": "sahabatai_8b", "Qwen3.5-4B": "qwen35_4b",
         "Cendol-7B": "cendol_7b", "mT5-XL": "mt5_xl"}
JENIS = ["rouge1", "rouge2", "rougeL"]
B, SEED = 2000, 42
sc = rouge_scorer.RougeScorer(JENIS, use_stemmer=False)


def f1_per_abstrak(hyp, ref):
    """Array (n_abstrak, 3) berisi F1 ROUGE-1/2/L × 100."""
    return np.array([[sc.score(r, "" if pd.isna(h) else str(h))[j].fmeasure * 100 for j in JENIS]
                     for h, r in zip(hyp, ref)])


baris, rl_tes = [], {}
for nama, folder in MODEL.items():
    out = {"model": nama}
    for data in ("val", "test"):
        d = pd.read_csv(UAS / "hasil" / folder / f"prediksi_{data}.csv")
        for kondisi, kol in (("sebelum", "pred_baseline"), ("sesudah", "pred_tuning")):
            s = f1_per_abstrak(d[kol], d.abstrak_id)
            for j, nm in enumerate(("R1", "R2", "RL")):
                out[f"{'tes' if data == 'test' else 'val'}_{nm}_{kondisi}"] = round(s[:, j].mean(), 2)
            if data == "test" and kondisi == "sesudah":
                rl_tes[nama] = (d.id.tolist(), s[:, 2])
            if data == "test" and kondisi == "sebelum":
                base_rl = s[:, 2]
    out["tes_RL_abstrak_membaik"] = int((rl_tes[nama][1] > base_rl).sum())
    baris.append(out)
    print(nama, {k: v for k, v in out.items() if k.startswith("tes_")})

rouge = pd.DataFrame(baris)
rouge.to_csv(UAS / "hasil/rouge_skor.csv", index=False)

ids = rl_tes["Gemma 4 E4B"][0]
assert all(v[0] == ids for v in rl_tes.values())
idx = np.random.default_rng(SEED).integers(0, len(ids), (B, len(ids)))
hasil = []
for a, b in itertools.combinations(MODEL, 2):
    ra, rb = rl_tes[a][1], rl_tes[b][1]
    d = (ra - rb)[idx].mean(1)
    lo, hi = np.percentile(d, [2.5, 97.5])
    hasil.append({"model_A": a, "model_B": b, "selisih_RL": round(d.mean(), 2), "RL_CI_bawah": round(lo, 2),
                  "RL_CI_atas": round(hi, 2), "RL_signifikan": "ya" if lo > 0 or hi < 0 else "tidak",
                  "A_menang_abstrak": int((ra > rb).sum())})
bs = pd.DataFrame(hasil)
bs.to_csv(UAS / "hasil/rouge_bootstrap.csv", index=False)
print(f"\nBootstrap berpasangan ROUGE-L ({B} resampel, A - B, tes SINTA):")
print(bs.to_string(index=False))
