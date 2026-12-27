"""Three small looks at GPT-2 small, on top of repeat.py (which needs to be in the same folder). Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python words.py <folder with the GPT-2 weights>

Writes data/words.json:
  shown   twelve drawable words, drawn by a fixed seed, read twice: guesses, surprise, patterns of the heads we show
  paths   the finder (block 6, head 6) with the notes of the "word before" heads taken out of its keys only,
          or out of its queries only. Shares on the right place and on the start mark,
          averaged over ten lists of 50 random tokens
  name    an invented surname met twice in an ordinary paragraph: chance of each of its pieces
"""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import gpt2_numpy as g

r = lambda x, n=3: np.round(np.asarray(x, float), n).tolist()
END, BEFORE, FINDER = 50256, [(2, 2), (3, 2), (3, 3), (3, 7), (3, 8), (4, 11)], (5, 5)   # from 0: "word before" heads below block 6


def run(ids):
    n = len(ids); x = g.W["wte.weight"][ids] + g.W["wpe.weight"][:n]; mask = np.tril(np.ones((n, n), bool)); pats, notes, seen = [], {}, None
    for l in range(12):
        h = f"h.{l}."
        if l == FINDER[0]: seen = x.copy()
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        w = g.softmax(np.where(mask, q @ k.transpose(0, 2, 1) / 8, -1e10)); z = w @ v; pats.append(w)
        for a, b in BEFORE:
            if a == l: notes[a, b] = z[b] @ g.W[h + "attn.c_proj.weight"][b * 64:b * 64 + 64]
        x = x + g.linear(z.transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
        x = x + g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
    return g.softmax(g.layer_norm(x, "ln_f") @ g.W["wte.weight"].T), np.stack(pats), notes, seen


def finder(xq, xk):
    l, b = FINDER; h = f"h.{l}."; n = len(xq); part = lambda x, i: g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn")[:, 768 * i + 64 * b:768 * i + 64 * b + 64]
    return g.softmax(np.where(np.tril(np.ones((n, n), bool)), part(xq, 0) @ part(xk, 1).T / 8, -1e10))


out = {}
# 1 · twelve words, twice
POOL = "anchor bell bottle bridge candle castle clock crown feather fish flag hammer ladder lamp moon mirror needle pencil piano rope ship spider spoon tent tree umbrella violin wheel window apple".split()
POOL = [w for w in POOL if len(g.encode(" " + w)) == 1]
pick = [POOL[i] for i in np.random.default_rng(14).choice(len(POOL), 12, replace=False)]
ids = np.array([END] + [g.encode(" " + w)[0] for w in pick] * 2)
p, pats, _, _ = run(ids)
n = len(pick); b = -np.log2(p[np.arange(len(ids) - 1), ids[1:]])
print("words", pick); print("bits", r(b, 1))
print("its favourite after each word", [(g.decode([ids[i]]), g.decode([int(p[i].argmax())]), round(float(p[i].max()), 2)) for i in range(len(ids))])
show = {"block 1 head 2": (0, 1), "block 4 head 1": (3, 0), "block 5 head 12": (4, 11), "block 6 head 6": (5, 5)}
for name, (l, h) in show.items():
    a = pats[l, h]; print(name, [(pick[(i - 1) % n], int(a[i].argmax()), round(float(a[i].max()), 2)) for i in range(n + 1, 2 * n + 1)])
print("finder during the first copy: share on the very first token", r(pats[5, 5][2:n + 1, 0], 2))
out["shown"] = {"words": pick, "bits": r(b, 2), "patterns": {k: r(pats[l, h]) for k, (l, h) in show.items()}, "guess": [[g.decode([int(j)]) for j in np.argsort(-p[i])[:4]] for i in range(len(ids))], "chance": [r(np.sort(p[i])[::-1][:4]) for i in range(len(ids))]}

# 2 · which of the finder's lists reads the note?
rng = np.random.default_rng(214); runs = []
for _ in range(10): a = rng.integers(0, 50256, 50); runs.append(run(np.r_[END, a, a]))
mean = {k: np.mean([x[2][k] for x in runs], (0, 1)) for k in BEFORE}
def share(where, heads):
    s = []
    for _, _, notes, x in runs:
        y = x - sum((notes[k] - mean[k] for k in heads), 0 * x); w = finder(y if "q" in where else x, y if "k" in where else x)
        i = np.arange(52, 100); s.append([w[i, i - 49].mean(), w[i, 0].mean()])
    return r(np.mean(s, 0))
out["paths"] = {"as it is": share("", BEFORE), "block 5 head 12 out of the keys": share("k", [(4, 11)]), "all six out of the keys": share("k", BEFORE), "all six out of the queries": share("q", BEFORE)}
print(out["paths"])

# 3 · a name nobody has seen
TEXT = "Nobody in the village had expected Mr. Quennelthorpe to open a shop. He was a quiet man, and he had never sold anything in his life. But on Monday morning the door stood open, and behind the counter stood Mr. Quennelthorpe"
ids = np.r_[END, g.encode(TEXT)]; p, pats, _, _ = run(ids); toks = [g.decode([i]) for i in ids]
at = [i for i, t in enumerate(toks) if t == " Mr"]
out["name"] = {"text": TEXT, "pieces": [[(toks[j], round(float(p[j - 1, ids[j]]), 4)) for j in range(a, min(a + 8, len(ids)))] for a in at]}
print(out["name"]["pieces"]); print("finder in the second name", [(toks[i], toks[int(pats[5, 5][i].argmax())], int(pats[5, 5][i].argmax()), round(float(pats[5, 5][i].max()), 2)) for i in range(at[1], len(ids))])
json.dump(out, open(HERE.parent / "data" / "words.json", "w"))
