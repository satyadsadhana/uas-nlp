"""Buat 5 notebook Kaggle (satu per model) untuk fine-tuning QLoRA terjemahan abstrak EN->ID.

Semua notebook memakai data yang sama (train.csv 1.800, val.csv 200), prompt yang sama, dan
metrik yang sama (BLEU, chrF pada val, sebelum vs sesudah tuning). Notebook langsung bisa di-run:
tidak ada yang perlu diedit selain memasang dataset dan memilih GPU T4 x2 di Kaggle.

Pakai:  python scripts/buat_notebook_5model.py            -> notebook final
        python scripts/buat_notebook_5model.py --smoke    -> versi uji cepat (data kecil, 5 langkah)
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASET = "iwayansatya/uas-nlp-abstrak-en-id-final"

# ---------------------------------------------------------------------------------------------
# Konfigurasi per model. Semua angka di sini sudah dipilih; teman tidak perlu mengubahnya.
#   jenis: "causal" (LLM decoder) atau "seq2seq" (mT5)
#   prompt: "chat" (pakai chat template model) atau "plain" (format instruksi teks biasa)
#   fp32: True = komputasi float32 (lebih lambat, untuk model yang tidak stabil di fp16)
# ---------------------------------------------------------------------------------------------
MODELS = {
    "qwen35_4b": dict(
        judul="Qwen3.5-4B", model_id="Qwen/Qwen3.5-4B", jenis="causal", prompt="chat", fp32=True,
        dua_gpu=False, epochs=2, lr=2e-4, lora_r=16, batch=1, grad_acc=16, max_len=1536, gen_batch=8,
        upcast=True, rilis="Maret 2026 (Alibaba Qwen), Apache 2.0",
        # dimuat sebagai Qwen3_5ForCausalLM (teks saja); in_proj_qkv/in_proj_z/out_proj = layer linear attention
        target=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj",
                "in_proj_qkv", "in_proj_z", "out_proj"],
    ),
    "gemma4_e4b": dict(
        judul="Gemma 4 E4B", model_id="google/gemma-4-E4B-it", jenis="causal", prompt="chat", fp32=False,
        dua_gpu=True, epochs=2, lr=2e-4, lora_r=16, batch=1, grad_acc=16, max_len=1536, gen_batch=8,
        upcast=False, rilis="April 2026 (Google), Apache 2.0",
        # dimuat sebagai Gemma4ForConditionalGeneration (multimodal); LoRA hanya di language_model
        target=r".*language_model.*\.(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)$",
    ),
    "cendol_7b": dict(
        judul="Cendol-LLaMA2-7B-Instruct", model_id="indonlp/cendol-llama2-7b-inst", jenis="causal",
        prompt="plain", fp32=False, dua_gpu=False, epochs=2, lr=2e-4, lora_r=16, batch=1, grad_acc=16,
        max_len=2048, gen_batch=4, upcast=True,
        rilis="April 2024 (IndoNLP), Apache 2.0",
        target=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    ),
    "sahabatai_8b": dict(
        judul="Sahabat-AI 8B (Llama-3)", model_id="GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct",
        jenis="causal", prompt="chat", fp32=False, dua_gpu=False, epochs=2, lr=2e-4, lora_r=16, batch=1,
        grad_acc=16, max_len=1664, gen_batch=4, upcast=True,
        rilis="November 2024 (GoTo dan Indosat), Llama 3 Community License",
        target=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    ),
    "mt5_xl": dict(
        judul="mT5-XL", model_id="google/mt5-xl", jenis="seq2seq", prompt="plain", fp32=True,
        dua_gpu=False, epochs=2, lr=5e-4, lora_r=32, batch=2, grad_acc=8, max_len=832, gen_batch=8,
        upcast=True, rilis="2020/2021 (Google), Apache 2.0",
        target=["q", "k", "v", "o", "wi_0", "wi_1", "wo"],
    ),
}

cells = []


def md(s):
    cells.append({"cell_type": "markdown", "id": f"sel{len(cells):02d}", "metadata": {}, "source": s.strip("\n")})


def code(s):
    cells.append({"cell_type": "code", "id": f"sel{len(cells):02d}", "metadata": {}, "execution_count": None, "outputs": [],
                  "source": s.strip("\n")})


def buat(nama, c, smoke):
    cells.clear()
    seq2seq = c["jenis"] == "seq2seq"
    md(f"""
