"""Pieces shared by the scenes of 10.10. The painted frames (Canvas, Pen) are 4.4's, the suitcase and the packer are 1.7's.

    water(g, pts, half, t)   a stretch of river along a line, with its own width at every point. Everything blue is made of it
    PICS, total(n), blend    drawings that floors pour in, and what's left of them when n of them are added up (an average, so every new one makes the others fainter)
    picture(g, img, x, y, s) one drawing in shades of the river
    axis(u)                  the tower stands upright at u = 1 and lies on its side, as a line of words, at u = 0
    tank                     water in glass, for sums and scores
The channels' water in scene 4 comes from data/mixing.json, the shares and strengths from data/lookback.json.
"""
import json, pathlib, re, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, name):
    """Another video's kit, unchanged on disk. It finds our word times; other data files it may want are left out."""
    f = HERE.parents[1] / folder / "scenes" / "kit.py"; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(re.sub(r'json\.loads\(\(DATA / "(?!word_times)\w+\.json"\)\.read_text\(\)\)', "{}", f.read_text()), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "chefkit")
from chefkit import *
_k = borrow("01-07-the-suitcase-problem", "casekit"); Case, packer = _k.Case, _k.packer
HERE = pathlib.Path(__file__).resolve().parent; import cairo
MIX, BACK = (json.loads((DATA / f"{n}.json").read_text()) for n in ("mixing", "lookback"))
ORANGE_ = "#FF9F43"; FOAM = "#B9D7FF"; C |= {k: rgb(v) for k, v in dict(deep="#123A80", mid="#2563C9", bed="#0D1424", stone="#2B3140", orange=ORANGE_, slab="#222838", wall="#171C28").items()}
W4 = np.array(MIX["first_free"]); rnd = lambda k, n: np.random.default_rng(k).random(n); lerp = lambda a, b, u: a + (b - a) * u


# ------------------------------------------------------------------ water
def smoothline(pts, m=40):
    """Points along a soft curve through a few given ones."""
    from scipy.interpolate import PchipInterpolator
    p = np.array(pts, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T) + 1e-6)]; u = np.linspace(0, s[-1], m); return np.column_stack([PchipInterpolator(s, p[:, 0])(u), PchipInterpolator(s, p[:, 1])(u)])


def water(g, pts, half, t, a=1., k=0, flow=1., lamp=.35, body=None, edge=None, glint=1., cut=(0, 0)):
    """pts run downstream. half: half the width at every point. cut: how many points at each end have no bank, where a stream meets another."""
    pts = np.asarray(pts, float); n = len(pts)
    if a < .01 or n < 2: return
    half = np.broadcast_to(np.asarray(half, float), (n,)); d = np.gradient(pts, axis=0); d /= np.hypot(*d.T)[:, None] + 1e-9; nor = np.column_stack([-d[:, 1], d[:, 0]]); L, R_ = pts + nor * half[:, None], pts - nor * half[:, None]
    col = C["mid"] if body is None else body; ws = float(half.mean()); g.poly(np.vstack([L, R_[::-1]]), col * .62, a, lamp)
    if ws > .06:
        for f, br in ((.90, .74), (.76, .86), (.58, .97), (.36, 1.08)): m_ = half[:, None] * f * (1 + .05 * np.sin(np.arange(n) * .55 - t * 1.8 * flow + 9 * f))[:, None]; g.poly(np.vstack([pts + nor * m_, (pts - nor * m_)[::-1]]), np.minimum(col * br, 1), a * .85)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; long = s[-1]; m = int(np.clip(ws * 14, 2, 30)); f0 = np.linspace(-.82, .82, m); r = rnd(k + 7, m * 3); dash = 1.1
    for j, f in enumerate(f0):          # long light and dark threads that drift downstream
        for q in range(max(1, int(long / 2.6))):
            c = ((r[j] + q / max(1, int(long / 2.6)) + t * .16 * flow * (1 - .45 * f * f) * 2.6 / max(long, 2.6) * 2) % 1.15 - .07) * long; at = np.linspace(c - dash / 2, c + dash / 2, 8)
            if at[-1] < 0 or at[0] > long: continue
            at = np.clip(at, 0, long); x, y = np.interp(at, s, pts[:, 0]), np.interp(at, s, pts[:, 1]); h = np.interp(at, s, half); nx, ny = np.interp(at, s, nor[:, 0]), np.interp(at, s, nor[:, 1]); o = f + .06 * np.sin(at * 2.2 + t * 1.6 + r[m + j] * 9)
            g.line(list(zip(x + nx * h * o, y + ny * h * o)), C["foam"] if j % 3 else C["deep"], max(.012, min(.045, ws * .07)), a * (.34 if j % 3 else .5))
    e = C["foam"] if edge is None else edge; w = max(.018, min(.05, ws * .1)); b = slice(cut[0], n - cut[1]); g.line(L[b], e, w, a * .75, .25); g.line(R_[b], e, w, a * .75, .25)
    if glint > 0:
        z = max(4, int(long * (1 + 2 * min(ws, 2)))); p = (rnd(k + 3, z) + t * .20 * flow * 3 / max(long, 1)) % 1 * long; f = rnd(k + 4, z) * 1.5 - .75; x, y, h = np.interp(p, s, pts[:, 0]), np.interp(p, s, pts[:, 1]), np.interp(p, s, half); nx, ny = np.interp(p, s, nor[:, 0]), np.interp(p, s, nor[:, 1]); g.dots(x + nx * h * f, y + ny * h * f, C["foam"], a * glint * (.35 + .35 * np.sin(t * 3 + 20 * rnd(k + 5, z))), 2.2, .5)


