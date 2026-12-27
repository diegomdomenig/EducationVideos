"""The race of 9.3, section 3, for the picture: 16 free dots on a circle's plane, no network.

Eight questions and eight pages start almost on one point, where the laziest rule has left them (three bits each). Each step moves every dot downhill on the surprise at the
right page (scores are dot products, softmax over the eight pages), and dots are kept inside a circle.
Also saves one random arrangement (q0, p0, c0) to explain scores and chances with. Saves the paths, the chances and the surprise in bits: data/race.npz
"""
from pathlib import Path

import numpy as np

rng = np.random.default_rng(12)
n, R, steps = 8, 3.0, 900
Q = rng.uniform(-1, 1, (n, 2)) * 2.4
P = rng.uniform(-1, 1, (n, 2)) * 2.4
START = Q, P
Q, P = rng.normal(0, .03, (n, 2)), rng.normal(0, .03, (n, 2))


def chances(Q, P):
    s = Q @ P.T
    p = np.exp(s - s.max(1, keepdims=True))
    return p / p.sum(1, keepdims=True)


def inside(X):
    return X * np.minimum(1, R / np.linalg.norm(X, axis=1, keepdims=True))


Qs, Ps, Cs = [Q], [P], [chances(Q, P)]
for _ in range(steps):
    c = Cs[-1]
    Q, P = inside(Q + 0.04 * (np.eye(n) - c) @ P), inside(P + 0.04 * (np.eye(n) - c).T @ Q)
    Qs.append(Q); Ps.append(P); Cs.append(chances(Q, P))
Qs, Ps, Cs = map(np.array, (Qs, Ps, Cs))
bits = -np.log2(Cs[:, range(n), range(n)])
np.savez_compressed(Path(__file__).resolve().parent.parent / "data/race.npz", q=Qs.astype(np.float32), p=Ps.astype(np.float32), c=Cs.astype(np.float32), bits=bits.astype(np.float32), q0=START[0], p0=START[1], c0=chances(*START))
print("mean surprise", bits.mean(1)[[0, 50, 200, 400, 900]].round(3))
print("end angles", np.sort(np.degrees(np.arctan2(*Qs[-1].T[::-1]))).round(0))
print("arrangement: chances of the first question", chances(*START)[0].round(2), "bits", (-np.log2(np.diag(chances(*START)))).round(2))
