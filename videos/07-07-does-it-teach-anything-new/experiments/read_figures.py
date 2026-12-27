"""Read the curves of three papers' figures out of the PDFs' drawing commands, into data/figures.json. The PDFs aren't kept here:
python experiments/read_figures.py <2506.10947v2.pdf> <2504.13837v5.pdf> <2509.25123v3.pdf>
random_reward: Shao et al., Figure 2a, left (smoothed lines). coverage_32b: Yue et al., Figure 2, AIME24, Qwen-2.5-32B;
math500, minerva, olympiad: the same model in the same figure, up to 128 tries. commercial: their Figure 9, AIME24, up to 1,024 tries.
machines: Yuan et al., Figure 5, level 5 (five machines in a row), drawn there as smooth curves. Scales come from the grid lines."""
import json, pathlib, sys, pymupdf


def line(page, colour, box, wide=0):                       # the corners of the one line with this colour inside this box
    hits = [d for d in page.get_drawings() if d["color"] and len(d["items"]) > 8 and max(abs(a - b) for a, b in zip(d["color"], colour)) < .02
            and d["width"] > wide and box[0] <= d["rect"].x0 and d["rect"].x1 <= box[2] and box[1] <= d["rect"].y0 and d["rect"].y1 <= box[3]]
    assert len(hits) == 1, len(hits)
    return [hits[0]["items"][0][1], *(i[-1] for i in hits[0]["items"])]


def read(pts, x, y, k=False):                              # x, y: two (place on the page, value) pairs each; k: the x scale is a power of two
    f = lambda v, a, b: a[1] + (v - a[0]) * (b[1] - a[1]) / (b[0] - a[0])
    return [[round(2 ** f(p.x, *x), 1) if k else round(f(p.x, *x), 1), round(f(p.y, *y), 1)] for p in pts]


X32 = ((322.56, 0), (401.54, 7))
OTHERS = [("math500", 3, (322, 186, 402, 216), X32, ((185.71, 100), (201.91, 80))), ("minerva", 3, (322, 298, 402, 342), X32, ((286.91, 80), (307.16, 60))), ("olympiad", 3, (322, 388, 402, 442), X32, ((388.16, 80), (408.41, 60))),
          ("commercial", 10, (292, 206, 396, 264), ((293.1, 0), (394.9, 10)), ((201.35, 100), (223.6, 80)))]
shao, yue, yuan = (pymupdf.open(f) for f in sys.argv[1:4]); out = {}
sx, sy = ((75.14, 0), (169.68, 300)), ((86.31, 80), (149.69, 30)); box = (74, 80, 171, 160)
out["random_reward"] = {n: read(line(shao[2], c, box, .9), sx, sy) for n, c in {"true": (.37, .58, .31), "random": (.58, .44, .74)}.items()}
yx, yy = ((322.56, 0), (401.54, 10)), ((84.41, 100), (165.40, 0)); box = (322, 84, 402, 166)
out["coverage_32b"] = {n: read(line(yue[3], c, box), yx, yy, True) for n, c in {"base": (0, .502, .502), "trained": (1, .42, .42)}.items()}
for name, page, box, x, y in OTHERS: out[name] = {n: read(line(yue[page], c, box), x, y, True) for n, c in {"base": (0, .502, .502), "trained": (1, .42, .42)}.items()}
mx, my = ((139.37, 1), (197.37, 9)), ((213.69, 0), (161.63, 30)); box = (130, 160, 206, 216)
out["machines"] = {n: read(line(yuan[7], c, box), mx, my, True) for n, c in {"base": (.125, .718, .741), "one": (.078, .267, .384), "two": (.855, .259, .204)}.items()}
(pathlib.Path(__file__).parents[1] / "data/figures.json").write_text(json.dumps(out))
for n, v in out.items():
    for m, p in v.items(): print(n, m, len(p), p[0], p[len(p) // 2], p[-1])
