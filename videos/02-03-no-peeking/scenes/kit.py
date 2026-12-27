"""Pieces shared by the scenes of 2.3: word tiles, the grid with its night, the loss chart with its living stack of bricks, small streams.

Orange, teal and violet mean query, key and value, drawn as in 2.2. The strip and rivers of the whole machine come from 2.1's machine.py.
"""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
from machine import Paint, defaults, NIGHT, XS as RX
from scipy.ndimage import gaussian_filter

ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, WARM = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#B9C0D0", "#1B1F2B", "#FFF6DA"
SENT = "She poured water from the bottle into the cup until the cup was".split(); FIVE = ["bottle", "into", "cup", "until", "cup"]
MASK, CURVES = (json.loads((DATA / f).read_text()) for f in ("mask.json", "curves.json"))
A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
rgb = lambda c: np.array(ManimColor(c).to_rgb())
mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def everything_out(scene, *keep, t=.45):
    k = set(keep) | {f for m in keep for f in m.get_family()}; out = [o for o in scene.mobjects if o not in k]
    if out: scene.play(*[FadeOut(o) for o in out], run_time=t)


def redraw(make, clock=False):
    """Made afresh for every frame. clock=True: it moves with time, so it also runs while nothing else does. The copies Manim makes for a fade are left alone, or it would jump."""
    g = VGroup(); paint = lambda q: q.become(make()) if q is g else q; g.add_updater((lambda q, dt: paint(q)) if clock else (lambda q: paint(q))); return g.update()


def tile(s, x, y, color=INK, size=28, h=.62, w=None, fill=PANEL, width=2, ink=None):
    t = label(s, x, y - size * .0034, size, ink or color) if s else VGroup(); w = w or (t.width + .40 if s else 1.3)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, y, size=23, gap=.09, x=None, gold=(), h=.54, empty=1.0):
    """Word tiles in a row, centred unless x says where to begin. An empty word leaves an empty tile."""
    g = VGroup(); cx = 0
    for k, s in enumerate(ws):
        t = tile(s, 0, y, GOLD if k in gold else INK, size, h, None if s else empty); t[0].stretch_to_fit_width(t[1].width + .26 if s else empty); t.shift(RIGHT * (cx - t.get_left()[0])); cx = t.get_right()[0] + gap; g.add(t)
    return g.shift(RIGHT * ((-cx + gap) / 2 if x is None else x))


def bricks(n, x, y, w=.9, h=.30, gap=.045, color=GOLD, opacity=1.):
    g = VGroup()
    for k in range(int(np.ceil(max(n, 0) - 1e-6))):
        p = min(1, n - k); b = max(h * p - gap * min(1, p * 2), .03)
        g.add(RoundedRectangle(width=w, height=b, corner_radius=min(.045, b / 2.1), stroke_width=0, fill_color=color, fill_opacity=.95 * opacity).move_to([x, y + k * h + b / 2, 0]))
    return g


def slots(n, x, y, w=.9, h=.30, gap=.045):
    """Empty places for bricks."""
    return VGroup(*[RoundedRectangle(width=w, height=h - gap, corner_radius=.045, stroke_color="#4A5268", stroke_width=1.2, fill_color=PANEL, fill_opacity=.6).move_to([x, y + k * h + (h - gap) / 2, 0]) for k in range(n)])


def posts(ps, xs, floor, scale, w=.8, color=INK, opacity=.95):
    return VGroup(*[Rectangle(width=w, height=max(.02, scale * p), stroke_width=0, fill_color=color, fill_opacity=opacity).move_to([x, floor + max(.02, scale * p) / 2, 0]) for x, p in zip(xs, ps)])


def key(a, b, color=TEAL, width=8, tip=.26, opacity=1.):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6); c = b - d * tip
    return VGroup(Line(a, c + d * .03, stroke_width=width, color=color, stroke_opacity=opacity), Polygon(b, c + n * tip * .48, c - n * tip * .48, stroke_width=0, fill_color=color, fill_opacity=opacity))


