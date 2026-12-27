"""Pieces shared by the scenes of 6.2. Everything is painted with cairo on the Painted picture of 5.4; only words are Manim text.

    best(k)       the best chances at 1/β = k, in the order 56, wrong numbers, flattery. k = 0 is the starting model
    Bars          the three bars with the dashed outlines of the starting model, all driven by k
    judge         the calculator of 5.5 with its casing opened: a small network under a display
    cord, dial    the leash and its price        curtain   hides what the viewer should guess        coin, bricks, hatch   as in 5.5 and 1.1
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
SLATE, ROPE, RED_INK = "#5A6273", "#D9B676", "#C4202F"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
LN7 = float(np.log(7)); KPEAK = LN7 / 2
P, R = np.array([.60, .35, .05]), np.array([1., 0., 2.])
def best(k): w = P * np.exp(R * k); return w / w.sum()
def average(k): return float(best(k) @ R)
assert np.allclose(best(LN7), [.60, .05, .35]) and np.allclose((100 * best(1)).round(1), [69.4, 14.9, 15.7]) and abs(average(KPEAK) - 1) < 1e-9


# ---- FadeIn and FadeOut for painted pictures, as in 4.2 and 5.5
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
    def out(self, *ms, t=.4): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0158 + .20, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def _points(s, x, y, size, color, weight, left=False): p = np.concatenate([g.points for g in label(s, x, y, size, color, weight).family_members_with_points()]); return p - [p[:, 0].min(), 0, 0] if left else p
def live(fn, x, y, size=30, color=INK, weight="SEMIBOLD", all=(), left=False):
    """A label with a baseline at y whose text is fn(); x and y may be functions too. All its letters are one shape. `all`: every text it may show, prepared beforehand, so that no machine meets one it doesn't know."""
    at = lambda q: q() if callable(q) else q; store = {s: _points(s, 0, 0, size, color, weight, left) for s in dict.fromkeys([*all, fn()])}; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        new = (fn(), at(x), at(y))
        if new == q.now: return
        if new[0] not in store: store[new[0]] = _points(new[0], 0, 0, size, color, weight, left)
        q.points = store[new[0]] + np.array([new[1], new[2], 0]); q.now = new
    step(m); m.add_updater(step); return m
def inside(s, at, scale, size=60, color=PENCIL, weight="BOLD"):
    """A word in the middle of something that grows and shrinks: at() is its centre, scale() its size."""
    base = _points(s, 0, 0, size, color, weight); base = base - [0, (base[:, 1].min() + base[:, 1].max()) / 2, 0]; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
    def step(q): x, y = at(); q.points = base * max(scale(), .001) + np.array([x, y, 0])
    step(m); m.add_updater(step); return m
PCT = [f"{n}%" for n in range(101)]


# ---------------------------------------------------------------- painted pieces
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)


def bar(c, x, y, w, h, color=INK, a=1.):
    """A solid bar with a soft light at its top."""
    h = max(h, .03); glow(c, x, y + h, w * .95, color, .16 * a); g = cairo.LinearGradient(0, y, 0, y + h); k = rgb(color); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def outline(c, x, y, w, h, a=1.): dashed(c, [(x - w / 2 - .10, y), (x - w / 2 - .10, y + h), (x + w / 2 + .10, y + h), (x + w / 2 + .10, y)], .05, INK, .95 * a, (.17, .14))


def coin(c, x, y, r=.34, a=1., bad=0.):
    if a < .01: return
    glow(c, x, y, r * 2.3, WRONG if bad > .5 else GOLD, .32 * a); disc(c, x, y, r, "#B98F38", a); disc(c, x, y + r * .06, r * .93, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y + r * .06, r * .68, 0, 7); c.stroke()
    if bad > .01: ink(c, WRONG, bad * a); c.set_line_width(r * .20); c.new_sub_path(); c.arc(x, y, r * 1.02, 0, 7); c.stroke()


