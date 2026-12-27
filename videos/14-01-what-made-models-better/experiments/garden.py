"""The sums behind 14.1. No network, no download.   python3 experiments/garden.py"""
import json, pathlib

# 1. The plums (our own example): soil doubles the crop, care triples it.
start, soil, care = 10, 2, 3
both = start * soil * care
print("both:", both, "  gain:", both - start)
print("soil first:", start * soil - start, "then care:", both - start * soil)
print("care first:", start * care - start, "then soil:", both - start * care)
from math import log
first, last, gain = start * soil - start, both - start * care, both - start
print("soil's share of the gain: first %.0f%%, last %.0f%%, average of the orders %.0f%%, by doublings %.0f%%"
      % (100 * first / gain, 100 * last / gain, 50 * (first + last) / gain, 100 * log(soil) / log(soil * care)))
only_soil, only_care = start * (soil - 1), start * (care - 1)
print("crates of ten: at the start 1, soil alone", only_soil // 10, ", care alone", only_care // 10,
      ", only with both", (both - start - only_soil - only_care) // 10)

# 2. The wall: are the four models apart on Epoch's own index?
wall = json.loads((pathlib.Path(__file__).parent.parent / "data/wall.json").read_text())
m = {x["name"]: x for x in wall["models"]}
order = sorted(["GPT-4o", "o1", "o3", "GPT-4.5"], key=lambda n: m[n]["epoch"])
print("order (Epoch):    ", order)
print("order (Anthropic):", sorted(order, key=lambda n: m[n]["anthropic"]))
print("ranges apart:", all(m[a]["high"] < m[b]["low"] for a, b in zip(order, order[1:])))
for a, b in [("GPT-4o", "o3"), ("GPT-4o", "GPT-4.5")]:
    print(a, "->", b, "sideways %.3f, up %.1f" % (m[a]["surprise"] - m[b]["surprise"], m[b]["epoch"] - m[a]["epoch"]))

# 3. The second prediction: 2026's pace, carried on to 30 June 2027.
a, b = wall["best_public_model"].values()
print("2026: +%.1f points;  to 30 June 2027 at that pace: +%.1f" % (b[1] - a[1], (b[1] - a[1]) / 2))
