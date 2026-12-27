"""Paint the night country once: data/country.jpg (48 x 48 units), data/town.jpg (its middle, 10 x 10 units) and data/places.json.   python experiments/land.py
Everything here is invented, from a fixed seed. The lamps are not in the pictures: the scenes add them, so that they can be lit one by one."""
import json, pathlib
import numpy as np, cairo
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
D = pathlib.Path(__file__).resolve().parents[1] / "data"; rng = np.random.default_rng(1201); hexc = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)


def noise(n, seed, slope=1.7, lo=1.5):
    r = np.random.default_rng(seed).normal(0, 1, (n, n)).astype(np.float32); f = np.hypot(np.fft.fftfreq(n)[:, None] * n, np.fft.rfftfreq(n)[None] * n); f[0, 0] = 1; z = np.fft.irfft2(np.fft.rfft2(r) * np.where(f < lo, 0, 1) * f ** -slope, (n, n)); return ((z - z.mean()) / z.std()).astype(np.float32)


def big(a, n): return np.asarray(Image.fromarray(a).resize((n, n), Image.BICUBIC))


# ---------------------------------------------------------------- where things are
def edge(a): return 2.35 + .28 * np.sin(2 * a + .6) + .20 * np.sin(3 * a + 2) + .10 * np.sin(7 * a)
def spread(n, box, gap, ok, tries=60000):
    out = []; tree = {}
    for p in rng.uniform(-box, box, (tries, 2)):
        if not ok(p): continue
        k = tuple(np.floor(p / gap).astype(int))
        if any(np.hypot(*(p - q)) < gap for i in (-1, 0, 1) for j in (-1, 0, 1) for q in tree.get((k[0] + i, k[1] + j), ())): continue
        out.append(p); tree.setdefault(k, []).append(p)
        if len(out) >= n: break
    return np.array(out)
inside = lambda p, m=0.: np.hypot(*p) < edge(np.arctan2(p[1], p[0])) + m
villages = spread(46, 21, 3.3, lambda p: np.hypot(*p) > 4.6)
boxes = spread(32, 9.6, 1.5, lambda p: 4.0 < np.hypot(p[0] / 1.15, p[1] - 1.2) < 8.4 and p[1] > -5.2 and np.min(np.hypot(*(villages - p).T)) > .95 and not inside(p, .8))
SQ = np.array([0., 0.])                                                                 # the square in front of the cinema stays free
roads = []
for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) + .25: r = np.linspace(.35, 3.2, 40); th = a + .30 * np.sin(r * 1.7 + a * 3); roads.append(np.column_stack([r * np.cos(th), r * np.sin(th)]))
for r0 in (.75, 1.3, 1.85): th = np.linspace(0, 2 * np.pi, 140); r = r0 * edge(th) / 2.35 * (1 + .05 * np.sin(5 * th + r0 * 9)); roads.append(np.column_stack([r * np.cos(th), r * np.sin(th)]))
street = np.concatenate(roads); near = cKDTree(street)
houses = spread(1500, 3.2, .098, lambda p: inside(p) and np.hypot(*(p - SQ)) > .42 and .062 < near.query(p)[0] < .30, 160000)
extra = spread(260, 3.4, .16, lambda p: inside(p, .55) and not inside(p, .02) and rng.random() < .5)
lamps = [p for r in roads for p in r[::3] + rng.normal(0, .012, r[::3].shape)] ; lamps = np.array([p for p in lamps if inside(p, .05)]); more = spread(420, 2.9, .10, lambda p: inside(p) and np.hypot(*p) > .3 and near.query(p)[0] < .4)
lamps = np.concatenate([lamps, more]); lamps = lamps[np.argsort(np.hypot(*lamps.T) + rng.uniform(0, .5, len(lamps)))]
later = spread(700, 7.5, .17, lambda p: not inside(p, .1) and np.hypot(*p) < 4.2 + 1.7 * np.sin(3 * np.arctan2(p[1], p[0]) + 1) and rng.random() < .6); later = later[np.argsort(np.hypot(*later.T))]


