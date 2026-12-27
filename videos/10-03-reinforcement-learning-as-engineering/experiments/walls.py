"""The four walls of the film, answer by answer: the k-th answer has the same length in all of them, so it can slide from one to the next.   python3 walls.py"""
import json, pathlib
import numpy as np
import timeline as T

out, K = {}, 520
for k, end in zip("ABCD", (360, 340, 260, 170)):
    run = T.RUNS[k](end, 19); w = run[0]
    if k in "CD": w = [a for a in w if a[2] < end]; w = sorted(w, key=lambda a: (round(a[1], 2), a[0]))
    out[k] = dict(write=[[i, round(a, 2), round(b, 2)] for i, a, b in w[:K]], learn=[[round(a, 2), round(b, 2)] for a, b in run[1][:20]], loads=[round(t, 2) for t in run[3]["loads"] if t < 135] if k in "CD" else [])
    print(k, len(out[k]["write"]), len(out[k]["learn"]), "steps in two hours:", sum(b <= 120 for a, b in out[k]["learn"]), "loads", len([1 for t in out[k]["loads"] if t < 120]))
L = {k: np.array([b - a for _, a, b in out[k]["write"]]) for k in out}
print("starts at 120:", {k: int(sum(a < 120 for _, a, _ in out[k]["write"])) for k in out}); print("largest difference in length A to C, D:", abs(L["A"][:430] - L["C"][:430]).max(), abs(L["A"][:430] - L["D"][:430]).max())
pathlib.Path(__file__).parents[1].joinpath("data/walls.json").write_text(json.dumps(out, separators=(",", ":")))
