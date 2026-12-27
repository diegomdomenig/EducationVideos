"""GPT-2 small reading nonsense twice. Loads the model (about 550 MB). Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python repeat.py <folder with the GPT-2 weights>

Writes data/repeat.json:
  long      ten random lists of 50 tokens, each read twice: surprise in bits per place, averaged and for the list shown
  heads     for all 144 heads: share on the word before ("before"), on the same word earlier ("same"),
            on the word after that one ("after_same"), averaged over the second copies
  words     the short list we show, read twice: guesses, surprise, and the patterns of the heads we show
  removed   what happens to the surprise on the second copy, and to the heads of "after_same", when heads are silenced
"Silenced" means: the head's output is replaced by its average over all places of ten lists (mean ablation).
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

N, LISTS = 50, 10
r = lambda x, n=3: np.round(np.asarray(x, float), n).tolist()
MEAN = {}                                                       # (layer, head) -> average value output


def run(ids, silent=(), keep=False):
    """Probabilities, patterns [12, 12, n, n], and the heads' outputs if asked for. Layers and heads from 0."""
    n = len(ids)
    x = g.W["wte.weight"][ids] + g.W["wpe.weight"][:n]
    mask, pats, outs = np.tril(np.ones((n, n), bool)), [], []
    for layer in range(12):
        h = f"h.{layer}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2)
                   for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        w = g.softmax(np.where(mask, q @ k.transpose(0, 2, 1) / 8, -1e10))
        z = w @ v
        if keep: outs.append(z.copy())
        for a, b in silent:
            if a == layer: z[b] = MEAN[a, b]
        pats.append(w)
        x = x + g.linear(z.transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
        x = x + g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
    return g.softmax(g.layer_norm(x, "ln_f") @ g.W["wte.weight"].T), np.stack(pats), outs


def bits(p, ids): return -np.log2(p[np.arange(len(ids) - 1), ids[1:]])


def scores(p, n, o=0):
    """The three shares for every head. Copy 1 starts at place o, copy 2 at o + n."""
    i = np.arange(o + n + 1, o + 2 * n - 1)                       # not the first or last word of the second copy
    return p[:, :, i, i - 1].mean(-1), p[:, :, i, i - n].mean(-1), p[:, :, i, i - n + 1].mean(-1)


END = 50256                                                     # the "new document" token, as in training
rng = np.random.default_rng(214)
lists = []
for _ in range(LISTS):
    a = rng.integers(0, 50256, N); lists.append(np.r_[END, a, a])
base = [run(ids, keep=True) for ids in lists]
for l in range(12):
    m = np.mean([b[2][l] for b in base], (0, 2))
    for h in range(12): MEAN[l, h] = m[h]
S = np.mean([scores(b[1], N, 1) for b in base], 0)              # [3, 12, 12]
B = np.array([bits(b[0], ids) for b, ids in zip(base, lists)])
first, second = B[:, 1:N].mean(), B[:, N + 1:].mean()
print(f"surprise per token: first copy {first:.2f} bits ({first*np.log(2):.2f} nats), second {second:.2f} bits ({second*np.log(2):.2f} nats)")
top = lambda k, m=8: [(f"block {i//12+1} head {i%12+1}", round(float(S[k].flat[i]), 2)) for i in np.argsort(-S[k].ravel())[:m]]
for k, name in enumerate(("before", "same", "after_same")): print(name, top(k))


def test(silent):
    out = [run(ids, silent) for ids in lists]
    b = np.array([bits(o[0], ids) for o, ids in zip(out, lists)])
    s = np.mean([scores(o[1], N, 1)[2] for o in out], 0)
    return {"first": r(b[:, 1:N].mean(), 2), "second": r(b[:, N + 1:].mean(), 2), "after_same": r(s)}


ind = [divmod(int(i), 12) for i in np.argsort(-S[2].ravel()) if S[2].flat[i] > .35]
prev = [divmod(int(i), 12) for i in np.argsort(-S[0].ravel()) if S[0].flat[i] > .35]
late = [(l, h) for l in range(12) for h in range(12) if (l, h) not in ind and (l, h) not in prev]
rs = np.random.default_rng(3)
rand = [late[i] for i in rs.choice(len(late), len(ind), replace=False)]
removed = {}
for name, sil in (("nothing", []), ("4.11", [(4, 11)]), ("before", prev), ("after_same", ind), ("random", rand)):
    removed[name] = dict(heads=[[a + 1, b + 1] for a, b in sil], **test(sil))
    t = np.array(removed[name]["after_same"])
    print(name, removed[name]["heads"], "second copy", removed[name]["second"], "first", removed[name]["first"], "after_same of the finders", {f"{a+1}.{b+1}": r(t[a, b], 2) for a, b in ind})
json.dump({"long": {"first": r(first, 2), "second": r(second, 2), "mean": r(B.mean(0), 2), "lists": r(B, 2)},
           "heads": {k: r(S[i]) for i, k in enumerate(("before", "same", "after_same"))}, "removed": removed},
          open(HERE.parent / "data" / "repeat.json", "w"))
