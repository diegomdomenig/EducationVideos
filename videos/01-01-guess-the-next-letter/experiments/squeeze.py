"""Prediction as compression, with a working arithmetic coder. Also the thinning counts behind the opening sentence.

    python experiments/squeeze.py moonstone.txt     # about 30 seconds

The predictor is the 5-letter memory from count_letters.py. Encodes the unseen last tenth of the novel,
then decodes the first 3,000 letters again using only the code and the predictor. Writes data/squeeze.json.
"""
import gzip, json, lzma, sys
from fractions import Fraction
import numpy as np
from count_letters import A, KMAX, OUT, SENTENCE, Counts, codes, dec, enc, load

K, ONE = 5, 1 << 40


def chances(model, x, start):
    """One row of 27 probabilities for each position i >= start of x."""
    return np.column_stack([model_row(model, x, start, c) for c in range(27)])


def model_row(model, x, start, letter):
    p = np.full(len(x) - start, 1 / 27); want = np.full(len(x) - start, letter)
    for j in range(min(K, start) + 1):
        m, n, d = model.look(j, codes(x, j)[start - j:], want); p = np.where(n > 0, (m + d * p) / np.maximum(n + d, 1), p)
    return p


def slices(p):
    """Integer cut points on a line of length ONE, every letter keeping at least one unit."""
    w = np.maximum((p * (ONE - 100)).astype(np.int64), 1); c = np.concatenate([[0], np.cumsum(w)]); c[-1] = ONE; return [int(v) for v in c]


class Encoder:
    """Classic 62-bit integer arithmetic coder (Witten, Neal & Cleary 1987)."""
    TOP = (1 << 62) - 1; HALF = 1 << 61; Q = 1 << 60

    def __init__(self): self.lo, self.hi, self.wait, self.out = 0, self.TOP, 0, []

    def bit(self, b): self.out += [b] + [1 - b] * self.wait; self.wait = 0

    def add(self, c, s):
        r = self.hi - self.lo + 1; self.hi = self.lo + r * c[s + 1] // ONE - 1; self.lo += r * c[s] // ONE
        while True:
            if self.hi < self.HALF: self.bit(0)
            elif self.lo >= self.HALF: self.bit(1); self.lo -= self.HALF; self.hi -= self.HALF
            elif self.lo >= self.Q and self.hi < 3 * self.Q: self.wait += 1; self.lo -= self.Q; self.hi -= self.Q
            else: break
            self.lo *= 2; self.hi = 2 * self.hi + 1

    def finish(self): self.wait += 1; self.bit(0 if self.lo < self.Q else 1); return self.out


def decode(bits, model, n, before):
    E = Encoder; lo, hi, pos = 0, E.TOP, 62; bits = bits + [0] * 64; v = int("".join(map(str, bits[:62])), 2); done = list(before)
    for _ in range(n):
        c = slices(chances(model, np.array(done[-KMAX:] + [0]), len(done[-KMAX:]))[0]); r = hi - lo + 1
        t = ((v - lo + 1) * ONE - 1) // r; s = next(i for i in range(27) if c[i + 1] > t); done.append(s)
        hi = lo + r * c[s + 1] // ONE - 1; lo += r * c[s] // ONE
        while True:
            if hi < E.HALF: pass
            elif lo >= E.HALF: lo -= E.HALF; hi -= E.HALF; v -= E.HALF
            elif lo >= E.Q and hi < 3 * E.Q: lo -= E.Q; hi -= E.Q; v -= E.Q
            else: break
            lo *= 2; hi = 2 * hi + 1; v = 2 * v + bits[pos]; pos += 1
    return done[len(before):]


def main():
    text = load(sys.argv[1]); x = enc(text); cut = text.rfind(" ", 0, int(.9 * len(x))) + 1
    train, held = x[:cut], x[cut:]; model = Counts(train); whole = np.concatenate([train[-KMAX:], held]); out = {}

    P = chances(model, whole, KMAX); e = Encoder()
    for p, s in zip(P, held): e.add(slices(p), int(s))
    code = e.finish(); surprise = float(-np.log2(P[np.arange(len(held)), held]).sum())
    back = decode(code, model, 3000, list(train[-KMAX:]))
    a, b = dec(train).encode(), dec(held).encode(); xz = lambda s: len(lzma.compress(s, preset=9))
    out["last_tenth"] = dict(letters=len(held), total_surprise_bits=surprise, code_bits=len(code), code_bytes=-(-len(code) // 8), percent_of_plain=100 * len(code) / 8 / len(held),
                             decoded_first_3000_correctly=bool((np.array(back) == held[:3000]).all()), gzip=len(gzip.compress(b, 9, mtime=0)), xz=xz(b), xz_after_reading_the_rest=xz(a + b) - xz(a))

    # The opening sentence: the line, sliced letter by letter
    s = enc(" " + SENTENCE); lo, wide, steps = Fraction(0), Fraction(1), []
    for i in range(1, len(s)):
        c = slices(chances(model, s[max(0, i - K):i + 1], min(i, K))[0]); q = int(s[i])
        steps.append(dict(letter=A[q], slice=[c[q] / ONE, c[q + 1] / ONE], bits=float(-np.log2((c[q + 1] - c[q]) / ONE)), cuts=[v / ONE for v in c]))     # cuts: where all 27 slices begin and end
        lo += wide * Fraction(c[q], ONE); wide *= Fraction(c[q + 1] - c[q], ONE)
    n = 1
    while True:                                                                 # shortest binary number whose whole interval fits inside
        m = -((-lo.numerator * 2 ** n) // lo.denominator)
        if Fraction(m + 1, 2 ** n) <= lo + wide: break
        n += 1
    out["sentence"] = dict(steps=steps, width=float(wide), surprise_bits=sum(t["bits"] for t in steps), code=format(m, f"0{n}b"), code_bits=n, plain_bits=8 * len(SENTENCE))

    # What the 3- and 5-letter memories expect after THE BUT
    for k in (3, 5):
        h = " THE BUT"; q = np.concatenate([enc(h)[-k:], [0]]); p = np.full(27, 1 / 27)
        for j in range(k + 1):
            f = model.followers(h[len(h) - j:]); d = (f > 0).sum(); p = (f + d * p) / (f.sum() + d) if f.sum() else p
        out[f"after_THE_BUT_memory_{k}"] = {A[i]: float(p[i]) for i in np.argsort(-p)[:8]}

    # The same sentence, looked up in all the text that was counted
    t = dec(train); out["times_seen"] = {SENTENCE[:n]: count(t, " " + SENTENCE[:n]) for n in range(1, len(SENTENCE) + 1)}
    i = t.find("BUTLER"); out["butler_in_the_novel"] = t[max(0, i - 40):i + 30]

    # Phrases of whole words in the last tenth that appeared earlier in the book
    w, v = t.split(), dec(held).split(); grams = lambda u, n: [tuple(u[i:i + n]) for i in range(len(u) - n + 1)]
    out["phrases_seen_before"] = {n: float(np.mean([g in known for g in grams(v, n)])) for n in range(1, 7) for known in [set(grams(w, n))]}
    out["different_words"] = len(set(w))
    (OUT / "squeeze.json").write_text(json.dumps(out, indent=1)); print(json.dumps({k: v for k, v in out.items()}, indent=1))


def count(t, s):
    n = i = 0
    while (i := t.find(s, i) + 1): n += 1
    return n


if __name__ == "__main__":
    main()
