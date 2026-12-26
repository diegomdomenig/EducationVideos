"""The logit lens on GPT-2 small: score the last river with the model's own output step after every block.
Method: nostalgebraist, "interpreting GPT: the logit lens" (2020). Nothing is trained. The model needs about 550 MB on disk, more in memory.
    OPENBLAS_NUM_THREADS=2 python lens.py <folder with the GPT-2 weights>
Writes data/lens.json:
  sentence, tokens
  blocks    for blocks 1 to 12: the five best guesses of the last river as [word, share]
  halves    the same after the attention floor and after the MLP floor of each block (24 additions)
  words     share of a few chosen words after each block
  the       after blocks 1, 2 and 4, the best guess for six different sentences that end in "the"
  sum       largest difference between the final river and (word + place + 24 additions), a check
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

SHIP = "The ship sank to the bottom of the"
THE = [SHIP, "She opened the door and walked into the", "She put the key in the lock and opened the", "The ferret chased the", "The cat sat on the", "The sun rises in the"]
E = g.W["wte.weight"]


def rivers(text):
    """The last word's river: at the start, then after each of the 24 additions."""
    ids = g.encode(text); n = len(ids); x = E[ids] + g.W["wpe.weight"][:n]; mask = np.triu(np.full((n, n), -1e10), 1); out, added = [x[-1].copy()], []
    for layer in range(12):
        h = f"h.{layer}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        d = g.linear((g.softmax(q @ k.transpose(0, 2, 1) / 8 + mask) @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj"); x = x + d; added.append(d[-1]); out.append(x[-1].copy())
        d = g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj"); x = x + d; added.append(d[-1]); out.append(x[-1].copy())
    return ids, np.array(out), np.array(added)


lens = lambda s: g.softmax(g.layer_norm(s, "ln_f") @ E.T)
best = lambda p, k=5: [[g.decode([i]).strip(), round(float(p[i]), 4)] for i in np.argsort(-p)[:k]]
ids, s, d = rivers(SHIP); p = lens(s)
assert np.allclose(p[-1], g.gpt2(ids)[-1], atol=1e-5)
pick = {w: g.encode(" " + w)[0] for w in ("same", "world", "sea", "hill", "ocean")}
out = {"sentence": SHIP, "tokens": [g.decode([i]) for i in ids], "blocks": [best(q) for q in p[2::2]], "halves": [best(q, 3) for q in p[1:]],
       "words": {w: [round(float(q[i]), 4) for q in p[2::2]] for w, i in pick.items()},
       "the": {t: [best(lens(rivers(t)[1])[k], 1)[0] for k in (2, 4, 8)] for t in THE},
       "sum": float(np.abs(s[0] + d.sum(0) - s[-1]).max())}
(HERE.parent / "data" / "lens.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for n, b in enumerate(out["blocks"], 1): print(n, b)
for n, b in enumerate(out["halves"]): print("attention" if n % 2 == 0 else "MLP      ", n // 2 + 1, b)
print(out["words"], out["the"], out["sum"])
