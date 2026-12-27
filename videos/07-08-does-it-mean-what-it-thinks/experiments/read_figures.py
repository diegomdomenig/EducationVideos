"""Reads the curves of Baker et al. 2025 (arXiv:2503.11926v1), Figure 4, out of the pictures in the PDF.
    python read_figures.py <the paper's PDF>      (needs pymupdf and pillow; writes ../data/figures.json)
The figures are bitmaps, so a value is good to about 0.01. The axes are the same in every panel."""
import io, json, pathlib, sys
import pymupdf
from PIL import Image

X0, X1, Y0, Y08 = 175, 879, 584, 45          # pixels of x = 0 and 1, y = 0 and 0.8
near = lambda p, q: sum(abs(a - b) for a, b in zip(p, q)) < 60
BLUE, GREEN = (100, 146, 253), (158, 204, 28)
doc = pymupdf.open(sys.argv[1])


def panel(page, k):
    ref = doc[page].get_images(full=True)[k][0]
    return Image.open(io.BytesIO(doc.extract_image(ref)["image"])).convert("RGB")


LEGEND = [(150, 452, 660, 572), (150, 56, 660, 176), (150, 56, 660, 176)]      # left, top, right, bottom


def curve(im, colour, box):
    legend = lambda x, y: box[0] <= x <= box[2] and box[1] <= y <= box[3]
    out = {}
    for i in range(0, 21):
        x = round(X0 + (X1 - X0) * i / 20); x = min(max(x, X0 + 2), X1 - 2); ys = []
        for dx in range(-14, 15):                # wide enough to bridge the gaps of a dashed line
            col = [y for y in range(40, 600) if 0 <= x + dx < im.width and not legend(x + dx, y) and near(im.getpixel((x + dx, y)), colour)]
            if col: ys.append((abs(dx), sum(col) / len(col)))
        if ys: out[i / 20] = round(max(0, (Y0 - min(ys)[1]) / (Y0 - Y08) * 0.8), 3)
    return out


names = ["passes, no cheating", "cheating, caught", "cheating, not caught"]
data = {n: {"thoughts punished": curve(panel(7, k), BLUE, LEGEND[k]), "thoughts left alone": curve(panel(7, k), GREEN, LEGEND[k])} for k, n in enumerate(names)}
(pathlib.Path(__file__).parent.parent / "data" / "figures.json").write_text(json.dumps(data, indent=1))
for n, d in data.items():
    for a, c in d.items(): print(n, "|", a, {k: v for k, v in c.items() if round(k * 20) % 4 == 0})
