import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "transformers", "peft", "accelerate", "bitsandbytes", "sentencepiece"], check=True)
import time, torch, pandas as pd, glob
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
M = "GoToCompany/llama3-8b-cpt-sahabatai-v1-instruct"
tok = AutoTokenizer.from_pretrained(M)
print("pad:", tok.pad_token, tok.pad_token_id, "eos:", tok.eos_token, tok.eos_token_id)
val = pd.read_csv(glob.glob("/kaggle/input/**/val.csv", recursive=True)[0])
for dt in (torch.float16, torch.bfloat16):
    bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4", bnb_4bit_compute_dtype=dt, bnb_4bit_use_double_quant=True)
    t0 = time.time()
    model = AutoModelForCausalLM.from_pretrained(M, quantization_config=bnb, dtype=dt, device_map={"": 0})
    print(dt, "load", round(time.time()-t0), "s; gen_config:", model.generation_config, flush=True)
    model.eval()
    msgs = [[{"role": "user", "content": "Terjemahkan ke bahasa Indonesia:\n" + a}] for a in val.abstrak_en[:4]]
    txt = [tok.apply_chat_template(m, tokenize=False, add_generation_prompt=True) for m in msgs]
    tok.padding_side = "left"
    if tok.pad_token is None: tok.pad_token = tok.eos_token
    for bs, uc in ((1, True), (4, True), (4, False)):
        enc = tok(txt[:bs], return_tensors="pt", padding=True, add_special_tokens=False).to("cuda")
        torch.cuda.synchronize(); t0 = time.time()
        with torch.no_grad():
            out = model.generate(**enc, max_new_tokens=64, min_new_tokens=64, do_sample=False, use_cache=uc,
                                 repetition_penalty=1.05, pad_token_id=tok.pad_token_id)
        torch.cuda.synchronize(); dtm = time.time() - t0
        print(f"RESULT {dt} bs={bs} use_cache={uc}: {dtm:.1f}s untuk 64 token -> {dtm/64:.2f} s/langkah, input {enc.input_ids.shape}", flush=True)
    del model; torch.cuda.empty_cache()
