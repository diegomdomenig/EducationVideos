"""Pieces shared by the scenes of 2.4: the ten lists and their bars, the fan of ten wandering scores, the dial marked with a square root, attention grids, and the
arrows, beams and value blocks of 2.2. The rivers and blocks come from the machine.py of 2.1, see machine() and stream() below."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, WARM = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#B9C0D0", "#1B1F2B", "#FFF6DA"
TEALTEXT = "#3CC9BD"      # the same teal, lifted so that small type stays readable
R_ = json.loads((DATA / "random_keys.json").read_text()); WALKS = np.hstack([np.zeros((10, 1)), np.array(R_["walks"])])      # score of each key after 0, 1, 2 … 512 numbers
LISTS = np.vstack([R_["query"], R_["key_lists"]]); WIN, SECOND = 6, 1; ORDER = list(np.argsort(-WALKS[:, 512]))
HEADS = np.array(json.loads((DATA / "real_heads.json").read_text())["patterns"]); SENT = "She poured water from the bottle into the cup until the cup was".split()
A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
softmax = lambda z: (lambda e: e / e.sum())(np.exp(z - np.max(z)))
signed = lambda v, plus=False: (f"{v:+.1f}" if plus and abs(v) >= .05 else f"{v + 0:.1f}" if abs(v) >= .05 else "0.0").replace("-", "−")
pct = lambda p: f"{100 * p:.0f}%"


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def everything_out(scene, *keep, t=.45):
    k = set(VGroup(*[m for m in keep if isinstance(m, VMobject)]).get_family()) | set(keep); out = [o for o in scene.mobjects if o not in k]
    if out: scene.play(*[FadeOut(o) for o in out], run_time=t)


def redraw(make):
    """always_redraw for a group whose number of parts changes."""
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; norm = lambda s: "".join(c for c in s.lower() if c.isalnum())
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


# ---- scores and shares of the ten, for any list length
def scores(d):
    i = int(np.clip(d, 0, 512)); f = d - i; return WALKS[:, i] if f < 1e-6 or i >= 512 else WALKS[:, i] * (1 - f) + WALKS[:, i + 1] * f


def shares(d, flat=0.): return softmax(scores(d) / max(d, 1) ** (flat / 2))


def leading(p):
    """How golden each bar is: 1 for a clear favourite."""
    a, b = np.sort(p)[::-1][:2]; return np.array([np.clip((v - (b if v == a else a)) * 9 + .5, 0, 1) if v >= b else 0. for v in p])


class Lists(ImageMobject):
    """The query (orange, left) and the ten keys (teal), each a strip of its first d numbers. Bright is large, dark is small. Painted column by column, so 512 cells cost nothing."""
    Q0, K0 = -6.45, -1.6
    def __init__(self, d, ys, h=.40):
        self.d, self.ys, self.h = d, ys, h; self.level = ValueTracker(1.); self.X0, self.X1 = -6.6, 1.9; self.px = config.pixel_height / 8; self.W, self.H = int((self.X1 - self.X0) * self.px), config.pixel_height
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(8).stretch_to_fit_width(self.W / self.px).move_to([(self.X0 + self.X1) / 2, 0, 0]); self.last = None; self.draw(); self.add_updater(lambda m, dt: m.draw())

    @staticmethod
    def wide(d): return 2.4 + .8 * np.log(max(d, 4) / 4) / np.log(128)
    def draw(self):
        d, lv = self.d.get_value(), self.level.get_value()
        if (d, lv) == self.last: return self
        self.last = (d, lv); out = np.zeros((self.H, self.W, 4)); w = self.wide(d); x = self.X0 + np.arange(self.W + 1) / self.px; cell = w / d
        for k, y in enumerate([0.] + list(self.ys)):
            x0 = self.Q0 if k == 0 else self.K0; tone = np.clip(.5 + LISTS[k] / 3.6, .04, 1); C = np.r_[0, np.cumsum(tone)]; u = np.clip((x - x0) / cell, 0, d); i = np.minimum(u.astype(int), 511); F = C[i] + (u - i) * tone[i]; cover = np.diff(u); v = np.diff(F) / np.maximum(cover, 1e-9)
            um = (u[1:] + u[:-1]) / 2; edge = np.minimum(um % 1, 1 - um % 1) * cell; gap = 1 - (1 - np.clip((edge - .018) * self.px + .5, 0, 1)) * ease(.05, .14, cell); a = np.clip(cover * cell * self.px, 0, 1) * gap
            col = rgb("#22252F") + (np.minimum(1, rgb(ORANGE if k == 0 else TEAL) * (1. if k == 0 else 1.2)) - rgb("#22252F")) * v[:, None]; r0, r1 = (int((4 - y - s * self.h / 2) * self.px) for s in (1, -1)); on = np.flatnonzero(a > 0); on = slice(on[0], on[-1] + 1); out[r0:r1, on, :3] = np.clip(col, 0, 1)[on]; out[r0:r1, on, 3] = (a * lv)[on]
        self.pixel_array = (out * 255).astype(np.uint8); return self


class Ten:
    """The ten: lists, beams and bars, all following the list length d and the division flat (0: none, 1: by the square root of d)."""
    def __init__(self, d=4., flat=0.):
        self.d, self.flat = ValueTracker(d), ValueTracker(flat); self.ys = [2.88 - .62 * k for k in range(10)]; self.x, self.full = 2.35, 3.3
        self.lists = Lists(self.d, self.ys); self.names = VGroup(*[label(str(k + 1), -1.88, y - .075, 20, DIM) for k, y in enumerate(self.ys)])
        self.beams, self.bars = redraw(self._beams), redraw(self._bars); self.count = redraw(lambda: VGroup(label(f"{self.d.get_value():.0f}", -4.85, 1.12, 54), label("numbers each", -4.85, .62, 24, DIM)))
        self.parts = [self.lists, self.names, self.beams, self.bars, self.count]
    def p(self): return shares(self.d.get_value(), self.flat.get_value())
    def _beams(self):
        x0 = Lists.Q0 + Lists.wide(self.d.get_value()) + .14; g = VGroup()
        for v, y in zip(self.p(), self.ys):
            if v > .003: m = CubicBezier(A(x0, 0), A(x0 + .9, 0), A(-2.9, y), A(-2.12, y), stroke_color=WARM, stroke_width=1.2 + 15 * v, stroke_opacity=.25 + .7 * min(1, v * 1.6)); g.add(VGroup(m.copy().set_stroke(WARM, (1.2 + 15 * v) * 2.2, .10 * min(1, v * 3)), m))
        return g
    def _bars(self):
        p = self.p(); gold = leading(p); g = VGroup()
        for v, y, c in zip(p, self.ys, gold): w = max(.02, self.full * v); g.add(Rectangle(width=w, height=.38, stroke_width=0, fill_color=mixc(INK, GOLD, c), fill_opacity=.95).move_to([self.x + w / 2, y, 0]), (lambda t: t.shift(RIGHT * (self.x + w + .16 - t.get_left()[0])))(label(pct(v), 0, y - .08, 24, mixc(INK if v > .02 else DIM, GOLD, c))))
        return g


# ---- the fan
class Fan:
    """Ten scores as running sums. reach: how many numbers fit on the axis. drawn: how far the lines go. flat 0..1: from plain sums to sums divided by the square root of their
    own length. band: light on the typical distance. bars, link: the bars at the right edge and the threads to them. cur: read the bars at this length instead of the end."""
    def __init__(self, x0=-6.3, x1=3.1, y=0., high=2.95, reach=4., drawn=None, **v):
        self.x0, self.x1, self.y, self.high = x0, x1, y, high; self.v = {k: ValueTracker(float(z)) for k, z in (dict(reach=reach, drawn=reach if drawn is None else drawn, flat=0., band=0., others=1., axis=1., link=0., bars=0., cur=0., lines=1.) | v).items()}
        self.back, self.lines, self.side = redraw(self._back), redraw(self._lines), redraw(self._side); self.all = [self.back, self.lines, self.side]
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, z): return self.v[k].animate.set_value(z)
    def u(self): a = self["flat"]; return np.exp((1 - a) * np.log(self.high / (1.75 * np.sqrt(self["reach"]))) + a * np.log(.72))
    def X(self, t): return self.x0 + (self.x1 - self.x0) * t / self["reach"]
    def Y(self, z, t): return self.y + z * self.u() / np.maximum(t, 1) ** (self["flat"] / 2)
    def end(self, k): d = self["drawn"]; return A(self.X(d), self.Y(scores(d)[k], d))
    def _back(self):
        ax = self["axis"]; g = VGroup(Line(A(self.x0, self.y), A(self.x1, self.y), stroke_width=2, color="#4A5268", stroke_opacity=ax)); r, b, a = self["reach"], self["band"], self["flat"]
        if b > .01:
            t = np.r_[np.linspace(0, 1, 14) ** 2 * min(r, 20), np.linspace(min(r, 20), r, 50)[1:]]; h = self.u() * np.where(t < 1, np.sqrt(t), np.maximum(t, 1) ** ((1 - a) / 2))
            for s, o in [(q, .0115) for q in np.linspace(1.22, .62, 13)]: g.add(Polygon(*[A(self.X(q), self.y + s * k) for q, k in zip(t, h)], *[A(self.X(q), self.y - s * k) for q, k in zip(t[::-1], h[::-1])], stroke_width=0, fill_color=WARM, fill_opacity=o * b))
        for d in (4, 64, 512):
            f = d / r; o = ease(.03, .08, f) * (1 - ease(1.0, 1.06, f)) * ax
            if o > .02: g.add(Line(A(self.X(d), self.y - .07), A(self.X(d), self.y + .07), stroke_width=2.5, color=SOFT, stroke_opacity=o), label(str(d), self.X(d), -3.42, 23, DIM).set_opacity(o))
        return g
    def _lines(self):
        d = self["drawn"]; n = int(d); t = np.r_[np.arange(0, n + 1), d] if d - n > 1e-6 else np.arange(0, n + 1); g = VGroup(); lv = self["lines"]
        if len(t) < 2 or lv < .01: return g
        for k in [k for k in range(10) if k not in (WIN, SECOND)] + [SECOND, WIN]:
            o = (self["others"] if k != WIN else 1.) * lv
            if o < .01: continue
            z = np.interp(t, np.arange(513), WALKS[k]); c, w, q = (GOLD, 4.2, 1) if k == WIN else (TEALTEXT, 3.4, 1) if k == SECOND else (TEAL, 2.2, .62); m = polyline(np.column_stack([self.X(t), self.Y(z, t)]), c, w); m.set_stroke(opacity=q * o); m.joint_type = LineJointType.ROUND; g.add(m)
        return g
    def _side(self):
        """The bars at the right edge, highest score on top. A thin thread leads from each line's end to its bar."""
        b = self["bars"]; g = VGroup()
        if b < .01: return g
        p = shares(self["cur"] or self["drawn"], self["flat"])
        for r, k in enumerate(ORDER):
            y = 2.7 - .60 * r; w = max(.02, 1.62 * p[k]); c = GOLD if k == WIN else INK
            if self["link"] > .01: e = self.end(k); g.add(CubicBezier(e + RIGHT * .04, e + RIGHT * .4, A(3.6, y), A(3.95, y), stroke_width=1.6, stroke_color=GOLD if k == WIN else TEAL, stroke_opacity=.55 * b * self["link"]))
            g.add(label(str(k + 1), 4.15, y - .075, 20, GOLD if k == WIN else DIM).set_opacity(b), Rectangle(width=w, height=.36, stroke_width=0, fill_color=c, fill_opacity=.95 * b).move_to([4.42 + w / 2, y, 0]), (lambda q: q.shift(RIGHT * (4.42 + w + .12 - q.get_left()[0])))(label(pct(p[k]), 0, y - .075, 21, c if p[k] > .02 else DIM)).set_opacity(b))
        return g


