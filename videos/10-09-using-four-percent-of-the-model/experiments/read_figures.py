"""Reads the bars of two published figures out of the papers' own PDFs (they are drawn as shapes, so the heights are exact up to the figure's precision):

    python experiments/read_figures.py <folder with 2401.04088.pdf and 2401.06066.pdf>

Mixtral, Figure 7, p. 7: share of tokens sent to each of the eight experts, layers 0, 15 and 31. DeepSeekMoE, Figure 3, p. 12: scores relative to the best model.
"""
import json, pathlib, sys
import pymupdf
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(__file__).parent.parent / "data" / "figures.json"

NAMES = ["ArXiv", "DM Mathematics", "Github", "Gutenberg", "PhilPapers", "PubMed Abstracts", "StackExchange", "Wikipedia"]     # legend order, left to right in each group
page = pymupdf.open(src / "2401.04088.pdf")[6]
bars = [q["rect"] for q in page.get_drawings() if q.get("fill") and 4 < q["rect"].width < 6 and q["rect"].height > 8]
rows = {}
for r in bars: rows.setdefault(round(r.y1), []).append(r)
rows = [sorted(v, key=lambda r: r.x0) for k, v in sorted(rows.items()) if len(v) == 64]
assert len(rows) == 3
UNIT = 12.579 / .05                                                   # distance between the marks 0.05 and 0.10
mix = {str(l): {n: [round((v[8 * e + k].y1 - v[8 * e + k].y0) / UNIT, 3) for e in range(8)] for k, n in enumerate(NAMES)} for l, v in zip((0, 15, 31), rows)}

page = pymupdf.open(src / "2401.06066.pdf")[11]
bars = [q["rect"] for q in page.get_drawings() if q.get("fill") and 12 < q["rect"].width < 14 and q["rect"].height > 100]
assert len(bars) == 24
TESTS, CUTS = ["HellaSwag", "PIQA", "ARC-easy", "ARC-challenge", "TriviaQA", "NaturalQuestions"], ["2 of 16, none shared", "1 of 15", "3 of 31", "7 of 63"]
top = min(r.y0 for r in bars); foot = max(r.y1 for r in bars)     # the bars start at 0, below the part of the axis that is shown
dai = {c: [round(1 - (bars[6 * k + i].y0 - top) / (foot - top), 3) for i in range(6)] for k, c in enumerate(CUTS)}
json.dump(dict(mixtral=mix, tests=TESTS, deepseekmoe=dai), open(out, "w"), indent=1); print(json.dumps(mix["15"]), json.dumps(dai))
