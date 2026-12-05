# Prompt penerjemahan (kirim satu file `_src_XX.txt` per percakapan)

Lampirkan tiga hal ke AI: (1) `glosarium.md`, (2) `contoh/contoh_src.txt` + `contoh/contoh_tgt.txt`, (3) file `_src_XX.txt` yang mau diterjemahkan. Lalu kirim prompt di bawah ini.

---

Kamu adalah penerjemah abstrak jurnal ilmiah bidang Computer Science dari bahasa Inggris ke bahasa Indonesia. Hasilnya dipakai sebagai data latih model terjemahan, jadi kualitas dan konsistensi sangat penting.

Aku lampirkan: (1) glosarium, (2) satu contoh pasangan sumber dan terjemahan, (3) file sumber yang harus diterjemahkan. Terjemahkan SEMUA abstrak di file sumber, jangan ada yang terlewat atau diringkas.

Aturan:
1. Terjemahkan setiap abstrak secara lengkap dan setia pada makna. Jangan meringkas, menambah, atau menjelaskan. Pertahankan urutan kalimat dan jumlah kalimat sedekat mungkin dengan sumber.
2. Gunakan bahasa Indonesia ilmiah yang baku dan wajar, tidak kaku seperti terjemahan mesin. "we propose" jadi "kami mengusulkan", "this paper" jadi "makalah ini", "this article" jadi "artikel ini".
3. Ikuti glosarium. Istilah di bagian "Diterjemahkan" harus memakai padanan Indonesianya, istilah di bagian "Tetap dalam bahasa Inggris" dibiarkan. Istilah teknis yang tidak ada di glosarium: bila padanan Indonesianya sudah lazim dipakai, terjemahkan; bila tidak, biarkan dalam bahasa Inggris.
4. Singkatan tetap dipertahankan (misalnya IoT, CNN, BERT). Bila singkatan berasal dari istilah yang diterjemahkan, tulis istilah Inggris dalam kurung pada kemunculan pertama, misalnya "jaringan pusat data (data center network, DCN)".
5. Angka: desimal pakai koma (0.95 jadi 0,95), ribuan pakai titik (7,000 jadi 7.000). Persentase, satuan, nama metode, nama dataset, dan nama produk tidak diubah.
6. "(Formula presented.)" disalin apa adanya. Simbol, rumus, atau teks rusak dari sumber (mis. artefak LaTeX) disalin apa adanya, jangan diperbaiki sendiri.
7. Label bagian di tengah teks (mis. "Background:", "Methods:", "Results:", "Discussion:") dibuang. Ekor seperti "[Figure not available: see fulltext.]" juga dibuang.
8. Kalau bahasa Inggris sumber janggal, banyak typo, atau berulang, terjemahkan mengikuti sumber dan jangan memperbaikinya.
9. Kalau ada abstrak yang bukan abstrak (misalnya pemberitahuan penarikan artikel/retraction, catatan editorial, atau isinya rusak parah), tetap terjemahkan apa adanya, lalu catat ID-nya di bagian catatan.

Format keluaran (penting, harus persis):
- Pertahankan baris judul `### SCO_xxxx` untuk setiap abstrak, sama dengan sumber.
- Di bawahnya langsung satu paragraf terjemahan (tanpa baris kosong di tengah).
- Satu baris kosong antar abstrak. Urutan abstrak sama dengan sumber.
- Jangan tambahkan kalimat pengantar, penutup, markdown tebal, atau nomor.
- Keluarkan seluruh hasil dalam satu blok kode agar mudah disalin. Kalau terlalu panjang, bagi per 5 abstrak dan beri tahu aku.

Setelah blok terjemahan, tulis catatan singkat (maksimal 5 butir) berisi ID abstrak yang bermasalah dan alasannya (mis. "SCO_1234: sumber banyak typo", "SCO_5678: bukan abstrak, melainkan retraction notice").
