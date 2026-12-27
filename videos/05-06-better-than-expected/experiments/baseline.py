"""Every number about our toys in 5.6.   python3 experiments/baseline.py
Needs NumPy, runs in about two minutes, trains no network. Writes data/baseline.json.

Two toys, both from 5.5. The triangle: three answers (22, 8, 105) with chances 20, 50, 30% and scores 1, a half, 0; the
pull of a sampled answer is (score − baseline) × (its corner − the point). The tree: nine weights for the first move,
three for the second after each of them, 27 fresh attempts a step, step size a half, one winning path."""
import json, pathlib
import numpy as np

P, R, I, OUT = np.array([.2, .5, .3]), np.array([1, .5, 0]), np.eye(3), {}
G = I - P; TRUE = (P * R) @ G; LEN = np.linalg.norm(TRUE)


def soft(z):
    e = np.exp(z - z.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)


def triangle():
    print("== the triangle. True turn", TRUE.round(4), "length %.4f" % LEN)
    print("pushes, weighted by how often they come, add up to", (P @ G).round(12), "| for the weight of 22:", (P * G[:, 0]).round(3))
    best = P @ (R * (G ** 2).sum(1)) / (P @ (G ** 2).sum(1)); spread = lambda s: P @ ((s[:, None] * G - TRUE) ** 2).sum(1)
    print("average score %.3f, calmest constant %.3f" % (P @ R, best)); rows = {"0 to 1": R, "10 to 11": R + 10, "minus average": R - P @ R, "minus calmest": R - best}
    for k, s in rows.items(): print(f"{k:14} spread of one pull (variance) {spread(s):8.4f}   average {(P * s @ G).round(4)}   ratio to 0 to 1: {spread(s) / spread(R):.3f}")
    print("samples needed with +10 for the same accuracy as with the average subtracted: × %.0f" % (spread(R + 10) / spread(R - P @ R)))
    r = np.random.default_rng(0)
    for n in (10, 100, 1000, 10 ** 6):
        m = r.multinomial(n, P, 20000) / n
        for k, s in rows.items():
            v = (m * s) @ G; off = np.linalg.norm(v - TRUE, axis=1) / LEN; back = (v @ TRUE < 0).mean()
            print(f"{n:8} pulls, {k:14} median distance from the true turn {np.median(off):7.1%} of its length, points backwards in {back:.1%} of cases")
    print("ten throws, 1 / 5 / 4 instead of 2 / 5 / 3. Chance of at most one 22 in ten: %.3f" % (.8 ** 10 + 10 * .2 * .8 ** 9))
    for k, s in rows.items(): v = (np.array([.1, .5, .4]) * s) @ G; print(f"  {k:14} average pull {v.round(3)}, {np.linalg.norm(v) / LEN:.2f} times the true length, angle to it {np.degrees(np.arccos(v @ TRUE / np.linalg.norm(v) / LEN)):.0f} degrees")
    cloud = r.multinomial(100, P, 200) / 100; OUT["cloud"] = cloud.tolist()        # 200 times a hundred throws: the key picture
    for k, s in rows.items(): v = (cloud * s) @ G; print(f"cloud, {k:14} points backwards in {(v @ TRUE < 0).sum()} of 200, median length {np.median(np.linalg.norm(v, axis=1)) / LEN:.2f}")
    a = np.random.default_rng(0).choice(3, 1000, p=P); print("the 1,000 throws of 5.5 (seed 0): counts", np.bincount(a))
    for k, s in rows.items(): v = (np.bincount(a) / 1000 * s) @ G; print(f"  {k:14} average pull {v.round(3)}, off by {np.linalg.norm(v - TRUE) / LEN:.1%}")