# Fine-tuning QLoRA {c['judul']}: terjemahan abstrak ilmiah Inggris → Indonesia

Bagian dari perbandingan 5 model UAS NLP (Qwen3.5-4B, Gemma 4 E4B, Cendol-LLaMA2-7B, Sahabat-AI 8B, mT5-XL).
Model: **`{c['model_id']}`** · rilis {c['rilis']}.

**Cara menjalankan (tidak perlu mengedit kode):**
1. Kaggle → *Settings*: **Accelerator = GPU T4 x2**, **Internet = On**.
2. *Add Input*: dataset `{DATASET}` (atau dataset yang kamu unggah sendiri berisi `train.csv`, `val.csv`, dan `test.csv`; notebook mencarinya otomatis).
3. Klik **Save Version → Save & Run All (Commit)** supaya jalan di latar belakang sampai selesai (bisa beberapa jam; batas Kaggle 12 jam).
4. Setelah selesai, unduh **`hasil_{nama}.zip`** dari tab *Output* dan kirim ke koordinator.

Alur: (1) data → (2) prompt → (3) muat model 4-bit → (4) baseline pada 200 abstrak validasi → (5) fine-tuning QLoRA pada 1.800 abstrak → (6) evaluasi ulang → (7) simpan hasil → (8) uji sebelum dan sesudah tuning pada 100 abstrak tes SINTA.

Catatan: acuan pada `val.csv` adalah terjemahan guru (Claude), jadi skornya mengukur kedekatan dengan guru. Skor utama untuk laporan adalah skor data tes (`skor_test.csv`), karena acuannya abstrak Indonesia tulisan penulis jurnal SINTA 2.
{'''
> **VERSI UJI CEPAT (smoke test):** data dan langkah training sengaja sangat kecil, hanya untuk memastikan notebook jalan.''' if smoke else ''}
""")

    code(f"""
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "{'0,1' if c['dua_gpu'] else '0'}"
os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"

!pip install -q -U transformers peft accelerate bitsandbytes sacrebleu sentencepiece
""")

    code(f"""
import glob, json, math, random, shutil, time
import numpy as np
import pandas as pd
import torch
import sacrebleu
import transformers
from transformers import AutoTokenizer, BitsAndBytesConfig, Trainer, TrainingArguments
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

print("transformers", transformers.__version__, "| torch", torch.__version__)
for i in range(torch.cuda.device_count()):
    print(f"GPU {{i}}:", torch.cuda.get_device_name(i))
assert torch.cuda.is_available(), "GPU tidak aktif. Settings -> Accelerator -> GPU T4 x2"

# ===== Konfigurasi (sudah ditetapkan untuk perbandingan; jangan diubah) =====
NAMA = "{nama}"
MODEL_ID = "{c['model_id']}"
SEQ2SEQ = {seq2seq}
PROMPT_CHAT = {c['prompt'] == 'chat'}
FP32 = {c['fp32']}                 # komputasi float32 bila model tidak stabil di fp16
DUA_GPU = {c['dua_gpu']}
UPCAST = {c['upcast']}              # False: embedding tetap fp16 (Gemma 4 punya embedding per-layer 2,8 miliar parameter)
EPOCHS = {c['epochs']}
LR = {c['lr']}
LORA_R = {c['lora_r']}
BATCH, GRAD_ACC = {c['batch']}, {c['grad_acc']}        # batch efektif = {c['batch'] * c['grad_acc']}
MAX_LEN = {c['max_len']}             # batas token saat training
GEN_BATCH = {c['gen_batch']}
SEED = 42
SMOKE = {smoke}               # True hanya untuk uji cepat

OUT = f"/kaggle/working/hasil_{{NAMA}}"
os.makedirs(OUT, exist_ok=True)
random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)
DTYPE = torch.float32 if FP32 else torch.float16
T_MULAI = time.time()
""")

    md("## 1. Data")
    code("""
def cari(nama_file):
    hasil = sorted(glob.glob(f"/kaggle/input/**/{nama_file}", recursive=True))
    assert hasil, f"{nama_file} tidak ditemukan. Tambahkan dataset lewat Add Input."
    return hasil[0]

