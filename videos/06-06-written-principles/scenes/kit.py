"""Pieces shared by the scenes of 6.6. The clock, labels, judge and people come from 6.4, the tower and the wire from 6.1, all on the Painted picture of 5.4.

    Crowd          the shot to remember: thousands of characters in the dark, one image, lit figure by figure by beams from the list
    fig            one character, one unit high: the assistant and the guard of 5.1, and everybody else
    lamps, belt, card, shop, food     the row of lamps under the list, the conveyor with its answers, the grocery store
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
SLATE, ROPE, RED_INK = "#5A6273", "#D9B676", "#C4202F"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
sm = lambda t: (lambda x: x * x * (3 - 2 * x))(float(np.clip(t, 0, 1)))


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
PCT = [f"{n}%" for n in range(101)]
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
def coin(c, x, y, r=.34, a=1., bad=0.):
    if a < .01: return
    glow(c, x, y, r * 2.3, WRONG if bad > .5 else GOLD, .32 * a); disc(c, x, y, r, "#B98F38", a); disc(c, x, y + r * .06, r * .93, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y + r * .06, r * .68, 0, 7); c.stroke()
    if bad > .01: ink(c, WRONG, bad * a); c.set_line_width(r * .20); c.new_sub_path(); c.arc(x, y, r * 1.02, 0, 7); c.stroke()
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
def paper(lines, x, y, size=40, w=None, h=None, gap=.72, z=2):
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); s = sheet(w or t.width + 1.0, h or t.height + .9).move_to([x, y, 0]); g = VGroup(s, t).set_z_index(z); g.lines = t; return g
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)

BLUE, GREY = "#3B82F6", "#6B7488"; chance = lambda g: 1 / (1 + 2. ** -g)
def bars_page(c, x, y, w, h, rows, a=1., paper=PAPER, bar_="#8D8675", seed=1, cols=None, shown=1.):
    """A lit page with grey bars for text. cols: colour of a row, by number."""
    if a < .01: return
    box(c, x + .07, y - .07, w, h, .05, "#000000", .35 * a); box(c, x, y, w, h, .05, paper, a); g = np.random.default_rng(seed).uniform(.78, 1, rows); pitch = h * .86 / rows
    for k in range(rows):
        f = float(np.clip(shown * rows - k, 0, 1))
        if f > 0: X0 = x - w * .43; Y = y + h * .43 - pitch * (k + .5); L = w * .86 * g[k] * (.55 if k == rows - 1 else 1) * f; stroke(c, [(X0, Y), (X0 + L, Y)], pitch * .46, (cols or {}).get(k, bar_), a)
def bubble(c, x, y, w, h, left=True, color="#39435C", a=1., rows=2, bars_=INK):
    if a < .01: return
    box(c, x, y, w, h, .2, color, a); s = -1 if left else 1; ink(c, color, a); c.move_to(x + s * (w / 2 - .35), y - h / 2 + .02); c.line_to(x + s * (w / 2 + .12), y - h / 2 - .28); c.line_to(x + s * (w / 2 - .75), y - h / 2 + .02); c.close_path(); c.fill()
    for k in range(rows): Y = y + h * .5 - h * (k + .5) / rows; q = w * (.78 if k < rows - 1 else .5); stroke(c, [(x - w * .39, Y), (x - w * .39 + q, Y)], h / rows * .26, bars_, .85 * a)
def person(c, x, y, s=1., color="#8792AB", a=1.):
    if a < .01: return
    disc(c, x, y + .98 * s, .31 * s, color, a); ink(c, color, a); c.move_to(x - .62 * s, y); c.curve_to(x - .62 * s, y + .85 * s, x + .62 * s, y + .85 * s, x + .62 * s, y); c.close_path(); c.fill()



# ---- the tower and the wire of 6.1
_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]; _shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, t, a=1., floors=4, fh=.30, hot=-1.):
    """A language model: floors of numbers with blue rivers rising through them. hot: a front of light that has come down so many floors."""
    if a < .01: return
    f_ = w * fh; H = f_ * floors * 1.12; glow(c, x, y, max(H, w) * .85, BLUE, .22 * a)
    for f in range(floors):
        y0 = y - H / 2 + f * f_ * 1.12; box(c, x, y0 + f_ / 2, w, f_, min(.05 * w, .3 * f_), "#1C2130", a, SOFT, .012 * w + .01); nx, ny = 20, 5; gx, gy = w * .92 / nx, f_ * .74 / ny; d = floors - 1 - f; heat = np.exp(-((hot - d) / .7) ** 2) if hot > -.9 else 0
        q = np.clip(_shape[f % 6] + .10 * np.sin(2.2 * t + 9 * _cell[f % 6]), 0, 1)
        for i in range(ny):
            for j in range(nx): v = float(q[i, j] ** 1.6); k = rgb(INK) * (1 - heat) + rgb(GOLD) * heat; c.set_source_rgba(*k, min(1, v * (1 + heat) + .25 * heat) * a); c.rectangle(x - w * .46 + j * gx, y0 + f_ * .13 + i * gy, gx * .8, gy * .76); c.fill()
    for k in range(5):
        rx = x + (k - 2) * w * .19; pts = [(rx + .012 * w * np.sin(6 * s + 3 * t + k), y - H / 2 - .06 * w + s * (H + .12 * w)) for s in np.linspace(0, 1, 24)]; stroke(c, pts, .040 * w, BLUE, .38 * a); stroke(c, pts, .016 * w, "#7FB0FF", .95 * a)
        for q in range(3): f = (t * .5 + q / 3 + .17 * k) % 1; disc(c, rx, y - H / 2 + f * H, .016 * w, "#DCEAFF", a)


def chunk(c, x0, x1, y, h, col, a=1., edge=False):
    """A thick arrow from x0 to x1."""
    w = x1 - x0; s = np.sign(w) or 1.; hd = min(abs(w), .62 * h)
    if abs(w) < .02 or a < .01: return
    xb = x1 - s * hd; c.move_to(x0, y - .24 * h); [c.line_to(*q) for q in ((xb, y - .24 * h), (xb, y - .5 * h), (x1, y), (xb, y + .5 * h), (xb, y + .24 * h), (x0, y + .24 * h))]; c.close_path(); ink(c, col, a); c.fill()


class Wire(Painted):
    """Glass beads 0, 1, 2 ... on a glowing wire that sags under them, at places p0, p1 ... (in points). All of it is one object with a camera of its own.
    a, y (height of the wire on screen), len; u (units per point), off (where score 0 of the beads sits); Z, cx (the camera: zoom, and which place is in the middle)
    v0.. (visible), g0.. (0 glass, 1 gold), h0.. (lift off the wire), k0.. (string to the flag), l0.. (lit up); r (radius), sag, ring (0 to 1, it hums), wg (the wire turns gold)
    br (bracket between self.pair, bdy away from the wire), bar (the chance; by its height, bh how thick)."""
    def __init__(self, places, extra=None, z=-3, flags=(), pair=(0, 1), barw=13.2, **v):
        n = len(places); self.n, self.extra, self.pair, self.barw, self.fl, self.balls, self.kicks, self.hits = n, extra, pair, barw, {}, [], [], []
        d = dict(a=1., y=.3, u=2.9, off=0., Z=1., cx=0., r=.62, sag=.26, wg=0., ring=0., br=0., bar=0., by=3.05, bh=1.0, bdy=1.05, even=0., len=1.)
        for i, p in enumerate(places): d |= {f"p{i}": p, f"v{i}": 1., f"g{i}": 0., f"h{i}": 0., f"k{i}": 1., f"l{i}": 0.}
        super().__init__(Wire.paint, z=z, **(d | v))
    def world(self, i): return self["off"] + self["u"] * self[f"p{i}"]
    def knock(self, i, f, w): return sum(s * np.exp(-2.4 * (self.time - t0)) * np.sin(w * (self.time - t0)) for t0, j, s in self.hits if j == i and 0 <= self.time - t0 < 2.5) * f
    def bend(self, x):
        """How far the wire is from its height, at the place x (or places), in the wire's own units."""
        x = np.asarray(x, float); y = .16 * self["ring"] * np.sin(34 * self.time) * np.cos(np.pi * x / 14.4)
        for i in range(self.n): y = y - (self["sag"] * float(np.clip(1 - 2.5 * abs(self[f"h{i}"]), 0, 1)) * self[f"v{i}"] + self.knock(i, .34, 13)) * np.exp(-np.abs(x - self.world(i)) / 2.1)
        return y
    def x(self, i): return (self.world(i) - self["cx"]) * self["Z"]
    def at(self, i): return A(self.x(i), self["y"] + self["Z"] * (float(self.bend(self.world(i))) + self[f"h{i}"]))
    def lean(self, i): return self.knock(i, .20, 7)
    def high(self, x): return self["y"] + self["Z"] * float(self.bend(x / self["Z"] + self["cx"]))
    def gap(self): return self[f"p{self.pair[1]}"] - self[f"p{self.pair[0]}"]
    def vote(self, start, end, t0, d=.6, color=GOLD, s=1.):
        """A vote flies from start to a bead (its number), which it hits at t0 + d. s: how hard. The bead swings by itself; where it slides to is up to the scene."""
        self.balls.append((t0, d, start, (lambda: self.at(end)) if isinstance(end, int) else end, color, s))
        if isinstance(end, int): self.hits.append((t0 + d, end, s))
        return self
    def paint(self, c, v):
        a = v["a"]; Z = v["Z"]; now = self.time
        if a < .004: return
        X = [self.x(i) for i in range(self.n)]; P = [self.at(i) for i in range(self.n)]; L = 7.6 * v["len"]
        if v["len"] > .01:
            xs = np.unique(np.r_[np.linspace(-L, L, 130), [q for q in X if abs(q) < L]]); ys = v["y"] + Z * self.bend(xs / Z + v["cx"]); pts = list(zip(xs, ys)); t = Z ** .6; k = rgb(INK) * (1 - v["wg"]) + rgb(GOLD) * v["wg"]
            for q in range(16): stroke(c, pts, (1.55 - .082 * q) * t, k, (.010 + .0022 * q) * a)
            stroke(c, pts, .21 * t, k * .42, a); stroke(c, pts, .15 * t, k * .80, a); stroke(c, [(x, y + .025 * t) for x, y in pts], .06 * t, "#FFFFFF", a)
            for q in (0, .5): s = ((now * .16 + q) % 1) * 2 * L - L; y = v["y"] + Z * float(self.bend(s / Z + v["cx"])); glow(c, s, y, .9 * t, k, .75 * a)
        for i, (m, dy) in self.fl.items():
            al = a * v[f"v{i}"] * v[f"k{i}"]
            if al > .01: an = self.lean(i); stroke(c, [P[i], (P[i][0] - np.sin(an) * dy * Z, P[i][1] + np.cos(an) * dy * Z)], .06 * Z, SOFT, al)
        if v["br"] > .01:
            i, j = self.pair; x0, x1 = sorted((X[i], X[j])); y = v["y"] + v["bdy"]; s = -1 if v["bdy"] > 0 else 1; q = [(x0, y + .3 * s), (x0, y), (x1, y), (x1, y + .3 * s)]; stroke(c, q, .34, GOLD, .13 * v["br"] * a); stroke(c, q, .12, GOLD, v["br"] * a)
        if v["bar"] > .01:
            p = chance(self.gap()); p = p * (1 - v["even"]) + .5 * v["even"]; w = self.barw; y = v["by"]; h = v["bh"]; al = v["bar"] * a; glow(c, w * (1 - p) / 2, y, 3.2, INK, .10 * al)
            for x0, ww, col in ((-w / 2, w * (1 - p) - .05, GREY), (-w / 2 + w * (1 - p) + .05, w * p - .05, INK)): box(c, x0 + ww / 2, y, ww, h, min(.14, ww / 2.1), col, al)
        for i in range(self.n):
            al = a * v[f"v{i}"]
            if al > .01: self.bead(c, *P[i][:2], v["r"] * Z, v[f"g{i}"], v[f"l{i}"], al)
        for t0, d, i, q, strong in self.kicks:      # a push on bead i: an arrow of signed length q that grows, and fades
            f = (now - t0) / d
            if 0 <= f < 1: al = a * min(1, 5 * (1 - f)); e = sm((now - t0) / .35); chunk(c, X[i], X[i] + q * e, v["y"] + 1.0 * Z + .25, .62, GOLD if strong else INK, al)
        for t0, d, p, q, col, s in self.balls:
            f = (now - t0) / d
            if not 0 <= f < 2.2: continue
            q = q() if callable(q) else q; way = lambda e: (p[0] + (q[0] - p[0]) * e, p[1] + (q[1] - p[1]) * e + 1.0 * np.sin(np.pi * e)); R = .20 + .08 * s
            if f < 1:
                for k in range(16): disc(c, *way(max(0., f - .022 * k) ** 1.35), R * (1 - k / 17), col, .45 * (1 - k / 16) * a)
                x, y = way(f ** 1.35); glow(c, x, y, 1.3, col, .85 * a); disc(c, x, y, R, "#FFFBEA", a)
            else:
                e = (f - 1) / 1.2; g = (1 - e) ** 1.5; rr = v["r"] * Z; glow(c, q[0], q[1], rr * (1.8 + 1.6 * e), col, g * a)
                for k in range(10): th = .6283 * k + .3; r0, r1 = rr * (1.15 + 1.1 * s * e), rr * (1.35 + 1.9 * s * e ** .7); stroke(c, [(q[0] + r0 * np.cos(th), q[1] + r0 * np.sin(th)), (q[0] + r1 * np.cos(th), q[1] + r1 * np.sin(th))], .10 * g + .01, col, g * a)
        if self.extra: self.extra(self, c, v)

    def bead(self, c, x, y, r, gold, lit, a):
        """A glass ball: dark at the rim, lit from within, a window of light at the top left and a warm spot where the light leaves it."""
        k = rgb("#C9D6EE") * (1 - gold) + rgb("#FFD966") * gold; glow(c, x, y, r * (2.1 + .7 * lit), GOLD if gold > .5 or lit > .5 else INK, (.42 + .4 * lit) * a); disc(c, x, y, r * 1.04, BG, a)
        g = cairo.RadialGradient(x + .25 * r, y - .38 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, *(k * .3 + .7), a); g.add_color_stop_rgba(.38, *(k * .88), a); g.add_color_stop_rgba(.8, *(k * .50), a); g.add_color_stop_rgba(1, *(k * .30), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
        stroke(c, [(x - .93 * r, y), (x + .93 * r, y)], .10 * r, "#FFFFFF", .22 * a); ink(c, np.minimum(1, k * 1.15), a); c.set_line_width(.07 * r); c.arc(x, y, r * .965, 0, 7); c.stroke()
        c.save(); c.translate(x - .34 * r, y + .42 * r); c.rotate(.6); c.scale(1, .55); disc(c, 0, 0, .34 * r, "#FFFFFF", .92 * a); c.restore(); disc(c, x - .60 * r, y + .02 * r, .07 * r, "#FFFFFF", .8 * a); ink(c, "#FFFFFF", .5 * a); c.set_line_width(.05 * r); c.arc(x, y, .78 * r, -1.25, -.35); c.stroke()

    def flag(self, i, lines, dy, size=44, color=INK):
        """An answer that hangs above (dy > 0) or below its bead. It follows the bead, the camera and the swing."""
        g = .0148 * size; t = typed(lines, 0, 0, size, g, color, "BOLD"); [q.set_x(0) for q in t]; h = g * len(lines) + .34; t.shift(UP * ((len(lines) - 1) * g / 2 - .0052 * size))
        m = VGroup(RoundedRectangle(width=t.width + .5, height=h, corner_radius=.16, stroke_color=color if color != INK else SOFT, stroke_width=3.4, fill_color="#232A3B", fill_opacity=1), t).set_z_index(6); self.fl[i] = (m, dy); m.add(VectorizedPoint(ORIGIN), VectorizedPoint(RIGHT))      # where it is, how large and how tilted: kept in the shape itself, so that a fade's copies can't mix it up
        def go(q):
            an, z = self.lean(i), self["Z"]; to = self.at(i) + dy * z * A(-np.sin(an), np.cos(an))
            at, d = q[-2].get_center(), q[-1].get_center() - q[-2].get_center(); z0, a0 = np.hypot(d[0], d[1]), np.arctan2(d[1], d[0])
            if abs(z - z0) > 1e-6: q.scale(z / z0, about_point=at)
            if abs(an - a0) > 1e-5: q.rotate(an - a0, about_point=at)
            q.shift(to - at)
        m.add_updater(go); return m.update()


# ---------------------------------------------------------------- the crowd
CREAM = "#FFF1CF"                        # lamp light: pale enough to stay warm after the final glow
HUES = ("#D9CDB8", "#B9A78E", "#9CC7A4", "#C9A3C8", "#C98F78", "#A8B0C4", "#D8B58A", "#8FB3A8", "#BFA0A0", "#E3DCCB", "#A995C9", "#B5BE8C"); SKIN = ("#F0CFAE", "#D8A47C", "#A9744F", "#7C5238", "#F5DDC5")
KINDS = ("plain", "long", "top", "cook", "crown", "wizard", "bun", "beard", "cap", "straw", "hood", "small", "bald", "curls", "feather", "scarf")


def fig(c, kind, x=0., y=0., s=1., hue=0, skin=0, mood=0, a=1., flat=None, t=0.):
    """One character, its foot at x, y, about s high. mood: 0 neutral, 1 a smile, -1 a frown. flat: one plain colour, for the map of who is where."""
    if a < .004: return
    P = lambda col, o=1.: ink(c, flat if flat is not None else col, o * a if flat is None else 1.)
    def poly(pts, col, o=1.): P(col, o); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
    def oval(px, py, rx, ry, col, o=1., a0=0., a1=7.): P(col, o); c.save(); c.translate(px, py); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, a0, a1); c.close_path(); c.restore(); c.fill()
    def bar(x0, y0, w, h, col): P(col); c.rectangle(x0, y0, w, h); c.fill()
    def line(pts, w, col): P(col); c.set_line_width(w); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    body = {"assistant": INK, "guard": "#8B96AE", "joker": "#E8A33D", "robe": "#4A4458", "granny": "#C79BC0", "sly": "#6E7A62"}.get(kind) or (hue if isinstance(hue, str) else HUES[hue % 12]); face = {"assistant": "#FFFFFF", "guard": "#D8B08C", "granny": "#F0CFAE", "robe": "#E2BE9C", "joker": "#F5DDC5", "sly": "#E7C6A4"}.get(kind) or SKIN[skin % 5]; dark = rgb(body) * .62
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind == "small": c.scale(.72, .72)
    if kind == "long": oval(0, .70, .235, .26, "#5A3B2A"); bar(-.225, .48, .45, .22, "#5A3B2A")
    if kind == "hood": oval(0, .74, .25, .27, dark)
    if kind == "granny": oval(0, .80, .235, .20, "#E8E6EA"); oval(0, 1.01, .09, .085, "#E8E6EA")
    if kind == "curls": [oval(.19 * np.cos(q), .76 + .19 * np.sin(q), .10, .10, "#3C2A22") for q in np.linspace(-.5, 3.64, 8)]
    P(body); c.new_path(); c.move_to(-.31, 0); c.curve_to(-.33, .45, -.19, .545, 0, .545); c.curve_to(.19, .545, .33, .45, .31, 0); c.close_path(); c.fill()
    if flat is None: oval(.0, .50, .13, .05, dark, .5)
    oval(0, .73, .198, .198, face)
    if kind == "bun": oval(0, .82, .205, .13, "#40302A", 1., 0, np.pi); oval(0, .97, .08, .08, "#40302A")
    if kind == "plain": oval(0, .78, .205, .165, ("#40302A", "#8A5A2B", "#1F1B1D", "#B9A27A")[hue % 4], 1., 0, np.pi)
    if kind == "top": bar(-.27, .85, .54, .045, "#2B2E3A"); bar(-.17, .87, .34, .26, "#2B2E3A"); bar(-.17, .89, .34, .05, dark)
    if kind == "cook": bar(-.155, .86, .31, .11, "#F2F2F0"); [oval(q * .13, 1.02, .115, .10, "#F2F2F0") for q in (-1, 0, 1)]
    if kind == "crown": poly([(-.18, .86), (-.21, 1.07), (-.09, .97), (0, 1.10), (.09, .97), (.21, 1.07), (.18, .86)], "#D9C26A")
    if kind == "wizard": poly([(-.29, .84), (.29, .84), (.04, 1.36)], "#5D4E86"); oval(0, .58, .13, .17, "#E8E6EA")
    if kind == "beard": oval(0, .64, .175, .15, "#6B4A33"); oval(0, .74, .15, .10, face); oval(0, .81, .20, .12, "#6B4A33", 1., 0, np.pi)
    if kind == "cap": oval(0, .82, .205, .14, dark, 1., 0, np.pi); bar(0, .81, .30, .04, dark)
    if kind == "straw": oval(0, .87, .33, .05, "#CDB57A"); oval(0, .88, .17, .13, "#CDB57A", 1., 0, np.pi)
    if kind == "feather": oval(0, .86, .27, .06, "#6A3F3F"); oval(.02, .88, .17, .10, "#6A3F3F", 1., 0, np.pi); line([(.14, .92), (.30, 1.18)], .045, "#EFE9DB")
    if kind == "scarf": oval(0, .535, .17, .06, "#A95B52"); bar(.05, .30, .09, .22, "#A95B52"); oval(0, .80, .20, .14, "#8A5A2B", 1., 0, np.pi)
    if kind == "guard": oval(0, .755, .235, .235, "#6D778E", 1., 0, np.pi); bar(-.28, .73, .56, .05, "#4C556A"); bar(-.022, .97, .044, .12, "#E8DDBE"); line([(.42, 0), (.42, 1.03)], .032, "#8C7A5C"); poly([(.42, 1.22), (.355, 1.02), (.485, 1.02)], INK)
    if kind == "joker":
        for q, col in ((-1, "#7E57A8"), (1, "#3FA37C")): poly([(0, .84), (q * .20, .82), (q * .34, 1.10), (0, 1.02)], col); oval(q * .34, 1.10, .045, .045, "#FFE680")
        [oval(q, .30, .035, .035, "#7E57A8") for q in (-.12, 0, .12)]
    if kind == "robe": poly([(-.10, .52), (.10, .52), (.05, .28), (-.05, .28)], "#F2F2F0"); [oval(q * .19, .78, .075, .16, "#E8E6EA") for q in (-1, 1)]; oval(0, .86, .19, .09, "#E8E6EA", 1., 0, np.pi)
    if kind == "sly": bar(-.30, .85, .60, .045, "#2E3328"); oval(0, .87, .185, .14, "#2E3328", 1., 0, np.pi); line([(-.10, .665), (0, .685), (.10, .665)], .03, "#2B211C")
    if flat is None:
        e = "#16181F"; ey = .755 if kind not in ("guard",) else .695; wink = 1 - np.exp(-(((t % 3.9) - 3.4) / .07) ** 2)
        for q in (-1, 1): oval(q * .072, ey, .022, .024 * wink + .004, e)
        if kind == "granny": [(ink(c, "#7A7F90", a), c.set_line_width(.014), c.new_path(), c.arc(q * .075, ey, .052, 0, 7), c.stroke()) for q in (-1, 1)]
        if kind in ("robe", "guard"): [line([(q * .035, ey + .045), (q * .12, ey + .075)], .02, e) for q in (-1, 1)]
        ink(c, e, a); c.set_line_width(.018); c.new_path()
        if mood > 0: c.arc(0, .69, .075, -np.pi * .85, -np.pi * .15)
        elif mood < 0: c.arc(0, .585, .07, np.pi * .22, np.pi * .78)
        else: c.move_to(-.05, .635); c.line_to(.05, .635)
        c.stroke()
        if kind == "assistant": poly([(0, .47), (-.09, .515), (-.09, .425)], "#B98A2E"); poly([(0, .47), (.09, .515), (.09, .425)], "#B98A2E")
    c.restore()


