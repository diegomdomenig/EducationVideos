"""Pieces shared by the scenes of 5.8. The tree comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py).

    PileTree   the hero: the tree with a pile of balls, one per attempt. A ball's area is its ratio, and the others make way when one swells
    Bent       PPO's line for one page, with a bead that slides along it
    lights     a wall of a thousand runs, painted as one picture
    gauge      the total weight of a pile: 27 when it's in order
    knob, tower, calc, Dialled   as in 5.5 and 5.7
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RUNS = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "reuse.json"))
COIN, RIM, BAD = "#FFDF6B", "#B8932A", "#FF6B78"; SCORE = np.array([1. if n == 22 else .5 if abs(n - 22) <= 14 else 0. for n in LEAVES]); EIGHT = 7
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; clip01 = lambda x: float(np.clip(x, 0, 1))
def updates(name): return RUNS[name]["first_batch"] + [RUNS[name]["policy"][1]]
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
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 20, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.38, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=None):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge or (color if color != INK else EDGE), stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def title(*lines, y=.45, size=96): return VGroup(*[label(s, 0, y - 1.25 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)


# ---------------------------------------------------------------- numbers that change. Every text is made beforehand, so no frame can ask for a new one
class Dialled(VMobject):
    """Shows make(fn()) with its baseline at (x(), y()). fn picks one of `pool`, a list of (key, text, colour). One single shape: a label that swaps its letters would leave the old ones on screen while other things move."""
    def __init__(self, fn, x, y, pool, size=44, weight="BOLD"):
        super().__init__(stroke_width=0, fill_opacity=1); self.fn, self.at = fn, (x, y); self.pool = {k: (np.concatenate([g.points for g in label(s, 0, 0, size, col, weight).family_members_with_points()]), col) for k, s, col in pool}; self.key = None; self.add_updater(lambda m: m.step()); self.step()
    def step(self):
        k = self.fn(); now = (k, self.at[0](), self.at[1]())
        if now != self.key: p, col = self.pool[k]; self.points = p + np.array([now[1], now[2], 0.]); self.set_fill(col, self.get_fill_opacity()); self.key = now
        return self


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


# ---------------------------------------------------------------- the tree with its pile
class PileTree(Tree):
    """Dials on top of those of Tree:  tx, ty, sx, sy  where the tree stands and how large it is
        n      how many balls have arrived (each climbs its path first)      fall  0 to 1, all balls drop out of the picture
        above  1: balls sit on top of their leaves, 0: they hang on the twigs below them      wm  from weights w0 to w1      u  update number, if a run is given (it sets policy and ratios; run[k] is the policy after k updates)
        bad    the balls at the 8 turn red      half  a rim on every ball worth half a point      cols  columns above the balls: better or worse than usual, times ratio      two  dims all but one ball at the 8"""
    R1 = .165
    def __init__(self, policy=UNIFORM, counts=None, run=None, seed=1, **v):
        self.counts = np.array(counts if counts is not None else np.ones(27), int); self.run = None if run is None else np.array(run, float); self.w0 = self.w1 = np.ones(27); self.order = np.random.default_rng(seed).permutation(np.repeat(np.arange(27), self.counts)); self.line = 2.4
        super().__init__(policy, **(dict(tx=0., ty=0., sx=1., sy=1., n=0., fall=0., above=0., wm=1., u=0., bad=0., half=0., cols=0., two=0., balls=1., leaves=0.) | v)); self.fn = PileTree.paint; self.last = None; self.fresh()
    @property
    def p(self):
        if self.run is None or not hasattr(self, "v"): return Tree.p.fget(self)
        u = min(self["u"], len(self.run) - 1); i = int(u); return mix(self.run[i], self.run[min(i + 1, len(self.run) - 1)], u - i)
    @property
    def w(self): return self.p * 27 if self.run is not None else mix(self.w0, self.w1, self["wm"])
    def weigh(self, w, **a): self.w0, self.w1 = self.w, np.array(w, float); self.v["wm"].set_value(0); return self.to("wm", 1., **a)
    def deal(self, counts, seed=1): self.counts = np.array(counts, int); self.order = np.random.default_rng(seed).permutation(np.repeat(np.arange(27), self.counts)); return self
    def put(self, x, y): return self["tx"] + self["sx"] * x, self["ty"] + self["sy"] * y
    def top(self, j): x, y = self.put(self.L["leaf"][j], Y2); return A(x, y)
    def spots(self, L=None):
        """Radius of the balls at every leaf, and where the middle of each heap stands. The heaviest heap keeps its place."""
        L = L or self.L; r = self.R1 * np.sqrt(np.maximum(self.w, 0)) * min(1, self["sx"] ** .5); wide = np.array([(1 if c <= 4 else np.ceil(np.sqrt(c))) * q for c, q in zip(self.counts, r)]); tri = np.clip((r - .22) / .12, 0, 1) * (self.counts == 3); wide = wide * (1 + tri); x = self["tx"] + self["sx"] * L["leaf"]; hub = int(np.argmax(wide * (self.counts > 0))); x[hub] = np.clip(x[hub], -6.7 + wide[hub], 6.7 - wide[hub])
        have = np.where(self.counts > 0, wide + .015, 0)
        for j in range(hub + 1, 27): k = j - 1; x[j] = max(x[j], x[k] + have[k] + have[j])
        for j in range(hub - 1, -1, -1): k = j + 1; x[j] = min(x[j], x[k] - have[k] - have[j])
        return r, x, tri
    def place(self, j, k, r, x, tri):
        c, q = self.counts[j], r[j]; m = 1 if c <= 4 else int(np.ceil(np.sqrt(c))); a, b = k % m, k // m; X, Y = (2 * a - m + 1) * q, q + 2 * q * b
        if tri[j] > 0: t = tri[j]; X, Y = X + t * ((-q, q, 0)[k] - X), Y + t * ((q, q, 2.732 * q)[k] - Y)
        return x[j] + X, self.put(0, Y2)[1] + .05 + Y
    def paint(self, c, v):
        if v["a"] < .004: return
        c.save(); c.translate(v["tx"], v["ty"]); c.scale(v["sx"], v["sy"]); Tree.paint(self, c, v); c.restore()
        L = self.L; a = v["a"] * v["balls"]; n = v["n"]; f = v["fall"]; r, x, tri = self.spots(L); seen = np.zeros(27, int); up = v["above"]
        if n < .01 or a < .01: return
        base = self.put(0, Y2)[1]
        if up > .5: [stroke(c, [self.put(L["leaf"][j], Y2), (x[j], base + .06)], .03, SOFT, .6 * a * (1 - f)) for j in range(27) if self.counts[j] and abs(x[j] - self.put(L["leaf"][j], 0)[0]) > .03]
        avg = (self.counts * SCORE).sum() / max(1, self.counts.sum()); todo = []
        for i, j in enumerate(self.order):
            k = seen[j]; seen[j] += 1; col = COIN if j == WIN else INK
            if j == EIGHT and v["bad"] > 0: col = "#%02x%02x%02x" % tuple((255 * mix(rgb(INK), rgb(BAD), v["bad"])).astype(int))
            q = n - i
            if q <= 0: continue
            if q < 4: X, Y = self.put(*self.on(j, -.25 + 2.25 * (q / 4), L)[:2]); rr = self.R1 * .8 * min(1, v["sx"] ** .5)
            else:
                rr = r[j]; X1, Y1_ = self.place(j, k, r, x, tri); P = self.put(*self.on(j, 2 - .165 * k, L)[:2]); s = ease(4, 5.5, q) * up; X, Y = X1 * s + P[0] * (1 - s), Y1_ * s + P[1] * (1 - s)
            if f > 0: h = .6 * ((i * 37) % 27) / 27; g = max(0, f * 1.6 - h); Y -= 12 * g * g; X += .5 * np.sin(i * 5) * g
            todo.append((rr, X, Y, col, j, k))
        for rr, X, Y, col, j, k in sorted(todo, key=lambda z: z[0]):
            o = a * (1 - .82 * v["two"] if j == EIGHT and k else 1); ball(c, X, Y, rr, col, o)
            if v["half"] > .01 and SCORE[j] == .5: ink(c, COIN, v["half"] * o); c.set_line_width(.05); c.new_sub_path(); c.arc(X, Y, rr + .035, 0, 7); c.stroke()
        if v["cols"] > .01:
            o = a * v["cols"]; y0 = self.line; stroke(c, [(-6.7, y0), (6.7, y0)], .035, SOFT, o)
            for j in range(27):
                if self.counts[j]: h = .72 * (SCORE[j] - avg) * self.w[j] * v["cols"]; rect(c, x[j] - .13, min(y0, y0 + h), .26, abs(h), COIN if h > 0 else BAD, .95 * o)


def on_ball(tree, make, j=EIGHT, k=0, least=.30, fit=1.1):
    """A label that rides inside a ball and grows with it."""
    base = make.copy(); m = make
    def step(q):
        r, x, tri = tree.spots(); s = r[j]; X, Y = tree.place(j, k, r, x, tri); q.become(base.copy().scale(max(.01, fit * s / base.height)).move_to([X, Y, 0])).set_opacity(clip01((s - least) / .08) * tree["a"]); return q
    m.add_updater(lambda q: step(q)); step(m); return m.set_z_index(12)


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


# ---------------------------------------------------------------- a thousand runs
_seat = np.random.default_rng(5).permutation(1000)
def lights(c, x, y, w, on, a=1., cols=40, seats=_seat):
    """`on`: 1,000 numbers from 0 (dark) to 1 (found). x, y is the middle, w the width."""
    if a < .01: return
    s = w / cols; rows = 1000 // cols
    for i in range(1000):
        k = seats[i]; q = float(on[i]); X, Y = x + (k % cols - (cols - 1) / 2) * s, y - (k // cols - (rows - 1) / 2) * s
        if q > .02: disc(c, X, Y, .62 * s, COIN, .16 * q * a)
        disc(c, X, Y, .36 * s, "#3A4154" if q < .02 else COIN, a * (.9 if q < .02 else .35 + .65 * q))


def gauge(c, x0, y, unit, h, parts, a=1., mark=27):
    """A pile's total weight as a bar. parts: (weight, colour). The frame ends at `mark`."""
    if a < .01: return
    x = x0
    for n, col in parts:
        if n > .005: g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); k = rgb(col); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(1, *(k * .72), a); c.set_source(g); c.rectangle(x, y - h / 2, n * unit, h); c.fill(); x += n * unit
    ink(c, INK, a); c.set_line_width(.055); c.rectangle(x0, y - h / 2 - .05, mark * unit, h + .1); c.stroke()
    for k in range(0, mark + 1, 3): stroke(c, [(x0 + k * unit, y - h / 2 - .05), (x0 + k * unit, y - h / 2 - (.32 if k % 9 == 0 else .2))], .035, SOFT, a)


