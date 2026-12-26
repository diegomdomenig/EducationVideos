"""The hand-sized attention example of 2.2: five words, rivers of six numbers, arrows of two.

    python3 toy.py        # prints everything the script says and writes ../data/toy.json

All numbers are chosen by hand (illustration). Nothing is trained.
"""
import json, math, pathlib

CELLS = ["bottle", "cup", "small word", "late", "fuller", "emptier"]
RIVER = {  # what each word carries when it reaches this block
    "bottle": [1, 0, 0, 0, 0, 1],
    "into":   [0, 0, 1, 0, 0, 0],
    "cup":    [0, 1, 0, 0, 1, 0],
    "until":  [0, 0, 1, 1, 0, 0],
    "cup*":   [0, 1, 0, 1, 0, 0],     # the last word, asking
    "bottle*": [1, 0, 0, 1, 0, 0],    # the word that replaces it
}
# One row per river cell, one column per output number, so output = river x table.
W_Q = [[2, 1], [1, 2], [1, 1], [0, 0], [0, 0], [0, 0]]
W_K = [[2, 0], [0, 2], [-1, 0], [-1, -1], [0, 0], [0, 0]]
W_V = [[0, 0], [0, 0], [0, 0], [0, 0], [1, 0], [0, 1]]
# The fourth table: value number 1 goes back into "fuller", number 2 into "emptier".
W_O = [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]]


def dot(a, b): return sum(x * y for x, y in zip(a, b))
def times(x, table): return [dot(x, col) for col in zip(*table)]
def softmax(s):
    e = [math.exp(v) for v in s]
    return [v / sum(e) for v in e]


def attend(words):
    x = [RIVER[w] for w in words]
    q, k, v = ([times(r, t) for r in x] for t in (W_Q, W_K, W_V))
    scores = [[dot(a, b) for b in k] for a in q]
    weights = [softmax(row) for row in scores]
    out = [times(row, v) for row in weights]
    after = [[a + b for a, b in zip(r, times(o, W_O))] for r, o in zip(x, out)]
    return dict(words=words, river=x, q=q, k=k, v=v, scores=scores, weights=weights, out=out, after=after)


result = {"cells": CELLS, "W_Q": W_Q, "W_K": W_K, "W_V": W_V, "W_O": W_O}
for name in ("cup*", "bottle*"):
    words = ["bottle", "into", "cup", "until", name]
    x = [RIVER[w] for w in words]
    raw = [dot(x[-1], r) for r in x]
    r = result[name] = attend(words)
    r["raw_scores"], r["raw_weights"] = raw, softmax(raw)
    whole = times(r["weights"][-1], x)             # handing over the whole river
    r["whole_river_mix"], r["key_mix"] = whole, times(r["weights"][-1], r["k"])
    pct = lambda row: [f"{100 * w:.1f}" for w in row]
    print(f"\nlast word {name}\n  raw river scores {raw} -> {pct(r['raw_weights'])}")
    print("  query", r["q"][-1], " keys", r["k"], " values", r["v"])
    print("  scores", r["scores"][-1], " e^score", [round(math.exp(s), 3) for s in r["scores"][-1]],
          " total", round(sum(math.exp(s) for s in r["scores"][-1]), 2))
    print("  weights", pct(r["weights"][-1]), " out", [round(o, 3) for o in r["out"][-1]])
    print("  whole river mix", [round(o, 2) for o in whole], " river after", [round(o, 2) for o in r["after"][-1]])
    print("  grid"); [print("   ", w.ljust(8), s, pct(p)) for w, s, p in zip(words, r["scores"], r["weights"])]
    assert all(abs(sum(row) - 1) < 1e-12 for row in r["weights"])

# One arrow for both jobs: the query serves as the key as well
x = [RIVER[w] for w in result["cup*"]["words"]]; q = [times(r, W_Q) for r in x]
s = [dot(q[-1], k) for k in q]; result["one_arrow"] = dict(arrows=q, scores=s, weights=softmax(s))
print("\none arrow for both jobs:", q, s, [f"{100 * w:.1f}" for w in softmax(s)])
assert s[2] == s[4] == max(s)
path = pathlib.Path(__file__).resolve().parent.parent / "data" / "toy.json"
path.write_text(json.dumps(result, indent=1))
