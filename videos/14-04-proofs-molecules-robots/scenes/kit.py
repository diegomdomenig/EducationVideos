"""Pieces shared by the scenes of 14.4. The strokes, `Painted`, `Word` and `person` come from 12.4's kit.

A scene here is one painted film: `film(c, s)` paints the moment s (seconds on the narration's clock) from nothing but s, so any moment can be looked at alone.
    pond, bank, trunk, strands, ripples, pad       the place; its light goes from honey (light=0) over copper (.5) to lamplight (1)
    frog, toad, tiny, sleeper                      the characters. WHO: proof (a pencil behind its eye), medicine (a scarf), robot (freckles and a key in its back)
    ladder, SIGN, lamp, leaftext                   the tree and the statement
Red is only for the wrong sign, white bars are shares, gold only for the gaps between rungs and the missing words. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT, RED, BRASS, GOLDEN = "#E2D6CB", "#171019", "#FFC977", "#F8EDD6", "#1F1A1C", "#FF4D5E", "#D9A448", "#FFE680"
_C = {}
def rgb(c):
    if isinstance(c, np.ndarray): return c
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / max(b - a, 1e-6))); mix = lambda a, b, t: rgb(a) * (1 - t) + rgb(b) * t; lerp = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(11).random((900, 6)); sin, cos = np.sin, np.cos
SHARED = {"ill": ("illustration", 30, SOFT), "date": ("27 December 2026", 50, "#5A2E1E"), "announced": ("announced", 50, "#3A2A20"), "released": ("released", 50, "#3A2A20"), "checked": ("checked by computer", 50, "#3A2A20"), "repeated": ("repeated by others", 50, "#3A2A20"),
          "reviewed": ("peer reviewed", 50, "#3A2A20"), "used": ("used", 50, "#3A2A20")}
RUNGS = ("announced", "released", "checked", "repeated", "reviewed", "used")


class Film(TimedScene):
    """TEXTS: name -> (words, size, colour). self.t("c1", "outside") is the moment that word of line c1 is spoken."""
    T, END, sid, TEXTS = {}, 1., "", {}
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def ready(self): self.w = {k: Word(*v) for k, v in (SHARED | self.TEXTS).items()}; self.cues(); return self
    def cues(self): pass
    def construct(self):
        self.ready(); self.p = Painted(lambda m, c, v: (setattr(self, "m", m), self.film(c, m.time))); self.add(self.p); n = int(self.END // 4)
        for k in range(1, n): self.until(4. * k)
        self.until(self.END); print("animations:", self.renderer.num_plays)
    def plate(self, c, k, x, y, a=1., z=1., side=0, solid=.86):
        """Words on a dark plate. side -1: x is the left edge, 1: the right edge."""
        if a < .01: return
        w = self.w[k]; W, H = w.w * z + .42 * max(z, .7), w.cap * z * 1.25 + .36 * max(z, .7); X = x - side * W / 2; box(c, X, y - .06 * w.cap * z, W, H, .14, NIGHT, solid * a); w.draw(c, X, y, z, a)
    def tag(self, c, k="ill", a=1.): self.plate(c, k, -6.80, -3.62, a, 1, -1)
    def src(self, c, k, a=1.): self.plate(c, k, 6.80, -3.62, a, 1, 1)
    def during(self, s, a, b, i=.3, o=.25): return ease(a, a + i, s) * (1 - ease(b - o, b, s))
    def over(self, c, a, fn):
        """Paint fn over what is there, at strength a. Used for every change of picture."""
        if a < .01: return
        if a > .99: fn(); return
        c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(a)


class Painted(ImageMobject):
    skip = False        # peek.py sets this while it jumps from moment to moment
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 1., "sx": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = 0.
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, **k): return [self.to(a, b) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; al = clip(self["a"]); self.set_x(self["sx"])
        if Painted.skip: return self
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- strokes and shapes
def ink(c, color, a=1.): c.set_source_rgba(*rgb(color), clip(a))
def line(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def poly(c, pts, color, a=1.): ink(c, color, a); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
def rect(c, x, y, w, h, color, a=1.):
    if w > 0 and h > 0 and a > .004: ink(c, color, a); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, max(r, .001), 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004 or r < .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); [g.add_color_stop_rgba(t, *k, clip(a) * (1 - t) ** 2.2) for t in np.linspace(0, 1, 9)]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def fade(c, x, y, w, h, stops):
    """A rectangle whose colour changes from its top to its bottom."""
    g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); [g.add_color_stop_rgba(t, *rgb(k), a) for t, k, a in stops]; c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def rounded(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * PI / 2, (k + 1) * PI / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, color=None, a=1., edge=None, ew=.035):
    if a < .004 or w <= 0 or h <= 0: return
    rounded(c, x, y, w, h, r)
    if color is not None: ink(c, color, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a); c.set_line_width(ew); c.stroke()
def still(m, name, fn, over=1.15, _kept={}):
    """A picture that never changes: painted once, a little larger than the frame."""
    key = (name, m.W)
    if key not in _kept:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(m.W * over), int(m.H * over)); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(m.W * over / 2, m.H * over / 2); c.scale(m.px, -m.px); fn(c); s.flush(); _kept[key] = s
    return _kept[key]
def lay(m, c, s, a=1.):
    w, h = s.get_width() / m.px, s.get_height() / m.px; c.save(); c.translate(-w / 2, h / 2); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(s, 0, 0); c.paint_with_alpha(clip(a)); c.restore()
class at:
    """with at(c, x, y, k, turn): draw in a moved, scaled and turned place."""
    def __init__(self, c, x=0., y=0., k=1., turn=0.): self.c, self.p = c, (x, y, k, turn)
    def __enter__(self): x, y, k, r = self.p; self.c.save(); self.c.translate(x, y); self.c.rotate(r); k = max(k, .001); self.c.scale(k, k)
    def __exit__(self, *_): self.c.restore()


class Word:
    """Text as curves round its middle: w.draw(c, x, y, k). y is the middle of its capitals."""
    def __init__(self, s, size=54, color=PENCIL, weight="BOLD", **k):
        m = words("x" + s, size, color, weight, **k); foot = m[0].get_bottom()[1]; m.remove(m[0]); m.shift([-m.get_center()[0], -foot, 0]); self.s, self.size, self.color = s, size, color; self.w = m.width; self.cap = size * .0100
        self.parts = [q.get_subpaths() for q in m.family_members_with_points()]
    def draw(self, c, x, y, k=1., a=1., color=None, left=False, room=99.):
        if a < .01: return
        k = min(k, room / self.w); c.save(); c.translate(x + (self.w / 2 * k if left else 0), y - self.cap * k / 2); c.scale(k, k); ink(c, self.color if color is None else color, a); c.new_path()
        for q in self.parts:
            for p in q:
                c.move_to(*p[0][:2])
                for i in range(0, len(p) - 3, 4): c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2])
                c.close_path()
        c.fill(); c.restore()
def bez(c, pts):
    """A closed outline: a start and then triples of control points."""
    c.new_path(); c.move_to(*pts[0]); [c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2]) for i in range(1, len(pts) - 2, 3)]; c.close_path()
def fillbez(c, pts, color, a=1.): ink(c, color, a); bez(c, pts); c.fill()
def tick(c, x, y, k, f, color="#4F8A5E", w=.16):
    if f < .01: return
    p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = f * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else [])
    with at(c, x, y, k): line(c, q, w, color)


# ---------------------------------------------------------------- the pond
SHORE = .75
def _leafclump(c, r, x, y, w, h, cols, n):
    for _ in range(n):
        u, v = r.normal(0, .42), r.random(); X, Y = x + u * w, y + v * h * (1 - min(1, abs(u)) ** 2 * .7); disc(c, X, Y, r.uniform(.10, .26), mix(cols[r.integers(len(cols))], "#FFD79A", r.uniform(0, .30) * v), .85)
def _pond(c):
    fade(c, 0, 2.7, 18, 4.4, [(0, "#F0A868", 1), (.55, "#FBCB8C", 1), (1, "#FFEBBE", 1)]); r = np.random.default_rng(3); glow(c, -1.6, 1.5, 6.5, "#FFF6D8", 1.); glow(c, -1.6, 1.4, 2.4, "#FFFCEE", 1.)
    for x, h, w in ((-7, 2.3, 3), (-4.6, 1.5, 2.6), (1.2, 1.1, 2.4), (3.8, 1.8, 2.8), (6.8, 2.6, 3)): _leafclump(c, r, x, SHORE - .2, w, h, ("#C8A25C", "#A99A55", "#8C8F50"), 150)
    for x, h, w in ((-6.2, 1.1, 2.6), (-2.8, .55, 2.6), (.4, .45, 2.2), (2.9, .7, 2.4), (6.0, 1.3, 2.6)): _leafclump(c, r, x, SHORE - .25, w, h, ("#6F8A48", "#587A44", "#86984E"), 130)
    fade(c, 0, SHORE - 2.65, 18, 5.4, [(0, "#EDC27E", 1), (.10, "#C9B06C", 1), (.34, "#7F9A62", 1), (.68, "#3F6E52", 1), (1, "#234A3C", 1)])
    for x, h, w in ((-6.4, 1.5, 2.6), (-3.0, .7, 2.6), (3.0, .9, 2.4), (6.2, 1.7, 2.6)):
        for _ in range(60): u = r.normal(0, .4); v = r.random(); rect(c, x + u * w, SHORE - .1 - v * h * 1.2, r.uniform(.3, .9), .05, "#4F7447", .28 * (1 - v))
    for _ in range(26): v = r.random() ** 1.4; rect(c, -1.6 + r.normal(0, .5 + .5 * v), SHORE - .12 - 3.6 * v, r.uniform(.5, 1.6), .045, "#FFF3CC", .55 * (1 - .6 * v))
    for _ in range(260): v = r.random() ** 1.2; y = SHORE - .05 - 5 * v; x = r.uniform(-8.5, 8.5); l = r.uniform(.15, .5) * (1 + 2.2 * v); line(c, [(x, y), (x + l, y)], .018 + .022 * v, "#FFF0C8" if r.random() < .5 else "#1F4438", r.uniform(.08, .30))
    line(c, [(-9, SHORE), (9, SHORE)], .05, "#5E7040", .8)
def _trunk(c):
    r = np.random.default_rng(12); fillbez(c, [(3.9, -2.2), (4.6, -1.75), (5.4, -1.45), (6.6, -1.3), (8, -1.2), (9.5, -1.3), (9.5, -2), (9.5, -4), (9.5, -5.4), (8, -5.4), (7.6, -4), (6.4, -2.75), (5.2, -2.5), (4.4, -2.45), (3.9, -2.2)], "#4C6B38")
    fillbez(c, [(5.2, -1.7), (5.7, -.6), (5.6, 1.2), (5.0, 2.6), (4.2, 3.9), (3.4, 4.8), (1.5, 5.6), (6, 6), (9, 6), (9.5, 5), (9.5, 0), (9.5, -1.9), (8.4, -1.5), (6.4, -1.4), (5.2, -1.7)], "#6A4631"); fillbez(c, [(6.6, -1.6), (6.9, -.4), (6.8, 1.4), (6.5, 3), (6.4, 4.2), (6.8, 5), (7, 6), (8, 6), (9, 6), (9.5, 5), (9.5, 0), (9.5, -1.9), (8.4, -1.6), (7.4, -1.6), (6.6, -1.6)], "#50332A")
    for _ in range(46): x = r.uniform(5.7, 8.2); y = r.uniform(-1.4, 3.6); line(c, [(x, y), (x + r.uniform(-.1, .1), y + .4), (x + r.uniform(-.2, .15), y + r.uniform(.6, 1.2))], r.uniform(.03, .08), "#8E6343" if r.random() < .5 else "#3C2622", .6)
    for _ in range(50): disc(c, r.uniform(5.3, 6.4), r.uniform(-1.5, 1.4), r.uniform(.04, .12), "#7F9450", .5)
    for _ in range(170): x = r.uniform(4.6, 9.2); y = -1.75 - .17 * max(0, x - 5) - 1.4 * r.random() * max(0, (x - 5) / 3) + .2 * r.random(); line(c, [(x, y), (x + r.uniform(-.08, .08), y + r.uniform(.16, .36))], .05, ("#7F9A4C", "#5E7F3E", "#A9A858")[r.integers(3)], .9)
def strands(c, t, a=1., x0=-7.6, x1=7.6, n=34, long=1., seed=0, dark=0., mid=1.):
    """The hanging branches: long at the sides, short in the middle."""
    for i in range(n):
        q = U[(i * 7 + seed) % 900]; x = lerp(x0, x1, (i + .8 * q[0]) / n); side = abs(x) / 7.4; L = long * (.5 * mid + .5 * q[1] + 3.7 * side ** 3.2); sw = (.10 + .07 * L) * sin(.75 * t + .5 * x + 2 * q[2]); pts = [(x + sw * (j / 9) ** 1.6, 4.5 - (L + .6) * j / 9) for j in range(10)]
        col = mix(mix("#6E8A3E", "#A9AE58", q[3]), "#2A2A24", dark); line(c, pts, .035, mix(col, "#3A3A24", .4), a)
        for j in range(1, 10):
            X, Y = pts[j]
            for z in (-1, 1): line(c, [(X, Y), (X + z * .13, Y - .24)], .075, mix(col, "#F6D07A", .25 * q[4] * (j % 2)), a)
def ripples(c, t, spots, a=1.):
    """Rings on the water. spots: (x, y, start, size)."""
    for x, y, t0, k in spots:
        d = t - t0
        if 0 < d < 3.2:
            for j in range(3):
                r = k * (.25 + .75 * d - .30 * j)
                if r > .02: c.save(); c.translate(x, y); c.scale(1, .30); c.new_path(); ink(c, "#FFF3CC", a * .75 * (1 - d / 3.2) * (1 - .25 * j)); c.set_line_width(.045); c.arc(0, 0, r, 0, 7); c.stroke(); c.restore()
def rain(c, t, a=1.):
    """Last drops from the willow, each with its ring."""
    for i in range(9):
        q = U[300 + i]; P = 2.6 + 2.2 * q[0]; n = np.floor((t + 9 * q[1]) / P); f = (t + 9 * q[1]) % P; z = U[int(310 + 13 * i + n) % 900]; x = -6.4 + 12.8 * z[0]; y = SHORE - .5 - 3.4 * z[1]
        if f < .45: Y = lerp(4.3, y, (f / .45) ** 2); line(c, [(x, Y), (x, Y + .22)], .035, "#FFF6DC", .85 * a)
        else: ripples(c, f, [(x, y, .45, .55 + .5 * z[1])], a)
def dragonfly(c, x, y, k, t, color="#C9743A", turn=0.):
    with at(c, x, y, k, turn):
        for s in (-1, 1):
            for j, b in enumerate((.45, -.15)): u = b * s + .30 * s * sin(38 * t + j); c.save(); c.rotate(u if s > 0 else u); c.scale(1, .22); disc(c, s * .52, 0, .50, "#FFF6DC", .55); c.restore()
        line(c, [(0, .10), (0, -.85)], .09, color); [disc(c, 0, -.25 - .17 * j, .055, mix(color, "#3A2018", .4)) for j in range(4)]; disc(c, 0, .22, .13, mix(color, "#FFE0A0", .2)); [disc(c, s * .08, .28, .06, "#4A2A20") for s in (-1, 1)]
def dragonflies(c, t, a=1., n=2):
    for i in range(n): u = .23 * t + 2.6 * i; x = 5.6 * sin(u + i) + .4 * sin(3.1 * u); y = 1.9 + .8 * sin(1.7 * u + 2 * i) - .5 * i; dragonfly(c, x, y, .62 - .1 * i, t, ("#C9743A", "#7F9A3E", "#A8506A")[i % 3], .35 * sin(2 * u) + .6)
def pad(c, x, y, r, a=1., turn=0., col="#6F9A4C", squash=.34, flower=0):
    c.save(); c.translate(x, y); c.scale(1, squash); disc(c, .05, -.22 * r, r * 1.02, "#1D3A30", .45 * a); ink(c, mix(col, "#2E4A30", .35), a); c.new_path(); c.move_to(0, 0); c.arc(0, -.08 * r, r, turn + .22, turn + 6.06); c.close_path(); c.fill(); ink(c, col, a); c.new_path(); c.move_to(0, 0); c.arc(0, 0, r, turn + .22, turn + 6.06); c.close_path(); c.fill()
    for j in range(9): u = turn + .5 + .66 * j; line(c, [(0, 0), (.9 * r * cos(u), .9 * r * sin(u))], .035, mix(col, "#E6E6A0", .4), .6 * a)
    c.restore()
    if flower:
        with at(c, x + .62 * r, y + .10, .5 * flower):
            for z, cl in ((1.15, "#E88FA0"), (.8, "#F8C8C8")):
                for j in range(7): u = PI * (j + .5) / 7; fillbez(c, [(0, 0), (.35 * z * cos(u - .5), .6 * z * sin(u)), (.8 * z * cos(u - .12), 1.0 * z * sin(u) + .1), (1.0 * z * cos(u), 1.0 * z * sin(u) + .15), (.8 * z * cos(u + .12), 1.0 * z * sin(u) + .1), (.35 * z * cos(u + .5), .6 * z * sin(u)), (0, 0)], cl, a)
            disc(c, 0, .22, .16, "#F6D070", a)
def reeds(c, x, t, a=1., n=9, k=1., y=-4.3, seed=0):
    for i in range(n):
        q = U[(500 + 11 * i + seed) % 900]; X = x + (q[0] - .5) * 2.2 * k; h = k * (2.0 + 1.8 * q[1]); s = .16 * sin(.9 * t + 4 * q[2]) + .5 * (q[3] - .5); line(c, [(X, y), (X + .35 * s, y + .5 * h), (X + s, y + h)], .075 * k, mix("#5F7A3E", "#A8A050", q[4]), a)
        if i % 3 == 0: line(c, [(X + .93 * s, y + .88 * h), (X + 1.02 * s, y + 1.05 * h)], .20 * k, "#6E4326", a)
def dusk(c, light):
    """Everything gets darker and warmer towards the evening."""
    if light > .01: x0, y0, x1, y1 = c.clip_extents(); c.set_operator(cairo.OPERATOR_MULTIPLY); rect(c, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0 + 1, y1 - y0 + 1, mix(mix("#FFFFFF", "#F2A878", clip(2 * light)), "#8A5570", clip(2 * light - 1))); c.set_operator(cairo.OPERATOR_OVER)
def flies(c, t, a=1., n=26):
    for i in range(n): q = U[420 + i]; b = max(0., sin(1.3 * t + 9 * q[2])) ** 2; x = -6.8 + 13.6 * q[0] + .5 * sin(.5 * t + 7 * q[1]); y = -2.6 + 5.4 * q[1] + .35 * sin(.7 * t + 5 * q[0]); glow(c, x, y, .30, "#FFE9A0", .8 * b * a); disc(c, x, y, .035, "#FFFBE0", b * a)
def pond(m, c, t, light=0., zoom=1., px=0., py=0., trunk=1., wet=1., low=1., veil=1.):
    """The whole place. Things on it are painted by the scene, in the same zoomed frame: call it inside c.save() / c.restore()."""
    lay(m, c, still(m, "pond", _pond, 1.3)); trunk and lay(m, c, still(m, "trunk", _trunk, 1.3), trunk)
    for i in range(16): q = U[40 + i]; y = SHORE - .3 - 4 * q[0]; x = -8 + ((16 * q[1] + (.10 + .15 * q[2]) * t) % 16); l = .5 + 1.3 * q[3]; line(c, [(x, y), (x + l, y + .02 * sin(3 * t + i))], .03 + .02 * q[0], "#FFF3CC", .22 + .2 * sin(1.1 * t + 7 * q[4]))
    wet and rain(c, t, wet)


# ---------------------------------------------------------------- frogs
WHO = {"proof": dict(col="#7FA848", belly="#F1EBB8", spot="#577F38"), "medicine": dict(col="#C4683C", belly="#F8DDB4", spot="#8E4226"), "robot": dict(col="#93A387", belly="#E9E8D0", spot="#C99A45"), "tiny": dict(col="#A9A24A", belly="#F4EDC0", spot="#7A7A34"), "old": dict(col="#8F9A5E", belly="#EFE6BE", spot="#6E7844"), "plain": dict(col="#8FAE54", belly="#F1EBB8", spot="#658A40")}
def item(c, kind, k, t, a=1.):
    """What a claim is about, seen on the frog's throat."""
    with at(c, 0, 0, k):
        if kind == "proof":
            poly(c, [(-.62, -.50), (0, -.62), (0, .58), (-.62, .70)], "#FFFDF0", a); poly(c, [(0, -.62), (.62, -.50), (.62, .70), (0, .58)], "#EFE3C6", a); [line(c, [(-.50, .45 - .2 * j), (-.12, .38 - .2 * j)], .05, "#6B4A3A", a) for j in range(5)]; [line(c, [(.12, .38 - .2 * j), (.50 - .15 * (j % 2), .45 - .2 * j)], .05, "#6B4A3A", a) for j in range(5)]
        elif kind == "medicine":
            fillbez(c, [(-.14, .75), (-.14, .4), (-.14, .25), (-.2, .12), (-.35, -.15), (-.62, -.45), (-.5, -.65), (-.3, -.72), (.3, -.72), (.5, -.65), (.62, -.45), (.35, -.15), (.2, .12), (.14, .25), (.14, .4), (.14, .75), (.05, .75), (-.05, .75), (-.14, .75)], "#FFFDF0", .75 * a); poly(c, [(-.42, -.25), (.42, -.25), (.54, -.62), (-.54, -.62)], "#D9584A", a); line(c, [(-.22, .78), (.22, .78)], .09, "#8A5A34", a); [disc(c, -.2 + .2 * j, -.45 + .5 * ((.5 * t + .37 * j) % 1), .05, "#FFE0C0", a) for j in range(3)]
        else:
            g = .10 * sin(3 * t); box(c, 0, -.55, .55, .42, .08, "#8C7A5A", a); box(c, 0, -.12, .62, .52, .12, "#C9A65E", a); [line(c, [(q, .1), (q * 1.25 + (g if q < 0 else -g), .42), (q * 1.0, .72)], .13, "#C9A65E", a) for q in (-.22, 0, .22)]; line(c, [(.3, -.1), (.55, .12), (.5 - g, .32)], .13, "#C9A65E", a); [disc(c, q * 1.25, .42, .06, "#6E5634", a) for q in (-.22, 0, .22)]