def upright(x, y0, y1, m=30): y = np.linspace(y0, y1, m); return np.column_stack([np.full(m, float(x)), y])


def gravel(g, a=1., scroll=0., n=420, seed=2):
    x = (rnd(seed, n) - .5) * 14.6; y = (rnd(seed + 1, n) * 9 - scroll) % 9 - 4.5; r = .03 + .07 * rnd(seed + 2, n) ** 3
    for i in range(n): g.disc(x[i], y[i], r[i], C["stone"] * (.55 + .5 * rnd(seed + 3, n)[i]), a)


# ------------------------------------------------------------------ the drawings
Q = 220
def _draw(go):
    s = cairo.ImageSurface(cairo.FORMAT_A8, Q, Q); c = cairo.Context(s); c.scale(Q, Q); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgba(1, 1, 1, 1); c.set_line_width(.055); go(c); s.flush(); return np.ndarray((Q, s.get_stride()), np.uint8, s.get_data())[:, :Q].astype(np.float32) / 255
def _cup(c):
    c.move_to(.24, .30); c.line_to(.70, .30); c.curve_to(.69, .62, .64, .78, .57, .80); c.line_to(.37, .80); c.curve_to(.30, .78, .25, .62, .24, .30); c.close_path(); c.fill(); c.new_path(); c.arc(.73, .47, .115, -1.7, 1.9); c.stroke()
    for x in (.38, .52): c.move_to(x, .22); c.curve_to(x - .05, .17, x + .05, .13, x, .08); c.set_line_width(.035); c.stroke()
