"""Letter-counting language models of one novel, Wilkie Collins's The Moonstone (1868).

    python experiments/count_letters.py moonstone.txt     # plain text of Project Gutenberg eBook 155

Everything the video calls "ours" comes from here. No network is trained: the models only count which
letter followed each short string. Alphabet: A to Z and the space, as in Shannon (1951). About 20 seconds.
Writes data/letters.json and data/samples.txt.
"""
import gzip, json, lzma, re, sys, unicodedata
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "data"
SEED, SENTENCE, KMAX = 1951, "THE BUTLER DID IT", 10
A = " ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def load(path):
    t = Path(path).read_text(encoding="utf-8-sig")
    t = t.split("*** START OF THE PROJECT GUTENBERG EBOOK")[1].split("***", 1)[1].split("*** END OF THE PROJECT")[0]
    t = t[[m.start() for m in re.finditer(r"PROLOGUE", t)][1]:]                  # skip title page and contents
    t = unicodedata.normalize("NFKD", t.replace("æ", "ae").replace("œ", "oe"))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[’'‘]", "", t).upper()                                          # DON'T -> DONT
    return re.sub(r"[^A-Z]+", " ", t).strip() + " "


enc = lambda s: np.array([A.index(c) for c in s], dtype=np.int64)
dec = lambda x: "".join(A[i] for i in x)


def codes(x, k):
    """For each position i >= k, the k letters before it as one base-27 number."""
    c = np.zeros(len(x) - k, dtype=np.int64)
    for j in range(k): c = c * 27 + x[j:len(x) - k + j]
    return c


class Counts:
    """tables[k] = (contexts seen, how often, how many different followers; context+letter pairs seen, how often)"""
    def __init__(self, x):
        self.tables = []
        for k in range(KMAX + 1):
            c = codes(x, k); pair, m = np.unique(c * 27 + x[k:], return_counts=True)
            ctx, first = np.unique(pair // 27, return_index=True)
            self.tables.append((ctx, np.add.reduceat(m, first), np.diff(np.append(first, len(pair))), pair, m))

    @staticmethod
    def find(keys, values, q):
        i = np.minimum(np.searchsorted(keys, q), len(keys) - 1); return np.where(keys[i] == q, values[i], 0)

    def look(self, k, ctx, nxt):
        c, n, d, pair, m = self.tables[k]
        return self.find(pair, m, ctx * 27 + nxt), self.find(c, n, ctx), self.find(c, d, ctx)

    def followers(self, s):
        """Raw counts of the letter after the string s."""
        c = 0
        for ch in s: c = c * 27 + A.index(ch)
        return self.look(len(s), np.full(27, c), np.arange(27))[0]

    def blended(self, x, k, start):
        """p(x[i] | up to k letters before it) for i >= start. Falls back on shorter memories (Witten-Bell)."""
        p = np.full(len(x) - start, 1 / 27)
        for j in range(k + 1):
            m, n, d = self.look(j, codes(x, j)[start - j:], x[start:])
            p = np.where(n > 0, (m + d * p) / np.maximum(n + d, 1), p)
        return p

    def sample(self, k, length, rng, seed=" THE MOONSTONE "):
        """Text drawn from the raw counts, one letter at a time. Starts after a space, warmed up for 200 letters."""
        s = list(enc(seed)[-max(k, 1):])
        while len(s) < length + 200 + k:
            f = self.followers(dec(s[-k:]) if k else "")
            s.append(rng.choice(27, p=f / f.sum()) if f.sum() else 0)
        return dec(s[-length:])


def main():
    text = load(sys.argv[1]); x = enc(text); cut = text.rfind(" ", 0, int(.9 * len(x))) + 1
    train, held = x[:cut], x[cut:]; model = Counts(train); out = {}
    out["text"] = dict(letters=len(x), words=len(text.split()), counted=len(train), held_out=len(held), butler=text.count("BUTLER"),
                       held_out_starts=dec(held[:60]), training_starts=dec(train[:60]))

    # 1. How well each memory predicts the last tenth of the book, and the part it has already read
    rows = []
    for k in range(KMAX + 1):
        whole = np.concatenate([train[-KMAX:], held]); c = codes(whole, k)[KMAX - k:]
        m, n, _ = model.look(k, c, held)
        mt, nt, _ = model.look(k, codes(train, k), train[k:])
        ctx, cnt = model.tables[k][0], model.tables[k][1]
        rows.append(dict(memory=k, new_text=float(-np.log2(model.blended(whole, k, KMAX)).mean()),
                         own_text_raw=float(-np.log2(mt / nt).mean()), own_text_blended=float(-np.log2(model.blended(train, k, KMAX)).mean()),
                         context_never_seen=float((n == 0).mean()), letter_never_seen_after_context=float((m == 0).mean()),
                         contexts_possible=27 ** k, contexts_seen=len(ctx), contexts_seen_once=int((cnt == 1).sum())))
    out["scores"] = rows
    out["blind"] = float(np.log2(27))

    # 2. The opening sentence, tile by tile, as if it followed a space
    s = enc(" " * 1 + SENTENCE); out["sentence"] = {}
    for k in range(KMAX + 1):
        bits = []
        for i in range(1, len(s)):
            j = min(k, i); bits.append(float(-np.log2(model.blended(s[i - j:i + 1], j, j)[0])))
        out["sentence"][k] = dict(bits=[round(b, 2) for b in bits], total=round(sum(bits), 2), mean=round(sum(bits) / len(bits), 2))

    # 3. Raw counts shown on screen
    out["followers"] = {c: {A[i]: int(v) for i, v in sorted(enumerate(model.followers(c)), key=lambda t: -t[1]) if v}
                        for c in ("", "Q", "H", "TH", "THE", "BUT", "E BUT", " BUTL", "BUTLER", "THE BUTLER", "LER ", "HE", "E ", "N BY ", " ", " T", " TH", " THE", " THE ", " THE B", " THE BU", " THE BUT")}

    hits = [m.start() for m in re.finditer("TH", dec(train))]
    out["pairs_TH"] = [dec(train[h - 26:h + 28]) for h in hits[40::len(hits) // 64][:64]]      # 26 letters before, TH, 26 after

    # 4. Squeezing the held-out part
    raw = dec(held).encode()
    out["squeeze"] = dict(letters=len(raw), plain_bytes=len(raw), five_bits_per_letter=len(raw) * 5 // 8, gzip=len(gzip.compress(raw, 9, mtime=0)), xz=len(lzma.compress(raw, preset=9)),
                          **{f"memory_{k}": round(len(raw) * rows[k]["new_text"] / 8) for k in (0, 1, 2, 3, 5)})

    # 5. Samples: one draw each, one seed, not picked
    lines = {}
    lines["blind"] = dec(np.random.default_rng(SEED).integers(0, 27, 240))
    for k in (0, 1, 2, 3, 5, 10): lines[k] = model.sample(k, 240, np.random.default_rng(SEED))
    book = dec(train); s10 = lines[10]; best = ""
    for i in range(len(s10)):
        while i + len(best) < len(s10) and s10[i:i + len(best) + 1] in book: best = s10[i:i + len(best) + 1]
    known = set(text.split())
    out["samples"] = {str(k): dict(text=v, real_words=round(np.mean([w in known for w in v.split()[1:-1]]), 2)) for k, v in lines.items()}
    out["memory_10_longest_copy"] = best

    # 6. Worked numbers
    truth, guess = np.array([4, 2, 1, 1]) / 8, np.array([1, 1, 2, 4]) / 8
    out["bag"] = dict(floor=float(-(truth * np.log2(truth)).sum()), wrong=float(-(truth * np.log2(guess)).sum()))
    out["phrases"] = {n: 50257.0 ** n for n in (2, 3, 5)}

    OUT.mkdir(exist_ok=True)
    (OUT / "letters.json").write_text(json.dumps(out, indent=1))
    (OUT / "samples.txt").write_text(f"The Moonstone, seed {SEED}, one draw each\n\n" + "\n\n".join(f"{k if k == 'blind' else f'memory {k}'}\n{v}" for k, v in lines.items()) + "\n")


if __name__ == "__main__":
    main()
