"""Read Figure 3 of Helff et al. 2026 out of the PDF's drawing commands, into data/figures.json. The PDF isn't kept here:
python experiments/read_figures.py <2604.15149v1.pdf>
old: their Figure 3a, a model trained with the checker that can be tricked. new: Figure 3b, trained with the one that renames the trains.
red: reward from the first checker, green: from the renaming one. Points are [training step, reward]. Scales come from the grid lines."""
import json, pathlib, sys, pymupdf

page = pymupdf.open(sys.argv[1])[7]; out = {}
for name, (x0, x5), (y3, y8), left in (("old", (131.8, 278.5), (370.2, 288.8), 124), ("new", (341.6, 497.0), (368.0, 290.8), 334)):
    out[name] = {}
    for kind, colour in {"red": (.839, .153, .157), "green": (.173, .627, .173)}.items():
        hit = [d for d in page.get_drawings() if d["color"] and len(d["items"]) > 400 and d["width"] > .8 and max(abs(a - b) for a, b in zip(d["color"], colour)) < .02 and left < d["rect"].x0 < left + 60]; assert len(hit) == 1, len(hit)
        pts = [hit[0]["items"][0][1], *(i[-1] for i in hit[0]["items"])]
        out[name][kind] = [[round((p.x - x0) / (x5 - x0) * 500, 1), round(3 + (p.y - y3) / (y8 - y3) * 5, 3)] for p in pts[::4] + pts[-1:]]
(pathlib.Path(__file__).parents[1] / "data/figures.json").write_text(json.dumps(out))
for n, v in out.items():
    for k, p in v.items(): print(n, k, len(p), p[0], p[len(p) // 2], p[-1], "max", max(y for _, y in p))
    print("  largest gap", max(abs(a[1] - b[1]) for a, b in zip(v["red"], v["green"])))
