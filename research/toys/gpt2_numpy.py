"""GPT-2 small in plain NumPy: reproduces the demo numbers quoted in the curriculum.

    pip install numpy regex
    python gpt2_numpy.py            # downloads the weights (about 550 MB) to ./gpt2_weights

Covers: 2.2 (bottle/cup), 2.6 (MLPs switched off), 2.14 (repeated random tokens),
4.6 (rounding the weights) and the parameter count in 2.9.
"""
import collections, json, os, pickle, sys, urllib.request
import numpy as np
import regex

BASE = "https://s3.amazonaws.com/models.huggingface.co/bert/gpt2-"
DIR = sys.argv[1] if len(sys.argv) > 1 else "gpt2_weights"


def fetch(name):
    path = os.path.join(DIR, name)
    if not os.path.exists(path):
        os.makedirs(DIR, exist_ok=True)
        print("downloading", name)
        urllib.request.urlretrieve(BASE + name, path + ".part")
        os.rename(path + ".part", path)
    return path


# --- Weights: read the old PyTorch format without PyTorch -------------------
class TensorUnpickler(pickle.Unpickler):
    """Only allows the few names a plain dictionary of tensors needs."""

    def find_class(self, module, name):
        if (module, name) == ("collections", "OrderedDict"):
            return collections.OrderedDict
        if module == "torch._utils" and name.startswith("_rebuild_tensor"):
            return lambda storage, offset, size, *rest: (storage, offset, size)
        if module == "torch" and name.endswith("Storage"):
            return name
        raise ValueError(f"unexpected object in weights file: {module}.{name}")

    def persistent_load(self, pid):
        return (pid[2], pid[1])  # storage key, storage type


def load_weights():
    with open(fetch("pytorch_model.bin"), "rb") as f:
        for _ in range(3):  # magic number, version, system info
            TensorUnpickler(f).load()
        index = TensorUnpickler(f).load()
        keys = TensorUnpickler(f).load()
        types = {storage[0]: storage[1] for storage, _, _ in index.values()}
        data = {}
        for key in keys:
            n = int(np.frombuffer(f.read(8), "<i8")[0])
            dtype = {"FloatStorage": "<f4", "ByteStorage": "u1"}[types[key]]
            data[key] = np.frombuffer(f.read(n * np.dtype(dtype).itemsize), dtype)
    return {
        name: data[s[0]][off : off + int(np.prod(size))].reshape(size)
        for name, (s, off, size) in index.items()
        if not name.endswith(".attn.bias")  # the causal mask, stored as a buffer
    }


# --- Tokeniser (byte-pair encoding, see 2.11) -------------------------------
def byte_alphabet():
    keep = [*range(33, 127), *range(161, 173), *range(174, 256)]
    chars, extra = {b: chr(b) for b in keep}, 0
    for b in range(256):
        if b not in chars:
            chars[b] = chr(256 + extra)
            extra += 1
    return chars


W = load_weights()
VOCAB = json.load(open(fetch("vocab.json"), encoding="utf8"))
NAMES = {i: t for t, i in VOCAB.items()}
MERGES = {tuple(line.split()): rank for rank, line in
          enumerate(open(fetch("merges.txt"), encoding="utf8").read().split("\n")[1:]) if line}
B2U = byte_alphabet()
U2B = {u: b for b, u in B2U.items()}
WORDS = regex.compile(r"'s|'t|'re|'ve|'m|'ll|'d| ?\p{L}+| ?\p{N}+| ?[^\s\p{L}\p{N}]+|\s+(?!\S)|\s+")


def encode(text):
    out = []
    for word in WORDS.findall(text):
        parts = [B2U[b] for b in word.encode()]
        while len(parts) > 1:
            pair = min(zip(parts, parts[1:]), key=lambda p: MERGES.get(p, 1e9))
            if pair not in MERGES:
                break
            merged, i = [], 0
            while i < len(parts):
                if tuple(parts[i : i + 2]) == pair:
                    merged.append(parts[i] + parts[i + 1])
                    i += 2
                else:
                    merged.append(parts[i])
                    i += 1
            parts = merged
        out += [VOCAB[p] for p in parts]
    return out


def decode(ids):
    return bytes(U2B[c] for i in ids for c in NAMES[int(i)]).decode("utf8", "replace")


# --- The model --------------------------------------------------------------
def softmax(z):
    e = np.exp(z - z.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def layer_norm(x, name):
    x = (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + 1e-5)
    return x * W[name + ".weight"] + W[name + ".bias"]


def linear(x, name):
    return x @ W[name + ".weight"] + W[name + ".bias"]


def gelu(x):
    return 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))


