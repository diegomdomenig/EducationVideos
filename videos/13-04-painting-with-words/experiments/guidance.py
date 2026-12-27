"""The two winds of 13.4, worked out from a formula. Nothing is trained and nothing is downloaded.

The formula for the wind is the one of 13.3 (its experiments/wind.py): at a place x and a time t, every shell d gets the
weight  softmax of -|x - t d|^2 / (2 (1 - t)^2),  the shells are averaged with these weights, and the wind blows from x
towards that average. Here the wind is worked out twice, once over all shells and once over those labelled "fox":
    guided average  =  plain  +  strength * (with the word - plain)

120 painted shells: 60 foxes on the right, 60 lighthouses on the left. 75 shells are labelled "fox": all 60 foxes, and
15 lighthouses by mistake.

Run:  python3 experiments/guidance.py      (well under a minute; writes data/guidance.json)
"""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
STEPS = 100
SHOWN = 1          # the try with slightly wrong winds that the film shows, chosen because it flies past the last fox


def patch(rng, n, cx, cy=0.0, rx=0.8, ry=1.2):
    """n shells spread evenly over an oval patch of beach."""
    a, q = rng.uniform(0, 2 * np.pi, n), np.sqrt(rng.uniform(0, 1, n))
    return np.stack([cx + rx * q * np.cos(a), cy + ry * q * np.sin(a)], 1)


def beach(seed=1304):
    rng = np.random.default_rng(seed)
    shells = np.concatenate([patch(rng, 60, 1.7), patch(rng, 60, -1.7)])
    fox = np.arange(120) < 60
    says_fox = fox.copy(); says_fox[60 + rng.choice(60, 15, replace=False)] = True
    says_light = ~says_fox
    return shells, fox, says_fox, says_light, rng


def average(x, t, shells):
    """Weighted average of the shells, seen from the places x at time t."""
    l = -((x[:, None] - t * shells[None]) ** 2).sum(-1) / (2 * (1 - t) ** 2)
    l -= l.max(1, keepdims=True); w = np.exp(l); w /= w.sum(1, keepdims=True)
    return w @ shells


def fly(x, shells, chosen, strength, steps=STEPS, keep=False, wobble=0.0, seed=0, alike=0.0):
    """Follow the guided wind. wobble > 0 adds a small smooth error to each of the two winds. alike says how strongly the
    two errors go together: 0 for errors of their own, 1 for one and the same error in both."""
    r = np.random.default_rng(seed); K, P, A = r.normal(0, 1.5, (2, 6, 2)), r.uniform(0, 6.3, (2, 6)), r.normal(0, 1, (2, 6, 2))
    own = lambda i, x: wobble * np.cos(x @ K[i].T + P[i]) @ A[i] / np.sqrt(3)
    err = lambda i, x: own(0, x) if i == 0 else alike * own(0, x) + np.sqrt(1 - alike ** 2) * own(1, x)
    path = [x]
    for k in range(steps):
        t = k / steps
        plain, word = average(x, t, shells) + err(0, x), average(x, t, shells[chosen]) + err(1, x)
        x = x + (plain + strength * (word - plain) - x) / (1 - t) / steps
        if keep: path.append(x)
    return np.array(path) if keep else x


if __name__ == "__main__":
    shells, fox, says_fox, says_light, rng = beach()
    grains = rng.standard_normal((4000, 2)); out = {}
    edge = float(shells[fox, 0].max()); out["foxes: middle, left and right edge"] = [round(float(v), 2) for v in (shells[fox, 0].mean(), shells[fox, 0].min(), edge)]

    def report(end):
        d2 = ((end[:, None] - shells[None]) ** 2).sum(-1); i = d2.argmin(1); f = fox[i]
        c = np.sort(np.bincount(i[f], minlength=120))[::-1]
        return {"on a fox": round(float(f.mean()), 3), "fox shells reached, of 60": int((c > 0).sum()),
                "fewest fox shells that hold half of them": int((c.cumsum() < f.sum() / 2).sum() + 1),
                "spread left-right": round(float(end[f, 0].std()), 2), "spread up-down": round(float(end[f, 1].std()), 2),
                "median distance to nearest shell": round(float(np.median(np.sqrt(d2.min(1)))), 3),
                "share on bare sand": round(float((d2.min(1) > .04).mean()), 3)}

    for s in (0, 1, 2, 3, 5, 8): out[f"strength {s}"] = report(fly(grains, shells, says_fox, s))
    # Learned winds are never exact. Give each of the two a small smooth error of its own (typically 0.1 of the noise's
    # spread), ten times with different errors, and count the grains that end on bare sand, more than 0.2 from any shell.
    for alike, name in ((0.0, "errors of their own"), (0.9, "errors nine-tenths alike"), (1.0, "one and the same error")):
        for s in (1, 3, 8):
            bare, past = [], []
            for e in range(10):
                x = fly(grains[:800], shells, says_fox, s, wobble=0.1, seed=e, alike=alike)
                bare.append(round(float((((x[:, None] - shells[None]) ** 2).sum(-1).min(1) > .04).mean()), 2)); past.append(round(float((x[:, 0] > edge + .1).mean()), 2))
                if (s, e, alike) == (8, SHOWN, 0.0): out["the try in the film: typical landing place at strength 8"] = np.median(x, 0).round(2).tolist()
            out[f"strength {s}, {name}: share on bare sand, tries 0 to 9"] = bare
            out[f"strength {s}, {name}: share past the last fox, tries 0 to 9"] = past
    # The same beach with every label right
    for s in (1, 8): out[f"strength {s}, no wrong labels"] = report(fly(grains, shells, fox, s))
    # The very first arrow: where does it point, at the start of the flight? (The same from every place.)
    o = np.zeros((1, 2)); p, w = average(o, 0, shells)[0], average(o, 0, shells[says_fox])[0]
    out["first arrow points at"] = {"plain": p.round(2).tolist(), "with the word": w.round(2).tolist(),
                                    "strength 3": (p + 3 * (w - p)).round(2).tolist(), "strength 8": (p + 8 * (w - p)).round(2).tolist()}
    # The same grain, two words
    a, b = fly(grains, shells, says_fox, 3), fly(grains, shells, says_light, 3)
    isfox = lambda e: fox[((e[:, None] - shells[None]) ** 2).sum(-1).argmin(1)]
    out["strength 3: same grain, fox with the one word and lighthouse with the other"] = round(float((isfox(a) & ~isfox(b)).mean()), 3)
    # By hand, in steps on the sand: plain (1, 2), with the word (3, 1)
    p, w = np.array([1, 2]), np.array([3, 1]); out["by hand, strength 3"] = (p + 3 * (w - p)).tolist()
    # Other random beaches, as a check
    chk = []
    for seed in range(1, 9):
        S, F, sf, _, r = beach(seed); e = fly(r.standard_normal((1000, 2)), S, sf, 8); i = ((e[:, None] - S[None]) ** 2).sum(-1).argmin(1)
        c = np.sort(np.bincount(i[F[i]], minlength=120))[::-1]; chk.append(int((c.cumsum() < F[i].sum() / 2).sum() + 1))
    out["strength 8 on eight other beaches: shells that hold half"] = chk
    (HERE.parent / "data" / "guidance.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
