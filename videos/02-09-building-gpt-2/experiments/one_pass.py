"""One trip of the bottle-and-cup sentence through GPT-2 small, with everything the video shows of it.
    OPENBLAS_NUM_THREADS=2 python one_pass.py <folder with the GPT-2 weights>
Writes data/one_pass.json, for "...until the cup was" and "...until the bottle was":
  steps     the last river read with the logit lens at the start and after each of the 24 additions:
            five best guesses, share of "full" and "empty", their places in the list, score of "full" minus "empty"
  looks     for blocks 1 to 12, how much "was" looks at each word, average and strongest of the twelve heads (as [head, share])
  awake     share of the 3,072 neurons above zero in each block, all words together
And once for the first sentence: single, what happens to the share of "full" when one weight, chosen at random, is set to zero (200 tries,
all tables except the place table)."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

E = g.W["wte.weight"]; FULL, EMPTY = g.encode(" full")[0], g.encode(" empty")[0]
TEXT = "She poured water from the bottle into the cup until the {} was"


def trip(ids):
    n = len(ids); x = E[ids] + g.W["wpe.weight"][:n]; mask = np.triu(np.full((n, n), -1e10), 1); s, looks, awake = [x[-1].copy()], [], []
    for layer in range(12):
        h = f"h.{layer}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        a = g.softmax(q @ k.transpose(0, 2, 1) / 8 + mask); looks.append(a[:, -1])
        x = x + g.linear((a @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj"); s.append(x[-1].copy())
        m = g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc"); awake.append(float((m > 0).mean()))
        x = x + g.linear(g.gelu(m), h + "mlp.c_proj"); s.append(x[-1].copy())
    return np.array(s), np.array(looks), awake


out = {}
for noun in ("cup", "bottle"):
    ids = g.encode(TEXT.format(noun)); s, looks, awake = trip(ids); z = g.layer_norm(s, "ln_f") @ E.T; p = g.softmax(z)
    assert np.allclose(p[-1], g.gpt2(ids)[-1], atol=1e-5)
    name = lambda i: "start" if i == 0 else f"block {(i + 1) // 2} " + ("attention" if i % 2 else "MLP")
    out[noun] = {"steps": [{"after": name(i), "best": [[g.decode([j]).strip(), round(float(q[j]), 4)] for j in np.argsort(-q)[:5]], "full": round(float(q[FULL]), 5), "empty": round(float(q[EMPTY]), 5),
                            "place of full": int((q > q[FULL]).sum()) + 1, "place of empty": int((q > q[EMPTY]).sum()) + 1, "full minus empty": round(float(z[i][FULL] - z[i][EMPTY]), 2)} for i, q in enumerate(p)],
                 "looks": [{"average": [round(float(w), 3) for w in a.mean(0)], "strongest": [[int(a[:, j].argmax()) + 1, round(float(a[:, j].max()), 3)] for j in range(len(ids))]} for a in looks], "awake": [round(a, 3) for a in awake]}
    for i, r in enumerate(out[noun]["steps"]): print(noun, r["after"], r["best"][:4], r["full"], r["empty"], r["place of full"], r["place of empty"], r["full minus empty"])
ids = g.encode(TEXT.format("cup")); base = g.gpt2(ids)[-1]; rng = np.random.default_rng(9); names = sorted(k for k in g.W if g.W[k].ndim == 2 and "wpe" not in k); sizes = np.array([g.W[k].size for k in names]); moves = []
for _ in range(200):
    k = names[rng.choice(len(names), p=sizes / sizes.sum())]; w = g.W[k]; i = tuple(int(rng.integers(m)) for m in w.shape); old = w[i]
    if not w.flags.writeable: g.W[k] = w = w.copy()
    w[i] = 0; q = g.gpt2(ids)[-1]; w[i] = old; moves.append((abs(float(q[FULL] - base[FULL])), k, i, int(q.argmax()) == FULL))
moves.sort(reverse=True); out["single"] = {"tries": 200, "full, untouched": round(float(base[FULL]), 5), "largest change of its share": moves[0][0], "median change": moves[100][0], "full stays first": all(m[3] for m in moves)}
print(out["single"], moves[0]); print([len(json.dumps(out))])
(HERE.parent / "data" / "one_pass.json").write_text(json.dumps(out, ensure_ascii=False))
