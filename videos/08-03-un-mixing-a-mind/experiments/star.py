"""Two tiny clouds for 8.3, and what a dictionary makes of them. NumPy only, about a minute.

1. The star. The wheel of 8.2 (five arrows, 72 degrees apart), each idea present with chance p and
   a strength between 0 and 1. We keep only the sums, throw the arrows away, and look for them again.
2. The ring. One idea that is a circle, the time of day, with no favoured spots on it.

The search is dictionary learning: rebuild each dot from a few arrows (never subtracting), pay a price
for every bit of light, then move the arrows to where they rebuild best. A sparse autoencoder does the
same job with a small network that guesses the lamps in one go. Writes data/star.json.
"""
import json
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "data" / "star.json"
PRICE = 0.1


def unit(deg):
    a = np.radians(np.asarray(deg, float))
    return np.stack([np.sin(a), np.cos(a)], -1)          # clockwise from the top, as in 8.2


def angles(D):
    return np.degrees(np.arctan2(D[:, 0], D[:, 1])) % 360


def lamps(X, D, price=PRICE, rounds=60):
    """Non-negative lasso, one lamp at a time."""
    F = np.zeros((len(X), len(D)))
    G, B = D @ D.T, X @ D.T
    for _ in range(rounds):
        for j in range(len(D)):
            F[:, j] = np.maximum(0, B[:, j] - F @ G[:, j] + F[:, j] - price)
    return F


def cost(X, F, D):
    return float(np.mean(0.5 * ((X - F @ D) ** 2).sum(1) + PRICE * F.sum(1)))


def learn(X, n, seed, steps=150):
    rng = np.random.default_rng(seed)
    D = unit(rng.uniform(0, 360, n))
    path = [angles(D).round(2).tolist()]
    for _ in range(steps):
        F = lamps(X, D, rounds=15)
        for j in range(n):
            if F[:, j].sum() < 1e-9:
                D[j] = unit(rng.uniform(0, 360))          # a lamp that never lights gets a new try
                continue
            R = X - F @ D + np.outer(F[:, j], D[j])
            d = F[:, j] @ R
            D[j] = d / np.linalg.norm(d)
        path.append(angles(D).round(2).tolist())
    F = lamps(X, D)
    return D, F, cost(X, F, D), path


def summary(X, D, F):
    left = ((X - F @ D) ** 2).sum() / (X ** 2).sum()
    return {"angles": sorted(angles(D).round(1).tolist()),
            "rebuilt_share": round(1 - left, 4), "lamps_lit": round(float((F > 1e-6).sum(1).mean()), 2)}


def off(D, true):
    a = angles(D)[:, None]
    return np.abs((a - np.asarray(true)[None] + 180) % 360 - 180)


def ten(X, seed, true, n=10, steps=400):
    """Twice as many arrows as there are ideas: which come back, where do the spares go, and how much light do they carry?"""
    D, F, c, path = learn(X, n, seed, steps)
    a, light = angles(D), F.sum(0) / F.sum()
    main = [int(np.argmin(np.abs((a - t + 180) % 360 - 180))) for t in true]      # the arrow nearest to each spoke
    spare = [j for j in range(n) if j not in main]
    return {"spokes_missed_by_deg": [round(float(abs((a[j] - t + 180) % 360 - 180)), 2) for j, t in zip(main, true)],
            "main": a[main].round(1).tolist(), "spare": sorted(a[spare].round(1).tolist()),
            "light_main": round(float(light[main].sum()), 3), "light_spare": round(float(light[spare].sum()), 3),
            "rebuilt_share": summary(X, D, F)["rebuilt_share"], "cost": round(c, 5)}


def main():
    rng = np.random.default_rng(0)
    wheel = 72 * np.arange(5)
    out = {}
    for name, p in [("one in ten", .1), ("one in five", .2), ("every other time", .5), ("always", 1.)]:
        A = (rng.random((20000, 5)) < p) * rng.random((20000, 5))
        A = A[A.sum(1) > 0]
        X = A @ unit(wheel)
        one = float(((A > 0).sum(1) == 1).mean())
        near = float((off(X, wheel).min(1) < 3).mean())   # dots within 3 degrees of a spoke; 1 in 12 by luck
        out[name] = {"dots": len(X), "just_one_idea": round(one, 3), "within_3_deg_of_a_spoke": round(near, 3)}
        sub = X[:3000]
        runs = [learn(sub, 5, s) for s in range(10)]
        best = min(runs, key=lambda r: r[2])
        out[name]["five_arrows"] = summary(sub, best[0], best[1])
        out[name]["worst_miss_deg"] = round(float(off(best[0], wheel).min(1).max()), 2)
        out[name]["miss_deg_per_start"] = [round(float(off(r[0], wheel).min(1).max()), 2) for r in runs]
        out[name]["starts_that_find_all_five"] = sum(bool((off(r[0], wheel).min(0) < 4).all()) for r in runs)
        if p == .1:
            out["path_star"] = best[3]
            out["starts"] = [[[round(a, 1) for a in q] for q in r[3][:61]] + [[round(a, 1) for a in r[3][-1]]] for r in runs]      # all ten, 60 steps and the end
            out["ten_arrows"] = [ten(sub, s, wheel) for s in range(10)]
    # the ring: any hour is as likely as any other
    hour = rng.uniform(0, 360, 3000)
    X = unit(hour) * (1 + .06 * rng.standard_normal((3000, 1)))
    for n in (4, 6, 8, 12):
        runs = sorted((learn(X, n, s) for s in range(8)), key=lambda r: r[2])
        out[f"ring_{n}"] = [dict(summary(X, r[0], r[1]), cost=round(r[2], 5)) for r in runs[:4]]
        if n == 8:
            out["path_ring"] = [r[3] for r in runs[:2]]
    OUT.write_text(json.dumps(out, indent=1))
    for k, v in out.items():
        if not k.startswith("path"):
            print(k, json.dumps(v))


if __name__ == "__main__":
    main()
