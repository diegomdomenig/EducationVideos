"""One draw of the two fields that is typical: the lamps that are lit equal the exact chances of illustration.py, rounded, at 1, 10, 45, 46 and 100 tries.
The first seed that fits is kept, in data/lamps.json: for each of the 100 lamps, the try at which it is first solved (0: never)."""
import json, pathlib
import numpy as np
want = {1: (2, 54), 10: (18, 60), 45: (60, 60), 46: (61, 60), 100: (87, 60)}
for seed in range(10_000_000):
    r = np.random.default_rng(seed); base = r.geometric(.02, 100)
    if any((base <= k).sum() != b for k, (b, _) in want.items()): continue
    good = r.permutation(100)[:60]; hit = r.geometric(.9, 60); trained = np.zeros(100, int); trained[good] = hit
    if all(((trained > 0) & (trained <= k)).sum() == t for k, (_, t) in want.items()) and hit.max() <= 3: break
(pathlib.Path(__file__).parents[1] / "data/lamps.json").write_text(json.dumps(dict(seed=seed, base=base.tolist(), trained=trained.tolist())))
print("seed", seed, {k: (int((base <= k).sum()), int(((trained > 0) & (trained <= k)).sum())) for k in (1, 2, 3, 10, 45, 46, 100)})
