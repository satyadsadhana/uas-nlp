"""Buat notebook uji coba QLoRA pada batch01 (100 abstrak), percobaan awal sebelum 5 model.

Keluaran: arsip/uji_coba_batch01/notebook/uji_coba_qlora_batch01.ipynb (tidak dipakai di hasil akhir)."""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "arsip" / "uji_coba_batch01" / "notebook" / "uji_coba_qlora_batch01.ipynb"
cells = []


def md(s):
    cells.append({"cell_type": "markdown", "metadata": {}, "source": s.strip("\n")})


def code(s):
    cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                  "source": s.strip("\n")})


md("""
# Uji Coba Fine-tuning QLoRA: Terjemahan Abstrak Inggris → Indonesia

Uji coba pertama dengan **batch 1 (100 abstrak)** hasil terjemahan guru (Claude Opus 5.5).

Alur notebook:
1. Muat data paralel dan bagi menjadi **80 latih / 20 uji**.
2. **Baseline:** Qwen2.5 tanpa tuning menerjemahkan 20 abstrak uji.
3. **Fine-tuning QLoRA** (model 4-bit + adapter LoRA) dengan 80 abstrak latih.
4. Model hasil tuning menerjemahkan 20 abstrak uji yang sama.
5. Bandingkan **BLEU** dan **chrF** sebelum vs sesudah tuning.

Catatan: data uji di sini **sementara** dan kuncinya dibuat guru, jadi skornya mengukur seberapa dekat model dengan guru. Data uji final memakai abstrak SINTA terjemahan manusia.

**Persiapan Kaggle:** Settings → Accelerator **GPU T4 x2**, Internet **On**. Tambahkan dataset privat berisi `batch01_paralel.csv`.
""")

code("""
# Pakai 1 GPU saja: model 4-bit + Trainer lebih stabil tanpa DataParallel
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

!pip install -q -U peft bitsandbytes sacrebleu accelerate
""")

code("""
import glob, time, random
import numpy as np
import pandas as pd
import torch
import sacrebleu
import transformers
from transformers import (AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig,
                          Trainer, TrainingArguments)
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

print("transformers", transformers.__version__, "| torch", torch.__version__)
print("GPU:", torch.cuda.get_device_name(0))

# ===== Konfigurasi =====
MODEL_ID = "Qwen/Qwen2.5-1.5B-Instruct"   # uji coba cepat; eksperimen final: Qwen/Qwen2.5-3B-Instruct
SEED = 42
N_TEST = 20
EPOCHS = 3
LR = 2e-4
LORA_R = 16
MAX_LEN = 1536        # panjang maksimal token (prompt + terjemahan) saat training
MAX_NEW = 1024        # batas token keluaran saat menerjemahkan
GEN_BATCH = 4

random.seed(SEED); np.random.seed(SEED); torch.manual_seed(SEED)
""")

md("## 1. Data")

code("""
path = glob.glob("/kaggle/input/**/batch01_paralel.csv", recursive=True)[0]
df = pd.read_csv(path)
test = df.sample(N_TEST, random_state=SEED)
train = df.drop(test.index).reset_index(drop=True)
test = test.reset_index(drop=True)
print(f"Total {len(df)} | latih {len(train)} | uji {len(test)}")
df[["id", "tahun", "jurnal", "jumlah_kata"]].head()
""")

md("""
## 2. Preprocessing: format instruksi (chat template)

Setiap pasangan diubah menjadi percakapan: *system* → *user* (instruksi + abstrak Inggris) → *assistant* (terjemahan Indonesia).
Prompt yang sama dipakai untuk baseline dan model hasil tuning supaya perbandingannya adil.
""")

