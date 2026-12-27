"""The landscape and the slips of 6.3, an illustration.   python3 experiments/landscape.py
Needs NumPy, runs in about a minute, trains no network. Writes data/landscape.json.

Every point of a map is a possible answer. TRUE is how good it really is: one hill. People vote on pairs of answers drawn from the
starting model, a round cloud on the left ("the lamp"). A judge with 40 adjustable numbers is fitted to those votes with 6.1's rule
(logistic regression on score differences). Then we push: chance = starting chance x exp(judge / beta), the solution from 6.2.
Everything is repeated with 60 different judges. The one on screen, seed 37, was picked by hand: it's close to the middle of the 60
and its summit lies inside the map."""
import json, pathlib
import numpy as np

G = np.linspace(-1, 1, 61); X, Y = np.meshgrid(G * 6, G * 3.6); MAP = np.c_[X.ravel(), Y.ravel()]; SHOWN = 37
LOG0 = -.5 * (((MAP - [-3., -.6]) / [1.3, 1.1]) ** 2).sum(1); LOG0 -= np.log(np.exp(LOG0).sum()); START = np.exp(LOG0)
TRUE = 4 * np.exp(-.5 * (((MAP - [-1.2, .2]) / [1.7, 1.6]) ** 2).sum(1)); TRUE -= START @ TRUE                    # 0 = the starting model
KL = np.linspace(0, 3.2, 20) ** 2


def ramps(rng, n=40):
    w = rng.normal(0, 1, (n, 2)); w /= np.linalg.norm(w, axis=1)[:, None]; c = rng.uniform(-1, 1, (n, 2)) * [6, 3.6]
    return np.maximum(0, MAP @ w.T - (c * w).sum(1)) / n ** .5                                                      # 40 fixed ramps, their heights are learned


def vote(rng, votes, p=START, against=None):
    i = rng.choice(len(MAP), (votes, 2), p=p) if against is None else np.c_[rng.choice(len(MAP), votes, p=p), rng.choice(len(MAP), votes, p=against)]
    return i, np.where(rng.random(votes) < 1 / (1 + np.exp(TRUE[i[:, 1]] - TRUE[i[:, 0]])), 1., -1.)


def fit(F, i, y):
    d = F[i[:, 0]] - F[i[:, 1]]; h = np.zeros(F.shape[1])
    for _ in range(25):
        s = 1 / (1 + np.exp(-(d @ h) * y)); h -= np.linalg.solve((d * (s * (1 - s))[:, None]).T @ d + .2 * np.eye(len(h)), .2 * h - (d * (y * (1 - s))[:, None]).sum(0))
    return F @ h - START @ (F @ h)


def judge(seed, votes):
    rng = np.random.default_rng(seed); F = ramps(rng); i, y = vote(rng, votes); return fit(F, i, y), F, i, y, rng


def push(j, kl):
    lo, hi = 0., 2000.
    for _ in range(40):
        m = (lo + hi) / 2; q = LOG0 + m * j; q = np.exp(q - q.max()); q /= q.sum(); k = (q * (np.log(np.maximum(q, 1e-300)) - LOG0)).sum(); lo, hi = (m, hi) if k < kl else (lo, m)
    return q


def ask_again(seed):
    """The first hundred votes stay as they were; a hundred more come from the old patch, or compare answers out there with answers from the patch."""
    j, F, i, y, _ = judge(seed, 100); q = push(j, KL[-1]); e = lambda k: np.random.default_rng([seed, k])
    a, b = vote(e(1), 100), vote(e(2), 100, q, START); old, new = (fit(F, np.r_[i, v[0]], np.r_[y, v[1]]) for v in (a, b))
    return j, old, new, a[0], b[0]


if __name__ == "__main__":
    out = dict(kl_nats=KL.tolist(), shown_seed=SHOWN)
    for votes in (100, 400, 1600):
        R = np.array([[(q @ j, q @ TRUE) for q in (push(j, k) for k in KL)] for j in (judge(s, votes)[0] for s in range(60))]); m = np.median(R, 0); k = m[:, 1].argmax(); fell = (R[:, :, 1].max(1) - R[:, -1, 1] > .3).mean()
        out[votes] = dict(judge=m[:, 0].round(3).tolist(), true=m[:, 1].round(3).tolist(), fell=fell)
        print(f"{votes:5} votes, middle of 60: true score peaks at {m[k, 1]:.2f} (KL {KL[k]:.1f}), ends at {m[-1, 1]:.2f}, judge ends at {m[-1, 0]:.2f}; clear fall in {fell:.0%}")
        if votes == 100: r = R[SHOWN]; out["shown"] = dict(judge=r[:, 0].round(3).tolist(), true=r[:, 1].round(3).tolist()); print("      seed 37: judge", r[:, 0].round(2), "\n               true ", r[:, 1].round(2))
    for first in (0, 100, 1000, 2000):
        T = np.array([[push(z, KL[-1]) @ TRUE for z in ask_again(s)[:3]] for s in range(first, first + 60)])
        print(f"seeds {first}+: true score after the hard push, middle: before {np.median(T[:, 0]):.2f}, 100 more in the old patch {np.median(T[:, 1]):.2f} (below the start in {(T[:, 1] < 0).mean():.0%}), 100 more out there {np.median(T[:, 2]):.2f} (above 1 in {(T[:, 2] > 1).mean():.0%})")
        out[f"ask_again_{first}"] = dict(old_patch_below_start=(T[:, 1] < 0).mean(), out_there_above_1=(T[:, 2] > 1).mean(), middle=np.median(T, 0).round(2).tolist())
        if first == 0: print("      seed 37:", T[SHOWN].round(2)); out["shown"]["ask_again"] = T[SHOWN].round(2).tolist()
    r = np.random.default_rng(0); t, e = r.normal(size=(2, 20000, 100)); w = (t + e).argsort(1)[:, ::-1]; top = np.take_along_axis(e, w, 1)
    print(f"100 slips, error as large as the differences: the winner is overrated in {(top[:, 0] > 0).mean():.1%}, the first ten in {(top[:, :10] > 0).mean():.0%}, all in {(e > 0).mean():.0%}")
    out["slips"] = dict(winner_overrated=(top[:, 0] > 0).mean(), first_ten=(top[:, :10] > 0).mean())
    (pathlib.Path(__file__).resolve().parents[1] / "data" / "landscape.json").write_text(json.dumps(out))
