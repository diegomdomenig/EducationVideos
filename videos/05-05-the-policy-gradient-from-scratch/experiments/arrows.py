"""Every number about three answers in 5.5, and the policy gradient on the Countdown tree.   python3 experiments/arrows.py
Needs NumPy, runs in seconds, trains no network.

The toy. After 5 × 3 there are 15 and 7 left, and three ways to finish: + gives 22, − gives 8, × gives 105. The model has
three weights, one per answer, and turns them into chances with the usual rule (softmax, powers of e). It starts at
20, 50 and 30%. Scores, our choice: 1 for 22, a half for 8, 0 for 105.

Two facts carry the video. The slope of log(chance of a) with respect to the three weights is (corner a) − (point): the
arrow from where you stand to that answer's corner. The slope of the chance itself is the same arrow, shrunk by the chance."""
import json, pathlib
import numpy as np

NAMES, P0, R = ("22", "8", "105"), np.array([.2, .5, .3]), np.array([1, .5, 0]); I = np.eye(3); OUT = {}
soft = lambda z: np.exp(z - z.max()) / np.exp(z - z.max()).sum()
pct = lambda p: " ".join(f"{100 * x:.2f}" for x in p)


def nudge():
    print("== turn the weight of 22 up by a hundredth"); z = np.log(P0); q = soft(z + .01 * I[0])
    print("chances", pct(P0), "->", pct(q), "| average score %.5f -> %.5f, slope %.4f" % (P0 @ R, q @ R, (q @ R - P0 @ R) / .01))
    a, b = np.cumsum(P0)[:2], np.cumsum(q)[:2]; print("same throw, other answer: %.3f%% of throws (1 in %.0f)" % (100 * abs(a - b).sum(), 1 / abs(a - b).sum()))
    u = np.random.default_rng(0).random(1000); print("  of 1,000 throws, changed:", int((np.searchsorted(a, u) != np.searchsorted(b, u)).sum()))
    sl = P0[0] * (I[0] - P0); print("slopes of the three chances:", sl, " times scores:", sl * R, " sum %.3f" % (sl @ R))
    lg = I[0] - P0[0]; print("slopes of the logs:", lg, " chance × score × slope of log:", P0 * R * lg, " sum %.3f" % (P0 * R @ lg))


def arrows():
    print("== arrows, as changes of the three weights"); plain, logs = P0[:, None] * (I - P0), I - P0
    for k in range(3): print(f"{NAMES[k]:>4}  slope of chance {plain[k].round(3)}  slope of log {logs[k].round(3)}  times score {(R[k] * logs[k]).round(3)}")
    true, naive = (P0 * R) @ logs, (P0 * R) @ plain; print("true gradient", true.round(4), " average of the undivided arrows", naive.round(4))
    h = 1e-6; z = np.log(P0); print("checked by nudging:", np.array([(soft(z + h * e) @ R - soft(z - h * e) @ R) / (2 * h) for e in I]).round(4))
    return true


def average(seed, n=1000):
    a = np.random.default_rng(seed).choice(3, n, p=P0); return a, np.cumsum(R[a, None] * (I[a] - P0), 0) / np.arange(1, n + 1)[:, None]


def converge(true):
    off = lambda m: np.linalg.norm(m - true, axis=-1) / np.linalg.norm(true); at = np.array([1, 10, 100, 1000]) - 1
    many = np.array([off(average(s)[1][at]) for s in range(20000)]); mid = np.median(many, 0)
    print("== running average of sampled arrows. Distance from the true one, in its own lengths, over 20,000 runs"); [print(f"{k + 1:6} samples: median {m:.1%}, one run in ten above {h:.1%}") for k, m, h in zip(at, mid, np.quantile(many, .9, axis=0))]
    ok = range(3000); seed = min((s for s in ok if average(s)[0][0] == 1), key=lambda s: abs(np.log(many[s, 1:] / mid[1:])).sum())
    a, m = average(seed); print("shown: the run closest to the medians that starts with an 8, seed", seed, " off by", [f"{x:.1%}" for x in off(m[at])], "first ten:", [NAMES[k] for k in a[:10]])
    OUT["converge"] = dict(true=true.tolist(), seed=seed, answers=a.tolist(), mean=m.round(4).tolist())


