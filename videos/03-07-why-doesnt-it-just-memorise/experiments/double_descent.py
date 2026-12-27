"""Double descent in plain least squares. No network, under a minute on one core:   python experiments/double_descent.py

A made-up day of temperatures is read off a cheap thermometer twenty times, a bit off schedule. We fit a sum of P waves
(cosines, slowest first). Faster waves are quieter, 1 / k, so the smallest set of sliders prefers slow waves. lstsq gives
the best fit while P < N. From P = N on, of all the settings that hit every reading, it takes the one with the smallest
sum of squares, which is also where gradient descent ends up if all sliders start at zero."""
import json, pathlib
import numpy as np

N, NOISE, LATE, DAYS = 20, 1.0, .6, 1000            # readings, thermometer error in degrees, clock error in slots, made-up days
SIZES = [*range(1, 31), 32, 35, 40, 45, 50, 60, 80, 100, 150, 200, 300, 500]
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "double_descent.json"
grid = np.linspace(0, 1, 401)                        # midnight to midnight


def truth(t): return 14 + 5 * np.sin(2 * np.pi * (t - .38)) + 1.5 * np.sin(4 * np.pi * (t - .1))


def waves(t, p):
    k = np.arange(p)
    return np.cos(np.pi * np.outer(t, k)) / np.maximum(k, 1)


def day(seed):
    rng = np.random.default_rng(seed)
    t = np.abs((np.arange(N) + .5 + LATE * rng.normal(size=N)) / N); t = np.sort(1 - np.abs(1 - t))
    return t, truth(t) + NOISE * rng.normal(size=N)


def fit(t, y, p): return np.linalg.lstsq(waves(t, p), y, rcond=1e-12)[0]


if __name__ == "__main__":
    G = {p: waves(grid, p) for p in SIZES}; unseen, seen, size = [], [], []
    for s in range(DAYS):
        t, y = day(s); w = {p: fit(t, y, p) for p in SIZES}
        unseen.append([np.sqrt(np.mean((G[p] @ w[p] - truth(grid)) ** 2)) for p in SIZES])
        seen.append([np.sqrt(np.mean((waves(t, p) @ w[p] - y) ** 2)) for p in SIZES]); size.append([np.linalg.norm(w[p][1:]) for p in SIZES])
    q = {k: np.quantile(v, [.25, .5, .75], axis=0) for k, v in dict(unseen=unseen, seen=seen, sliders=size).items()}
    print("waves   off by: median, quarter, three quarters   at the readings   sliders")
    for i, p in enumerate(SIZES): print(f"{p:5} {q['unseen'][1, i]:12.2f} {q['unseen'][0, i]:8.2f} {q['unseen'][2, i]:8.2f} {q['seen'][1, i]:14.3f} {q['sliders'][1, i]:12.1f}")
    OUT.write_text(json.dumps(dict(readings=N, noise=NOISE, days=DAYS, waves=SIZES, **{k: np.round(v, 4).tolist() for k, v in q.items()})))