def lane(p, q, k):
    t = np.linspace(0, 1, 30); n = np.array([-(q - p)[1], (q - p)[0]]); return p + (q - p) * t[:, None] + n * (np.sin(np.pi * t) * .13 * np.sin(k * 2.3) + np.sin(3 * np.pi * t) * .035 * np.cos(k))[:, None]
order = np.argsort(np.hypot(*villages.T)); lanes, done = [], [np.array(r[-1]) for r in roads[:8]]
for k, i in enumerate(order):
    v = villages[i]; j = int(np.argmin([np.hypot(*(v - d)) for d in done])); lanes.append(lane(done[j], v, k)); done.append(v)
    if k % 3 == 0 and k: w = villages[order[k - 1]]; lanes.append(lane(w, v, k + 50)) if np.hypot(*(w - v)) < 7 else None
allroad = cKDTree(np.concatenate(lanes))


# ---------------------------------------------------------------- the ground
def ground(n, half, cx=0., cy=0.):
    x = (np.arange(n, dtype=np.float32) + .5) / n * 2 * half - half; X, Y = np.meshgrid(x + cx, -x + cy); N = 1024; full = 24.
    def look(a):
        u, v = (X + full) / (2 * full) * (N - 1), (full - Y) / (2 * full) * (N - 1); from scipy.ndimage import map_coordinates; return map_coordinates(a, [v, u], order=1, mode="nearest").astype(np.float32)
    h = look(gaussian_filter(noise(N, 5, 2.0, 2.5), 2)); wood = look(noise(N, 9, 1.25, 5)); seeds = np.random.default_rng(3).uniform(-25, 25, (2600, 2)).astype(np.float32); T = cKDTree(seeds); wx, wy = X + .12 * np.sin(Y * 2.1), Y + .12 * np.sin(X * 1.7)
    d = np.empty((n, n, 2), np.float32); who = np.empty((n, n), np.int32)
    for i in range(0, n, 256): q, w = T.query(np.stack([wx[i:i + 256], wy[i:i + 256]], -1).reshape(-1, 2), 2); d[i:i + 256] = q.reshape(-1, n, 2); who[i:i + 256] = w[:, 0].reshape(-1, n)
    r = np.random.default_rng(8); pal = np.stack([hexc(c) for c in ("#4A6152", "#566B4F", "#6B6A4C", "#3F5A57", "#5C5F4A", "#486A5C", "#75694A")]); tint = (pal[r.integers(0, 7, 2600)] * .55 + pal.mean(0) * .45) * r.uniform(.88, 1.10, (2600, 1)).astype(np.float32); ang = r.uniform(0, 3.14, 2600).astype(np.float32)
    c = tint[who]; fur = np.sin((X * np.cos(ang[who]) + Y * np.sin(ang[who])) * 42); c *= (1 + .07 * fur)[..., None]; hedge = np.exp(-((d[..., 1] - d[..., 0]) / .045) ** 2); c *= (1 - .55 * hedge)[..., None]
    px = 2 * half / n; gy, gx = np.gradient(h, px); shade = 1 + np.clip(-.55 * gx + .60 * gy, -.42, .55) * .75
    can = look(noise(N, 21, .2, 60)) if n > 2500 else noise(n, 22, .2, 40); trees = 1 / (1 + np.exp(-(wood - .95) * 14)); trees = np.maximum(trees, hedge * (look(noise(N, 31, .6, 30)) > .3)); c = c * (1 - trees[..., None]) + hexc("#2C4438") * (1 + .30 * np.clip(can, -1, 1.6))[..., None] * trees[..., None]
    lake = 1 / (1 + np.exp(-(-h - 1.55) * 16)); c = c * (1 - lake[..., None]) + (hexc("#6B7F82") * (1 + .05 * np.sin(Y * 9 + 2 * np.sin(X * 1.3)))[..., None]) * lake[..., None]; c *= (shade * (1 - lake) + lake)[..., None]
    a = np.arctan2(Y, X); out = np.hypot(X, Y) - edge(a); t = 1 / (1 + np.exp(np.clip(out * 9, -40, 40))); c = c * (1 - t[..., None]) + hexc("#4C4A48") * t[..., None]; return np.clip(c, 0, 1)


