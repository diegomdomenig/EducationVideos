"""Does king - man + woman give queen? With and without the rule that bars the three question words.

    python3 -I analogy.py <vectors.gz> <name> <questions folder> <out.json>

<vectors.gz>: one word per line, then its numbers, with a "count size" line first.
  - word_projections-80 / -640 .txt.gz, from the authors' RNNLM page (www.fit.vut.cz/person/imikolov/public/rnnlm/).
    They state no licence, so we only publish what we compute from them.
  - glove-wiki-gigaword-50.gz, from the gensim-data releases (public domain, PDDL).
<questions folder>: msr_q.txt and msr_a.txt (the 8,000 grammar questions of Mikolov, Yih & Zweig 2013),
  qw.txt (questions-words.txt from github.com/tmikolov/word2vec).
Nothing is trained here."""
import gzip, json, pathlib, sys
import numpy as np

path, name, qdir, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]), sys.argv[4]
W, V = [], []
with gzip.open(path, "rt", encoding="latin1") as f:
    n, d = map(int, f.readline().split())
    V = np.zeros((n, d), dtype=np.float32)
    for line in f:
        w, rest = line.split(" ", 1)
        x = np.fromstring(rest, sep=" ", dtype=np.float32)
        if len(x) == d and len(W) < n: V[len(W)] = x; W.append(w)
V = V[: len(W)]
V /= np.linalg.norm(V, axis=1, keepdims=True) + 1e-9
I = {}
for i, w in enumerate(W): I.setdefault(w, i)
upper = "KING" in I and "king" not in I
key = (lambda s: s.upper()) if upper else (lambda s: s.lower())
R = {"vectors": name, "words": len(W), "size": d}


def look(y, want=None, k=8):
    s = V @ (y / np.linalg.norm(y)); o = np.argsort(-s)[:k]
    r = {"top": [[W[j].lower(), round(float(s[j]), 3)] for j in o]}
    if want: r["rank of " + want] = int((s > s[I[key(want)]]).sum()) + 1; r["score of " + want] = round(float(s[I[key(want)]]), 3)
    return r


v = lambda w: V[I[key(w)]]
R["neighbours of king"] = look(v("king"), "queen")
R["king - man + woman"] = look(v("king") - v("man") + v("woman"), "queen")
R["cosines"] = {f"{a}/{b}": round(float(v(a) @ v(b)), 3) for a, b in [("king", "queen"), ("man", "woman"), ("king", "man"), ("king", "woman")]}
R["arrow agreement: (woman-man) with (queen-king)"] = round(float((lambda p, q: p @ q / np.linalg.norm(p) / np.linalg.norm(q))(v("woman") - v("man"), v("queen") - v("king"))), 3)
R["lengths"] = {"woman-man": round(float(np.linalg.norm(v("woman") - v("man"))), 3), "queen-king": round(float(np.linalg.norm(v("queen") - v("king"))), 3)}


def score(Q):
    """a is to b as c is to d. Returns shares: right with the rule, right without it, what comes back without it, nearest to c alone."""
    Q = [q for q in Q if all(key(w) in I for w in q)]
    if not Q: return None
    A, B, C, T = (np.array([I[key(q[i])] for q in Q]) for i in range(4)); c = dict(rule=0, no_rule=0, gives_c=0, gives_b=0, gives_a=0, only_c=0)
    for s in range(0, len(Q), 128):
        a, b, g, t = A[s:s+128], B[s:s+128], C[s:s+128], T[s:s+128]; r = np.arange(len(a))
        S = (V[b] - V[a] + V[g]) @ V.T; m = S.argmax(1)
        c["no_rule"] += int((m == t).sum()); c["gives_c"] += int((m == g).sum()); c["gives_b"] += int((m == b).sum()); c["gives_a"] += int((m == a).sum())
        for x in (a, b, g): S[r, x] = -9
        c["rule"] += int((S.argmax(1) == t).sum())
        S = V[g] @ V.T
        for x in (a, b, g): S[r, x] = -9
        c["only_c"] += int((S.argmax(1) == t).sum())
    return {"questions": len(Q), "counts": c, "percent": {k: round(100 * x / len(Q), 1) for k, x in c.items()}}


q = [l.split() for l in open(qdir / "msr_q.txt")]; a = [l.split() for l in open(qdir / "msr_a.txt")]
G = {"all": [], "adjectives": [], "nouns": [], "verbs": []}
for x, (kind, ans) in zip(q, a): G["all"].append(x + [ans]); G[{"J": "adjectives", "N": "nouns", "V": "verbs"}[kind[0]]].append(x + [ans])
R["the paper's grammar questions"] = {k: score(x) for k, x in G.items()}
S, cur = {}, None
for l in open(qdir / "qw.txt"):
    if l.startswith(":"): cur = l.split()[1]; S[cur] = []
    else: S[cur].append(l.split())
R["man-woman questions (questions-words.txt, family)"] = score(S["family"])
fam = sorted({(x[0], x[1]) for x in S["family"]} | {(x[2], x[3]) for x in S["family"]})
R["man is to woman as ... (one by one)"] = {}
for m, f in fam:
    if m == "man" or any(key(w) not in I for w in (m, f)): continue
    y = v("woman") - v("man") + v(m); t = [w for w, _ in look(y, k=6)["top"]]
    R["man is to woman as ... (one by one)"][m] = {"expected": f, "without the rule": t[0], "with the rule": next(w for w in t if w not in ("man", "woman", m))}
pathlib.Path(out).write_text(json.dumps(R, indent=1))
print(json.dumps(R, indent=1))
