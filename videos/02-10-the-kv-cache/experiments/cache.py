"""Every count in the video, and a check of the main claim on a tiny random network (nothing is trained):
with the mask, a new token leaves all earlier keys and values unchanged; without it, it doesn't.
Run: python3 experiments/cache.py   -> data/cache.json"""
import json, pathlib
import numpy as np

out = {}
n = 1000
climbs = n * (n + 1) // 2
k = 0
while (k + 1) * (k + 2) // 2 <= n: k += 1
out["race"] = dict(climbs_rereading=climbs, climbs_with_notes=n, repeated=climbs - n, words_after_1000_climbs=k, spent_on_them=k * (k + 1) // 2)


def sizes(d, layers, vocab, window):
    climb = 12 * d * d * layers + d * vocab      # attention tables 4d^2, MLP 8d^2, scoring d x vocabulary
    look = 2 * d * layers                        # compare one key, weigh one value, in all heads and blocks
    return dict(climb=climb, look=look, climb_over_look=round(climb / look), extra_at_1000=round(look * 1000 / climb, 4),
                notes_per_token=look, bytes_per_token=2 * look, full_window_bytes=2 * look * window)


out["gpt2_small"] = sizes(768, 12, 50257, 1024)
out["gpt3"] = sizes(12288, 96, 50257, 2048)
out["moonstones_per_token"] = round(out["gpt3"]["bytes_per_token"] / 1135528, 2)   # size of Gutenberg's plain-text file

# Tiny network: 3 blocks, 1 head, width 16.
rng = np.random.default_rng(0)
d, L = 16, 3
W = [[rng.normal(size=(d, d)) / 4 for _ in range(6)] for _ in range(L)]
soft = lambda s: (lambda e: e / e.sum(-1, keepdims=True))(np.exp(s - s.max(-1, keepdims=True)))


def full(x, mask):
    notes = []
    for q, k, v, o, up, down in W:
        K, V = x @ k, x @ v
        s = (x @ q) @ K.T / d ** .5
        if mask: s = np.where(np.tri(len(x)), s, -np.inf)
        x = x + soft(s) @ V @ o
        x = x + np.maximum(x @ up, 0) @ down
        notes.append((K, V))
    return x, notes


def step(x, notes):
    new = []
    for (q, k, v, o, up, down), (K, V) in zip(W, notes):
        K, V = np.vstack([K, x @ k]), np.vstack([V, x @ v])
        x = x + soft((x @ q) @ K.T / d ** .5) @ V @ o
        x = x + np.maximum(x @ up, 0) @ down
        new.append((K, V))
    return x, new


x = rng.normal(size=(14, d))
diff = lambda a, b: float(max(abs(p[:13] - r[:13]).max() for p, r in zip(a, b)))
for mask in (True, False):
    _, a = full(x[:13], mask); _, b = full(x, mask)
    out["mask" if mask else "no_mask"] = {f"notes_changed_block_{i + 1}": diff(a[i], b[i]) for i in range(L)}
_, notes = full(x[:13], True)
out["cached_vs_full_last_river"] = float(abs(step(x[13:], notes)[0] - full(x, True)[0][13:]).max())

path = pathlib.Path(__file__).parent.parent / "data" / "cache.json"
path.write_text(json.dumps(out, indent=1)); print(path.read_text())
