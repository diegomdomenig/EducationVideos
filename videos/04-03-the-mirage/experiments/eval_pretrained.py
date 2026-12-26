"""Score one set of model outputs with two rulers: digits correct, and exact match.

    python eval_pretrained.py --models EleutherAI/pythia-70m ... --n 500 --digits 2 3 4

Digits are written with spaces ("4 7 + 3 5 = 8 2") so every digit is one token.
All answer digits are scored in one forward pass, feeding the true earlier digits.
"exact" = every digit is the model's top choice, which is the same event as greedy
decoding producing the full answer. "digit" is therefore accuracy given a correct
prefix, not accuracy in a free-running answer.
Results are written to ../data/, one JSON file per model.
"""
import argparse, gc, json, pathlib, random, time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
sp = lambda x: " ".join(str(x))


def problems(d, n, seed=0):
    """n addition problems with d-digit operands and a d-digit answer."""
    rng, out = random.Random(seed * 100 + d), []
    lo, hi = 10 ** (d - 1), 10 ** d - 1
    while len(out) < n:
        a, b = rng.randint(lo, hi), rng.randint(lo, hi)
        if a + b <= hi:
            out.append((a, b))
    return out


def line(a, b): return f"{sp(a)} + {sp(b)} ="


@torch.no_grad()
def score(model, tok, d, n, shots, dev, bs):
    shot = "".join(f"{line(a, b)} {sp(a + b)}\n" for a, b in problems(d, shots, seed=1))
    rows, digit_ids = [], [tok.encode(" " + str(k), add_special_tokens=False) for k in range(10)]
    assert all(len(x) == 1 for x in digit_ids), "digits are not single tokens"
    P = problems(d, n)
    for i in range(0, n, bs):
        ids = []
        for a, b in P[i:i + bs]:
            ids.append(tok.encode(shot + line(a, b)) + [digit_ids[int(c)][0] for c in str(a + b)])
        assert len({len(x) for x in ids}) == 1
        x = torch.tensor(ids, device=dev)
        logp = model(x).logits[:, -d - 1:-1].float().log_softmax(-1)
        tgt = x[:, -d:]
        hit = (logp.argmax(-1) == tgt).cpu()
        lp = logp.gather(-1, tgt[..., None])[..., 0].cpu()
        rows += [(h.tolist(), l.tolist()) for h, l in zip(hit, lp)]
    H = torch.tensor([r[0] for r in rows]).float()
    L = torch.tensor([r[1] for r in rows])
    return dict(digits=d, n=n, exact=H.prod(1).mean().item(), digit=H.mean().item(),
                by_position=H.mean(0).tolist(), nll=-L.mean().item(),
                p_digit=L.exp().mean().item(), p_exact=L.sum(1).exp().mean().item())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", required=True)
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--digits", type=int, nargs="+", default=[2, 3, 4])
    ap.add_argument("--shots", type=int, default=8)
    ap.add_argument("--bs", type=int, default=50)
    a = ap.parse_args()
    dev = "mps" if torch.backends.mps.is_available() else "cpu"
    for name in a.models:
        t = time.time()
        tok = AutoTokenizer.from_pretrained(name)
        m = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float16).to(dev).eval()
        res = dict(model=name, params=sum(p.numel() for p in m.parameters()), shots=a.shots,
                   results=[score(m, tok, d, a.n, a.shots, dev, a.bs) for d in a.digits])
        (OUT / f"pretrained_{name.split('/')[-1]}.json").write_text(json.dumps(res, indent=1))
        print(f"{name.split('/')[-1]:14s} {res['params']/1e6:7.0f}M", " | ".join(
            f"{r['digits']}d digit {r['digit']:.3f} exact {r['exact']:.3f}" for r in res["results"]),
            f"{time.time()-t:.0f}s", flush=True)
        del m; gc.collect()
        if dev == "mps": torch.mps.empty_cache()
