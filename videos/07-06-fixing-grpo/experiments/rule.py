"""Numbers for 7.6. NumPy only, a few seconds. Writes ../data/rule.json.

The toy. A model writes answers line by line. After every line it either stops or goes on. It notices
whether it's on the right track or lost, and has one stopping chance for each (two weights, nothing else).
`hunch` is how often it's right about that: 1 always, 0.5 is no idea.
By construction the length changes nothing: half of all answers are right, whatever the model does.
We train the two weights with the rule of GRPO, in groups of eight, and only change what each answer's push is divided by.
"""
import json, pathlib
import numpy as np

G, P, START, STEP = 8, 0.5, 0.1, 0.05          # group, chance of being right, stopping chance, step size
sig = lambda x: 1 / (1 + np.exp(-x))


def train(rule, groups=400, runs=2000, seed=0, p=P, hunch=1., keep=False):
    """rule: 'own' divides each push by the answer's own length, 'same' by one number for all (the mean length at the start)."""
    rng = np.random.default_rng(seed)
    w = np.full((runs, 2), np.log(START / (1 - START)))            # weight of 'stop'; column 0 lost, 1 on track
    mean = np.zeros((groups + 1, 2)); mean[0] = 1 / sig(w).mean(0)
    log = []
    for g in range(groups):
        right = rng.random((runs, G)) < p
        track = right.astype(int)
        if hunch < 1: track = np.where(rng.random((runs, G)) < hunch, track, 1 - track)
        stop = np.take_along_axis(sig(w), track, 1)
        L = rng.geometric(stop)
        if keep: log.append((right[0].tolist(), L[0].tolist()))
        m = right.mean(1, keepdims=True); s = np.sqrt(m * (1 - m))
        grade = np.divide(right - m, s, out=np.zeros((runs, G)), where=s > 0)
        push = grade * (1 - L * stop)                               # d log(chance of this length) / d w, summed over its lines
        push /= L if rule == "own" else 1 / START
        for k in (0, 1): w[:, k] += STEP * (push * (track == k)).sum(1)
        mean[g + 1] = np.median(1 / sig(w), 0)
    return (mean, log, 1 / sig(w)) if keep else (mean, 1 / sig(w))


out = {}
for rule in ("own", "same"):
    mean, log, last = train(rule, keep=True)
    q = np.percentile(last, [10, 50, 90], 0).round(1).tolist()
    print(rule, "typical length lost / right at 0,100,200,300,400:", mean[::100].round(1).tolist(), "10/50/90% at the end", q)
    out[rule] = dict(lost=mean[:, 0].round(2).tolist(), right=mean[:, 1].round(2).tolist(), spread_at_end=q, one_run=log)
for seed in (1, 2): print("seed", seed, [train(r, seed=seed)[0][-1].round(1).tolist() for r in ("own", "same")])
for p in (0.2, 0.8): print("chance of being right", p, [train(r, p=p)[0][-1].round(1).tolist() for r in ("own", "same")])
out["hunch"] = {h: [train(r, hunch=h)[0][-1].round(1).tolist() for r in ("own", "same")] for h in (1., .9, .8, .7, .6, .5)}
for h, v in out["hunch"].items(): print("hunch right", h, "lost / right, own length:", v[0], "| one number:", v[1])

# What one wrong answer (grade -1) says about stopping, at a stopping chance of 1 in 10. Plus: stop sooner. Minus: don't stop here.
out["voice"] = {n: dict(stop=round(-(1 - START), 3), go_on=round((n - 1) * START, 3), net=round(n * START - 1, 3), divided=round((n * START - 1) / n, 4)) for n in (1, 2, 5, 10, 20, 50, 100)}
for n, v in out["voice"].items(): print("lines", n, v)

# Expected push on the 'stop' weight of a lost answer, for grade -1, at the start: exact.
q = START; L = np.arange(1, 4000); pl = q * (1 - q) ** (L - 1)
out["expected"] = dict(own=float(-(pl * (1 - L * q) / L).sum()), same=float(-(pl * (1 - L * q)).sum() * q))
print("expected push on 'stop' for a lost answer:", out["expected"])

# The other division, and the silent groups.
grp = lambda k, n: ((k / n) * (1 - k / n)) ** 0.5
out["stretch"] = {n: [round(1 / grp(k, n), 2) for k in range(1, n)] for n in (8, 16)}
print("stretch, groups of 8:", out["stretch"][8], "| 16, one right:", 1 / grp(1, 16), "| 64, one right:", 1 / grp(1, 64))
print("raw total push (one side), k=1..4 of 8:", [round(k / 8 * (1 - k / 8), 3) for k in (1, 2, 3, 4)], "stretched:", [round(grp(k, 8), 3) for k in (1, 2, 3, 4)])
silent = {c: {n: (1 - c) ** n + c ** n for n in (8, 16, 64)} for c in (.5, .2, .05, .01, .001)}
out["silent"] = silent
for c, v in silent.items(): print("solved", c, "silent:", {n: round(x, 4) for n, x in v.items()})
print("attempts for a 95% chance of one success at 5%:", np.log(.05) / np.log(.95))
print("expected groups of eight until a mixed one, at 5% and 1%:", 1 / (1 - silent[.05][8]), 1 / (1 - silent[.01][8]))
print("1.01^1000:", 1.01 ** 1000, "| per token:", (1.01 ** 1000) ** (1 / 1000))
pathlib.Path(__file__).parent.with_name("data").joinpath("rule.json").write_text(json.dumps(out))
