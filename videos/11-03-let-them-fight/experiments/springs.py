"""Sums and simulations behind 11.3. Plain NumPy, a few seconds:   python experiments/springs.py
Writes data/springs.json. Reads data/arena_2026-12-24.json, the arena's own published scores without the names."""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent.parent
POINT = 400 / np.log(10)  # points of the arena's scale in one unit of natural log odds
win = lambda points: 1 / (1 + 10 ** (-np.asarray(points, float) / 400))
odds = lambda p: p / (1 - p)


def fit(wins, steps=60):
    """Places from a table of wins (row beats column). Every pair pulls with votes seen minus votes expected; Newton's method."""
    n = wins + wins.T; s = np.zeros(len(wins))
    for _ in range(steps):
        p = 1 / (1 + np.exp(s[None] - s[:, None])); pull = (wins - n * p).sum(1)
        w = n * p * (1 - p); stiff = np.diag(w.sum(1)) - w
        s += np.clip(np.linalg.pinv(stiff) @ pull, -1, 1)
    return s - s.mean()


out = {}
# 1. The puzzle: A beats B two times in three, B beats C two times in three.
o = odds(2 / 3) ** 2
out["puzzle"] = {"A over C": o / (1 + o), "points per doubling": 400 * np.log10(2)}
out["gaps"] = {str(g): float(win(g)) for g in (10, 23, 100, 120, 240)}

# 2. The real check, Chiang et al. 2024, Figure 2 (p. 4): share of battles won by the row, and number of battles.
names = "gpt-4-turbo gpt-4-0613 mistral-medium mixtral-8x7b gemini-pro-dev claude-2.1 gpt-3.5-turbo-0613 claude-instant-1 llama-2-70b llama-2-13b llama-2-7b mistral-7b".split()
upper = [[.68, .69, .75, .71, .76, .77, .75, .76, .79, .86, .90], [.50, .59, .61, .59, .59, .59, .62, .72, .70, .80], [.54, .56, .50, .57, .52, .69, .73, .60, .87],
         [.54, .48, .51, .56, .58, .53, .73, .84], [.42, .54, .55, .58, .63, .67, .76], [.49, .55, .58, .61, .64, .73], [.56, .58, .63, .72, .71], [.54, .68, .65, .62], [.61, .58, .61], [.53, .57], [.52]]
count = [[2564, 1189, 1192, 858, 3053, 1991, 270, 141, 157, 106, 144], [566, 263, 756, 2227, 1025, 355, 414, 409, 264, 197], [775, 371, 382, 773, 103, 45, 51, 40, 52],
         [71, 744, 869, 136, 862, 66, 45, 61], [74, 564, 53, 31, 30, 30, 37], [351, 650, 113, 117, 75, 114], [842, 572, 388, 283, 155], [459, 241, 202, 101], [383, 134, 369], [251, 621], [521]]
W = np.zeros((12, 12))
for i, (u, c) in enumerate(zip(upper, count)):
    for k, (p, n) in enumerate(zip(u, c)): W[i, i + 1 + k] = p * n; W[i + 1 + k, i] = (1 - p) * n
o = odds(.68) * odds(.59)
out["chain"] = {"turbo over 0613": .68, "0613 over claude-2.1": .59, "predicted": o / (1 + o), "seen": .76, "battles": [2564, 2227, 3053]}
chain = []  # every chain i > j > k with at least 500 battles on all three pairs
N = W + W.T; P = np.divide(W, N, out=np.full_like(W, .5), where=N > 0)
for i in range(12):
    for j in range(i + 1, 12):
        for k in range(j + 1, 12):
            if min(N[i, j], N[j, k], N[i, k]) >= 500: q = odds(P[i, j]) * odds(P[j, k]); chain.append((names[i], names[j], names[k], q / (1 + q), P[i, k]))
miss = [abs(a - b) for *_, a, b in chain]
out["all chains, 500 battles or more"] = {"number": len(chain), "median miss": float(np.median(miss)), "largest": max(miss)}
hidden = []  # hide one pair completely, place all twelve by the other 65, and predict it
for i in range(12):
    for j in range(i + 1, 12):
        V = W.copy(); V[i, j] = V[j, i] = 0; s = fit(V); hidden.append((names[i], names[j], int(N[i, j]), 1 / (1 + np.exp(s[j] - s[i])), P[i, j]))