code('''
SYSTEM = "Kamu adalah penerjemah akademik dari bahasa Inggris ke bahasa Indonesia."
INSTR = ("Terjemahkan abstrak ilmiah bidang informatika berikut ke bahasa Indonesia baku dengan ragam ilmiah formal. "
         "Istilah teknis yang lazim dalam bahasa Inggris boleh dipertahankan. "
         "Pertahankan semua angka, singkatan, nama metode, dan nama dataset; desimal ditulis dengan koma. "
         "Keluarkan hanya terjemahannya.\\n\\n")

def pesan(en):
    return [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": INSTR + en}]

tok = AutoTokenizer.from_pretrained(MODEL_ID)
if tok.pad_token is None:
    tok.pad_token = tok.eos_token
END = "<|im_end|>"   # penanda akhir giliran di chat template Qwen

contoh = tok.apply_chat_template(pesan(train.abstrak_en[0]), tokenize=False, add_generation_prompt=True)
print(contoh[:700])

# cek panjang token
pj = [len(tok(tok.apply_chat_template(pesan(r.abstrak_en), tokenize=False, add_generation_prompt=True)
              + r.abstrak_id + END).input_ids) for r in df.itertuples()]
print(f"Panjang token prompt+terjemahan: rata-rata {np.mean(pj):.0f}, maks {max(pj)} (MAX_LEN={MAX_LEN})")
''')

md("## 3. Muat model 4-bit")

code("""
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=torch.float16, bnb_4bit_use_double_quant=True)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, quantization_config=bnb,
                                             device_map={"": 0})
print(f"Memori GPU terpakai: {torch.cuda.memory_allocated()/1e9:.2f} GB")
""")

code('''
@torch.no_grad()
def terjemahkan(model, teks_en, bs=GEN_BATCH):
    model.eval()
    model.config.use_cache = True
    tok.padding_side = "left"
    hasil = []
    for i in range(0, len(teks_en), bs):
        prompts = [tok.apply_chat_template(pesan(t), tokenize=False, add_generation_prompt=True)
                   for t in teks_en[i:i + bs]]
        enc = tok(prompts, return_tensors="pt", padding=True).to(model.device)
        out = model.generate(**enc, max_new_tokens=MAX_NEW, do_sample=False,
                             repetition_penalty=1.05, pad_token_id=tok.pad_token_id)
        hasil += tok.batch_decode(out[:, enc.input_ids.shape[1]:], skip_special_tokens=True)
        print(f"  {min(i + bs, len(teks_en))}/{len(teks_en)}")
    return [h.strip() for h in hasil]

def skor(hyp, ref):
    return {"BLEU": round(sacrebleu.corpus_bleu(hyp, [ref]).score, 2),
            "chrF": round(sacrebleu.corpus_chrf(hyp, [ref]).score, 2)}
''')

md("## 4. Baseline: model sebelum tuning")

code("""
t0 = time.time()
test["pred_baseline"] = terjemahkan(model, test.abstrak_en.tolist())
skor_base = skor(test.pred_baseline.tolist(), test.abstrak_id.tolist())
print(f"Selesai {time.time()-t0:.0f} detik | Baseline:", skor_base)
print("\\nContoh:\\n", test.pred_baseline[0][:800])
""")

md("""
## 5. Fine-tuning QLoRA

Loss hanya dihitung pada bagian terjemahan (token prompt diberi label -100), supaya model belajar *menghasilkan terjemahan*, bukan mengulang prompt.
""")

code('''
def encode(en, idn):
    prompt = tok.apply_chat_template(pesan(en), tokenize=False, add_generation_prompt=True)
    p_ids = tok(prompt, add_special_tokens=False).input_ids
    f_ids = tok(prompt + idn + END, add_special_tokens=False).input_ids[:MAX_LEN]
    labels = [-100] * len(p_ids) + f_ids[len(p_ids):]
    return {"input_ids": f_ids, "labels": labels[:len(f_ids)]}

class DataTerjemahan(torch.utils.data.Dataset):
    def __init__(self, frame):
        self.items = [encode(r.abstrak_en, r.abstrak_id) for r in frame.itertuples()]
    def __len__(self):
        return len(self.items)
    def __getitem__(self, i):
        return self.items[i]

def collate(batch):
    n = max(len(b["input_ids"]) for b in batch)
    ids = [b["input_ids"] + [tok.pad_token_id] * (n - len(b["input_ids"])) for b in batch]
    lab = [b["labels"] + [-100] * (n - len(b["labels"])) for b in batch]
    att = [[1] * len(b["input_ids"]) + [0] * (n - len(b["input_ids"])) for b in batch]
    return {"input_ids": torch.tensor(ids), "labels": torch.tensor(lab), "attention_mask": torch.tensor(att)}

ds_train = DataTerjemahan(train)
print("Contoh latih:", len(ds_train))
''')

