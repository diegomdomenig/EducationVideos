"""Runs GPT-2 small (released weights, nothing trained) with different ways of choosing the next token.

    OPENBLAS_NUM_THREADS=2 python choose.py <folder with the GPT-2 weights> <command>

Uses the plain NumPy model in research/toys/gpt2_numpy.py, plus a cache so that writing is fast."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
from gpt2_numpy import W, decode, encode, gelu, layer_norm, linear, softmax

DATA = HERE.parent / "data"


class Reader:
    """Reads tokens one group at a time and returns the raw scores (logits) for the next one."""

    def __init__(self): self.keys, self.values, self.n = [None] * 12, [None] * 12, 0

    def read(self, ids):
        n = len(ids); x = W["wte.weight"][ids] + W["wpe.weight"][self.n : self.n + n]
        hide = np.triu(np.full((n, self.n + n), -1e10), self.n + 1)
        for i in range(12):
            h = f"h.{i}."
            q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2) for a in np.split(linear(layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
            if self.n: k, v = np.concatenate([self.keys[i], k], 1), np.concatenate([self.values[i], v], 1)
            self.keys[i], self.values[i] = k, v
            x = x + linear((softmax(q @ k.transpose(0, 2, 1) / 8 + hide) @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
            x = x + linear(gelu(linear(layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
        self.n += n
        return layer_norm(x, "ln_f") @ W["wte.weight"].T


def choose(logits, rng, temperature=1.0, top_k=None, top_p=None):
    if temperature == 0: return int(logits.argmax())
    p = softmax(logits.astype(float) / temperature); order = np.argsort(-p); q = p[order]
    keep = len(q)
    if top_k: keep = min(keep, top_k)
    if top_p: keep = min(keep, int(np.searchsorted(q.cumsum(), top_p)) + 1)
    q = q[:keep] / q[:keep].sum()
    return int(order[rng.choice(keep, p=q)])


def write(prompt, length, seed=0, **how):
    """Returns the text and, for each written token, the model's own probability for it (temperature 1)."""
    ids, reader, rng, chance = encode(prompt), Reader(), np.random.default_rng(seed), []
    logits = reader.read(ids)[-1]; start = len(ids)
    for _ in range(length):
        t = choose(logits, rng, **how); chance.append(float(softmax(logits)[t])); ids.append(t)
        if t == 50256: break
        logits = reader.read([t])[-1]
    return ids[start:], chance


def surprise(text):
    """Bits for every token of a given text, the first one excluded."""
    ids = encode(text); p = softmax(Reader().read(ids))
    return [decode([i]) for i in ids[1:]], [float(-np.log2(p[j, i])) for j, i in enumerate(ids[1:])]


def spread(prompt, n=12):
    p = softmax(Reader().read(encode(prompt))[-1].astype(float)); order = np.argsort(-p); c = p[order].cumsum()
    return {"prompt": prompt, "top": [[decode([i]), round(float(p[i]), 4)] for i in order[:n]],
            "outside_top_10": round(float(1 - c[9]), 3), "outside_top_40": round(float(1 - c[39]), 3),
            "needed_for_90%": int(np.searchsorted(c, .9)) + 1, "needed_for_95%": int(np.searchsorted(c, .95)) + 1}


