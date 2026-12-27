"""Pieces shared by the scenes of 2.2. Orange, teal and violet mean the same in every later video:

    query   orange  arrow with an open head       query(a, b)
    key     teal    arrow with a solid head       key(a, b)
    value   violet  small block on a beam         block(...)
    river   blue    column of six named cells     column(word, x, y)
"""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *
sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine/scenes")); import machine      # the machine of 2.1, used as it is

ORANGE, TEAL, VIOLET, BLUE, DEEP, SOFT, PANEL = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#16294F", "#B9C0D0", "#1B1F2B"
TEALTEXT = "#3CC9BD"      # the same teal, lifted so that small type stays readable
TOY = json.loads((DATA / "toy.json").read_text()); CELLS = TOY["cells"]
CUP, BOT = TOY["cup*"], TOY["bottle*"]
FIVE = ["bottle", "into", "cup", "until", "cup"]; SENT = "She poured water from the bottle into the cup until the cup was".split()
A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
num = lambda v: f"{v:g}".replace("-", "−")
mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))


def tag(s="illustration: numbers chosen by hand"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def everything_out(scene, *keep, t=.45):
    k = set(VGroup(*[m for m in keep if isinstance(m, VMobject)]).get_family()) | set(keep); out = [o for o in scene.mobjects if o not in k]
    if out: scene.play(*[FadeOut(o) for o in out], run_time=t)


def redraw(make):
    """always_redraw for a group whose number of parts changes."""
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


# ---- words
def tile(s, x, y, color=INK, size=28, h=.62, w=None, fill=PANEL, width=2):
    t = label(s, x, y - .095, size, color) if s else VGroup(); w = w or (t.width + .40 if s else 1.3)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, y, size=23, gap=.09, x=None, gold=(), h=.54, empty=1.0):
    """The thirteen tiles, centred unless x says where to begin. An empty word leaves an empty tile."""
    g = VGroup(); cx = 0
    for k, s in enumerate(ws):
        t = tile(s, 0, y, GOLD if k in gold else INK, size, h, None if s else empty); t[0].stretch_to_fit_width(t[1].width + .26 if s else empty); t.shift(RIGHT * (cx - t.get_left()[0])); cx = t.get_right()[0] + gap; g.add(t)
    return g.shift(RIGHT * ((-cx + gap) / 2 if x is None else x))


def two(ws, y, gold=(), empty=None):
    """The whole sentence, large, on two lines; empty adds a tile of that width for the guess."""
    return VGroup(*strip(ws[:6], y + .42, 36, .12, h=.76), *strip([*ws[6:], *([""] if empty else [])], y - .50, 36, .12, gold=[k - 6 for k in gold], h=.76, empty=empty or 1))


# ---- arrows
def key(a, b, color=TEAL, width=8, tip=.26, opacity=1.):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d)
    if L < .02: return VGroup(Dot(a, .05, color=color))
    d /= L; n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6); c = b - d * tip
    return VGroup(Line(a, c + d * .03, stroke_width=width, color=color, stroke_opacity=opacity), Polygon(b, c + n * tip * .48, c - n * tip * .48, stroke_width=0, fill_color=color, fill_opacity=opacity))


def query(a, b, color=ORANGE, width=8, tip=.27, opacity=1.):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= max(L, 1e-6); n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6)
    v = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners([b - d * tip + n * tip * .72, b, b - d * tip - n * tip * .72]); v.joint_type = LineJointType.ROUND; v.cap_style = CapStyleType.ROUND
    return VGroup(Line(a, b - d * .03, stroke_width=width, color=color, stroke_opacity=opacity), v)


def grow(make, scene_time=.5):
    """An arrow that grows from its foot; make(f) draws it at a fraction f of its length."""
    f = ValueTracker(.02); m = redraw(lambda: make(f.get_value())); return m, f


# ---- small drawings
def cup_icon(x, y, s=.5, color=SOFT, level=0., fluid="#7FB4FF"):
    b = Polygon(A(-.42, .45), A(.42, .45), A(.32, -.45), A(-.32, -.45), stroke_color=color, stroke_width=3); h = Arc(.22, -PI / 2, PI, stroke_color=color, stroke_width=3).move_to(A(.49, .08)); g = VGroup(h, b)
    return g.scale(s).move_to([x, y, 0])


def bottle_icon(x, y, s=.5, color=SOFT):
    p = [A(-.12, .75), A(.12, .75), A(.12, .38), A(.30, .16), A(.30, -.60), A(-.30, -.60), A(-.30, .16), A(-.12, .38)]
    return VGroup(Polygon(*p, stroke_color=color, stroke_width=3).round_corners(.05), Line(A(-.15, .75), A(.15, .75), stroke_color=color, stroke_width=5)).scale(s).move_to([x, y, 0])


