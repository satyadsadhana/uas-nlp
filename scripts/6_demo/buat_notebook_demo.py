"""Buat notebook Kaggle untuk demo web (Gemma 4 E4B + adapter). Tampilannya diambil dari ui.py.

    python scripts/6_demo/buat_notebook_demo.py

Versi gradio dikunci (VERSI_GRADIO) agar sama dengan yang dicoba di pratinjau lokal.
"""
import json
from pathlib import Path

DI_SINI = Path(__file__).resolve().parent
TUJUAN = DI_SINI.parents[1] / "notebooks" / "kaggle" / "gemma4_e4b_demo"
VERSI_GRADIO = "6.33.0"
TUJUAN.mkdir(parents=True, exist_ok=True)
sel = []


def md(teks):
    sel.append({"cell_type": "markdown", "metadata": {}, "source": teks.strip("\n")})


def kode(teks):
    sel.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": teks.strip("\n")})


md("""
# Demo web: penerjemah abstrak EN → ID (Gemma 4 E4B + adapter QLoRA)

Model jalan di GPU Kaggle, webnya dibuka dari browser laptop lewat link `gradio.live`.

**Cara menjalankan**
1. Panel kanan → *Settings*: **Accelerator = GPU T4 x2**, **Internet = On**.
2. *Add Input*: dataset `iwayansatya/uas-nlp-demo-gemma4` (berisi adapter dan 200 abstrak tes).
3. **Save Version → Save & Run All** (atau *Run All* di editor).
4. Buka log versi yang sedang berjalan, tunggu baris `BUKA LINK INI: https://....gradio.live`, lalu buka link itu.
5. Web menyala terus sampai dibatalkan. Selesai demo: **Cancel run** (atau hentikan sel lalu *Stop session*).
   Kalau lupa, kuota GPU terus terpakai sampai batas waktu sesi Kaggle.

Link bisa dibuka siapa saja yang memilikinya, jadi jangan disebar. Cara muat model, prompt, dan parameter decoding
sama dengan notebook `uji2_gemma4_e4b`.
""")

kode(('''
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "0,1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
os.environ["GRADIO_ANALYTICS_ENABLED"] = "False"

!pip install -q transformers==5.24.0 peft==0.22.0 accelerate bitsandbytes sacrebleu gradio==@PIN@
''').replace("@PIN@", VERSI_GRADIO))

kode('''
import glob, time
from contextlib import nullcontext
from threading import Lock, Thread
import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, TextIteratorStreamer
from peft import PeftModel

assert torch.cuda.device_count() == 2, "Pilih Settings -> Accelerator -> GPU T4 x2"
MODEL_ID = "google/gemma-4-E4B-it"

def cari(nama_file):
    hasil = sorted(glob.glob(f"/kaggle/input/**/{nama_file}", recursive=True))
    assert hasil, f"{nama_file} tidak ditemukan. Tambahkan dataset iwayansatya/uas-nlp-demo-gemma4 lewat Add Input."
    return hasil[0]

ADAPTER = os.path.dirname(cari("adapter_gemma4_e4b/adapter_config.json"))
uji = pd.read_csv(cari("test_200.csv")).set_index("id")
print("Adapter:", ADAPTER, "| abstrak tes:", len(uji))
''')

kode('''
INSTR = ("Terjemahkan abstrak ilmiah bidang informatika berikut ke bahasa Indonesia baku dengan ragam ilmiah formal. "
         "Istilah teknis yang lazim dalam bahasa Inggris boleh dipertahankan. "
         "Pertahankan semua angka, singkatan, nama metode, dan nama dataset; desimal ditulis dengan koma. "
         "Keluarkan hanya terjemahannya.")

tok = AutoTokenizer.from_pretrained(MODEL_ID)
if tok.pad_token is None:
    tok.pad_token = tok.unk_token or tok.eos_token

def pesan(en):
    return [{"role": "user", "content": INSTR + "\\n\\n" + en}]

def prompt(en):
    return tok.apply_chat_template(pesan(en), tokenize=False, add_generation_prompt=True, enable_thinking=False)

_contoh = tok.apply_chat_template(pesan("X") + [{"role": "assistant", "content": "QQZZQQ"}], tokenize=False)
END = _contoh.split("QQZZQQ", 1)[1].rstrip("\\n") or tok.eos_token
STOP = [tok.eos_token_id]
_id_end = tok(END, add_special_tokens=False).input_ids
if _id_end and _id_end[0] not in STOP:
    STOP.append(_id_end[0])
print("Penanda akhir:", repr(END))
''')

