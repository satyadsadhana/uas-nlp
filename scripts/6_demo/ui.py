# Tampilan web demo. Satu sumber untuk pratinjau lokal (pratinjau.py) dan notebook Kaggle
# (isi berkas ini disalin ke notebook oleh buat_notebook_demo.py).
import difflib
import html
import time

import gradio as gr
import sacrebleu

MAKS_TOKEN = 900   # abstrak tes terpanjang 384 kata

# Skor 200 abstrak tes SINTA 2, disalin dari hasil/RINGKASAN_UJI200.md
SKOR = """
| Model | BLEU sebelum | BLEU sesudah | chrF sebelum | chrF sesudah | ROUGE-L sesudah |
|---|---|---|---|---|---|
| **Gemma 4 E4B** (dipakai di demo) | 44,56 | **50,96** | 75,67 | **76,90** | **74,96** |
| Sahabat-AI 8B | 45,47 | 50,81 | 73,39 | 76,72 | 74,83 |
| Qwen3.5-4B | 42,46 | 50,37 | 72,68 | 76,54 | 74,59 |
| Cendol-LLaMA2-7B | 0,15 | 46,81 | 10,70 | 74,59 | 72,10 |
| mT5-XL | 0,35 | 43,87 | 7,44 | 72,30 | 68,97 |
"""

CATATAN_SKOR = """
**Cara membaca**
- Acuan tes adalah abstrak bahasa Indonesia tulisan penulis jurnalnya sendiri.
- Gemma dan Sahabat-AI **tidak berbeda signifikan** (bootstrap berpasangan, 2.000 sampel ulang, interval 95%).
- Gemma signifikan di atas Qwen, tetapi selisihnya tipis (0,59 BLEU).
- Skor awal Cendol dan mT5 mendekati nol karena sebelum tuning keduanya belum bisa menerjemahkan.
"""

TENTANG = """
### Alur proyek
1. **Korpus latih:** 2.000 abstrak Scopus bidang Computer Science (2022–2025).
2. **Distilasi:** abstrak diterjemahkan oleh LLM guru (Claude), lalu divalidasi ahli bahasa Inggris.
   Dibagi 1.800 data latih dan 200 data validasi.
3. **Fine-tuning:** lima model dilatih dengan QLoRA 4-bit (NF4), 2 epoch, GPU T4 Kaggle.
4. **Pengujian:** 200 abstrak jurnal SINTA 2 dwibahasa (JTIIK, JNTETI, RESTI).

### Model di demo ini
`google/gemma-4-E4B-it` dengan adapter QLoRA. "Sebelum tuning" berarti model yang sama dengan adapter dimatikan.
"""

ANGGOTA = """
### Kelompok 9
Zahwa Mayriska Alifia, Andi Marcella Caya, I Wayan Satya Dharma Sadhana, Hasna Salsabila,
Marcellius Billy Navyantama.
"""

HURUF = '-apple-system, BlinkMacSystemFont, "Segoe UI Variable Text", "Segoe UI", system-ui, sans-serif'

# butiran pasir: derau SVG yang hanya menyisakan bintik biru, supaya latar putih tidak menjadi kelabu
PASIR = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E"
         "%3Cfilter id='p'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3' stitchTiles='stitch'/%3E"
         "%3CfeColorMatrix values='0 0 0 0 .16  0 0 0 0 .28  0 0 0 0 .56  3.2 0 0 0 -1.6'/%3E%3C/filter%3E"
         "%3Crect width='240' height='240' filter='url(%23p)' opacity='.85'/%3E%3C/svg%3E")

TOPENG = ("radial-gradient(60% 65% at 0% 100%, #000 10%, transparent 70%),"
          "radial-gradient(55% 60% at 100% 100%, #000 10%, transparent 70%),"
          "radial-gradient(48% 52% at 100% 0%, #000 10%, transparent 70%),"
          "radial-gradient(34% 34% at 0% 0%, rgba(0,0,0,.7), transparent 70%)")