def query(a, b, color=ORANGE, width=8, tip=.27, opacity=1.):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6)
    v = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners([b - d * tip + n * tip * .72, b, b - d * tip - n * tip * .72]); v.joint_type = LineJointType.ROUND; v.cap_style = CapStyleType.ROUND
    return VGroup(Line(a, b - d * .03, stroke_width=width, color=color, stroke_opacity=opacity), v)


def block(x, y, s=.26, color=VIOLET): return VGroup(*[Square(s * q, stroke_width=0, fill_color=color, fill_opacity=o).round_corners(s * q * .22) for q, o in ((2.0, .08), (1.5, .14), (1, 1))]).move_to([x, y, 0])


def beam(x0, x1, y, w=1., color=WARM, lift=None, most=8.):
    """Light from the asking word at x0 to the word at x1."""
    lift = lift or .5 + .25 * abs(x0 - x1); c = CubicBezier(A(x0, y), A(x0 + (x1 - x0) * .12, y + lift), A(x0 + (x1 - x0) * .88, y + lift), A(x1, y), stroke_color=color, stroke_width=1.2 + most * w, stroke_opacity=.35 + .6 * w); return VGroup(c.copy().set_stroke(color, (1.2 + most * w) * 2.4, .1), c)


class River(ImageMobject):
    """One river of 2.1's machine, cut out and set between y0 and y1. level may be a ValueTracker; edge gives it the gold bank of the last river."""
    def __init__(self, x, y0, y1, scene, w, level, edge):
        self.clock, self.z, self.px = lambda: scene.renderer.time, w / .26, config.pixel_height / 8; self.level = (lambda: level.get_value()) if isinstance(level, ValueTracker) else lambda: level
        k = 12 if edge else int(abs(x) * 7.3) % 12; W, H = int(.94 * self.z * self.px), int((y1 - y0) * self.px); self.paint = Paint(W, H); self.paint.u = config.pixel_height / 1080
        self.state = defaults() | dict(shell=0., camx=RX[k], cam=(y0 + y1) / 2 / self.z, zoom=self.px * self.z * 8 / H, foot=y0 / self.z - .28, top=y1 / self.z, gold=1. if edge else 0.)
        super().__init__(self.picture(), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(H / self.px).stretch_to_fit_width(W / self.px).move_to([x, (y0 + y1) / 2, 0]); self.me = id(self); self.add_updater(lambda m, dt: setattr(m, "pixel_array", m.picture()) if m.me == id(m) else None)

    def picture(self):
        a = np.clip(self.paint(self.state | {"water": float(self.level())}, self.clock()), 0, 1); o = np.clip(((a - NIGHT) / (1 - NIGHT)).max(-1), 0, 1); c = NIGHT + (a - NIGHT) / np.maximum(o, 1e-3)[..., None]
        return (np.dstack([np.clip(c, 0, 1), o]) * 255 + .5).astype(np.uint8)


def stream(x, y0, y1, scene, w=.3, level=1., edge=None): return River(x, y0, y1, scene, w, level, edge)


# ---- the grid
class Grid(ImageMobject):
    """Rows ask, columns are looked at. Painted afresh for every frame.

    level  all of it            att   how strongly attention shows (row by row: a0, a1 ...)     f0, f1 ...  light of each row
    night  0 to 1: the dark comes in from the upper right      may   an even pale tone on every allowed square
    quiz   gold rims on the square after each row's last word  fill  gold inside them           gap   space between the rows
    cols   how many columns are on show
    dx     slides the whole grid to the side
    mix    0: looks scattered at random, 1: the attention given (default: the cheat)"""
    def __init__(self, x=-4.3, y=2.72, s=.44, n=13, m=13, att=None, **v):
        self.xb, self.y0, self.s, self.n, self.m = x, y, s, n, m; W = np.zeros((n, m)); cheat = np.array(MASK["cheat"]["grid"])
        if att is None: W[:min(n, 13), :min(13, m)] = cheat[:n, :m]
        else: W[:] = att
        self.W = W; r = np.random.default_rng(8); q = r.dirichlet(np.ones(m) * .45, n); self.R = q
        base = dict(level=1., att=1., night=0., may=0., quiz=0., fill=0., gap=0., mix=1., cols=99., dx=0.) | {f"a{i}": 1. for i in range(n)} | {f"f{i}": 1. for i in range(n)}; self.v = {k: ValueTracker(float(z)) for k, z in (base | v).items()}
        self.px = config.pixel_height / 8; self.bx0, self.bx1 = x - .35, x + m * s + .35; self.w_ = int((self.bx1 - self.bx0) * self.px); self.h_ = config.pixel_height; self.last = None
        super().__init__(np.zeros((self.h_, self.w_, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(8).stretch_to_fit_width(self.w_ / self.px).move_to([(self.bx0 + self.bx1) / 2, 0, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh())

    x0 = property(lambda self: self.xb + self["dx"])
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, z): return self.v[k].animate.set_value(z)
    def rows(self, letter, z, but=()): return [self.to(f"{letter}{i}", z) for i in range(self.n) if i not in but]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; self.fresh(); return self
    def top(self): return self.y0 + (self.n - 1) / 2 * self["gap"]
    def at(self, i, j): return A(self.x0 + (j + .5) * self.s, self.top() - (i + .5) * self.s - i * self["gap"])

    def fresh(self):
        now = tuple(t.get_value() for t in self.v.values())
        if now == self.last: return self
        self.last = now; g = self.__getitem__; self.set_x((self.bx0 + self.bx1) / 2 + g("dx")); n, m, s, px = self.n, self.m, self.s, self.px; I, J = np.mgrid[:n, :m]; light = (self.W * g("mix") + self.R * (1 - g("mix"))) * np.array([g(f"a{i}") for i in range(n)])[:, None] * g("att"); row = np.array([g(f"f{i}") for i in range(n)])[:, None]
        future = J > I; reach = (J - I - .0) / m; dark = np.where(future, ease(0, .16, g("night") * 1.16 - (1 - reach)), 0); light = np.clip(light, 0, 1) ** .6 * (1 - dark); base, warm, pale, gold = rgb("#2B3142"), rgb(WARM), rgb("#7F88A0"), rgb(GOLD)
        tone = base + (pale - base) * (g("may") * ~future)[..., None]; col = tone + (warm - tone) * light[..., None]; hole = rgb("#161822"); col = col * (1 - dark[..., None]) + hole * dark[..., None]; q = (J == I + 1); rim = q * g("quiz"); fill = q * g("fill"); col = col * (1 - fill[..., None]) + gold * fill[..., None]
        yy = 4 - (np.arange(self.h_) + .5) / px; xx = self.bx0 + (np.arange(self.w_) + .5) / px; pitch = s + g("gap"); fi = (self.top() - yy) / pitch; fj = (xx - self.xb) / s; i = np.floor(fi).astype(int); j = np.floor(fj).astype(int); okr, okc = (i >= 0) & (i < n), (j >= 0) & (j < m); i, j = np.clip(i, 0, n - 1), np.clip(j, 0, m - 1)
        dy = np.abs((fi - i) * pitch - s / 2); dx = np.abs((fj - j) * s - s / 2); half, rad = s * .455, s * .16; qx, qy = dx[None, :] - half + rad, dy[:, None] - half + rad; d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - rad
        cover = np.clip(.5 - d * px, 0, 1) * okr[:, None] * okc[None, :]; ix = np.ix_(i, j); c = col[ix]; dk = dark[ix]
        stripe = (((xx[None, :] + yy[:, None]) / .105) % 1 < .16) * dk; c = c + (rgb(WRONG) - c) * (stripe * .42)[..., None]; r = np.clip(1.2 - np.abs(d + .018) * px / (px * .016), 0, 1) * rim[ix]; c = c + (gold - c) * r[..., None]
        fade = (row * np.clip(g("cols") - J, 0, 1))[ix] * g("level"); a = cover * fade; glow = np.maximum(light, fill)[ix] * cover * fade; k = 4; H, W = self.h_ // k * k, self.w_ // k * k; small = glow[:H, :W].reshape(H // k, k, W // k, k).mean((1, 3)); halo = gaussian_filter(small, .10 * px / k); halo = np.repeat(np.repeat(halo, k, 0), k, 1); full = np.zeros_like(a); full[:H, :W] = halo * .45
        tot = 1 - (1 - a) * (1 - full); out = (a[..., None] * c + ((1 - a) * full)[..., None] * warm) / np.maximum(tot, 1e-6)[..., None]; pic = np.empty((self.h_, self.w_, 4), np.uint8); pic[..., :3] = np.clip(out, 0, 1) * 255; pic[..., 3] = np.clip(tot, 0, 1) * 255; self.pixel_array = pic; return self


def rowlabels(g, ws=SENT, size=21, color=SOFT):
    """Words at the left of the rows. They follow the rows when these move apart."""
    out = VGroup()
    for i, w in enumerate(ws):
        t = label(w, 0, 0, size, color, "MEDIUM"); t.add_updater(lambda q, i=i, b=t.get_center()[1], h=t.width / 2: q.move_to([g.x0 - .16 - h, g.at(i, 0)[1] - .075 + b, 0])); out.add(t.update())
    return out


def column_label(g, j, s=None, size=27, color=GOLD): return label(s or SENT[j], g.at(0, j)[0], g.y0 + .16, size, color)


# ---- the loss chart
class Chart:
    X0, X1, Y0, H = -4.55, 6.2, -2.75, .352
    def __init__(self):
        x0, x1, y0 = self.X0, self.X1, self.Y0; self.axes = VGroup(Line(A(x0, y0), A(x1, y0), stroke_width=2.4, color="#5A6273"), *[Line(A(x0, self.y(b)), A(x1, self.y(b)), stroke_width=1, color="#232838") for b in (4, 8, 12, 16)])
        self.names = VGroup(typed(["surprise per word, in bits"], -6.35, 3.33, 25, 0, SOFT)[0], (lambda t: t.shift(RIGHT * (x1 - t.get_right()[0])))(label("time in training", 0, -3.25, 25, SOFT)))
        self.marks = VGroup(*[label(str(b), -6.45, self.y(b) - .08, 22, DIM) for b in (0, 4, 8, 12, 16)]); self.slots = slots(16, -5.4, y0, .9, self.H, .05); self.all = VGroup(self.axes, self.names, self.marks, self.slots)

    def y(self, b): return self.Y0 + self.H * b
    def p(self, which, u): return A(self.X0 + (self.X1 - self.X0) * u, self.y(np.interp(u, CURVES["x"], CURVES[which])))

    def line(self, which, u, color=INK, width=5, opacity=1.):
        """The curve up to moment u (a ValueTracker), with a light at its tip."""
        xs = np.array(CURVES["x"]); ys = np.array(CURVES[which])
        def make():
            q = u.get_value(); k = xs < q; pts = [(self.X0 + (self.X1 - self.X0) * a, self.y(b)) for a, b in zip(xs[k], ys[k])] + [tuple(self.p(which, q)[:2])]
            return VGroup(polyline(pts, color, width, stroke_opacity=opacity), glow_dot(self.p(which, q), .085, color))
        return redraw(make)

    def stack(self, which, u): return redraw(lambda: bricks(float(np.interp(u.get_value(), CURVES["x"], CURVES[which])), -5.4, self.Y0, .9, self.H, .05))


def gauge(x, y, value, h=.30, w=1.0, n=16):
    """Sixteen empty places and the bricks that fill them. value: a ValueTracker."""
    return VGroup(slots(n, x, y, w, h), redraw(lambda: bricks(value.get_value(), x, y, w, h)))


# ---- cues
def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; norm = lambda s: "".join(c for c in s.lower() if c.isalnum())
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w