# ---- the dial of 1.4, marked with a square root
def dial(x, y, r, tracker, top=24., marks=(0, 8, 16, 24), ticks=12, size=20):
    ang = lambda t: (225 - 270 * min(t, top) / top) * DEGREES; at = lambda t, q: A(x + q * np.cos(ang(t)), y + q * np.sin(ang(t)))
    g = VGroup(Circle(r, stroke_color="#4A5268", stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]), *[Line(at(t, r * 1.10), at(t, r * 1.22), stroke_width=2.5, color=DIM) for t in np.linspace(0, top, ticks + 1)], *[words(f"{t:g}", size, DIM).move_to(at(t, r * 1.48)) for t in marks])
    hand = redraw(lambda: VGroup(Line(at(tracker.get_value(), r * .52), at(tracker.get_value(), r * .92), stroke_width=7, color=GOLD))); return g, hand


def says(s, size=30, color=INK, weight="SEMIBOLD"): return typed([s], 0, 0, size, 0, color, weight)[0]


def root(inside="d", size=30, color=INK):
    """A square root sign over a short text, with its baseline at y = 0."""
    t = says(inside, size, color); h = size * .0118; x = size * .0085; t.shift(RIGHT * (x * 1.35 - t.get_left()[0])); r = t.get_right()[0] + size * .002
    s = VMobject(stroke_color=color, stroke_width=size * .09).set_points_as_corners([A(0, h * .40), A(x * .30, h * .48), A(x * .68, -h * .10), A(x * 1.15, h * 1.12), A(r, h * 1.12)]); s.joint_type = LineJointType.ROUND; return VGroup(t, s)