CSS = """
:root, .dark { color-scheme: light; }
/* latar putih dengan gradasi biru langit di pojok */
body, gradio-app {
  background:
    radial-gradient(circle 220px at 16% 76%, rgba(91, 141, 239, .24) 0 45%, transparent 76%),
    radial-gradient(circle 170px at 51% 15%, rgba(139, 143, 232, .19) 0 45%, transparent 76%),
    radial-gradient(circle 240px at 85% 52%, rgba(112, 196, 245, .23) 0 45%, transparent 76%),
    radial-gradient(75% 75% at 0% 100%, rgba(91, 141, 239, .78), transparent 72%),
    radial-gradient(70% 70% at 100% 100%, rgba(139, 143, 232, .72), transparent 72%),
    radial-gradient(60% 60% at 100% 0%, rgba(142, 205, 245, .75), transparent 72%),
    radial-gradient(45% 40% at 0% 0%, rgba(186, 224, 250, .55), transparent 75%),
    #ffffff !important;
  background-attachment: fixed !important;
}
/* butiran pasir hanya di pojok: lapisan derau yang dipotong topeng mengikuti bentuk gradasi */
gradio-app::before {
  content: ""; position: fixed; inset: 0; pointer-events: none; background: url("PASIR");
  -webkit-mask-image: TOPENG; mask-image: TOPENG;
}
.gradio-container { position: relative; z-index: 1; }
.gradio-container { width: 100% !important; max-width: 1280px !important; margin: 0 auto !important;
                    padding: 0 24px 8px !important; background: transparent !important; }
/* wadah Gradio memakai overflow hidden, yang mematikan navigasi sticky */
.gradio-container { overflow: visible !important; }
gradio-app { overflow-x: clip; }
.gradio-container main { max-width: 1280px !important; width: 100%; padding: 0 !important; }

/* huruf sistem perangkat; --pegas adalah kurva tanpa pantulan, mirip pegas teredam penuh */
.gradio-container {
  --font: HURUF; font-family: HURUF; font-optical-sizing: auto;
  --pegas: cubic-bezier(.22, 1, .36, 1);
  --kaca: linear-gradient(135deg, rgba(255, 255, 255, .56), rgba(255, 255, 255, .24) 45%, rgba(255, 255, 255, .40));
  --buram: blur(7px) saturate(190%) brightness(1.03);
  --tepi: 1px solid rgba(255, 255, 255, .72);
  --bayang: inset 1.5px 1.5px 1px rgba(255, 255, 255, .95), inset -1.5px -1.5px 1px rgba(255, 255, 255, .72),
            inset 0 0 22px rgba(255, 255, 255, .55), 0 0 0 1px rgba(40, 70, 130, .10), 0 18px 44px rgba(40, 70, 130, .18);
}

/* navigasi menempel di atas; tabnya berbentuk segmented control */
.tab-wrapper { position: sticky; top: 0; z-index: 20; align-items: center; justify-content: flex-start; min-height: 56px;
               border: 0 !important; padding: 0 !important; overflow: visible !important; }
.tab-wrapper::before { content: "◆  Kelompok 9"; font-weight: 700; font-size: 1.12rem; letter-spacing: -.015em;
                       color: #101a35; margin-right: 56px; white-space: nowrap; }
/* tepi gulir: lapisan buram baru muncul ketika isi halaman lewat di bawah navigasi */
.tab-wrapper::after { content: ""; position: absolute; z-index: -1; top: 0; bottom: -14px; pointer-events: none;
  left: calc(50% - 50vw); right: calc(50% - 50vw); opacity: 0;
  background: linear-gradient(rgba(255, 255, 255, .88), rgba(255, 255, 255, .55));
  -webkit-backdrop-filter: blur(18px) saturate(180%); backdrop-filter: blur(18px) saturate(180%);
  -webkit-mask-image: linear-gradient(#000 70%, transparent); mask-image: linear-gradient(#000 70%, transparent); }
/* Gradio membuang blok @supports, jadi tanpa penjagaan: peramban tanpa scroll() langsung ke keadaan akhir */
.tab-wrapper::after { animation: tepi linear both; animation-timeline: scroll(root); animation-range: 0 48px; }
@keyframes tepi { to { opacity: 1; } }
.tab-container::after { display: none !important; }
.tab-container[role="tablist"] { flex: 0 0 auto !important; width: auto !important; height: auto !important; gap: 2px;
                                 padding: 3px; border-radius: 99px; position: relative; background: rgba(40, 70, 130, .11);
                                 box-shadow: inset 1px 1px 1px rgba(255, 255, 255, .9), inset -1px -1px 1px rgba(255, 255, 255, .6),
                                             0 0 0 1px rgba(40, 70, 130, .12), 0 8px 20px rgba(40, 70, 130, .12); }
/* tetesan kaca yang meluncur ke tab terpilih */
.tetes { position: absolute; z-index: 0; top: 3px; bottom: 3px; left: 0; width: 0; border-radius: 99px; pointer-events: none;
         background: linear-gradient(180deg, rgba(255, 255, 255, .98), rgba(255, 255, 255, .72));
         box-shadow: inset 0 -2px 5px rgba(91, 141, 239, .22), 0 2px 8px rgba(20, 28, 46, .18);
         transition: transform .45s cubic-bezier(.3, 1.25, .5, 1), width .45s cubic-bezier(.3, 1.25, .5, 1); }
.tab-container.cair button { position: relative; z-index: 1; }
.tab-container.cair button.selected { background: transparent !important; box-shadow: none !important; }
.tab-container button { color: #1f2b47 !important; font-weight: 500 !important; border: 0 !important; height: auto !important;
                        min-height: 32px; background: transparent !important; border-radius: 99px !important;
                        padding: 4px 16px !important; }
.tab-container button.selected { color: #101a35 !important; font-weight: 600 !important; background: #ffffff !important;
                                 box-shadow: 0 1px 4px rgba(20, 28, 46, .18); }
.tab-container button.selected::after { display: none !important; }
.tab-container button:focus-visible { outline: 2px solid #2b4fa8 !important; outline-offset: 1px; }
.tabitem { padding: 0 !important; }

/* bahan kaca. Pada .kartu lapisan buramnya dipasang di ::before: backdrop-filter pada kartunya sendiri
   akan menggeser daftar dropdown yang berposisi fixed */
.kartu { position: relative; border: 0 !important; background: transparent !important; border-radius: 22px;
         padding: 14px !important; gap: 8px !important; }
.kartu::before { content: ""; position: absolute; inset: 0; z-index: -1; border-radius: inherit; }
.kartu::before, .pratinjau, .halaman, #skor, .banding > div, .ringkas, .lipat {
  background: var(--kaca) !important; border: var(--tepi) !important; box-shadow: var(--bayang);
  -webkit-backdrop-filter: var(--buram); backdrop-filter: var(--lensa,) var(--buram); }
/* teks panjang butuh alas sedikit lebih padat */
.banding > div, .halaman { background: linear-gradient(135deg, rgba(255, 255, 255, .72), rgba(255, 255, 255, .52)) !important; }
.kartu .block, .kartu .form { background: transparent !important; border: 0 !important; box-shadow: none !important; }
/* kolom isian tetap padat dan bertepi: kaca terang di atas kaca terang tidak terbaca */
.kartu textarea, .kartu .wrap:has(.wrap-inner) { background: rgba(255, 255, 255, .92) !important; border-radius: 12px !important;
  box-shadow: inset 0 0 0 1px rgba(40, 70, 130, .17) !important; }
.kartu ul.options { background: #ffffff !important; border-radius: 12px; box-shadow: var(--bayang); }
.kartu textarea:focus, .kartu .wrap:has(.wrap-inner):focus-within { box-shadow: inset 0 0 0 2px #2b4fa8 !important; }

.pratinjau { border-radius: 12px; padding: 5px 14px !important; font-size: .9rem; min-height: 0 !important; }
.pratinjau .prose, .pratinjau .md { min-height: 0 !important; }
.pratinjau blockquote { margin: 0 !important; border: 0; padding: 0; }
.pratinjau p { margin: 0; }
/* Gradio memasang elem_classes dua kali (blok dan isinya) */
.prose.pratinjau, .prose.halaman { background: none !important; border: 0 !important; box-shadow: none !important;
  -webkit-backdrop-filter: none; backdrop-filter: none; padding: 0 !important; margin: 0 !important; }

#sumber textarea { height: clamp(170px, calc(100vh - 512px), 520px) !important; }
#hasil textarea { height: clamp(250px, calc(100vh - 412px), 620px) !important; }
textarea { font-size: 1.02rem !important; line-height: 1.6 !important; }
.kecil { min-height: 0 !important; }
.kecil p { margin: 0; font-size: .9rem; letter-spacing: .004em; color: #46557a; }
.aksi { align-items: center !important; gap: 12px !important; flex-wrap: nowrap !important; }
.aksi .form { flex: 1 1 auto !important; min-width: 0 !important; }
.aksi button.primary { flex: 0 0 170px !important; }
button.primary { border-radius: 99px !important; font-weight: 600 !important; letter-spacing: -.005em;
  background: linear-gradient(180deg, rgba(255, 255, 255, .24), rgba(255, 255, 255, 0) 52%), #2b4fa8 !important;
  box-shadow: inset 1px 1px 1px rgba(255, 255, 255, .65), inset -1px -1px 1px rgba(255, 255, 255, .30),
              inset 0 -6px 12px rgba(139, 200, 255, .28), 0 10px 22px rgba(30, 56, 130, .34) !important; }
button.primary:hover { background: linear-gradient(180deg, rgba(255, 255, 255, .24), rgba(255, 255, 255, 0) 52%), #23418c !important; }
button.primary:focus-visible { outline: 3px solid #101a35 !important; outline-offset: 2px; }

/* umpan balik seketika saat ditekan, lalu kembali dengan halus saat dilepas */
button, .aksi label { transition: transform .35s var(--pegas), background-color .2s ease, box-shadow .2s ease; }
button:active:not(:disabled), .aksi label:active { transform: scale(.97); transition-duration: .08s; }

.lipat { border-radius: 16px !important; }
.lipat .block { background: transparent !important; border: 0 !important; }
.halaman { max-width: 980px; margin: 8px auto 0 !important; border-radius: 22px; padding: 24px 30px !important; }
.halaman h3 { font-weight: 600; font-size: 1.6rem; line-height: 1.15; letter-spacing: -.022em; }
#banding:not(:has(.banding)), #skor:not(:has(table)) { display: none; }
#skor { border-radius: 18px; padding: 14px 20px !important; }

.banding { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.banding > div { border-radius: 20px; padding: 18px 20px; }
.banding h4 { margin: 0 0 8px; font-weight: 600; font-size: 1.15rem; letter-spacing: -.014em; color: #101a35; }
.banding p { margin: 0; font-size: 1.02rem; line-height: 1.75; color: #141c2e; }
.banding del { background: #fbe0d6; color: #8f2f0c; text-decoration: line-through; border-radius: 4px; padding: 0 2px; }
.banding ins { background: #d5efe6; color: #0d5445; text-decoration: none; border-radius: 4px; padding: 0 2px; }
.ringkas { display: inline-block; border-radius: 99px; padding: 4px 14px; color: #1f2b47; margin: 0 0 10px; }

/* hasil muncul seperti bahan yang mengendap: membesar sedikit sambil menajam */
.ringkas, .banding > div, #skor table { animation: wujud .5s var(--pegas) backwards; }
@keyframes wujud { from { opacity: 0; transform: translateY(10px) scale(.98); filter: blur(8px); } }
@keyframes pudar { from { opacity: 0; } }

@media (max-width: 800px) {
  .banding { grid-template-columns: 1fr; }
  .tab-wrapper { flex-wrap: wrap; height: auto !important; row-gap: 6px; padding: 8px 0 !important; }
  .tab-wrapper::before { flex-basis: 100%; margin-right: 0; }
  .tab-container button { padding: 4px 9px !important; font-size: .9rem !important; }
  .aksi { flex-wrap: wrap !important; }
  .aksi button.primary { flex: 1 1 100% !important; }
}
@media (prefers-reduced-motion: reduce) {
  .ringkas, .banding > div, #skor table { animation: pudar .2s ease backwards; }
  button, .aksi label { transition: opacity .1s ease; }
  .tetes { transition: none; }
  button:active:not(:disabled), .aksi label:active { transform: none; opacity: .75; }
}
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .kartu::before, .pratinjau, .halaman, #skor, .banding > div, .ringkas, .lipat, .tab-wrapper::after {
    background: #ffffff !important; -webkit-backdrop-filter: none; backdrop-filter: none; }
}
@media (prefers-contrast: more) {
  .kartu::before, .pratinjau, .halaman, #skor, .banding > div, .ringkas, .lipat { border: 1px solid #46557a !important; }
}
""".replace("HURUF", HURUF).replace("PASIR", PASIR).replace("TOPENG", TOPENG)

