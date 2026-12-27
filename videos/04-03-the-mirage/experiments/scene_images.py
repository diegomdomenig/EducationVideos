"""The few test images the scenes show, copied into data/scene_images.npz, so that they can be drawn on machines without the dataset."""
import json, numpy as np, read_digits as R
X = R.load("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28); Y = R.load("t10k-labels-idx1-ubyte.gz", 8); ans = np.load(R.OUT / "answers_4_s4.npy")
ex = json.loads((R.OUT / "example_number.json").read_text())["indices"]; H = json.loads((R.OUT / "hundred_numbers.json").read_text()); ten = H["indices"][H["shown"]]
wall = np.random.default_rng(12).choice(10000, 60, replace=False)
# forty digits read by the 90% network with four mistakes, well apart: a typical case
row = next(i for s in range(9999) for i in [np.random.default_rng(s).permutation(10000)[:40]] if (ans[i] != Y[i]).sum() == 4 and np.diff(np.flatnonzero(ans[i] != Y[i])).min() > 4)
np.savez_compressed(R.OUT / "scene_images.npz", example=X[ex], ten=X[ten], wall=X[wall], row=X[row], row_wrong=ans[row] != Y[row])