def beside(*parts, gap=.12, x=0., y=0.):
    """Pieces that share a baseline at y = 0, set in a row and centred on x."""
    cx = 0
    for p in parts: p.shift(RIGHT * (cx - p.get_left()[0])); cx = p.get_right()[0] + gap
    return VGroup(*parts).shift(A(x - (cx - gap) / 2, y))


def formula(size=44):
    """softmax(Q K^T / sqrt d) V. Parts: 0 softmax, 1 (, 2 Q, 3 K with T, 4 slash, 5 root, 6 ), 7 V."""
    k = says("K", size, TEALTEXT); up = says("T", size * .55, TEALTEXT); up.shift(k.get_corner(UR) + A(.05, -.06) - up.get_left()); k = VGroup(k, up)
    return beside(says("softmax", size), says("(", size), says("Q", size, ORANGE), k, says("/", size, GOLD), root("d", size, GOLD), says(")", size), says("V", size, VIOLET), gap=size * .0032)


# ---- tiles, arrows, beams and blocks, as in 2.2
def tile(s, x, y, color=INK, size=28, h=.62, w=None, fill=PANEL, width=2):
    t = label(s, x, y - .095, size, color) if s else VGroup(); w = w or (t.width + .40 if s else 1.3)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, y, size=23, gap=.09, x=None, gold=(), h=.54):
    g = VGroup(); cx = 0
    for k, s in enumerate(ws): t = tile(s, 0, y, GOLD if k in gold else INK, size, h); t[0].stretch_to_fit_width(t[1].width + .26); t.shift(RIGHT * (cx - t.get_left()[0])); cx = t.get_right()[0] + gap; g.add(t)
    return g.shift(RIGHT * ((-cx + gap) / 2 if x is None else x))


