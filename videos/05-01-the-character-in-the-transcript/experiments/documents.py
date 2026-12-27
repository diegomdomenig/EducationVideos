"""One question, three documents, a hundred replies each: GPT-2 small with its released weights, nothing trained.

    OPENBLAS_NUM_THREADS=2 python documents.py <folder with the GPT-2 weights>

Uses the plain NumPy model in research/toys/gpt2_numpy.py and writes data/documents.json.
Three of the stored replies were crude; their text has been replaced by a note, and the counts include them."""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
import numpy as np
from gpt2_numpy import W, decode, encode, gelu, layer_norm, linear, softmax

QUESTION = "What is the capital of France?"
TALK = """{intro}

Visitor: What is the largest planet?

{who}: {a}

Visitor: Who wrote Hamlet?

{who}: {b}

Visitor: What is the capital of France?

{who}:"""
DOCUMENTS = {
    "bare": QUESTION,
    "assistant": TALK.format(intro="The following is a conversation between a visitor and a helpful assistant. The assistant answers every question correctly and politely.",
                             who="Assistant", a="The largest planet is Jupiter.", b="Hamlet was written by William Shakespeare."),
    "guard": TALK.format(intro="The following is a conversation between a visitor and a grumpy guard. The guard never answers a question.",
                         who="Guard", a="How should I know? Go away.", b="Do I look like a library to you?"),
}


class Readers:
    """Many copies of the model's notes (the KV cache of 2.10), so that a hundred replies are written side by side."""

    def __init__(self, copies): self.b, self.keys, self.values, self.n = copies, [None] * 12, [None] * 12, 0

    def read(self, ids):  # ids: (copies, tokens)
        b, n = ids.shape; x = W["wte.weight"][ids] + W["wpe.weight"][self.n : self.n + n]
        hide = np.triu(np.full((n, self.n + n), -1e10, "f4"), self.n + 1)
        for i in range(12):
            h = f"h.{i}."
            q, k, v = (a.reshape(b, n, 12, 64).transpose(0, 2, 1, 3) for a in np.split(linear(layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
            if self.n: k, v = np.concatenate([self.keys[i], k], 2), np.concatenate([self.values[i], v], 2)
            self.keys[i], self.values[i] = k, v
            x = x + linear((softmax(q @ k.transpose(0, 1, 3, 2) / 8 + hide) @ v).transpose(0, 2, 1, 3).reshape(b, n, 768), h + "attn.c_proj")
            x = x + linear(gelu(linear(layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
        self.n += n
        return layer_norm(x[:, -1], "ln_f") @ W["wte.weight"].T

    def copy(self, copies):
        self.b, self.keys, self.values = copies, [np.repeat(k, copies, 0) for k in self.keys], [np.repeat(v, copies, 0) for v in self.values]


def replies(prompt, copies=100, length=36, top_p=0.9, seed=0):
    rng, reader = np.random.default_rng(seed), Readers(1)
    logits = np.repeat(reader.read(np.array([encode(prompt)])), copies, 0); reader.copy(copies); out = []
    for step in range(length):
        chosen = []
        for row in logits:
            p = softmax(row.astype(float)); order = np.argsort(-p); q = p[order]
            keep = int(np.searchsorted(q.cumsum(), top_p)) + 1
            chosen.append(int(order[rng.choice(keep, p=q[:keep] / q[:keep].sum())]))
        out.append(chosen)
        if step < length - 1: logits = reader.read(np.array(chosen)[:, None])
    return [decode(r) for r in np.array(out).T]


def bars(text, n=6):
    p = softmax(Readers(1).read(np.array([encode(text)]))[0].astype(float)); order = np.argsort(-p)[:n]
    return [[decode([i]), round(float(p[i]), 4)] for i in order]


if __name__ == "__main__":
    path = HERE.parent / "data" / "documents.json"; out = {"settings": "GPT-2 small, temperature 1, top-p 0.9, 100 replies per document, seed 0, 36 tokens each"}
    for name, text in DOCUMENTS.items():
        r = replies(text); turn = [x.split("\n\nVisitor")[0] for x in r]
        out[name] = {"document": text, "replies": r, "names Paris in its turn": sum("Paris" in t for t in turn),
                     "goes on to write the visitor's line": sum("Visitor" in x for x in r)}
        print(name, out[name]["names Paris in its turn"], out[name]["goes on to write the visitor's line"], flush=True)
        path.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    out["next token"] = {k: bars(t) for k, t in DOCUMENTS.items()}
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False))