train = pd.read_csv(cari("train.csv"))
val = pd.read_csv(cari("val.csv"))
if SMOKE:
    train, val = train.head(16), val.head(4)
assert set(train.id).isdisjoint(val.id)
print(f"Latih {len(train)} | validasi {len(val)}")
print(train.groupby("tahun").size().to_dict(), val.groupby("tahun").size().to_dict())
""")

    md("""
## 2. Prompt

Instruksi yang sama dipakai di kelima model, untuk baseline maupun sesudah tuning.
""")
    code(r'''
INSTR = ("Terjemahkan abstrak ilmiah bidang informatika berikut ke bahasa Indonesia baku dengan ragam ilmiah formal. "
         "Istilah teknis yang lazim dalam bahasa Inggris boleh dipertahankan. "
         "Pertahankan semua angka, singkatan, nama metode, dan nama dataset; desimal ditulis dengan koma. "
         "Keluarkan hanya terjemahannya.")

tok = AutoTokenizer.from_pretrained(MODEL_ID)
if tok.pad_token is None:
    tok.pad_token = tok.unk_token or tok.eos_token

if SEQ2SEQ:
    def prompt(en):
        return "translate English to Indonesian: " + en
    END = ""
elif PROMPT_CHAT:
    def pesan(en):
        return [{"role": "user", "content": INSTR + "\n\n" + en}]
    def prompt(en):
        return tok.apply_chat_template(pesan(en), tokenize=False, add_generation_prompt=True,
                                       enable_thinking=False)
    # penanda akhir giliran assistant, diambil langsung dari chat template model
    _contoh = tok.apply_chat_template(pesan("X") + [{"role": "assistant", "content": "QQZZQQ"}], tokenize=False)
    END = _contoh.split("QQZZQQ", 1)[1].rstrip("\n") or tok.eos_token
else:
    def prompt(en):
        return (tok.bos_token or "") + "### Instruksi:\n" + INSTR + "\n\n### Masukan:\n" + en + "\n\n### Jawaban:\n"
    END = tok.eos_token

print("Penanda akhir:", repr(END))
print(prompt(train.abstrak_en[0])[:900])
''')

    if seq2seq:
        code("""
pj_src = [len(tok(prompt(t)).input_ids) for t in train.abstrak_en]
pj_tgt = [len(tok(t).input_ids) for t in train.abstrak_id]
print(f"Token sumber: rata-rata {np.mean(pj_src):.0f}, maks {max(pj_src)} | target: rata-rata {np.mean(pj_tgt):.0f}, maks {max(pj_tgt)} | MAX_LEN={MAX_LEN}")
print("Terpotong (sumber/target > MAX_LEN):", sum(p > MAX_LEN for p in pj_src), "/", sum(p > MAX_LEN for p in pj_tgt))
""")
    else:
        code("""
pj = [len(tok(prompt(r.abstrak_en) + r.abstrak_id + END, add_special_tokens=False).input_ids)
      for r in train.itertuples()]
print(f"Token prompt+terjemahan: rata-rata {np.mean(pj):.0f}, maks {max(pj)} | MAX_LEN={MAX_LEN} | terpotong: {sum(p > MAX_LEN for p in pj)}")
""")

    md("## 3. Muat model 4-bit")
    if seq2seq:
        load = """
from transformers import AutoModelForSeq2SeqLM
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=DTYPE, bnb_4bit_use_double_quant=True)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_ID, quantization_config=bnb, dtype=DTYPE, device_map={"": 0})
"""
    else:
        load = """
from transformers import AutoModelForCausalLM
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=DTYPE, bnb_4bit_use_double_quant=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=bnb, dtype=DTYPE,
    device_map="auto" if DUA_GPU else {"": 0},
    max_memory={0: "7GiB", 1: "13GiB"} if DUA_GPU else None)   # GPU 0: embedding per-layer; GPU 1: sisa model + aktivasi
"""
    code(load + """
print(type(model).__name__)
for i in range(torch.cuda.device_count()):
    print(f"Memori GPU {i}: {torch.cuda.memory_allocated(i)/1e9:.2f} GB")