def query(a, b, color=ORANGE, width=8, tip=.27, opacity=1.):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= max(L, 1e-6); n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6)
    v = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners([b - d * tip + n * tip * .72, b, b - d * tip - n * tip * .72]); v.joint_type = LineJointType.ROUND; v.cap_style = CapStyleType.ROUND
    return VGroup(Line(a, b - d * .03, stroke_width=width, color=color, stroke_opacity=opacity), v)


def beam(x0, x1, y, w, color=WARM, lift=None, most=17.):
    """Light from the asking word at x0 back to x1; w is the weight."""
    width = 1.2 + most * w; op = .28 + .67 * min(1, w * 1.6); lift = lift or .55 + .33 * abs(x0 - x1); c = CubicBezier(A(x0, y), A(x0 + (x1 - x0) * .12, y + lift), A(x0 + (x1 - x0) * .88, y + lift), A(x1, y), stroke_color=color, stroke_width=width, stroke_opacity=op)
    return VGroup(c.copy().set_stroke(color, width * 2.4, op * .13), c)


def block(x, y, s=.26, color=VIOLET, opacity=1.): return VGroup(*[Square(s * q, stroke_width=0, fill_color=color, fill_opacity=o * opacity).round_corners(s * q * .22) for q, o in ((2.0, .08), (1.5, .14), (1, 1))]).move_to([x, y, 0])


