"""The day shown in the video (seed 3), as curves and slider settings for the animation:   python experiments/curves_on_screen.py"""
import json, pathlib
import numpy as np
from double_descent import N, day, fit, grid, truth, waves

SEED, P = 3, [*range(1, 31), 35, 40, 50, 60, 80, 100, 150, 200, 300, 500]
t, y = day(SEED); r = lambda a, n=3: np.round(a, n).tolist(); j = int(np.argmin(np.diff(t)))
W = {p: fit(t, y, p) for p in P}; z = y.copy(); m = (y[j] + y[j + 1] - truth(t[j]) - truth(t[j + 1])) / 2; z[j], z[j + 1] = truth(t[j]) + m, truth(t[j + 1]) + m; w = fit(t, z, N)
off = lambda c: float(np.sqrt(np.mean((c - truth(grid)) ** 2))); G = {p: waves(grid, p) for p in P}
days = {str(p): [r(G[p] @ fit(*day(s), p), 2) for s in range(100, 130)] for p in (5, 20, 500)}
out = dict(t=r(t, 4), y=r(y), truth=r(truth(grid)), pair=j, sizes=P, curves=[r(G[p] @ W[p]) for p in P], sliders=[r(W[p]) for p in P], agree=dict(y=r(z), curve=r(G[N] @ w), sliders=r(w), off=round(off(G[N] @ w), 2)), days=days)
f = pathlib.Path(__file__).resolve().parent.parent / "data" / "day.json"; f.write_text(json.dumps(out, separators=(",", ":"))); print(f.stat().st_size // 1024, "kB", {p: round(off(G[p] @ W[p]), 2) for p in (1, 5, 20, 30, 500)}, "agree", out["agree"]["off"])
for p in (3, 5, 20, 500): print(p, np.round(W[p][:8], 1), np.abs(W[p][1:]).max().round(1))
