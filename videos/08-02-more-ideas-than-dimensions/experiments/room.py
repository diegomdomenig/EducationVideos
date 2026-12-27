"""Fifty thousand arrows in a river of 768 numbers: how close to a right angle are they, and how many can be lit at once?

Every arrow is 768 fair coin tosses, +1 or -1. Nothing is trained. Writes data/room.json.   python experiments/room.py"""
import json, pathlib
import numpy as np, torch

torch.set_num_threads(2)
ARROWS, WIDTH = 50257, 768                       # GPT-2 small: tokens in the vocabulary, numbers in the river
out = pathlib.Path(__file__).parents[1] / "data" / "room.json"


def arrows(n, d, seed=0):
    g = torch.Generator().manual_seed(seed)
    return (torch.randint(0, 2, (n, d), generator=g) * 2 - 1).float()


def closest(n, d):
    """Largest shadow, either way round, between any two of n arrows (as a share of their length)."""
    A, top, spread = arrows(n, d), 0.0, 0.0
    for i in range(0, n, 2048):
        s = A[i:i + 2048] @ A[i:].T
        k = torch.arange(s.shape[0]); s[k, k] = 0          # an arrow with itself doesn't count
        top = max(top, float(s.abs().max())); spread = max(spread, float(s[:8].std()))
    return top / d


def lit(k, tries=200, half=0.5):
    """Light k of the arrows, add them up, read every arrow's shadow. Lit means above half."""
    A, rng, ghosts, missed, right = arrows(ARROWS, WIDTH), np.random.default_rng(1), [], [], []
    for _ in range(tries):
        on = torch.as_tensor(rng.choice(ARROWS, k, replace=False))
        s = A @ A[on].sum(0) / WIDTH
        m = torch.zeros(ARROWS, dtype=bool); m[on] = True
        ghosts.append(int((s[~m] > half).sum())); missed.append(int((s[m] <= half).sum()))
        right.append(bool(s[m].min() > s[~m].max()))
    return dict(lit=k, ghosts=float(np.mean(ghosts)), missed=float(np.mean(missed)), all_clean=float(np.mean([g + n == 0 for g, n in zip(ghosts, missed)])),
                lit_ones_on_top=float(np.mean(right)))


if __name__ == "__main__":
    r = {"arrows": ARROWS, "width": WIDTH, "pairs": ARROWS * (ARROWS - 1) // 2, "typical_shadow": WIDTH ** -0.5}
    for n, d in ((5000, 1000), (ARROWS, WIDTH)):
        c = closest(n, d); r[f"closest_{n}_in_{d}"] = dict(shadow=c, degrees=float(np.degrees(np.arccos(c))))
    r["at_once"] = [lit(k) for k in (1, 3, 5, 8, 10, 15, 20, 30, 50, 100)]
    out.write_text(json.dumps(r, indent=1)); print(json.dumps(r, indent=1))
