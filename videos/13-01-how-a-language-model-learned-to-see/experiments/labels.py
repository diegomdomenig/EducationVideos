"""The wall of eight paintings and eight labels in 13.1. An illustration, not a model.

Every painting and every label is a bag of the things in it, scrambled by a
fixed random table. A picture table and a word table turn both into arrows of
equal length, and the race of 9.3 (each painting against all labels, each label
against all paintings) nudges the two tables. No pictures, no text, no network
beyond those two tables. Runs in about a second.

Writes data/labels.json: the light of the 8 x 8 panes at many moments (the mean of
the two chances, along the row and down the column), and single things against
single words. Then it leaves out paintings, with 100 random starts each.
"""
import json
from pathlib import Path

import numpy as np

THINGS = ["dog", "cat", "fox", "red chair", "snow", "boat", "harbour",
          "lighthouse", "night", "oranges", "bowl", "umbrella", "rain"]
PAIRS = [("dog", "red chair"), ("cat", "red chair"), ("dog", "snow"),
         ("fox", "snow"), ("boat", "harbour"), ("lighthouse", "night"),
         ("oranges", "bowl"), ("umbrella", "rain")]
SHARP, RATE, STEPS = 8.0, 0.004, 600
KEEP = [*range(0, 26), 30, 35, 40, 50, 60, 75, 100, 150, 200, 300, 450, 600]

n = len(THINGS)
bag = lambda things: sum(np.eye(n)[THINGS.index(t)] for t in things)


def arrows(x, table):
    raw = x @ table
    size = np.linalg.norm(raw, axis=1, keepdims=True)
    return raw / size, size


def chances(scores):
    e = np.exp(SHARP * (scores - scores.max(1, keepdims=True)))
    return e / e.sum(1, keepdims=True)


def pull(x, grad, unit, size):
    return x.T @ ((grad - unit * (grad * unit).sum(1, keepdims=True)) / size)


def race(pairs, seed, steps=STEPS):
    """Yields (step, chances along rows, chances down columns), and at the end single things against single words."""
    rng = np.random.default_rng(seed)
    eye = np.linalg.qr(rng.normal(size=(n, n)))[0]   # what a thing looks like
    pen = np.linalg.qr(rng.normal(size=(n, n)))[0]   # how it is written
    X, Y = (np.array([bag(p) for p in pairs]) @ q for q in (eye, pen))
    P, W = rng.normal(size=(n, 16)) * 0.3, rng.normal(size=(n, 16)) * 0.3
    right = np.eye(len(pairs))
    for step in range(steps + 1):
        a, sa = arrows(X, P)
        b, sb = arrows(Y, W)
        rows, cols = chances(a @ b.T), chances(b @ a.T).T
        yield step, rows, cols
        g = SHARP * ((rows - right) + (cols - right)) / 2
        dp, dw = pull(X, g @ b, a, sa), pull(Y, g.T @ a, b, sb)
        P, W = P - RATE * dp, W - RATE * dw
    yield "words", arrows(eye, P)[0] @ arrows(pen, W)[0].T, None


out = {"things": THINGS, "pairs": PAIRS, "steps": [], "light": []}
near = {(0, 1): "chair", (2, 3): "snow"}
for step, rows, cols in race(PAIRS, 13):
    if step == "words":
        out["single_scores"] = rows.round(3).tolist()
    elif step in KEEP:
        light = (rows + cols) / 2
        out["steps"].append(step)
        out["light"].append(light.round(4).tolist())
        off = {k: (light[i, j] + light[j, i]) / 2 for (i, j), k in near.items()}
        wrong = light * (1 - np.eye(8))
        if step % 5 == 0:
            print(step, "diagonal", light.diagonal().mean().round(2), {k: float(x.round(3)) for k, x in off.items()},
                  "brightest wrong pane", tuple(int(q) for q in np.unravel_index(wrong.argmax(), (8, 8))), wrong.max().round(3))
assert (light.argmax(1) == np.arange(8)).all() and off["snow"] > off["chair"]


def without(*gone, note):
    pairs = [p for p in PAIRS if p not in gone]
    hits = 0
    for seed in range(100):
        *_, (_, one, _) = race(pairs, seed, 300)
        hits += one[0].argmax() == 0
    print(f"{note}: 'dog' is the dog's nearest word in {hits} of 100")
    out.setdefault("without", {})[note] = int(hits)


cat, dog2, fox = PAIRS[1], PAIRS[2], PAIRS[3]
without(note="all eight")
without(fox, note="no fox")
without(cat, fox, note="no cat, no fox")
without(dog2, note="dog only on the chair")
without(PAIRS[0], note="dog only in the snow")
without(dog2, cat, note="dog only on the chair, no cat")
path = Path(__file__).parent.parent / "data" / "labels.json"
path.write_text(json.dumps(out))
