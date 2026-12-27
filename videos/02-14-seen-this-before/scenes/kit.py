"""Pieces shared by the scenes of 2.14: the twelve drawings, their tiles and notes, the attention maps, and the brick skyline.

Arrows, blocks, beams and the single river are those of 2.2, the machine is 2.1's. Orange asks, teal is found, violet is handed over, blue is only the river.
"""
import json, pathlib, sys, types
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
import machine as M


def _borrow():
    """2.2's kit without its example numbers, which live in a data folder that doesn't travel with us."""
    f = HERE.parents[1] / "02-02-queries-keys-values" / "scenes" / "kit.py"; m = types.ModuleType("kit22"); m.__file__ = str(f); src = "\n".join("TOY, CELLS = {}, []" if l.startswith("TOY = ") else "CUP = BOT = None" if l.startswith("CUP, BOT") else l for l in f.read_text().splitlines())
    exec(compile(src, str(f), "exec"), m.__dict__); return m


K22 = _borrow(); query, key, block, pop, redraw, everything_out, River, strip = (getattr(K22, n) for n in "query key block pop redraw everything_out River strip".split())
ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, WARM, EDGE, TEALTEXT = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#B9C0D0", "#1B1F2B", "#FFF6DA", "#4A5268", "#3CC9BD"
A = lambda x, y: np.array([x, y, 0.]); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
WORDS12 = "pencil needle tent umbrella lamp spoon crown castle feather apple fish bottle".split()
def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(9)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]


def plate(s, x, y, size=28, color=INK, edge="#59617A"):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .14, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color="#0E1017", fill_opacity=.95).move_to([x, y, 0]), t).set_z_index(6)


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; same = dict(zip("one two three four five six seven eight nine ten eleven twelve thirteen nineteen".split(), "1 2 3 4 5 6 7 8 9 10 11 12 13 19".split())); norm = lambda s: (lambda t: same.get(t, t))("".join(c for c in s.lower() if c.isalnum()))
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


