"""Every number the script of 2.3 says, and the invented loss curves.

    python3 mask.py       # prints the numbers and writes ../data/mask.json and ../data/curves.json

Nothing is trained and no model is loaded. Tables are set by hand or drawn at random (illustration).
"""
import json, math, pathlib
import numpy as np

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
VOCAB = 50257
bits = lambda p: -math.log2(p)


def softmax(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def hide(scores):
    """The causal mask: minus infinity wherever a row (asker) would look to its right."""
    return np.where(np.tril(np.ones(scores.shape, bool)), scores, -np.inf)


out = {"knows_nothing_bits": bits(1 / VOCAB), "full_bits": bits(0.1184), "p_at_0.1_bit": 2 ** -0.1}

# 1. The row of "into" in the five-word example of 2.2 (same tables as its toy.py)
river = np.array([[1, 0, 0, 0, 0, 1], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 1, 0], [0, 0, 1, 1, 0, 0], [0, 1, 0, 1, 0, 0]])
W_Q = np.array([[2, 1], [1, 2], [1, 1], [0, 0], [0, 0], [0, 0]])
W_K = np.array([[2, 0], [0, 2], [-1, 0], [-1, -1], [0, 0], [0, 0]])
scores = (river @ W_Q) @ (river @ W_K).T
free, masked = softmax(scores.astype(float)), softmax(hide(scores))
out["five"] = dict(words=["bottle", "into", "cup", "until", "cup"], scores=scores.tolist(),
                   free=free.tolist(), masked=masked.tolist(), into_left_if_cut_after=float(free[1, :2].sum()))

# 2. The cheat, set by hand. Places sit on a half circle; each query asks for one place further on.
text = "She poured water from the bottle into the cup until the cup was".split()
n, step = len(text), math.pi / 14
place = np.array([[math.cos(i * step), math.sin(i * step)] for i in range(n)])
turn = np.array([[math.cos(step), math.sin(step)], [-math.sin(step), math.cos(step)]])   # one place on
cheat = softmax(place @ (300 * turn) @ place.T)
nxt = [float(cheat[i, i + 1]) for i in range(n - 1)]
out["cheat"] = dict(words=text, grid=cheat.tolist(), next_word_share=nxt, bits=[bits(p) for p in nxt],
                    last_row=cheat[-1].tolist())

# 3. Does a masked river care how the text goes on? A small random network: 2 blocks of attention and MLP.
rng = np.random.default_rng(3)
d, words = 16, sorted(set(text + "The trophy didn't fit in the suitcase because it was too big small".split()))
emb, pos = {w: rng.normal(size=d) for w in words}, rng.normal(size=(20, d))
blocks = [[rng.normal(size=(d, d)) / 4 for _ in range(6)] for _ in range(2)]


def run(ws, mask=True):
    x = np.array([emb[w] + pos[i] for i, w in enumerate(ws)])
    for q, k, v, o, a, b in blocks:
        s = (x @ q) @ (x @ k).T / 20
        x = x + softmax(hide(s) if mask else s) @ (x @ v) @ o
        x = x + np.maximum(x @ a, 0) @ b
    return x


full = run(text)
out["prefix_gap"] = float(max(abs(run(text[:k])[-1] - full[k - 1]).max() for k in range(1, n + 1)))
big = "The trophy didn't fit in the suitcase because it was too big".split()
small, it = big[:-1] + ["small"], big.index("it")
diff = lambda m: abs(run(big, m) - run(small, m)).max(1)
out["trophy"] = dict(it_place=it + 1, masked=diff(True).tolist(), no_mask=diff(False).tolist())
assert out["prefix_gap"] < 1e-9 and diff(True)[:-1].max() == 0 and diff(False)[it] > 0.01

# 4. Invented loss curves, in bits per word (illustration). x is time in training, 0 to 1.
x = np.linspace(0, 1, 400); r = np.random.default_rng(7)
wobble = np.convolve(r.normal(size=420), np.ones(6) / 6, "valid")[:400]
start = out["knows_nothing_bits"]
honest = 5.6 + (10.2 - 5.6) * np.exp(-x / 0.33) + (start - 10.2) * np.exp(-x / 0.022)
drop = 1 / (1 + np.exp((x - 0.42) / 0.012))
cheating = np.maximum(0.1, honest * drop + 0.1 * (1 - drop))
size = 0.22 * np.minimum(1, x / 0.05)
honest_n, cheat_n = honest + size * wobble, cheating + (size * drop + 0.02 * (1 - drop)) * wobble
json.dump(dict(note="illustration: invented, not measured", x=x.round(4).tolist(), no_mask=cheat_n.round(3).tolist(),
               mask=honest_n.round(3).tolist()), open(DATA / "curves.json", "w"))
json.dump(out, open(DATA / "mask.json", "w"), indent=1)

print({k: round(v, 3) for k, v in out.items() if isinstance(v, float)})
print("row of 'into': scores", scores[1], "free", free[1].round(3), "masked", masked[1].round(3),
      "left if cut after softmax", round(out["five"]["into_left_if_cut_after"], 3))
print("cheat: share on next word", min(nxt), "to", max(nxt), "mean bits", np.mean(out["cheat"]["bits"]).round(4))
print("last row", cheat[-1].round(3)[-3:])
print("trophy, masked", diff(True).round(3), "\n        no mask", diff(False).round(3))
print("curves: start", honest_n[0].round(1), cheat_n[0].round(1), "end", honest_n[-20:].mean().round(2), cheat_n[-20:].mean().round(3))
