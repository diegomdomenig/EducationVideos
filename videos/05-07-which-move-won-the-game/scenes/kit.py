"""Pieces shared by the scenes of 5.7. The tree comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py).

    Flight        the hero: a game as three columns of coins, one for every position, as high as its value. Credit is the step between two columns
    Coins         27 coins that travel from one arrangement to another
    Climb, Fork   the winning path and the last fork, close up
    knob          the dial between "trust the critic" and "wait and see"
    tower         a language model or a critic, as in 5.2 and 5.4
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, GAMES, COHERE = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "critic.json", "cohere.json"))
COIN, RIM, OLD = "#FFDF6B", "#B8932A", "#7A6A35"          # a coin, its edge, and coins that were there before
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t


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
class Dialled(VGroup):
    """Manim keeps drawing the pieces it knew when an animation began, so a text that is replaced has to be made invisible.
    Shows make(fn()) with its baseline at (x(), y()). fn picks one of `pool`, a list of (key, text, colour)."""
    def __init__(self, fn, x, y, pool, size=44, weight="BOLD"):
        super().__init__(); self.fn, self.at = fn, (x, y); self.pool = {k: label(s, 0, 0, size, col, weight) for k, s, col in pool}; self.op = 1.; self.key = self.pos = None; self.add_updater(lambda m: m.step()); self.step()
    def step(self):
        k = self.fn(); pos = (self.at[0](), self.at[1]())
        if self.key is not None and self.submobjects: self.op = self.submobjects[0].get_fill_opacity()
        if k != self.key: [m.set_opacity(0) for m in self.submobjects]; self.submobjects = [self.pool[k].copy().shift([*pos, 0]).set_opacity(self.op)] if k in self.pool else []; self.key = k
        elif pos != self.pos and self.submobjects: self.submobjects[0].shift([pos[0] - self.pos[0], pos[1] - self.pos[1], 0])
        self.pos = pos; return self


half = lambda v: f"{int(abs(v)) or ''}½" if abs(v) % 1 else f"{int(abs(v))}"
POOL = [(float(v), half(v), INK) for v in range(28)]
CPOOL = [(k / 2, ("+" if k > 0 else "−" if k < 0 else "") + half(k / 2), COIN if k > 0 else WRONG if k < 0 else SOFT) for k in range(-18, 55)]


# ---------------------------------------------------------------- painted pieces
def dashed(c, p, q, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, [p, q], w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def coin(c, x, y, r, a=1., color=COIN):
    disc(c, x, y, r, RIM, a); disc(c, x, y, r * .90, color, a); ink(c, RIM, .75 * a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y, r * .66, 0, 7); c.stroke()
def slabs(c, x, y, w, u, lo, hi, color, a=1.):
    """Coins seen from the side, stacked from height lo to height hi (in coins)."""
    k = int(np.floor(lo + 1e-6))
    while k < hi - 1e-6:
        b, t = max(lo, k), min(hi, k + 1); h = (t - b) * u - .035
        if h > .012: ink(c, color, a); rounded(c, x, y + (b + t) / 2 * u, w, h, min(h / 2, .05)); c.fill(); ink(c, "#FFFFFF", .16 * a); c.rectangle(x - w * .47, y + t * u - .035 - .25 * h, w * .94, .2 * h); c.fill()
        k += 1
def hatch(c, x, y0, y1, w, a=1.):
    """What was lost: red hatching from y0 up to y1."""
    if y1 - y0 < .02 or a < .01: return
    c.save(); c.rectangle(x - w / 2, y0, w, y1 - y0); c.clip(); ink(c, WRONG, .16 * a); c.paint_with_alpha(.16 * a); q = x - w / 2 - (y1 - y0)
    while q < x + w / 2: stroke(c, [(q, y0), (q + y1 - y0, y1)], .045, WRONG, .85 * a); q += .20
    c.restore(); ink(c, WRONG, a); c.set_line_width(.05); c.rectangle(x - w / 2, y0, w, y1 - y0); c.stroke()


class Flight(Painted):
    """A game as three columns of coins. Numbers:  v0 v1 v2 the values   show 0 to 3: columns seen   cr the credits light up   copy the later credit counted for the first move as well
    x w g  middle, width of a column, gap.   Everything written on it (`self.text`) follows by itself."""
    FLOOR, U = -2.12, .184
    def __init__(self, vals=(1, 9, 27), names=("start", "5 × 3", "15 + 7"), x=0., w=3.3, g=.45, extra=None, size=1., **v):
        self.extra = extra; super().__init__(Flight.paint, live=extra is not None, **(dict(a=1., v0=vals[0], v1=vals[1], v2=vals[2], show=3., cr=1., copy=0., x=x, w=w, g=g, c1=1., c2=1.) | v)); s = size
        X = lambda i: (lambda: self.col(i)); near = lambda q: float(np.floor(q + .5)); h2 = lambda q: float(np.floor(2 * q + .5) / 2)
        self.names = VGroup(*[label(n, 0, -2.80, (50 if w > 2.5 else 46) * s, "#D3D8E4") for n in names])
        def under(m, i):          # touches the opacity only when the column itself comes or goes, or fades would be undone
            m.set_x(self.col(i)); s = self.seen(i)
            if s != getattr(m, "was", 1.): m.set_opacity(s); m.was = s
        for i, m in enumerate(self.names): m.add_updater(lambda m, i=i: under(m, i)); m.update()
        self.vals = VGroup(*[Dialled(lambda i=i: near(self[f"v{i}"]) if self.seen(i) > .5 else None, X(i), lambda: -3.60, POOL, 60 * s) for i in range(3)])
        first = lambda: self["v1"] + self["copy"] * (self["v2"] - self["v1"]) - self["v0"]
        top = lambda i: (lambda: self.FLOOR + self.U * max(self[f"v{i}"], self[f"v{i - 1}"], self["v1"] + self["copy"] * (self["v2"] - self["v1"]) if i == 1 else 0) + .20)
        self.creds = VGroup(Dialled(lambda: h2(first()) if self["cr"] * self["c1"] > .5 and self["show"] >= 2 else None, X(1), top(1), CPOOL, 68 * s), Dialled(lambda: h2(self["v2"] - self["v1"]) if self["cr"] * self["c2"] > .5 and self["show"] >= 3 else None, X(2), top(2), CPOOL, 68 * s))
        self.text = VGroup(self.names, self.vals, self.creds).set_z_index(6)
    def col(self, i): return self["x"] + (i - 1) * (self["w"] + self["g"])
    def seen(self, i): return float(np.clip(self["show"] - i, 0, 1))
    def y(self, v): return self.FLOOR + self.U * v
    def paint(self, c, v):
        a, F, U, w = v["a"], self.FLOOR, self.U, v["w"]; V = [v["v0"], v["v1"], v["v2"]]; X = [v["x"] + (i - 1) * (w + v["g"]) for i in range(3)]
        if a < .01: return
        stroke(c, [(X[0] - w / 2, F - .04), (X[2] + w / 2, F - .04)], .05, EDGE, a)
        for i in range(3):
            s = float(np.clip(v["show"] - i, 0, 1))
            if s < .01: continue
            h = V[i] * s; before = V[i - 1] if i else 0; k = v["cr"] * (v[f"c{i}"] if i else 1); old = rgb(COIN) + (rgb(OLD) - rgb(COIN)) * k
            if i and k > .01: glow(c, X[i], F + U * (before + h) / 2, 1.2 + U * abs(h - before) * .6, COIN if h >= before else WRONG, .16 * k * a)
            slabs(c, X[i], F, w, U, 0, min(before, h) if i else h, old if i else rgb(OLD) * k + rgb(COIN) * (1 - k), a)
            if i and h > before: slabs(c, X[i], F, w, U, before, h, COIN, a)
            if i and before > V[i]: hatch(c, X[i], F + U * V[i], F + U * before, w - .05, k * s * a)
            if i: dashed(c, (X[i - 1] + w / 2, F + U * V[i - 1]), (X[i] + w / 2, F + U * V[i - 1]), .035, INK, .75 * s * a, (.10, .11))
        if (q := v["copy"]) > .005:          # a ghost of the second step, laid on the first
            lo, hi = V[1], V[1] + q * (V[2] - V[1]); y0, y1 = F + U * min(lo, hi), F + U * max(lo, hi); ink(c, COIN, .30 * a); c.rectangle(X[1] - w / 2, y0, w, y1 - y0); c.fill(); c.set_dash([.14, .10]); ink(c, COIN, a); c.set_line_width(.05); c.rectangle(X[1] - w / 2, y0, w, y1 - y0); c.stroke(); c.set_dash([])
        if self.extra: self.extra(self, c, v)


class Coins(Painted):
    """27 coins. `forms` is a list of (27 places, radius); the dial `at` runs from one to the next, coin by coin."""
    def __init__(self, forms, z=4, **v): self.forms = [(np.array(p, float), r) for p, r in forms]; super().__init__(Coins.paint, live=False, z=z, **(dict(a=1., at=0.) | v))
    def paint(self, c, v):
        i = int(np.clip(np.floor(v["at"]), 0, len(self.forms) - 1)); j = min(i + 1, len(self.forms) - 1); f = v["at"] - i
        for k in range(27):
            q = float(ease(0, 1, np.clip(f * 1.6 - .6 * k / 27, 0, 1))); (p0, r0), (p1, r1) = self.forms[i], self.forms[j]; x, y = mix(p0[k], p1[k], q); y += .5 * np.sin(np.pi * q); coin(c, x, y, r0 + (r1 - r0) * q, v["a"])
def grid(x, y, across, step, n=27): return [(x + (k % across - (across - 1) / 2) * step, y - (k // across - (np.ceil(n / across) - 1) / 2) * step) for k in range(n)]


# ---------------------------------------------------------------- close-ups
def curve(p, q, u=1., n=36): s = np.linspace(0, u, n); k = s * s * (3 - 2 * s); return [(p[0] + (q[0] - p[0]) * z, p[1] + (q[1] - p[1]) * b) for z, b in zip(s, k)]
def branch(c, pts, w, color, a=1., shine=0.):
    if shine > .01: stroke(c, pts, w * 2.6, color, .16 * shine * a); stroke(c, pts, w * 1.7, color, .22 * shine * a)
    stroke(c, pts, w, color, a)
PA, PB, PC = (-4.65, -2.3), (-.35, -.15), (4.9, 2.35)
class Climb(Painted):
    """The winning path, large. u: how far the ball is (0 to 2). l1, l2: light on each of the two moves. fall: the light that comes down from the 22."""
    def __init__(self, **v): super().__init__(Climb.paint, **(dict(a=1., u=0., gold=0., l1=0., l2=0., fall=0., side=1.) | v))
    def paint(self, c, v):
        a, u = v["a"], v["u"]
        for k in range(8): branch(c, curve(PA, (PB[0] + .4 - .10 * k, PB[1] + (3.3 - .75 * k if k < 4 else 1.7 - .75 * k)), .93), .16, "#5B6684", .9 * a * v["side"])
        for y in (.75, -1.1): branch(c, curve(PB, (PC[0] - .3, y)), .16, "#5B6684", .9 * a * v["side"])
        for i, (p, q) in enumerate(((PA, PB), (PB, PC))):
            branch(c, curve(p, q), .44, "#E4E8F2", a, .5); f = float(np.clip(u - i, 0, 1)); col = COIN
            if f > .01: branch(c, curve(p, q, f), .46, col, a, .5 + 1.6 * v[f"l{i + 1}"])
        if 0 <= u < 1.999 and v["gold"] < .5: p, q = ((PA, PB), (PB, PC))[int(u)]; x, y = curve(p, q, max(u % 1, .02))[-1]; light(c, x, y, .32, "#FFFBEA", a)
        if v["gold"] > .01: glow(c, *PC, 2.6, COIN, .75 * v["gold"] * a)
        if 0 < v["fall"] < 1:
            for i, (p, q) in enumerate(((PA, PB), (PB, PC))): x, y = mix(PC, mix(p, q, .5), ease(0, 1, v["fall"])); light(c, x, y, .22, "#FFFBEA", a)


NODE0, TIPS, FORKS = (0, -2.3), ((-4.7, .75), (0, .75), (4.7, .75)), (6, 7, 8)
class Fork(Painted):
    """After 5 × 3: a 15, a 7 and three ways on. shoot(when, seconds, which) sends a ball."""
    def __init__(self, **v): self.shots = []; super().__init__(Fork.paint, **(dict(a=1., grow=1., win=1.) | v))
    def shoot(self, when, seconds, which): self.shots.append((when, seconds, which)); return self
    def paint(self, c, v):
        a = v["a"]
        for k, q in enumerate(TIPS): branch(c, curve(NODE0, q, max(.02, v["grow"])), .30, COIN if k == 0 and v["win"] > .5 else "#C9CFDD", a, .5 if k == 0 and v["win"] > .5 else 0)
        for t0, d, k in self.shots:
            if 0 <= (q := self.time - t0) < d: x, y = curve(NODE0, TIPS[k], max(q / d, .02))[-1]; light(c, x, y, .22, COIN, a)
            elif d <= q < d + 1.1: f = 1 - (q - d) / 1.1; x, y = TIPS[k]; (glow(c, x, y, 2.2, COIN, .9 * f * a) if k == 0 else cross(c, x + 1.35, y + 1.45, .30, f ** .5 * a, .12))
def fork_tiles(names=True): return VGroup(big(22, TIPS[0][0], 1.05, 1.7, COIN), big(8, 0, 1.05, 1.7), big(105, TIPS[2][0], 1.05, 1.7), VGroup(big(15, -.80, -2.85, 1.4), big(7, .80, -2.85, 1.4)), *([label(s, x, y, 92, "#D3D8E4", "BOLD") for s, x, y in zip("+−×", (-3.95, .85, 3.95), (-1.35, -.95, -1.35))] if names else [])).set_z_index(6)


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


VALUES = ["0", "0", "9", "0", "0", "0", "0", "0", "0"]
def value_plates(t, vals=VALUES, size=46):
    """The tree's plates with values instead of moves: gold if it's worth something, dark if it isn't."""
    out = VGroup()
    for i, s in enumerate(vals): on = s != "0"; k = label(s, 0, 0, size + 18 * on, PENCIL if on else DIM, "BOLD"); b = RoundedRectangle(width=max(.85, k.width + .4), height=.72 + .2 * on, corner_radius=.14, stroke_color=COIN if on else EDGE, stroke_width=3, fill_color=COIN if on else NODE, fill_opacity=1); out.add(t.follow(VGroup(b, k.move_to(b)).shift(UP * Y1), lambda L, i=i: L["node"][i]))
    return out.set_z_index(6)