def frog(c, x, y, k, who="plain", t=0., throat=0., look=0., up=0., smile=1., jump=0., hold=None, sleep=0., a=1., lean=0., wide=1., gasp=0.):
    """A frog facing us, sitting on y. throat: how far its globe is blown up. jump: 0 sits, 1 stretched out in the air. look, up: where it looks."""
    if a < .01: return
    w = WHO[who]; col, bel, sp = rgb(w["col"]), rgb(w["belly"]), rgb(w["spot"]); sh = mix(col, "#2E2A1E", .30); br = .025 * sin(2.1 * t + x); J = clip(jump)
    if a < .99: c.push_group()
    with at(c, x, y, k, lean):
        J < .05 and (c.save(), c.scale(1, .22), disc(c, 0, -.1, 1.45, "#1E2A1C", .35), c.restore())
        for s in (-1, 1):                              # hind legs: folded, or stretched below
            if J < .5: fillbez(c, [(s * .45, .05), (s * 1.0, .0), (s * 1.55, .10), (s * 1.42, .62), (s * 1.28, 1.05), (s * .85, 1.0), (s * .5, .6), (s * .4, .4), (s * .35, .2), (s * .45, .05)], sh); [line(c, [(s * 1.02, .10), (s * (1.25 + .22 * j), -.03 + .015 * j)], .13, mix(col, "#FFE0A0", .1)) for j in range(3)]
            else: line(c, [(s * .45, .35), (s * .95, -.35), (s * .55, -1.05), (s * .85, -1.75)], .27, sh); [line(c, [(s * .85, -1.75), (s * (.7 + .22 * j), -2.05)], .10, col) for j in range(3)]
        c.save(); c.scale(wide, 1); fillbez(c, [(-.82, .12), (-1.0, .75), (-.85, 1.5), (0, 1.55 + br), (.85, 1.5), (1.0, .75), (.82, .12), (.5, -.06), (-.5, -.06), (-.82, .12)], col); fillbez(c, [(-.55, .10), (-.72, .7), (-.6, 1.25), (0, 1.3 + br), (.6, 1.25), (.72, .7), (.55, .10), (.3, 0), (-.3, 0), (-.55, .10)], bel); c.restore()
        for s in (-1, 1):                              # arms
            if hold: line(c, [(s * .72, 1.0), (s * 1.05, .75), (s * hold[0], hold[1])], .20, mix(col, sh, .4)); [disc(c, s * hold[0] + .09 * (j - 1), hold[1] + .06, .075, col) for j in range(3)]
            elif J > .5: line(c, [(s * .7, 1.1), (s * 1.15, 1.75), (s * 1.0, 2.35)], .20, col); [disc(c, s * 1.0 + .12 * (j - 1), 2.42, .08, col) for j in range(3)]
            else: line(c, [(s * .74, .95), (s * .92, .5), (s * .72, .06)], .20, mix(col, sh, .35)); [line(c, [(s * .72, .06), (s * (.58 + .17 * j), -.05)], .09, mix(col, "#FFE0A0", .15)) for j in range(3)]
        if who == "medicine": [line(c, [(-.72, 1.30), (0, 1.12), (.72, 1.30)], .26, "#E9C46A"), line(c, [(.42, 1.18), (.62 + .05 * sin(1.7 * t), .55)], .22, "#E9C46A"), line(c, [(.45, 1.04), (.60, 1.08)], .05, "#A8503A"), line(c, [(.50, .82), (.68, .86)], .05, "#A8503A")]
        with at(c, .05 * look, 1.62 + br + .04 * up, 1, 0):
            if who == "proof": line(c, [(.60, .55), (1.42, 1.22)], .11, "#E8B04A"); line(c, [(1.36, 1.17), (1.48, 1.27)], .11, "#D9786A");
            fillbez(c, [(-1.02, .05), (-1.05, .55), (-.6, .82), (0, .82), (.6, .82), (1.05, .55), (1.02, .05), (.9, -.42), (.4, -.55), (0, -.55), (-.4, -.55), (-.9, -.42), (-1.02, .05)], col); fillbez(c, [(-.92, -.02), (-.8, -.40), (-.4, -.52), (0, -.52), (.4, -.52), (.8, -.40), (.92, -.02), (.5, -.18), (-.5, -.18), (-.92, -.02)], bel)
            for i in range(7 if who != "robot" else 10): q = U[700 + i + 12 * (len(who) % 5)]; disc(c, (q[0] - .5) * 1.5, .22 + .42 * q[1], .045 + .05 * q[2] * (who != "robot"), sp, .8)
            for s in (-1, 1):
                X, Y = s * .58, .80; disc(c, X, Y, .37, sh); disc(c, X, Y + .02, .34, col); bl = (t * .29 + .37 * x + .11 * len(who)) % 1 < .03; op = 0. if bl or sleep > .5 else 1.
                if op: disc(c, X, Y + .03, .265, "#F6D36A"); disc(c, X, Y + .03, .265, "#FFF1B8", .35); c.save(); c.translate(X + .09 * look, Y + .03 + .08 * up); c.scale(1 + .1 * gasp, .74 + .3 * gasp); disc(c, 0, 0, .165, "#1E1614"); c.restore(); disc(c, X + .09 * look - .06, Y + .12 + .08 * up, .05, "#FFFFFF", .95)
                else: line(c, [(X - .22, Y + .02), (X, Y - .06), (X + .22, Y + .02)], .055, "#33301E")
                disc(c, s * .80, .02, .13, "#E8745A", .30); disc(c, s * .10, .42, .025, "#33301E")
            if gasp > .3: c.save(); c.translate(0, -.12); c.scale(1.2, 1); disc(c, 0, 0, .20 * gasp, "#6E2A2A"); c.restore()
            else: ink(c, "#4A3222"); c.set_line_width(.065); c.new_path(); c.move_to(-.72, .02 + .04 * smile); c.curve_to(-.35, -.16 * smile, .35, -.16 * smile, .72, .02 + .04 * smile); c.stroke()
            if who == "robot": u = 1.6 * t; line(c, [(0, .8), (0, 1.12)], .07, "#8C6A34"); [disc(c, z * .17 * cos(u) , 1.24, .15 * max(.25, abs(cos(u))), "#D9A448") for z in (-1, 1)]; disc(c, 0, 1.12, .08, "#D9A448")
            if who == "old": line(c, [(-.7, .0), (-.95, -.22)], .05, "#EFE6BE"); line(c, [(.7, .0), (.95, -.22)], .05, "#EFE6BE")
        if throat > .02:
            R = .92 * throat; Y = .72; glow(c, 0, Y, R * 1.9, "#FFE3A0", .55 * throat); disc(c, 0, Y, R, "#FFE9BE", .92); c.new_path(); ink(c, mix(bel, col, .35), .9); c.set_line_width(.05); c.arc(0, Y, R, 0, 7); c.stroke(); disc(c, -.35 * R, Y + .45 * R, .16 * R, "#FFFFFF", .8)
            who in ("proof", "medicine", "robot") and (c.save(), c.translate(0, Y - .02), item(c, who, .78 * throat, t, clip(1.4 * throat - .3)), c.restore())
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
croak = lambda t: .82 + .18 * abs(sin(7.5 * t))          # the globe trembles while somebody croaks
def tiny(c, x, y, k, t, seen=0., leafy=1.):
    """The quiet frog under its dock leaf."""
    frog(c, x, y, k, "tiny", t, .42 + .30 * max(0, sin(2.6 * t)) ** 2, look=-.3 * (x > 0) + .1, smile=.6)
    if leafy > .01:
        with at(c, x + .25 * k, y + 2.42 * k + .9 * k * (1 - leafy), k * 1.15, .03 * sin(.8 * t)): line(c, [(1.6, -2.1), (1.5, .2), (.7, 1.1)], .13, "#7A6A34"); fillbez(c, [(-2.1, -.05), (-1.6, 1.0), (-.2, 1.65), (.9, 1.45), (1.7, 1.25), (2.1, .6), (2.0, .1), (1.0, .55), (-.9, .55), (-2.1, -.05)], "#567A3A"); line(c, [(-2.0, .02), (-.4, 1.05), (1.0, 1.15), (1.9, .35)], .06, "#A8B060"); [line(c, [(-1.0 + .7 * j, .78 + .14 * j - .1 * j * j), (-1.15 + .75 * j, 1.2 + .1 * (j == 1))], .04, "#A8B060") for j in range(4)]
