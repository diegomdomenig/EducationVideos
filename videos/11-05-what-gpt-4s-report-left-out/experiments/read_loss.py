"""Read Figure 1 of the GPT-4 Technical Report (arXiv:2303.08774v6, p. 3) out of the vector drawing in the PDF.

    python experiments/read_loss.py path/to/2303.08774v6.pdf     (needs pymupdf)

Writes data/loss.json. Compute is a fraction of GPT-4's, as in the figure; the report never says what "1" stands for.
"""
import json, pathlib, sys
import pymupdf

page = pymupdf.open(sys.argv[1])[2]
draw = [g for g in page.get_drawings() if 120 < g["rect"].y0 < 300 and g["rect"].y1 < 300]
grid = sorted({round(g["rect"].y0, 2) for g in draw if g["rect"].height < .01 and g["rect"].width > 200}, reverse=True)
per_bit = (grid[0] - grid[-1]) / (len(grid) - 1)                      # gridlines at 1, 2, ... 6 bits per word
tick = {w[4]: (w[0] + w[2]) / 2 for w in page.get_text("words") if 294 < w[1] < 295}
decade = (tick["1"] - tick["0.01"]) / 2


def point(r):
    x, y = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
    return {"compute": float(f"{10 ** ((x - tick['1']) / decade):.2g}"), "bits_per_word": round(1 + (grid[0] - y) / per_bit, 2)}


dots = [g for g in draw if 3.6 < g["rect"].width < 3.75 and g["rect"].x0 < 405 or 3.6 < g["rect"].width < 3.75 and g["rect"].y0 > 270]
points = sorted((point(g["rect"]) for g in dots), key=lambda p: p["compute"])
line = next(g for g in draw if (g["dashes"] or "").startswith("[ 2.1") and len(g["items"]) > 100)
curve = [[round((i[1].x - tick["1"]) / decade, 3), round(1 + (grid[0] - i[1].y) / per_bit, 3)] for i in line["items"][::12]]
out = {"small_models": points[:-1], "gpt4": points[-1], "their_curve_log10_compute_and_bits": curve}
(pathlib.Path(__file__).parent.parent / "data" / "loss.json").write_text(json.dumps(out, indent=1))
print(len(points) - 1, *points, sep="\n"); print(curve[-3:])
