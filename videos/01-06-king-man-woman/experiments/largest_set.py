"""Distances and angles between chosen words in the authors' largest set (1,600 numbers per word).
The search over every word is in largest_set_full.py; this one needs only the 12,109 commonest.

    curl -r 0-62914559 -o part.gz https://www.fit.vut.cz/person/imikolov/public/rnnlm/word_projections-1600.txt.gz
    python3 -I largest_set.py part.gz ../data/rnn1600_part.json

The whole file is 425 MB, so this reads only the first 60 MB. The words appear to be sorted from common to rare."""
import json, sys, zlib
import numpy as np

lines = zlib.decompressobj(31).decompress(open(sys.argv[1], "rb").read()).decode("latin1").split("\n")[1:-1]
W, V = [], []
for l in lines:
    w, r = l.split(" ", 1); x = np.fromstring(r, sep=" ", dtype=np.float32)
    if len(x) == 1600: W.append(w); V.append(x)
V = np.array(V); V /= np.linalg.norm(V, axis=1, keepdims=True); I = {w: i for i, w in enumerate(W)}; v = lambda w: V[I[w.upper()]]


def look(y, q):
    s = V @ (y / np.linalg.norm(y)); o = np.argsort(-s)[:10]
    return {"top": [[W[j].lower(), round(float(s[j]), 3)] for j in o], f"rank of {q}": int((s > s[I[q.upper()]]).sum()) + 1, f"score of {q}": round(float(s[I[q.upper()]]), 3)}


step, gap = v("woman") - v("man"), v("queen") - v("king"); y = v("king") + step
R = {"words searched": len(W), "words in the full file": 82390, "place in the word list": {w: I[w.upper()] + 1 for w in "man simpson woman king queen".split()},
     "neighbours of king": look(v("king"), "queen"), "king - man + woman": look(y, "queen"),
     "straight-line distance": {"king to queen": round(float(np.linalg.norm(gap)), 3), "landing point to king": round(float(np.linalg.norm(step)), 3), "landing point to queen": round(float(np.linalg.norm(y - v("queen"))), 3)},
     "agreement of the two arrows": round(float(step @ gap / np.linalg.norm(step) / np.linalg.norm(gap)), 3)}
s0, s1 = V @ v("king"), V @ (y / np.linalg.norm(y))
R["closeness before and after the sum"] = {w: [round(float(s0[I[w.upper()]]), 3), round(float(s1[I[w.upper()]]), 3)] for w in "queen prince adams smith jackson wilson powell moore williams peterson simpson".split()}
g = np.random.default_rng(0); k = g.integers(0, len(W), (20000, 4)); P, Q = V[k[:, 0]] - V[k[:, 1]], V[k[:, 2]] - V[k[:, 3]]
c = (P * Q).sum(1) / (np.linalg.norm(P, axis=1) * np.linalg.norm(Q, axis=1) + 1e-9)
R["agreement of arrows between random words"] = {"average": round(float(c.mean()), 3), "spread (standard deviation)": round(float(c.std()), 3), "share above king-queen": round(float((c > R["agreement of the two arrows"]).mean()), 3)}
R["agreement of man-woman with other pairs"] = {
    p: round(float(step @ (v(p.split()[1]) - v(p.split()[0])) / np.linalg.norm(step) / np.linalg.norm(v(p.split()[1]) - v(p.split()[0]))), 3)
    for p in "boy girl,brother sister,father mother,son daughter,husband wife,uncle aunt,prince princess,he she,king queen".split(",")}
json.dump(R, open(sys.argv[2], "w"), indent=1); print(json.dumps(R, indent=1))