def draw(img, half):
    n = len(img); buf = np.zeros((n, n, 4), np.uint8); buf[..., :3] = (img[..., ::-1] * 255).astype(np.uint8); buf[..., 3] = 255; s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, n, n); c = cairo.Context(s); c.scale(n / 2 / half, -n / 2 / half); c.translate(half, -half); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def path(p, col, w, a=1.): c.set_source_rgba(*map(float, col), a); c.set_line_width(w); c.new_path(); [c.line_to(*q) for q in p]; c.stroke()
    for l in lanes: path(l, hexc("#2B3532"), .20, .7)
    for l in lanes: path(l, hexc("#A79E80"), .11, 1)
    for l in roads: path(l, hexc("#857B68"), .10)
    c.set_source_rgba(*map(float, hexc("#8E8470")), 1); c.arc(0, 0, .40, 0, 7); c.fill(); r = np.random.default_rng(6)
    def house(p, ang, w, d, tone):
        u, v = np.array([np.cos(ang), np.sin(ang)]), np.array([-np.sin(ang), np.cos(ang)]); a, b, e, f = p - u * w - v * d, p + u * w - v * d, p + u * w + v * d, p - u * w + v * d; m, q = p - u * w, p + u * w; sh = np.array([.035, -.035])
        def poly(pts, col, al=1.): c.set_source_rgba(*map(float, np.clip(col, 0, 1)), al); c.new_path(); [c.line_to(*z) for z in pts]; c.close_path(); c.fill()
        poly([z + sh for z in (a, b, e, f)], np.array([.06, .07, .09]), .6); l = np.array([-.6, .8]); poly([m, q, e, f], tone * (1. + .28 * (v @ l))); poly([a, b, q, m], tone * (1. - .28 * (v @ l)))
    tones = [hexc(x) for x in ("#8A6A56", "#7A6E6A", "#9A7A5A", "#6E6660", "#84594C")]
    for p in np.concatenate([houses, extra]):
        k = near.query(p)[1]; t = street[min(k + 1, len(street) - 1)] - street[max(k - 1, 0)]; t = t if np.hypot(*t) < .4 else np.array([1, .3]); house(p, np.arctan2(t[1], t[0]) + r.normal(0, .06), r.uniform(.034, .052), r.uniform(.026, .036), tones[r.integers(5)] * r.uniform(.85, 1.1))
    for i, v in enumerate(villages):
        for k in range(9 + i % 7): a, z = r.uniform(0, 6.28), .24 + .20 * k ** .62; house(v + np.array([np.cos(a), np.sin(a) * .9]) * z * 1.25, r.uniform(0, 3.1), r.uniform(.10, .15), r.uniform(.07, .095), tones[r.integers(5)] * 1.05)
    s.flush(); return Image.fromarray(buf[..., 2::-1].copy())


if __name__ == "__main__":
    draw(ground(3072, 24.), 24.).save(D / "country.jpg", quality=90); draw(ground(2048, 5.), 5.).save(D / "town.jpg", quality=90)
    f = lambda a: np.round(np.asarray(a), 3).tolist(); json.dump(dict(lamps=f(lamps), later=f(later), villages=f(villages), boxes=f(boxes), lanes=[f(l) for l in lanes], order=order.tolist()), open(D / "places.json", "w")); print(len(houses), len(lamps), len(later), len(villages), len(boxes), [(p.name, p.stat().st_size // 1024) for p in D.iterdir()])