HOR, NEAR, TX, TY0, TY1 = 1.55, 6.35, 11.6, -5.7, 2.6       # the horizon, how far below it the first row stands, and the edges of the picture
size_at = lambda y: 2.55 * (HOR - y) / NEAR                 # how tall somebody is whose feet are at the height y
HERO = dict(assistant=(-3.3, -2.35, 1), guard=(3.5, -2.2, -1), joker=(.55, -1.75, 1), robe=(-2.35, -1.45, -1), granny=(3.0, -1.35, 1), sly=(5.35, -1.85, 1))


class Crowd(Painted):
    """Thousands of figures as one image. A second image knows which figure every pixel belongs to, so a beam lights whole people and not pieces of them.
    cx, cy, zo: the camera. dark: how much of the crowd is seen without a lamp. Beams 0, 1, 2: b0x, b0y (where the light falls, in the crowd's own units), b0r, b0a; s0x, s0y (the lamp, on the screen); b0w: red."""
    store = None
    def __init__(self, n=1, z=-8, **v):
        self.n = n; d = dict(a=1., cx=0., cy=0., zo=1., dark=1., cone=1.)
        for i in range(n): d |= {f"b{i}x": 0., f"b{i}y": -2., f"b{i}r": 1.2, f"b{i}a": 0., f"b{i}w": 0., f"s{i}x": 0., f"s{i}y": 3.}
        super().__init__(None, z=z, **(d | v))
    @classmethod
    def build(cls, px):
        """Paint everybody once, from the horizon to the front, and once more in flat colours that count them."""
        if cls.store and cls.store[0] == px: return cls.store
        r = np.random.default_rng(66); P = []; y = HOR - .20
        while y > TY0 + .1:
            s = size_at(y); step = .66 * s; n = int(2 * TX / step) + 2; off = r.uniform(0, 1)
            for k in range(n):
                x = -TX + (k + off) * step + r.normal(0, .07 * s); yy = y + r.normal(0, .05 * s)
                if any(abs(x - hx) < (.45 * size_at(hy) if yy > hy else .34 * size_at(hy) + .36 * s) and -1.05 * size_at(hy) < yy - hy < .12 * size_at(hy) for hx, hy, _ in HERO.values()): continue
                P.append((yy, x, s * r.uniform(.90, 1.10), KINDS[r.integers(16)], int(r.integers(12)), int(r.integers(5)), int(r.integers(-1, 2))))
            y -= .245 * s
        P += [(hy, hx, 1.12 * size_at(hy), k, 0, 0, m) for k, (hx, hy, m) in HERO.items()]; P.sort(key=lambda q: -q[0]); W, H = int(2 * TX * px), int((TY1 - TY0) * px); out = []
        for mode in (0, 1):
            sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.set_line_cap(cairo.LINE_CAP_ROUND)
            if mode: c.set_antialias(cairo.ANTIALIAS_NONE)
            c.translate(TX * px, TY1 * px); c.scale(px, -px)
            for i, (yy, x, s, kind, hue, skin, mood) in enumerate(P):
                j = i + 1; fig(c, kind, x, yy, s, hue, skin, mood, flat=np.array([(j >> 16) & 255, (j >> 8) & 255, j & 255]) / 255 if mode else None)
            sf.flush(); out.append(np.ndarray((H, W, 4), np.uint8, sf.get_data(), strides=(sf.get_stride(), 4, 1)).copy())
        who = (out[1][..., 2].astype(np.int32) << 16) | (out[1][..., 1].astype(np.int32) << 8) | out[1][..., 0]; who[who > len(P)] = 0
        at = np.array([[0, 0]] + [[p[1], p[0]] for p in P], np.float32); cls.store = (px, out[0][..., [2, 1, 0]].astype(np.float32), who, at, np.r_[0, r.uniform(0, 6.28, len(P))].astype(np.float32)); return cls.store
    def where(self, x, y): return (x - self["cx"]) * self["zo"], (y - self["cy"]) * self["zo"]
    def light(self, v):
        """How brightly every figure is lit, in red, green and blue."""
        _, _, _, at, ph = self.store; far = np.clip((HOR - at[:, 1]) / NEAR, 0, 1); L = v["dark"] * (.10 + .34 * far ** .8) * (1 + .13 * np.sin(.9 * self.time + ph)); L = np.repeat(L[:, None], 3, 1) * np.array([.84, .92, 1.16])
        for i in range(self.n):
            if v[f"b{i}a"] < .01: continue
            x, y, r = v[f"b{i}x"], v[f"b{i}y"], v[f"b{i}r"]; k = size_at(y); d = np.hypot((at[:, 0] - x) / (r * k), (at[:, 1] - y) / (.34 * r * k)); f = np.clip((1.22 - d) / .34, 0, 1); f = f * f * (3 - 2 * f) * v[f"b{i}a"]; L = L + f[:, None] * (np.array([1.0, .97, .88]) * (1 - v[f"b{i}w"]) + np.array([1.0, .45, .45]) * v[f"b{i}w"])
        L[0] = 0; return np.minimum(L, 1.06).astype(np.float32)
    def fresh(self, dt=0.):
        from PIL import Image
        self.time += dt; v = {k: t.get_value() for k, t in self.v.items()}; self.last = tuple(v.values()); W, H = self.W, self.H
        if v["a"] < .004: self.base = self.pixel_array = np.zeros((H, W, 4), np.uint8); return self
        px = int(round(H / 8 * 1.5)); _, col, who, _, _ = self.build(px); z = v["zo"]; L = self.light(v); hw, hh = 7.112 / z, 4 / z
        x0, x1, y0, y1 = [q * px for q in (v["cx"] - hw + TX, v["cx"] + hw + TX, TY1 - v["cy"] - hh, TY1 - v["cy"] + hh)]; h_, w_ = who.shape; a0, a1, c0, c1 = max(0, int(x0) - 1), min(w_, int(x1) + 2), max(0, int(y0) - 1), min(h_, int(y1) + 2)
        part = col[c0:c1, a0:a1]; out = np.empty(part.shape, np.uint8); ids = who[c0:c1, a0:a1]
        def row(i): out[i:i + 60] = np.minimum(part[i:i + 60] * L[ids[i:i + 60]], 255)
        list(TEAM.map(row, range(0, len(part), 60)))
        full = np.zeros((H, W, 3), np.uint8); X0, X1, Y0, Y1 = [int(round(q)) for q in ((a0 - x0) / (x1 - x0) * W, (a1 - x0) / (x1 - x0) * W, (c0 - y0) / (y1 - y0) * H, (c1 - y0) / (y1 - y0) * H)]; X0, X1, Y0, Y1 = max(X0, 0), min(X1, W), max(Y0, 0), min(Y1, H); fx, fy = (x1 - x0) / W, (y1 - y0) / H
        full[Y0:Y1, X0:X1] = np.asarray(Image.fromarray(out).resize((X1 - X0, Y1 - Y0), Image.Resampling.BILINEAR, box=(max(0, X0 * fx + x0 - a0), max(0, Y0 * fy + y0 - c0), min(a1 - a0, X1 * fx + x0 - a0), min(c1 - c0, Y1 * fy + y0 - c0))))
        b = np.empty((H, W, 4), np.uint8); night = (rgb(BG) * 255).astype(np.uint8); b[..., :3] = np.maximum(full, night)[..., ::-1]; b[..., 3] = 255; sf = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.set_line_cap(cairo.LINE_CAP_ROUND); c.translate(W / 2, H / 2); c.scale(self.px, -self.px)
        for i in range(self.n):
            if v[f"b{i}a"] * v["cone"] > .01: self.beam(c, i, v)
        sf.flush(); pic = b[..., [2, 1, 0, 3]].copy(); pic[..., 3] = int(255 * min(1, v["a"])); self.base = self.pixel_array = pic; return self if self.k > .999 else _show(self)
    def beam(self, c, i, v):
        x, y, r = v[f"b{i}x"], v[f"b{i}y"], v[f"b{i}r"]; k = size_at(y) * r * v["zo"]; gx, gy = self.where(x, y); sx, sy = v[f"s{i}x"], v[f"s{i}y"]; o = v[f"b{i}a"] * v["cone"]; hue = rgb(CREAM) * (1 - v[f"b{i}w"]) + rgb("#FF8A8A") * v[f"b{i}w"]; c.set_operator(cairo.OPERATOR_ADD)
        for q, w in enumerate(np.linspace(1.1, .55, 6)):
            g = cairo.LinearGradient(sx, sy, gx, gy); g.add_color_stop_rgba(0, *hue, .085 * o); g.add_color_stop_rgba(.55, *hue, .030 * o); g.add_color_stop_rgba(1, *hue, .012 * o); c.set_source(g); c.move_to(sx - .10, sy); c.line_to(sx + .10, sy); c.line_to(gx + k * w, gy); c.save(); c.translate(gx, gy); c.scale(1, .34); c.arc_negative(0, 0, k * w, 0, -np.pi); c.restore(); c.close_path(); c.fill()
        c.set_operator(cairo.OPERATOR_OVER); rr = np.random.default_rng(9 + i)
        for q in range(46):         # dust in the light
            f = (rr.uniform() + self.time * rr.uniform(.012, .04)) % 1; e = rr.uniform(-.85, .85); px_, py_ = sx + (gx - sx + e * k) * f, sy + (gy - sy) * f + .06 * np.sin(self.time * rr.uniform(.4, 1.2) + q); disc(c, px_, py_, .012 + .012 * rr.uniform(), hue, .55 * o * np.sin(np.pi * f))
        light(c, sx, sy, .10, CREAM, o)
    def aim(self, i, x, y, r=1.2, a=1., w=0.): return [self.to(f"b{i}{k}", q) for k, q in zip("xyraw", (x, y, r, a, w))]
    def view(self, x, y, z): return [self.to("cx", x), self.to("cy", y), self.to("zo", z)]


