"""The famous sum and the 8,000 grammar questions in the authors' largest set, over all 82,390 words.

    python3 -I largest_set_full.py word_projections-1600.txt.gz <questions folder> ../data/rnn1600.json

The file (425 MB) is read twice as a stream, a block of rows at a time, keeping only the best matches."""
import gzip, json, pathlib, sys
import numpy as np

path, qdir, out = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
Q = [a.split() + [b.split()[1]] for a, b in zip(open(qdir / "msr_q.txt"), open(qdir / "msr_a.txt"))]
Q = [[w.upper() for w in q] for q in Q]
need = {w for q in Q for w in q} | {"KING", "MAN", "WOMAN", "QUEEN"}


def rows():
    with gzip.open(path, "rt", encoding="latin1") as f:
        n, d = map(int, f.readline().split())
        for i, line in enumerate(f):
            w, r = line.split(" ", 1); yield i, w, r


vec, idx, seen = {}, {}, 0
for i, w, r in rows():
    seen += 1
    if w in need and w not in vec: x = np.fromstring(r, sep=" ", dtype=np.float32); vec[w] = x / np.linalg.norm(x); idx[w] = i
Q = [q for q in Q if all(w in vec for w in q)]
unit = lambda x: x / np.linalg.norm(x)
king, total = vec["KING"], unit(vec["KING"] - vec["MAN"] + vec["WOMAN"])
A, B, C, T = (np.array([idx[q[k]] for q in Q]) for k in range(4))
Y = np.array([vec[q[1]] - vec[q[0]] + vec[q[2]] for q in Q], dtype=np.float32)
Z = np.array([vec[q[2]] for q in Q], dtype=np.float32)  # the lazy method: the starting word alone
P = np.array([vec[q[1]] + vec[q[2]] for q in Q], dtype=np.float32)  # adding without subtracting
best = {k: (np.full(len(Q), -9.0, np.float32), np.full(len(Q), -1)) for k in ("no rule", "rule", "lazy", "add only")}
tops, above = {"sum": [], "king": []}, {"sum": 0, "king": 0}


def block(ids, words, X):
    X = np.array(X, dtype=np.float32); X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-9; ids = np.array(ids)
    for name, y in (("sum", total), ("king", king)):
        s = X @ y; above[name] += int((s > float(vec["QUEEN"] @ y) + 1e-6).sum())
        tops[name] = sorted(tops[name] + [(float(s[j]), words[j]) for j in np.argsort(-s)[:12]], reverse=True)[:12]
    for name in best:
        if name != "rule": S = X @ {"no rule": Y, "lazy": Z, "add only": P}[name].T
        if name == "no rule": keep = S.copy()
        if name == "rule": S = keep
        if name != "no rule":
            for bar in (A, B, C):
                hit = np.where((bar >= ids[0]) & (bar <= ids[-1]))[0]; S[bar[hit] - ids[0], hit] = -9
        m = S.argmax(0); v = S[m, np.arange(len(Q))]; bv, bi = best[name]; up = v > bv; bv[up] = v[up]; bi[up] = ids[m[up]]


ids, words, X = [], [], []
for i, w, r in rows():
    ids.append(i); words.append(w); X.append(np.fromstring(r, sep=" ", dtype=np.float32))
    if len(ids) == 1000: block(ids, words, X); ids, words, X = [], [], []
if ids: block(ids, words, X)
t = lambda name: [[w.lower(), round(s, 4)] for s, w in tops[name]]
right = {k: int((best[k][1] == T).sum()) for k in best}; free = best["no rule"][1]
R = {"words searched": seen, "size": 1600, "king - man + woman": {"without the rule": t("sum"), "with the rule": [x for x in t("sum") if x[0] not in ("king", "man", "woman")], "rank of queen without the rule": above["sum"] + 1},
     "neighbours of king": t("king"), "rank of queen among king's neighbours (king itself is 1)": above["king"] + 1,
     "the paper's grammar questions": {"questions": len(Q), "right with the rule": right["rule"], "right without it": right["no rule"], "right with the lazy method (nearest to the starting word, with the rule)": right["lazy"], "right when adding without subtracting (with the rule)": right["add only"], "percent": {k: round(100 * x / len(Q), 2) for k, x in right.items()},
         "without the rule, a word from the question comes back": int(((free == A) | (free == B) | (free == C)).sum())}}
kinds = "".join(l[0] for l in open(qdir / "msr_a.txt"))      # J adjectives, N nouns, V verbs
json.dump({"about": "one character per question, in the order of the test file: 1 right, 0 wrong", "kind": kinds, **{k: "".join("01"[int(x)] for x in best[k][1] == T) for k in best}}, open(out.replace(".json", "_questions.json"), "w"), indent=1)
json.dump(R, open(out, "w"), indent=1); print(json.dumps(R))
