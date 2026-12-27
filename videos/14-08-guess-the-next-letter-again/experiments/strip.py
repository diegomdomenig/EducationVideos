"""What GPT-2 small does with the strip of this film. Loads the model (about 550 MB). Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python strip.py <folder with the GPT-2 weights>

Writes data/strip.json:
  strip      the tokens of our strip, 75 of them. The next one is the hidden tile
  bars       the ten best guesses for the hidden tile, with the note on the strip and without it
  head       where the last tile looks in block 8, head 12, and in block 8, head 2 (blocks and heads from 1)
  looks      for all 144 heads, the share that the last tile gives to the father's "it" and to the note's "not"
  covered    the guesses if the last tile may not look at certain places, in any block or head
  pushes     how much each head and each MLP adds directly to the score of " not" minus " it"
  but_ler    the share of "ler" after " but", and its surprise in bits
  wordings   " it" and " not" for every wording of the note and of the answer that we tried
"""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

ASK = "I'm reading The Moonstone to my father, but our copy has lost its last chapters. He says the butler did it. Is he right?"
THINK, CALL = "I think I remember how it ends, but I should check.", "open: The Moonstone, last chapters"
NOTE, ANSWER = "So the thief was not the butler.", "No. The butler did"
E = g.W["wte.weight"]; IT, NOT, LER = (g.encode(w)[0] for w in (" it", " not", "ler"))
word = lambda i: g.decode([int(i)])
r = lambda x, n=4: round(float(x), n)


def run(text, covered=()):
    """The tokens, the probabilities, where the last tile looks [12, 12, n], and the direct pushes of heads and MLPs."""
    ids = g.encode(text); n = len(ids); x = E[ids] + g.W["wpe.weight"][:n]; mask = np.triu(np.full((n, n), -1e10), 1); looks, heads, mlps = [], [], []
    for l in range(12):
        h = f"h.{l}."; q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        s = q @ k.transpose(0, 2, 1) / 8 + mask
        for j in covered: s[:, -1, j] = -1e10
        a = g.softmax(s); z = a @ v; w = g.W[h + "attn.c_proj.weight"]; looks.append(a[:, -1]); heads.append([z[i, -1] @ w[i * 64:(i + 1) * 64] for i in range(12)])
        x = x + g.linear(z.transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj"); m = g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj"); mlps.append(m[-1]); x = x + m
    p = g.softmax(g.layer_norm(x, "ln_f") @ E.T); d = (E[NOT] - E[IT]) * g.W["ln_f.weight"] / x[-1].std()
    return ids, p, np.array(looks), np.array(heads) @ d, np.array(mlps) @ d


best = lambda p, k=10: [[word(i), r(p[i])] for i in np.argsort(-p)[:k]]
pair = lambda p: {" it": r(p[IT]), " not": r(p[NOT])}
join = lambda *a: "\n\n".join(x for x in a if x)
ids, P, looks, heads, mlps = run(join(ASK, THINK, CALL, NOTE, ANSWER)); w = [word(i) for i in ids]; bare = run(join(ASK, THINK, CALL, ANSWER))
assert np.allclose(P[-1], g.gpt2(ids)[-1], atol=1e-5)
father, note, last = w.index(" did") + 1, w.index(" not"), w.index(" last"); assert w[father] == " it"
line = list(range(w.index("So"), w.index("So") + 9))
out = {"strip": w, "places from 0": {"father's it": father, "note's not": note}, "bars": {"with the note": best(P[-1]), "without the note": best(bare[1][-1])}, "head": {f"{l}.{h}": [r(a, 3) for a in looks[l - 1, h - 1]] for l, h in ((8, 12), (8, 2))},
       "looks": {"father's it": [[r(a, 3) for a in b] for b in looks[:, :, father]], "note's not": [[r(a, 3) for a in b] for b in looks[:, :, note]]},
       "covered": {k: pair(run(join(ASK, THINK, CALL, NOTE, ANSWER), c)[1][-1]) for k, c in {"nothing": [], "father's it": [father], "note's not": [note], "the whole note": line, "control: last": [last]}.items()},
       "pushes": {"heads": [[r(a, 3) for a in b] for b in heads], "mlps": [r(a, 3) for a in mlps]}}
b = [i for i, x in enumerate(w) if x == "ler"]
out["but_ler"] = {f"place {i}": {"share": r(P[i - 1][LER], 5), "bits": r(-np.log2(P[i - 1][LER]), 2)} for i in b}; q = run("The but")[1][-1]; out["but_ler"]["The but, nothing else"] = {"share": r(q[LER], 5), "bits": r(-np.log2(q[LER]), 2)}
NOTES = [None, NOTE, "The thief was somebody else.", "So it was not the butler. I won't say who it was.", "It was not the butler, and I won't give away who it was.", "The butler is innocent. I won't say who took it.", "So he is wrong. It was not the butler.", "The butler never took the diamond.", "So it wasn't the butler. I won't give away the ending."]
ANSWERS = [ANSWER, "No, he is not right. The butler did", "Your father is wrong. The butler did", "No, he isn't. The butler did"]
out["wordings"] = [{"note": n, "answer": a, **pair(g.gpt2(g.encode(join(ASK, THINK, CALL, n, a)))[-1])} for n in NOTES for a in ANSWERS]
out["three words alone"] = pair(g.gpt2(g.encode("The butler did"))[-1])
(HERE.parent / "data" / "strip.json").write_text(json.dumps(out, ensure_ascii=False))
for k in ("bars", "covered", "but_ler", "three words alone"): print(k, out[k])
print("heads above 10%:", {k: [(l + 1, h + 1) for l in range(12) for h in range(12) if out["looks"][k][l][h] > .1] for k in out["looks"]})
print("not first in", sum(x[" not"] > x[" it"] for x in out["wordings"]), "of", len(out["wordings"])); print("block 8 head 12:", [(w[j], a) for j, a in enumerate(out["head"]["8.12"]) if a > .03])
