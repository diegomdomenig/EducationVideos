"""Read the four curves of Figure 1 (left), p. 3 of Ahmadian et al. 2024, from the PDF's drawing commands into data/cohere.json.
    python experiments/curves.py <2402.14740.pdf>      Axes from the printed tick labels, so good to about 0.03."""
import json, pathlib, sys
import pymupdf
p = pymupdf.open(sys.argv[1])[2]; W = [w for w in p.get_text("words") if w[1] < 200 and w[0] < 300]
mid = lambda s, lo, hi: next((w[0] + w[2]) / 2 for w in W if w[4] == s and lo < w[0] < hi and w[1] > 175); row = lambda s: next((w[1] + w[3]) / 2 for w in W if w[4] == s and w[0] < 115)
x0, x1, y1, y4 = mid("0", 115, 130), mid("80", 250, 280), row("1"), row("4"); names = {(0, 0, 1): "1", (1, 0, 0): "0.95", (0, .5, 0): "0.5", (0, 0, 0): "0"}; out = {}
for d in p.get_drawings():
    if len(d["items"]) > 50 and d["rect"].x1 < 300:
        pts = [d["items"][0][1]] + [i[2] for i in d["items"]]; out[names[tuple(round(c, 1) for c in d["color"])]] = [[round((q.x - x0) / (x1 - x0) * 80, 1), round(1 + (y1 - q.y) / (y1 - y4) * 3, 3)] for q in pts]
json.dump(out, open(pathlib.Path(__file__).parents[1] / "data/cohere.json", "w"), separators=(",", ":")); print({k: (len(v), v[0], v[-1]) for k, v in out.items()})
