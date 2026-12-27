"""The exact wind of 13.3, worked out from a formula. Nothing is trained and nothing is downloaded.

Training pairs: a start x0 drawn from a round cloud of noise, a target d drawn from the training points,
and the straight line x_t = (1 - t) x0 + t d. The arrow asked for at x_t is d - x0. The answer with the smallest
squared error is the average arrow over all lines through that place, and it can be written down:
    weight of d  =  softmax over d of  -|x - t d|^2 / (2 (1 - t)^2)
    wind(x, t)   =  (weighted average of the d  -  x) / (1 - t)

Run:  python3 experiments/wind.py      (a few seconds; writes data/wind.json)
"""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
rng = np.random.default_rng(1303)


def average_target(x, t, D):
    """Weighted average of the training points D, seen from the places x at time t."""
    logit = (t * (x @ D.T) - t * t * (D ** 2).sum(1) / 2) / (1 - t) ** 2          # -|x - t d|^2 / 2 (1 - t)^2 without the part all d share
    logit -= logit.max(1, keepdims=True)
    w = np.exp(logit); w /= w.sum(1, keepdims=True)
    return w @ D, w


GH, GW = np.polynomial.hermite_e.hermegauss(9); GW = GW / GW.sum()


def blurred_target(x, t, D, s):
    """The same for a wind that is blurred: averaged over a soft round neighbourhood of width s."""
    if not s: return average_target(x, t, D)[0]
    return sum(a * b * (average_target(x + s * np.array([u, v]), t, D)[0] - s * np.array([u, v])) for u, a in zip(GH, GW) for v, b in zip(GH, GW))


def fly(x, D, steps, blur=0.0, keep=False):
    """Follow the wind from t = 0 to 1 in equal steps. The last step lands on the average target itself."""
    path = [x]
    for k in range(steps):
        t = k / steps
        x = x + (blurred_target(x, t, D, blur) - x) / (1 - t) / steps
        if keep: path.append(x)
    return np.array(path) if keep else x


def spiral(n, turns=2.25, size=2.0):
    """n daisies at equal distances along a spiral."""
    s = np.linspace(0, 1, 20001); r = size * (0.12 + 0.88 * s); a = 2 * np.pi * turns * s
    c = np.stack([r * np.cos(a), r * np.sin(a)], 1)
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]
    return np.stack([np.interp(np.linspace(0, L[-1], n), L, c[:, i]) for i in (0, 1)], 1), c


def nearest(x, D): return np.sqrt(((x[:, None] - D[None]) ** 2).sum(-1).min(1))


if __name__ == "__main__":
    out = {}
    D, curve = spiral(120); gap = np.linalg.norm(D[1] - D[0])
    x0 = rng.standard_normal((4000, 2))
    out["daisies"], out["seeds"], out["gap between neighbouring daisies"] = len(D), len(x0), round(float(gap), 3)
    for steps in (1, 2, 4, 8, 16, 50, 200):
        e = fly(x0, D, steps); d = nearest(e, D)
        out[f"{steps} steps"] = {"share within a tenth of a gap of a daisy": round(float((d < 0.1 * gap).mean()), 4),
                                 "typical distance to nearest daisy, in gaps": round(float(np.median(d) / gap), 4),
                                 "different landing places": len(np.unique(e.round(3), axis=0))}
    end = fly(x0, D, 200); idx = ((end[:, None] - D[None]) ** 2).sum(-1).argmin(1)
    out["daisies that got at least one seed"] = int(len(np.unique(idx)))
    out["seeds per daisy, least and most"] = [int(np.bincount(idx, minlength=len(D)).min()), int(np.bincount(idx, minlength=len(D)).max())]
    out["one step: where everything lands"] = fly(x0, D, 1).mean(0).round(3).tolist()
    out["middle of all daisies"] = D.mean(0).round(3).tolist()
    paths = dict(exact=fly(x0, D, 200, keep=True)[::4])
    for blur in (0.1, 0.4):
        p = fly(x0, D, 100, blur, keep=True); e = p[-1]; paths[f"blur{int(blur * 10)}"] = p[::2]
        out[f"blurred wind, width {blur}"] = {"within a tenth of a gap of a daisy": round(float((nearest(e, D) < 0.1 * gap).mean()), 3),
            "within half a gap of the curve": round(float((nearest(e, curve[::40]) < 0.5 * gap).mean()), 3)}
    # Two daisies, one above and one below, at heights +1 and -1; a seed halfway through its trip
    two = np.array([[2.0, 1.0], [2.0, -1.0]])
    for h in (0.0, 0.25, 0.5):
        w = average_target(np.array([[1.0, h]]), 0.5, two)[1][0]
        out[f"two daisies, halfway, height {h}"] = w.round(3).tolist()
    # The same by drawing lines, as a check on the formula
    n = 4_000_000; d = rng.choice([1.0, -1.0], n); y = 0.5 * rng.standard_normal(n) + 0.5 * d
    out["the same by drawing four million lines, height 0.25"] = round(float((d[abs(y - 0.25) < 0.01] > 0).mean()), 3)
    np.savez_compressed(HERE.parent / "data" / "paths.npz", daisies=D.astype("f4"), curve=curve[::40].astype("f4"), **{k: p.astype("f2") for k, p in paths.items()})      # the film flies these
    (HERE.parent / "data" / "wind.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
