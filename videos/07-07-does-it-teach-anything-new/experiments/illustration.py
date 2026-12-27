"""The made-up pair of models: an untrained one that solves every problem 2% of the time, and a trained one that solves
60 of 100 problems nine times in ten and the other 40 never. Exact chances, into data/illustration.json."""
import json, pathlib
base = lambda k: 1 - .98 ** k
trained = lambda k: .6 * (1 - .1 ** k)
ks = sorted({round(10 ** (i / 20)) for i in range(61)} | {45, 46, 100})
out = {"k": ks, "base": [round(100 * base(k), 2) for k in ks], "trained": [round(100 * trained(k), 2) for k in ks]}
out["first_k_where_base_leads"] = next(k for k in range(1, 1000) if base(k) > trained(k))
(pathlib.Path(__file__).parents[1] / "data/illustration.json").write_text(json.dumps(out))
for k in (1, 10, 45, 46, 100, 1000): print(k, round(100 * base(k), 2), round(100 * trained(k), 2))
print("the untrained model leads from", out["first_k_where_base_leads"])
