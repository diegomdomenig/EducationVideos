"""Every number about the Countdown tree in 5.8: old samples, ratios, reuse with and without PPO's limit.   python3 experiments/reuse.py
Needs NumPy, runs in about three minutes, trains no network. Leaves and their order are those of 5.4's FACTS.md.

The policy: nine weights for the first move and three after each of them, turned into chances with softmax, as in 5.5.
Scores: 1 for 22, a half for a number at most 14 away from 22 (5.5's half point for 8, applied to all leaves), else 0.
A batch is 27 attempts. "Better than usual" is the score minus the batch's average (5.6's baseline). One update moves the
weights by a half times the average of [limited ratio × better than usual × slope of log chance]. K updates use the same batch.
The ratio here belongs to a whole path. `per="move"` gives each move its own, as PPO does with each token."""
import json, pathlib
from math import comb
import numpy as np

L = np.array([15, 1, 56, 9, 5, 14, 22, 8, 105, 15, 5, 50, 9, 1, 20, 26, 16, 105, 15, 9, 36, 5, 1, 6, 38, 32, 105]); WIN, N, LR = 6, 27, .5
R = np.where(L == 22, 1., np.where(abs(L - 22) <= 14, .5, 0)); OUT = {}
soft = lambda z: np.exp(z - z.max(-1, keepdims=True)) / np.exp(z - z.max(-1, keepdims=True)).sum(-1, keepdims=True)


def run(K, eps=0, S=1000, B=40, per="path", seed=0, inside=False, lr=LR, R=R):
    """S separate runs of B batches. Returns chances (B+1, S, 27), the largest ratio of a sampled path in each batch, the counts."""
    r = np.random.default_rng(seed); Z1, Z2 = np.zeros((S, 9)), np.zeros((S, 9, 3)); H, M, C, T = [], [], [], []
    def limit(q, A): return np.where((A > 0) & (q > 1 + eps) | (A < 0) & (q < 1 - eps), 0, q) if eps else q
    for _ in range(B):
        o1, o2 = soft(Z1), soft(Z2); J = (o1[:, :, None] * o2).reshape(S, 27); H.append(J); c = r.multinomial(N, J / J.sum(1, keepdims=True)); C.append(c)
        A = R - (c * R).sum(1, keepdims=True) / N
        for _ in range(K):
            p1, p2 = soft(Z1), soft(Z2); a, b = np.repeat(p1 / o1, 3, 1), (p2 / o2).reshape(S, 27)
            if inside: T.append((a * b * J)[0])
            a, b = (limit(a * b, A),) * 2 if per == "path" else (limit(a, A), limit(b, A))
            w1, w2 = (c * A * a).reshape(S, 9, 3).sum(2), (c * A * b).reshape(S, 9, 3)
            Z1 = Z1 + lr / N * (w1 - p1 * w1.sum(1, keepdims=True)); Z2 = Z2 + lr / N * (w2 - p2 * w2.sum(2, keepdims=True))
        q = (soft(Z1)[:, :, None] * soft(Z2)).reshape(S, 27); M.append(np.where(c > 0, q / J, 0).max(1))
    H.append(q); return (np.array(H), np.array(M), np.array(C)) + ((np.array(T),) if inside else ())


def weights():
    print("== old pile rolled at 1/27 each, new policy gives 22 a third"); good, bad = (1 / 3) * 27, (2 / 3 / 26) * 27
    print("weight of a 22: %.2f, of any other: %.3f (9/13 = %.3f); one 22 and 26 others: %.2f + %.2f" % (good, bad, 9 / 13, good, 26 * bad))
    for k in range(4): print(f"{k} times 22 in the pile: chance {comb(27, k) * 26 ** (27 - k) / 27 ** 27:.3f}, estimate of the new chance {9 * k / 27:.2f}")


