"""What the pictures of scenes 5 and 6 need, from the same coin-tossed arrows as room.py: readings of all 50,257 ideas for a few draws, the running total of some
pairs of arrows, and how 26 readings change while ideas are added one by one. Writes data/room_pictures.npz.   python experiments/room_pictures.py"""
import pathlib
import numpy as np, torch
from room import ARROWS, WIDTH, arrows

A = arrows(ARROWS, WIDTH); rng = np.random.default_rng(1); draws, on_all = [], []
for k in (5, *[10] * 7, 20, 50):
    on = rng.choice(ARROWS, k, replace=False); s = (A @ A[torch.as_tensor(on)].sum(0) / WIDTH).numpy(); m = np.zeros(ARROWS, bool); m[on] = True
    print(k, "ghosts", int((s[~m] > .5).sum()), "missed", int((s[m] <= .5).sum())); draws.append(np.clip(s * 100, -127, 127).round().astype(np.int8)); on_all.append(m)
walks = torch.cumsum(A[:600] * A[600:1200], 1)[:, 7::8].numpy().astype(np.int16)
order = np.concatenate([np.array([5, 13, 20]), rng.choice(np.arange(100, ARROWS), 17, replace=False)]); S = (A[:26] @ A[torch.as_tensor(order)].T / WIDTH).numpy().cumsum(1)
np.savez_compressed(pathlib.Path(__file__).parents[1] / "data" / "room_pictures.npz", draws=np.array(draws), on=np.packbits(np.array(on_all), axis=1), walks=walks, steps=np.c_[np.zeros(26), S].astype(np.float32), two=np.packbits((A[:2] > 0).numpy(), axis=1))
print("first walk ends at", walks[0, -1], "typical end", walks[:, -1].std())