code("""
model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)
lora = LoraConfig(r=LORA_R, lora_alpha=2 * LORA_R, lora_dropout=0.05, bias="none", task_type="CAUSAL_LM",
                  target_modules=["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"])
model = get_peft_model(model, lora)
model.config.use_cache = False
model.print_trainable_parameters()

args = TrainingArguments(
    output_dir="/kaggle/working/qlora_batch01",
    per_device_train_batch_size=1,
    gradient_accumulation_steps=4,
    num_train_epochs=EPOCHS,
    learning_rate=LR,
    lr_scheduler_type="cosine",
    warmup_steps=3,
    logging_steps=5,
    fp16=True,
    optim="paged_adamw_8bit",
    save_strategy="no",
    report_to="none",
    seed=SEED,
)
trainer = Trainer(model=model, args=args, train_dataset=ds_train, data_collator=collate)

t0 = time.time()
trainer.train()
print(f"Training selesai {time.time()-t0:.0f} detik")
""")

code("""
import matplotlib.pyplot as plt
log = pd.DataFrame([l for l in trainer.state.log_history if "loss" in l])
plt.figure(figsize=(6, 3.5))
plt.plot(log.step, log.loss, marker="o")
plt.xlabel("step"); plt.ylabel("training loss"); plt.title("Loss QLoRA batch 1")
plt.grid(alpha=.3); plt.tight_layout(); plt.show()
log
""")

md("## 6. Model sesudah tuning")

code("""
tok.padding_side = "left"
t0 = time.time()
test["pred_tuning"] = terjemahkan(model, test.abstrak_en.tolist())
skor_tune = skor(test.pred_tuning.tolist(), test.abstrak_id.tolist())
print(f"Selesai {time.time()-t0:.0f} detik | Sesudah tuning:", skor_tune)
""")

md("## 7. Perbandingan")

code("""
hasil = pd.DataFrame([{"Sistem": f"{MODEL_ID.split('/')[-1]} sebelum tuning", **skor_base},
                      {"Sistem": f"{MODEL_ID.split('/')[-1]} sesudah QLoRA (80 abstrak)", **skor_tune}])
hasil["Selisih BLEU"] = hasil.BLEU - skor_base["BLEU"]
hasil["Selisih chrF"] = hasil.chrF - skor_base["chrF"]
display(hasil)

# skor per abstrak (chrF) untuk melihat sebarannya
test["chrF_base"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(test.pred_baseline, test.abstrak_id)]
test["chrF_tune"] = [sacrebleu.sentence_chrf(h, [r]).score for h, r in zip(test.pred_tuning, test.abstrak_id)]
print(f"Abstrak yang membaik: {(test.chrF_tune > test.chrF_base).sum()} dari {len(test)}")
""")

code('''
i = 0
r = test.iloc[i]
print("=== SUMBER (EN) ===\\n", r.abstrak_en[:900])
print("\\n=== GURU (acuan) ===\\n", r.abstrak_id[:900])
print("\\n=== SEBELUM TUNING ===\\n", r.pred_baseline[:900])
print("\\n=== SESUDAH TUNING ===\\n", r.pred_tuning[:900])
''')

md("## 8. Simpan hasil")

code("""
test[["id", "abstrak_en", "abstrak_id", "pred_baseline", "pred_tuning", "chrF_base", "chrF_tune"]] \\
    .to_csv("/kaggle/working/hasil_uji_batch01.csv", index=False)
hasil.to_csv("/kaggle/working/skor_batch01.csv", index=False)
model.save_pretrained("/kaggle/working/adapter_qlora_batch01")
tok.save_pretrained("/kaggle/working/adapter_qlora_batch01")
print("Tersimpan di /kaggle/working")
""")

nb = {"cells": cells,
      "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}, "accelerator": "GPU"},
      "nbformat": 4, "nbformat_minor": 5}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
print("ok", OUT)