def climb(divide, seed, steps=400, n=1000, lr=.5, p0=P0, R=R):
    r, z, path = np.random.default_rng(seed), np.log(p0), [p0]
    for _ in range(steps):
        p = path[-1]; share = r.multinomial(n, p) / n; z = z + lr * (share * R * (1 if divide else p)) @ (I - p); path.append(soft(z))
    return np.array(path)


def race():
    print("== the race: 400 steps, 1,000 fresh samples a step, step size a half")
    for name, d in (("divided", True), ("undivided", False)):
        c = climb(d, 0); ends = np.array([climb(d, s)[-1] for s in range(50)]); OUT[name] = c.round(5).tolist()
        for k in (0, 10, 25, 50, 100, 200, 400): print(f"{name:9} step {k:3}: {pct(c[k])}   average score {c[k] @ R:.3f}")
        print(f"{name:9} over 50 seeds, chance of 22 at the end: {ends[:, 0].min():.3f} to {ends[:, 0].max():.3f}; of 8: {ends[:, 1].min():.3f} to {ends[:, 1].max():.3f}")


def edge():
    print("== where does the undivided walk end from other starts?")
    for x in (.2, .24, .27, .28, .29, .3, .35): print(f"22 at {x:.0%}, 8 at 50%: 22 ends at", round(climb(False, 0, 600, p0=np.array([x, .5, .5 - x]))[-1][0], 3))
    print("equal chances:", climb(False, 0, 600, p0=np.ones(3) / 3)[-1].round(3), " our start, 8 scores 0.2:", climb(False, 0, 600, R=np.array([1, .2, 0]))[-1].round(3))


def tree(seed=0, steps=300, n=27, lr=.5, winner=(2, 0)):
    """Nine weights for the first move, three for the second after each of them. Score 1 for the winning path, otherwise 0."""
    r, Z1, Z2, out = np.random.default_rng(seed), np.zeros(9), np.zeros((9, 3)), []
    for _ in range(steps + 1):
        p1, p2 = soft(Z1), np.array([soft(z) for z in Z2]); g1, g2, wins = np.zeros(9), np.zeros((9, 3)), 0
        a = r.choice(9, n, p=p1); b = np.array([r.choice(3, p=p2[i]) for i in a])
        for i, j in zip(a, b):
            score = float((i, j) == winner); wins += int(score)
            g1 += score * (np.eye(9)[i] - p1); g2[i] += score * (np.eye(3)[j] - p2[i])      # one score, both moves
        out.append(dict(p1=p1.round(4).tolist(), p2_win=p2[2].round(4).tolist(), chance=float(p1[2] * p2[2, 0]), wins=wins)); Z1 += lr * g1 / n; Z2 += lr * g2 / n
    return out


def same_as_keeping():
    print("== scores 0 and 1: the same step as fine-tuning on the winners?"); r = np.random.default_rng(1); a = r.choice(3, 27, p=P0); s = (a == 0) * 1.
    pg = (s[:, None] * (I[a] - P0)).mean(0); sft = (I[a[s == 1]] - P0).mean(0); print("policy gradient", pg.round(4), " fine-tuning on the winners", sft.round(4), " ratio", (pg / sft).round(4), " share of winners %.4f" % s.mean())


if __name__ == "__main__":
    nudge(); converge(arrows()); race(); edge(); same_as_keeping()
    print("== the tree"); t = tree()
    for k in (0, 10, 25, 50, 100, 200, 300): print(f"step {k:3}: chance of the winning path {t[k]['chance']:.3f}, 5 × 3 first {t[k]['p1'][2]:.3f}, then + {t[k]['p2_win'][0]:.3f}")
    print("ten seeds, chance after 100 and 300 steps:", [(round(x[100]["chance"], 3), round(x[300]["chance"], 3)) for x in (tree(s) for s in range(10))])
    b = np.log2([9, 3]); print("surprise of the winning path in bits: %.2f + %.2f = %.2f = log2(27) = %.2f" % (*b, b.sum(), np.log2(27)))
    OUT["tree"] = t[:121]; pathlib.Path(__file__).parents[1].joinpath("data/arrows.json").write_text(json.dumps(OUT))
