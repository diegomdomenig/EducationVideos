"""Pieces shared by the scenes of 5.5. The tree comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py). 5.6 can reuse the triangle.

    Triangle      the hero: three answers at the corners, the model as a point, arrows as turns of the weights, a dial at every corner
    bars          the three chances as white bars, beside the triangle
    dial          a weight that can be turned
    calc          the calculator as a Manim group, with a display that shows points
    live          a label whose text follows a number
    thread        blame, a thin white line of light
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
import countdown_tree as _ct
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RUN = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "arrows.json")); SLATE = "#5A6273"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t


# ---- FadeIn and FadeOut for painted pictures, as in 4.2: a repainted picture would forget a fade written into its pixels
def _show(self):
    if self.k > .999: self.pixel_array = self.base; return self
    self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
_fresh = Painted.fresh
def _again(self, dt=0.):
    before = self.last; _fresh(self, dt)
    if self.live or before is None or self.last != before: self.base = self.pixel_array; _show(self)
    return self
def _op(self, alpha, family=True): self.k = float(alpha); return _show(self)
def _mix(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return _show(self)
Painted.k, Painted.fresh, Painted.show, Painted.set_opacity, Painted.fade, Painted.interpolate_color = 1., _again, _show, _op, (lambda self, darkness=.5, family=True: _op(self, 1 - darkness)), _mix


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 20, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.38, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def veil(o=.93, z=8): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


def Indicate(m, color=None, scale_factor=1.15):
    """A short swell. Manim's own Indicate also paints the whole tile in the colour, number and all."""
    return m.animate(rate_func=there_and_back).scale(scale_factor)


def live(fn, x, y, size=30, color=INK, weight="SEMIBOLD"):
    """A label with a baseline at y whose text is fn(); x and y may be functions too. All its letters are one shape: a label that swaps its letters leaves the old ones on screen while other things move."""
    at = lambda q: q() if callable(q) else q; shape = lambda: np.concatenate([g.points for g in label(fn(), at(x), at(y), size, color, weight).family_members_with_points()])
    m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.points = shape(); m.now = (fn(), at(x), at(y))
    def step(q):
        new = (fn(), at(x), at(y))
        if new[0] != q.now[0]: q.points = shape()
        elif new != q.now: q.shift([new[1] - q.now[1], new[2] - q.now[2], 0])
        q.now = new
    m.add_updater(step); return m


# ---------------------------------------------------------------- painted pieces
def dashed(c, p, q, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, [p, q], w, color, a); c.set_dash([])
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42, dash=False):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46
    if dash: dashed(c, p, q - d * h * .8, w, color, a)
    else: stroke(c, [p, q - d * h * .5], w * 2.4, color, .14 * a); stroke(c, [p, q - d * h * .8], w, color, a)
    ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def rounded(c, x, y, w, h, r): c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()


def thread(c, pts, a=1., w=.07, t=0., flow=0.):
    """Blame. With flow, sparks run along it."""
    if a < .01 or len(pts) < 2: return
    stroke(c, pts, w * 4.5, INK, .10 * a); stroke(c, pts, w * 2.2, INK, .20 * a); stroke(c, pts, w, INK, a)
    if flow > .01:
        P = np.array([p[:2] for p in pts]); s = np.r_[0, np.hypot(*np.diff(P, axis=0).T).cumsum()]
        for q in np.arange((t * 2.2) % 1.1, s[-1], 1.1): light(c, np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1]), .05 + w * .6, INK, flow * a)
def bend(p, q, sag=.5, n=40, u=1.):
    """A soft vertical S from p to q, up to the share u."""
    s = np.linspace(0, u, n); k = s * s * (3 - 2 * s); return [(p[0] + (q[0] - p[0]) * b + .06 * sag * np.sin(9 * v), p[1] + (q[1] - p[1]) * v) for v, b in zip(s, k)]
def frayed(c, x, y, t, a=1.):
    for k, z in enumerate((-1.0, -.5, .0, .5, 1.0)): e = .1 * np.sin(3 * t + 2 * k); stroke(c, [(x, y), (x + .30 * z + e * .4, y - .28), (x + .62 * z + e, y - .46 + .10 * abs(z))], .035, INK, .85 * a)


