"""Train tiny transformers on addition, many random seeds at once.

    python train_adders.py --widths 64 --seeds 6 --every 50 --n 1000 --tag trace_seeds

Checks whether the stalled digit in trace_training.py is typical. Batched results
were compared with one-at-a-time training and matched to five decimals.
"""
import argparse, json, pathlib, time
import torch, torch.nn as nn, torch.nn.functional as F

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"


def batch(n, d, g):
    """Tokens: a digits, '+', b digits, '=', answer digits (d+1, zero-padded)."""
    A, B = (torch.randint(0, 10, (n, d), generator=g) for _ in range(2))
    p = 10 ** torch.arange(d - 1, -1, -1)
    s = (A * p).sum(1) + (B * p).sum(1)
    S = torch.stack([(s // 10 ** k) % 10 for k in range(d, -1, -1)], 1)
    c = lambda v: torch.full((n, 1), v)
    return torch.cat([A, c(10), B, c(11), S], 1)


class Block(nn.Module):
    def __init__(s, w, h):
        super().__init__()
        s.h, s.n1, s.n2 = h, nn.LayerNorm(w), nn.LayerNorm(w)
        s.qkv, s.o = nn.Linear(w, 3 * w), nn.Linear(w, w)
        s.mlp = nn.Sequential(nn.Linear(w, 4 * w), nn.GELU(), nn.Linear(4 * w, w))

    def forward(s, x):
        B, T, C = x.shape
        q, k, v = (t.view(B, T, s.h, -1).transpose(1, 2) for t in s.qkv(s.n1(x)).chunk(3, -1))
        # written out by hand: PyTorch's built-in attention can't be batched over models
        att = q @ k.transpose(-2, -1) / (C // s.h) ** 0.5
        att = att.masked_fill(torch.ones(T, T, dtype=torch.bool, device=x.device).triu(1), float("-inf")).softmax(-1)
        x = x + s.o((att @ v).transpose(1, 2).reshape(B, T, C))
        return x + s.mlp(s.n2(x))


class Tiny(nn.Module):
    def __init__(s, w, layers, T, h=4):
        super().__init__()
        s.e, s.p = nn.Embedding(12, w), nn.Parameter(torch.randn(T, w) * 0.02)
        s.b, s.n, s.u = nn.Sequential(*[Block(w, h) for _ in range(layers)]), nn.LayerNorm(w), nn.Linear(w, 12)

    def forward(s, x): return s.u(s.n(s.b(s.e(x) + s.p[:x.shape[1]])))


def run(w, a, dev):
    """Train one model per seed, all at once. Each has its own weights, data and gradient clipping."""
    S, L, T = len(a.seeds), a.digits + 1, 3 * a.digits + 3
    models = []
    for seed in a.seeds:
        torch.manual_seed(seed); models.append(Tiny(w, a.layers, T))
    n_params = sum(p.numel() for p in models[0].parameters())
    P = {k: v.to(dev).requires_grad_() for k, v in
         {k: torch.stack([dict(m.named_parameters())[k].detach() for m in models])
          for k, _ in models[0].named_parameters()}.items()}
    base = models[0].to(dev)
    fwd = torch.vmap(lambda p, x: torch.func.functional_call(base, p, (x,)))
    gens = [torch.Generator().manual_seed(seed) for seed in a.seeds]
    opt = torch.optim.AdamW(P.values(), lr=a.lr, weight_decay=0.01)
    sch = torch.optim.lr_scheduler.OneCycleLR(opt, a.lr, total_steps=a.steps, pct_start=0.1)
    test = batch(a.n, a.digits, torch.Generator().manual_seed(10_000)).to(dev)
    tgt = test[:, -L:]

    @torch.no_grad()
    def score():
        lp = torch.cat([fwd(P, c[None, :, :-1].expand(S, -1, -1))[:, :, -L:].log_softmax(-1) for c in test.split(1000)], 1)
        hit = (lp.argmax(-1) == tgt[None]).float()
        p = lp.gather(-1, tgt[None, ..., None].expand(S, -1, -1, 1))[..., 0]
        return dict(digit=hit.mean((1, 2)).tolist(), exact=hit.prod(2).mean(1).tolist(),
                    by_position=hit.mean(1).tolist(), prob=p.exp().mean(1).tolist(), nll=(-p).mean((1, 2)).tolist())

    log = []
    for step in range(a.steps):
        if a.every and step % a.every == 0: log.append(dict(step=step, **score()))
        x = torch.stack([batch(a.bs, a.digits, g) for g in gens]).to(dev)
        logits = fwd(P, x[..., :-1])[:, :, -L:]
        # mean over each model's tokens, summed over models, so gradients don't mix
        loss = F.cross_entropy(logits.reshape(-1, 12), x[..., -L:].reshape(-1)) * S
        opt.zero_grad(set_to_none=True); loss.backward()
        norm = sum(p.grad.flatten(1).pow(2).sum(1) for p in P.values()).sqrt()
        for p in P.values(): p.grad *= (1 / (norm + 1e-6)).clamp(max=1).view(-1, *[1] * (p.dim() - 1))
        opt.step(); sch.step()
    r = score()
    out = [dict(width=w, seed=seed, params=n_params, **{k: v[i] for k, v in r.items()}) for i, seed in enumerate(a.seeds)]
    if a.every: log.append(dict(step=a.steps, **r))
    return out, log


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--widths", type=int, nargs="+", default=[8, 16, 32, 64])
    ap.add_argument("--seeds", type=int, default=16, help="how many seeds, starting at 0")
    ap.add_argument("--digits", type=int, default=4); ap.add_argument("--layers", type=int, default=2)
    ap.add_argument("--steps", type=int, default=2500); ap.add_argument("--bs", type=int, default=128)
    ap.add_argument("--lr", type=float, default=3e-3); ap.add_argument("--n", type=int, default=10000)
    ap.add_argument("--every", type=int, default=0, help="also score every N steps during training")
    ap.add_argument("--device", default="mps"); ap.add_argument("--tag", default="family")
    a = ap.parse_args(); a.seeds = list(range(a.seeds)); out, logs = [], {}
    for w in a.widths:
        t = time.time(); r, log = run(w, a, a.device); out += r; logs[w] = log
        m = lambda k: sum(x[k] for x in r) / len(r)
        print(f"w{w:4d} {r[0]['params']:8d}p digit {m('digit'):.3f} exact {m('exact'):.4f} | digit per seed",
              " ".join(f"{x['digit']:.2f}" for x in r), f"{time.time()-t:.0f}s", flush=True)
        (OUT / f"{a.tag}.json").write_text(json.dumps(dict(config=vars(a), models=out, logs=logs)))