def tree(shift, base, runs, steps=300, n=27, lr=.5, seed=0):
    """All runs side by side. base: 'none', 'group' (average of all in the batch) or 'others' (average of the other attempts)."""
    r = np.random.default_rng(seed); Z1, Z2 = np.zeros((runs, 9)), np.zeros((runs, 9, 3)); row, out = np.arange(runs)[:, None], []
    for t in range(steps + 1):
        p1, p2 = soft(Z1), soft(Z2); paths = (p1[:, :, None] * p2).reshape(runs, 27); out.append(paths.astype(np.float32))
        if t == steps: break
        a = np.minimum((r.random((runs, n))[:, :, None] > paths.cumsum(1)[:, None, :]).sum(2), 26); s = (a == 6) + float(shift)
        if base == "group": s = s - s.mean(1, keepdims=True)
        if base == "others": s = s - (s.sum(1, keepdims=True) - s) / (n - 1)
        w = np.zeros((runs, 27)); np.add.at(w, (row, a), s); w = w.reshape(runs, 9, 3); m = w.sum(2)
        Z1 = Z1 + lr / n * (m - m.sum(1, keepdims=True) * p1); Z2 = Z2 + lr / n * (w - m[:, :, None] * p2)
    return np.array(out)


def forest(runs=1000):
    print(f"== the tree, {runs} runs each")
    for name, shift, base, lr, steps in (("0 and 1", 0, "none", .5, 300), ("10 and 11", 10, "none", .5, 300), ("10 and 11, others' average off", 10, "others", .5, 300), ("0 and 1, others' average off", 0, "others", .5, 300)):
        x = tree(shift, base, runs, steps, lr=lr); w = x[:, :, 6]; top, which = x.max(2), x.argmax(2)
        print(f"\n{name}\n  chance of the winner, step 0, 10, 25, 50, 100, 300: mean", w[[0, 10, 25, 50, 100, 300]].mean(1).round(3), "median", np.median(w[[0, 10, 25, 50, 100, 300]], 1).round(3))
        print("  after 100 steps, middle 80%% of runs: %.3f to %.3f" % tuple(np.quantile(w[100], [.1, .9])), "| after 300: %.3f to %.3f" % tuple(np.quantile(w[300], [.1, .9])))
        for t in (25, 50, 100, 300): print(f"  step {t:3}: favourite path has a median chance of {np.median(top[t]):.3f}; above 90% in {(top[t] > .9).mean():.1%} of runs; that favourite is the winner in {((top[t] > .9) & (which[t] == 6)).mean():.1%}, wrong in {((top[t] > .9) & (which[t] != 6)).mean():.1%}")
        print("  first ten runs: favourite after 300 steps", [(int(which[300, k]), round(float(top[300, k]), 2)) for k in range(10)])
        if shift and base == "none": print("  the second run, chance of path 19 at steps 0, 10, ... 100:", x[:101:10, 1, 19].round(3)); OUT["second run"] = x[:101:2, 1].round(4).tolist()
        if shift: OUT["ten trees, " + ("average off" if base == "others" else "gift")] = x[:301:10, :10].round(3).tolist()        # [time][run][path]
        elif base == "none": OUT["good model"] = x[100, 0].round(4).tolist()