""")

    if seq2seq:
        gen = '''
@torch.no_grad()
def terjemahkan(model, teks_en, bs=GEN_BATCH):
    model.eval(); model.config.use_cache = True
    hasil = []
    urut = np.argsort([-len(t) for t in teks_en])          # kelompokkan yang panjangnya mirip
    for i in range(0, len(teks_en), bs):
        idx = urut[i:i + bs]
        enc = tok([prompt(teks_en[j]) for j in idx], return_tensors="pt", padding=True,
                  truncation=True, max_length=MAX_LEN).to(model.device)
        maks = min(MAX_LEN, int(enc.input_ids.shape[1] * 1.8) + 32)
        out = model.generate(**enc, max_new_tokens=maks, do_sample=False, use_cache=True, repetition_penalty=1.05)
        for j, h in zip(idx, tok.batch_decode(out, skip_special_tokens=True)):
            hasil.append((j, h.strip()))
        print(f"  {min(i + bs, len(teks_en))}/{len(teks_en)}", flush=True)
    return [h for _, h in sorted(hasil)]
'''
    else:
        gen = '''
STOP = [tok.eos_token_id]
_id_end = tok(END, add_special_tokens=False).input_ids if END else []
if _id_end and _id_end[0] not in STOP:
    STOP.append(_id_end[0])

@torch.no_grad()
def terjemahkan(model, teks_en, bs=GEN_BATCH):
    model.eval(); model.config.use_cache = True
    tok.padding_side = "left"
    hasil = []
    urut = np.argsort([-len(t) for t in teks_en])          # kelompokkan yang panjangnya mirip
    for i in range(0, len(teks_en), bs):
        idx = urut[i:i + bs]
        enc = tok([prompt(teks_en[j]) for j in idx], return_tensors="pt", padding=True,
                  add_special_tokens=False).to(model.device)
        maks = min(1200, int(max(len(tok(teks_en[j]).input_ids) for j in idx) * 1.8) + 32)
        out = model.generate(**enc, max_new_tokens=maks, do_sample=False, use_cache=True, repetition_penalty=1.05,
                             eos_token_id=STOP, pad_token_id=tok.pad_token_id)
        teks = tok.batch_decode(out[:, enc.input_ids.shape[1]:], skip_special_tokens=True)
        for j, h in zip(idx, teks):
            h = h.split("</think>")[-1].strip()
            hasil.append((j, h))
        print(f"  {min(i + bs, len(teks_en))}/{len(teks_en)}", flush=True)
    return [h for _, h in sorted(hasil)]
'''
    code(gen + '''
def skor(hyp, ref):
    return {"BLEU": round(sacrebleu.corpus_bleu(hyp, [ref]).score, 2),
            "chrF": round(sacrebleu.corpus_chrf(hyp, [ref]).score, 2)}
''')

    md("## 4. Baseline: model sebelum tuning (200 abstrak validasi)")
    code("""
t0 = time.time()
val["pred_baseline"] = terjemahkan(model, val.abstrak_en.tolist())
skor_base = skor(val.pred_baseline.tolist(), val.abstrak_id.tolist())
waktu_base = time.time() - t0
print(f"Selesai {waktu_base/60:.1f} menit | Baseline:", skor_base)
print("\\nContoh:\\n", val.pred_baseline[0][:800])
val.to_csv(f"{OUT}/prediksi_val.csv", index=False)
""")

    md("""
## 5. Fine-tuning QLoRA

Adapter LoRA dilatih di atas model 4-bit. Loss hanya dihitung pada bagian terjemahan. Loss validasi dihitung
setiap setengah epoch, dan checkpoint dengan loss validasi terendah yang dipakai.
""")
    if seq2seq:
        code("""
def encode(en, idn):
    x = tok(prompt(en), truncation=True, max_length=MAX_LEN)
    y = tok(text_target=idn, truncation=True, max_length=MAX_LEN)
    return {"input_ids": x.input_ids, "labels": y.input_ids}