# Pembiasan tepi seperti lensa: untuk tiap panel kaca dibuat peta geser seukuran panel, dipakai lewat
# backdrop-filter url(). Hanya Chromium (Chrome, Edge) yang mendukungnya; peramban lain tetap dapat kaca buram.
JS = """
() => {
  const NS = 'http://www.w3.org/2000/svg';
  const SASARAN = '.kartu, .pratinjau:not(.prose), .halaman:not(.prose), #skor, .banding > div, .ringkas, .lipat';
  const svg = document.createElementNS(NS, 'svg');
  svg.setAttribute('width', '0'); svg.setAttribute('height', '0'); svg.setAttribute('aria-hidden', 'true');
  svg.style.position = 'absolute';
  document.body.appendChild(svg);
  const dipantau = new Set();
  let nomor = 0;

  // merah = geser mendatar, hijau = geser tegak, 128 = diam. Makin dekat tepi, makin kuat menarik isi dari dalam
  function peta(w, h, r, tepi) {
    const k = document.createElement('canvas');
    k.width = w; k.height = h;
    const x = k.getContext('2d'), img = x.createImageData(w, h), d = img.data;
    for (let j = 0; j < h; j++) {
      for (let i = 0; i < w; i++) {
        const px = i + .5 - w / 2, py = j + .5 - h / 2;
        const qx = Math.abs(px) - (w / 2 - r), qy = Math.abs(py) - (h / 2 - r);
        let jarak, nx = 0, ny = 0;
        if (qx > 0 && qy > 0) { const l = Math.hypot(qx, qy); jarak = r - l; nx = qx / l; ny = qy / l; }
        else if (qx > qy) { jarak = r - qx; nx = 1; }
        else { jarak = r - qy; ny = 1; }
        const t = Math.max(0, 1 - Math.max(0, jarak) / tepi), o = (j * w + i) * 4;
        d[o] = 128 - Math.sign(px) * nx * t * t * 127;
        d[o + 1] = 128 - Math.sign(py) * ny * t * t * 127;
        d[o + 2] = 128; d[o + 3] = 255;
      }
    }
    x.putImageData(img, 0, 0);
    return k.toDataURL();
  }

  function lensa(el) {
    const w = el.offsetWidth, h = el.offsetHeight, ukuran = w + 'x' + h;
    if (!w || !h || el._ukuran === ukuran) return;
    el._ukuran = ukuran;
    if (!el._filter) {
      el._filter = document.createElementNS(NS, 'filter');
      el._filter.id = 'lensa' + (++nomor);
      el._filter.setAttribute('filterUnits', 'userSpaceOnUse');
      el._filter.setAttribute('color-interpolation-filters', 'sRGB');
      svg.appendChild(el._filter);
    }
    const f = el._filter, tepi = Math.min(36, h / 2, w / 2);
    const r = Math.min(parseFloat(getComputedStyle(el).borderTopLeftRadius) || 16, w / 2, h / 2);
    f.setAttribute('x', 0); f.setAttribute('y', 0); f.setAttribute('width', w); f.setAttribute('height', h);
    f.innerHTML = '<feImage href="' + peta(w, h, r, tepi) + '" x="0" y="0" width="' + w + '" height="' + h +
      '" preserveAspectRatio="none" result="peta"/><feDisplacementMap in="SourceGraphic" in2="peta" scale="' +
      (tepi * 1.8) + '" xChannelSelector="R" yChannelSelector="G"/>';
    el.style.setProperty('--lensa', 'url(#' + f.id + ')');
  }

  function geser() {
    const t = document.querySelector('.tab-container[role="tablist"]');
    if (!t) return;
    let tetes = t.querySelector('.tetes');
    if (!tetes) {
      tetes = document.createElement('span');
      tetes.className = 'tetes';
      tetes.setAttribute('aria-hidden', 'true');
      t.appendChild(tetes);
      t.classList.add('cair');
    }
    const pilih = t.querySelector('button.selected');
    if (!pilih || !pilih.offsetWidth) return;
    tetes.style.width = pilih.offsetWidth + 'px';
    tetes.style.transform = 'translateX(' + pilih.offsetLeft + 'px)';
  }

  const ukur = new ResizeObserver(daftar => daftar.forEach(e => lensa(e.target)));
  function pasang() {
    if (window.chrome) {
      document.querySelectorAll(SASARAN).forEach(el => {
        if (!dipantau.has(el)) { dipantau.add(el); ukur.observe(el); }
      });
      dipantau.forEach(el => {
        if (!el.isConnected) { ukur.unobserve(el); if (el._filter) el._filter.remove(); dipantau.delete(el); }
      });
    }
    geser();
  }
  new MutationObserver(pasang).observe(document.body,
    { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  window.addEventListener('resize', geser);
  document.fonts.ready.then(geser);
  pasang();
}
"""