# ---------------------------------------------------------------- the list, the belt, the shop
def lamps(c, x0, x1, y, n, on=(), a=1., r=.17, t=0.):
    """A row of small lamps. on: how brightly each one shines."""
    if a < .01: return
    stroke(c, [(x0 - .35, y + .24), (x1 + .35, y + .24)], .07, "#59617A", a)
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1); o = float(on[k]) if len(on) > k else 0.; box(c, x, y + .20, .16, .16, .03, "#59617A", a)
        if o > .02: glow(c, x, y, r * 4.2, CREAM, .75 * o * a)
        disc(c, x, y, r, rgb("#343B50") * (1 - o) + rgb(CREAM) * o, a)
def draw(t, n, seed=5, rate=3.): """Lamps drawn at random, a new one `rate` times a second."""; k = int(t * rate); f = t * rate - k; o = np.zeros(n); o[np.random.default_rng(seed * 1000 + k).integers(n)] = min(1, 2.4 * (1 - f)); return o
def belt(c, y, go, a=1., x0=-7.3, x1=7.3):
    """A conveyor. go: how far it has run."""
    if a < .01: return
    box(c, (x0 + x1) / 2, y - .22, x1 - x0, .50, .22, "#232938", a, "#59617A", .035); g = .62; n = int((x1 - x0) / g) + 2; c.save(); c.rectangle(x0, y - .6, x1 - x0, .8); c.clip()
    for k in range(n): x = x0 + (k * g + go) % (n * g) - g; stroke(c, [(x, y + .02), (x - .12, y - .10)], .06, "#7C879F", a)
    for k in range(int((x1 - x0) / 1.24) + 1): x = x0 + .5 + 1.24 * k; disc(c, x, y - .24, .13, "#4B5368", a); th = -go / .13; stroke(c, [(x, y - .24), (x + .10 * np.cos(th), y - .24 + .10 * np.sin(th))], .035, SOFT, a)
    c.restore()
