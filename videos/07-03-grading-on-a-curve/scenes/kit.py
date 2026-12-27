"""Pieces shared by the scenes of 7.3. The tree comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py); the dials, the towers and PPO's
line are those of 5.8, the small trees and the calculator those of 5.6, the judge and the leash those of 6.2.

    Stand    the hero: two groups of eight as columns, the second one upside down, with their water line and the frame that stretches them
    tiles    a group of eight answers as tiles, face down or open
    forest   trees side by side, each following one of our runs
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RUNS = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "runs.json"))
COIN, RIM, BAD, ROPE, WATER = "#FFDF6B", "#B8932A", "#FF6B78", "#D8B36A", "#9FE8E0"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; mixed = mix; clip01 = lambda x: float(np.clip(x, 0, 1))
def only(p, win=WIN): q = np.full(27, (1 - p) / 26); q[win] = p; return q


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
    def swap(self, outs, ins, t=.5):
        """The old picture goes first, then the new one comes."""
        self.play(*outs, run_time=.4 * t); self.play(*ins, run_time=.6 * t)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 20, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.38, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=None):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge or (color if color != INK else EDGE), stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def title(*lines, y=.45, size=96): return VGroup(*[label(s, 0, y - 1.25 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)


def Indicate(m, scale_factor=1.12):
    """A short swell, without Manim's yellow."""
    return m.animate(rate_func=there_and_back).scale(scale_factor)


# ---------------------------------------------------------------- painted pieces
def dashed(c, p, q, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, [p, q], w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()



def knob(c, x, y, r, lam, a=1.):
    """The dial: lam 0 points to the left, 1 to the right."""
    if a < .01: return
    glow(c, x, y, r * 1.9, COIN, .22 * a)
    for k in range(11): z = np.pi * (1 - k / 10); e = 1.30 if k % 5 == 0 else 1.22; stroke(c, [(x + 1.10 * r * np.cos(z), y + 1.10 * r * np.sin(z)), (x + e * r * np.cos(z), y + e * r * np.sin(z))], .05 if k % 5 == 0 else .03, INK if k <= 10 * lam + .01 else DIM, a)
    ink(c, COIN, .9 * a); c.set_line_width(.07); c.new_sub_path(); c.arc(x, y, 1.03 * r, np.pi * (1 - lam) if lam < .995 else 0, np.pi); c.stroke() if lam > .005 else c.new_path()
    g = cairo.LinearGradient(0, y + r, 0, y - r); g.add_color_stop_rgba(0, *rgb("#D9B65A"), a); g.add_color_stop_rgba(1, *rgb("#6E5722"), a); c.set_source(g); c.arc(x, y, .92 * r, 0, 7); c.fill(); g = cairo.LinearGradient(0, y + r, 0, y - r); g.add_color_stop_rgba(0, *rgb("#5E4B20"), a); g.add_color_stop_rgba(1, *rgb("#A98A3E"), a); c.set_source(g); c.arc(x, y, .74 * r, 0, 7); c.fill()
    z = np.pi * (1 - lam); stroke(c, [(x + .12 * r * np.cos(z), y + .12 * r * np.sin(z)), (x + .80 * r * np.cos(z), y + .80 * r * np.sin(z))], .13 * r, "#FFFBEA", a)


_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]
_shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, t, a=1., floors=6, color=INK):
    """Pocket, or any language model: floors of numbers. The critic's are gold."""
    if a < .01: return
    fh = w * .30; H = fh * floors * 1.12; glow(c, x, y, H * .8, color, .12 * a); k = rgb(color)
    for f in range(floors):
        y0 = y - H / 2 + f * fh * 1.12; ink(c, "#1C2130", a); c.rectangle(x - w / 2, y0, w, fh); c.fill_preserve(); ink(c, SOFT if color == INK else color, a); c.set_line_width(.022 * w + .01); c.stroke(); nx, ny = 24, 7; g = w * .94 / nx, fh * .84 / ny; q = np.clip(_shape[f] + .10 * np.sin(2.2 * t + 9 * _cell[f]), 0, 1)
        for i in range(ny):
            for j in range(nx): c.set_source_rgba(*k, float(q[i, j] ** 1.6) * a); c.rectangle(x - w * .47 + j * g[0], y0 + fh * .08 + i * g[1], g[0] * .8, g[1] * .78); c.fill()