TEMA = gr.themes.Base(
    primary_hue="blue", neutral_hue="slate", text_size="lg",
    font=["Segoe UI Variable Text", "Segoe UI", "system-ui", "sans-serif"], font_mono=["Consolas", "monospace"],
).set(
    body_background_fill="#ffffff", body_text_color="#141c2e", body_text_color_subdued="#46557a",
    background_fill_primary="#ffffff", background_fill_secondary="#f4f7fc",
    block_background_fill="#ffffff", block_border_color="#e0e8f5", block_radius="12px",
    block_label_background_fill="transparent", block_title_background_fill="transparent",
    block_title_text_color="#101a35", block_title_text_weight="600", block_info_text_color="#46557a",
    border_color_primary="#e0e8f5", color_accent="#2b4fa8", color_accent_soft="#dde8fc",
    input_background_fill="#ffffff", input_border_color="#d8e2f2", input_border_color_focus="#2b4fa8",
    input_placeholder_color="#5f6b86",
    button_primary_background_fill="#2b4fa8", button_primary_background_fill_hover="#23418c",
    button_primary_text_color="#ffffff", button_primary_border_color="#2b4fa8",
    checkbox_background_color_selected="#2b4fa8", checkbox_border_color_selected="#2b4fa8",
    checkbox_border_color_focus="#2b4fa8",
)

