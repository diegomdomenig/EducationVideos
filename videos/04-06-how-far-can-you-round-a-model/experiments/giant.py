"""The giant of section 3: the values around it, and what happens if the largest weights are cut down instead of rounded.
    OPENBLAS_NUM_THREADS=2 python giant.py <folder with the GPT-2 weights>
Writes data/giant.json. Surprise is in bits per token, on the first text of look.py."""
import json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
import gpt2_numpy as g

ids = g.encode(eval(re.search(r'TEXT = (\(.*?\))\nTWO', (HERE / "look.py").read_text(), re.S)[1]))
S = "h.3.mlp.c_proj.weight"; w = g.W[S].copy(); order = np.argsort(-np.abs(w).ravel())[:12]
bits = lambda: float(g.losses(ids).mean() / np.log(2)); out = {"largest twelve, with sign": [round(float(x), 2) for x in w.ravel()[order]], "their places": [[int(i) for i in np.unravel_index(o, w.shape)] for o in order], "as released": bits()}
v = w.copy(); v.ravel()[order[0]] = .5; g.W[S] = v; out["the giant cut to 0.5"] = bits()
g.W[S] = np.clip(w, -.5, .5); out["every weight of this table cut to 0.5"] = bits(); g.W[S] = w
for n in [n for n in g.W if n.startswith("h.") and n.endswith("weight") and g.W[n].ndim == 2]: g.W[n] = np.clip(g.W[n], -.5, .5)
out["every weight of the 48 tables cut to 0.5"] = bits()
(HERE.parent / "data" / "giant.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out))
