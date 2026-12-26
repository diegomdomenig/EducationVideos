"""Choose one typical hundred ten-digit numbers for the "ten locks" scene.

All three networks (about 90, 95 and 99% per digit) read the same hundred numbers.
Of many random hundreds, keep the one whose survivors after each digit are closest to
p^k for all three. So it's a typical case, picked on purpose, not a lucky one.
"""
import json, numpy as np, read_digits as R
Y = R.load("t10k-labels-idx1-ubyte.gz", 8); NETS = ["4_s4", "5", "32_s1"]
hit = np.stack([np.load(R.OUT / f"answers_{n}.npy") == Y for n in NETS]); p = hit.mean(1)
want = 100 * p[:, None] ** np.arange(1, 11); rng = np.random.default_rng(0); best = None
for _ in range(20000):
    i = rng.choice(10000, 1000, replace=False).reshape(100, 10); alive = np.cumprod(hit[:, i], 2).sum(1)
    s = (abs(alive - want) / np.sqrt(want * (1 - want / 100) + 1)).max()
    if best is None or s < best[0]: best = (s, i, alive)
_, i, alive = best
print("per digit", p.round(4)); print("expected ", want.round(0).astype(int).tolist()); print("chosen   ", alive.tolist())
fall = [[int(np.argmin(h)) if not h.all() else 10 for h in hit[n][i]] for n in range(3)]
first = next(k for k in range(100) if fall[0][k] == 10)
(R.OUT / "hundred_numbers.json").write_text(json.dumps(dict(networks=NETS, per_digit=p.tolist(), indices=i.tolist(), labels=Y[i].tolist(), first_mistake=fall, shown=first)))