def _key(c): c.arc(.32, .34, .14, 0, 7); c.set_line_width(.085); c.stroke(); c.move_to(.42, .44); c.line_to(.78, .80); c.move_to(.62, .64); c.line_to(.72, .54); c.move_to(.72, .74); c.line_to(.81, .65); c.set_line_width(.07); c.stroke()
def _fish(c): c.move_to(.12, .5); c.curve_to(.28, .24, .56, .26, .68, .5); c.curve_to(.56, .74, .28, .76, .12, .5); c.fill(); c.move_to(.64, .5); c.line_to(.88, .30); c.line_to(.82, .5); c.line_to(.88, .70); c.close_path(); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.arc(.29, .45, .035, 0, 7); c.fill()
def _house(c): c.move_to(.5, .14); c.line_to(.88, .48); c.line_to(.12, .48); c.close_path(); c.fill(); c.rectangle(.22, .48, .56, .36); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(.44, .60, .13, .25); c.fill(); c.rectangle(.29, .56, .09, .09); c.fill()
def _moon(c): c.arc(.5, .5, .34, 0, 7); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.arc(.64, .42, .28, 0, 7); c.fill()
def _tree(c): c.arc(.5, .34, .20, 0, 7); c.fill(); c.arc(.34, .48, .16, 0, 7); c.fill(); c.arc(.66, .48, .16, 0, 7); c.fill(); c.rectangle(.45, .5, .10, .36); c.fill()
def _boat(c): c.move_to(.12, .66); c.line_to(.88, .66); c.line_to(.74, .84); c.line_to(.26, .84); c.close_path(); c.fill(); c.move_to(.47, .12); c.line_to(.47, .60); c.line_to(.18, .60); c.close_path(); c.fill(); c.move_to(.54, .20); c.line_to(.54, .60); c.line_to(.80, .60); c.close_path(); c.fill()
def _star(c): [c.line_to(.5 + r * np.sin(a), .53 - r * np.cos(a)) for a, r in ((k * np.pi / 5, .40 if k % 2 == 0 else .17) for k in range(10))]; c.close_path(); c.fill()
def _leaf(c): c.move_to(.18, .82); c.curve_to(.10, .30, .50, .12, .84, .16); c.curve_to(.88, .50, .70, .90, .18, .82); c.fill(); c.set_operator(cairo.OPERATOR_CLEAR); c.move_to(.22, .78); c.line_to(.70, .30); c.set_line_width(.03); c.stroke()
def _bell(c): c.move_to(.18, .72); c.curve_to(.32, .60, .26, .20, .5, .18); c.curve_to(.74, .20, .68, .60, .82, .72); c.close_path(); c.fill(); c.arc(.5, .80, .07, 0, 7); c.fill()
ICONS = [_draw(f) for f in (_cup, _key, _fish, _house, _moon, _tree, _boat, _star, _leaf, _bell)]; CUP, KEY, FISH, HOUSE, MOON, TREE, BOAT, STAR = range(8)


def _turned(z, k):
    r = np.random.default_rng(900 + k); im = Image.fromarray((z * 255).astype(np.uint8)); im = im.rotate(r.uniform(-50, 50), Image.BILINEAR, translate=tuple(int(v) for v in r.uniform(-34, 34, 2))); im = im.transpose(Image.FLIP_LEFT_RIGHT) if r.random() < .5 else im; return np.asarray(im, np.float32) / 255
PICS = np.stack([ICONS[i % 10] if i < 10 else _turned(ICONS[(i * 7 + 3) % 10], i) for i in range(60)]); SUMS = np.cumsum(PICS, 0)
def total(n):
    """The average of the first n drawings; n may lie between two whole numbers."""
    n = float(np.clip(n, 1, 60)); i = int(n); s = SUMS[i - 1] + (PICS[i] * (n - i) if n > i else 0.); return s / n
def fourth(i):
    """What stands in one of four channels near the top: a little more of its own drawings, and otherwise everything."""
    return .55 * total(60) + .45 * PICS[5 + i::4].mean(0)
def blend(w): w = np.asarray(w, float); return np.tensordot(w / w.sum(), PICS[:len(w)], 1)


def shade(z, light=1.):
    """0 deep water, 1 foam."""
    z = np.clip(z, 0, 1)[..., None]; lo, mi, hi = C["deep"] * .62, C["blue"] * .95, np.array([.90, .96, 1.], np.float32); return np.where(z < .5, lo + (mi - lo) * z * 2, mi + (hi - mi) * (z * 2 - 1)) * light
