"""The hand of 9.1: a hand of warm light that comes from outside the frame, stamps a tile and leaves. Made to be copied: it needs only tools/style.py.

    from hand import *
    hand(c, px, (x, y), base=(15, -5.5), pose="press", a=1.)

c        a cairo context in frame units, y upwards. px: pixels per unit (on a zoomed picture, times the zoom)
(x, y)   where the fingertips are. base: where the arm comes from, a point outside the frame. The arm always points from there to the fingertips
pose     "press" (fingers together, lays a tile down), "rest" (relaxed), "open" (fingers spread, palm to the viewer: stop, or "Allow?"), or a pair of names and a share, ("rest", "open", .4)
k        size. 1 is a hand about 2.1 units long; the films use 1.25
heat     0 leaves only a dark outline with a warm edge, for the shadow in scene 1
grip(u)  a share from 0 to 1 to (way, lift): one calm movement in, a stamp, and out

It's drawn as a height field of round cones, so that knuckles and gaps between the fingers get their own light. About 0.1 to 0.2 s for one hand at 1080p.
"""
import numpy as np, cairo
from scipy.ndimage import gaussian_filter

# every finger: where it begins on the palm, its length, its thickness, its direction (degrees), the share to which it's stretched out
_BASE = dict(index=(.99, .345), middle=(1.06, .115), ring=(1.00, -.125), little=(.87, -.345)); _LONG = dict(index=.80, middle=.88, ring=.82, little=.64); _THICK = dict(index=.128, middle=.133, ring=.126, little=.108)
POSES = dict(press=dict(index=(2, .95), middle=(0, .97), ring=(-3, .95), little=(-8, .93), thumb=(38, 17, .96)),
             rest=dict(index=(7, .86), middle=(1, .90), ring=(-5, .88), little=(-13, .86), thumb=(50, 28, .95)),
             open=dict(index=(13, 1.), middle=(2, 1.03), ring=(-9, 1.), little=(-23, 1.), thumb=(62, 44, 1.08)))


def _pose(p):
    if isinstance(p, str): return POSES[p]
    a, b, t = POSES[p[0]], POSES[p[1]], p[2]; return {f: tuple(x + (y - x) * t for x, y in zip(a[f], b[f])) for f in a}


def _bones(p, arm):
    """(x0, y0, r0, x1, y1, r1) for every round cone, with the wrist at (0, 0) and the fingers towards +x."""
    B = [(-arm, 0, .43, -.5, 0, .29), (-.5, 0, .29, .02, 0, .265)]                       # arm and wrist
    for f, r in (("index", .19), ("middle", .19), ("ring", .18), ("little", .165)): B.append((.16, _BASE[f][1] * .52, .235, _BASE[f][0] - .06, _BASE[f][1] * .93, r))
    ends, nails = [], []
    for f in ("little", "ring", "index", "middle"):
        d, s = p[f]; x, y = _BASE[f]; L, r = _LONG[f] * s, _THICK[f]; t = np.radians(d); bend = np.radians(-2.5 if f in ("index", "middle") else 2.5)
        for share, r0, r1 in ((.44, 1.06, .97), (.31, .99, .90), (.25, .91, .80)): nx, ny = x + L * share * np.cos(t), y + L * share * np.sin(t); B.append((x, y, r * r0, nx, ny, r * r1)); x, y = nx, ny; t += bend
        ends.append((x, y)); nails.append((x, y, t, r))
    a, b, s = p["thumb"]; x, y = .22, .24; X = [(x, y, .235)]
    for d, l, r in ((a, .46, .165), ((a + b) / 2, .34, .142), (b, .27, .118)): x, y = x + l * s * np.cos(np.radians(d)), y + l * s * np.sin(np.radians(d)); X.append((x, y, r))
    B += [(*u, *v) for u, v in zip(X, X[1:])]; nails.append((x, y, np.radians(b), .125)); return B, ends, nails


_COL = np.array([[.58, .31, .11], [.93, .60, .25], [1., .80, .47], [1., .93, .73], [1., .99, .95]]); _AT = [0., .30, .55, .80, 1.]