# ---- the river of a word, opened into its six cells
CW, CH = .70, .40


def cell(v, x, y, w=CW, h=CH, color=BLUE, size=20, digits=None, zero=True):
    """One number. Its light is its size; nought stays dark."""
    k = min(1, abs(v)); s = num(round(v, 2)) if digits is None else f"{v:.{digits}f}".replace("-", "−")
    r = RoundedRectangle(width=w, height=h, corner_radius=.05, stroke_color=color, stroke_width=1.6, stroke_opacity=.45 + .55 * k, fill_color=mixc(PANEL, color, .12 + .78 * k), fill_opacity=1).move_to([x, y, 0])
    return VGroup(r, words(s, size, INK if k > .05 else DIM, "SEMIBOLD").move_to([x, y, 0]) if zero or k > .004 else VGroup())


def column(vals, x, y, color=BLUE, w=CW, h=CH, gap=.05, size=20, zero=True, digits=None):
    """Cells from the top (y is the centre of the first) downwards."""
    return VGroup(*[cell(v, x, y - k * (h + gap), w, h, color, size, digits, zero) for k, v in enumerate(vals)])


def cellnames(x, y, h=CH, gap=.05, size=21, color=SOFT):
    return VGroup(*[(lambda t: t.shift(RIGHT * (x - t.get_right()[0])))(label(s, x, y - k * (h + gap) - .07, size, color, "MEDIUM")) for k, s in enumerate(CELLS)])


def pair(v, x, y, color, w=.62, h=.42, size=23, digits=None):
    """Two numbers side by side: a query, a key or a value."""
    return VGroup(*[VGroup(RoundedRectangle(width=w, height=h, corner_radius=.06, stroke_color=color, stroke_width=2, fill_color=mixc(PANEL, color, .22), fill_opacity=1), words(num(a) if digits is None else f"{a:.{digits}f}", size, INK, "SEMIBOLD")).move_to([x + (k - .5) * (w + .04), y, 0]) for k, a in enumerate(v)])


def table(W, x, y, color, w=.56, h=CH, gap=.05, size=19, lit=None):
    """A table of weights: one row per cell of the river, one column per number that comes out."""
    g = VGroup()
    for i, row in enumerate(W):
        r = VGroup()
        for j, v in enumerate(row):
            on = lit is None or i in lit
            r.add(VGroup(Rectangle(width=w, height=h, stroke_color=color, stroke_width=1.2, stroke_opacity=.8 if on else .25, fill_color=mixc(PANEL, color, .08 + .17 * abs(v)), fill_opacity=1 if on else .4), words(num(v), size, INK if v else DIM, "SEMIBOLD").set_opacity(1 if on else .3)).move_to([x + (j - (len(row) - 1) / 2) * w, y - i * (h + gap), 0]))
        g.add(r)
    return g


# ---- the plane where queries and keys meet
class Plane:
    """Right means bottle, up means cup. at(v) turns a pair of numbers into a point."""
    def __init__(self, ox, oy, u=1.2, reach=(-2.3, 2.75, -1.5, 2.55)):
        self.O, self.u = A(ox, oy), u; x0, x1, y0, y1 = reach; at = self.at; g = VGroup()
        for k in range(int(np.ceil(x0)), int(x1) + 1): g.add(Line(at((k, y0)), at((k, y1)), stroke_width=1, color="#252A38"))
        for k in range(int(np.ceil(y0)), int(y1) + 1): g.add(Line(at((x0, k)), at((x1, k)), stroke_width=1, color="#252A38"))
        self.axes = VGroup(Line(at((x0, 0)), at((x1, 0)), stroke_width=2.4, color="#4A5268"), Line(at((0, y0)), at((0, y1)), stroke_width=2.4, color="#4A5268")); self.grid = g
        self.icons = VGroup(bottle_icon(*(at((x1, 0)) + A(.34, 0))[:2], .55), cup_icon(*(at((0, y1)) + A(0, .32))[:2], .52)); self.all = VGroup(g, self.axes, self.icons)

    def at(self, v): return self.O + self.u * A(*v[:2])
    def q(self, v, **k): return query(self.O, self.at(v), **k)
    def k(self, v, **k): return key(self.O, self.at(v), **k)

    def shadow(self, k, q, opacity=.85):
        """The shadow of key k along query q, with the line that drops it."""
        k, q = np.array(k, float), np.array(q, float); g = q / np.linalg.norm(q); p = float(k @ g); s = self.at(p * g)
        return VGroup(Line(self.at(k), s, stroke_width=2, color=GOLD, stroke_opacity=.75), Line(self.O, s, stroke_width=20, color=GOLD, stroke_opacity=opacity if p > 0 else opacity * .5))


