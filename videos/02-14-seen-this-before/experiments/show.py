"""What the scenes draw, on top of words.py: one list of fifty random tokens read twice, and the finder's pattern on it as it is,
with the notes out of its keys, and with the notes out of its queries. Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python show.py <folder with the GPT-2 weights>       -> data/show.npz, data/show.json

The list is the one, out of the ten in repeat.py, whose surprise on both readings comes closest to the averages of all ten.
"""
import json, sys
import numpy as np
import words as w                       # runs words.py first, which also checks its numbers
from words import g, runs, mean, finder, BEFORE, HERE, r

rng = np.random.default_rng(214); lists = [np.r_[w.END, a, a] for a in (rng.integers(0, 50256, 50) for _ in range(10))]
i = np.arange(52, 100); best = None
for k, (ids, (p, pats, notes, x)) in enumerate(zip(lists, runs)):
    y = x - sum((notes[q] - mean[q] for q in BEFORE), 0 * x); P = [finder(x, x), finder(x, y), finder(y, x)]; s = np.array([q[i, i - 49].mean() for q in P]); b = -np.log2(p[np.arange(100), ids[1:]])
    print(k, r(s), round(float(b[1:50].mean()), 1), round(float(b[51:].mean()), 2)); d = abs(b[1:50].mean() - 18.81) + abs(b[51:].mean() - .31)
    if best is None or d < best[0]: best = (d, k, P, s, ids, b)
_, k, P, s, ids, b = best; toks = [g.decode([int(t)]) for t in ids[1:51]]; print("list", k, toks)
np.savez_compressed(HERE.parent / "data" / "show.npz", asis=(P[0] * 255).round().astype("u1"), keys=(P[1] * 255).round().astype("u1"), queries=(P[2] * 255).round().astype("u1"))
json.dump({"list": k, "tokens": toks, "bits": r(b, 2), "shares": r(s)}, open(HERE.parent / "data" / "show.json", "w"))
