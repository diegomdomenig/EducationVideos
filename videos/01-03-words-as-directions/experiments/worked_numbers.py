"""Every number worked by hand in the script, plus the four-dot pull in section 5.

The answer arrows and the "who follows what" table are invented. Nothing here is a network:
each dot is two numbers, moved by the rule "towards the true answer, away from the average guess".
Writes ../data/pull.json.
"""
import json, pathlib
import numpy as np

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()

# Section 4: dot product and softmax
h, words = np.array([2., 1.]), {"mouse": (.4, 1.2), "ball": (1., -1.), "parliament": (-1.2, .4)}
V = np.array(list(words.values())); s = V @ h
print("scores", dict(zip(words, s)), "exp", np.exp(s).round(2), "softmax", (100 * soft(s)).round(1))
for w, v in words.items():
    shadow = np.dot(v, h) / np.linalg.norm(h); print(f"  {w}: shadow {shadow:.3f} x length {np.linalg.norm(h):.3f} = {shadow * np.linalg.norm(h):.2f}")

# Section 5: one step by hand
A, names = np.array([[1., 1.], [1., -1.], [-2., 0.]]), ["chased", "slept", "parked"]
cat, rate = np.array([-1., 0.]), .5
p = soft(A @ cat); guess = p @ A; pull = A[0] - guess; new = cat + rate * pull
print("before", (100 * p).round(1), "average guess", guess.round(2), "pull", pull.round(2), "new place", new.round(2), "after", (100 * soft(A @ new)).round(1))

# Section 5: many steps. Pets are followed by the same words, in the same proportions; so are vehicles.
rng = np.random.default_rng(4)
start = {"cat": (-1., 0.), "ferret": (-.6, 1.7), "car": (1.5, .9), "van": (.7, -1.7)}
follow = {"cat": (.5, .45, .05), "ferret": (.5, .45, .05), "car": (.05, .05, .9), "van": (.05, .05, .9)}
often = {"cat": 1, "ferret": .25, "car": 1, "van": .6}        # rare words are pulled less often
path = {w: [list(v)] for w, v in start.items()}
for t in range(400):
    for w in start:
        x = np.array(path[w][-1])
        if rng.random() < often[w]:
            k = rng.choice(3, p=follow[w]); r = .5 if w == "cat" and t == 0 else .1 / (1 + t / 120)   # small tugs, so the trails are readable
            if w == "cat" and t == 0: k = 0                   # the step worked by hand
            x = x + r * (A[k] - soft(A @ x) @ A)
        path[w].append(x.round(4).tolist())
for w in path: print(w, "start", path[w][0], "end", np.round(path[w][-1], 2), "predicts", (100 * soft(A @ np.array(path[w][-1]))).round())
print("cat-ferret distance: start %.2f, end %.2f" % tuple(np.linalg.norm(np.subtract(path["cat"][i], path["ferret"][i])) for i in (0, -1)))
json.dump({"answers": dict(zip(names, A.tolist())), "follow": follow, "paths": path}, open(OUT / "pull.json", "w"))

# Section 6 and 7
V_ = 50257; print("know-nothing loss: %.2f nats, %.2f bits" % (np.log(V_), np.log2(V_)))
R = np.array([[np.cos(1), -np.sin(1)], [np.sin(1), np.cos(1)]])
print("turning everything together changes scores by at most", np.abs((A @ R.T) @ (R @ new) - A @ new).max())
print("sentences lit by one:", 2 ** 6)