def calc(x, y, h, shows=""):
    """The calculator. calc(...).shows is the text on its display."""
    w = h * .74; g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.09 * h, stroke_color=SOFT, stroke_width=4, fill_color="#262C3B", fill_opacity=1), RoundedRectangle(width=w * .84, height=.31 * h, corner_radius=.03 * h, stroke_width=0, fill_color="#0B0D13", fill_opacity=1).shift([0, .27 * h, 0]))
    g.add(*[RoundedRectangle(width=w * .16, height=.10 * h, corner_radius=.02 * h, stroke_width=0, fill_color="#4A5268" if i < 3 else "#7C8496", fill_opacity=1).shift([(i - 1.5) * w * .205, .02 * h - j * .135 * h, 0]) for i in range(4) for j in range(4)])
    g.move_to([x, y, 0]); g.screen = np.array([x, y + .27 * h, 0]); g.h = h; return g.set_z_index(3)
def shown(g, s, color=GOLD): t = words(s, 56 * g.h / 3, color, "BOLD"); return t.move_to(g.get_center() + UP * .27 * g.h).set_z_index(4)


def ball(c, x, y, r, color=INK, a=1.):
    if a < .01 or r < .004: return
    k = rgb(color); glow(c, x, y, r * 1.9 + .06, color, .22 * a); g = cairo.RadialGradient(x - .35 * r, y + .4 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, *np.minimum(1, k * .75 + .25), a); g.add_color_stop_rgba(.6, *(k * .93), a); g.add_color_stop_rgba(1, *(k * .66), a); c.set_source(g); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.fill()


# ---------------------------------------------------------------- PPO's line
def page_(c, x, y, h=1.0, a=1., lines=1.):
    """A small written page."""
    if a < .01: return
    w = .78 * h; glow(c, x, y, 1.15 * h, "#FFFBEA", .30 * a); rect(c, x - w / 2 - .04, y - h / 2 - .04, w + .08, h + .08, BG, .55 * a); rect(c, x - w / 2, y - h / 2, w, h, "#E6E0D0", a); [rect(c, x - .36 * w, y + h * (.30 - .16 * k), w * (.72 if k < 4 else .4), .055 * h, "#77705F", a * lines) for k in range(5)]


class Bent(Painted):
    """One page's line. good: +1 rises, -1 falls. bend 0 to 1. r: the page's ratio. ext: how much of the line is drawn. flat, slope: light up those parts. force: the arrow that shows how hard this page pulls; it dies out at the bend. sx, sy, tx, ty: size and place of the whole picture"""
    X, Y = staticmethod(lambda r: -5.5 + (r - .3) * 6.2), staticmethod(lambda y: y)
    def __init__(self, good=1, extra=None, **v):
        self.good, self.extra = good, extra; super().__init__(Bent.draw, z=-4, **(dict(a=1., bend=0., r=1., ext=1., flat=0., slope=0., bead=1., lines=1., force=0., sx=1., sy=1., tx=0., ty=0., ghost=0.) | v))
    def line(self, r, bend=None):
        b = self["bend"] if bend is None else bend; y = (lambda q: -2.75 + 2.45 * (q - .3)) if self.good > 0 else (lambda q: 2.55 - 2.45 * (q - .3)); s = min(r, 1.2) if self.good > 0 else max(r, .8); return y(r) + (y(s) - y(r)) * b
    def at(self, r): return self.spot(self.X(r), self.line(r))
    def spot(self, x, y): return A(self["tx"] + self["sx"] * x, self["ty"] + self["sy"] * y)
    def draw(self, c, v):
        a = v["a"]; X = self.X; P_ = lambda x, y: (v["tx"] + v["sx"] * x, v["ty"] + v["sy"] * y); L = lambda q, b=None: P_(X(q), self.line(q, b)); good = self.good > 0; col = COIN if good else INK; k = 1.2 if good else .8
        R = np.unique(np.r_[np.linspace(.3, .3 + 1.88 * v["ext"], 60), k]); R = R[R <= .3 + 1.88 * v["ext"] + 1e-9]; P = [L(q) for q in R]; floor = P_(0, -3.0)[1]
        if len(P) > 1:      # a light under the line
            warm = rgb("#C48A3A") if good else rgb("#5C6C98"); g = cairo.LinearGradient(0, max(p[1] for p in P), 0, floor); g.add_color_stop_rgba(0, *warm, .42 * a); g.add_color_stop_rgba(1, *warm, .05 * a); c.set_source(g); c.move_to(P[0][0], floor); [c.line_to(*p) for p in P]; c.line_to(P[-1][0], floor); c.close_path(); c.fill()
        stroke(c, [P_(-5.9, -3.0), P_(6.3, -3.0)], .05, SOFT, .9 * a); stroke(c, [P_(-5.9, -3.0), P_(-5.9, 3.0)], .05, SOFT, .9 * a); dashed(c, P_(X(1), -3.0), P_(X(1), 3.0), .03, SOFT, .55 * a)
        v["bend"] > .02 and dashed(c, P_(X(k), -3.0), P_(X(k), 3.0), .04, COIN, .7 * v["bend"] * a)
        if v["bend"] > .02 or v["ghost"] > 0: q = R[R >= 1.2] if good else R[R <= .8]; len(q) > 1 and dashed(c, L(q[0], 0), L(q[-1], 0), .05, SOFT, .55 * max(v["bend"], v["ghost"]) * a)
        for w, o in ((.95, .05), (.62, .08), (.36, .14)): stroke(c, P, w, col, o * a)
        stroke(c, P, .16, col, a)
        for name, on in (("flat", (lambda q: q >= 1.2) if good else (lambda q: q <= .8)), ("slope", (lambda q: q <= 1.2) if good else (lambda q: q >= .8))):
            if v[name] > .01: Q = [L(q) for q in R if on(q)]; stroke(c, Q, .70, "#FFFBEA", .22 * v[name] * a); stroke(c, Q, .24, "#FFFBEA", v[name] * a)
        if self.extra: self.extra(self, c, v)
        x, y = L(v["r"]); past = ease(1.13, 1.2, v["r"]) if good else 1 - ease(.8, .87, v["r"]); f = v["force"] * (1 - v["bend"] * past)
        if f > .02: d = np.array([6.2 * v["sx"] * (1 if good else -1), 2.45 * v["sy"]]); d /= np.hypot(*d); p = np.array([x, y]); arrow(c, p + .3 * d, p + (.62 + 1.75 * f) * d, .24, "#FFFBEA", min(1., 3 * f) * a, .62)
        page_(c, x, y, 1.05, v["bead"] * a, v["lines"])