# ---- looking back
def beam(x0, x1, y, w, color="#FFF6DA", lift=None, most=17., own=.42):
    """Light from the asking word at x0 back to x1; w is the weight. A look at itself is a small loop."""
    width = 1.2 + most * w; op = .28 + .67 * min(1, w * 1.6)
    if abs(x0 - x1) < .01: p = [A(x0 - .16, y), A(x0 - .5, y + own * 1.9), A(x0 + .5, y + own * 1.9), A(x0 + .16, y)]
    else: lift = lift or .55 + .20 * abs(x0 - x1); p = [A(x0, y), A(x0 + (x1 - x0) * .12, y + lift), A(x0 + (x1 - x0) * .88, y + lift), A(x1, y)]
    c = CubicBezier(*p, stroke_color=color, stroke_width=width, stroke_opacity=op); halo = c.copy().set_stroke(color, width * 2.4, op * .13); return VGroup(halo, c)


def beams(xs, ws, y, asker=-1, least=.003, **k):
    return VGroup(*[beam(xs[asker], x, y, w, **k) if w > least else VGroup() for x, w in zip(xs, ws)])


def block(x, y, s=.26, color=VIOLET, opacity=1.): return VGroup(*[Square(s * q, stroke_width=0, fill_color=color, fill_opacity=o * opacity).round_corners(s * q * .22) for q, o in ((2.0, .08), (1.5, .14), (1, 1))]).move_to([x, y, 0])


def spark(x, y, r=.12, color=VIOLET): return glow_dot([x, y, 0], r, color)


def posts(ps, xs, floor, scale, w=.8, color=INK, opacity=.95):
    return VGroup(*[Rectangle(width=w, height=max(.02, scale * p), stroke_width=0, fill_color=color, fill_opacity=opacity).move_to([x, floor + max(.02, scale * p) / 2, 0]) for x, p in zip(xs, ps)])


def pop(m, s=1.15, **k): return m.animate(rate_func=there_and_back, **k).scale(s)


class River(ImageMobject):
    """One river on its own, with the same water as in 2.1's machine. dark: (y0, y1) hides a stretch; gold draws the bank of the last word."""
    def __init__(self, x, y0, y1, gold=True, w=.30, seed=3, level=1., bright=0.):
        self.box, self.seed, self.gold, self.wide = (x, y0, y1), seed, gold, w; self.px = config.pixel_height / 8; self.v = {k: ValueTracker(a) for k, a in dict(level=level, bright=bright, top=y1).items()}; self.now = 0.; pad = .45
        self.W, self.H = int((w + 2 * pad) * self.px), int((y1 - y0) * self.px); super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(y1 - y0).stretch_to_fit_width(self.W / self.px).move_to([x, (y0 + y1) / 2, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))

    def to(self, k, x): return self.v[k].animate.set_value(x)

    def fresh(self, dt=0.):
        self.now += dt; _, y0, y1 = self.box; lv, up, top = (self.v[k].get_value() for k in ("level", "bright", "top")); half = self.wide / 2; d = (np.arange(self.W) + .5 - self.W / 2) / self.px; y = y1 - (np.arange(self.H) + .5) / self.px; u = np.clip(d / half, -1, 1)
        fy = (y[:, None] - self.now * .62) * 92 + 131 * self.seed; i0 = np.floor(fy).astype(int); fr = (fy - i0).astype(np.float32); cx = ((u + 1) * 26 + self.seed * 7).astype(int) % 64; T = machine.TEX; tex = T[i0 % 1024, cx[None]] * (1 - fr) + T[(i0 + 1) % 1024, cx[None]] * fr
        tone = np.clip(tex * (.42 + .58 * (1 - np.abs(u) ** 2.6))[None] * (1.1 + .28 * up) + .1 * up, 0, 1.25)[..., None]; D, Wt, F = machine.DEEP, machine.WATER, machine.FOAM; col = np.clip(D * .9 + (Wt * 1.08 - D * .9) * np.clip(tone * 1.55, 0, 1) + (F - Wt) * np.clip(tone - .6, 0, 1) * (1.5 + .1 * up), 0, 1)
        core = np.clip((half - np.abs(d)) * self.px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(np.abs(d) - half, 0) / .085) * .26 * (1 + 1.3 * up); a = (core + (1 - core) * halo)[None] * (np.clip((y - y0) / .3, 0, 1) * np.clip((top - y) / .3, 0, 1))[:, None] * lv
        out = np.zeros((self.H, self.W, 4)); out[..., :3] = col * core[None, :, None] + Wt * (1 - core)[None, :, None]; out[..., 3] = a
        if self.gold: g = np.exp(-((d - half - .03) / .013) ** 2 / 2)[None] * (np.clip((y - y0) / .3, 0, 1) * np.clip((top - y) / .3, 0, 1))[:, None] * lv * .95; out[..., :3] = out[..., :3] * (1 - g[..., None]) + machine.SUN * g[..., None]; out[..., 3] = np.maximum(out[..., 3], g)
        self.pixel_array = (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8); return self


