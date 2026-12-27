"""The tree in the road (section 5) and the marks for two words (section 4). Nothing is trained; everything is worked out.
The teacher passes the tree on the left or on the right, half the time each. The student only has one hump to give.
    python3 experiments/two_ways.py   ->  data/two_ways.json"""
import json, math, pathlib

SIDE, SPREAD, TREE = 1.0, 0.3, 0.5          # where the teacher drives, how much it wobbles, half the width of the tree
XS = [-6 + 12 * i / 2400 for i in range(2401)]; DX = XS[1] - XS[0]


def hump(x, m, s): return math.exp(-((x - m) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))
def teacher(x): return (hump(x, -SIDE, SPREAD) + hump(x, SIDE, SPREAD)) / 2
def kl(p, q): return sum(p(x) * math.log2(max(p(x), 1e-300) / max(q(x), 1e-300)) for x in XS) * DX
def hits(p): return sum(p(x) for x in XS if abs(x) < TREE) * DX


best = {}
for name in ("cover", "own words"):
    grid = []
    for m in [i / 20 for i in range(0, 31)]:
        for s in [0.1 + i / 20 for i in range(0, 31)]:
            q = lambda x: hump(x, m, s)
            grid.append((kl(teacher, q) if name == "cover" else kl(q, teacher), m, s))
    d, m, s = min(grid)
    best[name] = dict(middle=m, spread=round(s, 2), bricks=round(d, 2), hits_tree=round(hits(lambda x: hump(x, m, s)), 3))
best["teacher hits tree"] = round(hits(teacher), 3)

words = {"close": (1 / 4, 1 / 2), "never": (1 / 2, 1 / 16)}          # invented: chance from the student, from the teacher
best["marks"] = {w: dict(student=s, teacher=t, bricks=math.log2(t / s)) for w, (s, t) in words.items()}
out = pathlib.Path(__file__).parent.parent / "data" / "two_ways.json"
out.write_text(json.dumps(best, indent=1)); print(out.read_text())
