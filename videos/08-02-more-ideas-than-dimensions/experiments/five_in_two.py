"""Five ideas, two numbers. First the wheel worked by hand, then the recipe of Elhage et al. 2022 run again for many settings of the dial.

The recipe: x' = ReLU(W'Wx + b), W is 2 x 5, squared error weighted by importance 0.9^i, each idea absent or uniform in [0, 1].
Only 10 weights and 5 constants are fitted, for each setting on its own, and the best of 32 starts is kept.
Writes data/five_in_two.json.   python experiments/five_in_two.py"""
import itertools, json, pathlib
import numpy as np, torch

torch.set_num_threads(2); torch.manual_seed(0)
out = pathlib.Path(__file__).parents[1] / "data" / "five_in_two.json"
NAMES = ["Paris", "ferret", "satin", "rhyme", "irony"]                        # clockwise from the top
PATTERNS = torch.tensor(list(itertools.product([0.0, 1.0], repeat=5)))
IMPORTANCE = torch.tensor([0.9 ** i for i in range(5)])


def wheel():
    a = np.radians(90 - 72 * np.arange(5)); P = np.stack([np.cos(a), np.sin(a)], 1)
    read = lambda *on: {n: round(float(v), 3) for n, v in zip(NAMES, P @ P[[NAMES.index(o) for o in on]].sum(0))}
    return dict(arrows={n: [round(float(c), 3) for c in p] for n, p in zip(NAMES, P)}, Paris=read("Paris"),
                Paris_and_satin=read("Paris", "satin"), Paris_and_ferret=read("Paris", "ferret"))


def fit(p, starts=32, steps=1500, size=1000):
    """Every on/off pattern gets its exact weight, so rare meetings aren't left to chance."""
    w = p ** PATTERNS.sum(1) * (1 - p) ** (5 - PATTERNS.sum(1)); n = (w * size).ceil().int().clamp(min=16)
    X = torch.cat([q * torch.rand(int(k), 5) for q, k in zip(PATTERNS, n)]); share = torch.cat([torch.full((int(k),), float(v / k)) for v, k in zip(w, n)])
    W = (torch.randn(starts, 2, 5) * 0.5).requires_grad_(); b = torch.zeros(starts, 1, 5, requires_grad=True)
    opt = torch.optim.Adam([W, b], lr=0.03); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps, 1e-4)
    for _ in range(steps):
        loss = (((torch.relu(X @ W.transpose(1, 2) @ W + b) - X) ** 2 * IMPORTANCE).sum(-1) * share).sum(-1)
        opt.zero_grad(); loss.sum().backward(); opt.step(); sch.step()
    k = int(loss.argmin()); a = W[k].detach().numpy(); length = np.hypot(*a); angle = np.degrees(np.arctan2(a[1], a[0])) % 360
    kept = sorted((i for i in range(5) if length[i] > 0.5), key=lambda i: angle[i])
    gaps = np.diff([angle[i] for i in kept] + [angle[kept[0]] + 360])
    return dict(present=p, loss=float(loss[k]), W=a.round(4).tolist(), b=b[k, 0].detach().numpy().round(3).tolist(),
                length=length.round(2).tolist(), kept=len(kept), gaps=gaps.round().tolist())


if __name__ == "__main__":
    r = dict(wheel=wheel(), dial=[])
    for p in (1, 0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.175, 0.15, 0.125, 0.1, 0.05):
        d = fit(p); r["dial"].append(d); print(p, d["kept"], d["length"], d["gaps"], d["b"], round(d["loss"], 4), flush=True)
    out.write_text(json.dumps(r, indent=1)); print(json.dumps(r["wheel"]))
