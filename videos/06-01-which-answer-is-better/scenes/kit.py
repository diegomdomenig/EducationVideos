"""Pieces shared by the scenes of 6.1.

    Wire          the hero: a glowing wire that sags under glass beads, strings to their flags, a bracket for the gap and a bar for the chance. It has its own camera
    flag          an answer on a small plate that follows its bead
    Crowd, person the voters, one figure each. A voter's vote is a ball of light
    pot           the egg in its glass pot
    tower         any language model, as in 5.2, here with blue rivers inside
    wall          a hundred cards, as in 5.2
"""
import json, pathlib, sys
R_ = pathlib.Path(__file__).resolve().parents[3]; sys.path[:0] = [p for p in [str(R_ / "videos/05-04-sample-check-keep/scenes"), str(R_ / "tools")] if p not in sys.path]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from countdown_tree import *
DATA = pathlib.Path(__file__).resolve().parent.parent / "data"; HEARD, BEADS = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "beads.json"))
BLUE = "#3B82F6"; GREY = "#6B7488"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); chance = lambda g: 1 / (1 + 2. ** -g); sm = lambda t: (lambda x: x * x * (3 - 2 * x))(float(np.clip(t, 0, 1)))
LONG, SHORT, DONE, COLD = ("Seven for soft,", "ten for hard."), ("Seven", "minutes."), ("Until", "it's done."), ("Seven minutes,", "then cold water.")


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
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(FadeIn(veil(1., 60)), run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 20, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.38, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.72, -3.74)
def source(s): return small(s, 6.72, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def veil(o=.93, z=8): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)
def title(*lines, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)
def card(lines, x, y, w=5.9, h=2.5, size=52):
    """An answer on a lit page."""
    n = len(lines); g = .0155 * size; t = typed(lines, 0, 0, size, g, PENCIL, "BOLD")
    for q in t: q.set_x(x)
    t.shift(UP * (y - .0052 * size + (n - 1) * g / 2)); return VGroup(sheet(w, h).move_to([x, y, 0]), t).set_z_index(10)
def frame(m, pad=.14, color=GOLD, w=9): return RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=.16, stroke_color=color, stroke_width=w).move_to(m).set_z_index(14)


def box(c, x, y, w, h, r, color, a=1., line=0.):
    c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path(); ink(c, color, a)
    if line: c.set_line_width(line); c.stroke()
    else: c.fill()