def dial(c, x, y, r, turn, a=1., mark=0.):
    """A weight: a knob whose needle stands at `turn` (0 is straight up, 1 is far to the right). `mark` draws where the needle was."""
    if a < .01: return
    glow(c, x, y, r * 1.9, INK, .10 * a); disc(c, x, y, r, "#262C3B", a); ink(c, SOFT, a); c.set_line_width(.05 * r + .02); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
    for k in range(9): z = np.pi / 2 - (k - 4) * .56; stroke(c, [(x + 1.14 * r * np.cos(z), y + 1.14 * r * np.sin(z)), (x + 1.27 * r * np.cos(z), y + 1.27 * r * np.sin(z))], .03, SOFT, .7 * a)
    z0, z = np.pi / 2 - mark * 2.24, np.pi / 2 - turn * 2.24
    if abs(z - z0) > .01: ink(c, GOLD, .55 * a); c.move_to(x, y); (c.arc_negative if z < z0 else c.arc)(x, y, .84 * r, z0, z); c.close_path(); c.fill()
    stroke(c, [(x, y), (x + .86 * r * np.cos(z), y + .86 * r * np.sin(z))], .15 * r, INK, a); disc(c, x, y, .13 * r, INK, a)


def bricks(c, x, y, n, w=.5, h=.2, a=1., color="#FFDF6B"):
    """Surprise: a pile of gold bricks, one per bit. The last one may be cut."""
    k = 0
    while n > .01: f = min(1., n); rect(c, x - w / 2, y + k * h, w, max(f * h - .035, .01), color, a); n -= 1; k += 1


# ---------------------------------------------------------------- the triangle
P0 = np.array([.2, .5, .3]); SCORE = np.array([1, .5, 0]); SIGN = "+−×"; ANSWERS = ("22", "8", "105")
CORNERS = np.array([[-2.75, 3.0], [-6.25, -3.06], [.75, -3.06]]); spot = lambda p: np.asarray(p) @ CORNERS; EYE = np.eye(3)
GOOD, NAIVE = np.array(RUN["divided"]), np.array(RUN["undivided"]); TRUE = np.array(RUN["converge"]["true"])
DIALS = np.array([[-3.95, 2.72], [-6.2, -1.0], [1.0, -1.0]]); NAMES = np.array([[-1.75, 2.62], [-6.3, -2.36], [1.22, -2.36]])
def walk(path, k): i = int(np.clip(k, 0, len(path) - 1)); f = np.clip(k - i, 0, 1); return mixed(path[i], path[min(i + 1, len(path) - 1)], f)


class Triangle(Painted):
    """Dials (numbers): x, y  the chances of 22 and 8.   e0, e1, e2  arrows to the corners, as a share of the way.   s0, s1, s2  where those arrows' own scale stands (1 = full strength)
    sum  the dashed best turn.   k, bad  a walk (step number) along the divided or undivided run.   dials, turn0..2  the knobs and how far they are turned.   rest  the dotted remainder of the way.   ring  the corners ring out"""
    def __init__(self, extra=None, z=-4, **v):
        self.extra = extra; super().__init__(Triangle.paint, z=z, **(dict(a=1., x=.2, y=.5, e0=0., e1=0., e2=0., al=1., sum=0., k=0., bad=0., old=0., dials=1., t0=0., t1=0., t2=0., rest=0., ring=0., glow=1.) | v))
    @property
    def p(self): x, y = self["x"], self["y"]; return np.array([x, y, 1 - x - y])
    @property
    def now(self):
        """Where the point is. Worked out from the dials, not while painting: the labels that follow it are also read where nothing is painted (tools/shapes.py)."""
        return walk(GOOD, self["k"]) if self["k"] > 0 else walk(NAIVE, self["bad"]) if self["bad"] > 0 else self.p
    def move(self, p): return [self.to("x", p[0]), self.to("y", p[1])]
    def paint(self, c, v):
        a = v["a"]; p = self.now; q = spot(p); C = CORNERS
        if a < .005: return
        g = cairo.LinearGradient(0, C[1, 1], 0, C[0, 1]); g.add_color_stop_rgba(0, *rgb("#1A1F2C"), a); g.add_color_stop_rgba(1, *rgb("#232A3A"), a); c.set_source(g); c.move_to(*C[0]); c.line_to(*C[1]); c.line_to(*C[2]); c.close_path(); c.fill()
        for i in range(1, 10):          # a faint net: every line is ten percent of one answer
            for j in range(3): u, w = (j + 1) % 3, (j + 2) % 3; f = i / 10; stroke(c, [f * C[j] + (1 - f) * C[u], f * C[j] + (1 - f) * C[w]], .012, SOFT, .16 * a)
        stroke(c, [C[0], C[1], C[2], C[0]], .06, SOFT, .9 * a)
        for j in range(3):
            col = GOLD if j == 0 else INK; b = [1, .55, .22][j]; glow(c, *C[j], 1.0 * b + .3, col, .75 * b * v["glow"] * a); disc(c, *C[j], .15, col, a)
            if v["ring"] > .01 and v["ring"] < .99: ink(c, col, (1 - v["ring"]) * a); c.set_line_width(.08); c.new_sub_path(); c.arc(*C[j], .15 + 1.1 * v["ring"], 0, 7); c.stroke()
            if v["dials"] > .01: base = .30 * np.log(p[j] / .3333) if v["k"] + v["bad"] == 0 else np.clip(.30 * np.log(max(p[j], .003) / .3333), -1, .5); dial(c, *DIALS[j], .42, base + v[f"t{j}"], v["dials"] * a, base)
        for path, k, col in ((NAIVE, max(v["bad"], v["old"]), WRONG), (GOOD, v["k"], INK)):
            if k > 0:
                pts = [spot(x) for x in path[:int(k) + 1]] + [spot(walk(path, k))]; o = a * (.45 if col == WRONG and v["old"] > 0 else 1); stroke(c, pts, .22, col, .15 * o); stroke(c, pts, .075, col, .95 * o)
        e = [v["e0"], v["e1"], v["e2"]]; d = C - q
        if v["rest"] > .01: [dashed(c, q, C[j], .03, SOFT, .55 * v["rest"] * a, (.05, .13)) for j in range(3)]
        for j in np.argsort(e)[::-1]: arrow(c, q, q + e[j] * d[j], .12, INK, v["al"] * a)
        if v["sum"] > .01: arrow(c, q, q + v["sum"] * (TRUE @ C), .10, INK, a, .36, dash=True)
        light(c, *q, .17, INK, a)
        if self.extra: self.extra(self, c, v)
    def names(self): return VGroup(*[label(s, x, y - .02, 62, GOLD if s == "22" else INK, "BOLD") for s, (x, y) in zip(ANSWERS, NAMES)]).set_z_index(6)


