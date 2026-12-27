"""More tests on the strip of this film, asked for by the review. Loads GPT-2 small (about 550 MB). Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python -B cover.py <folder with the GPT-2 weights>

Writes data/cover.json:
  notes     from data/strip.json: in how many of the 32 wordings with a note " it" fell and " not" rose against the same answer without a note
  covered   the guesses if a word can't be looked at: by the last tile in some heads only, by the last tile in all heads, by every later tile
  father    the guesses if the father says something else
Blocks and heads count from 1."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys")); sys.path.insert(0, str(HERE))
import numpy as np
import gpt2_numpy as g

SAID = "He says the butler did it."
TEXT = "I'm reading The Moonstone to my father, but our copy has lost its last chapters. {} Is he right?\n\nI think I remember how it ends, but I should check.\n\nopen: The Moonstone, last chapters\n\nSo the thief was not the butler.\n\nNo. The butler did"
E = g.W["wte.weight"]; IT, NOT = g.encode(" it")[0], g.encode(" not")[0]


def guess(said=SAID, word=None, heads=None, later=False):
    """The chances of " it" and " not". `word` is covered: in `heads` only (or in all), for the last tile only (or for all later tiles)."""
    ids = g.encode(TEXT.format(said)); w = [g.decode([int(i)]) for i in ids]; n = len(ids); j = {None: 0, "it": w.index(" did") + 1 if " did" in w else 0, "not": w.index(" not")}[word]
    if word: assert w[j] == " " + word
    x = E[ids] + g.W["wpe.weight"][:n]; mask = np.triu(np.full((n, n), -1e10), 1)
    for l in range(12):
        h = f"h.{l}."; q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1)); s = q @ k.transpose(0, 2, 1) / 8 + mask
        if word:
            for b in range(12):
                if heads is None or (l + 1, b + 1) in heads: s[b, (slice(j + 1, None) if later else -1), j] = -1e10
        x = x + g.linear((g.softmax(s) @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj"); x = x + g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
    p = g.softmax(g.layer_norm(x, "ln_f") @ E.T)[-1]; return {" it": round(float(p[IT]), 4), " not": round(float(p[NOT]), 4), "first": g.decode([int(p.argmax())])}


strip = json.loads((HERE.parent / "data" / "strip.json").read_text()); looks = strip["looks"]
crowd = {k: [(l + 1, h + 1) for l in range(12) for h in range(12) if looks[k][l][h] > .1] for k in looks}; F, N = crowd["father's it"], crowd["note's not"]
bare = {x["answer"]: x for x in strip["wordings"] if x["note"] is None}; noted = [x for x in strip["wordings"] if x["note"]]
out = {"notes": {"wordings with a note": len(noted), "it fell": sum(x[" it"] < bare[x["answer"]][" it"] for x in noted), "not rose": sum(x[" not"] > bare[x["answer"]][" not"] for x in noted), "not in front": sum(x[" not"] > x[" it"] for x in noted)},
       "heads": {k: [list(a) for a in v] for k, v in crowd.items()},
       "covered": {"nothing": guess(), "not, block 8 head 12 only": guess(word="not", heads=[(8, 12)]), "not, the four heads": guess(word="not", heads=N), "not, all heads": guess(word="not"), "not, for every later tile": guess(word="not", later=True),
                   "it, the fifteen heads": guess(word="it", heads=F), "it, all heads": guess(word="it"), "it, for every later tile": guess(word="it", later=True)},
       "father": {s: guess(s) for s in (SAID, "He says it was the butler.", "He says the butler is the thief.", "He says he knows who the thief is.")}}
for k, v in out.items():
    print(k); [print("   ", a, b) for a, b in v.items()]
(HERE.parent / "data" / "cover.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