out["table"] = {"names": names, "share": P.round(2).tolist(), "battles": N.round().astype(int).tolist(), "place": (fit(W) * POINT).round(1).tolist()}
big = [abs(h[3] - h[4]) for h in hidden if h[2] >= 500]
out["one pair hidden"] = {"list": [[h[0], h[1], h[2], round(float(h[3]), 3), round(float(h[4]), 3)] for h in hidden if h[2] >= 500], "median miss if every pair were called even": float(np.median([abs(h[4] - .5) for h in hidden if h[2] >= 500])),
                          "pairs with 500 battles or more": len(big), "median miss": float(np.median(big)), "largest": max(big), "median miss, all 66": float(np.median([abs(h[3] - h[4]) for h in hidden])),
                          "turbo against claude-2.1": next(h[3] for h in hidden if h[0] == names[0] and h[1] == names[5])}

# 3. The network of springs, illustration: 12 models, 30 of 66 pairs meet, 60 votes each.
rng = np.random.default_rng(113); M = 12
true = np.sort(rng.normal(0, 85, M))[::-1]; true -= true.mean()
pairs = [(i, j) for i in range(M) for j in range(i + 1, M)]
ring = {(i, i + 1) for i in range(M - 1)}; rest = [p for p in pairs if p not in ring]
met = sorted(ring | {rest[k] for k in rng.choice(len(rest), 30 - len(ring), replace=False)})


def vote(seed):
    """One election: 60 votes for every pair that meets, drawn from the true places."""
    r = np.random.default_rng(seed); T = np.zeros((M, M))
    for i, j in met: T[i, j] = r.binomial(60, win(true[i] - true[j])); T[j, i] = 60 - T[i, j]
    return T


again = np.array([fit(vote(10_000 + k), 12) * POINT for k in range(1000)]); lo, hi = np.percentile(again, [2.5, 97.5], axis=0); order = (-again).argsort(1)
ranks = order.argsort(1) + 1; rl, rh = np.percentile(ranks, [2.5, 97.5], axis=0); swapped = np.r_[1, 0, 2:M]
# The run on screen: the first seed in which the net only swaps models 1 and 2, which are nearly equal, and every bead lies inside its range. Chosen by us because it's typical.
SEED = next(k for k in range(1000) if (np.argsort(-(s := fit(vote(k)) * POINT)) == swapped).all() and ((lo < s) & (s < hi)).all() and s[1] - s[0] > 12)
T = vote(SEED); s = fit(T) * POINT
out["network"] = {"seed": SEED, "true": true.round(1).tolist(), "met": [[int(i), int(j), int(T[i, j]), 60] for i, j in met], "place": s.round(1).tolist(), "low": lo.round(1).tolist(), "high": hi.round(1).tolist(),
                  "rank low": rl.tolist(), "rank high": rh.tolist(), "votes": 60 * len(met), "rounds": again[:120].round(1).tolist(),
                  "share of rounds with 1 and 2 swapped": float((again[:, 1] > again[:, 0]).mean()), "exactly the right order": float((order == np.arange(M)).all(1).mean()), "only 1 and 2 swapped": float((order == swapped).all(1).mean())}

# 4. The arena's text board of 24 December 2026.
a = json.loads((HERE / "data/arena_2026-12-24.json").read_text())["rows"]; L = np.array([r["low"] for r in a]); H = np.array([r["high"] for r in a])
best = [1 + int((L > h).sum()) for h in H]; worst = [int((H > l).sum()) for l in L]; width = np.array(worst) - np.array(best) + 1
move = np.array([abs(r["rank"] - r["rank_without_correction"]) for r in a])
out["arena"] = {"models": len(a), "first to second": a[0]["score"] - a[1]["score"], "that is": float(win(a[0]["score"] - a[1]["score"])), "spread of places 1 to 12": list(zip(best, worst))[:12],
                "alone in their place": int((width == 1).sum()), "median number of possible places": float(np.median(width)), "correction moves more than ten places": int((move > 10).sum()), "median move": float(np.median(move)), "largest move": int(move.max())}
(HERE / "data/springs.json").write_text(json.dumps(out, indent=1, default=float)); [print(k, {a: b for a, b in v.items() if a not in ("list", "rounds", "met", "share", "battles")}) for k, v in out.items()]