def table():
    print("== chance of 22, mean of 1,000 runs, after 1, 5, 10, 20, 40 batches")
    for per, K, e in [("path", 1, 0), ("path", 16, 0), ("path", 64, 0), ("path", 256, 0), ("path", 16, .2), ("path", 64, .2), ("path", 256, .2), ("move", 256, 0), ("move", 256, .2)]:
        H, M, C = run(K, e, per=per); w, o = H[:, :, WIN], np.delete(H, WIN, 2).max(2)
        print(f"{per} K={K:3} limit={e}:", w[[1, 5, 10, 20, 40]].mean(1).round(3), "| at ten: median %.2f, middle 80%% %s" % (np.median(w[10]), np.quantile(w[10], [.1, .9]).round(2)),
              "| at the end: 22 above 90%%: %.3f, another answer above 90%%: %.3f, 22 below 1%%: %.3f" % ((w[-1] > .9).mean(), (o[-1] > .9).mean(), (w[-1] < .01).mean()),
              "| largest ratio in batch 1: median %.2f, one in ten above %.2f, highest %.1f" % (np.median(M[0]), np.quantile(M[0], .9), M[0].max()), flush=True)
        if per == "path" and K == 256: OUT[f"end256_{'limit' if e else 'free'}"] = (w[-1] > .9).astype(int).tolist()
        if per == "path": OUT[f"K{K}_{'limit' if e else 'free'}"] = dict(mean=w.mean(1).round(4).tolist(), first100=w[:, :100].T.round(3).tolist())
        if (per, K, e) == ("path", 256, 0):
            none = C[0][:, WIN] == 0; stuck = o[-1] > .9; print("   first batch without a 22: %.3f; of those stuck at the end %.3f; of the others %.3f; first 100 runs stuck: %d" % (none.mean(), stuck[none].mean(), stuck[~none].mean(), stuck[:100].sum()))


def longer():
    print("== other step sizes, 1,000 runs: chance of 22, mean after 10, 20, 40 batches, and runs above 90% at the end")
    for K, e, lr, R1 in [(16, 0, 2, R), (16, .2, 2, R), (16, 0, 4, R), (16, .2, 4, R), (16, 0, 8, R), (16, .2, 8, R), (1, 0, 8, R), (1, 0, 16, R), (256, 0, LR, (R == 1) * 1.)]:
        H, M, C = run(K, e, lr=lr, R=R1); w = H[:, :, WIN]
        print(f"K={K:3} limit={e} step size {lr}{'' if R1 is R else ', scores 1 and 0 only'}:", w[[10, 20, 40]].mean(1).round(3), "above 90%%: %.3f, below 1%%: %.3f" % ((w[-1] > .9).mean(), (w[-1] < .01).mean()), flush=True)
        if lr == 4: OUT[f"step4_{'limit' if e else 'free'}"] = (w[-1] > .9).astype(int).tolist()


def shown():
    print("== runs to draw, one at a time (seed)")
    for name, K, e, B in (("reuse16", 16, 0, 10), ("reuse256", 256, 0, 10), ("limit256", 256, .2, 40)):
        seeds = range(60) if B == 10 else range(12); X = {s: run(K, e, 1, B, seed=s) for s in seeds}
        if name == "reuse256": ok = [s for s in seeds if np.delete(X[s][0][-1, 0], WIN).max() > .9]; key = {s: X[s][0][1, 0].max() for s in ok}; print("stuck", len(ok), "of", len(seeds))
        else: ok = seeds; key = {s: X[s][0][-1, 0, WIN] for s in ok}
        mid = np.median(list(key.values())); s = min(ok, key=lambda s: abs(key[s] - mid)); H, M, C, T = run(K, e, 1, B, seed=s, inside=True)
        top = int(H[-1, 0].argmax()); print(name, "seed", s, "first batch", sorted(L[np.repeat(np.arange(27), C[0, 0])].tolist()), "ends on leaf", top, "=", L[top], "sampled", C[0, 0, top], "times")
        print("   chance of 22 by batch", H[:, 0, WIN].round(3).tolist()); print("   chance of the top leaf by batch", H[:, 0, top].round(3).tolist())
        if K == 256: print("   its ratio within batch 1 after 1, 16, 32, 64, 128, 256 updates", [round(float((T[k] if k < 256 else H[1, 0])[top] * 27), 2) for k in (1, 16, 32, 64, 128, 256)])
        OUT[name] = dict(seed=s, policy=H[:, 0].round(4).tolist(), counts=C[:, 0].tolist(), first_batch=T[:K].round(4).tolist())


if __name__ == "__main__":
    print("half points:", int((R == .5).sum()), "leaves"); weights(); table(); longer(); shown()
    print("1.01 ** 1000 = %.0f" % 1.01 ** 1000); pathlib.Path(__file__).parents[1].joinpath("data/reuse.json").write_text(json.dumps(OUT))
