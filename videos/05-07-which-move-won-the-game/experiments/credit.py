"""Values, credits and a learned critic on the Countdown tree of 5.4, in coins: a win pays 27, a miss 0.
Runs in about a second:   python3 experiments/credit.py   Writes data/critic.json."""
import itertools, json, pathlib, random
from fractions import Fraction as F

WIN = 27


def moves(s):
    out = []
    for i, j in itertools.combinations(range(len(s)), 2):
        a, b = max(s[i], s[j]), min(s[i], s[j]); rest = tuple(s[k] for k in range(len(s)) if k not in (i, j))
        out += [(f"{a}{sign}{b}", (v, *rest)) for sign, v in (("+", a + b), ("-", a - b), ("x", a * b))]
    return out


def equal(s): return [F(1, len(moves(s)))] * len(moves(s))
def always_adds(s): return [F(int(m == "15+7")) for m, _ in moves(s)] if sorted(s) == [7, 15] else equal(s)


def value(s, policy=equal):
    if len(s) == 1: return F(WIN * (s[0] == 22))
    return sum(p * value(x, policy) for p, (_, x) in zip(policy(s), moves(s)))


def credits(path, policy=equal, wrong={}):
    """Change in value along a path. `wrong` replaces the critic's number for a position (sorted numbers)."""
    s, v = (3, 5, 7), []
    look = lambda s: F(wrong[tuple(sorted(s))]) if tuple(sorted(s)) in wrong else value(s, policy)
    v.append(look(s))
    for m in path: s = dict(moves(s))[m]; v.append(look(s))
    c = [b - a for a, b in zip(v, v[1:])]
    assert sum(c) == v[-1] - v[0]
    return "values " + " ".join(map(str, v)), "credits " + " ".join(f"{float(x):+g}" for x in c), "sum", str(sum(c))


start = (3, 5, 7)
print("start", value(start), "| after each first move", {m: str(value(x)) for m, x in moves(start)})
print("won           ", *credits(["5x3", "15+7"]))
print("lost, 5x3 -7  ", *credits(["5x3", "15-7"]))
print("lost, 5+3 +7  ", *credits(["5+3", "8+7"]))
print("won, knows end", *credits(["5x3", "15+7"], always_adds))
print("won, critic 0 ", *credits(["5x3", "15+7"], wrong={(7, 15): 0}))

# At every position, the average credit over the moves is zero
for s in [start] + [x for _, x in moves(start)]:
    assert sum(p * (value(x) - value(s)) for p, (_, x) in zip(equal(s), moves(s))) == 0

# The dial. Credit of 5x3 = (w - 1) + dial * (coins - w), where w is what the critic says about 15 and 7
print("\ncredit of 5x3 (truth: +8), games that begin with 5x3")
for w in (9, 0):
    for dial in (F(0), F(1, 2), F(19, 20), F(1)):
        hit, miss = [w - 1 + dial * (r - w) for r in (WIN, 0)]; mean = (hit + 2 * miss) / 3
        spread = float((hit - mean) ** 2 / 3 + 2 * (miss - mean) ** 2 / 3) ** .5
        assert mean - 8 == (1 - dial) * (w - 9)
        print(f"  critic says {w}, dial {float(dial):.2f}: win {float(hit):+6.2f}, miss {float(miss):+6.2f}, average {float(mean):+5.2f}, error {float(mean - 8):+5.2f}, spread {spread:5.2f}")

print(f"\nfirst three games through 15 and 7 all miss: {(2 / 3) ** 3:.3f}")

# A critic learned from games: the average payout of the games that went through a position. First run drawn, seed 0
rng = random.Random(0); seen, paid = {}, {}; log = []
for g in range(1, 2701):
    s = start; way = ["start"]
    while len(s) > 1:
        m, s = rng.choice(moves(s)); way.append(m)
    r = WIN * (s[0] == 22)
    for k in ("start", way[1]): seen[k] = seen.get(k, 0) + 1; paid[k] = paid.get(k, 0) + r
    log.append([way[1], way[2], r])
    if g in (27, 54, 100, 270, 500, 1000, 2700):
        n = seen.get("5x3", 0); print(f"after {g:4} games: start {paid['start'] / g:5.2f} (truth 1), 15 and 7 seen {n:3} times, {paid.get('5x3', 0) / max(n, 1):5.2f} (truth 9)")
third = [i + 1 for i, x in enumerate(log) if x[0] == "5x3"][:6]
print("first games through 15 and 7:", [(i, log[i - 1][1], log[i - 1][2]) for i in third])
pathlib.Path(__file__).parents[1].joinpath("data/critic.json").write_text(json.dumps({"seed": 0, "columns": ["first", "second", "coins"], "games": log[:1000]}, separators=(",", ":")))
