"""Every number of our own in 7.3: grading eight attempts on a curve.   python3 experiments/curve.py
Needs NumPy, runs in under a minute, trains no network. Writes data/curve.json and data/runs.json.

The tree is that of 5.4 to 5.8: nine weights for the first move, three after each of them, softmax, step size a half, path 6
makes 22. One pile is a group of eight fresh attempts, used for one update, so every ratio of 5.8 is one and its bend never acts.
`grade`: 'average' subtracts the group's average (5.6), 'curve' also divides by the group's spread (GRPO)."""
import json, pathlib
from math import sqrt
import numpy as np

L = np.array([15, 1, 56, 9, 5, 14, 22, 8, 105, 15, 5, 50, 9, 1, 20, 26, 16, 105, 15, 9, 36, 5, 1, 6, 38, 32, 105]); G, WIN, OUT = 8, 6, {}
STRICT = (L == 22) * 1.; HALF = np.where(L == 22, 1., np.where(abs(L - 22) <= 14, .5, 0))        # 1 or 0; and with the half points of 5.8


def soft(z):
    e = np.exp(z - z.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)


def grades(s, how):
    a = s - s.mean(-1, keepdims=True); sd = s.std(-1, keepdims=True)
    return a if how == "average" else np.divide(a, sd, out=np.zeros_like(a), where=sd > 1e-9)


def groups():
    print("== right answers among eight: average, spread (÷8), a right one minus the average, on the curve; a miss likewise; with ÷7; sum of squares before and after")
    for k in range(9):
        s = np.array([1.] * k + [0.] * (G - k)); a, c = grades(s, "average"), grades(s, "curve"); sd7 = s.std(ddof=1)
        w, m = (c[0] if k else np.nan), (c[-1] if k < G else np.nan)
        print(f"{k}: average {s.mean():.3f} spread {s.std():.4f} | right {1 - s.mean():+.3f} -> {w:+.3f}   miss {-s.mean():+.3f} -> {m:+.3f} | ÷7: spread {sd7:.4f}", "" if sd7 == 0 else f"right {(1 - s.mean()) / sd7:+.3f} miss {-s.mean() / sd7:+.3f}", f"| squares {(a ** 2).sum():.3f} -> {(c ** 2).sum():.3f}")
    s = np.array([1.] + [0.] * 7)
    print("largest possible, √7 =", round(sqrt(7), 4), "| ten points for a win:", grades(10 * s, "average")[:2], (10 * s).std().round(3), grades(10 * s, "curve")[:2].round(3), "| ten more for everybody:", grades(s + 10, "curve")[:2].round(3))
    print("all grades of a group add up to", [float(grades(np.array([1.] * k + [0.] * (G - k)), "curve").sum().round(9)) + 0. for k in range(9)])


def tree(points, how, runs=1000, steps=300, lr=.5, seed=0):
    r = np.random.default_rng(seed); Z1, Z2 = np.zeros((runs, 9)), np.zeros((runs, 9, 3)); row, H, S = np.arange(runs)[:, None], [], []
    for t in range(steps + 1):
        p1, p2 = soft(Z1), soft(Z2); paths = (p1[:, :, None] * p2).reshape(runs, 27); H.append(paths)
        if t == steps: break
        a = np.minimum((r.random((runs, G))[:, :, None] > paths.cumsum(1)[:, None, :]).sum(2), 26); S.append((a == WIN).sum(1))
        w = np.zeros((runs, 27)); np.add.at(w, (row, a), grades(points[a], how)); w = w.reshape(runs, 9, 3); m = w.sum(2)
        Z1 = Z1 + lr / G * (m - m.sum(1, keepdims=True) * p1); Z2 = Z2 + lr / G * (w - m[:, :, None] * p2)
    return np.array(H), np.array(S)


