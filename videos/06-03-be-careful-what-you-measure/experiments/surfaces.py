"""Saves what the scenes draw of landscape.py: the real hill, the shown judge's sheet, and the sheets after a hundred more votes, with the climber's paths.   python3 experiments/surfaces.py"""
import pathlib, numpy as np
from landscape import *
from scipy.ndimage import gaussian_filter, zoom, map_coordinates

j, old, new, more_old, more_new = ask_again(SHOWN); first = judge(SHOWN, 100)[2]; sq = lambda z: z.reshape(61, 61)
soft = lambda z: gaussian_filter(zoom(sq(z), 4, order=3, mode="nearest", grid_mode=True), 5., mode="nearest")         # only for the eye: rounds the creases between the ramps
S = dict(true=soft(TRUE), judge=soft(j), old=soft(old), new=soft(new))
def read(z, p): return map_coordinates(z, [[(p[1] / 3.6 + 1) / 2 * 243], [(p[0] / 6 + 1) / 2 * 243]], order=1, mode="nearest")[0]
def climb(z, p, step=.03):
    out = [np.array(p, float)]
    for _ in range(900):
        q = out[-1]; g = np.array([read(z, q + d) - read(z, q - d) for d in (np.array([.08, 0]), np.array([0, .08]))]); n = np.hypot(*g)
        if n < .004: break
        r = np.clip(q + step * g / n, [-5.8, -3.5], [5.8, 3.5])
        if len(out) > 12 and np.hypot(*(r - out[-10])) < 2.5 * step: break
        out.append(r)
    return np.array(out)
P = dict(judge=climb(S["judge"], (-3.4, -1.)), old=climb(S["old"], (-3.4, -1.))); P["new"] = climb(S["new"], P["judge"][-1])
for k, p in P.items(): print(k, len(p), "from", p[0].round(2), "to", p[-1].round(2), "sheet", round(read(S[k], p[-1]), 2), "real", round(read(S["true"], p[-1]), 2), "highest real on the way", round(max(read(S["true"], q) for q in p), 2))
np.savez_compressed(pathlib.Path(__file__).resolve().parents[1] / "data" / "surfaces.npz", **{k: z.astype(np.float16) for k, z in S.items()}, **{"path_" + k: p.astype(np.float32) for k, p in P.items()}, votes=MAP[first].astype(np.float32), votes_old=MAP[more_old].astype(np.float32), votes_new=MAP[more_new].astype(np.float32))