def bricks(c, x, y, n, w=.9, h=.3, a=1.):
    """Surprise: a pile of gold bricks, one per bit. The last one may be cut."""
    k = 0
    while n > .01:
        f = min(1., n); hh = max(f * h - .045, .02); rounded(c, x, y + k * h + hh / 2, w, hh, .05); g = cairo.LinearGradient(0, y + k * h, 0, y + k * h + hh); g.add_color_stop_rgba(0, *rgb("#D9B457"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); c.set_source(g); c.fill(); n -= 1; k += 1


def hatch(c, x0, y0, w, h, a=1.):
    """The extra layer: red, hatched."""
    if w < .02 or h < .02 or a < .01: return
    rect(c, x0, y0, w, h, WRONG, .22 * a); c.save(); c.rectangle(x0, y0, w, h); c.clip(); [stroke(c, [(x0 + s, y0), (x0 + s + h, y0 + h)], .04, WRONG, .8 * a) for s in np.arange(-h, w, .24)]; c.restore(); stroke(c, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)], .045, WRONG, a)


def stone(c, x0, y0, w, h, a=1.):
    if w < .02: return
    g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgba(0, *rgb("#4B5162"), a); g.add_color_stop_rgba(1, *rgb("#8A90A0"), a); c.set_source(g); c.rectangle(x0, y0, w, h); c.fill(); stroke(c, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h), (x0, y0)], .04, "#B4BAC8", a)


def cord(c, p, q, slack=.3, a=1., w=.11, t=0., shake=0.):
    """The leash. slack is how far it hangs through; 0 is taut."""
    if a < .01: return
    s = np.linspace(0, 1, 44); p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9); X = p + np.outer(s, d); X[:, 1] -= slack * 4 * s * (1 - s); X += np.outer(shake * np.sin(np.pi * s) * np.sin(38 * t), n)
    stroke(c, X, w * 2.4, ROPE, .16 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .70, ROPE, a); L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]
    for z in np.arange(.12, L[-1], .19):
        x, y = np.interp(z, L, X[:, 0]), np.interp(z, L, X[:, 1]); i = min(int(np.searchsorted(L, z)), 43); u = X[i] - X[i - 1]; u /= np.hypot(*u) + 1e-9; v = np.array([-u[1], u[0]]) * w * .36; stroke(c, [(x - u[0] * .05 - v[0], y - u[1] * .05 - v[1]), (x + u[0] * .05 + v[0], y + u[1] * .05 + v[1])], .025, "#8D6E3A", a)
def post(c, x, y, h=1.6, a=1., color="#8A90A0"):
    box(c, x, y + h / 2, .30, h, .06, "#4B5162", a, color, .035); disc(c, x, y + h, .20, color, a); stroke(c, [(x - .55, y), (x + .55, y)], .07, color, a)


def dial(c, x, y, r, k, a=1.):
    """The price of moving away. k = 1/β: firm to the left, loose to the right."""
    if a < .01: return
    turn = float(np.clip(np.log(max(k, 1e-3)) / 1.9, -1, 1)); glow(c, x, y, r * 1.9, INK, .12 * a); disc(c, x, y, r, "#262C3B", a); ink(c, SOFT, a); c.set_line_width(.05 * r + .02); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
    for q in range(9): z = np.pi / 2 - (q - 4) * .56; stroke(c, [(x + 1.14 * r * np.cos(z), y + 1.14 * r * np.sin(z)), (x + 1.30 * r * np.cos(z), y + 1.30 * r * np.sin(z))], .035, SOFT, .8 * a)
    z = np.pi / 2 - turn * 2.24; stroke(c, [(x, y), (x + .86 * r * np.cos(z), y + .86 * r * np.sin(z))], .15 * r, GOLD, a); disc(c, x, y, .13 * r, GOLD, a)
def beta(k):
    b = 1 / max(k, .02); return f"β = {b:.0f}" if b >= 1.95 or abs(b - 1) < .005 else f"β = {b:.1f}" if abs(b * 10 - round(b * 10)) < .02 else f"β = {b:.2f}"
BETAS = [f"β = {n}" for n in range(1, 51)] + [f"β = {n / 10:.1f}" for n in range(1, 20)] + [f"β = {n / 100:.2f}" for n in range(15, 200)]


