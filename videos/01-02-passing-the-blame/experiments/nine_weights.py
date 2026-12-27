"""Every number in the script: one network with nine weights, worked forwards, backwards and by nudging.

Sentence "She was (not) (un)happy. So she ...": is the next word "smiled" or "frowned"?
Run from anywhere:  python experiments/nine_weights.py     (writes data/nine_weights.json, takes under a second)
"""
import json, pathlib
import numpy as np

NAMES = ["not>first", "un>first", "first constant", "not>second", "un>second", "second constant",
         "first>score", "second>score", "score constant"]
START = np.array([1, 1, 0, 1, 1, -1, -4, 3, 3], float)          # chosen by hand for friendly arithmetic
SENTENCES = {"happy": (0, 0, 1), "not happy": (1, 0, 0), "unhappy": (0, 1, 0), "not unhappy": (1, 1, 1)}  # not, un, smiled?


def forward(w, x1, x2):
    a, b = w[0] * x1 + w[1] * x2 + w[2], w[3] * x1 + w[4] * x2 + w[5]     # totals
    h1, h2 = max(0, a), max(0, b)                                        # the bend
    s = w[6] * h1 + w[7] * h2 + w[8]
    return a, b, h1, h2, s, 1 / (1 + 2 ** -s)                             # each point of score doubles the odds


def loss(w, x1, x2, y):
    p = forward(w, x1, x2)[-1]
    return -np.log2(p if y else 1 - p)                                   # surprise, in bits


def backward(w, x1, x2, y):
    """Blame for every node and weight. No calculus library: local slope times the blame from above."""
    a, b, h1, h2, s, p = forward(w, x1, x2)
    score = p - y                                                        # exact, because odds and bits both use base 2
    first, second = w[6] * score, w[7] * score                           # blame passed down the two upper wires
    ta, tb = first * (a > 0), second * (b > 0)                           # through the bend: slope 1 if open, 0 if shut
    g = np.array([ta * x1, ta * x2, ta, tb * x1, tb * x2, tb, score * h1, score * h2, score])
    inputs = [w[0] * ta + w[3] * tb, w[1] * ta + w[4] * tb]              # a tile feeding two nodes adds up their blame
    return g, dict(score=score, first=first, second=second, tile_not=inputs[0], tile_un=inputs[1])


def nudge(w, i, x1, x2, y, d=1e-5):
    up, down = w.copy(), w.copy(); up[i] += d; down[i] -= d
    return (loss(up, x1, x2, y) - loss(down, x1, x2, y)) / (2 * d)


smiles = lambda w: {k: round(100 * forward(w, *v[:2])[-1], 1) for k, v in SENTENCES.items()}
mean_loss = lambda w: float(np.mean([loss(w, *v) for v in SENTENCES.values()]))
target = SENTENCES["not unhappy"]
out = {}

# 1. Forward, for all four sentences
out["forward"] = {k: dict(zip(["total1", "total2", "first", "second", "score", "p_smiled"], map(float, forward(START, *v[:2]))),
                          surprise=float(loss(START, *v))) for k, v in SENTENCES.items()}
# 2. Backward, checked by nudging each weight and each input
g, nodes = backward(START, *target)
out["blame"] = {n: dict(weight=w, blame=round(a, 6), by_nudging=round(nudge(START, i, *target), 6)) for i, (n, w, a) in enumerate(zip(NAMES, START, g))}
assert all(abs(v["blame"] - v["by_nudging"]) < 1e-6 for v in out["blame"].values())
out["node_blame"] = {k: float(v) for k, v in nodes.items()}
d = 1e-5; by_tile = [(loss(START, 1 + d * (k == 0), 1 + d * (k == 1), 1) - loss(START, 1 - d * (k == 0), 1 - d * (k == 1), 1)) / (2 * d) for k in (0, 1)]
assert np.allclose(by_tile, [nodes["tile_not"], nodes["tile_un"]], atol=1e-6)
# 3. The nudge shown on screen: first>score goes from -4 to -3.99
w = START.copy(); w[6] += .01
out["nudge_on_screen"] = dict(score_before=float(forward(START, *target[:2])[4]), score_after=float(forward(w, *target[:2])[4]), before=float(loss(START, *target)), after=float(loss(w, *target)))
#    ... and what each of the nine would do if turned by 0.01 in the direction that helps
out["turn_by_a_hundredth"] = {}
for i, n in enumerate(NAMES):
    w = START.copy(); w[i] -= .01 * np.sign(g[i]); out["turn_by_a_hundredth"][n] = round(float(loss(START, *target) - loss(w, *target)), 5)
