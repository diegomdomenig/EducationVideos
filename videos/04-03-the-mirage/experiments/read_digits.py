"""Manufacture an "emergent ability": reading ten-digit handwritten numbers.

    python read_digits.py --channels 1 2 3 4 5 6 8 10 --seeds 5 --tag read_digits_a
    python read_digits.py --channels 12 16 24 32 --seeds 3 --tag read_digits_b

data/read_digits.json is those two files merged.

Small convolutional networks of many sizes learn single MNIST digits. We then score
the same predictions with several rulers: the share of digits read correctly, and the
share of 5-, 10-, 20- and 50-digit numbers read with no mistake. Follows the idea in Schaeffer et al. (2023),
appendix B, with our own networks and many more sizes.
"""
import argparse, gzip, json, pathlib, time, urllib.request
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F

HERE = pathlib.Path(__file__).resolve().parent
OUT, CACHE = HERE.parent / "data", HERE.parents[2] / ".cache" / "mnist"
URL = "https://ossci-datasets.s3.amazonaws.com/mnist/"

LENGTHS = [5, 10, 20, 50]


def load(name, offset):
    CACHE.mkdir(parents=True, exist_ok=True); f = CACHE / name
    if not f.exists(): urllib.request.urlretrieve(URL + name, f)
    return np.frombuffer(gzip.decompress(f.read_bytes()), np.uint8, offset=offset)


def run(h, seed, X, Y, Xt, Yt, epochs):
    torch.manual_seed(seed)
    m = nn.Sequential(nn.Unflatten(1, (1, 28, 28)), nn.Conv2d(1, h, 5, 2), nn.ReLU(), nn.Conv2d(h, h, 5, 2),
                      nn.ReLU(), nn.Conv2d(h, h, 4), nn.Flatten(), nn.Linear(h, 10))
    steps = epochs * len(X) // 256
    opt = torch.optim.Adam(m.parameters(), lr=3e-3)
    sch = torch.optim.lr_scheduler.OneCycleLR(opt, 1e-2, total_steps=steps)
    for _ in range(steps):
        i = torch.randint(0, len(X), (256,))
        loss = F.cross_entropy(m(X[i]), Y[i]); opt.zero_grad(); loss.backward(); opt.step(); sch.step()
    with torch.no_grad(): out = m(Xt)
    hit = (out.argmax(1) == Yt).float()
    g = torch.Generator().manual_seed(0)   # the same numbers for every model
    perms = [hit[torch.randperm(len(hit), generator=g)] for _ in range(100)]
    exact = {k: torch.stack([q.view(-1, k).prod(1).mean() for q in perms]).mean().item() for k in LENGTHS}
    return dict(channels=h, seed=seed, params=sum(p.numel() for p in m.parameters()),
                digit=hit.mean().item(), exact=exact, loss=F.cross_entropy(out, Yt).item())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--channels", type=int, nargs="+", default=[1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, 32])
    ap.add_argument("--seeds", type=int, default=3); ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--threads", type=int, default=3); ap.add_argument("--tag", default="read_digits")
    a = ap.parse_args(); torch.set_num_threads(a.threads)
    X, Xt = (torch.tensor(load(n, 16).reshape(-1, 784) / 255.0, dtype=torch.float32) for n in ("train-images-idx3-ubyte.gz", "t10k-images-idx3-ubyte.gz"))
    Y, Yt = (torch.tensor(load(n, 8).astype(np.int64)) for n in ("train-labels-idx1-ubyte.gz", "t10k-labels-idx1-ubyte.gz"))
    out = []
    for h in a.channels:
        t = time.time(); r = [run(h, s, X, Y, Xt, Yt, a.epochs) for s in range(a.seeds)]; out += r
        d = np.mean([x["digit"] for x in r]); e = {k: np.mean([x["exact"][k] for x in r]) for k in LENGTHS}
        print(f"c{h:3d} {r[0]['params']:7d}p digit {d:.4f} exact", " ".join(f"{k}:{v:.3f}" for k, v in e.items()), f"| d^10 {d**10:.3f} | seeds", " ".join(f"{x['digit']:.2f}" for x in r), f"{time.time()-t:.0f}s", flush=True)
    (OUT / f"{a.tag}.json").write_text(json.dumps(dict(config=vars(a), models=out), indent=1))
