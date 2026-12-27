"""Every number in GPT-2, counted from the sizes alone. No weights needed:   python3 count.py
With d the width of the river, V the vocabulary, P the places and L the blocks:   total = d * (V + P + L * (12 d + 13) + 2)
Writes data/count.json: the bill for GPT-2 small line by line, seven sizes, and what the counts become with GPT-1's vocabulary."""
import json, pathlib

V, P, OLD = 50257, 1024, 40478                          # OLD: vocabulary of GPT-1 (its released configuration)


def bill(d, L, V=V, P=P):
    lines = {"word table": V * d, "place table": P * d,
             "queries, keys, values": L * 3 * d * d, "output table": L * d * d, "attention constants": L * 4 * d,
             "expand": L * d * 4 * d, "compress": L * 4 * d * d, "MLP constants": L * 5 * d,
             "normalisers in the blocks": L * 2 * 2 * d, "last normaliser": 2 * d}
    total = sum(lines.values()); assert total == d * (V + P + L * (12 * d + 13) + 2); return lines, total


def groups(d, L, V=V, P=P):
    b, t = bill(d, L, V, P); g = {"words": b["word table"], "places": b["place table"], "attention": b["queries, keys, values"] + b["output table"] + b["attention constants"],
                                 "MLPs": b["expand"] + b["compress"] + b["MLP constants"], "normalisers": b["normalisers in the blocks"] + b["last normaliser"]}
    assert sum(g.values()) == t; return g | {"total": t, "shares": {k: round(100 * v / t, 3) for k, v in g.items()}, "12 d d L": 12 * d * d * L}


SIZES = {"GPT-2 small": (768, 12, V, 1024), "GPT-2 medium": (1024, 24, V, 1024), "GPT-2 large": (1280, 36, V, 1024), "GPT-2 XL": (1600, 48, V, 1024),
         "GPT-3 2.7B": (2560, 32, V, 2048), "GPT-3 6.7B": (4096, 32, V, 2048), "GPT-3 175B": (12288, 96, V, 2048)}
PAPER = {"GPT-2 small": 117, "GPT-2 medium": 345, "GPT-2 large": 762, "GPT-2 XL": 1542}      # millions, Radford et al. 2019, Table 2
out = {"small": bill(768, 12)[0], "one block": {k: v // 12 for k, v in bill(768, 12)[0].items() if k not in ("word table", "place table", "last normaliser")},
       "sizes": {k: groups(*s) for k, s in SIZES.items()},
       "with GPT-1's vocabulary": {k: {"count": bill(SIZES[k][0], SIZES[k][1], OLD)[1], "printed in the paper, millions": m} for k, m in PAPER.items()}}
out["one block"]["total"] = sum(out["one block"].values())
assert out["sizes"]["GPT-2 small"]["total"] == 124_439_808
for k, r in out["with GPT-1's vocabulary"].items(): assert round(r["count"] / 1e6) == r["printed in the paper, millions"], k
(pathlib.Path(__file__).resolve().parent.parent / "data" / "count.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