BX, BY, BH = (3.1, 4.5, 5.9), -2.0, 4.6
def bars(T, scores=True):
    """The chances beside the triangle, following its point. Returns (picture, labels)."""
    def paint(m, c, v):
        p = T.now; stroke(c, [(BX[0] - .75, BY), (BX[2] + .75, BY)], .03, EDGE, v["a"])
        for j in range(3): h = BH * p[j]; glow(c, BX[j], BY + h, .8, INK, .12 * v["a"]); rect(c, BX[j] - .45, BY, .9, max(h, .02), INK, .96 * v["a"])
    m = Painted(paint, z=-3, a=1.); pc = VGroup(*[live(lambda j=j: f"{100 * T.now[j]:.0f}%", BX[j], lambda j=j: BY + BH * T.now[j] + .16, 36) for j in range(3)])
    nm = VGroup(*[label(s, x, BY - .52, 38, GOLD if s == "22" else INK, "BOLD") for s, x in zip(ANSWERS, BX)]); return m, pc, nm
def points(y=-3.25): return VGroup(*[label(s, x, y, 34, GOLD if s != "0" else SOFT) for s, x in zip(("1 point", "½", "0"), BX)])


def calc(x, y, h, shows=""):
    """The calculator. calc(...).shows is the text on its display."""
    w = h * .74; g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.09 * h, stroke_color=SOFT, stroke_width=4, fill_color="#262C3B", fill_opacity=1), RoundedRectangle(width=w * .84, height=.31 * h, corner_radius=.03 * h, stroke_width=0, fill_color="#0B0D13", fill_opacity=1).shift([0, .27 * h, 0]))
    g.add(*[RoundedRectangle(width=w * .16, height=.10 * h, corner_radius=.02 * h, stroke_width=0, fill_color="#4A5268" if i < 3 else "#7C8496", fill_opacity=1).shift([(i - 1.5) * w * .205, .02 * h - j * .135 * h, 0]) for i in range(4) for j in range(4)])
    g.move_to([x, y, 0]); g.screen = np.array([x, y + .27 * h, 0]); g.h = h; return g.set_z_index(3)
def shown(g, s, color=GOLD): t = words(s, 56 * g.h / 3, color, "BOLD"); return t.move_to(g.get_center() + UP * .27 * g.h).set_z_index(4)


def card(s, x, y, size=60, color=INK): return big(s, x, y, size / 60 * 1.1, color).set_z_index(5)
