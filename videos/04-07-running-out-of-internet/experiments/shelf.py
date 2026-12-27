"""The shelf of 1,000 books: a copier that only counts titles and writes a new shelf by drawing from its counts.
Three ways to go on after each round (replace, keep, and all-new shelves that grow as fast as the kept pile).
Our own toy, not a paper's. Needs NumPy only:   python3 experiments/shelf.py"""
import json, pathlib
import numpy as np

BOOKS, TITLES, ROUNDS, RUNS = 1000, 200, 100, 400


def first_shelf():
    w = 1 / np.arange(1, TITLES + 1)                       # a few titles everybody has, many that are rare
    c = np.maximum(1, np.round(BOOKS * w / w.sum())).astype(int)
    c[0] += BOOKS - c.sum()
    return c


def run(mode, rng, rounds=ROUNDS):
    first = first_shelf(); pile = first.copy(); shelves = [first.copy()]
    for r in range(1, rounds + 1):
        size = BOOKS * (r + 1) if mode == "grow" else BOOKS
        new = rng.multinomial(size, pile / pile.sum())     # what the copier writes
        shelves.append(new); pile = pile + new if mode == "keep" else new
        yield new, pile


def off(c):                                                # share of books that sit under the wrong title
    f = first_shelf(); return 0.5 * np.abs(c / c.sum() - f / f.sum()).sum()


if __name__ == "__main__":
    f = first_shelf(); print("copies on the first shelf:", f[:8], "...", "titles with one copy:", int((f == 1).sum()))
    print("one copy, lost in one round: %.3f" % ((1 - 1 / BOOKS) ** BOOKS))
    out = {"first": f.tolist()}
    for mode in ("replace", "keep", "grow"):
        t = np.zeros((RUNS, ROUNDS)); o = np.zeros((RUNS, ROUNDS)); w = np.zeros((RUNS, ROUNDS))
        for k in range(RUNS):
            for r, (new, pile) in enumerate(run(mode, np.random.default_rng(k))):
                t[k, r], o[k, r], w[k, r] = (pile > 0).sum(), off(pile), (new > 0).sum()
        out[mode] = {"titles": np.median(t, 0).tolist(), "off": np.median(o, 0).round(4).tolist()}
        print(mode, *(f"| after {r}: {np.median(t[:, r - 1]):.0f} titles ({t[:, r-1].min():.0f}-{t[:, r-1].max():.0f}), {np.median(o[:, r - 1]):.0%} misplaced" for r in (1, 2, 5, 9, 30, 100)))
    one = [n.tolist() for n, _ in run("replace", np.random.default_rng(7), 9)]
    print("the run we draw, titles left:", [sum(x > 0 for x in n) for n in one], "| singles lost at once:", sum(1 for a, b in zip(f, one[0]) if a == 1 and b == 0))
    out["drawn_replace"] = one; kept = list(run("keep", np.random.default_rng(7), 9)); out["drawn_keep_pile"] = [p.tolist() for _, p in kept]; out["drawn_keep"] = [n.tolist() for n, _ in kept]
    print("the hall we draw, titles on the newest shelf:", [sum(x > 0 for x in n) for n in out["drawn_keep"]], "| median of", RUNS, "after nine rounds:", np.median([(list(run("keep", np.random.default_rng(k), 9))[-1][0] > 0).sum() for k in range(RUNS)]))
    print("grown copies:", sorted(((b, a, i) for i, (a, b) in enumerate(zip(f, one[-1])) if a <= 2), reverse=True)[:5])
    (pathlib.Path(__file__).parents[1] / "data" / "shelf.json").write_text(json.dumps(out))