# halaman selalu terang, walaupun laptop memakai mode gelap: samakan semua nilai mode gelap dengan mode terang
for _nama in [n for n in vars(TEMA) if n.endswith("_dark")]:
    setattr(TEMA, _nama, getattr(TEMA, _nama[:-len("_dark")], getattr(TEMA, _nama)))

TAMPILAN = dict(theme=TEMA, css=CSS, js=JS, footer_links=[])


def sorot(sebelum, sesudah):
    """Dua panel HTML dengan kata yang berbeda disorot."""
    a, b = sebelum.split(), sesudah.split()
    kiri, kanan, ubah = [], [], 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        x, y = html.escape(" ".join(a[i1:i2])), html.escape(" ".join(b[j1:j2]))
        if op == "equal":
            kiri.append(x)
            kanan.append(y)
            continue
        ubah += 1
        if x:
            kiri.append(f"<del>{x}</del>")
        if y:
            kanan.append(f"<ins>{y}</ins>")
    ringkas = f"{ubah} bagian berbeda. Merah: hanya ada sebelum tuning. Hijau: hanya ada sesudah tuning."
    if not ubah:
        ringkas = "Kedua terjemahan sama persis."
    return (f'<p class="ringkas">{ringkas}</p><div class="banding">'
            f'<div><h4>Sebelum tuning</h4><p>{" ".join(kiri)}</p></div>'
            f'<div><h4>Sesudah tuning</h4><p>{" ".join(kanan)}</p></div></div>')