def toad(c, x, y, k, t, look=0., down=0., nod=0., shake=0., glasses=1., arm=None, a=1., pleased=0.):
    """The checker: old, broad, with pince-nez. arm: (x, y) of a raised right hand."""
    if a < .01: return
    col, bel = rgb("#9A7448"), rgb("#EBD3A2"); sh = mix(col, "#2E2018", .32); br = .02 * sin(1.6 * t)
    if a < .99: c.push_group()
    with at(c, x, y, k):
        c.save(); c.scale(1, .2); disc(c, 0, -.1, 2.0, "#1E2A1C", .35); c.restore()
        for s in (-1, 1): fillbez(c, [(s * .7, 0), (s * 1.4, -.05), (s * 2.0, .05), (s * 1.85, .6), (s * 1.6, 1.0), (s * 1.1, .9), (s * .8, .6), (s * .7, .4), (s * .6, .2), (s * .7, 0)], sh); [line(c, [(s * 1.4, .08), (s * (1.65 + .2 * j), -.04)], .15, col) for j in range(3)]
        fillbez(c, [(-1.2, .1), (-1.5, .8), (-1.25, 1.65), (0, 1.7 + br), (1.25, 1.65), (1.5, .8), (1.2, .1), (.7, -.08), (-.7, -.08), (-1.2, .1)], col); fillbez(c, [(-.85, .1), (-1.1, .7), (-.9, 1.3), (0, 1.35), (.9, 1.3), (1.1, .7), (.85, .1), (.5, 0), (-.5, 0), (-.85, .1)], bel); [disc(c, (U[760 + i, 0] - .5) * 1.2, .25 + .8 * U[760 + i, 1], .05, "#C9A66E", .7) for i in range(12)]
        line(c, [(-1.05, 1.0), (-1.25, .5), (-1.0, .05)], .27, sh); [line(c, [(-1.0, .05), (-1.2 + .18 * j, -.06)], .11, col) for j in range(3)]
        if arm: ex, ey = (1.05 + arm[0]) / 2 + .15, (1.0 + arm[1]) / 2 - .2; line(c, [(1.05, 1.0), (ex, ey), arm], .25, sh); [disc(c, arm[0] + .1 * (j - 1), arm[1] + .06, .09, col) for j in range(3)]
        else: line(c, [(1.05, 1.0), (1.25, .5), (1.0, .05)], .27, sh); [line(c, [(1.0, .05), (.84 + .18 * j, -.06)], .11, col) for j in range(3)]
        with at(c, .10 * look + .22 * shake, 1.72 + br - .10 * nod - .05 * down, 1, -.04 * shake):
            fillbez(c, [(-1.4, 0), (-1.45, .55), (-.9, .85), (0, .85), (.9, .85), (1.45, .55), (1.4, 0), (1.25, -.5), (.6, -.62), (0, -.62), (-.6, -.62), (-1.25, -.5), (-1.4, 0)], col); fillbez(c, [(-1.28, -.08), (-1.1, -.48), (-.5, -.58), (0, -.58), (.5, -.58), (1.1, -.48), (1.28, -.08), (.7, -.26), (-.7, -.26), (-1.28, -.08)], bel)
            for i in range(17): q = U[780 + i]; disc(c, (q[0] - .5) * 2.3, .18 + .55 * q[1], .05 + .06 * q[2], mix(col, "#5E4028", .5 * q[3]), .9)
            for s in (-1, 1):
                X, Y = s * .62, .72; disc(c, X, Y, .36, sh); disc(c, X, Y + .02, .33, col); bl = (t * .23 + .1) % 1 < .03
                if bl: line(c, [(X - .2, Y), (X + .2, Y)], .055, "#33251A")
                else: disc(c, X, Y, .24, "#F0C35C"); c.save(); c.translate(X + .09 * look + .12 * shake, Y - .09 * down); c.scale(1, .62); disc(c, 0, 0, .15, "#1E1614"); c.restore(); disc(c, X - .05 + .09 * look, Y + .08, .045, "#FFFFFF", .9); fillbez(c, [(X - .27, Y + .08), (X - .2, Y + .3), (X + .2, Y + .3), (X + .27, Y + .08), (X + .1, Y + .14), (X - .1, Y + .14), (X - .27, Y + .08)], sh)
                if glasses > .01: c.new_path(); ink(c, "#E8BD6A", glasses); c.set_line_width(.055); c.arc(X, Y - .04, .31, 0, 7); c.stroke(); disc(c, X, Y - .04, .29, "#FFF9E6", .16 * glasses); line(c, [(X - .15, Y - .16), (X - .02, Y + .08)], .035, "#FFFFFF", .5 * glasses)
            glasses > .01 and line(c, [(-.31, .72), (0, .80), (.31, .72)], .05, "#E8BD6A", glasses); ink(c, "#4A2E1C"); c.set_line_width(.075); z = .05 + .10 * pleased; c.new_path(); c.move_to(-.95, z); c.curve_to(-.4, -.16 - z, .4, -.16 - z, .95, z); c.stroke()
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
def crowd(m, c, spots, t, k=.3):
    """Many small frogs from one picture. spots: (x, y, how far it is up)."""
    s = still(m, "mini", lambda q: frog(q, 0, -1.2, 1.0, "plain", 1.), .5); W, H = s.get_width() / m.px, s.get_height() / m.px
    for i, (x, y, a) in enumerate(spots):
        if a > .02: z = k * (.85 + .3 * U[i % 900, 1]) * a; c.save(); c.translate(x, y + .05 * abs(sin(5 * t + 9 * U[i % 900, 2]))); c.scale(z, z); c.translate(-W / 2, H / 2); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(s, 0, 0); c.paint_with_alpha(clip(2 * a)); c.restore()


