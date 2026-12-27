"""Read two lines of Snell et al.'s Figure 3, left (page 9) out of the PDF's drawing commands, into data/search.json: grading finished answers
("Best-of-N Weighted") and tree search ("Beam; M := sqrt(N)").   python experiments/search.py <2408.03314.pdf>        (the PDF isn't kept here)"""
import json, pathlib, sys, pymupdf
COL = {"finished": (.87, .52, .32), "search": (.77, .31, .32)}; out = {}; draw = [g for g in pymupdf.open(sys.argv[1])[8].get_drawings() if g["color"] and g["width"] and g["width"] > 1.5]
ticks = sorted({round(g["rect"].y0, 2) for g in pymupdf.open(sys.argv[1])[8].get_drawings() if g["rect"].height < .1 and g["rect"].width > 150 and g["rect"].x0 < 120 and 100 < g["rect"].y0 < 240}); print("grid lines", ticks)
for name, c in COL.items():
    g = next(d for d in draw if max(abs(a - b) for a, b in zip(d["color"], c)) < .01 and d["rect"].x0 < 100 and len(d["items"]) > 3); pts = [g["items"][0][1], *(i[-1] for i in g["items"])]
    step = (pts[-1].x - pts[0].x) / (9 if name == "finished" else 8); out[name] = [[round((q.x - pts[0].x) / step), round(10 + 5 * (ticks[-1] - q.y) / (ticks[-1] - ticks[-2]), 1)] for q in pts]
(pathlib.Path(__file__).parents[1] / "data/search.json").write_text(json.dumps(out)); print(out)          # [k, percent]: 2 to the power k tries