def tabel_chrf(acuan, sesudah, sebelum):
    def nilai(teks):
        return f"{sacrebleu.sentence_chrf(teks, [acuan]).score:.2f}".replace(".", ",")

    baris = ["| Terjemahan | chrF terhadap tulisan penulis |", "|---|---|"]
    if sebelum:
        baris.append(f"| Sebelum tuning | {nilai(sebelum)} |")
    baris.append(f"| Sesudah tuning | {nilai(sesudah)} |")
    baris.append("")
    baris.append("Skor satu abstrak hanya mengukur kemiripan teks dengan tulisan penulis, bukan benar atau salahnya.")
    return "\n".join(baris)


def buat_demo(terjemahkan_stream, jumlah_token, uji, banner=None):
    """terjemahkan_stream(en, pakai_adapter) menghasilkan teks bertahap; uji berindeks id."""

    def hitung_kata(teks):
        return f"{len((teks or '').split())} kata"

    def kosongkan():
        return "", "", "", ""

    def isi_contoh(id_):
        return (uji.abstrak_en[id_], uji.abstrak_id[id_], *kosongkan())

    def ubah_manual():
        # teks diubah sendiri: contoh, acuan, dan hasil lama tidak berlaku lagi
        return (gr.update(value=None), "", *kosongkan())

    def jalankan(en, bandingkan, acuan):
        en = (en or "").strip()
        if not en:
            raise gr.Error("Isi dulu abstrak berbahasa Inggris.")
        if jumlah_token(en) > MAKS_TOKEN:
            raise gr.Error("Teks terlalu panjang. Masukkan satu abstrak saja.")
        t0 = time.time()
        sesudah = sebelum = ""

        def lama():
            return f"{time.time() - t0:.0f} detik"

        yield "", "", "", "Model sedang menerjemahkan..."
        for sesudah in terjemahkan_stream(en, True):
            yield sesudah, "", "", f"Menerjemahkan dengan model hasil tuning... {lama()}"
        if bandingkan:
            for sebelum in terjemahkan_stream(en, False):
                yield sesudah, "", "", f"Menerjemahkan dengan model sebelum tuning... {lama()}"
        banding = sorot(sebelum, sesudah) if bandingkan else ""
        skor = tabel_chrf(acuan, sesudah, sebelum) if acuan else ""
        yield sesudah, banding, skor, f"Selesai dalam {lama()}."

    with gr.Blocks(title="Penerjemah Abstrak Informatika") as demo:
        with gr.Tab("Terjemahkan"):
            if banner:
                gr.Markdown(banner, elem_classes="pratinjau")
            with gr.Row(equal_height=True):
                with gr.Column(elem_classes="kartu"):
                    contoh = gr.Dropdown(choices=list(uji.index), value=None,
                                         label="Contoh dari data tes jurnal SINTA (opsional)")
                    sumber = gr.Textbox(label="Abstrak bahasa Inggris", lines=9, max_lines=9, elem_id="sumber",
                                        placeholder="Tempel abstrak di sini, atau pilih contoh di atas.")
                    kata = gr.Markdown("0 kata", elem_classes="kecil")
                    with gr.Row(elem_classes="aksi"):
                        bandingkan = gr.Checkbox(value=True, label="Bandingkan sebelum tuning (waktu ±2x)",
                                                 container=False)
                        tombol = gr.Button("Terjemahkan", variant="primary", size="lg")
                with gr.Column(elem_classes="kartu"):
                    hasil = gr.Textbox(label="Terjemahan bahasa Indonesia", lines=14, max_lines=14, elem_id="hasil",
                                       buttons=["copy"])
                    status = gr.Markdown(elem_classes="kecil")
            banding = gr.HTML(elem_id="banding")
            skor = gr.Markdown(elem_id="skor")
            with gr.Accordion("Terjemahan tulisan penulis (hanya untuk contoh data tes)", open=False,
                              elem_classes="lipat"):
                acuan = gr.Textbox(show_label=False, lines=6, interactive=False)

        with gr.Tab("Hasil Evaluasi"):
            gr.Markdown("### Skor lima model pada 200 abstrak tes\n" + SKOR + CATATAN_SKOR,
                        elem_classes="halaman")

        with gr.Tab("Tentang"):
            gr.Markdown(TENTANG + ANGGOTA, elem_classes="halaman")

        keluaran = [hasil, banding, skor, status]
        contoh.input(isi_contoh, contoh, [sumber, acuan, *keluaran])
        sumber.input(ubah_manual, None, [contoh, acuan, *keluaran])
        sumber.change(hitung_kata, sumber, kata)
        tombol.click(jalankan, [sumber, bandingkan, acuan], keluaran,
                     concurrency_limit=1, show_progress="hidden")
    return demo
