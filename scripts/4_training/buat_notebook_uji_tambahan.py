"""Buat 5 notebook Kaggle untuk menguji model yang SUDAH dilatih pada 200 abstrak tes SINTA dalam satu run.

Tidak ada training ulang. Notebook memuat model dasar 4-bit, memasang adapter LoRA hasil run sebelumnya, lalu
menerjemahkan 200 abstrak tes sebelum tuning (adapter dimatikan) dan sesudah tuning (adapter aktif), menghitung
BLEU dan chrF, serta membandingkan 100 abstrak putaran 1 dengan prediksi run lama.

Agar sebanding dengan run lama, notebook:
  - memakai ulang sel prompt, pemuatan model, dan fungsi terjemahkan() dari buat_notebook_5model.py;
  - mengunci versi transformers 5.24.0 dan peft 0.22.0;
  - menerapkan prepare_model_for_kbit_training (bila UPCAST) seperti saat training, karena baseline tes lama
    juga dihitung setelah langkah itu.

Masukan Kaggle: dataset DATASET_UJI berisi test_200.csv, lama_<model>.csv, dan adapter_<model>/.
Siapkan foldernya dengan:  python scripts/4_training/buat_notebook_uji_tambahan.py --siapkan-dataset [--model ...]
Buat notebook:             python scripts/4_training/buat_notebook_uji_tambahan.py [--model ...]
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import buat_notebook_5model as bn  # noqa: E402

ROOT = bn.ROOT
DATASET_UJI = "iwayansatya/uas-nlp-uji-tambahan"


def siapkan_dataset(model):
    d = ROOT / "data" / "kaggle_uji_tambahan"
    d.mkdir(parents=True, exist_ok=True)
    for x in d.iterdir():   # kosongkan isinya saja; folder bisa sedang dipakai proses lain
        shutil.rmtree(x) if x.is_dir() else x.unlink()
    t = pd.read_csv(ROOT / "data" / "sinta" / "test.csv")
    u = t[t.peran == "utama"].sort_values(["putaran", "id"])
    assert len(u) == 200 and u.id.is_unique
    u.to_csv(d / "test_200.csv", index=False, encoding="utf-8")
    for nama in model:
        lama = pd.read_csv(ROOT / "hasil" / nama / "prediksi_test.csv")
        lama[["id", "pred_baseline", "pred_tuning"]].to_csv(d / f"lama_{nama}.csv", index=False, encoding="utf-8")
        shutil.copytree(ROOT / "hasil" / nama / "adapter", d / f"adapter_{nama}")
    meta = {"title": "UAS NLP Uji Tambahan", "id": DATASET_UJI,
            "licenses": [{"name": "other"}],
            "description": "Adapter LoRA hasil training dan 200 abstrak tes SINTA 2."}
    (d / "dataset-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print("dataset siap di", d)


def buat(nama, c):
    cells_asli = bn.buat(nama, c, False)["cells"]
    src = lambda i: cells_asli[i]["source"]  # noqa: E731
    # indeks sel di notebook asli: 1 pip, 2 import+konfigurasi, 6 prompt, 9 muat model, 10 terjemahkan()+skor()
    assert "pip install" in src(1) and "INSTR" in src(6) and "from_pretrained" in src(9) and "def terjemahkan" in src(10)

    bn.cells.clear()
    bn.md(f"""
# Uji {c['judul']}: 200 abstrak tes SINTA

Tidak ada training. Notebook memasang adapter LoRA hasil run sebelumnya pada model dasar
**`{c['model_id']}`**, lalu menerjemahkan 200 abstrak tes sebelum dan sesudah tuning dan menghitung skornya.
Prompt, pengaturan model, dan fungsi terjemahan sama persis dengan notebook training.
Di akhir, 100 abstrak tes lama dibandingkan dengan prediksi run training untuk mengecek kecocokan.

**Cara menjalankan:** Settings → GPU T4 x2, Internet On → Add Input dataset `{DATASET_UJI}` →
Save & Run All. Unduh `hasil_uji200_{nama}.zip` dari tab Output.
""")
    bn.code(src(1).replace("!pip install -q -U transformers peft",
                           "!pip install -q transformers==5.24.0 peft==0.22.0"))
    bn.code(src(2) + '\nOUT = f"/kaggle/working/hasil_uji200_{NAMA}"\nos.makedirs(OUT, exist_ok=True)')
    bn.md("## 1. Data")
    bn.code("""
def cari(nama_file):
    hasil = sorted(glob.glob(f"/kaggle/input/**/{nama_file}", recursive=True))
    assert hasil, f"{nama_file} tidak ditemukan. Tambahkan dataset lewat Add Input."
    return hasil[0]

