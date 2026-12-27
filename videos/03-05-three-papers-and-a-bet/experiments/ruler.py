"""Where a straight ruler through GPT-2's four reading scores would put a model of 175 billion parameters."""
import json, pathlib
from math import log10

d = json.loads((pathlib.Path(__file__).parent.parent / "data/papers.json").read_text())["coqa_zero_shot_f1"]


def ruler(size, score):
    x = [log10(s) for s in size]; mx, my = sum(x) / len(x), sum(score) / len(x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, score)) / sum((a - mx) ** 2 for a in x)
    return b, my + b * (log10(175000) - mx)


p, f = d["gpt2"]["params_millions"], d["gpt2"]["f1"]
print("all four points:   %.1f per tenfold, %.0f at 175B" % ruler(p, f))
print("last three points: %.1f per tenfold, %.0f at 175B" % ruler(p[1:], f[1:]))
print("size ratio GPT-3 / GPT-2: %.0f" % (175000 / 1542))
