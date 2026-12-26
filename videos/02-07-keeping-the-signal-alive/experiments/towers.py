"""Signals climbing through 100 random layers, for video 2.7. Nothing is trained.   python experiments/towers.py
Writes data/towers.json. Needs only numpy, runs in a few seconds."""
import json, pathlib
import numpy as np

D, L, N = 512, 100, 64                      # numbers per signal, layers, signals
rng = np.random.default_rng(7)
x0 = rng.standard_normal((N, D))
W = [rng.standard_normal((D, D)).astype("f4") for _ in range(L)]
size = lambda x: float(np.sqrt((x ** 2).mean()))        # typical size = root of the average square
def norm(x, centre=True):                               # layer norm, or RMSNorm with centre=False
    x = x - x.mean(1, keepdims=True) if centre else x
    return x / np.sqrt((x ** 2).mean(1, keepdims=True))
out = {"numbers": D, "layers": L}

# 1. Towers: every layer multiplies by a random table. The same tables each time, only their size differs.
for bend in (False, True):
    right = (2 if bend else 1) ** .5 / D ** .5
    for s in (.9, 1, 1.1):
        x, sizes = x0.astype("f4"), [size(x0)]
        for w in W:
            x = x @ w.T * (right * s)
            if bend: x = np.maximum(x, 0)
            sizes.append(size(x))
        out[f"{'bend' if bend else 'plain'} x{s}"] = [v / sizes[0] for v in sizes]
# the older starting size on layers with a bend: 1/sqrt(D) instead of sqrt(2/D)
x, first = x0.astype("f4"), size(x0)
for w in W[:30]: x = np.maximum(x @ w.T / D ** .5, 0)
out["bend, old start, 30 layers"] = size(x) / first

# 2. The same three plain towers with a normaliser in every layer: they become the same tower.
tops = []
for s in (.9, 1, 1.1):
    x, before = norm(x0).astype("f4"), []
    for w in W:
        y = x @ w.T * (s / D ** .5); before.append(size(y)); x = norm(y)
    tops.append(x); out[f"normalised x{s}, size before the last normaliser"] = before[-1]
out["normalised towers, largest difference at the top"] = float(max(abs(tops[0] - tops[1]).max(), abs(tops[2] - tops[1]).max()))

# 3. The river: 100 random blocks that each add as much as they read.
def river(kind, share=1.):
    x = norm(x0).astype("f4"); start = x.copy(); sizes, left = [size(x)], []
    keep = 1.
    for w in W:
        read = x if kind in ("none", "on the river") else norm(x)
        y = x + share * (read @ w.T / D ** .5)
        if kind == "on the river":
            keep /= float(np.sqrt(((y - y.mean(1, keepdims=True)) ** 2).mean())); y = norm(y)
        x = y; sizes.append(size(x)); left.append(keep)
    return sizes, left
out["river, no normaliser"] = river("none")[0]
out["river, normaliser before each block"] = river("before")[0]
out["river, normaliser before each block, pours / sqrt(100)"] = river("before", .1)[0]
out["river, normaliser on the river, what is left of the start"] = river("on the river")[1]

here = pathlib.Path(__file__).resolve().parent.parent / "data"
here.mkdir(exist_ok=True); (here / "towers.json").write_text(json.dumps(out, indent=1))
for k, v in out.items(): print(k, "->", v if not isinstance(v, list) else {i: float(f"{v[i]:.4g}") for i in (0, 10, 23, 24, 50, len(v) - 1)})
