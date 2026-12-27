"""The stone yard of section 2 (illustration). No training: the pupil takes, for each kind of stone, the pile on which the teacher put most of them.
Two teachers with equally many mistakes, one scattered, one with a pattern.   python3 yard.py"""
import json, pathlib, random

KINDS = [(red, vein) for red in (0, 1) for vein in (0, 1)]
stones = [k for k in KINDS for _ in range(20)]                    # 80 stones, 20 of each kind; weak = has a vein
truth = [vein for _, vein in stones]
rng = random.Random(3)
pattern = {i for i, (red, vein) in enumerate(stones) if red and vein}   # every veined red stone goes on the good pile
scatter = {i for k in range(4) for i in rng.sample(range(20 * k, 20 * k + 20), 5)}   # five of each kind


def lesson(wrong):
    piles = [t ^ (i in wrong) for i, t in enumerate(truth)]
    rule = {k: int(2 * sum(p for p, s in zip(piles, stones) if s == k) > 20) for k in KINDS}
    pupil = [rule[s] for s in stones]
    return {"teacher_wrong": sum(p != t for p, t in zip(piles, truth)), "pupil_wrong": sum(p != t for p, t in zip(pupil, truth)),
            "calls_weak": [f"{'red' if r else 'pale'}, {'vein' if v else 'plain'}" for (r, v) in KINDS if rule[(r, v)]], "wrong": sorted(wrong)}


out = {"scattered": lesson(scatter), "pattern": lesson(pattern)}
pathlib.Path(__file__).parent.with_name("data").joinpath("yard.json").write_text(json.dumps(out, indent=1))
for k, v in out.items(): print(k, {a: b for a, b in v.items() if a != "wrong"})