# ---------------------------------------------------------------- ladder, lamp, leaf
def ladder(c, x, y0, y1, ys, w=1.5, a=1., tone="#A8794A", gone=()):
    for s in (-1, 1): line(c, [(x + s * w / 2, y0), (x + s * w / 2, y1)], .20, mix(tone, "#3A2418", .45), a); line(c, [(x + s * w / 2 - .04, y0), (x + s * w / 2 - .04, y1)], .10, tone, a)
    for i, y in enumerate(ys):
        if i in gone: continue
        line(c, [(x - w / 2 - .10, y - .04), (x + w / 2 + .10, y - .04)], .20, mix(tone, "#3A2418", .5), a); line(c, [(x - w / 2 - .10, y), (x + w / 2 + .10, y)], .14, mix(tone, "#FFE0A0", .22), a); [disc(c, x + s * w / 2, y, .055, "#4A2E1C", a) for s in (-1, 1)]
def enamel(c, w, x, y, k=1., a=1., glint=0., side=0):
    """A painted sign. side -1: x is its left edge."""
    if a < .01: return
    W, H = w.w * k + .55 * k, w.cap * k * 1.22 + .46 * k; X = x - side * W / 2; box(c, X + .05, y - .07 - .05 * w.cap * k, W, H, .10 * k, "#2A1810", .45 * a); box(c, X, y - .05 * w.cap * k, W, H, .10 * k, "#F9EED2", a, "#A8503A", .05 * k); [disc(c, X + s * (W / 2 - .13 * k), y, .035 * k, "#8A6A44", a) for s in (-1, 1)]; w.draw(c, X, y, k, a)
    if 0 < glint < 1: c.save(); rounded(c, X, y, W, H, .1 * k); c.clip(); q = X - W / 2 - .5 + (W + 1) * glint; poly(c, [(q - .2, y - H), (q + .1, y - H), (q + .4, y + H), (q + .1, y + H)], "#FFFFFF", .6 * a); c.restore()
def lamp(c, x, y, k, t, a=1., moths=5, big=1.):
    f = 1 + .06 * sin(9 * t) + .04 * sin(17 * t); glow(c, x, y, 3.6 * k * big, "#FFCF7A", .75 * a * f); line(c, [(x, y + .75 * k), (x, y + 1.6 * k)], .05 * k, "#4A3022", a)
    c.new_path(); ink(c, "#B98A48", a); c.set_line_width(.06 * k); c.arc(x, y + .42 * k, .36 * k, 0, PI); c.stroke(); box(c, x, y + .42 * k, .52 * k, .16 * k, .05 * k, "#C9974E", a); box(c, x, y, .62 * k, .76 * k, .24 * k, "#FFEFC0", .9 * a); disc(c, x, y - .02 * k, .17 * k * f, "#FFFFFF", a); box(c, x, y - .48 * k, .72 * k, .26 * k, .07 * k, "#C9974E", a); box(c, x, y - .66 * k, .9 * k, .12 * k, .05 * k, "#A8763A", a)
    for i in range(moths): u = (1.1 + .23 * i) * t + 2 * i; X, Y = x + (.75 + .18 * i) * k * cos(u), y + (.55 + .12 * i) * k * sin(1.4 * u); z = .5 + .5 * abs(sin(16 * t + i)); [fillbez(c, [(X, Y), (X + s * .10 * k, Y + .16 * k * z), (X + s * .22 * k, Y + .14 * k), (X + s * .20 * k, Y), (X + s * .18 * k, Y - .10 * k), (X + s * .06 * k, Y - .06 * k), (X, Y)], "#F3E2C0", .9 * a) for s in (-1, 1)]
def lilyleaf(c, x, y, w, h, a=1., turn=0., col="#7FA650"):
    """The leaf with a statement on it, held up to us: a wide lily pad with a notch at the top."""
    with at(c, x, y, 1, turn):
        c.save(); c.scale(w / 2, h / 2)
        for dx, dy, k, q in ((.02, -.05, "#1E2A1C", .45), (0, 0, mix(col, "#3A5A2E", .5), 1), (0, .012, col, 1)):
            z = .985 if k is col else 1; c.new_path(); ink(c, k, q * a); c.move_to(dx, .62 + dy); c.line_to(dx + .10, .985 * z + dy); c.curve_to(dx + .75, 1.04 * z + dy, dx + 1.0 * z, .75 + dy, dx + 1.0 * z, dy); c.curve_to(dx + 1.0 * z, -.75 + dy, dx + .7, -1.0 * z + dy, dx, -1.0 * z + dy); c.curve_to(dx - .7, -1.0 * z + dy, dx - 1.0 * z, -.75 + dy, dx - 1.0 * z, dy); c.curve_to(dx - 1.0 * z, .75 + dy, dx - .75, 1.04 * z + dy, dx - .10, .985 * z + dy); c.close_path(); c.fill()
        c.restore(); [line(c, [(0, .30 * h), (.46 * w * cos(u), .46 * h * sin(u))], .035, mix(col, "#D8DE90", .5), .30 * a) for u in np.linspace(-PI - .3, .3, 10)]
