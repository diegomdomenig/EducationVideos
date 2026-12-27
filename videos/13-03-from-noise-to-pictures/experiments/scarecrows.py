"""The same exact wind among pictures: eight small drawings of ours, 40 x 40 pixels. No network, no training.

whole : every pixel is steered by the whole picture. This is the perfect answer to the training exercise.
window: every pixel only sees a small square around itself and averages over the same square of the eight drawings
        (the "local score machine" of Kamb and Ganguli, arXiv:2412.20292, in its simplest form, with one fixed size).

Run:  python3 experiments/scarecrows.py [folder for a contact sheet]      (writes data/scarecrows.json)
"""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent
S, Z = 40, 16                                              # pixels, and how much larger we draw before shrinking
HATS = {"straw": (226, 178, 84), "red": (190, 62, 52), "green": (74, 120, 74), "plum": (120, 70, 120)}
COATS = {"rust": (196, 98, 52), "teal": (54, 128, 118), "plum": (134, 84, 142), "mustard": (214, 166, 60)}
LEGS = {"brown": (112, 78, 54), "grey": (122, 120, 122), "cream": (226, 208, 172), "green": (92, 122, 70)}
EIGHT = [("straw", "rust", "brown"), ("red", "teal", "grey"), ("green", "plum", "cream"), ("plum", "mustard", "green"),
         ("straw", "teal", "cream"), ("red", "mustard", "brown"), ("green", "rust", "grey"), ("plum", "plum", "brown")]


def scarecrow(hat, coat, legs):
    im = Image.new("RGB", (S * Z, S * Z), (246, 214, 168)); d = ImageDraw.Draw(im)
    p = lambda *q: [(x * Z, y * Z) for x, y in q]
    d.rectangle(p((0, 33), (40, 40)), fill=(150, 160, 84))
    d.line(p((20, 17), (20, 38)), fill=(100, 70, 46), width=2 * Z)
    c = COATS[coat]; l = LEGS[legs]; h = HATS[hat]
    d.polygon(p((15, 26), (25, 26), (26, 36), (21.2, 36), (20, 29), (18.8, 36), (14, 36)), fill=l)
    d.polygon(p((3, 15), (37, 15), (37, 20), (26, 20), (26.5, 27), (13.5, 27), (14, 20), (3, 20)), fill=c)
    d.ellipse(p((14.5, 6), (25.5, 17)), fill=(240, 206, 150))
    for x in (17.8, 22.2): d.ellipse(p((x - .7, 10.3), (x + .7, 11.9)), fill=(70, 48, 40))
    d.arc(p((17.4, 10.6), (22.6, 14.8)), 25, 155, fill=(150, 70, 50), width=Z // 2)
    if hat in ("straw", "green"): d.polygon(p((9, 8.4), (31, 8.4), (26, 6.4), (24.5, 1), (15.5, 1), (14, 6.4)), fill=h)
    else: d.polygon(p((11.5, 8.4), (28.5, 8.4), (21, 0.5)), fill=h)
    return np.asarray(im.resize((S, S), Image.LANCZOS), float) / 127.5 - 1


D = np.stack([scarecrow(*k) for k in EIGHT])


def box(a, r):
    """Sum over the square of half-width r round every pixel; past the edge there is nothing."""
    c = np.pad(a, [(0, 0), (r + 1, r), (r + 1, r)]).cumsum(1).cumsum(2); k = 2 * r + 1
    return c[:, k:, k:] - c[:, :-k, k:] - c[:, k:, :-k] + c[:, :-k, :-k]


def target(x, t, r):
    e = ((x[None] - t * D) ** 2).sum(-1)                   # 8 x S x S
    e = np.broadcast_to(e.sum((1, 2), keepdims=True), e.shape) if r is None else box(e, r)
    l = -e / (2 * (1 - t) ** 2); l = l - l.max(0); w = np.exp(l); w /= w.sum(0)
    return (w[..., None] * D).sum(0)


def fly(x, r, steps=200, keep=0):
    film = [x]
    for k in range(steps):
        t = k / steps; x = x + (target(x, t, r) - x) / (1 - t) / steps
        if keep and (k + 1) % keep == 0: film.append(x)
    return np.stack(film) if keep else x


def shares(x, t):
    """How likely each of the eight is, for a line that passes through x at time t."""
    l = -((x[None] - t * D) ** 2).sum((1, 2, 3)) / (2 * (1 - t) ** 2); w = np.exp(l - l.max()); return w / w.sum()


def closest(x):
    d = np.sqrt(((D - x) ** 2).mean((1, 2, 3))); return int(d.argmin()), float(d.min())


if __name__ == "__main__":
    rng = np.random.default_rng(1303); starts = rng.standard_normal((40, S, S, 3)); out = {}
    between = [np.sqrt(((D[i] - D[j]) ** 2).mean()) for i in range(8) for j in range(i)]
    out["smallest difference between two of our eight"] = round(float(min(between)), 3)
    one = np.stack([fly(x, None, 1) for x in starts[:5]]); out["one step: largest difference from the average drawing"] = float(abs(one - D.mean(0)).max().round(9))
    rows = [D]
    for name, r in (("whole", None), ("window 13 wide", 6), ("window 9 wide", 4), ("window 5 wide", 2), ("window 1 wide", 0)):
        e = [fly(x, r) for x in starts[:40 if r in (None, 6) else 16]]; c = [closest(x) for x in e]
        out[name] = {"runs": len(e), "copies of one of the eight (difference under 0.01)": sum(q[1] < 0.01 for q in c), "typical difference from the closest": round(float(np.median([q[1] for q in c])), 3)}
        rows.append(np.stack(e[:8]))
        if r is None: copies = [q[0] for q in c]
        if r in (4, 6): rows.append(np.stack(e[8:16]))
    every = {(h, c, l): scarecrow(h, c, l) for h in HATS for c in COATS for l in LEGS}; found = []; forty = []
    for i, x in enumerate(starts):                         # how often is a blinkered scarecrow a clean new combination?
        e = fly(x, 6); forty.append(e); k = min(every, key=lambda q: ((every[q] - e) ** 2).mean())
        if ((every[k] - e) ** 2).mean() ** .5 < 0.03 and k not in EIGHT: found.append([i, *k])
    out["window 13 wide: clean new combinations among 40"] = found
    rows.append(np.stack([starts[0], D.mean(0)] * 4))
    b = lambda a: ((np.asarray(a).clip(-1.6, 1.6) + 1.6) / 3.2 * 255 + .5).astype("u1"); film = fly(starts[4], None, keep=4)
    np.savez_compressed(HERE.parent / "data" / "scarecrows.npz", eight=b(D), mean=b(D.mean(0)), forty=b(forty), whole=b(film), window=b(fly(starts[4], 6, keep=4)), sleeves=b(fly(starts[3], 6, keep=4)), starts=b(starts), copies=np.array(copies), clean=np.array([q[0] for q in found]),
                        shares=np.array([shares(x, min(k * 4 / 200, .995)) for k, x in enumerate(film)], "f4"))
    (HERE.parent / "data" / "scarecrows.json").write_text(json.dumps(out, indent=1)); print(json.dumps(out, indent=1))
    if len(sys.argv) > 1:
        big = np.concatenate([np.concatenate(list(r), 1) for r in rows], 0)
        Image.fromarray(((big.clip(-1, 1) + 1) * 127.5).astype("uint8")).resize((big.shape[1] * 4, big.shape[0] * 4), 0).save(pathlib.Path(sys.argv[1]) / "scarecrows.png")
