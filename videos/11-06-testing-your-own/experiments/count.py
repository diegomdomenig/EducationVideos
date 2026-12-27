"""Our own example: a guest house, fifty questions, three versions of the instructions. Nothing here was measured; no model was run.
Checks every count that the film says aloud:   python3 experiments/count.py
Labels: R makes up a rule, M misses the guest's problem, F gives away a full room, B buries the answer, G leaves a gap, . fine"""
import json, pathlib
from collections import Counter
from math import comb

rows = json.loads((pathlib.Path(__file__).parent.parent / "data" / "answers.json").read_text())["answers"]
v = {k: [r[k] for r in rows] for k in ("v1", "v2", "v3")}


def coins(a, b):
    """Two-sided chance that a + b fair coins split at least this unevenly."""
    n, k = a + b, max(a, b)
    return min(1, 2 * sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n)


def moved(old, new, kind=None):
    """(repaired, broken): questions that had this failure and lost it, and the other way round. Without a kind: any failure."""
    bad = (lambda x: x == kind) if kind else (lambda x: x != ".")
    return sum(bad(o) and not bad(n) for o, n in zip(old, new)), sum(bad(n) and not bad(o) for o, n in zip(old, new))


assert len(rows) == 50 and [r["n"] for r in rows] == list(range(1, 51))
assert Counter(v["v1"]) == {".": 30, "R": 7, "M": 5, "F": 4, "B": 2, "G": 2}
assert Counter(v["v2"]) == {".": 33, "R": 1, "M": 8, "F": 4, "B": 2, "G": 2}
assert Counter(v["v3"]) == {".": 39, "R": 1, "M": 2, "F": 4, "B": 2, "G": 2}
assert all(bool(r["note"]) == (r["v1"] != ".") for r in rows)
assert moved(v["v1"], v["v2"]) == (6, 3) and moved(v["v1"], v["v2"], "R") == (6, 0) and moved(v["v1"], v["v2"], "M") == (0, 3)
print("first change:  all", moved(v["v1"], v["v2"]), " rules", moved(v["v1"], v["v2"], "R"), " problems", moved(v["v1"], v["v2"], "M"))
for a, b in ((6, 3), (6, 0), (3, 0)): print(f"  {a} to {b}: luck does this {coins(a, b):.3f}, one time in {1 / coins(a, b):.1f}")
print("second change: all", moved(v["v2"], v["v3"]), f" chance {coins(*moved(v['v2'], v['v3'])):.3f}")

bad, good = 5, 45
for name, caught, alarms in (("always 'no'", 0, 0), ("the second judge", 4, 3)):
    print(f"judge, {name}: catches {caught}/{bad}, false alarms {alarms}/{good} = {alarms / good:.1%}, agrees {(caught + good - alarms) / 50:.0%}")
print(f"five of the fifty at random miss all seven made-up rules: {comb(43, 5) / comb(50, 5):.3f}")
print(f"a failure in 1 of 50 conversations isn't among fifty: {0.98 ** 50:.3f}")
