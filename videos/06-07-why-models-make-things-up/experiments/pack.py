"""Where a hundred marbles come to rest in the urn of section 3. A plain push-apart simulation, for the picture only.   python experiments/pack.py
Writes data/packing.json: places in the picture's own units, from the bottom up."""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parents[1]; R = .275; rng = np.random.default_rng(7)
YS = np.array([-3.35, -3.1, -2.6, -1.9, -1.0, 0., .8, 1.5, 2.1, 2.6]); WS = np.array([1.35, 1.75, 2.45, 3.0, 3.3, 3.25, 2.9, 2.3, 1.65, 1.3])          # inside of the urn: height, half-width. The same numbers are in scenes/kit.py
half = lambda y: np.interp(y, YS, WS)
p = np.column_stack([rng.uniform(-1.2, 1.2, 100), rng.uniform(-2.5, 9, 100)])
for step in range(4000):
    cool = max(0, 1 - step / 3200); p[:, 1] -= .0006 + .012 * cool; p += rng.normal(0, .010 * cool, p.shape)
    for _ in range(5 if step < 3400 else 14):
        d = p[:, None] - p[None]; q = np.hypot(*d.transpose(2, 0, 1)) + np.eye(100); push = np.where(q < 2 * R, (2 * R - q) / q / 2, 0); np.fill_diagonal(push, 0); p += .55 * (d * push[..., None]).sum(1)
        w = half(p[:, 1]) - R * 1.05; p[:, 0] = np.clip(p[:, 0], -w, w); p[:, 1] = np.maximum(p[:, 1], YS[0] + R)
d = p[:, None] - p[None]; q = np.hypot(*d.transpose(2, 0, 1)) + 9 * np.eye(100); print("closest pair / diameter:", round(q.min() / 2 / R, 3), " heights", p[:, 1].min().round(2), p[:, 1].max().round(2))
(HERE / "data/packing.json").write_text(json.dumps(dict(r=R, at=p[np.argsort(p[:, 1])].round(3).tolist())))