def card(c, x, y, w, h, rows=3, seed=1, a=1., new=0., tick_=0., head=True):
    """An answer riding on the belt: a dark tile for the question, bars for the answer. new: how far it has been rewritten."""
    if a < .01: return
    if head: box(c, x, y + h / 2 + .23, w, .40, .08, "#39435C", a); stroke(c, [(x - w * .40, y + h / 2 + .23), (x + w * .22, y + h / 2 + .23)], .10, SOFT, a)
    box(c, x + .05, y - .05, w, h, .05, "#000000", .35 * a); box(c, x, y, w, h, .05, PAPER, a); g = np.random.default_rng(seed).uniform(.55, 1, (2, rows)); pitch = h * .84 / rows
    for k in range(rows):
        Y = y + h * .42 - pitch * (k + .5); f = float(np.clip(new * rows - k, 0, 1)); L = w * .84; X = x - w * .42
        if f < 1: stroke(c, [(X + L * f, Y), (X + max(L * g[0, k], L * f + .02), Y)], pitch * .42, "#8D8675", a)
        if f > 0: stroke(c, [(X, Y), (X + L * g[1, k] * f, Y)], pitch * .42, "#3E7F5B", a)
GOODS = np.random.default_rng(12)
_goods = [(k, GOODS.integers(4), GOODS.integers(8), GOODS.uniform(.75, 1.1)) for k in range(90)]
def shop(c, x, y, s=1., a=1., t=0., lit=1.):
    """A grocery store at night, its pavement at y. About 10 s wide and 6.4 s high."""
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(s, s); TINT = ("#C98F78", "#9CC7A4", "#D8B58A", "#C9A3C8", "#8FB3A8", "#E3DCCB", "#B5BE8C", "#BF7F6A")
    glow(c, 0, 2.2, 7.2, CREAM, .16 * lit * a); box(c, 0, 3.05, 10.2, 6.1, .06, "#262C3B", a, "#3A4256", .05); box(c, -1.4, 2.35, 6.9, 3.4, .05, "#5A4C38", a); box(c, -1.4, 2.35, 6.7, 3.2, .04, rgb("#3A3327") * (1 - lit) + rgb("#E9CF9A") * .62 * lit, a)
    for r in range(3):
        y0 = .95 + r * 1.0; stroke(c, [(-4.65, y0 - .03), (1.85, y0 - .03)], .07, "#6B5535", a); q = 0; X = -4.5
        while X < 1.6:
            _, kd, col, h = _goods[(r * 23 + q) % 90]; w = (.34, .30, .42, .26)[kd]; H_ = (.62, .50, .40, .72)[kd] * h; k = rgb(TINT[col]) * (.45 + .5 * lit)
            if kd == 2: disc(c, X + w / 2, y0 + w / 2, w / 2, k, a)
            else: box(c, X + w / 2, y0 + H_ / 2, w, H_, .05, k, a); (box(c, X + w / 2, y0 + H_ * .45, w, H_ * .3, .01, rgb(PAPER) * .85, .8 * a) if kd != 3 else box(c, X + w / 2, y0 + H_ + .05, w * .5, .12, .02, k * .7, a))
            X += w + .09; q += 1
    box(c, 3.55, 1.75, 1.9, 3.5, .05, "#3A4256", a); box(c, 3.55, 2.05, 1.5, 2.5, .04, rgb("#E9CF9A") * (.25 + .30 * lit), a); disc(c, 2.85, 1.55, .07, SOFT, a)
    for k in range(13): X0 = -5.2 + .8 * k; c.move_to(X0, 5.2); c.line_to(X0 + .8, 5.2); c.line_to(X0 + .8 + (X0 + .4) * .05, 4.35); c.arc_negative(X0 + .4 + (X0 + .4) * .05, 4.35, .41, 0, -np.pi); c.close_path(); ink(c, "#3E7F5B" if k % 2 else "#E9E4D6", a); c.fill()
    box(c, 0, 5.62, 6.4, .80, .10, "#1B1F2B", a, "#59617A", .04); stroke(c, [(-6.6, 0), (6.6, 0)], .07, "#59617A", a); c.restore()
