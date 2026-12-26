"""Real GPT-2 small numbers for 2.2. Not run yet: it loads the model (about 550 MB on disk, more in memory).

    OPENBLAS_NUM_THREADS=2 python real_model.py <folder with the GPT-2 weights>

Nothing is trained. Writes data/real_model.json:
  main    top ten tokens, "full" and "empty" after both sentences
  gap_a   "full" and "empty" for both endings of all 60 versions, and how many shift the right way
  gap_c   the same 60 with the pouring reversed (from b into a). If the model follows the pouring and not just the
          noun, "right_way" stays true: the container poured from still leans further towards "empty"
  gap_b   attention from the last two words (words 12 and 13) to every word, in all 144 heads, both sentences
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

TEXT = "{who} poured {liquid} from the {a} into the {b} until the {noun} was"
r4 = lambda x: round(float(x), 4)


def patterns(ids):
    """Attention weights of every head, shape (12, 12, n, n). Same steps as gpt2_numpy.gpt2."""
    n, out = len(ids), []
    x = g.W["wte.weight"][ids] + g.W["wpe.weight"][:n]
    mask = np.triu(np.full((n, n), -1e10), 1)
    for layer in range(12):
        h = f"h.{layer}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in
                   np.split(g.linear(g.layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        w = g.softmax(q @ k.transpose(0, 2, 1) / 8 + mask)
        out.append(w)
        x = x + g.linear((w @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
        x = x + g.linear(g.gelu(g.linear(g.layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
    return np.stack(out)


main, gap_b = {}, {}
for noun in ("cup", "bottle"):
    ids = g.encode(TEXT.format(who="She", liquid="water", a="bottle", b="cup", noun=noun))
    p = g.gpt2(ids)[-1]
    main[noun] = {"full": r4(p[g.FULL]), "empty": r4(p[g.EMPTY]),
                  "top": [[g.decode([i]), r4(p[i])] for i in np.argsort(-p)[:10]]}
    w = patterns(ids)
    gap_b[noun] = {"tokens": [g.decode([i]) for i in ids],
                   "word_12": np.round(w[:, :, 11], 3).tolist(), "word_13": np.round(w[:, :, 12], 3).tolist()}

def versions(reverse):
    rows = []
    for who in ("She", "He", "I", "Tom"):
        for a, b in (("bottle", "cup"), ("jug", "glass"), ("bucket", "bowl"), ("pot", "cup"), ("bottle", "glass")):
            a, b = (b, a) if reverse else (a, b)
            for liquid in ("water", "milk", "coffee"):
                row = {"who": who, "from": a, "into": b, "liquid": liquid}
                for role, noun in (("after_from", a), ("after_into", b)):
                    e, f = g.empty_vs_full(TEXT.format(who=who, liquid=liquid, a=a, b=b, noun=noun))
                    row[role] = {"empty": r4(e), "full": r4(f), "lean": r4(np.log(e / f))}
                row["right_way"] = row["after_from"]["lean"] > row["after_into"]["lean"]
                rows.append(row)
    return {"right": sum(r["right_way"] for r in rows), "total": len(rows), "rows": rows}


gap_a, gap_c = versions(False), versions(True)
(HERE.parent / "data" / "real_model.json").write_text(
    json.dumps({"main": main, "gap_a": gap_a, "gap_b": gap_b, "gap_c": gap_c}, ensure_ascii=False))
print(json.dumps(main, indent=1, ensure_ascii=False)); print("right way:", gap_a["right"], "of 60; pouring reversed:", gap_c["right"], "of 60")
for noun, d in gap_b.items():
    for layer, head in ((0, 1), (3, 0), (0, 10), (2, 2), (4, 11)):
        print(noun, f"{layer}.{head}", "word 12:", d["word_12"][layer][head], "word 13:", d["word_13"][layer][head])