def lines_on(c, ws, x, y, gap, show=99., k=1., a=1., color=None):
    """Lines of writing that appear from the left, one after another."""
    for i, w in enumerate(ws):
        f = clip(show - i)
        if f > .01: Y = y - i * gap; X0 = x - w.w * k / 2; c.save(); c.rectangle(X0 - .3, Y - gap * .7, (w.w * k + .6) * f, gap * 1.4); c.clip(); w.draw(c, X0, Y, k, a, color, left=True); c.restore(); f < .99 and nib(c, X0 + w.w * k * f, Y - .1, "#7A4A2A", .8)
def nib(c, x, y, color, k=1.): line(c, [(x + .12 * k, y + .12 * k), (x + 1.0 * k, y + .95 * k)], .15 * k, color); poly(c, [(x, y), (x + .22 * k, y + .08 * k), (x + .08 * k, y + .22 * k)], "#2B1A20")
def bar(c, x, y, w, h, a=1.):
    """A white bar standing at y: a share."""
    if a > .01 and h > .001: rect(c, x + .07, y + h / 2 - .03, w, h, "#1A1410", .45 * a); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgba(q, *rgb(k), a) for q, k in ((0, "#FFFFFF"), (.6, "#FBF6EC"), (1, "#DCD2C4"))]; c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def lantern(c, x, y, k, t, on=1., a=1., water=1):
    """A paper lantern floating on the water, with its light below it, or hanging (water=0)."""
    if a < .01: return
    y += .04 * k * sin(1.5 * t + 3 * x); on > .02 and glow(c, x, y + .3 * k, 1.5 * k, "#FFD58A", .55 * on * a); on > .02 and water and rect(c, x, y - .30 * k, .34 * k, .42 * k, "#FFE3A0", .28 * on * a); c.save(); c.translate(x, y); c.scale(1, .3); water and disc(c, 0, 0, .48 * k, "#4A3A28", a); c.restore(); box(c, x, y + .32 * k, .56 * k, .64 * k, .12 * k, mix("#8A7A5E", "#FFE9B0", on), a); [line(c, [(x - .26 * k, y + (.18 + .15 * j) * k), (x + .26 * k, y + (.18 + .15 * j) * k)], .02 * k, "#C98A4A", .7 * a) for j in range(3)]


