# Rencana Prototype Website Penerjemah

Disimpan 16 November 2026. Belum dikerjakan; dikerjakan setelah model final siap. Bisa dimulai lebih awal memakai model batch 1.

## Keputusan
- Website dijalankan **lokal di laptop**, untuk demo. Kalau perlu link publik, pakai **ngrok**.
- Laptop: RAM 16 GB, RTX 3050 Ti (VRAM 4 GB). Model GGUF 4-bit muat di GPU: 1.5B ±1 GB (±5–10 detik per abstrak), 3B ±2 GB (±10–20 detik per abstrak).

## Susunan
```
Browser (kamu / dosen via link ngrok)
      ↓
Website: FastAPI + halaman HTML (kotak abstrak EN, tombol Terjemahkan, hasil muncul bertahap)
      ↓
Ollama (localhost:11434) menjalankan model .gguf di GPU
      ↓
Qwen2.5 hasil fine-tuning
```

## Langkah
1. **Kaggle:** tambah cell untuk merge adapter LoRA ke model dasar (dimuat fp16, bukan 4-bit), lalu konversi ke GGUF Q4_K_M dengan llama.cpp, lalu download file `.gguf`.
2. **Laptop:** install Ollama, buat model dari GGUF dengan Modelfile. System prompt dan instruksinya harus sama persis dengan saat training, dan temperature diset 0.
3. **Website** di `UAS/prototype/`: FastAPI dengan endpoint streaming ke Ollama, plus satu halaman HTML.
4. **ngrok:** `ngrok http <port website>`. Hanya port website yang dibuka, port Ollama tidak. Versi gratis: pengunjung melihat halaman peringatan sekali, dan link berubah tiap kali dijalankan ulang kecuali memakai domain statis gratis.

## Catatan
- Mengganti model cukup dengan mengganti file `.gguf`; website tidak perlu diubah.
- Lisensi: Qwen2.5-1.5B Apache 2.0; Qwen2.5-3B lisensi riset Qwen (non-komersial). Sebutkan di laporan.
- Fitur opsional nanti: interpretasi angka di abstrak.
