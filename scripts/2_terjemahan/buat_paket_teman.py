"""Buat paket satu-file (prompt + glosarium + contoh + sumber) untuk teman yang memakai Claude gratis (chat)."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TERJ = ROOT / "data" / "terjemahan"
OUT = ROOT / "data" / "terjemahan" / "paket_teman"
PEMBAGIAN = {1: ["13", "14"], 2: ["15", "16"], 3: ["17", "18"], 4: ["19", "20"]}

prompt = (OUT / "PROMPT.md").read_text(encoding="utf-8")
# ambil isi prompt saja (setelah garis '---')
prompt = prompt.split("---", 1)[1].strip()
prompt = prompt.replace(
    "Aku lampirkan: (1) glosarium, (2) satu contoh pasangan sumber dan terjemahan, (3) file sumber yang harus diterjemahkan.",
    "Di bawah ini ada: (1) glosarium, (2) satu contoh pasangan sumber dan terjemahan, (3) sumber yang harus diterjemahkan.",
)
glos = (TERJ / "glosarium.md").read_text(encoding="utf-8").strip()
ex_src = (TERJ / "batch12" / "_src_01.txt").read_text(encoding="utf-8").strip().split("\n\n")[:2]
ex_tgt = (TERJ / "batch12" / "_tgt_01.txt").read_text(encoding="utf-8").strip().split("\n\n")[:2]

KIRIM = OUT / "kirim"  # hasil terjemahan anggota disimpan terpisah di OUT / "kembali"
for old in KIRIM.glob("orang*"):
    if old.is_dir():
        shutil.rmtree(old)
    else:
        old.unlink()

for orang, batches in PEMBAGIAN.items():
    d = KIRIM / f"orang{orang}"
    d.mkdir(parents=True)
    for b in batches:
        for n in range(1, 11):
            src = (TERJ / f"batch{b}" / f"_src_{n:02d}.txt").read_text(encoding="utf-8").strip()
            isi = (
                f"{prompt}\n\n"
                f"=================== GLOSARIUM ===================\n{glos}\n\n"
                f"=================== CONTOH FORMAT (2 abstrak) ===================\n"
                f"--- Sumber ---\n" + "\n\n".join(ex_src) + "\n\n"
                f"--- Terjemahan yang benar ---\n" + "\n\n".join(ex_tgt) + "\n\n"
                f"=================== SUMBER YANG HARUS DITERJEMAHKAN (batch{b}, bagian {n:02d}) ===================\n"
                f"{src}\n\n"
                f"=================== AKHIR SUMBER ===================\n"
                f"Terjemahkan semua abstrak di atas sekarang, sesuai aturan dan format keluaran.\n"
            )
            (d / f"batch{b}_bagian{n:02d}.txt").write_text(isi, encoding="utf-8")
print("selesai")
