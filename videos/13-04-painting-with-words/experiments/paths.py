"""The flights that the film shows, for the scenes: data/paths.npz. The same calculation as guidance.py.   python experiments/paths.py"""
import pathlib
import numpy as np
from guidance import *

N = 30           # pictures kept of each flight, closer together towards the end
if __name__ == "__main__":
    shells, fox, says_fox, says_light, rng = beach(); grains = rng.standard_normal((4000, 2)); out = dict(shells=shells, fox=fox, says_fox=says_fox)
    keep = np.unique(np.r_[np.linspace(0, 60, 14), np.linspace(60, 100, 17)].round().astype(int)); out["times"] = keep / 100
    small = lambda p: p[keep].astype(np.float16)
    for s in (0, 1, 3, 8): out[f"s{s}"] = small(fly(grains, shells, says_fox, s, keep=True))
    for s in (3, 8): out[f"w{s}"] = small(fly(grains[:1500], shells, says_fox, s, keep=True, wobble=0.1, seed=SHOWN))
    out["ends"] = np.stack([fly(grains[:400], shells, says_fox, 8, wobble=0.1, seed=e) for e in range(10)]).astype(np.float16)      # the ten tries
    end = out["s8"][-1].astype(float); i = ((end[:, None] - shells[None]) ** 2).sum(-1).argmin(1); out["four"] = np.argsort(-np.bincount(i, minlength=120))[:4]
    np.savez_compressed(HERE.parent / "data" / "paths.npz", **out); print({k: v.shape for k, v in out.items()}, out["four"], shells[out["four"]].round(2).tolist())
