"""Read Figures 2 and 3(a) of Bahdanau, Cho & Bengio (arXiv:1409.0473v7) out of the PDF itself, not by eye.
Figure 3(a) is a grey image with one 16x16 block per weight (0 black, 1 white). Figure 2 is four vector lines.
Usage: python experiments/read_figures.py <paper.pdf>      needs pymupdf and numpy; writes data/paper.json"""
import json, pathlib, sys
import numpy as np, pymupdf

doc = pymupdf.open(sys.argv[1])
en = "The agreement on the European Economic Area was signed in August 1992 . <end>".split()
fr = "L' accord sur la zone économique européenne a été signé en août 1992 . <end>".split()
page = doc[5]
xref = min(page.get_image_info(xrefs=True), key=lambda i: (round(i["bbox"][1], -2), i["bbox"][0]))["xref"]  # top left
pix = pymupdf.Pixmap(doc, xref)
grey = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.stride)[:, :pix.w].astype(int)
cells = grey.reshape(len(fr), 16, len(en), 16)
assert (cells.max((1, 3)) == cells.min((1, 3))).all()  # every block is one flat grey
w = cells[:, 0, :, 0] / 255
assert ((w.sum(1) > .95) & (w.sum(1) < 1.01)).all()    # each French word's weights add up to about 1

# Figure 2: axis box in PDF points, read from the gridlines (y: 0 to 30 BLEU) and the tick labels (x: 0 to 60 words)
x0, x60, y0, y30 = 136.0723, 364.5108, 204.9110, 87.0073
names = ["RNNsearch-50", "RNNsearch-30", "RNNenc-50", "RNNenc-30"]  # solid, dotted, dashed, dash-dot, as in the legend
curves = {}
for d in (g for g in doc[4].get_drawings() if len(g["items"]) == 59):
    pts = [d["items"][0][1]] + [i[2] for i in d["items"]]
    dash = d["dashes"].split("]")[0].strip("[ ").split()
    name = names[0] if not dash else names[3] if len(dash) == 4 else names[1] if float(dash[0]) < 1 else names[2]
    curves[name] = [round(30 * (y0 - p.y) / (y0 - y30), 2) for p in pts]
    assert abs(60 * (pts[-1].x - x0) / (x60 - x0) - 59) < .05  # one point per word of length, 0 to 59
json.dump({"source": "arXiv:1409.0473v7, Figures 2 and 3(a), pp. 5-6", "english": en, "french": fr,
           "weights": np.round(w, 3).tolist(), "bleu_by_length_0_to_59": curves},
          open(pathlib.Path(__file__).parent.parent / "data/paper.json", "w"), ensure_ascii=False, indent=1)
for f, r in zip(fr, w): print(f"{f:12}", ", ".join(f"{en[j]} {r[j]:.2f}" for j in np.argsort(-r)[:3]), f"  sum {r.sum():.2f}")
for n, c in curves.items(): print(n, {k: c[k] for k in (10, 20, 30, 37, 40, 50, 59)}, "max", max(c), "at", int(np.argmax(c)))