def collate(batch):
    n = max(len(b["input_ids"]) for b in batch); m = max(len(b["labels"]) for b in batch)
    return {"input_ids": torch.tensor([b["input_ids"] + [tok.pad_token_id] * (n - len(b["input_ids"])) for b in batch]),
            "attention_mask": torch.tensor([[1] * len(b["input_ids"]) + [0] * (n - len(b["input_ids"])) for b in batch]),
            "labels": torch.tensor([b["labels"] + [-100] * (m - len(b["labels"])) for b in batch])}
""")
    else:
        code("""
def encode(en, idn):
    p = prompt(en)
    p_ids = tok(p, add_special_tokens=False).input_ids
    f_ids = tok(p + idn + END, add_special_tokens=False).input_ids[:MAX_LEN]
    labels = [-100] * len(p_ids) + f_ids[len(p_ids):]
    return {"input_ids": f_ids, "labels": labels[:len(f_ids)]}

def collate(batch):
    n = max(len(b["input_ids"]) for b in batch)
    return {"input_ids": torch.tensor([b["input_ids"] + [tok.pad_token_id] * (n - len(b["input_ids"])) for b in batch]),
            "attention_mask": torch.tensor([[1] * len(b["input_ids"]) + [0] * (n - len(b["input_ids"])) for b in batch]),
            "labels": torch.tensor([b["labels"] + [-100] * (n - len(b["labels"])) for b in batch])}
""")
    code(f"""
class DataTerjemahan(torch.utils.data.Dataset):
    def __init__(self, frame):
        self.items = [encode(r.abstrak_en, r.abstrak_id) for r in frame.itertuples()]
    def __len__(self):
        return len(self.items)
    def __getitem__(self, i):
        return self.items[i]

ds_train, ds_val = DataTerjemahan(train), DataTerjemahan(val)
TARGET = {c['target']!r}

tok.padding_side = "right"
if UPCAST:
    model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True,
                                            gradient_checkpointing_kwargs={{"use_reentrant": False}})
else:
    model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={{"use_reentrant": False}})
    model.enable_input_require_grads()
lora = LoraConfig(r=LORA_R, lora_alpha=2 * LORA_R, lora_dropout=0.05, bias="none",
                  task_type="{'SEQ_2_SEQ_LM' if seq2seq else 'CAUSAL_LM'}", target_modules=TARGET)
model = get_peft_model(model, lora)
model.config.use_cache = False
model.print_trainable_parameters()