class S(TimedScene):
    """self.on("c1", "minus") waits for a word; self.p(...) plays; self.left(...) is the time until a word."""
    T, sid = {}, ""
    def setup(self): super().setup(); self.w = cues(self.sid, self.T)
    def on(self, k, word=None, nth=1, d=-.15): self.until(self.w(k, word, nth, d))
    def left(self, k, word=None, nth=1, d=-.15, least=.4): return max(least, self.w(k, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def close(self, end, t=.35): self.until(end - t - .05); everything_out(self, t=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- the twelve drawings, each in a box one unit high
def _l(*p, c=False, w=5, f=0.): m = VMobject(stroke_color=INK, stroke_width=w, fill_color=INK, fill_opacity=f).set_points_as_corners([A(*q) for q in (p + (p[:1] if c else ()))]); m.joint_type = LineJointType.ROUND; m.cap_style = CapStyleType.ROUND; return m
def _s(*p, w=5, f=0.): m = VMobject(stroke_color=INK, stroke_width=w, fill_color=INK, fill_opacity=f).set_points_smoothly([A(*q) for q in p]); m.cap_style = CapStyleType.ROUND; return m
def _dot(x, y, r): return Circle(r, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x, y, 0])


def _draw(n):
    if n == "pencil": g = VGroup(_l((-.10, .30), (.10, .30), (.10, -.28), (0, -.52), (-.10, -.28), c=True), _l((-.10, -.28), (.10, -.28)), _l((-.10, .30), (-.10, .48), (.10, .48), (.10, .30)), _l((0, .30), (0, -.28), w=3), _l((-.035, -.44), (0, -.52), (.035, -.44), c=True, f=1.)); return g.rotate(-.6)
    if n == "needle": g = VGroup(_l((-.035, .5), (.035, .5), (.045, .32), (0, -.55), (-.045, .32), c=True, w=4, f=.25), _l((0, .44), (0, .33), w=3), _s((0, .40), (.22, .46), (.36, .28), (.20, .10), (.34, -.10), (.24, -.30), w=4)); return g.rotate(-.45)
    if n == "tent": return VGroup(_l((0, .42), (-.58, -.42), (.58, -.42), c=True), _l((0, .42), (-.17, -.42)), _l((0, .42), (.17, -.42)), _l((0, .42), (0, .55), (.2, .49), (0, .43)))
    if n == "umbrella": return VGroup(_s((-.55, .02), (-.42, .36), (0, .52), (.42, .36), (.55, .02)), _s((-.55, .02), (-.37, .11), (-.19, .02)), _s((-.19, .02), (0, .11), (.19, .02)), _s((.19, .02), (.37, .11), (.55, .02)), _l((0, .52), (0, -.38)), _s((0, -.38), (.03, -.50), (.13, -.52), (.20, -.42)))
    if n == "lamp": return VGroup(_l((-.2, .5), (.2, .5), (.38, .08), (-.38, .08), c=True, f=.25), _l((0, .08), (0, -.42)), _l((-.26, -.47), (.26, -.47)), _l((.2, .08), (.2, -.1), w=3))
    if n == "spoon": return VGroup(Ellipse(width=.34, height=.48, stroke_color=INK, stroke_width=5, fill_color=INK, fill_opacity=.18).move_to([0, .29, 0]), _l((0, .05), (0, -.55), w=8)).rotate(-.35)
    if n == "crown": return VGroup(_l((-.46, -.34), (-.52, .24), (-.23, -.02), (0, .38), (.23, -.02), (.52, .24), (.46, -.34), c=True, f=.12), _l((-.44, -.18), (.44, -.18), w=4), _dot(-.52, .29, .06), _dot(0, .44, .06), _dot(.52, .29, .06))
    if n == "castle": t = lambda x: _l((x - .15, -.45), (x - .15, .32), (x - .17, .32), (x - .17, .48), (x - .08, .48), (x - .08, .39), (x + .08, .39), (x + .08, .48), (x + .17, .48), (x + .17, .32), (x + .15, .32), (x + .15, -.45), f=.12); return VGroup(t(-.39), t(.39), _l((-.24, .12), (-.12, .12), (-.12, .20), (0, .20), (0, .12), (.12, .12), (.12, .20), (.24, .20)), _l((-.54, -.45), (.54, -.45)), VGroup(ArcBetweenPoints(A(.12, -.22), A(-.12, -.22), angle=PI, stroke_color=INK, stroke_width=5), _l((-.12, -.22), (-.12, -.45)), _l((.12, -.22), (.12, -.45))), _l((-.39, .02), (-.39, .16), w=5), _l((.39, .02), (.39, .16), w=5))
    if n == "feather": return VGroup(_s((-.02, -.30), (-.20, -.10), (-.22, .20), (-.05, .46), (.08, .55), (.17, .36), (.20, .08), (.12, -.16), (-.02, -.30), w=5, f=.12), _s((.07, .50), (.02, .10), (-.04, -.55), w=4), *[_l((.02 + .004 * k, .22 - .16 * k), (-.17 + .02 * k, .34 - .16 * k), w=3) for k in range(3)], *[_l((.02, .14 - .16 * k), (.17 - .02 * k, .26 - .16 * k), w=3) for k in range(3)]).rotate(-.35)
    if n == "apple": return VGroup(_s((0, .20), (-.22, .28), (-.42, .10), (-.38, -.24), (-.18, -.48), (0, -.42), (.18, -.48), (.38, -.24), (.42, .10), (.22, .28), (0, .20), f=.12), _s((0, .20), (.02, .38), (.08, .50)), _s((.06, .36), (.20, .46), (.34, .40), (.22, .30), (.06, .36), w=4, f=.3))
    if n == "fish": return VGroup(_s((-.52, 0), (-.25, .26), (.08, .26), (.36, 0), (.08, -.26), (-.25, -.26), (-.52, 0), f=.12), _l((.33, .02), (.60, .26), (.53, 0), (.60, -.26), (.33, -.02)), _dot(-.30, .06, .045), _s((-.10, .16), (-.04, 0), (-.10, -.16), w=4))
    if n == "bottle": return VGroup(_l((-.09, .52), (.09, .52), (.09, .24), (.23, .06), (.23, -.52), (-.23, -.52), (-.23, .06), (-.09, .24), c=True, f=.10), _l((-.13, .52), (.13, .52), w=8), _l((-.23, -.08), (.23, -.08), w=4), _l((-.23, -.34), (.23, -.34), w=4))


ART = {n: _draw(n) for n in WORDS12}


def art(n, x=0., y=0., s=1., color=INK, thick=1.):
    """One drawing. s is its height in units; lines get thinner with it."""
    g = ART[n].copy().scale(s).move_to([x, y, 0]); f = min(1.7, max(.42, s ** .75)) * thick
    for m in g.family_members_with_points(): m.set_stroke(color, m.get_stroke_width() * f); m.set_fill(color, m.get_fill_opacity())
    return g


def card(n, x, y, s=1., color=INK, name=True, fill=PANEL, dim=1.):
    """A token of our list: the drawing on a tile, its word below. s = 1 is one unit wide."""
    h = 1.25 * s if name else s; r = RoundedRectangle(width=s, height=h, corner_radius=.12 * s, stroke_color=color, stroke_width=2 + 1.2 * s, fill_color=fill, fill_opacity=1).move_to([x, y, 0]); g = VGroup(r)
    if n: g.add(art(n, x, y + (.13 * s if name else 0), .66 * s))
    if n and name: t = label(n, x, y - .53 * s, (17 if len(n) < 8 else 14.6) * s, INK); g.add(t)
    return g


def note(n, x, y, s=.5, color=INK):
    """The tag that hangs on a river: the drawing of the word before. n = None leaves it empty."""
    w, h = 1.35 * s, s; body = VMobject(stroke_color=color, stroke_width=2 + 2.2 * s, fill_color="#2A2140" if n else "#12151E", fill_opacity=1).set_points_as_corners([A(-w * .62, 0), A(-w * .36, h / 2), A(w / 2, h / 2), A(w / 2, -h / 2), A(-w * .36, -h / 2), A(-w * .62, 0)])
    g = VGroup(body, Circle(.06 * s, stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0).move_to([-w * .42, 0, 0]))
    if n: g.add(art(n, w * .08, 0, .74 * s))
    return g.shift(A(x, y))


def pack(n, x, y, s=.62):
    """A value: the violet block, with what's in it drawn on it."""
    return VGroup(*[Square(s * q, stroke_width=0, fill_color=VIOLET, fill_opacity=o).round_corners(s * q * .2) for q, o in ((1.5, .10), (1.25, .16))], Square(s, stroke_color=VIOLET, stroke_width=3, fill_color="#3A2C58", fill_opacity=1).round_corners(s * .18), *([art(n, 0, 0, .72 * s)] if n else [])).move_to([x, y, 0]).set_z_index(7)


def ray(a, b, w=1., color=WARM, bend=.32, most=9.):
    """Light from the word that looks (a) to the word it finds (b)."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; c = CubicBezier(a, a + A(d[0] * .10, d[1] * bend), b - A(d[0] * .10, d[1] * bend), b, stroke_color=color, stroke_width=1.5 + most * w, stroke_opacity=.35 + .62 * w); return VGroup(c.copy().set_stroke(color, (1.5 + most * w) * 2.6, .11), c)


def hop(x0, x1, y, h=.45, color=WARM, w=5): c = ArcBetweenPoints(A(x0, y), A(x1, y), angle=PI * .75 * (1 if x1 < x0 else -1), stroke_color=color, stroke_width=w); return VGroup(c.copy().set_stroke(color, w * 2.6, .12), c)


# ---------------------------------------------------------------- pictures painted afresh for every frame (as in 2.8)
class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). It is repainted when a number changed. fn(m, c, v) paints on a cairo context whose y runs upwards."""
    def __init__(self, fn, live=False, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(M.TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()


class Attn(ImageMobject):
    """An attention map: rows ask (top to bottom), columns are looked at. The matrices share a shape; mix = 0, 1, 2 ... goes from one to the next.
    rows: how many rows are lit so far   level: light of everything   first: extra light of the first column   night: the mask"""
    def __init__(self, mats, x, y, size, gain=1., **v):
        self.mats = [np.asarray(m, np.float32) for m in (mats if isinstance(mats, list) else [mats])]; self.n = n = self.mats[0].shape[0]; self.size, self.cell = size, size / n; self.xy = (x, y); self.v = {k: ValueTracker(float(z)) for k, z in (dict(rows=n, level=1., mix=0., night=1., gain=gain) | v).items()}
        self.px = config.pixel_height / 8; self.K = K = int(round(size * self.px)); e = (np.arange(K) + .5) / K * n; self.i = e.astype(int); f = (e - self.i) * self.cell * self.px; edge = max(.5, .06 * self.cell * self.px); one = np.clip(np.minimum(f, self.cell * self.px - f) - edge * .5, 0, 1) if n < 60 else np.ones(K); self.cover = (one[:, None] * one[None, :]).astype(np.float32); self.last = None
        super().__init__(np.zeros((K, K, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(size).stretch_to_fit_width(size).move_to([x, y, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh())
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def at(self, i, j): return A(self.xy[0] - self.size / 2 + (j + .5) * self.cell, self.xy[1] + self.size / 2 - (i + .5) * self.cell)
    def fresh(self):
        now = tuple(t.get_value() for t in self.v.values())
        if now == self.last: return self
        self.last = now; q = self["mix"]; a = int(min(q, len(self.mats) - 1)); b = min(a + 1, len(self.mats) - 1); m = self.mats[a] * (1 - (q - a)) + self.mats[b] * (q - a); n = self.n; m = np.clip(m * self["gain"], 0, 1) ** .62 * np.clip(self["rows"] - np.arange(n), 0, 1)[:, None]
        I, J = np.mgrid[:n, :n]; base = np.where((J > I)[..., None], rgb("#161922"), rgb("#262C3C")) if self["night"] > .5 else np.broadcast_to(rgb("#262C3C"), (n, n, 3)); col = base + (rgb(WARM) - base) * m[..., None]; g = col[np.ix_(self.i, self.i)]
        out = np.empty((self.K, self.K, 4), np.uint8); out[..., :3] = np.clip(g, 0, 1) * 255; out[..., 3] = self.cover * 255 * np.clip(self["level"], 0, 1); self.pixel_array = out; return self


# ---------------------------------------------------------------- real numbers
REPEAT, LIST, SHOWN = (json.loads((DATA / f).read_text()) for f in ("repeat.json", "show.json", "words.json")); NAME, PAT = SHOWN["name"], {k: np.array(v) for k, v in SHOWN["shown"]["patterns"].items()}
def finder_maps(): z = np.load(DATA / "show.npz"); return [z[k].astype(np.float32) / 255 for k in ("asis", "keys", "queries")]


def skyline(c, heights, x0, pitch, y0, unit, a=1., grow=None, color=GOLD, fill=.80):
    """Stacks of gold bricks, one for each token. grow: how many stacks have risen."""
    grow = len(heights) if grow is None else grow; ink(c, color, .95 * a); gap = min(.030, unit * .20)
    for j, h in enumerate(heights):
        g = float(ease(0, 1, (grow - j) / 2.2)); h = h * g
        for k in range(int(np.ceil(h - 1e-6))): p = min(1, h - k); c.rectangle(x0 + (j + .5 - fill / 2) * pitch, y0 + k * unit, pitch * fill, max(unit * p - gap, .012))
    c.fill()


# ---------------------------------------------------------------- the list folded into two rows
X12 = -6.05 + 1.1 * np.arange(12)


class Folded:
    """First reading above, second reading below, so that the same words stand under each other."""
    def __init__(self, top=1.9, low=-2.35, s=1.0): self.top, self.low, self.s = top, low, s; self.A = [card(n, x, top, s) for n, x in zip(WORDS12, X12)]; self.B = [card(n, x, low, s) for n, x in zip(WORDS12, X12)]; self.foot = top - .62 * s; self.head = low + .62 * s
    def rung(self, k, j=None, w=1., **a): return ray(A(X12[k], self.head + .04), A(X12[k + 1 if j is None else j], self.foot - .04), w, **a)


class Lamps(VGroup):
    """GPT-2's 144 heads: block 1 at the bottom, twelve heads side by side. L.at(6, 6) is one lamp."""
    def __init__(self, x, y, w=6.6, h=6.2, r=.17, names=True):
        super().__init__(); self.lamp = {(b, k): Circle(r, stroke_color="#59617A", stroke_width=2.2, fill_color="#1B1F2B", fill_opacity=1).move_to([x - w / 2 + (k - .5) * w / 12, y - h / 2 + (b - .5) * h / 12, 0]) for b in range(1, 13) for k in range(1, 13)}; self.add(*self.lamp.values())
        if names: self.names = VGroup(label("block 1", x - w / 2 - .75, y - h / 2 + .5 * h / 12 - .07, 22, SOFT), label("block 12", x - w / 2 - .75, y + h / 2 - .5 * h / 12 - .07, 22, SOFT)); self.add(self.names)
    def at(self, b, k): return self.lamp[(b, k)]
    def glow(self, which, color=GOLD, o=1.): return [self.at(*q).animate.set_fill(color, o).set_stroke(color) for q in which]
    def off(self, which): return [self.at(*q).animate.set_fill("#0A0C11", 1).set_stroke("#3A4154") for q in which]
FINDERS, WRITERS, OTHERS = ([tuple(q) for q in REPEAT["removed"][k]["heads"]] for k in ("after_same", "before", "random"))


def arch(x0, y0, x1, y1, top=3.6, w=9, color=WARM):
    """A beam that rises from one river and comes down at another; its highest point is at top."""
    c = (top - .125 * (y0 + y1)) / .75; m = CubicBezier(A(x0, y0), A(x0, c), A(x1, c), A(x1, y1), stroke_color=color, stroke_width=w); return VGroup(m.copy().set_stroke(color, w * 2.5, .12), m)


def curve(xs, ys, color=INK, w=7): m = VMobject(stroke_color=color, stroke_width=w).set_points_as_corners([A(x, y) for x, y in zip(xs, ys)]); m.joint_type = LineJointType.ROUND; return m
def tower(x, y, n, w=1., h=1., color="#7C8496", fill="#1C202C", gap=.18, sw=3): p = h / n; return VGroup(*[RoundedRectangle(width=w, height=p * (1 - gap), corner_radius=min(.12, p * .25, w * .2), stroke_color=color, stroke_width=sw, fill_color=fill, fill_opacity=1).move_to([x, y - h / 2 + (k + .5) * p, 0]) for k in range(n)])
def crossing(x, y, r=.4, w=10, color=WRONG): return VGroup(*[Line(A(x - r, y - s * r), A(x + r, y + s * r), color=color, stroke_width=w) for s in (1, -1)]).set_z_index(9)
