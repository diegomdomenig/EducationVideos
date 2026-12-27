"""Numbers for 6.7: Good-Turing on an urn and on The Moonstone, and when guessing pays. No network is trained.

    python experiments/seen_once.py [moonstone.txt]      # the book: plain text of Project Gutenberg eBook 155

Writes data/seen_once.json. Runs in a few seconds. Without the book, its part is skipped and the saved result kept.
"""
import json, pathlib, sys
from collections import Counter
from fractions import Fraction
import numpy as np

HERE = pathlib.Path(__file__).resolve().parents[1]; OUT = HERE / "data/seen_once.json"
out = json.loads(OUT.read_text()) if OUT.exists() else {}

# --- the urn: 100 balls. Six colours with 12 balls each, 28 colours with a single ball. 40 draws, each ball goes back.
URN = np.array([c for c in range(6) for _ in range(12)] + list(range(6, 34))); N, RUNS = 40, 20000


def draw(rng):
    d = URN[rng.integers(0, 100, N)]; n = np.bincount(d, minlength=34)
    return d, int((n == 1).sum()), int((n[URN] == 0).sum())          # draws, colours seen once, balls of an unseen colour


rng = np.random.default_rng(1953); once, new = np.array([draw(rng)[1:] for _ in range(RUNS)]).T
est, true = 100 * once / N, new.astype(float); q = lambda x: [round(float(v), 1) for v in np.percentile(x, [5, 50, 95])]
goal = (round(float(np.median(once))), round(float(np.median(new))))                       # the typical run: both numbers at their medians
seed = next(s for s in range(1000) if draw(np.random.default_rng(s))[1:] == goal)
d, o, u = draw(np.random.default_rng(seed)); n = np.bincount(d, minlength=34)
out["urn"] = dict(runs=RUNS, estimate_percent_5_50_95=q(est), truth_percent_5_50_95=q(true), mean_estimate=round(est.mean(), 2), mean_truth=round(true.mean(), 2),
                  error_points_5_50_95=q(est - true), within_10_points=round(float((abs(est - true) <= 10).mean()), 3),
                  shown=dict(seed=seed, draws=d.tolist(), seen_once=o, colours_seen=int((n > 0).sum()), unseen_balls=u, estimate_percent=100 * o / N,
                             counts={str(k): int(v) for k, v in enumerate(n) if v}))

# --- the book. Words as in 1.1: capitals, no apostrophes.
if len(sys.argv) > 1:
    import importlib.util
    spec = importlib.util.spec_from_file_location("count_letters", HERE.parent / "01-01-guess-the-next-letter/experiments/count_letters.py")
    m = importlib.util.module_from_spec(spec); sys.dont_write_bytecode = True; spec.loader.exec_module(m)
    w = m.load(sys.argv[1]).split(); h = len(w) // 2

    def split(a, b):
        c = Counter(a); s = sum(v == 1 for v in c.values())
        return dict(words=len(a), different=len(c), seen_once=s, estimate_percent=round(100 * s / len(a), 3), new_words=sum(x not in c for x in b),
                    truth_percent=round(100 * sum(x not in c for x in b) / len(b), 3), checked_on=len(b), truth_next_5000=round(100 * sum(x not in c for x in b[:5000]) / 5000, 3))
    r = np.random.default_rng(1868); book = {"first half, then second": split(w[:h], w[h:]), "at other points": {}}
    for f in (.1, .2, .3, .4, .6, .7, .8, .9): k = int(f * len(w)); book["at other points"][str(f)] = split(w[:k], w[k:])
    a = np.array(w); shuffled = [split(list(p[:h]), list(p[h:])) for p in (a[r.permutation(len(a))] for _ in range(10))]
    book["words shuffled, 10 times"] = {k: [round(float(f([s[k] for s in shuffled])), 3) for f in (min, max)] for k in ("estimate_percent", "truth_percent")}
    out["moonstone"] = book

# --- the exam. +1 for a right answer, 0 for "I don't know", minus k for a wrong one. Answering is worth p - k(1 - p), so it pays above p = k / (1 + k).
worth = lambda p, k: p - k * (1 - p); F = Fraction
out["exam"] = {f"minus {k}": dict(answer_above=str(F(k, 1 + k)), sixty_percent_sure=float(worth(F(3, 5), k)), birthday_guess=round(float(worth(F(1, 365), k)), 4)) for k in (0, 1, 2, 3, 9)}
out["exam"]["two models, points per 100 questions"] = {n: {f"minus {k}": r - k * x for k in (0, 1, 3)} for n, r, x in (("o4-mini", 24, 75), ("gpt-5-thinking-mini", 22, 26))}
OUT.write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