langkah_per_epoch = math.ceil(len(ds_train) / (BATCH * GRAD_ACC))
eval_tiap = max(1, langkah_per_epoch // 2)
args = TrainingArguments(
    output_dir=f"/kaggle/working/ckpt_{{NAMA}}",
    per_device_train_batch_size=BATCH, per_device_eval_batch_size=BATCH,
    gradient_accumulation_steps=GRAD_ACC,
    num_train_epochs=EPOCHS, max_steps=5 if SMOKE else -1,
    learning_rate=LR, lr_scheduler_type="cosine", warmup_steps=max(1, int(0.05 * langkah_per_epoch * EPOCHS)),
    logging_steps=1 if SMOKE else 10,
    eval_strategy="steps", eval_steps=2 if SMOKE else eval_tiap,
    save_strategy="steps", save_steps=2 if SMOKE else eval_tiap, save_total_limit=2,
    load_best_model_at_end=True, metric_for_best_model="eval_loss", greater_is_better=False,
    fp16=not FP32, optim="paged_adamw_8bit", prediction_loss_only=True,
    report_to="none", seed=SEED, dataloader_num_workers=2,
)
trainer = Trainer(model=model, args=args, train_dataset=ds_train, eval_dataset=ds_val, data_collator=collate)

t0 = time.time()
trainer.train()
waktu_train = time.time() - t0
print(f"Training selesai {{waktu_train/60:.1f}} menit | checkpoint terbaik: {{trainer.state.best_model_checkpoint}}")
log = pd.DataFrame(trainer.state.log_history)
log.to_csv(f"{{OUT}}/log_training.csv", index=False)
_g = log["grad_norm"].dropna() if "grad_norm" in log else pd.Series(dtype=float)
print("grad_norm:", _g.round(3).tolist()[:20])
assert len(_g) > 0 and np.isfinite(_g).mean() > 0.5 and np.isfinite(log["loss"].dropna()).all(), \\
    "Gradien NaN/inf (langkah optimizer dilewati, model tidak belajar). Laporkan ke koordinator."
""")

    code("""
import matplotlib.pyplot as plt
tr = log.dropna(subset=["loss"]); ev = log.dropna(subset=["eval_loss"])
plt.figure(figsize=(6.5, 3.5))
plt.plot(tr.step, tr.loss, label="latih")
plt.plot(ev.step, ev.eval_loss, marker="o", label="validasi")
plt.xlabel("step"); plt.ylabel("loss"); plt.title(f"Loss QLoRA {NAMA}"); plt.legend()
plt.grid(alpha=.3); plt.tight_layout(); plt.savefig(f"{OUT}/loss.png", dpi=120); plt.show()
""")

    md("## 6. Model sesudah tuning")
    code("""
t0 = time.time()
val["pred_tuning"] = terjemahkan(model, val.abstrak_en.tolist())
skor_tune = skor(val.pred_tuning.tolist(), val.abstrak_id.tolist())
waktu_tune = time.time() - t0
print(f"Selesai {waktu_tune/60:.1f} menit | Sesudah tuning:", skor_tune)
""")

    md("## 7. Perbandingan dan simpan hasil")
    code("""
nama_pendek = MODEL_ID.split("/")[-1]
hasil = pd.DataFrame([{"model": nama_pendek, "kondisi": "sebelum tuning", **skor_base},
                      {"model": nama_pendek, "kondisi": f"sesudah QLoRA ({len(train)} abstrak)", **skor_tune}])
hasil["selisih_BLEU"] = hasil.BLEU - skor_base["BLEU"]
hasil["selisih_chrF"] = hasil.chrF - skor_base["chrF"]
display(hasil)

val["chrF_base"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(val.pred_baseline, val.abstrak_id)]
val["chrF_tune"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(val.pred_tuning, val.abstrak_id)]
print(f"Abstrak yang membaik: {(val.chrF_tune > val.chrF_base).sum()} dari {len(val)}")
for kol in ["abstrak_id", "pred_baseline", "pred_tuning"]:
    print(f"Rata-rata kata {kol}: {val[kol].str.split().str.len().mean():.0f}")

r = val.iloc[0]
print("\\n=== SUMBER ===\\n", r.abstrak_en[:700])
print("\\n=== ACUAN (guru) ===\\n", r.abstrak_id[:700])
print("\\n=== SEBELUM ===\\n", r.pred_baseline[:700])
print("\\n=== SESUDAH ===\\n", r.pred_tuning[:700])
""")
    code("""
val.to_csv(f"{OUT}/prediksi_val.csv", index=False)
hasil.to_csv(f"{OUT}/skor.csv", index=False)
model.save_pretrained(f"{OUT}/adapter")
tok.save_pretrained(f"{OUT}/adapter")
info = {"model": MODEL_ID, "epochs": EPOCHS, "lr": LR, "lora_r": LORA_R, "batch_efektif": BATCH * GRAD_ACC,
        "max_len": MAX_LEN, "fp32": FP32, "n_latih": len(train), "n_val": len(val),
        "checkpoint_terbaik": trainer.state.best_model_checkpoint,
        "menit_baseline": round(waktu_base / 60, 1), "menit_training": round(waktu_train / 60, 1),
        "menit_evaluasi": round(waktu_tune / 60, 1), "menit_total": round((time.time() - T_MULAI) / 60, 1),
        "gpu": [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())],
        "transformers": transformers.__version__, "skor_sebelum": skor_base, "skor_sesudah": skor_tune,
        "smoke_test": SMOKE}
json.dump(info, open(f"{OUT}/info_run.json", "w"), indent=2)
shutil.rmtree(f"/kaggle/working/ckpt_{NAMA}", ignore_errors=True)    # checkpoint antara tidak perlu diunduh
shutil.make_archive(f"/kaggle/working/hasil_{NAMA}", "zip", OUT)
print(json.dumps(info, indent=2))
print(f"\\nHasil training dan validasi tersimpan di /kaggle/working/hasil_{NAMA}.zip. Lanjut ke uji data tes.")
""")

    md("""## 8. Uji pada data tes SINTA (kunci jawaban tulisan manusia)

