"""Everything GPT-2 small does in video 2.6. It loads the model (about 550 MB on disk, more in memory).
    OPENBLAS_NUM_THREADS=2 python one_neuron.py <folder with the GPT-2 weights>

Nothing is trained. Writes data/one_neuron.json:
  switched_off  "The capital of France is", with and without the MLPs, word by word
  neuron        its constant, the words it pushes up and down
  page          a page of The Moonstone: the neuron's sum before the bend, after the bend, and the chance of " as"
                as the next word with the neuron and with this one neuron set to zero
  pairs         short sentences, worked out by hand in the script
  relatives     neurons in all twelve blocks that react to the same phrases
  fact          "The Louvre is a museum in": how the last word's push towards " Paris" is spread over the neurons
  counts        GPT-3's weights, from its published sizes
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

B, N = 11, 1679  # block 12, neuron 1680, when counting from one
AS, PARIS = g.encode(" as")[0], g.encode(" Paris")[0]
r = lambda x, n=3: np.round(np.asarray(x, float), n).tolist()
word = lambda i: g.decode([int(i)])

PAGE = (
    "In a minute more, Miss Rachel came downstairs—very nicely dressed in some soft yellow stuff, that set off her dark "
    "complexion, and clipped her tight (in the form of a jacket) round the waist. She had a smart little straw hat on her "
    "head, with a white veil twisted round it. She had primrose-coloured gloves that fitted her hands like a second skin. "
    "Her beautiful black hair looked as smooth as satin under her hat. Her little ears were like rosy shells—they had a "
    "pearl dangling from each of them. She came swiftly out to us, as straight as a lily on its stem, and as lithe and "
    "supple in every movement she made as a young cat. Nothing that I could discover was altered in her pretty face, but "
    "her eyes and her lips. Her eyes were brighter and fiercer than I liked to see; and her lips had so completely lost "
    "their colour and their smile that I hardly knew them again. She kissed her mother in a hasty and sudden manner on "
    "the cheek. She said, “Try to forgive me, mamma”—and then pulled down her veil over her face so vehemently that she "
    "tore it. In another moment she had run down the steps, and had rushed into the carriage as if it was a hiding-place.")


def run(ids, off=()):
    """Final river, plus every MLP's sums before and after the bend. `off` lists (block, neuron) set to zero."""
    n, before, after = len(ids), [], []
    x = g.W["wte.weight"][ids] + g.W["wpe.weight"][:n]
    mask = np.triu(np.full((n, n), -1e10), 1)
    for b in range(12):
        h = f"h.{b}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2)
                   for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        w = g.softmax(q @ k.transpose(0, 2, 1) / 8 + mask)
        x = x + g.linear((w @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
        s = g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")
        a = g.gelu(s)
        a[:, [m for c, m in off if c == b]] = 0
        x = x + g.linear(a, h + "mlp.c_proj")
        before.append(s.astype("f4")); after.append(a.astype("f4"))
    return x, before, after


probs = lambda x: g.softmax(g.layer_norm(x, "ln_f") @ g.W["wte.weight"].T)
top = lambda p, k=5: [[word(i), r(p[i], 4)] for i in p.argsort()[::-1][:k]]
out = {}

# 1. Every MLP switched off
out["switched_off"] = {}
for name, use in (("on", True), ("off", False)):
    ids, steps = g.encode("The capital of France is"), []
    for _ in range(10):
        p = g.gpt2(ids, use)[-1]
        steps.append(top(p)); ids.append(int(p.argmax()))
    out["switched_off"][name] = {"text": g.decode(ids), "steps": steps}
    print(name, "|", g.decode(ids), "|", steps[0][:3], steps[1][:2])

# 2. The neuron itself. Its push on each word, through the last normalisation's fixed part (river scale left out)
o = g.W[f"h.{B}.mlp.c_proj.weight"][N]
push = ((o - o.mean()) * g.W["ln_f.weight"]) @ g.W["wte.weight"].T
push = (push - push.mean()) / push.std()
i = push.argsort()
out["neuron"] = {"constant": r(g.W[f"h.{B}.mlp.c_fc.bias"][N]), "up": [[word(j), r(push[j], 1)] for j in i[::-1][:12]],
                 "down": [[word(j), r(push[j], 1)] for j in i[:6]]}
print(out["neuron"])

# 3. The page
ids = g.encode(PAGE)
x, before, after = run(ids)
x0, _, _ = run(ids, [(B, N)])
p, p0 = probs(x)[:, AS], probs(x0)[:, AS]
out["page"] = {"tokens": [word(i) for i in ids], "sum": r(before[B][:, N], 2), "fires": r(after[B][:, N], 2),
               "as": r(p, 4), "as_without": r(p0, 4)}
print(len(ids), "tokens. Above 1:")
for j in np.where(after[B][:, N] > .5)[0]:
    print(f"  {after[B][j, N]:.2f}  p(as) {p[j]:.3f} without {p0[j]:.3f}  ...{g.decode(ids[max(0, j - 4):j + 1])}|{word(ids[j + 1])}")
print("share of tokens whose sum is below zero:", (before[B][:, N] < 0).mean(), "median sum", np.median(before[B][:, N]))
print("neurons of this block above zero, per token:", (before[B] > 0).mean(), " all blocks:", r([(s > 0).mean() for s in before]))

# 4. Pairs
out["pairs"] = []
for t in ("She waited as patiently", "She waited very patiently", "She waited so patiently", "She waited patiently",
          "She waited as", "The snow was as white", "The snow was very white", "He is as old", "He is very old"):
    c = g.encode(t)
    x, b, a = run(c)
    P, Q = probs(x[-1:])[0], probs(run(c, [(B, N)])[0][-1:])[0]
    d = {"text": t, "sum": r(b[B][-1, N], 2), "fires": r(a[B][-1, N], 2), "as": r(P[AS]), "as_without": r(Q[AS]),
         "odds_times": r(P[AS] / (1 - P[AS]) / (Q[AS] / (1 - Q[AS])), 1), "top": top(P), "top_without": top(Q)}
    out["pairs"].append(d); print(d)

# 5. Relatives: awake (above 2) after all four "as ..." phrases, asleep (below 0.5) after the same words with "very"
sets = [[], []]
for w in ("patiently", "heavy", "old", "strong"):
    for s, lead in zip(sets, ("as", "very")):
        s.append(np.stack([a[-1] for a in run(g.encode(f"It was {lead} {w}"))[2]]))
yes, no = np.min(sets[0], 0), np.max(sets[1], 0)
rel = [(int(b) + 1, int(n) + 1, r(yes[b, n], 1), r(no[b, n], 1)) for b, n in zip(*np.where((yes > 2) & (no < .5)))]
out["relatives"] = rel; print(len(rel), "relatives (block, neuron, lowest awake, highest asleep):", rel)

# 6. A fact: which neurons push the last word towards " Paris"?
t = "The Louvre is a museum in"
c = g.encode(t)
x, b, a = run(c)
P = probs(x[-1:])[0]
scale = np.sqrt(x[-1].var() + 1e-5)
e = g.W["wte.weight"][PARIS] - g.W["wte.weight"].mean(0)
pushes = np.stack([a[l][-1] * (((M := g.W[f"h.{l}.mlp.c_proj.weight"]) - M.mean(1, keepdims=True)) * g.W["ln_f.weight"] / scale @ e)
                   for l in range(12)])
order = np.dstack(np.unravel_index(np.argsort(-pushes, axis=None), pushes.shape))[0]
pos = np.sort(pushes[pushes > 0])[::-1]
single = [[int(l) + 1, int(n) + 1, r(pushes[l, n], 2), r(probs(run(c, [(l, n)])[0][-1:])[0][PARIS])] for l, n in order[:20]]
group = {k: r(probs(run(c, [tuple(z) for z in order[:k]])[0][-1:])[0][PARIS]) for k in (1, 2, 5, 10, 20, 50, 100, 200)}
out["fact"] = {"text": t, "top": top(P), "biggest": single, "switch_off_the_biggest": group,
               "for_half_of_the_push": int(np.searchsorted(pos.cumsum(), pos.sum() / 2) + 1), "pushing_up": len(pos)}
print(out["fact"])

# 7. GPT-3: width 12,288, 96 blocks, inner width four times as large, 50,257 tokens, 2,048 places
d, L = 12288, 96
mlp, att = L * (8 * d * d + 5 * d), L * (4 * d * d + 4 * d)
rest = 50257 * d + 2048 * d + (2 * L + 1) * 2 * d
total = mlp + att + rest
out["counts"] = {"one_square": d * d, "mlp": mlp, "attention": att, "embeddings_and_norms": rest, "total": total,
                 "mlp_share": r(mlp / total), "mlp_weights_only": L * 8 * d * d}
print(out["counts"])
(HERE.parent / "data" / "one_neuron.json").write_text(json.dumps(out, ensure_ascii=False))