def _melt(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b + (a - b) * h + k * h * (1 - h)
def _haze(m, s):
    n = max(1, int(s / 4)); H, W = m.shape; q = np.pad(m, ((0, -H % n), (0, -W % n))); q = q.reshape(q.shape[0] // n, n, -1, n).mean((1, 3)); q = gaussian_filter(q, s / n, truncate=2.8)
    if n == 1: return q[:H, :W]
    f = lambda L, M: np.clip((np.arange(L) + .5) / n - .5, 0, M - 1.001); y, x = f(H, q.shape[0]), f(W, q.shape[1]); i, j = y.astype(int), x.astype(int); v, u = (y - i)[:, None], (x - j)[None]; i1, j1 = np.minimum(i + 1, q.shape[0] - 1), np.minimum(j + 1, q.shape[1] - 1)
    return ((q[i][:, j] * (1 - u) + q[i][:, j1] * u) * (1 - v) + (q[i1][:, j] * (1 - u) + q[i1][:, j1] * u) * v).astype(np.float32)


def hand(c, px, at, base=(15., -5.5), pose="press", a=1., k=1.25, heat=1., flip=False, palm=0., arm=6.):
    if a < .01: return
    B, ends, nails = _bones(_pose(pose), arm); tip = np.array(ends[-1]); at, base = np.array(at, float), np.array(base, float); d = at - base; far = np.hypot(*d); th = np.arctan2(d[1], d[0]); s = -1. if flip else 1.
    e = np.array([np.cos(th), np.sin(th)]); n = np.array([-e[1], e[0]]) * s; o = at - k * (tip[0] * e + tip[1] * n)                          # o: the wrist in the frame
    # only the part of the frame that the hand covers, at half the resolution
    z = px * .5; ux0, uy0, ux1, uy1 = c.clip_extents(); pts = np.array([[b[0], b[1]] for b in B] + [[b[3], b[4]] for b in B]); P = o + k * (pts[:, :1] * e + pts[:, 1:] * n); m = .85 * k
    x0, x1, y0, y1 = max(P[:, 0].min() - m, ux0 - .1), min(P[:, 0].max() + m, ux1 + .1), max(P[:, 1].min() - m, uy0 - .1), min(P[:, 1].max() + m, uy1 + .1)
    if x1 - x0 < .05 or y1 - y0 < .05: return
    W, H = int((x1 - x0) * z) + 1, int((y1 - y0) * z) + 1; xs, ys = (x0 + (np.arange(W, dtype=np.float32) + .5) / z - o[0]) / k, (y1 - (np.arange(H, dtype=np.float32) + .5) / z - o[1]) / k; U, V = (xs[None] * e[0] + ys[:, None] * e[1]).astype(np.float32), (xs[None] * n[0] + ys[:, None] * n[1]).astype(np.float32)

    def field(cones, soft=False):
        """How thick the hand is here, squared: r^2 - q^2, the largest of all cones. Each is worked out only where it can matter."""
        f = np.full((H, W), -.25, np.float32)
        for ax, ay, r0, bx, by, r1 in cones:
            q = np.array([[ax, ay], [bx, by]]); g = q[:, :1] * e + q[:, 1:] * n; R = max(r0, r1) + .16; i0, i1 = int((ys[0] - g[:, 1].max() - R) * k * z), int((ys[0] - g[:, 1].min() + R) * k * z) + 2; j0, j1 = int((g[:, 0].min() - R - xs[0]) * k * z), int((g[:, 0].max() + R - xs[0]) * k * z) + 2; i0, j0 = max(i0, 0), max(j0, 0)
            if i1 <= i0 or j1 <= j0 or i0 >= H or j0 >= W: continue
            w = (slice(i0, i1), slice(j0, j1)); u, v = U[w] - ax, V[w] - ay; vx, vy = bx - ax, by - ay; t = np.clip((u * vx + v * vy) / (vx * vx + vy * vy), 0, 1); r = r0 + (r1 - r0) * t; h = r * r - (u - t * vx) ** 2 - (v - t * vy) ** 2; f[w] = _melt(f[w], h, .016) if soft else np.maximum(f[w], h)
        return f
    body = field(B[:6], True); h2 = body
    for i in range(6, len(B), 3): h2 = np.maximum(h2, _melt(body, field(B[i:i + 3]), .022))                                     # every finger melts into the back of the hand, but not into its neighbour
    gy, gx = np.gradient(h2, 1 / (z * k)); near = -h2 / np.maximum(np.hypot(gx, gy), .12); hgt = gaussian_filter(np.sqrt(np.maximum(h2, 0)), .016 * k * z); gy, gx = np.gradient(hgt, 1 / (z * k)); gy = -gy; nz = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); lit = np.clip((-.36 * gx + .55 * gy + .80) * nz, 0, 1.1)
    edge = 1 - np.clip(-near / .06, 0, 1); tone = .16 + .66 * lit + .30 * edge ** 2
    for x, y, t, r in nails:
        u, v = (U - x + .03 * np.cos(t)) * np.cos(t) + (V - y + .03 * np.sin(t)) * np.sin(t), -(U - x) * np.sin(t) + (V - y) * np.cos(t); q = (u / (.82 * r)) ** 2 + (v / (.56 * r)) ** 2; tone = tone + (1 - palm) * .10 * np.clip((1.15 - q) * 4, 0, 1)
    if palm > .01:                                                                                                                                  # three lines in the palm
        for pts_ in ([(.93, .30), (.70, .12), (.62, -.10), (.68, -.42)], [(.60, .42), (.55, .14), (.42, -.12), (.30, -.38)], [(.62, .40), (.42, .28), (.24, .10), (.10, .06)]):
            t = np.linspace(0, 1, 40)[:, None]; b0, b1, b2, b3 = np.array(pts_, float); L = (1 - t) ** 3 * b0 + 3 * (1 - t) ** 2 * t * b1 + 3 * (1 - t) * t * t * b2 + t ** 3 * b3; q = np.sqrt(-field([(u, v, 0., u2, v2, 0.) for (u, v), (u2, v2) in zip(L[::3], L[3::3])])); tone = tone - palm * .15 * np.exp(-(q / .024) ** 2)
    tone = np.clip(tone, 0, 1); col = np.stack([np.interp(tone, _AT, _COL[:, j]) for j in range(3)], -1); mask = np.clip(.5 - near * k * z, 0, 1); fade = np.clip((U + arm) / (arm * .8), 0, 1) ** .8; mask = mask * fade
    halo = _haze(mask, .34 * k * z) * .50 + _haze(mask, .11 * k * z) * .30
    if heat < 1: col = col * heat + np.array([.055, .05, .06]) * (1 - heat) + (np.array([1., .72, .38]) * ((1 - np.clip(-near / .05, 0, 1)) ** 2)[..., None]) * (1 - heat) * .8
    out = np.empty((H, W, 4), np.uint8); warm = np.array([1., .66, .30]); al = mask + (1 - mask) * halo; rgb_ = col * mask[..., None] + warm * ((1 - mask) * halo)[..., None]; out[..., :3] = np.clip(rgb_[..., ::-1], 0, 1) * 255; out[..., 3] = np.clip(al, 0, 1) * 255; out[..., :3] = np.minimum(out[..., :3], out[..., 3:])
    out = np.ascontiguousarray(out); f = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, W, H); c.save(); c.translate(x0, y1); c.scale(1 / z, -1 / z); c.set_source_surface(f, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint_with_alpha(float(np.clip(a, 0, 1))); c.restore()


def smooth(a, b, t): x = float(np.clip((t - a) / (b - a), 0, 1)); return x * x * x * (x * (6 * x - 15) + 10)
def grip(u, there=.42, back=.62):
    """One visit of the hand, u from 0 to 1. way: 0 outside, 1 there. lift: how far the fingers are above the strip (1 at first, 0 while they press)."""
    return smooth(0, there, u) * (1 - smooth(back, 1, u)), 1 - smooth(there * .72, there, u) * (1 - smooth(back, back + .12, u))