Hanya berjalan kalau `test.csv` ada di dataset input. Model sebelum tuning didapat dengan mematikan adapter LoRA sementara, jadi model tidak perlu dimuat ulang.
Kalau sel ini gagal, hasil training dan validasi di zip tetap aman, dan cukup sel ini saja yang diulang.""")
    code("""
try:
    _p = sorted(glob.glob("/kaggle/input/**/test.csv", recursive=True))
    if not _p:
        print("test.csv tidak ditemukan di input. Uji data tes dilewati.")
    else:
        test = pd.read_csv(_p[0])
        if "peran" in test.columns:
            test = test[test.peran == "utama"].reset_index(drop=True)
        if SMOKE:
            test = test.head(4)
        print(f"Data tes: {len(test)} abstrak")
        t0 = time.time()
        with model.disable_adapter():
            test["pred_baseline"] = terjemahkan(model, test.abstrak_en.tolist())
        test["pred_tuning"] = terjemahkan(model, test.abstrak_en.tolist())
        waktu_test = time.time() - t0
        skor_test_base = skor(test.pred_baseline.tolist(), test.abstrak_id.tolist())
        skor_test_tune = skor(test.pred_tuning.tolist(), test.abstrak_id.tolist())
        test["chrF_base"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(test.pred_baseline, test.abstrak_id)]
        test["chrF_tune"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(test.pred_tuning, test.abstrak_id)]
        hasil_test = pd.DataFrame([{"model": nama_pendek, "kondisi": "sebelum tuning", **skor_test_base},
                                   {"model": nama_pendek, "kondisi": f"sesudah QLoRA ({len(train)} abstrak)", **skor_test_tune}])
        hasil_test["selisih_BLEU"] = hasil_test.BLEU - skor_test_base["BLEU"]
        hasil_test["selisih_chrF"] = hasil_test.chrF - skor_test_base["chrF"]
        display(hasil_test)
        print(f"Selesai {waktu_test/60:.1f} menit | abstrak yang membaik: {(test.chrF_tune > test.chrF_base).sum()} dari {len(test)}")
        test.to_csv(f"{OUT}/prediksi_test.csv", index=False)
        hasil_test.to_csv(f"{OUT}/skor_test.csv", index=False)
        info.update(n_test=len(test), menit_test=round(waktu_test / 60, 1),
                    skor_test_sebelum=skor_test_base, skor_test_sesudah=skor_test_tune,
                    menit_total=round((time.time() - T_MULAI) / 60, 1))
        json.dump(info, open(f"{OUT}/info_run.json", "w"), indent=2)
        shutil.make_archive(f"/kaggle/working/hasil_{NAMA}", "zip", OUT)
        print(json.dumps(info, indent=2))
except Exception:
    import traceback
    traceback.print_exc()
    print("\\nUJI DATA TES GAGAL. Hasil training dan validasi tetap ada di zip. Kirim pesan error ini ke koordinator.")
print(f"\\nSELESAI. Unduh /kaggle/working/hasil_{NAMA}.zip dari tab Output.")
""")

    nb = {"cells": list(cells),
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                       "language_info": {"name": "python"}, "accelerator": "GPU"},
          "nbformat": 4, "nbformat_minor": 5}
    return nb


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--model", nargs="*", default=list(MODELS))
    a = ap.parse_args()
    akhiran = "_smoke" if a.smoke else ""
    for nama in a.model:
        c = MODELS[nama]
        d = ROOT / "notebooks" / "kaggle" / f"{nama}{akhiran}"
        d.mkdir(parents=True, exist_ok=True)
        f = f"qlora_{nama}{akhiran}.ipynb"
        (d / f).write_text(json.dumps(buat(nama, c, a.smoke), ensure_ascii=False, indent=1), encoding="utf-8")
        slug = f"uas-nlp-qlora-{nama.replace('_', '-')}{'-smoke' if a.smoke else ''}"
        meta = {"id": f"iwayansatya/{slug}", "title": slug.replace("-", " ").title(), "code_file": f,
                "language": "python", "kernel_type": "notebook", "is_private": True, "enable_gpu": True,
                "enable_internet": True, "dataset_sources": [DATASET], "competition_sources": [],
                "kernel_sources": [], "machine_shape": "NvidiaTeslaT4"}
        (d / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
        print("ok", d / f)