def paste(g, col, x, y, w, h, a=1., soft=.06, lamp=0.):
    """An image (rows x columns x 3) with its middle at (x, y) and soft corners."""
    if a < .01: return
    X0, X1, Y0, Y1 = (int(round(v)) for v in (g.X(x - w / 2), g.X(x + w / 2), g.Y(y + h / 2), g.Y(y - h / 2))); W, H = X1 - X0, Y1 - Y0
    if W < 2 or H < 2 or X1 <= 0 or Y1 <= 0 or X0 >= g.w or Y0 >= g.h: return
    im = np.asarray(Image.fromarray((np.clip(col, 0, 1) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32); r = max(1., soft * min(W, H)); u, v = np.abs(np.arange(W) + .5 - W / 2) - W / 2 + r, np.abs(np.arange(H) + .5 - H / 2) - H / 2 + r; m = np.clip(r - np.hypot(np.maximum(u, 0)[None], np.maximum(v, 0)[:, None]) + .5, 0, 1)[..., None] * a
    x0, x1, y0, y1 = max(X0, 0), min(X1, g.w), max(Y0, 0), min(Y1, g.h); g.surf.flush(); s = g.buf[y0:y1, x0:x1, :3]; q = m[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0]; s[...] = np.clip(s * (1 - q) + im[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0, ::-1] * q + .5, 0, 255); g.surf.mark_dirty()
    if lamp > 0: g.lampgrid(np.ones((2, 2)), (x - w / 2, y - h / 2, x + w / 2, y + h / 2), C["blue"], lamp * a)
def ripple(z, t, k=0, amp=2.2):
    """The drawing seen through moving water."""
    n = z.shape[0]; i = np.arange(n); dx = (amp * np.sin(i / 17 + t * 1.7 + k)).round().astype(int); return z[i[:, None], np.clip(i[None] + dx[:, None], 0, n - 1)]
def picture(g, z, x, y, s, t=0., a=1., k=0, ring=None, lamp=.12, light=1., amp=1.6):
    paste(g, shade(.10 + .90 * ripple(z, t, k, amp), light), x, y, s, s, a, .10, lamp); g.rect(x - s / 2, y - s / 2, x + s / 2, y + s / 2, C["ink"], 0, 0, s * .10, C["foam"] if ring is None else ring, max(.022, .018 * s), a * (.55 if ring is None else 1))


def tilted(g, z, x, y, s, angle, a=1.):
    """A drawing turned by an angle, without a frame."""
    if a < .01: return
    c = (np.clip(shade(.1 + .9 * z), 0, 1) * 255).astype(np.uint8); b = np.dstack([c[..., ::-1], np.full(z.shape, 255, np.uint8)]).copy(); im = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, *z.shape[::-1]); k = s * g.s / z.shape[0]; g.c.save(); g.c.translate(g.X(x), g.Y(y)); g.c.rotate(-angle); g.c.scale(k, k); g.c.translate(-z.shape[1] / 2, -z.shape[0] / 2); g.c.set_source_surface(im); g.c.paint_with_alpha(float(a)); g.c.restore()


# ------------------------------------------------------------------ building
def slab(g, x0, x1, y, h=.16, a=1., col=None, lit=0.):
    g.rect(x0, y - h / 2, x1, y + h / 2, (C["slab"] if col is None else col) * (1 + .5 * lit), a, .15 * lit, .05, C["edge"], .02, .8 * a)
def tank(g, x, y0, w, h, level, t, a=1., k=0, body=None, glass=1., dash=False, ink=None):
    """A glass with water up to `level` (in units of the frame)."""
    if a < .01: return
    if level > .02 and not dash:
        m = 24; xs = np.linspace(x - w / 2 + .05, x + w / 2 - .05, m); top = y0 + level + .03 * np.sin(xs * 5 + t * 2.4 + k); col = C["mid"] if body is None else body; g.poly([(xs[0], y0 + .04), *zip(xs, top), (xs[-1], y0 + .04)], col, a, .3); g.line(list(zip(xs, top)), C["foam"], .04, a * .95, .5)
        n = int(6 + level * w * 4); px = x + (rnd(k + 2, n) - .5) * w * .84; py = y0 + .06 + (rnd(k + 3, n) + t * .06) % 1 * max(level - .15, 0); g.dots(px, py, C["foam"], a * (.25 + .2 * np.sin(t * 2 + 9 * rnd(k, n))), 2., .4)
    if dash: g.line([(x - w / 2, y0), (x - w / 2, y0 + level), (x + w / 2, y0 + level), (x + w / 2, y0)], C["ink"], .035, a * .8, 0, False, (.16, .13))
    elif glass > 0: g.line([(x - w / 2, y0 + h), (x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h)], C["pale"], .04, a * glass * .75)
def axis(u, x=0., y=0.):
    """A map from (distance along the tower, distance to its right) to the frame. u = 1: upright. u = 0: on its side, first floor at the left."""
    q = np.pi / 2 * u; c, s = np.cos(q), np.sin(q); return lambda d, o=0.: np.column_stack([x + np.asarray(d) * c + np.asarray(o) * s, y + np.asarray(d) * s - np.asarray(o) * c]) if np.ndim(d) or np.ndim(o) else np.array([x + d * c + o * s, y + d * s - o * c])
def beam(g, p, q, a=1., w=.09, lamp=.9, reach=1.):
    """Gold light from p to q."""
    if a < .01 or reach < .03: return
    p, q = np.array(p, float), np.array(q, float); q = p + (q - p) * reach; [g.line([p, q], C["gold"], w * k, a * o, l) for k, o, l in ((3.2, .10, 0.), (1.7, .20, 0.), (1., .95, lamp))]


class Braid(Canvas):
    """split 0: one river. split 1: four channels that cross between floors. The camera rises with time."""
    base = dict(split=0., climb=0., use=0., side=0.)
    def draw(self, g, v, t):
        s, H = v["split"], 3.6; up = v["climb"]; gravel(g, .4, up * H); X = np.array([-4.8, -1.6, 1.6, 4.8]) * (.13 + .87 * s) if s > 0 else np.zeros(4); k0 = int(np.floor(up)) - 2
        ys = np.linspace(-4.3, 4.3, 34)
        for k in range(k0, k0 + 5):
            y = (k - up) * H; slab(g, -7.3, 7.3, y + 1.8, .14, 1)
            for i in range(4):
                for j in range(4):
                    if i != j and s > .3: p = smoothline([(X[i], y - .95), (X[i] + (X[j] - X[i]) * .22, y - .45), (X[i] + (X[j] - X[i]) * .78, y + .45), (X[j], y + .95)], 16); water(g, p, .035 + W4[j, i] * .95, t, (s - .3) / .7 * .85, i * 4 + j, 1.4, .2)
            q = 1 - min(1, s * 2.5)
            for z in (-1, 1):
                if q > .01: d = .55 * (z > 0) - 1.1; water(g, smoothline([(z * 7.4, y + 1.8 + d), (z * 4.2, y + 1.8 + d), (z * 2.4, y + 2.0 + d), (z * 1.1, y + 2.7 + d)], 20), .24, t, q, k + 9 * (z > 0), 1.3); g.rect(z * 5. - 1., y + 1.45 + d, z * 5. + 1., y + 2.15 + d, C["panel"], q, .1, .12, C["pale"], .035, q)
        for i in range(4): water(g, np.column_stack([0 * ys + X[i], ys]), lerp(1.25, .50, s), t, 1, i + 3)
        if v["use"] > .01:
            for k in range(k0, k0 + 5):
                y = (k - up) * H + 1.8; r = np.random.default_rng(k + 60).permutation(4)[:2]; [g.rect(X[i] - .78, y - .30, X[i] + .78, y + .30, C["dark"], .85 * v["use"], .3, .14, C["gold"], .06, v["use"]) for i in r]


class S(Sc):
    """4.4's scene, but one picture leaves before the next one comes."""
    def swap(self, *ins, keep=(), t=.35):
        """The old picture goes in .15 s, then the new one comes: no two pictures at once, and hardly any darkness between them."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]
        if ms: self.play(*[m.gone() if isinstance(m, Canvas) else FadeOut(m) for m in ms], run_time=.15); self.remove(*ms)
        if ins: self.play(*[a.come() if isinstance(a, Canvas) else FadeIn(a) if isinstance(a, Mobject) else a for a in ins], run_time=max(.15, t - .15))
    def close(self, end, t=.2): self.until(end - .17); self.swap(); self.until(end)
    def show(self, *ms, t=.3): self.play(*[m.come(t) if isinstance(m, Canvas) else FadeIn(m) for m in ms], run_time=t)
    def off(self, *ms, t=.25): self.play(*[m.gone() if isinstance(m, Canvas) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)


def bare(s, x, y, size, color=INK):
    """A large number straight on the water."""
    return label(s, x, y - .0034 * size, size, color).set_z_index(6)


def ticker(value, items, make):
    """A counter that can only show a fixed list of texts. items: (from which value on, text). Every one of them is made at the start, so none can be missing later."""
    items = sorted(items); bank = {i: make(x).set_z_index(6) for i, (_, x) in enumerate(items)}; at = np.array([q for q, _ in items]); g = VGroup().set_z_index(6); last = [None]
    def paint(q):
        i = max(0, int(np.searchsorted(at, value() + 1e-6, "right")) - 1)
        if i != last[0]: last[0] = i; q.become(bank[i].copy()); q.set_z_index(6)
    g.add_updater(lambda q: paint(q)); paint(g); return g
def whole(a, b, form="{}"): return [(i, form.format(i)) for i in range(a, b + 1)]


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 54, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