kode('''
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=bnb, dtype=torch.float16,
    device_map="auto", max_memory={0: "7GiB", 1: "13GiB"})
model = PeftModel.from_pretrained(model, ADAPTER)
model.eval()
model.config.use_cache = True
for i in range(torch.cuda.device_count()):
    print(f"Memori GPU {i}: {torch.cuda.memory_allocated(i)/1e9:.2f} GB")
''')

kode('''
KUNCI = Lock()   # satu terjemahan per waktu: mematikan adapter mengubah keadaan model

def terjemahkan_stream(en, pakai_adapter=True):
    """Menghasilkan teks terjemahan yang makin panjang, token demi token."""
    enc = tok([prompt(en)], return_tensors="pt", add_special_tokens=False).to(model.device)
    maks = min(1200, int(len(tok(en).input_ids) * 1.8) + 32)
    streamer = TextIteratorStreamer(tok, skip_prompt=True, skip_special_tokens=True)
    galat = []

    def jalan():
        try:
            with KUNCI, torch.no_grad(), (nullcontext() if pakai_adapter else model.disable_adapter()):
                model.generate(**enc, max_new_tokens=maks, do_sample=False, use_cache=True, repetition_penalty=1.05,
                               eos_token_id=STOP, pad_token_id=tok.pad_token_id, streamer=streamer)
        except Exception as e:
            galat.append(e)
            streamer.end()

    utas = Thread(target=jalan)
    utas.start()
    teks = ""
    for potongan in streamer:
        teks += potongan
        yield teks.split("</think>")[-1].strip()
    utas.join()
    if galat:
        raise galat[0]
''')

md("Pemanasan: satu abstrak tes diterjemahkan sebelum dan sesudah tuning, sekaligus mengukur waktunya.")

kode('''
for label, pakai in [("sesudah tuning", True), ("sebelum tuning", False)]:
    t0 = time.time()
    for hasil in terjemahkan_stream(uji.abstrak_en["SINTA_0564"], pakai):
        pass
    print(f"--- {label}: {time.time() - t0:.1f} detik ---\\n{hasil}\\n")
''')

md("Tampilan web (disalin dari `scripts/6_demo/ui.py`).")

kode((DI_SINI / "ui.py").read_text(encoding="utf-8"))

kode('''
demo = buat_demo(terjemahkan_stream, lambda t: len(tok(t).input_ids), uji)

# sama untuk Save Version maupun Run All: web menyala sampai dibatalkan
demo.queue().launch(share=True, inline=False, prevent_thread_lock=True, **TAMPILAN)
assert demo.share_url, "Link publik gagal dibuat. Pastikan Settings -> Internet = On, lalu jalankan lagi."
print(f"\\n>>> BUKA LINK INI: {demo.share_url}\\n", flush=True)
demo.block_thread()
''')

nb = {"cells": sel, "nbformat": 4, "nbformat_minor": 5,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}}}
for i, c in enumerate(nb["cells"]):
    c["id"] = f"sel{i}"
with open(TUJUAN / "demo_gemma4_e4b.ipynb", "w", encoding="utf-8", newline="\n") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

meta = {"id": "iwayansatya/uas-nlp-demo-gemma4-e4b", "title": "Uas Nlp Demo Gemma4 E4B",
        "code_file": "demo_gemma4_e4b.ipynb", "language": "python", "kernel_type": "notebook",
        "is_private": True, "enable_gpu": True, "enable_internet": True,
        "dataset_sources": ["iwayansatya/uas-nlp-demo-gemma4"],
        "competition_sources": [], "kernel_sources": [], "machine_shape": "NvidiaTeslaT4"}
with open(TUJUAN / "kernel-metadata.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(meta, f, indent=2)
print("OK", len(sel), "sel")