def axes_labels(B, size=54):
    """Names of the axes and the mark at 1."""
    return VGroup(label("ratio", 5.4, -3.68, size, SOFT), label("1", B.X(1) - .08, -3.68, size, INK)).set_z_index(6)
def mark(B, r, size=54): return label(str(r), B.X(r) + (.28 if r > 1 else -.28), -3.68, size, COIN, "BOLD")


def mini(c, x, y, sx, sy, p, a=1., bad=None, gold=1.):
    """A whole tree, scaled, with its middle at x and the foot of its trunk at y. The winner is gold, `bad` is red."""
    p = np.asarray(p, float); p = np.maximum(p, 0); p = p / p.sum(); L = layout(p); c.save(); c.translate(x, y - Y0 * sy); c.scale(sx, sy); order = [j for j in range(27) if j not in (WIN, bad)] + [j for j in (bad, WIN) if j is not None]
    for j in order:
        col = rgb("#E8EBF3") * (1 - gold) + rgb("#FFDF6B") * gold if j == WIN else rgb(WRONG) if j == bad else rgb("#E8EBF3"); al = a * (1 if j in (WIN, bad) else .85); ink(c, col, al)
        if L["own"][j] > 1e-4: c.rectangle(L["root"][j // 3] + L["lo"][j] - .01, Y0, L["own"][j] + .02, YT - Y0 + .01); c.fill()
        for k in (0, 1):
            l, r, h = edges(L, j, k); g = max(0., .035 - (r - l).max() / 2); c.move_to(l[0] - g, h[0]); [c.line_to(q - g, w) for q, w in zip(l[1:], h[1:])]; [c.line_to(q + g, w) for q, w in zip(r[::-1], h[::-1])]; c.close_path(); c.fill()
    c.restore(); return lambda j: (x + sx * L["leaf"][j], y + sy * (Y2 - Y0))


def calculator(c, x, y, h, lamp, a=1.):
    """The checker of 5.4, with a golden lamp (0 to 1)."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a)
    def box(x0, y0, w0, h0, r, color, al): ink(c, color, al); c.new_sub_path(); [c.arc(x0 + sx * (w0 / 2 - r), y0 + sy * (h0 / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
    box(x, y, w, h, .09 * h, "#262C3B", a); c.fill_preserve(); ink(c, SOFT, a); c.set_line_width(.018 * h); c.stroke(); box(x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a); c.fill()
    for i in range(4):
        for j in range(4): box(x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a); c.fill()
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    if lamp > .01: glow(c, lx, ly, .42 * h, GOLD, .95 * lamp * a); disc(c, lx, ly, .105 * h, GOLD, lamp * a)


def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()

def cord(c, p, q, slack=.3, a=1., w=.11, t=0., shake=0.):
    """The leash. slack is how far it hangs through; 0 is taut."""
    if a < .01: return
    s = np.linspace(0, 1, 44); p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9); X = p + np.outer(s, d); X[:, 1] -= slack * 4 * s * (1 - s); X += np.outer(shake * np.sin(np.pi * s) * np.sin(38 * t), n)
    stroke(c, X, w * 2.4, ROPE, .16 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .70, ROPE, a); L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]
    for z in np.arange(.12, L[-1], .19):
        x, y = np.interp(z, L, X[:, 0]), np.interp(z, L, X[:, 1]); i = min(int(np.searchsorted(L, z)), 43); u = X[i] - X[i - 1]; u /= np.hypot(*u) + 1e-9; v = np.array([-u[1], u[0]]) * w * .36; stroke(c, [(x - u[0] * .05 - v[0], y - u[1] * .05 - v[1]), (x + u[0] * .05 + v[0], y + u[1] * .05 + v[1])], .025, "#8D6E3A", a)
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


# ---------------------------------------------------------------- groups of eight
S8, S7 = 7 ** .5, 7 ** -.5; G = 1.9; SPREAD = 7 ** .5 / 8; STRETCH = G / SPREAD        # weights 2.65 and 0.38; one unit of a grade on the screen; the spread; points are drawn this large once the spread is one tall
ENDS_L, ENDS_R, ODD = (5, 9, 32, 22, 26, 15, 8, 1), (22, 22, 22, 8, 22, 22, 22, 22), 3   # what the eight attempts end on. The odd one out stands at the same place in both groups
def wavy(c, x0, x1, y, t, a=1., w=.075):
    if a < .01 or x1 - x0 < .05: return
    pts = [(x, y + .035 * np.sin(2.2 * x + 2.4 * t)) for x in np.linspace(x0, x1, 60)]; stroke(c, pts, 3 * w, WATER, .18 * a); stroke(c, pts, w, WATER, a)
def spike(c, x, y, w, h, color, a=1., head=1.):
    """A column that ends in an arrowhead, h above (or below) y."""
    if abs(h) < .012 or a < .01: return
    s = np.sign(h); q = min(.75 * w, .55 * abs(h)) * head; b = y + h - s * q; ink(c, color, a); c.move_to(x - w / 2, y); c.line_to(x - w / 2, b); c.line_to(x, y + h) if head > .02 else None; c.line_to(x + w / 2, b); c.line_to(x + w / 2, y); c.close_path(); c.fill()
def bracket(c, x, y, h, a=1., color=INK, side=-1, w=.06): a > .01 and stroke(c, [(x - .16 * side, y), (x, y), (x, y + h), (x - .16 * side, y + h)], w, color, a)


def stand(m, c, v):
    for s, right, k in (("l", False, 1), ("r", True, 7)):
        a = v["a"] * v[s]
        if a < .01: continue
        cx, gap, y, u = v["x" + s], v["g" + s], v["y" + s], v["u"]; avg = k / 8; rise = v["w" + s]; floor = y - avg * u; now = floor + avg * u * rise; w = .76 * gap; x0, x1 = cx - 4 * gap, cx + 4 * gap; f = v["f" + s]
        if f > .01:                                # the frame, one spread tall, above the water on the left and below it on the right
            h = SPREAD * u * (-1 if right else 1); lo = min(y, y + h); g = .75 + .25 * np.sin(3 * m.time)
            for q, o in ((.42, .07), (.26, .12)): ink(c, COIN, o * f * a * g); c.set_line_width(q); rounded(c, cx, lo + abs(h) / 2, 8 * gap + .24, abs(h), .08); c.stroke()
            ink(c, COIN, .10 * f * a); rounded(c, cx, lo + abs(h) / 2, 8 * gap + .24, abs(h), .08); c.fill_preserve(); ink(c, COIN, f * a); c.set_line_width(.075); c.stroke()
        for i in range(8):
            good = (i == ODD) != right; x = cx + (i - 3.5) * gap; n = clip01(v["n" + s] - i)
            if n < .01: continue
            if good:
                top = floor + u * n; rect(c, x - w / 2, floor, w, max(0, min(top, now) - floor), COIN, a * (1 - .80 * rise) * (1 - v["cut"]))
                if top > now: (i == ODD or right) and glow(c, x, top, 1.1 * gap, COIN, .30 * a * rise); spike(c, x, now, w, top - now, COIN, a, v["arr"])
            else:
                rect(c, x - w / 2, floor - .05, w, .10, SOFT, a * (1 - rise)); spike(c, x, now, w, floor - now, BAD, a * min(1, 1.5 * rise), v["arr"])
        wavy(c, x0 - .1, x0 - .1 + (8 * gap + .2) * min(1, 3 * rise), now, m.time, a * min(1, 8 * rise))
        if v["b" + s] > .01: bracket(c, v["bx" + s], y, G * (-1 if right else 1), v["b" + s] * a, COIN, 1 if right else -1, .08)
class Stand(Painted):
    """l, r: the two groups. x_, g_: middle and spacing. y_: where the water comes to rest. u: how tall one point is. n_: columns that have grown. w_: the water has risen. arr: columns end in arrowheads. cut: nothing below the water. f_: the frame, one spread tall. b_, bx_: a bracket as tall as 1 on the scale of the grades"""
    def __init__(self, z=-4, **v): super().__init__(stand, z=z, **(dict(a=1., l=1., r=1., xl=-3.5, xr=3.5, gl=.76, gr=.76, yl=-2.3, yr=2.3, u=STRETCH, nl=8., nr=8., wl=1., wr=1., arr=1., cut=1., fl=0., fr=0., bl=0., br=0., bxl=-.3, bxr=.3) | v))


def tile(c, x, y, w, h, a=1., face=1., good=False):
    """One answer. face: 0 shows the back, 1 the front."""
    if a < .01: return
    s = abs(2 * face - 1); ww = max(.03, w * (.08 + .92 * s)); front = face > .5; good and front and glow(c, x, y, .95 * w, COIN, .35 * a); r = min(.12, .3 * ww); ink(c, NODE if front else "#2B3346", a); rounded(c, x, y, ww, h, r); c.fill_preserve(); ink(c, (COIN if good else EDGE) if front else SOFT, a); c.set_line_width(.055 if good and front else .04); c.stroke()
    if not front: [stroke(c, [(x - .28 * ww, y + q * h), (x + .28 * ww, y + q * h)], .035, "#59617A", a) for q in (-.2, 0, .2)]
def forest(names, xs, foot=-2.65, sx=.315, sy=.90, bad=()):
    """Trees that follow our runs. Dials t0, t1, t2 run from 0 to 1 over 100 groups; frame: grades on a curve."""
    P = [np.array(RUNS[n]) for n in names]; off = [int(np.where(np.arange(27) == WIN, 0, p[-1]).argmax()) if i in bad else None for i, p in enumerate(P)]
    def paint(m, c, v):
        for i, p in enumerate(P):
            f = v[f"t{i}"] * (len(p) - 1); k = int(min(f, len(p) - 2)); q = mix(p[k], p[k + 1], f - k); o = v["a"] * v[f"o{i}"]
            if o < .01: continue
            glow(c, xs[i], foot + 2.6, 2.4, BAD if i in bad and v[f"t{i}"] > .1 else COIN, .16 * o * v[f"t{i}"]); at = mini(c, xs[i], foot, sx, sy, q, o, off[i]); r = np.random.default_rng(int(m.time * 2.2 + i) if 0 < v[f"t{i}"] < 1 else 0)
            if .003 < v[f"t{i}"] < .997:
                L = layout(q); u = (m.time * 2.2 + i) % 1
                for j in r.choice(27, 8, p=q / q.sum()): x, y, _ = m.path(j, -.25 + 2.25 * u, L); disc(c, xs[i] + sx * x, foot + sy * (y - Y0), .085, "#FFFBEA", .95 * o)
    m = Painted(paint, z=-4, a=1., t0=0., t1=0., t2=0., o0=1., o1=1., o2=1.); return m
Painted.path = lambda self, j, u, L: Tree.on(self, j, u, L)


def frac(n, d, x, y, size=64, color=INK):
    """A fraction with its middle at (x, y)."""
    k = size / 64; return VGroup(label(str(n), x, y + .12 * k, size, color, "BOLD"), Line([x - .30 * k, y, 0], [x + .30 * k, y, 0], stroke_width=5 * k, color=color), label(str(d), x, y - .62 * k, size, color, "BOLD")).set_z_index(12)
def num(s, x, y, size=64, color=INK): return label(s, x, y, size, color, "BOLD").set_z_index(12)
def ending(top, *names, size=88): return VGroup(label(top, 0, 1.15, 40, SOFT), *[label(n, 0, -.1 - 1.15 * k, size, INK, "BOLD") for k, n in enumerate(names)]).set_z_index(25)
