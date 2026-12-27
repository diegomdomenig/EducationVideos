"""Two juries, two dice. A toy, not a model of any real conference; nothing is trained.
Every entry has one die for how good it is (both juries see the same one) and one die per jury for taste.
A jury gives a ribbon when its two dice add up to 9 or more.
Run: python3 two_juries.py   -> prints the exact shares and writes ../data/two_juries.json"""
import json, pathlib, random
from fractions import Fraction as F

LINE, N, RUNS, D = 9, 166, 10_000, range(1, 7)
p = {q: F(sum(q + t >= LINE for t in D), 6) for q in D}          # chance of a ribbon, given the goodness die
one = sum(p.values()) / 6                                        # ribbon from one jury
both = sum(x * x for x in p.values()) / 6                        # ribbon from both
exact = dict(ribbon=one, both=both, comes_back=both / one, disagree=2 * (one - both), neither=1 - 2 * one + both,
             six_turned_away=1 - p[6], six_among_ribbons=p[6] / 6 / one, six_among_turned_away=(1 - p[6]) / 6 / (1 - one))
print("chance of a ribbon by goodness:", {q: str(x) for q, x in p.items()})
for k, v in exact.items(): print(f"{k:24}{str(v):>8}{float(v):8.3f}")
print("expected for 166:", {k: round(float(N * exact[k]), 1) for k in ("ribbon", "both", "disagree", "neither")}, " real 2014: 44/43, 22, 43, 101")

# With a bell curve instead of dice, half of the spread shared and half of the entries accepted, two in three come back:
# the two lines cross at 60 degrees, so the slice that both accept is 120 of the 180 degrees that one accepts.

# The tray of section 6: every goodness meets every roll once, in front of one jury.
tray = [[q, x, q + x >= LINE] for q in D for x in D]; home = [c for c in tray if not c[2]]
count = dict(cheeses=36, ribbons=36 - len(home), ribbons_on_sixes=sum(c[2] for c in tray if c[0] == 6), home=len(home), sixes_home=sum(c[0] == 6 for c in home))
print("tray, one jury:", count, "->", F(count["sixes_home"], count["home"]), "  neither of two juries:", F(1, 6) * (1 - p[6]) ** 2 / exact["neither"])
assert F(count["sixes_home"], count["home"]) == exact["six_among_turned_away"] == F(1, 13)

rng = random.Random(1405); runs = []
for _ in range(RUNS):
    jars = [(rng.randint(1, 6), rng.randint(1, 6), rng.randint(1, 6)) for _ in range(N)]
    a = [q + x >= LINE for q, x, _ in jars]; b = [q + y >= LINE for q, _, y in jars]
    runs.append((sum(x and y for x, y in zip(a, b)), sum(a), sum(b), jars))
back = sorted(r[0] / r[1] for r in runs)
band = [back[int(RUNS * x)] for x in (0.025, 0.5, 0.975)]
print("share that comes back, 95% of 10,000 shows:", [round(x, 2) for x in band])
# The show drawn in the film: the first run that lands on the rounded expected counts, so it's typical by choice.
show = next(r for r in runs if r[:3] == (23, 46, 46))
out = dict(tag="illustration", line=LINE, exact={k: [str(v), round(float(v), 4)] for k, v in exact.items()},
           tray=tray, tray_counts=count, comes_back_95=[round(x, 3) for x in band], show=[list(j) for j in show[3]])
pathlib.Path(__file__).parent.parent.joinpath("data/two_juries.json").write_text(json.dumps(out) + "\n")
