"""An invented map for sections 6 to 8. No model was trained: neighbourhoods are placed by hand.

Words start in one random 3D cloud and drift to a spot near their neighbourhood's centre. The curve starts at
ln 50,257 (a real number) and falls as the average distance left to travel falls. Label both "illustration".
Coordinates are (x, y, depth): the front view uses x and y. Writes ../data/map.json.
"""
import json, pathlib
import numpy as np

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
rng = np.random.default_rng(11)
towns = {  # centre, words
    "animals": ((-3.9, 1.7, .5), "cat dog ferret rabbit hamster fox weasel mouse horse".split()),
    "vehicles": ((3.9, 1.9, -.6), "car van truck bus tractor taxi lorry".split()),
    "days": ((.9, -.6, -2.8), "Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()),
    "food": ((.9, -.6, 2.8), "bread cheese soup butter apple pasta rice honey".split()),
    "movement": ((-2.9, -2.3, -.8), "chased ran jumped walked followed climbed crawled".split()),
    "rooms": ((4.4, -2.0, .8), "kitchen bedroom hall attic cellar office garage".split()),
    "feelings": ((.4, 2.6, 0), "happy sad angry calm proud afraid".split())}
STEPS, words, goal, town, rate = 240, [], [], [], []
for name, (c, ws) in towns.items():
    spots = []
    while len(spots) < len(ws):                                # keep labels from touching in the front view
        q = rng.normal(0, 1, 3) * (.85, .62, .45)
        if all(abs(q[0] - r[0]) > .75 or abs(q[1] - r[1]) > .27 for r in spots) and abs(q[0]) < 1.5 and abs(q[1]) < 1.05: spots.append(q)
    for w, q in zip(ws, spots):
        words.append(w); town.append(name); goal.append(np.add(c, q)); rate.append(rng.uniform(2.2, 4.5))
# A pair that touches from the front and is far apart in depth
i, j = words.index("Thursday"), words.index("cheese")
for w, g in dict(cat=(-3.65, 2.06, .45), ferret=(-3.25, 1.72, .5), rabbit=(-2.5, 2.5, .2), mouse=(-3.1, 1.0, .9), weasel=(-2.8, 1.15, .3)).items(): goal[words.index(w)] = np.array(g)     # the ferret ends next to the cat
goal[i] = np.array([.75, -.55, -2.9]); goal[j] = np.array([1.0, -.85, 2.9])
goal, rate = np.array(goal), np.array(rate)
start = rng.normal(0, 1, goal.shape) * (2.6, 1.5, 1.6); start = np.clip(start, (-6, -3.2, -3.5), (6, 3.2, 3.5))
u = np.linspace(0, 1, STEPS + 1)
left = np.exp(-rate[None] * 1.6 * u[:, None] ** 1.4)
v = np.clip((u - .3) / .7, 0, 1); left[:, words.index("ferret")] = 1 - v * v * (3 - 2 * v)          # rare, so it comes in last
wob = np.cumsum(rng.normal(0, .035, (STEPS + 1, *goal.shape)), 0); wob -= wob[:1]
paths = goal + (start - goal) * left[..., None] + wob * (left * (1 - left))[..., None] * 4
curve = 3.4 + (np.log(50257) - 3.4) * left.mean(1); curve[1:] += rng.normal(0, .05, STEPS) * np.linspace(1, .5, STEPS)
json.dump({"words": words, "town": town, "paths": paths.round(3).tolist(), "loss": curve.round(3).tolist()}, open(OUT / "map.json", "w"))
near = lambda P, w: [words[k] for k in np.argsort(np.linalg.norm(P - P[words.index(w)], axis=1))[1:4]]
print(len(words), "words; loss %.2f to %.2f" % (curve[0], curve[-1]), "| x,y extent", np.abs(paths[..., :2]).max((0, 1)).round(2))
print("nearest to ferret: start", near(paths[0], "ferret"), "half", near(paths[120], "ferret"), "end", near(paths[-1], "ferret"))
assert "cat" in near(paths[-1], "ferret")[:2]
beam = np.array([-.8, .6, 0]); s = paths[-1] @ beam; pets = np.array(town) == "animals"                     # section 8: the searchlight
print("shadow along the beam: animals %.2f to %.2f, all others up to %.2f" % (s[pets].min(), s[pets].max(), s[~pets].max())); assert s[pets].min() > s[~pets].max() + .3
d = paths[-1][i] - paths[-1][j]; print("Thursday and cheese: %.2f apart from the front, %.2f in 3D" % (np.hypot(*d[:2]), np.linalg.norm(d)))
