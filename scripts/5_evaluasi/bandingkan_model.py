"""Gabungkan skor lima model dan hitung bootstrap berpasangan pada data tes SINTA.

Keluaran: hasil/rekap_skor.csv, hasil/bootstrap_berpasangan.csv
Jalankan: PYTHONIOENCODING=utf-8 python scripts/5_evaluasi/bandingkan_model.py
"""
import itertools, json
from pathlib import Path
import numpy as np, pandas as pd
from sacrebleu.metrics import BLEU

UAS = Path(__file__).resolve().parents[2]
DIR = {
    "Gemma 4 E4B": UAS / "hasil/gemma4_e4b",
    "Sahabat-AI 8B": UAS / "hasil/sahabatai_8b",
    "Qwen3.5-4B": UAS / "hasil/qwen35_4b",
    "Cendol-7B": UAS / "hasil/cendol_7b",
    "mT5-XL": UAS / "hasil/mt5_xl",
}
B, SEED = 2000, 42
bleu = BLEU()

baris, tes, stat = [], {}, {}
for nama, d in DIR.items():
    info = json.load(open(d / "info_run.json", encoding="utf-8"))
    t = pd.read_csv(d / "prediksi_test.csv")
    tes[nama] = t
    baris.append({"model": nama, "val_BLEU": info["skor_sesudah"]["BLEU"], "val_chrF": info["skor_sesudah"]["chrF"],
                  "tes_BLEU": info["skor_test_sesudah"]["BLEU"], "tes_chrF": info["skor_test_sesudah"]["chrF"],
                  "tes_BLEU_sebelum": info["skor_test_sebelum"]["BLEU"], "tes_chrF_sebelum": info["skor_test_sebelum"]["chrF"],
                  "menit_total": info["menit_total"],
                  "abstrak_membaik": int((t.chrF_tune > t.chrF_base).sum())})
rekap = pd.DataFrame(baris).sort_values("tes_BLEU", ascending=False)
rekap.to_csv(UAS / "hasil/rekap_skor.csv", index=False)
print(rekap.to_string(index=False))

ids = tes["Qwen3.5-4B"].id.tolist()
for n, t in tes.items():
    assert t.id.tolist() == ids, n
ref = tes["Qwen3.5-4B"].abstrak_id.tolist()
for n, t in tes.items():
    assert t.abstrak_id.tolist() == ref, n
    stat[n] = np.array(bleu._extract_corpus_statistics(t.pred_tuning.tolist(), [ref]))   # (100, 8)
n_abs = len(ref)
rng = np.random.default_rng(SEED)
idx = rng.integers(0, n_abs, (B, n_abs))

def bleu_skor(s):
    return bleu._compute_score_from_stats(list(s.sum(0))).score

hasil = []
for a, b in itertools.combinations(rekap.model, 2):
    ca, cb = tes[a].chrF_tune.values, tes[b].chrF_tune.values
    dc = (ca - cb)[idx].mean(1)
    db = np.array([bleu_skor(stat[a][i]) - bleu_skor(stat[b][i]) for i in idx])
    sig = lambda lo, hi: "ya" if lo > 0 or hi < 0 else "tidak"
    hasil.append({"model_A": a, "model_B": b,
                  "selisih_BLEU": round(db.mean(), 2), "BLEU_CI_bawah": round(np.percentile(db, 2.5), 2), "BLEU_CI_atas": round(np.percentile(db, 97.5), 2),
                  "BLEU_signifikan": sig(*np.percentile(db, [2.5, 97.5])),
                  "selisih_chrF": round(dc.mean(), 2), "chrF_CI_bawah": round(np.percentile(dc, 2.5), 2), "chrF_CI_atas": round(np.percentile(dc, 97.5), 2),
                  "chrF_signifikan": sig(*np.percentile(dc, [2.5, 97.5])),
                  "A_menang_abstrak": int((ca > cb).sum())})
bs = pd.DataFrame(hasil)
bs.to_csv(UAS / "hasil/bootstrap_berpasangan.csv", index=False)
print(f"\nBootstrap berpasangan ({B} resampel, A - B, tes SINTA 100 abstrak):")
print(bs.to_string(index=False))