#    ... and the score for "happy" if the second node passed on its minus one instead of a zero
out["happy_without_the_bend"] = float(START[7] * START[5] + START[8])
# 3b. The curve and the valley: first>score from -7 to 0, the other eight held still. For our sentence alone, and averaged over all four
xs = np.arange(-7, .001, .05); set6 = lambda v: np.concatenate([START[:6], [v], START[7:]])
out["valley"] = dict(weight=xs.round(2).tolist(), ours=[round(float(loss(set6(v), *target)), 4) for v in xs], average=[round(mean_loss(set6(v)), 4) for v in xs])
v, roll = -4., [-4.]
for _ in range(9):                                                       # steps of 2 x slope, starting where our network stands
    v -= 2 * float(np.mean([backward(set6(v), *s)[0][6] for s in SENTENCES.values()])); roll.append(round(v, 4))
out["valley"]["roll"] = roll; out["valley"]["lowest_at"] = float(xs[int(np.argmin(out["valley"]["average"]))])
# 4. Steps that use one sentence only
for size in (.01, .1, 1):
    w = START - size * g
    out[f"one_sentence_step_{size}"] = dict(weights=w.round(4).tolist(), smiled=smiles(w), surprise=float(loss(w, *target)))
# 5. Small steps against the blame averaged over all four sentences
w, path = START.copy(), {}
for n in range(201):
    path[n] = dict(smiled=smiles(w), mean_surprise=round(mean_loss(w), 4), weights=w.round(4).tolist(),
                   crease=round(float(-w[5] / w[3]), 4))               # where the second node opens, along not + un
    w = w - .1 * np.mean([backward(w, *v)[0] for v in SENTENCES.values()], 0)
# 6. Best possible model without the bend, by brute descent from several starts (a convex problem)
best = []
for seed in range(5):
    q = np.random.default_rng(seed).normal(0, 2, 3)
    for _ in range(20000):
        r = np.zeros(3)
        for x1, x2, y in SENTENCES.values():
            r += (1 / (1 + 2 ** -(q @ [x1, x2, 1])) - y) * np.array([x1, x2, 1]) / 4
        q -= .3 * r
    best.append(float(np.mean([-np.log2(p if y else 1 - p) for x1, x2, y in SENTENCES.values() for p in [1 / (1 + 2 ** -(q @ [x1, x2, 1]))]])))
out["best_without_bend_bits"] = best
# 7. Price: one layer of 1,000 x 1,000 wires. Up: weight x value. Down: weight x blame (pass on), value x blame (own share).
N, ms = 1000 * 1000, 1e-3
out["price"] = dict(weights=N, multiplications_up=N, multiplications_down=2 * N, assumed_seconds_per_run=ms,
                    nudging_minutes_per_step=N * ms / 60, nudging_days_10000_steps=N * ms * 1e4 / 86400,
                    blame_seconds_per_step=3 * ms, blame_seconds_10000_steps=3 * ms * 1e4,
                    years_175e9_reruns_at_1s=175e9 / (365.25 * 86400))
out["chain_of_ten"] = {"half": .5 ** 10, "double": 2 ** 10}

here = pathlib.Path(__file__).resolve().parent.parent / "data"
(here / "nine_weights.json").write_text(json.dumps(out, indent=1))
(here / "averaged_steps.json").write_text(json.dumps(path))
if __name__ == "__main__":
    print(json.dumps(out, indent=1)); print({n: path[n] for n in (0, 1, 10, 50, 100, 200)})
