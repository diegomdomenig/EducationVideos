"""A small drawing goes through 36 untrained layers, twice. Both columns use the same small random weights; the only difference is whether a layer
REPLACES what it gets or ADDS to it. An illustration with our own choice of sizes, not a trained network.   python scramble.py
Writes data/scramble.npz: drawing (64 x 64, 0 to 255), plain and added (37 pictures each, after 0 to 36 layers, contrast stretched for display),
alike (37 x 2: correlation with the drawing, 1 = same picture).
"""
import pathlib
import numpy as np
from scipy.ndimage import gaussian_filter

S, D, SIZE, Q = 64, 36, .08, 6               # picture side, layers, size of one layer's output next to its input, supersampling
r = np.random.default_rng(5); y, x = np.mgrid[0:S * Q, 0:S * Q] / Q; y = S - y
wall = 17.5 - (50 - y) * .13; u = (x - 27) / wall; body = (y > 11) & (y < 50) & (np.abs(u) < 1)
cup = np.zeros_like(x)
ring = np.hypot(x - 46.5, (y - 32) * .86); cup[(np.abs(ring - 9.6) < 2.5) & (x > 42)] = .82                                    # the handle
cup = np.where(body, .30 + .62 * np.clip(1 - (u + .35) ** 2, 0, 1), cup)                                                       # the wall, lit from the left
rim = ((x - 27) / 17.5) ** 2 + ((y - 50) / 4.6) ** 2; cup[rim < 1] = 1.; cup[((x - 27) / 15.6) ** 2 + ((y - 50) / 3.4) ** 2 < 1] = .20
cup[(((x - 27) / 15.) ** 2 + ((y - 48.9) / 2.5) ** 2 < 1)] = .52                                                               # what's in it
foot = ((x - 27) / 12.6) ** 2 + ((y - 11) / 2.6) ** 2; cup[(foot < 1) & (y <= 11)] = .45
sauce = ((x - 29) / 27) ** 2 + ((y - 8.2) / 4.2) ** 2; cup = np.where((sauce < 1) & (cup == 0), .38 + .3 * (1 - sauce), cup)       # the saucer
cup = gaussian_filter(cup, 2.).reshape(S, Q, S, Q).mean((1, 3)); v = (cup - cup.mean()).ravel(); v /= np.linalg.norm(v); n = v.size
same = lambda a: float(np.corrcoef(a, v)[0, 1])
def show(q): lo, hi = np.percentile(q, [1, 99]); return np.round(255 * np.clip((q - lo) / (hi - lo), 0, 1)).astype(np.uint8).reshape(S, S)
plain, added = v.copy(), v.copy(); P, R, L = [show(v)], [show(v)], [[1., 1.]]
for k in range(1, D + 1):
    A, B = (r.standard_normal((n, n), np.float32) / np.float32(n ** .5) for _ in range(2))
    layer = lambda q: SIZE * 2 ** .5 * (B @ np.maximum(A @ q.astype(np.float32), 0)).astype(float)
    plain, added = layer(plain), added + layer(added)
    plain /= np.linalg.norm(plain)            # shown at full contrast; without this it would also fade (see 2.7)
    P.append(show(plain)); R.append(show(added)); L.append([same(plain), same(added)])
np.savez_compressed(pathlib.Path(__file__).resolve().parents[1] / "data" / "scramble.npz", drawing=show(v), plain=np.array(P), added=np.array(R), alike=np.round(L, 3))
for k in (1, 2, 5, 10, 20, 36): print(k, np.round(L[k], 3))