def pooled(seeds=10, runs=1000):
    """The figures the voice speaks. A run found 22 if that path ends above 90%."""
    print(f"\n== pooled: seeds 0 to {seeds - 1}, {runs} runs each")
    for name, shift, base, lr, steps, m in (("0 and 1", 0, "none", .5, 300, runs), ("10 and 11", 10, "none", .5, 300, runs), ("10 and 11, others' average off", 10, "others", .5, 300, runs),
                                            ("10 and 11, whole group's average off", 10, "group", .5, 300, runs), ("10 and 11, steps ten times smaller, ten times as many", 10, "none", .05, 3000, runs // 10)):
        found, wrong = [], []
        ends = []
        for s in range(seeds): e = tree(shift, base, m, steps, lr=lr, seed=s)[-1]; found.append((e[:, 6] > .9).mean()); ends.append(np.where(e[:, 6] > .9, 1, np.where(np.delete(e, 6, 1).max(1) > .9, 2, 0))); wrong.append((np.delete(e, 6, 1).max(1) > .9).mean())
        print(f"{name:55} found {np.mean(found):.2%} (seeds {min(found):.1%} to {max(found):.1%}), above 90% on a wrong path {np.mean(wrong):.1%}, of {seeds * m} runs")
        if name == "10 and 11": OUT["outcomes"] = "".join(map(str, np.concatenate(ends)))        # 1 found 22, 2 wrong, 0 not settled, in the order drawn


def walks(n=10, lr=.5):
    """The point in the triangle with ten extra points, ten throws a step: a large step size, and one ten times smaller for ten times as long."""
    def walk(seed, lr, steps):
        r, z, path = np.random.default_rng(seed), np.log(P), [P]
        for _ in range(steps): z = z + lr * (r.multinomial(n, path[-1]) / n * (R + 10)) @ (I - path[-1]); path.append(soft(z))
        return np.array(path)
    for name, l, steps in (("walk", lr, 300), ("small steps", lr / 10, 3000)):
        ends = np.array([walk(s, l, steps)[-1] for s in range(200)]); print(f"\ntriangle, 10 extra points, {name}: of 200 runs, ends above 90% on 22 {(ends[:, 0] > .9).mean():.1%}, 8 {(ends[:, 1] > .9).mean():.1%}, 105 {(ends[:, 2] > .9).mean():.1%}; first eight:", ends[:8].argmax(1))
        w = [walk(s, l, steps) for s in range(8)]; OUT[name] = next(x for x in w if (x[-1].argmax() == 0) == (name != "walk"))[::1 if name == "walk" else 10].round(4).tolist()


def tree_scatter():
    """Variance of the pull of one attempt on the 9 + 27 weights, all chances known."""
    print("\n== the tree: scatter of one pull")
    for name, p1, p2 in (("at the start", np.ones(9) / 9, np.ones((9, 3)) / 3), ("winner at 95%", np.where(np.arange(9) == 2, .975, .025 / 8), np.where((np.arange(9) == 2)[:, None], [.95 / .975, (1 - .95 / .975) / 2, (1 - .95 / .975) / 2], 1 / 3))):
        g = np.zeros((27, 36)); q = (p1[:, None] * p2).ravel(); win = (np.arange(27) == 6) * 1.
        for k in range(27): i, j = divmod(k, 3); g[k, :9] = np.eye(9)[i] - p1; g[k, 9 + 3 * i:12 + 3 * i] = np.eye(3)[j] - p2[i]
        f = lambda r: q @ (((r[:, None] * g) - (q * r) @ g) ** 2).sum(1); print(f"{name}: scores 0 and 1 {f(win):.5f}, 10 and 11 {f(win + 10):.4f} (x {f(win + 10) / f(win):.0f}), average off {f(win - q @ win):.5f}")


def groups_of_eight(runs=1000):
    print("\n== groups of eight attempts instead of 27")
    for name, s, b in (("0 and 1", 0, "none"), ("10 and 11", 10, "none"), ("10 and 11, others' average off", 10, "others")): w = tree(s, b, runs, n=8)[:, :, 6]; print(f"{name:32} mean after 100 / 300 steps {w[100].mean():.3f} {w[300].mean():.3f}   above 90%: {(w[300] > .9).mean():.1%}")


def same_score():
    print("\n== what is left of a score of 1 and of 0 after the average is subtracted")
    for p in (1 / 27, .5, .93): print(f"wins in {p:.1%} of attempts: a win keeps {1 - p:+.3f}, a miss {-p:+.3f}")
    print("== two answers, scores 1 and 0: spread of a pull with nothing, the average, or the calmest constant subtracted")
    for p in (.04, .2, .5, .8, .93):
        f = lambda b: p * ((1 - b) * (1 - p)) ** 2 + (1 - p) * (b * p) ** 2 - (p * (1 - p)) ** 2
        print(f"chance of a win {p:.0%}: {f(0):.5f}  {f(p):.5f}  {f(1 - p):.5f}  (calmest constant {1 - p:.2f})")


if __name__ == "__main__":
    triangle(); forest(); pooled(); walks(); tree_scatter(); groups_of_eight(); same_score()
    pathlib.Path(__file__).parents[1].joinpath("data/baseline.json").write_text(json.dumps(OUT))
