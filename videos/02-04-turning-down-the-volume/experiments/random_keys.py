"""One random query, ten random keys: how much of the attention does the favourite get?   python random_keys.py
Every number is drawn from a bell curve with mean 0 and spread 1. Writes data/random_keys.json. Nothing is trained."""
import json, pathlib
import numpy as np

TRIALS, KEYS, DIMS = 10_000, 10, (4, 16, 64, 256, 512, 1024, 4096)


def softmax(z):
    e = np.exp(z - z.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)


def r(x, n=3):
    return np.round(np.asarray(x, float), n).tolist()


def draw(rng, d, n):
    """n sets of ten scores, with a fresh query and ten fresh keys each time."""
    out = []
    for start in range(0, n, 200):
        m = min(200, n - start)
        q, k = rng.standard_normal((m, d)), rng.standard_normal((m, KEYS, d))
        out.append(np.einsum("nkd,nd->nk", k, q))
    return np.concatenate(out)


averages = {}
for d in DIMS:
    s = draw(np.random.default_rng(d), d, TRIALS)
    f, fs = softmax(s).max(1), softmax(s / np.sqrt(d)).max(1)
    top = np.sort(s, 1)
    averages[d] = {"score_spread": r(s.std(), 2), "gap_first_second": r((top[:, -1] - top[:, -2]).mean(), 2),
                   "favourite": r(f.mean()), "favourite_middle": r(np.median(f), 5), "favourite_scaled": r(fs.mean()),
                   "above_90": r((f > .9).mean()), "above_99": r((f > .99).mean()),
                   # f * (1 - f): how much the favourite's share moves when its score is nudged
                   "slope": r((f * (1 - f)).mean(), 4), "slope_middle": r(np.median(f * (1 - f)), 6),
                   "slope_scaled": r((fs * (1 - fs)).mean(), 4)}
    print(d, averages[d])


def lists(seed):
    rng = np.random.default_rng(seed); return rng.standard_normal(512), rng.standard_normal((KEYS, 512))


def growing(seed):
    """One draw read up to 1, 2, 3 … 512 numbers: ten running sums."""
    q, k = lists(seed); return np.cumsum(k * q, 1)


# The draw shown on screen, picked from many: ordinary at every size, won by a different key at 4 than at 512, with one leader from 64 on and a fan
# about as wide as the square-root rule says.
def good(c):
    f = {d: softmax(c[:, d - 1]).max() for d in (4, 64, 512)}; lead = c.argmax(0); width = {d: np.sqrt((c[:, d - 1] ** 2).mean() / d) for d in (64, 512)}
    return (abs(f[4] - averages[4]["favourite"]) < .03 and abs(f[64] - averages[64]["favourite"]) < .06 and f[512] > .99
            and abs(softmax(c[:, 511] / np.sqrt(512)).max() - averages[512]["favourite_scaled"]) < .04
            and lead[3] != lead[511] and (lead[63:] == lead[511]).all() and all(.8 < w < 1.2 for w in width.values()))


seed = 18051; c = growing(seed); print("seed passes:", good(c), "| spread / sqrt(d):", [r(np.sqrt((c[:, d - 1] ** 2).mean() / d), 2) for d in (4, 64, 512)])


def nudge(z, by=0.2):
    """Raise the runner-up's number by a little and look at its share before and after."""
    i = int(np.argsort(z)[-2]); up = z.copy(); up[i] += by
    return {"key": i, "before": r(softmax(z)[i], 5), "after": r(softmax(up)[i], 5)}


steps = sorted({int(round(x)) for x in np.geomspace(4, 512, 60)})
grow = {"seed": seed, "nudge": nudge(c[:, 511]), "nudge_scaled": nudge(c[:, 511] / np.sqrt(512)), "steps": [{"d": d, "scores": r(c[:, d - 1], 2), "shares": r(softmax(c[:, d - 1])),
                                 "shares_scaled": r(softmax(c[:, d - 1] / np.sqrt(d)))} for d in steps]}
for d in (4, 64, 512):
    print("draw", seed, "d", d, r(c[:, d - 1], 1), r(softmax(c[:, d - 1])), r(softmax(c[:, d - 1] / np.sqrt(d))))
print("outside sqrt(d) at 512:", int((np.abs(c[:, 511]) > 512 ** .5).sum()), "of 10; share of points outside:", r((np.abs(c) > np.sqrt(np.arange(1, 513))).mean(), 2))
print(grow["nudge"], grow["nudge_scaled"], "largest |score| at 512:", r(np.abs(c[:, 511]).max(), 1))

# Three hundred single runs, for the thin lines behind the average.
rng = np.random.default_rng(2); lengths = sorted({int(round(x)) for x in np.geomspace(4, 4096, 31)}); runs = []
for _ in range(300):
    q, k = rng.standard_normal(4096), rng.standard_normal((KEYS, 4096)); z = np.cumsum(k * q, 1); runs.append(r(softmax(z[:, np.array(lengths) - 1].T).max(1)))

out = {"trials": TRIALS, "keys": KEYS, "averages": averages, "growing": grow, "walks": r(c, 2), "query": r(lists(seed)[0], 2), "key_lists": r(lists(seed)[1], 2), "runs": {"lengths": lengths, "favourite": runs}}
(pathlib.Path(__file__).resolve().parent.parent / "data").mkdir(exist_ok=True)
(pathlib.Path(__file__).resolve().parent.parent / "data" / "random_keys.json").write_text(json.dumps(out))
