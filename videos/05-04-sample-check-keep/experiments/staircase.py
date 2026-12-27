"""Read the five lines of STaR's Figure 4a (page 6) out of the PDF's drawing commands, into data/staircase.json.
   python experiments/staircase.py <2203.14465.pdf>        (the PDF isn't kept here)"""
import json, pathlib, sys, fitz
lines = [d for d in fitz.open(sys.argv[1])[5].get_drawings() if d["color"] and len(d["items"]) == 28]; Y0, Y1 = 176.94476, 85.72353       # the 0 and 100 grid lines
out = {}
for n, d in enumerate(lines, 1): p = [d["items"][0][1], *(i[2] for i in d["items"])]; out[n] = [round(min(100., max(0., 100 * (Y0 - q.y) / (Y0 - Y1))), 1) for q in p]
(pathlib.Path(__file__).parents[1] / "data/staircase.json").write_text(json.dumps(out))
for n, v in out.items(): print(n, "digits", v)
