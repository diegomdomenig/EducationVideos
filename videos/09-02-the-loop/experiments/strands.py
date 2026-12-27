"""The hundred strands of light of sections 5 to 7, into data/strands.json. An illustration: arranged to follow the calculations, not simulated.

first   step at which each strand slips for the first time (the k-th slip falls where 100 x 0.99^n has dropped by k)
events  second version, for each strand: its slips up to step 100, as [step, repaired]
mix     fifty easy tasks (99.5% per step) and fifty hard ones (95%): the step at which each goes out
"""
import json
import pathlib
import random


def drops(n, keep, last):
    """The step at which each of n strands goes out, so that the number left is always n x keep^step, rounded."""
    out, left = [], n
    for step in range(1, last + 1):
        now = round(n * keep ** step)
        out += [step] * (left - now)
        left = now
    return out + [9999] * left


rng = random.Random(3)
first = drops(100, .99, 300)
rng.shuffle(first)
slipped = [i for i in range(100) if first[i] <= 100]
assert len(slipped) == 63
best = None
for seed in range(4000):
    r = random.Random(seed)
    events = [[] for _ in range(100)]
    for i in slipped:
        step = first[i]
        while step <= 100:
            fixed = r.random() < .5
            events[i].append([step, fixed])
            if not fixed:
                break
            step += max(6, int(r.expovariate(.01)))
    dead = [e[-1][0] if e and not e[-1][1] else 9999 for e in events]
    if sum(d > 100 for d in dead) != 61:
        continue
    off = max(abs(sum(d > n for d in dead) - 100 * .995 ** n) for n in range(101))
    if best is None or off < best[0]:
        best = (off, seed, events)
off, seed, events = best
kind = [1] * 50 + [0] * 50
rng.shuffle(kind)
easy, hard = drops(50, .995, 300), drops(50, .95, 300)
rng.shuffle(easy)
rng.shuffle(hard)
mix = [[k, (hard if k else easy).pop()] for k in kind]
print(f"seed {seed}: never more than {off:.1f} strands away from 100 x 0.995^n;",
      f"no slip {sum(not e for e in events)}, repaired and alive {sum(bool(e) and e[-1][1] for e in events)}")
for n in (0, 1, 2, 50, 100, 300):
    print(n, sum(f > n for f in first), [sum(s > n for k, s in mix if k == h) for h in (0, 1)])
out = pathlib.Path(__file__).resolve().parent.parent / "data" / "strands.json"
out.write_text(json.dumps({"first": first, "events": events, "mix": mix}) + "\n")