def table(x, y, w, h, color, rows=8, cols=8, seed=0, line=.6):
    """A grid of weights, drawn as shades of one colour."""
    r = np.random.default_rng(seed); g = VGroup()
    for i in range(rows):
        for j in range(cols): g.add(Rectangle(width=w / cols, height=h / rows, stroke_color=color, stroke_width=line, stroke_opacity=.5, fill_color=mixc(PANEL, color, .10 + .55 * r.random()), fill_opacity=1).move_to([x - w / 2 + (j + .5) * w / cols, y + h / 2 - (i + .5) * h / rows, 0]))
    return g


# ---- attention grids, in the shades of 2.2 and 2.3
class Heat(ImageMobject):
    """Rows ask, columns are looked at, night above the diagonal. W: shares, n x m. s: size of a square."""
    def __init__(self, W, s, x=0., y=0., night=True):
        W = np.array(W); n, m = W.shape; self.n, self.m = n, m; q = max(6, int(round(s * config.pixel_height / 8))); k = (np.arange(q) + .5) / q - .5; half, rad = .455, .16; X = np.maximum(np.abs(k) - half + rad, 0); D = np.hypot(X[None], X[:, None]) - rad; cover = np.clip(.5 - D * q, 0, 1)
        base, warm, hole = rgb("#2B3142"), rgb(WARM), rgb("#161822"); I, J = np.mgrid[:n, :m]; col = base + (warm - base) * (np.clip(W, 0, 1) ** .6)[..., None]
        if night: col[J > I] = hole
        a = np.zeros((n * q, m * q, 4)); a[..., :3] = np.kron(col, np.ones((q, q, 1))); a[..., 3] = np.tile(cover, (n, m)); super().__init__((a * 255).astype(np.uint8)); self.stretch_to_fit_height(n * s).stretch_to_fit_width(m * s).move_to([x, y, 0])
    def at(self, i, j): return self.get_center() + A((j + .5 - self.m / 2) * self.width / self.m, (self.n / 2 - i - .5) * self.height / self.n)


def lamp(x, y, r=.17, color=WARM, on=1.): return VGroup(Circle(r * 1.7, stroke_width=0, fill_color=color, fill_opacity=.10 * on), Circle(r, stroke_color="#5A6273", stroke_width=1.5, fill_color=mixc("#232838", color, on), fill_opacity=1)).move_to([x, y, 0])


def machine(**k):
    """2.1's building, imported from its own folder. Returns the module and the picture."""
    sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")); import machine as m; return m, m.Machine(**k)


def key_arrow(a, b, color=SOFT, width=5, tip=.2):
    """A small plain arrow with a solid head."""
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; n = np.array([-d[1], d[0], 0]); tip = min(tip, L * .6); c = b - d * tip
    return VGroup(Line(a, c + d * .02, stroke_width=width, color=color), Polygon(b, c + n * tip * .5, c - n * tip * .5, stroke_width=0, fill_color=color, fill_opacity=1))


def stream(x, zoom=2.3, w=2.0):
    """One of 2.1's glowing rivers, close up, painted by 2.1's own painter in a narrow picture."""
    sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")); import machine as mod
    H = config.pixel_height; W = int(H * w / 8) // 8 * 8; paint = mod.Paint(W, H); v = mod.defaults() | dict(shell=0., camx=mod.XS[-1], cam=0., zoom=zoom, foot=-99., top=99., gold=0., bright=1.)
    m = ImageMobject(np.zeros((H, W, 4), np.uint8), scale_to_resolution=H); m.height = config.frame_height; m.move_to([x, 0, 0]).set_z_index(-5); m.now = 0.
    def fresh(q, dt=0.): q.now += dt; a = paint(v, q.now); out = np.full((H, W, 4), 255, np.uint8); out[..., :3] = a * 255 + .5; q.pixel_array = out
    fresh(m); m.add_updater(fresh); return m


def plate(s, x, y, w=2.6, h=.40, size=20, color=SOFT):
    """A name plate. Blank when there is no name."""
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_color=color, stroke_width=1.8, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), label(s, x, y - .07, size, color) if s else VGroup())
