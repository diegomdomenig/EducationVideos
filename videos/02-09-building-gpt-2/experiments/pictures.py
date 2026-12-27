"""Real numbers for the pictures: small crops of GPT-2 small's tables, and what it writes after our sentence.
    OPENBLAS_NUM_THREADS=2 python pictures.py <folder with the GPT-2 weights>
Writes data/tables.npz (crops of 96 x 96 weights, and the rows of thirty words, signed, scaled to -127..127) and data/writes.json (the model's favourite words, one after another)."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

crop = lambda w: (np.clip(w[200:296, 300:396] / (2.2 * w.std()), -1, 1) * 127).astype(np.int8)
out = {"words": crop(g.W["wte.weight"])}
for b in range(12):
    h = f"h.{b}."; a, o, e, c = g.W[h + "attn.c_attn.weight"], g.W[h + "attn.c_proj.weight"], g.W[h + "mlp.c_fc.weight"], g.W[h + "mlp.c_proj.weight"].T
    out[f"b{b}"] = np.stack([crop(x) for x in (a[:, :768], a[:, 768:1536], a[:, 1536:], o, *[e[:, 768 * k:768 * (k + 1)] for k in range(4)], *[c[:, 768 * k:768 * (k + 1)] for k in range(4)])])
VOC = "the of and water cup bottle She was full empty until river poured into from London sea blue seven night door write music stone table under Paris cat light three".split()
E = g.W["wte.weight"]; ids = [g.encode(" " + w) for w in VOC]; assert all(len(i) == 1 for i in ids); rows = E[[i[0] for i in ids], 300:396]; out["rows"] = (np.clip(rows / (2.2 * E.std()), -1, 1) * 127).astype(np.int8)      # the rows of these very words, 96 of the 768 numbers
np.savez_compressed(HERE.parent / "data" / "tables.npz", **out)
ids = g.encode("She poured water from the bottle into the cup until the cup was"); n = len(ids)
for _ in range(16): ids.append(int(g.gpt2(ids)[-1].argmax()))
w = [g.decode([i]) for i in ids[n:]]; (HERE.parent / "data" / "writes.json").write_text(json.dumps({"always the top word": w})); print(w)
