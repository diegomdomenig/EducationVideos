"""Section 6: teach the four-word toy something about the cat only, and see what it now expects of the ferret.

Starts where data/pull.json ends. A fourth answer, "pounced", begins as an arrow of length zero. The only sentence read is "the cat pounced".
Each time, the cat's row and all the answer arrows take one step down the slope (step size 0.5). The rows for ferret, car and van are never touched.
Nothing here is a trained network. Writes ../data/pounced.json.
"""
import json, pathlib
import numpy as np

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"; J = json.loads((DATA / "pull.json").read_text())
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()
A = np.array([*J["answers"].values(), [0., 0.]]); names = [*J["answers"], "pounced"]; E = {w: np.array(p[-1]) for w, p in J["paths"].items()}; ferret = E["ferret"].copy()
steps = [dict(answers=A.tolist(), words={w: v.tolist() for w, v in E.items()})]
for t in range(5):
    x = E["cat"].copy(); p = soft(A @ x); d = np.array([0, 0, 0, 1.]) - p          # how far each probability is from what happened
    E["cat"] = x + .5 * d @ A; A = A + .5 * np.outer(d, x); steps.append(dict(answers=A.tolist(), words={w: v.tolist() for w, v in E.items()}))
for t, s in enumerate(steps):
    print(t, {w: (100 * soft(np.array(s["answers"]) @ np.array(v))).round(1).tolist() for w, v in s["words"].items()}, "pounced arrow", np.round(s["answers"][3], 2))
c = lambda a, b: np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b))); s = steps[0]["words"]; print("angle cat-ferret %.0f degrees" % c(np.array(s["cat"]), np.array(s["ferret"])), "| cat-car %.0f" % c(np.array(s["cat"]), np.array(s["car"])))
assert np.allclose(E["ferret"], ferret)
json.dump(dict(names=names, steps=steps), open(DATA / "pounced.json", "w"))
