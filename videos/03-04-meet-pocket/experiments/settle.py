"""The ball that can't settle: 3.2's ravine, seen with a shaking ground, and what happens when the step is cut.
Loss = 1/2 (x^2 + EPS y^2). Every batch adds random noise to the slope. The average of many balls, plain descent.
Simulated, for the pictures of sections 5 and 6 ("illustration" on screen). Run: python3 settle.py"""
import json, pathlib
import numpy as np

EPS, STEPS, BALLS, NOISE = 0.002, 3000, 4000, 1.0


def run(plan, seed=0):
    rng = np.random.default_rng(seed); x = np.full(BALLS, 3.0); y = np.full(BALLS, 45.0); wall, floor = [], []
    for t in range(STEPS):
        s = plan(t); wall.append(np.mean(x**2) / 2); floor.append(np.mean(y**2) * EPS / 2)
        x = x - s * (x + NOISE * rng.standard_normal(BALLS)); y = y - s * (EPS * y + NOISE * np.sqrt(EPS) * rng.standard_normal(BALLS))
    return np.array(wall), np.array(floor)


plans = {"large all along": lambda t: 0.8, "small all along": lambda t: 0.08, "cut early": lambda t: 0.8 if t < 500 else 0.08,
         "cut late": lambda t: 0.8 if t < 2200 else 0.08, "cooled slowly": lambda t: 0.8 * (0.05 + 0.95 * (1 + np.cos(np.pi * t / STEPS)) / 2)}
out = {}
for k, p in plans.items():
    w, f = run(p); tot = w + f; out[k] = [round(float(v), 4) for v in tot[::10]]
    print(f"{k:16}", "at", {t: round(float(tot[t]), 3) for t in (0, 200, 499, 600, 1000, 2199, 2300, 2999)})
print("height of the bouncing on the walls:", {s: round(float(run(lambda t, s=s: s)[0][-500:].mean()), 4) for s in (0.8, 0.4, 0.2, 0.08)}, "theory s/(2(2-s)):", {s: round(s / (2 * (2 - s)), 4) for s in (0.8, 0.4, 0.2, 0.08)})
(pathlib.Path(__file__).parent.parent / "data" / "settle.json").write_text(json.dumps(out))
