"""Save what each digit reader answered on every test image (seed 0), for the animations.

    python save_answers.py 1 2 3 4 5 6 8 10 12    # channel counts
Writes ../data/answers_<channels>.npy, 10,000 predicted digits each.
"""
import sys, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import read_digits as R
torch.set_num_threads(2)
X, Xt = (torch.tensor(R.load(n, 16).reshape(-1, 784) / 255.0, dtype=torch.float32) for n in ("train-images-idx3-ubyte.gz", "t10k-images-idx3-ubyte.gz"))
Y, Yt = (torch.tensor(R.load(n, 8).astype(np.int64)) for n in ("train-labels-idx1-ubyte.gz", "t10k-labels-idx1-ubyte.gz"))
for h in map(int, sys.argv[1:]):
    keep = {}
    real = F.cross_entropy
    def spy(out, y, **k):                       # the last call in run() scores the test set
        if len(out) == len(Yt): keep["p"] = out.argmax(1).numpy().astype(np.uint8)
        return real(out, y, **k)
    F.cross_entropy = spy
    r = R.run(h, 0, X, Y, Xt, Yt, 3); F.cross_entropy = real
    np.save(R.OUT / f"answers_{h}.npy", keep["p"]); print(h, round(r["digit"], 4), flush=True)