def gpt2(ids, use_mlps=True):
    """Next-token probabilities at every position, shape (len(ids), 50257)."""
    n = len(ids)
    x = W["wte.weight"][ids] + W["wpe.weight"][:n]
    mask = np.triu(np.full((n, n), -1e10), 1)
    for layer in range(12):
        h = f"h.{layer}."
        q, k, v = (a.reshape(n, 12, 64).transpose(1, 0, 2)
                   for a in np.split(linear(layer_norm(x, h + "ln_1"), h + "attn.c_attn"), 3, -1))
        attention = softmax(q @ k.transpose(0, 2, 1) / np.sqrt(64) + mask)
        x = x + linear((attention @ v).transpose(1, 0, 2).reshape(n, 768), h + "attn.c_proj")
        if use_mlps:
            x = x + linear(gelu(linear(layer_norm(x, h + "ln_2"), h + "mlp.c_fc")), h + "mlp.c_proj")
    return softmax(layer_norm(x, "ln_f") @ W["wte.weight"].T)


def losses(ids):
    return -np.log(gpt2(ids)[np.arange(len(ids) - 1), ids[1:]])


# --- The demos --------------------------------------------------------------
EMPTY, FULL = encode(" empty")[0], encode(" full")[0]


def empty_vs_full(text):
    p = gpt2(encode(text))[-1]
    return p[EMPTY], p[FULL]


def demo_bottle_and_cup():
    for noun in ("bottle", "cup"):
        e, f = empty_vs_full(f"She poured water from the bottle into the cup until the {noun} was")
        print(f"2.2  until the {noun} was ...   empty {e:.1%}   full {f:.1%}")
    right = total = 0
    for who in ("She", "He", "I", "Tom"):
        for a, b in (("bottle", "cup"), ("jug", "glass"), ("bucket", "bowl"), ("pot", "cup"), ("bottle", "glass")):
            for liquid in ("water", "milk", "coffee"):
                lean = [np.log(np.divide(*empty_vs_full(
                    f"{who} poured {liquid} from the {a} into the {b} until the {noun} was"))) for noun in (a, b)]
                right, total = right + (lean[0] > lean[1]), total + 1
    print(f"2.2  shifts the right way in {right} of {total} variations")


def demo_no_mlps():
    for use in (True, False):
        ids = encode("The capital of France is")
        for _ in range(10):
            ids.append(int(gpt2(ids, use)[-1].argmax()))
        print(f"2.6  MLPs {'on ' if use else 'off'}: {decode(ids)}")


def demo_repeated_nonsense():
    nonsense = list(np.random.default_rng(0).integers(1000, 40000, 50))
    loss = losses([VOCAB["<|endoftext|>"]] + nonsense * 2)
    print(f"2.14 loss on first copy {loss[:50].mean():.1f}, on second copy {loss[51:].mean():.2f}")


def rounded(w, bits, group):
    """Round to 2**bits levels, with one ruler for the matrix or one per group of weights."""
    if group is None:
        step = np.abs(w).max() / (2 ** (bits - 1) - 1)
        return np.round(w / step) * step
    flat = w.reshape(-1, group)
    low = flat.min(1, keepdims=True)
    step = (flat.max(1, keepdims=True) - low) / (2**bits - 1)
    return (np.round((flat - low) / step) * step + low).reshape(w.shape)


def demo_rounding():
    text = ("The city sits where two rivers meet, and for most of its history that was the reason it existed. "
            "Boats carried grain down from the hills and salt back up again. When the railway came, the boats "
            "stopped, and people expected the city to shrink. It did not. The warehouses along the water became "
            "workshops, then flats, then offices, and each generation complained that the last one had been "
            "better. What stayed the same was the market, held every Saturday on the same square, in the rain "
            "as often as not. Ask anyone there what makes the place special and they will point at the bridge.")
    ids, original = encode(text), dict(W)
    print(f"4.6  full precision: loss {losses(ids).mean():.2f}")
    for bits, group in ((8, None), (6, None), (4, None), (4, 32)):
        for name, w in original.items():
            if name.endswith("weight") and w.ndim == 2 and name != "wpe.weight":
                W[name] = rounded(w, bits, group if group and w.size % group == 0 else None).astype("f4")
        print(f"4.6  {2**bits:3d} values, {'one ruler per matrix' if group is None else f'one per {group} weights'}:"
              f" loss {losses(ids).mean():.2f}")
    W.update(original)


if __name__ == "__main__":
    print(f"2.9  parameters: {sum(w.size for w in W.values()):,}")
    demo_no_mlps()
    demo_repeated_nonsense()
    demo_rounding()
    demo_bottle_and_cup()
