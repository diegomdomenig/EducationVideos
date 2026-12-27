"""Reads the top left panel of Figure 1 in "LoRA Without Regret" (Llama 3.1 8B on Tulu3) from the article's own SVG file, and saves its eleven curves:
    python curves.py fig1.svg          (the file: https://thinkingmachines.ai/blog/lora/svg/fig1.svg)"""
import json, pathlib, re, sys
import numpy as np
s = open(sys.argv[1]).read(); out = []
def points(d):
    p, q, cmd = [], np.zeros(2), "M"
    for c, body in re.findall(r"([MmLlHhVvCcZz])([^MmLlHhVvCcZz]*)", d):
        n = [float(x) for x in re.findall(r"-?(?:\d+\.\d+|\.\d+|\d+)", body)]; k = c.lower(); step = dict(m=2, l=2, h=1, v=1, c=6, z=1)[k]
        for i in range(0, len(n) - step + 1, step):
            a = n[i:i + step]; rel = c.islower()
            if k == "h": q = np.array([a[0] + (q[0] if rel else 0), q[1]])
            elif k == "v": q = np.array([q[0], a[0] + (q[1] if rel else 0)])
            else: q = np.array(a[-2:]) + (q if rel else 0)
            p.append(q)
    return np.array(p)
for tag in re.findall(r"<path[^>]+>", s):
    col = re.search(r'stroke="(#\w+)"', tag); d = re.search(r' d="([^"]+)"', tag)
    if not col or not d or len(d[1]) < 400: continue
    p = points(d[1])
    if len(out) < 11: out.append((col[1], p))          # the first panel comes first: ranks 1, 2, 4 ... 512, then full training
print([(c, len(p), p[0].round(1).tolist(), p[-1].round(1).tolist()) for c, p in out])
# axes: 100 steps at x = 181.127, 1000 at 320.238. Loss 0.68 at y = 34.943 and 0.54 at 324.047, read off the tick marks
hi, lo = 34.943, 324.047; f = lambda y: .68 - (y - hi) / (lo - hi) * .14
grid = np.geomspace(20, 7200, 160); D = []
for c, p in out:
    x = 10 ** (2 + (p[:, 0] - 181.127) / (320.238 - 181.127)); o = np.argsort(x); D.append(dict(color=c, loss=[round(float(v), 4) for v in np.interp(grid, x[o], f(p[o, 1]))]))
(pathlib.Path(__file__).parents[1] / "data/curves.json").write_text(json.dumps(dict(source="Thinking Machines 2025, LoRA Without Regret, Figure 1, top left, read from fig1.svg", step=[round(float(v), 1) for v in grid], curves=D)))
print([(d["color"], d["loss"][0], d["loss"][-1]) for d in D])