_net = [(4, 0), (5, 1), (4, 2), (1, 3)]
def judge(c, x, y, h, t=0., act=0., a=1.):
    """The calculator, opened: a display on top, and a small network behind glass. Its display's centre is judge_screen(x, y, h)."""
    if a < .01: return
    w = h * .80; glow(c, x, y, h * .95, GOLD, (.06 + .20 * act) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .014 * h + .015); box(c, x, y + .29 * h, w * .84, .29 * h, .03 * h, "#0B0D13", a); box(c, x, y - .17 * h, w * .84, .50 * h, .03 * h, "#161A25", a, EDGE, .02)
    P_ = [[(x + (l - 1.5) * w * .24, y - .17 * h + (i - (n - 1) / 2) * .098 * h) for i in range(n)] for n, l in _net]
    for l in range(3):
        for i, p in enumerate(P_[l]):
            for j, q in enumerate(P_[l + 1]):
                stroke(c, [p, q], .006 * h, SOFT, .35 * a); f = (t * 1.1 + .37 * i + .21 * j - .3 * l) % 1
                if act > .01 and (i + j + int(t * 1.1 + .37 * i + .21 * j - .3 * l)) % 3 == 0: disc(c, *mixed(p, q, f), .012 * h, GOLD, act * a)
    for l in range(4):
        for i, p in enumerate(P_[l]): b = .5 + .5 * np.sin(2.4 * t - 1.2 * l + 1.7 * i); disc(c, *p, .026 * h, INK, a); disc(c, *p, .026 * h, GOLD, act * b * a)
judge_screen = lambda x, y, h: np.array([x, y + .29 * h, 0.])


def curtain(c, x0, x1, y0, y1, shut, t=0., a=1.):
    """Two halves of cloth on a rail. shut: 1 closed, 0 drawn to the sides and gone."""
    if a < .01 or shut < .005: return
    m = (x0 + x1) / 2; half = (x1 - x0) / 2; o = a * min(1, shut * 6); stroke(c, [(x0 - .15, y1 + .06), (x1 + .15, y1 + .06)], .10, SOFT, o)
    for s in (-1, 1):
        n = 9; w = half * (.12 + .88 * shut) * 1.01
        for k in range(n):
            u0, u1 = k / n, (k + 1) / n; X0, X1 = ((x0 + u * w) if s < 0 else (x1 - u * w) for u in (u0, u1)); lo, hi = min(X0, X1), max(X0, X1); g = cairo.LinearGradient(lo, 0, hi, 0); sway = .04 * np.sin(1.3 * t + k)
            g.add_color_stop_rgba(0, *rgb("#2B2439"), o); g.add_color_stop_rgba(.45 + sway, *rgb("#6A5A80"), o); g.add_color_stop_rgba(1, *rgb("#2B2439"), o); c.set_source(g); c.rectangle(lo - .008, y0 - .05 * (1 + np.sin(k * 2.1)), hi - lo + .016, y1 - y0 + .05 * (1 + np.sin(k * 2.1))); c.fill()


def person(c, x, y, s=1., color="#6B7690", a=1.): disc(c, x, y + .98 * s, .31 * s, color, a); ink(c, color, a); c.move_to(x - .62 * s, y); c.curve_to(x - .62 * s, y + .85 * s, x + .62 * s, y + .85 * s, x + .62 * s, y); c.close_path(); c.fill()


def sack(c, x, y, s=1., a=1.):
    q = [(-.62, 1.25), (-.80, .9), (-1.25, .2), (-1.42, -.75), (-.95, -1.4), (0, -1.52), (.95, -1.4), (1.42, -.75), (1.25, .2), (.80, .9), (.62, 1.25)]; pts = np.array(q) * s + [x, y]; from scipy.interpolate import splprep, splev
    X = np.array(splev(np.linspace(0, 1, 60), splprep(pts.T, s=0)[0])).T; g = cairo.LinearGradient(0, y - 1.5 * s, 0, y + 1.3 * s); g.add_color_stop_rgba(0, *rgb("#2C2536"), a); g.add_color_stop_rgba(1, *rgb("#5A4C6B"), a); c.move_to(*X[0]); [c.line_to(*p) for p in X[1:]]; c.close_path(); c.set_source(g); c.fill(); stroke(c, [*X, X[0]], .045, "#8B7AA0", a)
    stroke(c, [(x - .84 * s, y + .98 * s), (x, y + .88 * s), (x + .84 * s, y + .98 * s)], .08 * s, "#C9A86A", a); c.save(); c.translate(x, y + 1.25 * s); c.scale(.64 * s, .17 * s); ink(c, "#0C0A10", a); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()


