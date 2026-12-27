"""Reads the two curves on page 3 of the OPT paper (arXiv:2205.01068, Figures 1 and 2) from the vector lines in the PDF.
Run: python opt_curves.py path/to/2205.01068.pdf"""
import json, pathlib, sys
import pymupdf

page = pymupdf.open(sys.argv[1])[2]
curves = [[g["items"][0][1]] + [i[2] for i in g["items"] if i[0] == "l"] for g in page.get_drawings()
          if g["color"] and g["color"][2] > 0.6 and g["color"][0] < 0.2]
step, ppl = curves
# grid lines: Figure 1, x 348.2 = 0k and 506.9 = 140k, y 198.5 = 0 and 88.0 = 1.2e-4; Figure 2, x 342.8 = 0k and 506.5 = 140k, y 407.1 = 7.0 and 288.5 = 10.0
a = [[round((p.x - 348.2) / (506.9 - 348.2) * 140, 1), round((198.5 - p.y) / (198.5 - 88.0) * 1.2, 3)] for p in step]
b = [[round((p.x - 342.8) / (506.5 - 342.8) * 140, 1), round(7 + (407.1 - p.y) / (407.1 - 288.5) * 3, 3)] for p in ppl]
json.dump({"step size, 1e-4, by thousand updates": a, "validation perplexity by thousand updates": b}, open(pathlib.Path(__file__).parent.parent / "data" / "opt.json", "w"))
print(a); print(b)
