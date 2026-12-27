"""Every number of ours in 3.3: the needle, the five rounds, and the made-up row of 768 strengths. Trains nothing.
Run from anywhere:  python3 needle.py   (writes ../data/needle.json)"""
import json, pathlib
import numpy as np

A, B, C = 3.4445, -4.7750, 2.0315                       # Muon's published coefficients


def curve(x): return A * x + B * x**3 + C * x**5


def rounds(M, n=5):
    X = M / np.linalg.norm(M); out = [X]
    for _ in range(n):
        S = X @ X.T; X = A * X + (B * S + C * S @ S) @ X; out.append(X)
    return out


def exact(M):
    U, _, V = np.linalg.svd(M); return U @ V


G = np.array([[1, .9], [.9, 1]])
steps = rounds(G)
a, b = G[:, 0], G[:, 1]
three = [np.array([100, 1, .1]) / np.linalg.norm([100, 1, .1])]
for _ in range(5): three.append(curve(three[-1]))
k = np.arange(768)
row = .5 * np.exp(-k / 5) + .03 * .06 ** (k / 700) * np.exp(-np.maximum(0, k - 700) / 20)   # illustration: a shape we chose
row /= np.linalg.norm(row); bars = [row]
for _ in range(5): bars.append(curve(bars[-1]))

out = {
    "G": G.tolist(), "lengths": np.linalg.svd(G)[1].tolist(),
    "angle_between_columns_deg": float(np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))),
    "exact_muon": exact(G).round(6).tolist(), "adam_first_step": np.sign(G).tolist(),
    "adam_lengths": np.linalg.svd(np.sign(G))[1].round(6).tolist(),
    "cube_lengths": np.linalg.svd(G @ G.T @ G)[1].tolist(),
    "rounds_tables": [x.round(4).tolist() for x in steps],
    "rounds_loud_quiet": [[round(float(x.sum() / 2), 4), round(float(x[0, 0] - x[0, 1]), 4)] for x in steps],
    "three_100_1_0.1": [x.round(4).tolist() for x in three],
    "illustration_768": {"start": bars[0].round(6).tolist(), "after_each_round": [x.round(4).tolist() for x in bars[1:]],
                         "share_within_0.65_and_1.3": float(np.mean((bars[-1] >= .65) & (bars[-1] <= 1.3)))},
}
p = pathlib.Path(__file__).resolve().parent.parent / "data" / "needle.json"
p.write_text(json.dumps(out))
print({q: v for q, v in out.items() if q != "illustration_768"}); print("768:", out["illustration_768"]["share_within_0.65_and_1.3"], bars[0][[0, 1, 5, 20, 100, 767]], bars[-1][[0, 1, 5, 20, 100, 300, 767]])