# ---------------------------------------------------------------- the three bars
BX, BY, BH, BW = (-4.3, 0., 4.25), -2.35, 6.1, 2.4; NAMES = ("56", "wrong numbers", "“What a great question!”")
def tint(q, j): return rgb(INK) if j < 2 else mixed(rgb(INK), rgb(WRONG), float(np.clip((q - .20) / .45, 0, 1)))


class Bars(Painted):
    """Dials (numbers): k = 1/β   a   old: the dashed outlines   grow0..2: how far each bar has grown at the beginning   coins0..2: the judge's points, in a row of their own at the height coiny   cords: the leash from outline to bar, with slack and shake   sure: 1 puts everything on the flattery"""
    def __init__(self, extra=None, z=-5, **v): self.extra = extra; super().__init__(Bars.paint, z=z, **(dict(a=1., k=0., old=0., grow0=1., grow1=1., grow2=1., coins0=0., coins1=0., coins2=0., cords=0., slack=.25, shake=0., sure=0., coiny=3.2) | v))
    def chances(self): return mixed(best(self["k"]), [0, 0, 1], self["sure"])
    def top(self, j):
        """Where a number sits: on its bar, but never across the dashed line above it, and inside the bar when that nearly fills the screen."""
        q = self.chances()[j]; g = BH * (P[j] - q); return BY + BH * q + (0 if self["old"] < .5 or g <= 0 else g if g < .6 else max(0, .6 * (1.15 - g) / .55)) - 1.05 * float(ease(.80, .86, q))
    def paint(self, c, v):
        a = v["a"]; q = mixed(best(v["k"]), [0, 0, 1], v["sure"]); stroke(c, [(-6.6, BY), (6.6, BY)], .04, EDGE, a)
        for j, x in enumerate(BX):
            bar(c, x, BY, BW, BH * q[j] * v[f"grow{j}"], tint(q[j], j), a); outline(c, x, BY, BW, BH * P[j], v["old"] * a)
            if v["cords"] > .01: top, old = BY + BH * q[j], BY + BH * P[j]; side = x + BW / 2 + .10; cord(c, (side, old), (side + .50, old), 0, v["cords"] * a, .07); cord(c, (side + .50, old), (x + BW / 2, top), v["slack"] * (.6 if abs(top - old) > .3 else .3), v["cords"] * a, .07, self.time, v["shake"]); disc(c, side + .50, old, .09, ROPE, v["cords"] * a)
        for j, n in ((0, 1), (2, 2)):
            for i in range(n):
                f = float(np.clip(v[f"coins{j}"] * n - i, 0, 1))
                if f > 0: coin(c, BX[j] + (i - (n - 1) / 2) * .92, v["coiny"] + 2 * (1 - f) ** 2, .37, min(1, 3 * f) * a, 1. if j == 2 else 0.)
        if self.extra: self.extra(self, c, v)
    def names(self, z=1): return VGroup(label("56", BX[0], BY - .88, 76, GOLD, "BOLD"), *[VGroup(label(s, BX[j], BY - .62, 46, INK, "BOLD"), label(t, BX[j], BY - 1.23, 46, INK, "BOLD")) for j, s, t in ((1, "wrong", "numbers"), (2, "“What a great", "question!”"))]).set_z_index(z)
    def numbers(self, z=1, size=58):
        g = VGroup(*[live(lambda j=j: PCT[int(round(100 * self.chances()[j]))], BX[j], lambda j=j: self.top(j) + .17, size, INK, "BOLD", PCT) for j in range(3)]).set_z_index(z); return g


def paper(lines, x, y, size=40, w=None, h=None, gap=.72, z=2):
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); s = sheet(w or t.width + 1.0, h or t.height + .9).move_to([x, y, 0]); g = VGroup(s, t).set_z_index(z); g.lines = t; return g
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
