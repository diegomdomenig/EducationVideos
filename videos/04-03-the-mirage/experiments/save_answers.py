"""Save what digit readers answered on every test image, for the animations.

    python save_answers.py 1 2 3 4:4 5:1    # channels, or channels:seed
Writes ../data/answers_<channels>[_s<seed>].npy, 10,000 predicted digits each. Seed 0 has no suffix.
"""
import sys, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
import read_digits as R
torch.set_num_threads(2)
X, Xt = (torch.tensor(R.load(n, 16).reshape(-1, 784) / 255.0, dtype=torch.float32) for n in ("train-images-idx3-ubyte.gz", "t10k-images-idx3-ubyte.gz"))
Y, Yt = (torch.tensor(R.load(n, 8).astype(np.int64)) for n in ("train-labels-idx1-ubyte.gz", "t10k-labels-idx1-ubyte.gz"))
for arg in sys.argv[1:]:
    h, seed = (map(int, arg.split(":")) if ":" in arg else (int(arg), 0))
    keep = {}
    real = F.cross_entropy
    def spy(out, y, **k):                       # the last call in run() scores the test set
        if len(out) == len(Yt): keep["p"] = out.argmax(1).numpy().astype(np.uint8)
        return real(out, y, **k)
    F.cross_entropy = spy
    r = R.run(h, seed, X, Y, Xt, Yt, 3); F.cross_entropy = real
    np.save(R.OUT / f"answers_{h}{f'_s{seed}' if seed else ''}.npy", keep["p"]); print(arg, round(r["digit"], 4), flush=True)