# ---------------------------------------------------------------- people
MATHS = [dict(hair=h, skin=s, shirt=q, apron=None, glasses=g, style=y) for h, s, q, g, y in (("#6B3F26", "#F0BE94", "#C9785A", 1, "mop"), ("#2E1F22", "#B97F58", "#E3B95E", 0, "bun"), ("#A9927F", "#F2C7A2", "#7F9A62", 1, "mop"), ("#2E1F22", "#8E5E40", "#D98C62", 1, "curls"), ("#8E3B2E", "#EDB98F", "#8FA06A", 0, "bun"), ("#4A3A30", "#E8B088", "#B5604C", 0, "mop"), ("#C46A32", "#F6CDA6", "#6E8A5A", 1, "curls"), ("#5A3A2C", "#C98E68", "#EFC978", 0, "mop"), ("#D8B071", "#F2C7A2", "#A8506A", 1, "bun"))]
KEEPER = dict(hair="#A9927F", skin="#EDB98F", shirt="#D9A14A", apron=None, glasses=0, style="cap")
def person(c, x, y, k, w, t, hands=((-.75, -1.55), (.75, -1.55)), smile=1., coat_=0., lining=0., look=0., nod=0., a=1., legs=False):
    """Seen from the front down to the hips. (x, y) is the base of the neck. coat_: how far the black coat is on. lining: how much red shows."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y + .025 * np.sin(1.6 * t + x), k):
        shirt = rgb(w["shirt"]); shade = mix(shirt, "#5A2E2E", .25); cl = lambda q: mix(q, "#1E1722", coat_)
        if legs: [line(c, [(q * .30, -2.3), (q * .30 + .10 * np.sin(5 * t + (q > 0) * PI), -3.75)], .34, "#3A2A33") for q in (-1, 1)]; [box(c, q * .30 + .10 * np.sin(5 * t + (q > 0) * PI) + .08, -3.85, .5, .22, .1, "#241920") for q in (-1, 1)]
        flare = .32 * coat_; fillbez(c, [(-.28, .10), (-.8, .02), (-1.0, -.25), (-1.0, -.8), (-1.0, -1.4), (-.95 - flare, -2.2), (-.92 - flare, -2.9 - .5 * coat_), (-.4, -3.0 - .5 * coat_), (.4, -3.0 - .5 * coat_), (.92 + flare, -2.9 - .5 * coat_), (.95 + flare, -2.2), (1.0, -1.4), (1.0, -.8), (1.0, -.25), (.8, .02), (.28, .10), (.1, .0), (-.1, .0), (-.28, .10)], cl(shirt), 1)
        if w["apron"]: q = 1 - coat_; box(c, 0, -1.75, 1.36, 2.3, .18, w["apron"], clip(1.2 * q)); [line(c, [(s * .52, -.68), (s * .42, .02)], .12, w["apron"], q) for s in (-1, 1)]; box(c, 0, -1.55, .72, .46, .08, mix(w["apron"], "#5A2E1A", .18), q)
        elif coat_ < .5: line(c, [(0, -.2), (0, -2.6)], .03, shade); [disc(c, .10, -.5 - .5 * i, .045, "#F6E3BE") for i in range(4)]; poly(c, [(-.3, .1), (0, -.35), (-.12, -.5), (-.5, .02)], shade); poly(c, [(.3, .1), (0, -.35), (.12, -.5), (.5, .02)], shade)
        if coat_ > .01:
            o = lining; ink(c, mix("#7E1828", "#E8354A", clip(o)), coat_); c.move_to(0, -.15); c.curve_to(-.10 - .30 * o, -1.2, -.12 - .5 * o, -2.2, -.16 - .72 * o, -3.4); c.line_to(.16 + .72 * o, -3.4); c.curve_to(.12 + .5 * o, -2.2, .10 + .30 * o, -1.2, 0, -.15); c.fill()
            if o > .05: fillbez(c, [(0, -.3), (-.1 - .1 * o, -1.2), (-.1 - .2 * o, -2.2), (-.12 - .3 * o, -3.4), (0, -3.4), (0, -3.4), (.12 + .3 * o, -3.4), (.1 + .2 * o, -2.2), (.1 + .1 * o, -1.2), (0, -.3)], "#2A1420", coat_)
            for s in (-1, 1): poly(c, [(s * .22, .32), (s * .62, .18), (s * .52, -.55), (s * .02, -1.0)], "#33283B", coat_); line(c, [(s * .22, .32), (s * .62, .18), (s * .52, -.55), (s * .02, -1.0)], .025, "#7C6788", coat_)
        for s, (hx, hy) in zip((-1, 1), hands):
            sx, sy = s * .86, -.28; ex, ey = (sx + hx) / 2 + s * .24, (sy + hy) / 2 - .10; line(c, [(sx, sy), (ex, ey)], .40, cl(mix(shirt, "#5A2E2E", .10))); line(c, [(ex, ey), (hx, hy)], .27 + .10 * coat_, cl(w["skin"] if w["apron"] else mix(shirt, "#5A2E2E", .10)))
            if w["apron"] and coat_ < .5: line(c, [(ex, ey), (ex + .12 * (hx - ex), ey + .12 * (hy - ey))], .40, mix(shirt, "#FFFFFF", .3))
            disc(c, hx, hy, .17, w["skin"])
        rect(c, 0, .14, .34, .42, mix(w["skin"], "#8A4A34", .28)); hy = .80 - .05 * nod; hx = .05 * look; st = w["style"]; hair = w["hair"]
        if st == "bun": disc(c, hx + .06, hy + .66, .25, hair)
        if st in ("mop", "bun"): c.save(); c.translate(hx, hy + .10); c.scale(1.06, 1.08); disc(c, 0, 0, .56, hair); c.restore()
        if st == "curls": [disc(c, hx + .50 * np.cos(u), hy + .14 + .50 * np.sin(u), .24, hair) for u in np.linspace(-.25, PI + .25, 9)]
        if st == "scarf": c.save(); c.translate(hx, hy); c.scale(1.05, 1.15); disc(c, 0, 0, .60, "#F0C36B"); c.restore(); poly(c, [(hx - .35, hy - .5), (hx + .35, hy - .5), (hx, hy - .95)], "#F0C36B")
        for s in (-1, 1): st != "scarf" and disc(c, hx + s * .47, hy - .02, .12, mix(w["skin"], "#C06A4A", .25))
        c.save(); c.translate(hx, hy); c.scale(1, 1.16); disc(c, 0, 0, .47, w["skin"]); c.restore()
        if st in ("mop", "curls"): fillbez(c, [(hx - .50, hy + .10), (hx - .52, hy + .62), (hx - .15, hy + .72), (hx + .05, hy + .68), (hx + .42, hy + .66), (hx + .54, hy + .42), (hx + .49, hy + .10), (hx + .36, hy + .34), (hx + .20, hy + .36), (hx + .05, hy + .24), (hx - .16, hy + .36), (hx - .36, hy + .34), (hx - .50, hy + .10)], hair)
        if st == "bun" or st == "scarf": fillbez(c, [(hx - .47, hy + .06), (hx - .46, hy + .56), (hx - .1, hy + .60), (hx, hy + .58), (hx + .3, hy + .60), (hx + .47, hy + .46), (hx + .47, hy + .06), (hx + .30, hy + .34), (hx - .1, hy + .42), (hx - .47, hy + .06)], hair)
        if st == "hat": box(c, hx, hy + .52, 1.02, .24, .08, "#EFE3CB"); [disc(c, hx + q, hy + .82, .30, "#FFFAEE") for q in (-.32, 0, .32)]
        if st == "cap": box(c, hx, hy + .42, 1.04, .20, .08, "#33403C"); fillbez(c, [(hx - .54, hy + .5), (hx - .6, hy + .95), (hx + .6, hy + .95), (hx + .54, hy + .5)], "#F1E9D8")
        bl = 0. if (t * .31 + x * .7) % 1 < .035 else 1.
        for s in (-1, 1):
            ex = hx + s * .185 + .04 * look; box(c, ex, hy + .03, .085, .12 * bl + .02, .04, "#2B1A20"); line(c, [(ex - .10, hy + .21 + .03 * (smile < 0) * s * -1), (ex + .10, hy + .21 + .03 * (smile < 0) * s)], .04, mix(hair, "#2B1A20", .3)); disc(c, hx + s * .28, hy - .15, .09, "#E8745A", .28 * clip(smile))
            if w["glasses"]: c.new_path(); ink(c, "#4A2E22"); c.set_line_width(.04); c.arc(ex, hy + .03, .165, 0, 7); c.stroke(); disc(c, ex - .05, hy + .09, .04, "#FFFFFF", .5)
        w["glasses"] and line(c, [(hx - .03, hy + .04), (hx + .05, hy + .04)], .035, "#4A2E22"); line(c, [(hx + .02, hy - .05), (hx + .05, hy - .11)], .03, mix(w["skin"], "#8A4A34", .5)); ink(c, "#7A2E2A"); c.set_line_width(.05); c.move_to(hx - .14, hy - .26 + .03 * smile); c.curve_to(hx - .06, hy - .26 - .07 * smile, hx + .06, hy - .26 - .07 * smile, hx + .14, hy - .26 + .03 * smile); c.stroke()
        if coat_ > .3: [poly(c, [(s * .20, .02), (s * .60, .10), (s * .66, .55), (s * .40, .36)], "#2A2030", coat_) for s in (-1, 1)]; [line(c, [(s * .20, .02), (s * .40, .36), (s * .66, .55)], .025, "#8C7698", coat_) for s in (-1, 1)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))


# ---------------------------------------------------------------- camera and headline
class view:
    """with view(c, x, y, z): the frame shows the surroundings of (x, y), z times as large."""
    def __init__(self, c, x=0., y=0., z=1.): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def path(s, *keys):
    """A camera or a value that eases from key to key: (time, a, b, ...), each change taking until the next key at most 1.4 s."""
    now = keys[0][1:]
    for k in keys[1:]: e = ease(k[0], k[0] + 1.4, s); now = tuple(lerp(a, b, e) for a, b in zip(now, k[1:]))
    return now
def headline(c, w, x, y, a=1., k=1., color=None):
    """Large words straight on the picture, with a soft dark edge."""
    if a > .01: [w.draw(c, x + dx, y + dy, k, .30 * a, DARK) for dx, dy in ((.05, -.06), (-.04, -.04), (.04, .04), (0, -.10), (-.05, .03))]; w.draw(c, x, y, k, a, color)


# ---------------------------------------------------------------- the willow with the ladder: 30 wide, 21 high, the ladder at x = 0
RY = [2.5 * i for i in range(6)]          # heights of the six rungs
def _willow(c):
    r = np.random.default_rng(21); fade(c, 0, 7.2, 36, 24.6, [(0, "#C9804A", 1), (.30, "#EFA765", 1), (.62, "#FBCB8C", 1), (.80, "#FFEBBE", 1), (1, "#FFEBBE", 1)]); glow(c, -8.5, 1.5, 11, "#FFF6D8", .95)
    for x in range(-17, 18, 2): _leafclump(c, r, x, -1.0, 2.6, r.uniform(1.4, 3.4), ("#C8A25C", "#A99A55", "#8C8F50"), 90)
    for x in range(-17, 18, 2): _leafclump(c, r, x, -1.1, 2.6, r.uniform(.7, 1.6), ("#6F8A48", "#587A44", "#86984E"), 80)
    fade(c, 0, -3.0, 36, 4, [(0, "#EDC27E", 1), (.12, "#C9B06C", 1), (.5, "#7F9A62", 1), (1, "#3F6E52", 1)])
    for _ in range(170): x, v = r.uniform(-17, 17), r.random(); line(c, [(x, -1.1 - 3 * v), (x + r.uniform(.3, 1.4), -1.1 - 3 * v)], .04, "#FFF0C8" if r.random() < .6 else "#1F4438", .35)
    fillbez(c, [(-8, -3.2), (-6, -2.1), (-3.5, -1.5), (0, -1.4), (3.5, -1.5), (6.5, -2.1), (8.5, -3.2), (9, -4.5), (9, -6), (5, -6), (-5, -6), (-9, -6), (-8, -3.2)], "#4C6B38")
    for z in (-1, 1): fillbez(c, [(z * 1.0, 8.2), (z * 2.4, 9.6), (z * 5, 11.6), (z * 9.5, 12.6), (z * 9.5, 13.1), (z * 5.5, 12.9), (z * 1.6, 13.2), (z * .6, 13), (z * .2, 10), (z * 1.0, 8.2)], "#5B3B2C"); fillbez(c, [(z * 1.4, 5.4), (z * 3.2, 6.6), (z * 4.6, 7.4), (z * 7.6, 7.5), (z * 7.6, 7.8), (z * 4.8, 8.2), (z * 2.6, 8.2), (z * 1.6, 8.6), (z * 1.2, 7), (z * 1.4, 5.4)], "#5B3B2C")
    fillbez(c, [(-5.2, -2.3), (-3.6, -1.3), (-3.1, .8), (-2.9, 3.4), (-2.7, 7), (-2.5, 10), (-2.6, 20), (0, 20), (2.6, 20), (2.5, 10), (2.7, 7), (2.9, 3.4), (3.1, .8), (3.6, -1.3), (5.2, -2.3), (0, -2.0), (-5.2, -2.3)], "#76503A"); fillbez(c, [(1.2, -2), (1.7, .8), (1.4, 3.4), (1.5, 7), (1.3, 10), (1.5, 20), (2, 20), (2.4, 20), (2.6, 20), (2.5, 10), (2.7, 7), (2.9, 3.4), (3.1, .8), (3.6, -1.3), (5.2, -2.3), (3, -2.1), (1.2, -2)], "#5A3A2C")
    for _ in range(230): x, y = r.uniform(-2.7, 2.7), r.uniform(-1.6, 15); line(c, [(x, y), (x + r.uniform(-.12, .12), y + .4), (x + r.uniform(-.2, .2), y + r.uniform(.6, 1.5))], r.uniform(.03, .09), ("#946A4A", "#3F2820", "#87603F")[r.integers(3)], .55)
    for _ in range(110): disc(c, -2.9 + abs(r.normal(0, .5)), r.uniform(-1.6, 6), r.uniform(.04, .13), "#7F9450", .55)
    for _ in range(260): x = r.uniform(-5.5, 5.5); y = -1.55 - .1 * abs(x) - r.random() * 1.6; line(c, [(x, y), (x + r.uniform(-.1, .1), y + r.uniform(.2, .45))], .055, ("#7F9A4C", "#5E7F3E", "#A9A858")[r.integers(3)], .9)
    for i in range(6):                                            # tree fungus: a shelf beside each rung
        y = RY[i] - .10; fillbez(c, [(-2.0, y - .5), (-3.0, y - .55), (-4.9, y - .35), (-5.0, y - .05), (-4.9, y + .12), (-2.6, y + .14), (-2.0, y + .1), (-2.0, y), (-2.0, y - .2), (-2.0, y - .5)], "#A8643A"); fillbez(c, [(-2.0, y - .16), (-3.0, y - .2), (-4.7, y - .15), (-5.0, y - .02), (-4.9, y + .14), (-2.6, y + .16), (-2.0, y + .12), (-2.0, y + .05), (-2.0, y), (-2.0, y - .16)], "#E3AE6C")
    for i in range(620):
        x = r.uniform(-17.5, 17.5); y = 13.6 + (3.6 * (1 - i / 260) if i < 260 else 0) + r.normal(0, .8) + .09 * abs(x) * .4; disc(c, x, y + 1.2, r.uniform(.25, .7), ("#6E8A3E", "#8D9A4C", "#566F38", "#A9AE58")[r.integers(4)], .8)
def _big(m, name, fn, x0, x1, y0, y1, _kept={}):
    if (name, m.W) not in _kept:
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, int((x1 - x0) * m.px), int((y1 - y0) * m.px)); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.scale(m.px, -m.px); c.translate(-x0, -y1); fn(c); s.flush(); _kept[name, m.W] = s
    return _kept[name, m.W]
def willow(m, c, t, x, y, z, w=None, signs=(1,) * 6, date=0., sk=1., lit=.35, light=0., glint=None, sway=0.):
    """The tree seen by a camera at (x, y) and z times as large. Leaves the caller INSIDE that view: call inside view(c, x, y, z)."""
    c.save(); c.translate(-17, 19.25); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(_big(m, "willow", _willow, -17, 17, -4.75, 19.25), 0, 0); c.paint(); c.restore()
    for i in range(50):                                            # long hanging branches left and right of the ladder
        q = U[200 + i]; X = lerp(-17, 17, (i + q[0]) / 50); Y0 = 13.6 + .5 * q[1]
        if abs(X) < 3.4 or abs(X - x) > 7.6 / z + 1: continue
        L = 3.0 + 7.5 * q[2] * clip(abs(X) / 9, .3, 1); pts = [(X + (.05 + .03 * L) * sin(.7 * t + X + 2 * q[3]) * (j / 12) ** 1.6 * 1.6, Y0 - L * j / 12) for j in range(13)]; col = mix("#6E8A3E", "#B5B45E", q[4]); line(c, pts, .05, mix(col, "#3A3A24", .4)); [line(c, [(px, py), (px + s * .17, py - .32)], .10, col) for px, py in pts[1:] for s in (-1, 1)]
    dusk(c, light)
    ladder(c, 0, -2.1, 13.4, RY, 2.3); lamp(c, 2.75, RY[5] + 1.35, .95, t, 1., 5, 1 + .5 * lit)
    if w:
        for i, k in enumerate(RUNGS): signs[i] > .01 and enamel(c, w[k], 1.42, RY[i] - .02, sk, signs[i], ((t - glint[i]) / .8 if glint else 0), -1)
        if date > .01: X, Y = -9.75, 5.2; u = .03 * sin(1.3 * t); c.save(); c.translate(X, 13); c.rotate(u); [line(c, [(z_ * 2.6, 0), (z_ * 2.6, Y - 13 + .6)], .07, "#5A3E2A", date) for z_ in (-1, 1)]; enamel(c, w["date"], 0, Y - 13, sk * .87, date); c.restore()
def protein(c, x, y, k, t, a=1.):
    """A folded ribbon that slowly turns: an illustration, not a real protein."""
    P = []
    for i in range(150): u = i / 149; w = 2 * PI * 7 * u; r = .16; X = .75 * sin(2 * PI * 1.5 * u + .6) + r * cos(w); Y = .62 * cos(2 * PI * 1.1 * u) + r * sin(w) * .8; Z = .6 * sin(2 * PI * 2.2 * u + 1); P.append((X * cos(.7 * t) + Z * sin(.7 * t), Y, -X * sin(.7 * t) + Z * cos(.7 * t), u))
    with at(c, x, y, k):
        for p, q in sorted(zip(P[:-1], P[1:]), key=lambda e: e[0][2]): line(c, [p[:2], q[:2]], .17, mix(mix("#C4683C", "#E9C46A", p[3]), "#4A2A20", .30 * clip(.5 - .6 * p[2])), a)
def roll(c, x, y, w, h, off, a=1., seed=0, ticks=0., tilt=0.):
    """A strip of paper with written lines running past. off: how far it has run. ticks: how many of the lines, from the bottom, carry a tick."""
    with at(c, x, y, 1, tilt):
        rect(c, .10, -.08, w, h, "#2A1810", .35 * a); g = cairo.LinearGradient(-w / 2, 0, w / 2, 0); [g.add_color_stop_rgba(q, *rgb(k), a) for q, k in ((0, "#E8D6B0"), (.12, "#FFF9E6"), (.85, "#FFF6DE"), (1, "#DCC79C"))]; c.set_source(g); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
        c.save(); c.rectangle(-w / 2, -h / 2, w, h); c.clip(); d = .30; i0 = int(np.floor(off / d)); n = int(h / d) + 2
        for i in range(i0, i0 + n):
            Y = h / 2 - ((i * d) - off); q = U[(i * 7 + seed) % 900]; ind = .16 * w * int(3 * q[0]) * .5; X = -w / 2 + .10 * w + ind; k = X
            for j in range(4):
                l = w * (.06 + .15 * q[j + 1])
                if k + l < w * .36: line(c, [(k, Y), (k + l, Y)], .075, ("#7A5A44", "#B5604C", "#7F8A44", "#A8793A")[int(4 * q[5 - j])], .85 * a)
                k += l + .10
            if ticks > 0 and Y < -h / 2 + ticks * h: tick(c, w * .43, Y, .22, 1.)
        c.restore()
def splash(c, x, y, t, k=1.):
    if 0 < t < 1.1:
        for i in range(14): q = U[600 + i]; vx = 2.6 * (q[0] - .5); vy = 2.2 + 2.2 * q[1]; Y = y + k * (vy * t - 4.2 * t * t); Y > y - .1 and disc(c, x + k * vx * t, Y, .07 * k * (1 + q[2]), "#FFF3D6", .9 * (1 - t))
    ripples(c, t, [(x, y, 0, 1.3 * k)])
def bank(m, c, s, up=0., trunk=1.):
    """The grass in front of the pond."""
    t = s; pond(m, c, s, trunk=trunk); strands(c, s, long=.7, seed=9); c.save(); c.translate(0, up); fillbez(c, [(-9, -2.0), (-6, -1.55), (-3, -1.4), (0, -1.45), (3, -1.4), (6, -1.55), (9, -2.0), (9.5, -6), (9, -9), (0, -9), (-9, -9), (-9.5, -6), (-9, -2.0)], "#5C7D40"); [line(c, [(X := -8 + 16 * U[i, 0], Y := -1.5 - 2.6 * U[i, 1]), (X + .05 * sin(t + i), Y + .2 + .2 * U[i, 2])], .055, ("#7F9A4C", "#5E7F3E", "#A9A858")[i % 3], .9) for i in range(170)]; [(disc(c, -7.6 + 15.2 * U[200 + i, 0], -1.75 - 2.2 * U[200 + i, 1], .085, ("#F8EDD6", "#F2B8A0", "#F0C36B")[i % 3]), disc(c, -7.6 + 15.2 * U[200 + i, 0], -1.75 - 2.2 * U[200 + i, 1], .035, "#C9853A")) for i in range(46)]; c.restore()


# ---------------------------------------------------------------- the medicine
def _lungs():
    r = np.random.default_rng(8); seg, leaf = [], []; half = lambda v: (.30 + .62 * sin(PI * min(1, v * .62 + .16)) ** 1.1) * (1 - .55 * max(0, v - .82) / .18)       # half width of one lung, v = 0 at its tip, 1 at its foot
    for z in (-1, 1):
        for _ in range(330):
            v = r.random(); u = r.uniform(-1, 1); leaf.append((z * (.42 + half(v) * (1 + u) * (.92 if z > 0 else .84)) + r.normal(0, .02), 1.05 - 2.75 * v - (.30 * (u + 1) / 2 * v), r.uniform(.10, .17), r.random()))
        seg.append((0, 1.25, z * .50, .75, .19)); seg.append((z * .50, .75, z * .95, -.05, .15)); seg.append((z * .95, -.05, z * 1.15, -1.1, .10))
        for (x, y), ends in (((z * .72, .36), ((.62, .85), (1.35, .55))), ((z * .95, -.05), ((1.75, -.1), (.62, -.55))), ((z * 1.05, -.6), ((1.85, -.95), (.70, -1.2))), ((z * 1.15, -1.1), ((1.75, -1.55), (.95, -1.6)))):
            for ex, ey in ends: seg.append((x, y, z * ex, ey, .075)); [seg.append(((x + z * ex) / 2, (y + ey) / 2, z * ex + r.normal(0, .16), ey + d * .28, .045)) for d in (-1, 1)]
    return sorted(seg, key=lambda q: q[4]), leaf
LUNG = _lungs()
def lungs(c, x, y, k, t, scar=0., spot=0., heal=0., a=1.):
    """A pair of lungs grown like a tree. scar: how much has turned to pale, stiff tissue, from the tips inwards."""
    b = 1 + (.035 - .02 * scar) * sin(1.5 * t)
    with at(c, x, y, k):
        c.save(); c.scale(b, 1 + (b - 1) * .6); line(c, [(0, 2.4), (0, 1.25)], .30, "#A85A48", a); [line(c, [(-.13, 1.4 + .17 * j), (.13, 1.4 + .17 * j)], .05, "#F2C2A0", a) for j in range(6)]
        for X, Y, r, q in LUNG[1]: z = clip(2.2 * scar * (.5 + .5 * clip((.7 - Y) / 2.4)) - q) * (1 - heal * (q > .45)); disc(c, X, Y, r * (1 + .15 * sin(1.5 * t + 5 * q)) * (1 - .25 * z), mix(mix("#F6B09A", "#E8745A", q), "#D3C9B4", z), .92 * a)
        for x0, y0, x1, y1, w in LUNG[0]: line(c, [(x0, y0), (x1, y1)], w, mix("#B5604C", "#A39A88", .8 * scar), .9 * a)
        if spot > .01: X, Y, r, q = LUNG[1][400]; glow(c, X, Y, .8 * spot, "#FFF0A8", (.8 + .2 * sin(5 * t)) * a); c.new_path(); ink(c, "#FFF9E0", spot * a); c.set_line_width(.06); c.arc(X, Y, .28 + .03 * sin(5 * t), 0, 7); c.stroke()
        c.restore()
SPOT = LUNG[1][400][:2]
def molecule(c, x, y, k, t, a=1., grown=1.):
    """Rings and sticks, invented: it stands for a molecule and shows none in particular."""
    P = [(cos(PI / 6 + i * PI / 3), sin(PI / 6 + i * PI / 3)) for i in range(6)]; Q = [(p[0] * .9 + 2.6, p[1] * .9 + 1.45) for p in P]; pts = P + Q + [(-1.75, 1.0), (-1.7, -1.05), (4.2, .75)]; E = [(i, (i + 1) % 6) for i in range(6)] + [(6 + i, 6 + (i + 1) % 6) for i in range(6)] + [(0, 9), (2, 12), (3, 13), (11, 14)]
    with at(c, x, y, k, .15 * sin(.9 * t)):
        c.translate(-1.1, -.6)
        for n, (i, j) in enumerate(E): f = clip(grown * 1.4 * len(E) / 1.4 - n); f > 0 and line(c, [pts[i], (lerp(pts[i][0], pts[j][0], f), lerp(pts[i][1], pts[j][1], f))], .20, "#8A5A3A", a)
        for i, p in enumerate(pts): f = clip(grown * len(pts) * 1.1 - i); f > 0 and (disc(c, *p, .32 * f, "#5A3424", a), disc(c, *p, .27 * f, ("#E9C46A", "#F2E3BC", "#D9584A")[(i * 5) % 3 if i > 5 else i % 2], a), disc(c, p[0] - .08, p[1] + .09, .08 * f, "#FFFFFF", .7 * a))


# ---------------------------------------------------------------- the kitchen, the robots, the drawer
def _kitchen(c):
    fade(c, 0, 1.0, 18, 8.4, [(0, "#E9B97A", 1), (1, "#F6DCA8", 1)]); r = np.random.default_rng(4)
    for i in range(-10, 11):
        for j in range(-1, 6): box(c, i * .95 + .47 * (j % 2), j * .62 + .1, .88, .55, .06, mix("#F8E6C0", "#E8C08A", r.random()), .8)
    box(c, -3.9, 1.9, 4.2, 2.9, .12, "#8A5A34"); fade(c, -3.9, 1.9, 3.8, 2.5, [(0, "#FBCB8C", 1), (1, "#FFF0C8", 1)]); [_leafclump(c, r, x, .65, 1.5, 1.0, ("#8C9A50", "#A9AE58"), 26) for x in (-5.0, -3.9, -2.9)]; rect(c, -3.9, .48, 4.2, .20, "#8A5A34"); line(c, [(-3.9, .5), (-3.9, 3.3)], .10, "#8A5A34"); line(c, [(-5.9, 1.95), (-1.9, 1.95)], .10, "#8A5A34")
    box(c, 3.4, 2.65, 5.4, .18, .05, "#8A5A34"); [(box(c, x, 3.05, .55, .62, .12, q), box(c, x, 3.40, .42, .12, .04, "#8A5A34")) for x, q in ((1.4, "#C4683C"), (2.2, "#E9C46A"), (3.0, "#7F9A62"))]; [disc(c, x, 3.07, .30, q) for x, q in ((4.2, "#F1E3C0"), (4.7, "#E3A97C"), (5.2, "#F1E3C0"))]
    rect(c, 0, -3.6, 18, 4.2, "#9A6238"); rect(c, 0, -1.62, 18, .34, "#C98A50"); rect(c, 0, -1.42, 18, .07, "#E8B47A"); [line(c, [(x, -1.9), (x, -5)], .05, "#7A4A2A") for x in np.arange(-7.5, 8, 3)]; [disc(c, x + q, -2.5, .11, "#E8C48A") for x in np.arange(-7.5, 8, 3) for q in (-.35, .35)]
def bowl(c, x, y, k=1., a=1.): fillbez(c, [(x - .62 * k, y + .55 * k), (x - .6 * k, y + .1 * k), (x - .3 * k, y), (x, y), (x + .3 * k, y), (x + .6 * k, y + .1 * k), (x + .62 * k, y + .55 * k), (x + .3 * k, y + .5 * k), (x - .3 * k, y + .5 * k), (x - .62 * k, y + .55 * k)], "#C9543C", a); line(c, [(x - .60 * k, y + .54 * k), (x + .60 * k, y + .54 * k)], .09 * k, "#F0A078", a); [disc(c, x + q * k, y + .28 * k, .05 * k, "#F8E0B8", a) for q in (-.3, 0, .3)]
def arm(c, hx, hy, grip=0., a=1., X=4.7, Y=-1.42):
    """A two-part arm bolted to the worktop; its gripper is at (hx, hy)."""
    sx, sy = X, Y + 1.0; dx, dy = hx - sx, hy + .75 - sy; d = min(np.hypot(dx, dy), 5.9); L = 3.0; u = np.arctan2(dy, dx); v = np.arccos(clip(d / (2 * L), -1, 1)); ex, ey = sx + L * cos(u - v), sy + L * sin(u - v); ex, ey = (ex, ey) if ey > sy else (sx + L * cos(u + v), sy + L * sin(u + v)); wx, wy = sx + d * cos(u), sy + d * sin(u)
    if a < .99: c.push_group()
    box(c, X, Y + .16, 1.5, .34, .08, "#6E5A48"); box(c, X, Y + .6, .8, .9, .15, "#E8DCC0"); line(c, [(sx, sy), (ex, ey)], .52, "#B89A6E"); line(c, [(sx, sy + .06), (ex, ey + .06)], .36, "#F3E8CF"); line(c, [(ex, ey), (wx, wy)], .42, "#B89A6E"); line(c, [(ex, ey + .05), (wx, wy + .05)], .28, "#F3E8CF"); [(disc(c, p, q, .32, "#8A6A44"), disc(c, p, q, .18, "#E3B25E")) for p, q in ((sx, sy), (ex, ey), (wx, wy))]
    g = lerp(.42, .24, grip); box(c, wx, wy - .32, .66, .22, .06, "#6E5A48"); [line(c, [(wx + z * .28, wy - .38), (wx + z * g, wy - .60), (wx + z * g * .8, wy - .86)], .11, "#6E5A48") for z in (-1, 1)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
def kitchen(m, c, t, gone=(0., 0., 0.)):
    """The arm takes the bowl to the plate again and again; every eight-tenths of a round it starts anew. gone: bowl, plate, arm fade."""
    lay(m, c, still(m, "kitchen", _kitchen, 1.3)); P = 5.2; u = (t % P) / P; a, b = (-1.6, -1.40), (1.6, -1.26); pick, go, put, back = ease(.05, .20, u), ease(.26, .52, u), ease(.55, .66, u), ease(.70, .95, u); lift = ease(.22, .30, u) * (1 - ease(.50, .62, u)); held = .21 < u < .66
    disc_ = 1 - gone[1]; c.save(); c.translate(1.6, -1.36); c.scale(1, .16); disc(c, 0, 0, 1.15, "#B9925E", disc_); disc(c, 0, .22, 1.12, "#FFF8E8", disc_); disc(c, 0, .22, .74, "#F0E2C0", disc_); c.restore()
    bx, by = lerp(a[0], b[0], go), lerp(a[1], b[1], go) + 1.5 * lift; bx, by = (a[0], a[1]) if u > .97 or u < .21 else (bx, by); f = 1 - ease(.88, .93, u) + ease(.95, 1, u); bowl(c, bx, by, 1, f * (1 - gone[0])); hx = lerp(lerp(a[0], b[0], go), a[0], back); hy = lerp(1.0, -.78, pick) if u < .22 else (by + .62 if held else lerp(b[1] + .62, 1.0, ease(.67, .80, u))); arm(c, hx, hy, ease(.17, .21, u) * (1 - ease(.64, .67, u)), 1 - gone[2])
def duck(c, x, y, k=1., turn=0., a=1.):
    with at(c, x, y, k, turn): fillbez(c, [(-.5, .3), (-.45, 0), (-.1, -.05), (.1, -.05), (.45, -.02), (.5, .25), (.35, .42), (.2, .5), (0, .38), (-.2, .38), (-.4, .38), (-.62, .52), (-.5, .3)], "#F2C04A", a); disc(c, .26, .62, .25, "#F2C04A", a); poly(c, [(.46, .66), (.72, .56), (.46, .50)], "#D9743A", a); disc(c, .32, .70, .045, "#2B1A20", a); fillbez(c, [(-.3, .25), (-.2, .1), (.1, .1), (.18, .25), (.1, .32), (-.2, .32), (-.3, .25)], "#DDA236", a)
def chest(c, x, y, k, open_=0., toy=1.):
    """A chest of drawers standing on y; the top drawer slides out towards the left."""
    with at(c, x, y, k):
        box(c, 0, 1.35, 2.5, 2.6, .10, "#7A4A2A"); box(c, 0, 2.70, 2.8, .20, .06, "#A86E42"); [(box(c, 0, .62 + .72 * j, 2.2, .62, .06, "#A8693C"), disc(c, 0, .62 + .72 * j, .09, "#E8C48A")) for j in range(2)]; rect(c, 0, 2.14, 2.2, .62, "#3A2418"); o = 1.15 * open_
        toy > .01 and duck(c, -1.15 - o * .45, 2.18, .62 * toy); box(c, -o, 2.05, 2.2, .52, .06, mix("#A8693C", "#D9945A", .5 * open_)); disc(c, -o, 2.05, .09, "#E8C48A"); [line(c, [(s * 1.0, .05), (s * 1.0, -.12)], .16, "#5A3420") for s in (-1, 1)]
def walker(c, x, y, k, t, hand=(1.6, 1.9), look=0., bend=0., glad=0., step=0.):
    """A machine on two legs, its feet on y. hand: where its right hand is, from its own middle."""
    W, S, J = "#F0E4CC", "#C9B48E", "#B07B3E"
    with at(c, x, y, k):
        c.save(); c.scale(1, .16); disc(c, 0, 0, 1.2, "#1E2A1C", .35); c.restore()
        for s in (-1, 1): q = .12 * sin(6 * t + (s > 0) * PI) * step; line(c, [(s * .34, 1.75), (s * .46 + q, .95), (s * .40 + q, .20 + .12 * max(0, q * 8))], .36, S); line(c, [(s * .34, 1.75), (s * .46 + q, .95)], .26, W); disc(c, s * .46 + q, .95, .17, J); box(c, s * .44 + q + .06, .10 + .12 * max(0, q * 8), .62, .24, .10, "#5E4A3A")
        with at(c, 0, 1.75, 1, -.22 * bend + .015 * sin(2 * t)):
            sh = (-.62, 1.32); line(c, [sh, (-1.0, .72), (-.86, .10 + .05 * sin(2 * t))], .26, S); disc(c, -1.0, .72, .15, J); disc(c, -.86, .06, .15, "#5E4A3A")
            fillbez(c, [(-.42, 0), (-.7, .5), (-.78, 1.1), (-.62, 1.5), (-.3, 1.62), (.3, 1.62), (.62, 1.5), (.78, 1.1), (.7, .5), (.42, 0), (.2, -.12), (-.2, -.12), (-.42, 0)], W); box(c, 0, .95, .72, .42, .10, "#D9A65C"); [disc(c, -.2 + .2 * j, .95, .06, "#FFF3CC" if (t * 1.5 + j) % 3 < 1.4 else "#A8743A") for j in range(3)]
            rect(c, 0, 1.70, .24, .22, S); box(c, .06 * look, 2.16, 1.0, .82, .30, W); box(c, .10 * look, 2.16, .80, .46, .20, "#3A2A24"); [disc(c, .10 * look + s * .19, 2.17, .085, "#FFD58A") for s in (-1, 1)]; line(c, [(.0, 2.57), (.0, 2.78)], .05, S); disc(c, 0, 2.82, .08, J)
            hx, hy = hand[0], hand[1] - 1.75; sx, sy = .64, 1.32; ex, ey = (sx + hx) / 2 + .05, (sy + hy) / 2 - .38; line(c, [(sx, sy), (ex, ey), (hx, hy)], .26, S); line(c, [(sx, sy), (ex, ey)], .17, W); disc(c, sx, sy, .19, J); disc(c, ex, ey, .15, J); [line(c, [(hx, hy), (hx + .20 * cos(u), hy + .20 * sin(u))], .09, "#5E4A3A") for u in (-.9, 0, .7)]; disc(c, hx, hy, .12, "#5E4A3A")
def waves(m, c, fn, t, amp, soft=1., box_=None):
    """Whatever fn paints, seen as a reflection: the picture is cut into thin strips that slide to and fro."""
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, m.W, m.H); q = cairo.Context(s); q.set_line_cap(cairo.LINE_CAP_ROUND); q.set_line_join(cairo.LINE_JOIN_ROUND); q.translate(m.W / 2, m.H / 2); q.scale(m.px, -m.px); fn(q); s.flush(); n = 160; h = m.H / n; c.save(); c.scale(1 / m.px, -1 / m.px); c.translate(-m.W / 2, -m.H / 2)
    for i in range(n): y = i * h; o = amp * m.px * (sin(.55 * i + 5 * t) * .6 + sin(.21 * i - 3.1 * t)); c.save(); c.rectangle(-m.W, y, 3 * m.W, h + .7); c.clip(); c.set_source_surface(s, o, .5 * amp * m.px * sin(.3 * i + 4 * t)); c.paint_with_alpha(soft); c.restore()
    c.restore()
def field(c, s, n=320., k=1., order=5, clear=True):
    """320 lanterns, 32 in a row, ten rows, the nearer ones larger; n of them are lit, in a shuffled order. clear: room for a frog in the middle."""
    R = np.random.default_rng(order)
    for i in range(320):
        r, j = divmod(i, 32); d = r / 9; X = (j - 15.5 + .5 * (r % 2)) * lerp(.44, .62, d); Y = lerp(.30, -3.45, d ** 1.15); on = clip(n - R.integers(320) * .92)
        if clear and Y < -1.0: X = np.sign(X) * (1.9 + abs(X) * .74)
        lantern(c, X, Y, lerp(.30, .52, d) * k, s, on, on)
