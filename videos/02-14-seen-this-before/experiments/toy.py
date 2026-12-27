"""The two hops of section 3, by hand: twelve words read once, then again up to the second "castle". Needs numpy.
A word's river is two shelves: which word it is, and a note that starts empty. Both are lists of twelve noughts with a one."""
import numpy as np
W = "pencil needle tent umbrella lamp spoon crown castle feather apple fish bottle".split()
seq = W + W[:8]; n = len(seq); word = np.eye(12)[[W.index(w) for w in seq]]; mask = np.tril(np.ones((n, n), bool))
soft = lambda s: np.exp(s) / np.exp(s).sum(-1, keepdims=True)
def show(name, a):
    row = a[-1]; got = row @ word; print(f"{name}: the last word looks at place {row.argmax() + 1} ({seq[row.argmax()]}) with {row.max():.1%}, and is handed mostly '{W[got.argmax()]}' ({got.max():.1%})")
show("one head, query = word, key = word    ", soft(np.where(mask, 6 * word @ word.T, -np.inf)))
place = np.arange(n); hop1 = np.zeros((n, n)); hop1[place[1:], place[:-1]] = 1; hop1[0, 0] = 1      # hop 1 looks exactly one place back
note = hop1 @ word; note[0] = 0                                                                     # the very first word has nobody before it
show("two heads, query = word, key = note   ", soft(np.where(mask, 6 * word @ note.T, -np.inf)))
