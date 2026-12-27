"""Read three lines of Brown et al.'s Figure 7 (page 10, third panel: Llama-3-8B-Instruct on MATH) out of the PDF's drawing commands,
into data/coverage.json.   python experiments/coverage.py <2407.21787.pdf>        (the PDF isn't kept here)"""
import json, pathlib, sys, pymupdf
TOP, END = 112.33693, 113.87441; ONE = (END - TOP) / (1 - .9844)          # the height of 100%, and coverage at 10,000 tries, which the text gives as 98.44%
X0, X1 = 327.57471, 416.76395; COL = {"coverage": (.27, .45, .77), "vote": (0, .62, .45), "grader": (.95, .65, .07)}; out = {}
for name, c in COL.items():
    g = next(d for d in pymupdf.open(sys.argv[1])[9].get_drawings() if d["color"] and d["width"] > .9 and abs(d["rect"].x0 - X0) < .1 and len(d["items"]) > 9 and max(abs(a - b) for a, b in zip(d["color"], c)) < .01)
    pts = [g["items"][0][1], *(i[-1] for i in g["items"])]; out[name] = [[round(10 ** (4 * (q.x - X0) / (X1 - X0)), 1), round(100 * (1 - (q.y - TOP) / ONE), 1)] for q in pts]
(pathlib.Path(__file__).parents[1] / "data/coverage.json").write_text(json.dumps(out))
for n, v in out.items(): print(n, v)
