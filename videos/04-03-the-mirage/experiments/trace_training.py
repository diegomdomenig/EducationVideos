"""Follow single models through training, digit position by digit position.

    python trace_training.py --width 64 --seeds 0 --every 25 --n 1000

Records the average probability given to the correct digit (a continuous metric)
next to digit accuracy and exact match, so that any jump seen here can't be
blamed on an all-or-nothing score. Same task and settings as train_adders.py.
"""
import argparse, json, time
import torch, torch.nn as nn, torch.nn.functional as F
from train_adders import OUT, Tiny, batch


def trace(w, seed, a):
    torch.manual_seed(seed); g = torch.Generator().manual_seed(seed)
    L = a.digits + 1
    m = Tiny(w, 2, 3 * a.digits + 3).to(a.device)
    opt = torch.optim.AdamW(m.parameters(), lr=3e-3, weight_decay=0.01)
    sch = torch.optim.lr_scheduler.OneCycleLR(opt, 3e-3, total_steps=a.steps, pct_start=0.1)
    test = batch(a.n, a.digits, torch.Generator().manual_seed(10_000)).to(a.device)
    tgt, log = test[:, -L:], []
    for step in range(a.steps + 1):
        if step % a.every == 0:
            with torch.no_grad():
                logp = m(test[:, :-1])[:, -L:].log_softmax(-1)
                hit = (logp.argmax(-1) == tgt).float()
                p = logp.gather(-1, tgt[..., None])[..., 0]
                log.append(dict(step=step, exact=hit.prod(1).mean().item(), digit=hit.mean().item(),
                                acc=hit.mean(0).tolist(), prob=p.exp().mean(0).tolist(), nll=(-p.mean(0)).tolist()))
        if step == a.steps: break
        x = batch(128, a.digits, g).to(a.device)
        loss = F.cross_entropy(m(x[:, :-1])[:, -L:].reshape(-1, 12), x[:, -L:].reshape(-1))
        opt.zero_grad(set_to_none=True); loss.backward()
        nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step(); sch.step()
    return dict(width=w, seed=seed, log=log)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--width", type=int, default=64); ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2])
    ap.add_argument("--digits", type=int, default=4); ap.add_argument("--steps", type=int, default=2500)
    ap.add_argument("--every", type=int, default=20); ap.add_argument("--n", type=int, default=2000)
    ap.add_argument("--device", default="mps"); ap.add_argument("--tag", default="trace")
    a = ap.parse_args(); runs = []
    for s in a.seeds:
        t = time.time(); r = trace(a.width, s, a); runs.append(r)
        print(f"w{a.width} s{s} {time.time()-t:.0f}s")
        for e in r["log"][::max(1, len(r["log"]) // 25)]:
            print(f"  {e['step']:5d} exact {e['exact']:.3f} digit {e['digit']:.3f}  p:", " ".join(f"{p:.2f}" for p in e["prob"]), flush=True)
    (OUT / f"{a.tag}.json").write_text(json.dumps(dict(config=vars(a), runs=runs)))