# ---- cues
def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; DIG = dict(zip("zero one two three four five six seven eight nine ten eleven twelve thirteen".split(), map(str, range(14)))) | {"intu": "into"}; norm = lambda s: (lambda x: DIG.get(x, x))("".join(c for c in s.lower().removesuffix("%") if c.isalnum()))
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


# ---- the five words across the frame, as they stand in scenes 6 and 11
class Row:
    """Tiles, open rivers, a line of numbers above them and beams on top."""
    def __init__(self, toy, last="cup", xs=(-2.95, -.95, 1.05, 3.05, 5.05), top=.55):
        self.xs, self.top, self.foot, self.low, self.ys = list(xs), top, top - 2.90, top - 3.50, top + .72; ws = FIVE[:4] + [last]
        self.tiles = VGroup(*[tile(s, x, self.foot, GOLD if k == 4 else INK, 28) for k, (s, x) in enumerate(zip(ws, xs))]); self.cols = VGroup(*[column(v, x, top) for v, x in zip(toy["river"], xs)]); self.names = cellnames(xs[0] - .70, top)
        self.weights = toy["weights"][4]; self.pct = VGroup(*[label(f"{100 * p:.0f}%", x, self.ys - .10, 27, INK if p > .02 else DIM) for p, x in zip(self.weights, xs)]); self.beams = beams(xs, self.weights, self.ys + .33)

    def path(self, j):
        """The way along the beam from word j to the asker."""
        c = self.beams[j][1].copy(); c.reverse_points() if j < 4 else None; return c


# ---- the relay: three blocks of 2.1's machine, and the route of the news through them
class Relay:
    """Only the rivers on the route are lit. Block 1: from -> bottle, into -> cup. Block 2: one of the two -> the last noun. Block 3: the last noun -> was."""
    Z, CX, CY = .64, 1.5, 7.9; ROUTE = (3, 5, 6, 8, 11, 12)

    def __init__(self, start=0., dim=.05):
        self.m = machine.Machine(start=start, cam=self.CY, camx=self.CX, zoom=self.Z, foot=2.9, top=99., others=0., **{f"r{k}": 1. if k in self.ROUTE else dim for k in range(13)}); self.src = ValueTracker(8.)
        self.names = {k: label(SENT[k], self.at(k, 0)[0], -3.28 if k in (3, 6, 11) else -3.70, 24, GOLD if k == 12 else INK) for k in self.ROUTE}; self.last = {8: self.names[11], 5: label("bottle", self.at(11, 0)[0], -3.28, 24, INK)}
        self.blocks = VGroup(*[label(f"block {n}", -5.95, self.at(0, machine.floor(n) + .75)[1], 24, SOFT) for n in (1, 2, 3)])
        self.fl = .1; self.barnames = VGroup(label("full", 4.75, self.fl - .42, 27, INK), label("empty", 5.95, self.fl - .42, 27, INK)); self.full, self.empty = ValueTracker(.12), ValueTracker(.12); self.bars = redraw(lambda: posts([self.full.get_value(), self.empty.get_value()], [4.75, 5.95], self.fl, 2.9, .85))

    def x(self, k): return np.interp(k, range(13), machine.XS)
    def base(self, n): return machine.floor(n) + machine.G0 + .36
    def at(self, k, y): return A((self.x(k) - self.CX) * self.Z, (y - self.CY) * self.Z)

    def arc(self, i, j, n):
        """Points from river i to river j in block n, on the screen; i may lie between two rivers while a beam swings."""
        t = np.linspace(0, 1, 40); a, b = self.x(i), self.x(j); h = .22 + .86 * (abs(j - i) / 11) ** .62; return [A((a + (b - a) * s - self.CX) * self.Z, (self.base(n) + h * np.sin(PI * s) ** .75 - self.CY) * self.Z) for s in t]

    def beam(self, i, j, n, width=8):
        """Drawn from the asking word j back to i."""
        p = self.arc(i, j, n)[::-1]; return VGroup(polyline(p, "#FFF6DA", width * 2.6, stroke_opacity=.13), polyline(p, "#FFF6DA", width, stroke_opacity=.9))

    def middle(self): return redraw(lambda: self.beam(self.src.get_value(), 11, 2))
    def rise(self, k, y0, y1): return [self.at(k, y0), self.at(k, y1)]

    def go(self, m, pts, seconds, rate=smooth):
        """Move a light along points at an even pace."""
        path = polyline(pts); return MoveAlongPath(m, path, run_time=seconds, rate_func=rate)

    def light(self, k, y, r=.13): return VGroup(glow_dot(self.at(k, y), r, VIOLET), Dot(self.at(k, y), r * .55, color="#FFFFFF"))
