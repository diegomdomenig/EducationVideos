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


def growing(seed):
    """One draw read up to 1, 2, 3 … 512 numbers: ten running sums."""
    rng = np.random.default_rng(seed)
    q, k = rng.standard_normal(512), rng.standard_normal((KEYS, 512))
    return np.cumsum(k * q, 1)


# The draw shown on screen, picked from many: ordinary at every size, and won by a different key at 4 than at 512.
for seed in range(20000):
    c = growing(seed)
    f = {d: softmax(c[:, d - 1]).max() for d in (4, 64, 512)}
    if (abs(f[4] - averages[4]["favourite"]) < .03 and abs(f[64] - averages[64]["favourite"]) < .05 and .99 < f[512] < .9999
            and abs(softmax(c[:, 511] / np.sqrt(512)).max() - averages[512]["favourite_scaled"]) < .02
            and c[:, 3].argmax() != c[:, 511].argmax() == c[:, 63].argmax()):
        break
else:
    raise SystemExit("no such draw")


def nudge(z, by=0.2):
    """Raise the runner-up's number by a little and look at its share before and after."""
    i = int(np.argsort(z)[-2]); up = z.copy(); up[i] += by
    return {"key": i, "before": r(softmax(z)[i], 5), "after": r(softmax(up)[i], 5)}


steps = sorted({int(round(x)) for x in np.geomspace(4, 512, 60)})
grow = {"seed": seed, "nudge": nudge(c[:, 511]), "nudge_scaled": nudge(c[:, 511] / np.sqrt(512)), "steps": [{"d": d, "scores": r(c[:, d - 1], 2), "shares": r(softmax(c[:, d - 1])),
                                 "shares_scaled": r(softmax(c[:, d - 1] / np.sqrt(d)))} for d in steps]}
for d in (4, 64, 512):
    print("draw", seed, "d", d, r(c[:, d - 1], 1), r(softmax(c[:, d - 1])), r(softmax(c[:, d - 1] / np.sqrt(d))))
print(grow["nudge"], grow["nudge_scaled"], "largest |score| at 512:", r(np.abs(c[:, 511]).max(), 1))

out = {"trials": TRIALS, "keys": KEYS, "averages": averages, "growing": grow, "walks": r(c, 2)}
(pathlib.Path(__file__).resolve().parent.parent / "data").mkdir(exist_ok=True)
(pathlib.Path(__file__).resolve().parent.parent / "data" / "random_keys.json").write_text(json.dumps(out))
