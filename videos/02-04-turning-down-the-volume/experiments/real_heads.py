"""GPT-2 small's real attention patterns for one sentence. It loads the model (about 550 MB on disk,
more in memory).   OPENBLAS_NUM_THREADS=2 python real_heads.py <folder with the GPT-2 weights>

Nothing is trained. Writes data/real_heads.json:
  tokens    the thirteen words
  patterns  all 144 heads, [block][head][asking word][answering word], rows add up to 1
  notes     per head: average share (words 2 to 13) on the word right before, on itself and on the first word, how
            spread out the last row is, and the second "cup" looking at the first
  spread    per head: spread of the scores before and after the division by 8, over all allowed pairs
Prints a table for block 5 (our choice for the video), and the clearest head of each kind in all twelve blocks.
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

TEXT, BLOCK = "She poured water from the bottle into the cup until the cup was", 5  # block 5 is "layer 4" in papers
r = lambda x, n=3: np.round(np.asarray(x, float), n).tolist()

ids = g.encode(TEXT)
n, allowed = len(ids), np.tril(np.ones((len(ids), len(ids)), bool))
x = g.W["wte.weight"][ids] + g.W["wpe.weight"][:n]
patterns, spread = [], []
for layer in range(12):  # same steps as gpt2_numpy.gpt2
    h = f"h.{layer}."
    q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2)
               for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
    scores = q @ k.transpose(0, 2, 1)
    w = g.softmax(np.where(allowed, scores / 8, -1e10))
    patterns.append(w)
    spread.append([[float(s[allowed].std()), float(s[allowed].std() / 8)] for s in scores])
    x = x + g.linear((w @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
    x = x + g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
patterns = np.stack(patterns)

p = g.softmax(g.layer_norm(x, "ln_f")[-1] @ g.W["wte.weight"].T)
print(f"check: full {p[g.FULL]:.1%} (should be 11.8%), empty {p[g.EMPTY]:.1%} (should be 8.5%)")

row = np.arange(1, n)
notes = [[{"before": r(a[row, row - 1].mean()), "self": r(a[row, row].mean()), "first": r(a[row, 0].mean()),
           "last_row_top": r(a[-1].max()), "last_row_top_word": g.decode([ids[int(a[-1].argmax())]]),
           "cup_to_cup": r(a[11, 8])} for a in block] for block in patterns]

(HERE.parent / "data" / "real_heads.json").write_text(json.dumps(
    {"text": TEXT, "tokens": [g.decode([i]) for i in ids], "block_shown": BLOCK, "patterns": r(patterns),
     "notes": notes, "spread": r(spread, 2)}, ensure_ascii=False))

print(f"block {BLOCK}")
for i, a in enumerate(notes[BLOCK - 1], 1):
    print(f"  head {i:2}", a)
for kind in ("before", "self", "first", "cup_to_cup"):
    order = sorted(((notes[b][i][kind], b + 1, i + 1) for b in range(12) for i in range(12)), reverse=True)[:6]
    print(kind, "share, block, head:", order)
print("heads that put more than half on the first word, per block:",
      [sum(a["first"] > .5 for a in block) for block in notes])
