"""Pratinjau web demo di laptop tanpa GPU: terjemahan diambil dari hasil uji yang sudah tersimpan.

Hanya contoh data tes yang bisa "diterjemahkan". Berguna untuk merapikan tampilan, atau sebagai cadangan
kalau Kaggle atau internet bermasalah saat demo.

    .venv-demo/Scripts/python scripts/6_demo/pratinjau.py      lalu buka http://127.0.0.1:7860
"""
import os
import sys
import time
from pathlib import Path

os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"

import gradio as gr  # noqa: E402
import pandas as pd  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ui import TAMPILAN, buat_demo  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
uji = pd.read_csv(ROOT / "hasil" / "gemma4_e4b" / "uji200" / "prediksi_test.csv").set_index("id")
ID_DARI_TEKS = {en.strip(): i for i, en in uji.abstrak_en.items()}


def terjemahkan_stream(en, pakai_adapter=True):
    i = ID_DARI_TEKS.get(en.strip())
    if i is None:
        raise gr.Error("Mode pratinjau hanya bisa menampilkan contoh data tes. Teks bebas butuh model di Kaggle.")
    kata = uji.loc[i, "pred_tuning" if pakai_adapter else "pred_baseline"].split(" ")
    for n in range(4, len(kata) + 4, 4):
        time.sleep(0.04)
        yield " ".join(kata[:n])


demo = buat_demo(terjemahkan_stream, lambda t: len(t.split()), uji,
                 banner="> **Mode pratinjau (tanpa model):** terjemahan diambil dari hasil uji yang tersimpan, "
                        "bukan diterjemahkan langsung.")

if __name__ == "__main__":
    demo.queue().launch(server_name="127.0.0.1", server_port=int(os.environ.get("PORT", 7860)), **TAMPILAN)
