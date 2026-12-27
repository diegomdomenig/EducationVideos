"""Checks every small calculation in 2.8. Plain NumPy, no training, runs in a second:   python3 experiments/check.py

The toy: "Poor" looks for a noun. Its query and the keys of "dog" and "man" are arrows of length 2, the other keys are
zero, and the values are dog (1, 0) and man (0, 1). Angles run clockwise from twelve o'clock, as on a clock face.
"""
import numpy as np

HOUR = 30
arrow = lambda deg, length=2.0: length * np.array([np.sin(np.radians(deg)), np.cos(np.radians(deg))])
softmax = lambda z: np.exp(z) / np.exp(z).sum()
A, B = "dog bites man . Poor".split(), "man bites dog . Poor".split()
VALUE = {"dog": (1, 0), "man": (0, 1)}
QUERY = -2 * HOUR  # the question starts at ten o'clock, the two nouns at twelve


def poor(words, hour=0, shift=0):
    """Scores, shares and result for the last word. hour: how far the hand turns per place (0 = no clock)."""
    q = arrow(QUERY + hour * (len(words) + shift))
    keys = [arrow(hour * (i + 1 + shift)) if w in VALUE else np.zeros(2) for i, w in enumerate(words)]
    s = np.array([q @ k for k in keys]); p = softmax(s)
    return s, p, p @ np.array([VALUE.get(w, (0, 0)) for w in words], float)


print("== attention without places, with one clock, and with the text moved on by 7 places")
for label, kw in (("no places", {}), ("clock, 12 places per turn", {"hour": HOUR}), ("the same, 7 places later", {"hour": HOUR, "shift": 7})):
    for words in (A, B):
        s, p, out = poor(words, **kw); print(f"{label:27}{' '.join(words):24} scores {np.round(s, 2) + 0}  shares {np.round(100 * p, 1)}  (dog, man) = {np.round(out, 3)}")

print("\n== shuffling any attention layer without mask or places: random tables, 5 words, every order")
import itertools
rng = np.random.default_rng(0); X = rng.normal(size=(5, 12)); Q, K, V = (rng.normal(size=(12, 6)) for _ in range(3))
att = lambda X: np.array([softmax((x @ Q) @ (X @ K).T / 6**0.5) @ (X @ V) for x in X])
print("largest difference over all 120 orders:", max(np.abs(att(X[list(o)]) - att(X)[list(o)]).max() for o in itertools.permutations(range(5))))

print("\n== counting: one cell of 768 holds the place, the others have size one")
x = np.ones(768) * np.where(np.arange(768) % 2, 1, -1); x[0] = 1000
print("layer norm turns the rest down by a factor of", round(x.std(), 1))

print("\n== binary digits: how many cells change")
bits = lambda n: np.array([int(c) for c in f"{n:010b}"])
for a, b in ((6, 7), (7, 8), (0, 8), (511, 512)): print(a, b, f"{a:04b}", f"{b:04b}", (bits(a) != bits(b)).sum())

print("\n== two o'clock and ten o'clock: across, up"); print(np.round(arrow(60, 1), 3), np.round(arrow(-60, 1), 3))

print("\n== adding a hand of length 1 instead of turning: the same two words, two places apart")
for m in range(0, 12):
    q, k = arrow(QUERY), arrow(0); pq, pk = arrow(HOUR * (5 + m), 1), arrow(HOUR * (3 + m), 1)
    print(f"moved by {m:2}: word·word {q @ k:.1f}  mixed {q @ pk + pq @ k:5.2f}  place·place {pq @ pk:.1f}  total {(q + pq) @ (k + pk):5.2f}   turned instead: {arrow(QUERY + HOUR * (5 + m)) @ arrow(HOUR * (3 + m)):.1f}")

print("\n== one clock is not enough: score of a noun that stands so many places back")
for d in (2, 3, 14, 26): print(d, "fast (12 per turn)", round(4 * np.cos(np.radians(30 * (d - 2))), 2), " slow (144 per turn)", round(4 * np.cos(np.radians(2.5 * (d - 2))), 2))

print("\n== a head with 64 numbers, 32 clocks, base 10,000")
th = 10000.0 ** (-2 * np.arange(32) / 64); print("words per turn, fastest and slowest:", 2 * np.pi / th[0], 2 * np.pi / th[-1])
f = lambda e, scale=1: np.cos(np.outer(np.atleast_1d(e), th) / scale).mean(1)
for e in (0, 1, 2, 3, 5, 10, 30, 100, 1000, 10000): print(f"off by {e:5}: agreement {f(e)[0]:.3f}")
print("2017 paper, 512 numbers, slowest:", 2 * np.pi * 10000 ** (510 / 512))

print("\n== no places at all, but a mask: every word averages 'has there been a dog?' over the words up to itself")
for words in (A, B):
    dog = np.array([w == "dog" for w in words], float); one = np.cumsum(dog) / np.arange(1, 6)
    print(" ".join(words), " block 1:", dict(zip(words, np.round(one, 3))))

print("\n== perplexity to bricks (bits)")
for n, a, b in (("GPT style, none vs table", 13.10, 13.05), ("told the distances", 13.10, 12.51), ("fill in the blank, none vs table", 147.18, 4.06)): print(n, np.log2(a).round(3), np.log2(b).round(3), np.log2(a / b).round(4))