uji = pd.read_csv(cari("test_200.csv"))
lama = pd.read_csv(cari(f"lama_{NAMA}.csv"))
assert len(uji) == 200 and set(lama.id) <= set(uji.id)
train = uji          # sel prompt di bawah mencetak contoh dari train.abstrak_en[0]
print(f"Tes: {len(uji)} abstrak | pembanding run lama: {len(lama)}")
""")
    bn.md("## 2. Prompt (sama dengan notebook training)")
    bn.code(src(6))
    bn.md("## 3. Muat model 4-bit dan pasang adapter")
    bn.code(src(9))
    bn.code("""
from peft import PeftModel
ADAPTER = os.path.dirname(cari(f"adapter_{NAMA}/adapter_config.json"))
if UPCAST:   # sama dengan langkah sebelum training; baseline tes putaran 1 juga dihitung sesudah langkah ini
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True,
                                            gradient_checkpointing_kwargs={"use_reentrant": False})
model = PeftModel.from_pretrained(model, ADAPTER)
print("Adapter:", ADAPTER)
""")
    bn.code(src(10))
    bn.md("## 4. Terjemahkan sebelum dan sesudah tuning")
    bn.code("""
t0 = time.time()
with model.disable_adapter():
    uji["pred_baseline"] = terjemahkan(model, uji.abstrak_en.tolist())
uji["pred_tuning"] = terjemahkan(model, uji.abstrak_en.tolist())
waktu = time.time() - t0
uji["chrF_base"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(uji.pred_baseline, uji.abstrak_id)]
uji["chrF_tune"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(uji.pred_tuning, uji.abstrak_id)]

s_base = skor(uji.pred_baseline.tolist(), uji.abstrak_id.tolist())
s_tune = skor(uji.pred_tuning.tolist(), uji.abstrak_id.tolist())
print(f"Selesai {waktu/60:.1f} menit | 200 abstrak sebelum: {s_base} | sesudah: {s_tune}")
print(f"Abstrak yang membaik: {(uji.chrF_tune > uji.chrF_base).sum()} dari {len(uji)}")
uji.to_csv(f"{OUT}/prediksi_test.csv", index=False)
""")
    bn.md("## 5. Cek kecocokan dengan run training (100 abstrak lama)")
    bn.code("""
m = uji.merge(lama, on="id", suffixes=("", "_lama"))
cek = {}
for k in ["pred_baseline", "pred_tuning"]:
    baru_, lama_ = m[k].fillna("").str.strip(), m[k + "_lama"].fillna("").str.strip()
    cek[k] = {"persis_sama": int((baru_ == lama_).sum()), "dari": len(m),
              "skor_run_lama": skor(lama_.tolist(), m.abstrak_id.tolist()),
              "skor_sekarang": skor(baru_.tolist(), m.abstrak_id.tolist())}
print(json.dumps(cek, indent=2))

info = {"model": MODEL_ID, "adapter": ADAPTER, "n_test": len(uji),
        "menit_uji": round(waktu / 60, 1), "menit_total": round((time.time() - T_MULAI) / 60, 1),
        "gpu": [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
        "transformers": transformers.__version__, "peft": __import__("peft").__version__,
        "skor_sebelum": s_base, "skor_sesudah": s_tune, "kecocokan_run_lama": cek}
json.dump(info, open(f"{OUT}/info_uji200.json", "w"), indent=2)
shutil.make_archive(f"/kaggle/working/hasil_uji200_{NAMA}", "zip", OUT)
print(json.dumps(info, indent=2))
""")
    return {"cells": list(bn.cells),
            "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                         "language_info": {"name": "python"}, "accelerator": "GPU"},
            "nbformat": 4, "nbformat_minor": 5}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", nargs="*", default=list(bn.MODELS))
    ap.add_argument("--siapkan-dataset", action="store_true")
    a = ap.parse_args()
    if a.siapkan_dataset:
        siapkan_dataset(a.model)
    for nama in a.model:
        c = bn.MODELS[nama]
        d = ROOT / "notebooks" / "kaggle" / f"{nama}_uji2"
        d.mkdir(parents=True, exist_ok=True)
        f = f"uji2_{nama}.ipynb"
        (d / f).write_text(json.dumps(buat(nama, c), ensure_ascii=False, indent=1), encoding="utf-8")
        slug = f"uas-nlp-uji2-{nama.replace('_', '-')}"
        meta = {"id": f"iwayansatya/{slug}", "title": slug.replace("-", " ").title(), "code_file": f,
                "language": "python", "kernel_type": "notebook", "is_private": True, "enable_gpu": True,
                "enable_internet": True, "dataset_sources": [DATASET_UJI], "competition_sources": [],
                "kernel_sources": [], "machine_shape": "NvidiaTeslaT4"}
        (d / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print("ok", d / f)