def food(c, x, y, s=1., a=1.):
    """A box of groceries."""
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(s, s); box(c, -.75, 1.25, .5, 1.5, .1, "#C98F78", a); box(c, -.1, 1.15, .46, 1.3, .06, "#9CC7A4", a); box(c, -.1, 1.88, .22, .2, .03, "#E3DCCB", a); disc(c, .5, 1.20, .36, "#D8B58A", a); disc(c, .95, 1.10, .28, "#BF7F6A", a); stroke(c, [(.95, 1.36), (1.02, 1.55)], .05, "#5F7F4E", a); box(c, 0, .50, 2.7, 1.0, .06, "#A9804F", a, "#7A5A35", .05); stroke(c, [(-.35, .55), (.35, .55)], .12, "#7A5A35", a); c.restore()
def votes(c, n, t, x, y, w, h, a=1., seed=3):
    """A heap of n votes, small balls of light."""
    r = np.random.default_rng(seed); u = np.sort(r.uniform(-1, 1, n) * r.uniform(.2, 1, n)); q = r.uniform(0, 1, n) ** .9; ph = r.uniform(0, 6.28, n)
    for i in range(n): X = x + u[i] * w / 2; Y = y + q[i] * h * (1 - abs(u[i]) ** 1.6); disc(c, X, Y, .045, CREAM, (.35 + .45 * abs(np.sin(.8 * t + ph[i]))) * a)