def calculator(c, x, y, h, lamp, a=1., wrong=0.):
    """The checker of 5.4."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a); box(c, x, y, w, h, .09 * h, SOFT, a, .018 * h); box(c, x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a)
    for i in range(4):
        for j in range(4): box(c, x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a)
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    if lamp > .01: glow(c, lx, ly, .42 * h, GOLD, .95 * lamp * a); disc(c, lx, ly, .105 * h, GOLD, lamp * a)
    if wrong > .01: cross(c, lx, ly, .085 * h, wrong * a, .028 * h)


_b = np.random.default_rng(4).uniform(0, 1, (46, 3))
def pot(c, x, y, s, t, a=1., egg=1.):
    """A glass pot of boiling water, s units wide, with an egg. egg 0: above the water, 1: at the bottom."""
    if a < .01: return
    w, h = s, s * .62; glow(c, x, y - h * .5, s * .95, "#FF9F43", .30 * a); glow(c, x, y, s * 1.0, INK, .12 * a)
    for k in range(9):          # flames
        fx = x + (k - 4) * w * .095; fh = h * (.15 + .05 * np.sin(9 * t + 2.1 * k)); c.move_to(fx - w * .035, y - h * .62); c.curve_to(fx - w * .04, y - h * .62 + fh * .6, fx, y - h * .62 + fh * .7, fx + w * .01 * np.sin(7 * t + k), y - h * .62 + fh * 1.35); c.curve_to(fx, y - h * .62 + fh * .7, fx + w * .04, y - h * .62 + fh * .6, fx + w * .035, y - h * .62); ink(c, "#FFB45C", .85 * a); c.fill()
    top = y + h * .22; xs = np.linspace(x - w * .47, x + w * .47, 40); wave = top + .02 * s * np.sin(7 * (xs - x) + 6 * t) * np.cos(3 * t); c.move_to(xs[0], y - h * .44); [c.line_to(q, r) for q, r in zip(xs, wave)]; c.line_to(xs[-1], y - h * .44); c.close_path(); ink(c, "#AEB9CF", .24 * a); c.fill(); stroke(c, list(zip(xs, wave)), .012 * s, INK, .75 * a)
    ey = y - h * .22 + (1 - egg) * h * 1.15 + .012 * s * np.sin(5 * t) * egg; ex = x + .015 * s * np.sin(3.3 * t) * egg; ang = .25 + .06 * np.sin(2.7 * t); c.save(); c.translate(ex, ey); c.rotate(ang); er = s * .125; c.move_to(0, er * 1.36); c.curve_to(er * .75, er * 1.36, er * 1.05, er * .2, er, -er * .15); c.curve_to(er * .95, -er * .95, er * .45, -er * 1.1, 0, -er * 1.1); c.curve_to(-er * .45, -er * 1.1, -er * .95, -er * .95, -er, -er * .15); c.curve_to(-er * 1.05, er * .2, -er * .75, er * 1.36, 0, er * 1.36)
    g = cairo.RadialGradient(-er * .35, er * .4, 0, 0, 0, er * 1.7); g.add_color_stop_rgba(0, 1, .98, .93, a); g.add_color_stop_rgba(1, .80, .70, .60, a); c.set_source(g); c.fill(); c.restore()
    for u, v, q in _b:
        f = (t * (.35 + .5 * q) + v) % 1; bx = x + (u - .5) * w * .88 + .01 * s * np.sin(9 * t + 20 * v); by = y - h * .42 + f * h * .63; r = s * (.008 + .016 * q) * (.5 + .5 * f); ink(c, INK, .8 * a * min(1, 6 * (1 - f))); c.set_line_width(.007 * s); c.arc(bx, by, r, 0, 7); c.stroke()
    for k in range(4):
        f = (t * .22 + k / 4) % 1; pts = [(x + (k - 1.5) * w * .2 + .035 * s * np.sin(5 * q + 2 * t + k), top + h * (.12 + .75 * f) + q * h * .4) for q in np.linspace(0, 1, 14)]; stroke(c, pts, .035 * s, INK, .16 * np.sin(np.pi * f) * a)
    c.move_to(x - w * .5, y + h * .5); c.line_to(x - w * .5, y - h * .34); c.curve_to(x - w * .5, y - h * .48, x - w * .47, y - h * .48, x - w * .42, y - h * .48); c.line_to(x + w * .42, y - h * .48); c.curve_to(x + w * .47, y - h * .48, x + w * .5, y - h * .48, x + w * .5, y - h * .34); c.line_to(x + w * .5, y + h * .5); ink(c, INK, .95 * a); c.set_line_width(.022 * s); c.stroke()
    for q in (-1, 1): stroke(c, [(x + q * w * .5, y + h * .33), (x + q * w * .62, y + h * .33), (x + q * w * .62, y + h * .12), (x + q * w * .5, y + h * .12)], .022 * s, INK, .95 * a)


def person(c, x, y, h, color=INK, a=1., hat=0., light=0.):
    """One voter: y is the foot, h the height."""
    if a < .01: return
    if light > .01: glow(c, x, y + h * .5, h * .95, GOLD, .6 * light * a)
    r = h * .21; ink(c, color, a); c.arc(x, y + h * .74, r, 0, 7); c.fill(); c.move_to(x - h * .33, y); c.curve_to(x - h * .33, y + h * .52, x + h * .33, y + h * .52, x + h * .33, y); c.close_path(); c.fill()
    if hat > .01:
        ink(c, "#FFFFFF", hat * a); b = y + h * .90; c.rectangle(x - r * .85, b, r * 1.7, h * .16); c.fill(); [(c.arc(x + d * r * .75, b + h * .22, r * .62, 0, 7), c.fill()) for d in (-1, 0, 1)]; stroke(c, [(x - r * .85, b + .02 * h), (x + r * .85, b + .02 * h)], .03 * h, GREY, hat * a)


_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]; _shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, t, a=1., floors=4, fh=.30, hot=-1.):
    """A language model: floors of numbers with blue rivers rising through them. hot: a front of light that has come down so many floors."""
    if a < .01: return
    f_ = w * fh; H = f_ * floors * 1.12; glow(c, x, y, max(H, w) * .85, BLUE, .22 * a)
    for f in range(floors):
        y0 = y - H / 2 + f * f_ * 1.12; box(c, x, y0 + f_ / 2, w, f_, min(.05 * w, .3 * f_), "#1C2130", a); box(c, x, y0 + f_ / 2, w, f_, min(.05 * w, .3 * f_), SOFT, a, .012 * w + .01); nx, ny = 20, 5; gx, gy = w * .92 / nx, f_ * .74 / ny; d = floors - 1 - f; heat = np.exp(-((hot - d) / .7) ** 2) if hot > -.9 else 0
        q = np.clip(_shape[f % 6] + .10 * np.sin(2.2 * t + 9 * _cell[f % 6]), 0, 1)
        for i in range(ny):
            for j in range(nx): v = float(q[i, j] ** 1.6); k = rgb(INK) * (1 - heat) + rgb(GOLD) * heat; c.set_source_rgba(*k, min(1, v * (1 + heat) + .25 * heat) * a); c.rectangle(x - w * .46 + j * gx, y0 + f_ * .13 + i * gy, gx * .8, gy * .76); c.fill()
    for k in range(5):
        rx = x + (k - 2) * w * .19; pts = [(rx + .012 * w * np.sin(6 * s + 3 * t + k), y - H / 2 - .06 * w + s * (H + .12 * w)) for s in np.linspace(0, 1, 24)]; stroke(c, pts, .040 * w, BLUE, .38 * a); stroke(c, pts, .016 * w, "#7FB0FF", .95 * a)
        for q in range(3): f = (t * .5 + q / 3 + .17 * k) % 1; disc(c, rx, y - H / 2 + f * H, .016 * w, "#DCEAFF", a)


ORDER = np.random.default_rng(8).permutation(100)
def wall(c, x, y, w, h, n, a=1., color=INK, miss=0., own=0., edge=WRONG):
    """A hundred cards, n of them lit. miss: the others get a red edge. own: that share of the misses stays red, the rest turns grey."""
    if a < .01: return
    cw, ch = w / 10, h / 10
    for k in range(100):
        q = int(ORDER[k]); lit = float(np.clip(n - k, 0, 1)); cx, cy = x - w / 2 + cw * (q % 10 + .5), y + h / 2 - ch * (q // 10 + .5)
        rect(c, cx - cw * .43, cy - ch * .41, cw * .86, ch * .82, rgb("#222838") * (1 - lit) + rgb(color) * lit, a)
        if lit < .01 and miss > .01: box(c, cx, cy, cw * .80, ch * .76, .05 * cw, rgb(edge) * (1 - own * (k % 3 > 0)) + rgb(SOFT) * own * (k % 3 > 0), miss * a, .05)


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
    def marks(self, ns, dy=-1.15, size=54, fmt=str, zero=0., color=SOFT, step=1.):
        """Numbers under the wire at the points ns. Their zero is a dial of its own (mo), so that the wire can slide past them."""
        self.v["mo"] = ValueTracker(zero); self.v["ma"] = ValueTracker(1.); out = VGroup()
        for n in ns:
            t = label(fmt(n), 0, 0, size, color, "BOLD"); m = VGroup(Line([0, .24, 0], [0, -.24, 0], color=color, stroke_width=8), t.shift(UP * (dy - .0052 * size)))
            def go(q, n=n): x = (self["mo"] + self["u"] * n * step - self["cx"]) * self["Z"]; q.shift(A(x, self["y"]) - q[0].get_center()).set_opacity(float(np.clip((6.9 - abs(x)) / .5, 0, 1)) * self["a"] * self["ma"])
            m.add_updater(go); out.add(m)
        return out.set_z_index(-4.5)


def chunk(c, x0, x1, y, h, col, a=1., edge=False):
    """A thick arrow from x0 to x1."""
    w = x1 - x0; s = np.sign(w) or 1.; hd = min(abs(w), .62 * h)
    if abs(w) < .02 or a < .01: return
    xb = x1 - s * hd; c.move_to(x0, y - .24 * h); [c.line_to(*q) for q in ((xb, y - .24 * h), (xb, y - .5 * h), (x1, y), (xb, y + .5 * h), (xb, y + .24 * h), (x0, y + .24 * h))]; c.close_path(); ink(c, col, a); c.fill()


def nobody(m, c, v):
    """Fifteen empty places where voters would stand."""
    for k in range(15):
        x, y, h, a = -6.3 + .9 * k, -3.4, 1.3, .75 * v["a"]; c.set_dash([.09, .12]); ink(c, SOFT, a); c.set_line_width(.055); c.new_sub_path(); c.arc(x, y + h * .74, h * .2, 0, 7); c.stroke(); c.move_to(x - h * .32, y); c.curve_to(x - h * .32, y + h * .5, x + h * .32, y + h * .5, x + h * .32, y); c.close_path(); c.stroke(); c.set_dash([])


class Crowd(Painted):
    """The fifteen. go: how many have walked to their side; the ones in `left` go left, and stand exactly under the left part of a bar 13.2 wide. l0, l1: one side is lit, dim: all step back,
    sh: shifted sideways, hat: cooks. cast(W, k, i) lets person k throw a vote at bead i of the wire W."""
    def __init__(self, left=(3, 7, 12), z=-6, **v): self.left, self.lit = tuple(left), []; super().__init__(Crowd.paint, z=z, **(dict(a=1., come=1.05, go=0., y=-3.45, h=1.35, hat=0., sh=0., l0=0., l1=0., dim=0.) | v))
    def spot(self, k):
        f = sm(self["go"] - k); lf = k in self.left; n = sum((j in self.left) == lf for j in range(k)) + (0 if lf else len(self.left)); x0, x1 = -6.3 + .9 * k, -6.6 + .88 * (n + .5)
        return x0 + (x1 - x0) * f + self["sh"], self["y"] + .35 * np.sin(np.pi * f) + .03 * np.sin(3 * self.time + k), f, lf
    def cast(self, W, k, i, wait=0., d=.6, **a): x, y, _, _ = self.spot(k); self.lit.append((self.time + wait, k)); W.vote((x, y + .8 * self["h"]), i, W.time + wait, d, **a)
    def paint(self, c, v):
        for k in range(15):
            x, y, f, lf = self.spot(k); s = float(np.clip(v["come"] * 15 - k, 0, 1)); hot = max([1 - (self.time - t0) / 1.1 for t0, j in self.lit if j == k and 0 <= self.time - t0 < 1.1] + [np.sin(np.pi * f), v["l0"] * lf, v["l1"] * (not lf)]); col = rgb(INK) * (1 - f * lf) + rgb("#8E9AB4") * f * lf; q = (1 - .72 * v["dim"] * (1 - hot)); col = (rgb(BG) * (1 - q) + col * q) * (1 - .8 * hot) + rgb(GOLD) * .8 * hot
            person(c, x, y, v["h"], col, v["a"] * s, hat=float(np.clip(v["hat"] * 15 - k, 0, 1)), light=hot)


def bartext(s, side, W, size=60):
    """What the bar's two parts say: 'l' or 'r'."""
    p = chance(W.gap()); w = W.barw; x = -w / 2 + w * (1 - p) / 2 if side == "l" else w / 2 - w * p / 2; return label(s, x, W["by"] - .0045 * size, size, INK if side == "l" else PENCIL, "BOLD").set_z_index(8)
