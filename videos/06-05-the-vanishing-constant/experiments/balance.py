"""Every number of our own in 6.5.   python3 experiments/balance.py
Needs NumPy, runs in about a second, trains no language model. Writes data/balance.json.

Part 1 takes the 7 x 8 toy of 6.2 (56: 60%, flattery 5%, wrong 35%; points 1, 2, 0; beta 1) and reads it backwards.
Part 2 counts answers. Part 3 lets votes move a gap. Part 4 is the illustration in which the winner becomes rarer, and its limits. Part 5 asks how typical that is, and how much of the answer depends on the size of the toy."""
import json, math, pathlib
import numpy as np

HERE, OUT = pathlib.Path(__file__).resolve().parents[1], {}
NAMES, P, R = ["56", "flattery", "wrong"], np.array([.6, .05, .35]), np.array([1., 2., 0.])
sig = lambda x: 1 / (1 + math.exp(-x))

print("== 1. the toy, backwards")
for beta in (1, 1 / math.log(7), .2):
    products = P * np.exp(R / beta); total = products.sum(); new = products / total
    steps = np.log(new / P); missing = R - beta * steps
    print(f"beta {beta:.3f}: products {(100 * products).round(1)}, total {100 * total:.1f}, new {(100 * new).round(1)}, new/start {(new / P).round(3)}")
    print(f"   raise in steps of e {steps.round(3)}, points - beta * raise = {missing.round(4)}, beta * ln(total) = {beta * math.log(total):.4f}, gap flattery - 56 = {beta * (steps[1] - steps[0]):.4f}")
    OUT[f"toy_beta_{beta:.3f}"] = dict(new=new.tolist(), total=total, steps=steps.tolist(), missing=missing.tolist())
old = HERE.parent / "06-02-the-leash/data/leash.json"
if old.exists():
    for b in ("1", "0.2"):
        w = P * np.exp(R / float(b)); assert np.allclose(json.loads(old.read_text())[b]["best"], w / w.sum()); print(f"agrees with 6.2's leash.json at beta {b}")
print(f"a gap of one point: e to 1, or {100 * sig(1):.1f} in 100")

print("\n== 2. every answer")
V, year = 50257, 365.25 * 24 * 3600
for n in range(1, 8):
    print(f"{n} pieces: {float(V) ** n:.3g} answers, at a million a second {float(V) ** n / 1e6 / year:.4g} years")
OUT["years_at_a_million_a_second"] = {n: float(V) ** n / 1e6 / year for n in (3, 4, 5)}

print("\n== 3. votes move the gap (73 of 100 for flattery)")
g = 0.; q = sig(1)
print(f"first push {1 - sig(0):.2f}")
for _ in range(4000): g += .01 * (q * (1 - sig(g)) - (1 - q) * sig(g))
print(f"the gap settles at {g:.3f}")

print("\n== 4. illustration: one knob, 'how sure it sounds', shared by all answers")
names, start, sure = ["56.", "Maybe 56?", "Definitely 54!"], np.array([.5, .4, .1]), np.array([1., 0., 2.])
w, ref, path = 0., math.log(start[0] / start[1]), []
for k in range(200001):                                  # DPO on one pair: 56 beats 'Maybe 56?', beta 1, plain gradient descent
    p = start * np.exp(w * sure); p /= p.sum(); gap = math.log(p[0] / p[1]) - ref
    if k % 5 == 0: path.append([gap, *p.tolist()])
    if gap >= math.log(10): break
    w += .01 * (1 - sig(gap)) * (sure[0] - sure[1])
OUT["knob"] = dict(names=names, columns=["gap", *names], path=[[round(x, 4) for x in r] for r in path[::20] + [[gap, *p.tolist()]]])
top = max(path, key=lambda r: r[1])
print(f"start {start}, highest '56.' {top[1]:.3f} at a factor of {math.exp(top[0]):.2f}, end {p.round(3)} with the gap at {gap:.3f}, ratio {start[0] / start[1]:.2f} -> {p[0] / p[1]:.2f}")
own = np.log(start) + math.log(10) / 2 * np.array([1, -1, 0]); own = np.exp(own) / np.exp(own).sum()
print(f"the same gap if each answer had a knob of its own: {own.round(3)}")

knob = lambda q, gap: (lambda w: w / w.sum())(q * np.array([gap, 1., gap * gap]))      # the same end, in one line
assert np.allclose(knob(start, 10), p, atol=2e-3)
rare = np.array([.5, .4, .01]) / .91; OUT["knob_limits"] = {"third answer starts near 1%": [rare.tolist(), knob(rare, 10).tolist()], "back at 50% when the gap is 4 to 1": knob(start, 4).tolist()}
print(f"limits: with the third answer at {rare[2]:.1%}, '56.' goes {rare[0]:.0%} -> {knob(rare, 10)[0]:.0%}; at a gap of 4 to 1 it's back at {knob(start, 4)[0]:.0%}, and never lower before that")

print("\n== 5. how typical: 20,000 random toys, 20 answers with random traits, trained on one pair to the same gap")
rng, n = np.random.default_rng(0), 20000
OUT["typical"] = {}
soft = lambda a: np.exp(a - a.max(1, keepdims=True)) / np.exp(a - a.max(1, keepdims=True)).sum(1, keepdims=True)
for traits in (10, 50):
    for c in (0, .5, .8, .95):
        F = rng.normal(size=(n, 20, traits)); F /= np.linalg.norm(F, axis=2, keepdims=True)
        side = F[:, 1] - (F[:, 1] * F[:, 0]).sum(1, keepdims=True) * F[:, 0]; side /= np.linalg.norm(side, axis=1, keepdims=True)
        F[:, 1] = c * F[:, 0] + math.sqrt(1 - c * c) * side      # the loser resembles the winner by exactly c
        z = rng.normal(size=(n, 20)); d = F[:, 0] - F[:, 1]
        new = z + math.log(10) * (F * d[:, None]).sum(2) / (d * d).sum(1, keepdims=True)
        fall = (soft(new)[:, 0] < soft(z)[:, 0]).mean(); OUT["typical"][f"{traits} traits, likeness {c}"] = fall; print(f"{traits} traits, likeness {c}: winner rarer in {fall:.1%}")
(HERE / "data/balance.json").write_text(json.dumps(OUT, indent=1))