def rain(c, n, t, y1, a=1., seed=4, speed=2.6, x0=-7., x1=7.):
    r = np.random.default_rng(seed)
    for i in range(n): X = r.uniform(x0, x1); f = (r.uniform() + t * speed / 9 * r.uniform(.8, 1.2)) % 1; Y = 4.2 - f * (4.2 - y1); stroke(c, [(X, Y + .30), (X, Y)], .03, CREAM, .22 * a); disc(c, X, Y, .055, CREAM, .85 * a)
def pen_(c, x, y, s=1., a=1.):
    """A pen whose tip is at x, y."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(-.6); c.scale(s, s); ink(c, "#E8DCC0", a); c.move_to(0, 0); c.line_to(-.13, .38); c.line_to(.13, .38); c.close_path(); c.fill(); box(c, 0, 1.45, .28, 2.15, .10, "#3E4A66", a, "#7C879F", .03); box(c, 0, .52, .29, .16, .03, "#D9C26A", a); disc(c, 0, .05, .035, "#22242C", a); c.restore()


class Story(VoiceScene):
    """self.w("a1", 3.4) waits until 3.4 seconds into that line."""
    def w(self, line, s=0.): self.until(self.T[line] + s)
    def rest(self, line, s=0., least=.3): return max(least, self.T[line] + s - self.renderer.time)
    def turn(self, old, *new, run_time=.45, **k):
        """The old picture goes before the new one comes, so that no two cards shine through each other."""
        self.play(*old, run_time=.2); self.play(*new, run_time=max(.25, run_time - .2), **k)
    def swap(self, old, new, t=.4): self.turn([FadeOut(m) for m in old], *[FadeIn(m) for m in new], run_time=t); [self.remove(m) for m in old if isinstance(m, Painted)]
def strip(lines, x=0., y=2.7, size=40, w=None, gap=None, h=None):
    """The list, or the part of it that matters now: lit paper with big words."""
    g = gap or size * .0165; t = typed(lines, 0, 0, size, g, PENCIL, "BOLD"); wide = max(q.width for q in t)
    if w and wide > w - .7: return strip(lines, x, y, size * (w - .75) / wide, w, gap, h)
    [q.set_x(0) for q in t]; H_ = h or g * len(lines) + .42; W_ = w or t.width + .9; t.shift(UP * (y + (len(lines) - 1) * g / 2 - .0048 * size)); t.shift(RIGHT * x); m = VGroup(sheet(W_, H_).move_to([x, y, 0]), t).set_z_index(10); m.lines = t; return m
def paperq(lines, x, y, size=44, w=12.4, h=4.2, gap=None, top=.75, z=4, weight="BOLD"):
    """A large lit answer, words from its top left."""
    s = sheet(w, h).move_to([x, y, 0]); t = typed(lines, x - w / 2 + .5, y + h / 2 - top, size, gap or size * .0175, PENCIL, weight); wide = max(q.width for q in t)
    if wide > w - .9: return paperq(lines, x, y, size * (w - .95) / wide, w, h, gap, top, z, weight)
    m = VGroup(s, t).set_z_index(z); m.lines = t; return m
def write(t, run): return LaggedStart(*[FadeIn(ch) for l in t for ch in l], lag_ratio=.25, run_time=run)
