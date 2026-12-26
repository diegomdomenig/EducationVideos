"""Real GPT-2 small numbers for 2.1. It loads the model (about 550 MB on disk, more in memory).

    OPENBLAS_NUM_THREADS=2 python bars.py <folder with the GPT-2 weights>

Nothing is trained. Writes data/bars.json:
  last    the ten likeliest tokens after the sentence, plus "full" and "empty"
  others  the three likeliest tokens after each of the first twelve words
  after   the ten likeliest tokens after "... the cup was full"
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
from gpt2_numpy import EMPTY, FULL, decode, encode, gpt2

TEXT = "She poured water from the bottle into the cup until the cup was"


def top(p, k): return [[decode([i]), round(float(p[i]), 4)] for i in np.argsort(-p)[:k]]


ids = encode(TEXT + " full")          # one pass is enough: no word looks ahead
p, n = gpt2(ids), len(ids) - 1        # n words in the sentence itself
assert n == 13
out = {"text": TEXT, "tokens": [[decode([i]), int(i)] for i in ids[:n]],
       "last": {"top": top(p[n - 1], 10), "full": round(float(p[n - 1][FULL]), 4), "empty": round(float(p[n - 1][EMPTY]), 4)},
       "others": [[decode([ids[k]]), top(p[k], 3)] for k in range(n - 1)],
       "after": top(p[n], 10)}
(HERE.parent / "data" / "bars.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
print(json.dumps(out, indent=1, ensure_ascii=False))
