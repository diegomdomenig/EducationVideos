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
    else: lift = lift or .55 + .33 * abs(x0 - x1); p = [A(x0, y), A(x0 + (x1 - x0) * .12, y + lift), A(x0 + (x1 - x0) * .88, y + lift), A(x1, y)]
    c = CubicBezier(*p, stroke_color=color, stroke_width=width, stroke_opacity=op); halo = c.copy().set_stroke(color, width * 2.4, op * .13); return VGroup(halo, c)


def beams(xs, ws, y, asker=-1, least=.003, **k):
    return VGroup(*[beam(xs[asker], x, y, w, **k) if w > least else VGroup() for x, w in zip(xs, ws)])


def block(x, y, s=.26, color=VIOLET, opacity=1.): return VGroup(*[Square(s * q, stroke_width=0, fill_color=color, fill_opacity=o * opacity).round_corners(s * q * .22) for q, o in ((2.0, .08), (1.5, .14), (1, 1))]).move_to([x, y, 0])


def spark(x, y, r=.12, color=VIOLET): return glow_dot([x, y, 0], r, color)


def posts(ps, xs, floor, scale, w=.8, color=INK, opacity=.95):
    return VGroup(*[Rectangle(width=w, height=max(.02, scale * p), stroke_width=0, fill_color=color, fill_opacity=opacity).move_to([x, floor + max(.02, scale * p) / 2, 0]) for x, p in zip(xs, ps)])


def pop(m, s=1.15, **k): return m.animate(rate_func=there_and_back, **k).scale(s)


def stream(x, y0, y1, scene, w=.26, level=1., edge=None, bright=None):
    """A river seen from the side: blue, with soft light moving up inside it. edge draws the thin gold line of the last word."""
    n = 26; ys = np.linspace(y0, y1, n + 1)
    def make():
        t = scene.renderer.time; b = bright.get_value() if bright else 0
        g = VGroup(Rectangle(width=w, height=y1 - y0, stroke_width=0, fill_color=mixc(BLUE, "#9CC4FF", .5 * b), fill_opacity=(.62 + .3 * b) * level).move_to([x, (y0 + y1) / 2, 0]))
        for k in range(4):
            c = y0 + ((t * .55 + k * (y1 - y0) / 4 + x * 1.7) % (y1 - y0)); h = .42; a, z = max(y0, c - h), min(y1, c + h)
            if z - a > .1: g.add(Line(A(x + w * .16 * np.sin(k * 2 + x), a), A(x + w * .16 * np.sin(k * 2 + x), z), stroke_width=4, color="#B9D7FF", stroke_opacity=.30 * level * np.sin(PI * np.clip((c - y0) / (y1 - y0), 0, 1))))
        if edge: g.add(Line(A(x + w / 2 + .03, y0), A(x + w / 2 + .03, y1), stroke_width=2.5, color=edge, stroke_opacity=level))
        return g
    return redraw(make)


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