def forest():
    print("\n== the tree, 1,000 runs, groups of eight, one update each. Chance of 22: mean after 25, 50, 100, 300 groups; end above 90%; end below 1%")
    for kind, pts in (("1 or 0", STRICT), ("with half points", HALF)):
        for how in ("average", "curve"):
            for mult in (.1, 1, 10, 100):
                H, S = tree(pts * mult, how); w = H[:, :, WIN]; o = np.delete(H[-1], WIN, 1).max(1)
                print(f"{kind:17} {how:8} scores × {mult:<5}", w[[25, 50, 100, 300]].mean(1).round(3), f"| {(w[-1] > .9).mean():.1%} | {(w[-1] < .01).mean():.1%} | a wrong path above 90%: {(o > .9).mean():.1%}")
                OUT[f"{kind}, {how}, x{mult}"] = dict(mean=w.mean(1).round(4).tolist(), above90=round(float((w[-1] > .9).mean()), 4))
                if how == "curve" and kind == "1 or 0" and mult == 1:
                    q = ((S == 0) | (S == G)).mean(1); print("   groups with nothing to learn (all alike), groups 1, 10, 25, 50, 100, 300:", q[[0, 9, 24, 49, 99, 299]].round(3), "| all wrong at the start, exactly:", round((26 / 27) ** 8, 4))
                    d = abs(w[100] - np.median(w[100])); k = int(d[:60].argmin()); g = (S[:, k] > 0).argmax()
                    print(f"   a typical run: number {k}, after 25/50/100/300:", w[[25, 50, 100, 300], k].round(3), "first group with a 22:", g + 1, "right in each group of the first 60:", S[:60, k].tolist())
                    OUT["typical"] = dict(chance=w[:, k].round(4).tolist(), right=S[:, k].tolist())
    for how in ("average", "curve"):
        for mult in (1, 10, 100):
            W = [tree(HALF * mult, how, seed=s)[0][:, :, WIN] for s in range(1, 6)]
            print(f"five more seeds, half points, {how:8} × {mult:<4} after 100 groups, mean {np.mean([w[100].mean() for w in W]):.1%} (seeds {min(w[100].mean() for w in W):.1%} to {max(w[100].mean() for w in W):.1%}); after 300, 22 below 1% in {np.mean([(w[-1] < .01).mean() for w in W]):.1%}, above 90% in {np.mean([(w[-1] > .9).mean() for w in W]):.1%}")
    for lr in (.5, 2, 5): w = tree(HALF, "curve", lr=lr)[0][-1][:, WIN]; print(f"on the curve, half points, step size {lr}: after 300 groups, 22 below 1% in {(w < .01).mean():.1%}, above 90% in {(w > .9).mean():.1%}")
    H = [tree(HALF * m, "curve", runs=20)[0] for m in (1, 10)]; print("same dice, scores × 1 and × 10 on the curve: largest difference in any chance", abs(H[0] - H[1]).max())


def examples():
    """The runs on screen, all with half points: the one nearest to the median of its kind after 100 groups, of the first 60; for × 100, among those that lost the 22 for good."""
    runs = {}
    for how in ("average", "curve"):
        for mult in (1, 10, 100):
            H = tree(HALF * mult, how)[0][:, :60]; w = H[:, :, WIN]; ok = np.arange(60)
            if how == "average" and mult == 100: ok = np.flatnonzero(w[-1] < .01); d = abs(np.delete(H[100], WIN, 1).max(1) - np.median(np.delete(H[100], WIN, 1).max(1)[ok]))
            else: d = abs(w[100] - np.median(w[100]))
            k = int(ok[d[ok].argmin()]); runs[f"{how} x{mult}"] = H[:101:2, k].round(4).tolist(); print(f"shown: {how} × {mult}: run {k}, 22 after 100 groups {w[100, k]:.3f}, after 300 {w[300, k]:.3f}, likeliest other path {np.delete(H[100, k], WIN).max():.3f} ({L[np.where(np.arange(27) == WIN, 0, H[100, k]).argmax()]})")
    pathlib.Path(__file__).parents[1].joinpath("data/runs.json").write_text(json.dumps(runs))


if __name__ == "__main__":
    groups(); forest(); examples(); pathlib.Path(__file__).parents[1].joinpath("data/curve.json").write_text(json.dumps(OUT))
