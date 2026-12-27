"""The five hundred evenings that the street of houses shows, and the lines of the race. The same runs as in house.py (perfect critic, seed 0).

    python street.py          writes ../data/street.json
For each house: the move after which each lamp stayed dark (-1: it's still lit), the move of the main switch (-1: never), the last move, coin or not.
"""
import json, os
import numpy as np
import house as h
import race_beginner

def table(S, A, G, last, checker):
    rows = []
    for i in range(S.shape[1]):
        n = int(G[:, i].sum()); path = [h.STATE[c] for c in S[:n, i]] + [h.STATE[last[i]]]
        off = []
        for j in range(4):
            lit = [t for t in range(n + 1) if path[t][1] >> j & 1]
            off.append(-1 if lit[-1] == n else lit[-1] + 1)
        on = [t for t in range(n + 1) if path[t][2]]
        rows.append(off + [-1 if on[-1] == n else on[-1] + 1, n, int(h.coin(path[-1], checker))])
    return rows


keep = {"windows": (0, 10, 20, 30, 40, 50, 60, 80, 100), "windows and fridge": (0, 20, 40, 60, 100)}
real, out = h.evenings, {"evenings": {}}
for checker, rounds in keep.items():
    seen = []
    h.evenings = lambda p, n, rng: (seen.append(real(p, n, rng)), seen[-1])[1]
    h.train(checker, "perfect critic", 101, 0)
    for k in rounds:
        rows = table(*seen[k], checker)
        out["evenings"][f"{checker}, {k}"] = rows
        print(checker, k, "coins", sum(r[-1] for r in rows), "by switch", sum(r[-1] and r[4] >= 0 for r in rows))
h.evenings = real
# the very first round of seed 0 happened to be lucky (56 coins). To show what's typical, the opening shot uses a sample with the expected 38: seed 8
p = h.softmax(h.first_guess()); S, A, G, last = real(p, 500, np.random.default_rng(8)); out["evenings"]["first look"] = table(S, A, G, last, "windows")
print("first look: coins", sum(r[-1] for r in out["evenings"]["first look"]), "by switch", sum(r[-1] and r[4] >= 0 for r in out["evenings"]["first look"]))
level = h.train("windows", "perfect critic", 100, 0)
h.first_guess = lambda: race_beginner.beginner(1, -1, -3.5)
other = h.train("windows", "perfect critic", 100, 0)
out["race, level start"], out["race, switch rarer"] = level[:, :2].round(4).tolist(), other[:, :2].round(4).tolist()
print("rarer:", [out["race, switch rarer"][i] for i in (0, 30, 50, 100)])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../data/street.json"), "w") as f:
    json.dump(out, f, separators=(",", ":"))
