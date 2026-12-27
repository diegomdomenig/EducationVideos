"""The accept-or-redraw rule on two small sets of bars, by hand, by dice, and for whole drafts of four words.
Bars and texts are invented (illustration). Run: python3 experiments/leftover.py   -> data/leftover.json"""
import itertools, json, pathlib, random
from fractions import Fraction as F
import numpy as np

rng = np.random.default_rng(104)
WORDS = ["full", "empty", "gone"]
BIG, SMALL = [40, 40, 20], [80, 10, 10]            # in 100 evenings


def rule(p, q):                                   # exact: kept, left over, result with the leftovers, result with the naive redraw
    kept = [min(a, b) for a, b in zip(p, q)]; gap = [a - k for a, k in zip(p, kept)]; thrown = sum(q) - sum(kept)
    right = [k + F(thrown * g, sum(gap)) if thrown else k for k, g in zip(kept, gap)]
    return kept, gap, thrown, right, [k + F(thrown * a, sum(p)) for k, a in zip(kept, p)]


kept, gap, thrown, right, naive = rule(BIG, SMALL)
assert right == BIG
for _ in range(2000):                             # any two sets of bars, also with zeros
    p, q = [[int(x) for x in rng.multinomial(100, rng.dirichlet(np.full(4, .4)))] for _ in range(2)]
    assert rule(p, q)[3] == p

n = 1_000_000                                     # the same with dice
p, q = np.array(BIG) / 100, np.array(SMALL) / 100
guess = rng.choice(3, n, p=q); keep = rng.random(n) < p[guess] / q[guess]
dice = np.where(keep, guess, rng.choice(3, n, p=np.array(gap) / sum(gap)))

# Whole drafts: two invented models over three words, whose bars depend on the word before. Every text of five words
# has an exact chance under the big one. Write with drafts of four, count the texts, and compare (chi-square, in standard
# deviations from its expected value: about 0, give or take 1, if the texts are the big model's own).
pick = lambda c, r: 0 if r < c[0] else 1 if r < c[1] else 2


def misfit(seed, naive=False, runs=60_000, length=5, guesses=4):
    g, r = np.random.default_rng(seed), random.Random(seed).random
    B, S = g.dirichlet(np.ones(3) * 1.5, 3), g.dirichlet(np.ones(3) * 1.5, 3)
    left = np.maximum(B - S, 0); left = B if naive else left / left.sum(1, keepdims=True)
    b, s, Bc, Sc, Lc = B.tolist(), S.tolist(), *(m.cumsum(1).tolist() for m in (B, S, left)); seen = {}
    for _ in range(runs):
        text = [0]
        while len(text) <= length:
            draft = [text[-1]]
            for _ in range(guesses): draft.append(pick(Sc[draft[-1]], r()))
            for x, y in zip(draft, draft[1:]):
                if r() >= b[x][y] / s[x][y]: text.append(pick(Lc[x], r())); break
                text.append(y)
            else: text.append(pick(Bc[draft[-1]], r()))
        t = tuple(text[1:length + 1]); seen[t] = seen.get(t, 0) + 1
    chi, free, rare = 0, -1, [0, 0]
    for t in itertools.product(range(3), repeat=length):
        e, o = runs * float(np.prod([B[x, y] for x, y in zip((0,) + t, t)])), seen.get(t, 0)
        if e < 10: rare = [rare[0] + o, rare[1] + e]
        else: chi, free = chi + (o - e) ** 2 / e, free + 1
    if rare[1] > 5: chi, free = chi + (rare[0] - rare[1]) ** 2 / rare[1], free + 1
    return round(float((chi - free) / (2 * free) ** .5), 1)


drafts = dict(leftovers=[misfit(i) for i in range(1, 17)], naive_redraw=[misfit(i, True) for i in range(1, 5)])

a, k = F(8, 10), 4                                # words per trip if each guess holds with chance a, independently
steps = [a ** i for i in range(k + 1)]
held = rng.random((n, k)) < .8
out = dict(words=WORDS, big=BIG, small=SMALL, kept=kept, thrown=thrown, gap=gap, result=[int(x) for x in right], naive=[float(x) for x in naive],
           dice=dict(draws=n, result=[round(100 * float((dice == i).mean()), 2) for i in range(3)], kept=round(100 * float(keep.mean()), 2)),
           drafts=drafts,
           per_trip=dict(terms=[float(s) for s in steps], sum=float(sum(steps)), dice=round(float(1 + np.cumprod(held, 1).sum(1).mean()), 3),
                         all_five=float(a ** 4), only_one=float(1 - a), limit=float(1 / (1 - a)), sums_per_word=float((k + 1) / sum(steps)),
                         by_guesses={g: round(float(sum(a ** i for i in range(g + 1))), 2) for g in (1, 2, 4, 8, 16)},
                         four_guesses_at={str(x): round(sum(x ** i for i in range(5)), 2) for x in (.5, .6, .7, .8, .9)}))
FETCH, CHOP, NOTE = 16e9 / 3.35e12 * 1e3, 2 * 8e9 / 989e12 * 1e3, 131072 * 1000 / 3.35e12 * 1e3    # ms, from 10.1's door.py


def trip(people, words): return max(FETCH, people * words * CHOP) + people * NOTE


out["door"] = dict(alone={w: round(trip(1, w), 3) for w in (1, 5)}, five_words_chop_ms=round(5 * CHOP, 3), chef_busy_five=round(5 * CHOP / FETCH, 4),
                   people={p: dict(chop_one=round(p * CHOP, 2), chop_five=round(5 * p * CHOP, 2), trip_one=round(trip(p, 1), 2), trip_five=round(trip(p, 5), 2),
                                   gain=round(3.3616 * trip(p, 1) / trip(p, 5), 2)) for p in (1, 59, 100, 295, 1000)})
pathlib.Path(__file__).resolve().parents[1].joinpath("data/leftover.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
