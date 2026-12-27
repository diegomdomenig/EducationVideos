"""The cloud of section 6, an illustration. No model was run or trained.

Every dot stands for the river at one moment of an imagined game, seen for one
square that has a disc on it. We place the dots by hand on two directions, "mine
or yours" and "whose turn it is", plus noise. Then we ask how well one straight
cut can sort them, first by colour of the disc, then by "mine or yours".

    python experiments/cloud.py
"""
from pathlib import Path

import numpy as np

rng = np.random.default_rng(81)
N = 4000
mine = rng.integers(0, 2, N) * 2 - 1          # +1 mine, -1 yours
turn = rng.integers(0, 2, N) * 2 - 1          # +1 black to move, -1 white to move
black = mine * turn                           # a black disc is mine when black moves
xyz = np.c_[mine * 1.6, turn * 1.1, np.zeros(N)] + rng.normal(0, [0.42, 0.5, 0.9], (N, 3))


def best_cut(labels, tries=20000):
    """Best share of dots sorted rightly by one flat cut, out of many random ones."""
    w = rng.normal(size=(tries, 3))
    w /= np.linalg.norm(w, axis=1, keepdims=True)
    b = rng.uniform(-3, 3, tries)
    share = np.array([np.mean(np.sign(xyz @ w[i] - b[i]) == labels) for i in range(tries)])
    return max(share.max(), 1 - share.min())


print(f"cut by colour, black or white: {best_cut(black, 6000):.1%}")
print(f"cut by mine or yours:          {best_cut(mine, 6000):.1%}")
np.savez_compressed(Path(__file__).resolve().parent.parent / "data" / "cloud.npz",
                    xyz=xyz.astype(np.float32), mine=mine.astype(np.int8), turn=turn.astype(np.int8))
