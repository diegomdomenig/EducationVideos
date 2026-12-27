"""Pieces shared by the scenes of 5.6. The tree comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py); the triangle has the layout of 5.5.

    Triangle   three answers at the corners, the model as a point, arrows, and a walk
    burst      200 averages of a hundred throws each: the picture to remember
    Plate3     the triangle as a plate on a fingertip, in perspective
    mini       a small tree at any place and size; ten of them make the forest
    level      three columns of scores and the water line, their average
All text is a fixed label that fades in and out: numbers that run fast come out wrong on the machines that draw for us.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RUN = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "baseline.json"))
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
    t = label(s, 0, y - .0034 * size, size, color); half = (t.width + .5) / 2; x = float(np.clip(x, half - 6.85, 6.85 - half)); t.set_x(x); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def veil(o=.93, z=8): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


def Indicate(m, color=None, scale_factor=1.15):
    """A short swell. Manim's own Indicate also paints the whole tile in the colour, number and all."""
    return m.animate(rate_func=there_and_back).scale(scale_factor)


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


def dial(c, x, y, r, turn, a=1., mark=0.):
    """A weight: a knob whose needle stands at `turn` (0 is straight up, 1 is far to the right). `mark` draws where the needle was."""
    if a < .01: return
    glow(c, x, y, r * 1.9, INK, .10 * a); disc(c, x, y, r, "#262C3B", a); ink(c, SOFT, a); c.set_line_width(.05 * r + .02); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
    for k in range(9): z = np.pi / 2 - (k - 4) * .56; stroke(c, [(x + 1.14 * r * np.cos(z), y + 1.14 * r * np.sin(z)), (x + 1.27 * r * np.cos(z), y + 1.27 * r * np.sin(z))], .03, SOFT, .7 * a)
    z0, z = np.pi / 2 - mark * 2.24, np.pi / 2 - turn * 2.24
    if abs(z - z0) > .01: ink(c, GOLD, .55 * a); c.move_to(x, y); (c.arc_negative if z < z0 else c.arc)(x, y, .84 * r, z0, z); c.close_path(); c.fill()
    stroke(c, [(x, y), (x + .86 * r * np.cos(z), y + .86 * r * np.sin(z))], .15 * r, INK, a); disc(c, x, y, .13 * r, INK, a)


# ---------------------------------------------------------------- the triangle
P0 = np.array([.2, .5, .3]); SCORE = np.array([1, .5, 0]); ANSWERS = ("22", "8", "105"); EYE = np.eye(3); TRUE = (P0 * SCORE) @ (EYE - P0)
CORNERS = np.array([[-2.75, 3.0], [-6.25, -3.06], [.75, -3.06]]); NAMES = np.array([[-1.75, 2.62], [-5.95, -1.98], [1.32, -1.98]]); spot = lambda p: np.asarray(p) @ CORNERS
def walk(path, k): i = int(np.clip(k, 0, len(path) - 1)); f = np.clip(k - i, 0, 1); return mixed(path[i], path[min(i + 1, len(path) - 1)], f)
def net(c, C, a, n=10, w=.06):
    """The empty triangle, wherever its corners are."""
    g = cairo.LinearGradient(0, C[1, 1], 0, C[0, 1]); g.add_color_stop_rgba(0, *rgb("#1A1F2C"), a); g.add_color_stop_rgba(1, *rgb("#232A3A"), a); c.set_source(g); c.move_to(*C[0]); c.line_to(*C[1]); c.line_to(*C[2]); c.close_path(); c.fill()
    for i in range(1, n):
        for j in range(3): u, z = (j + 1) % 3, (j + 2) % 3; f = i / n; stroke(c, [f * C[j] + (1 - f) * C[u], f * C[j] + (1 - f) * C[z]], .012, SOFT, .16 * a)
    stroke(c, [C[0], C[1], C[2], C[0]], w, SOFT, .9 * a)
    for j in range(3): col = GOLD if j == 0 else INK; glow(c, *C[j], (1.3, .85, .6)[j], col, (.75, .4, .3)[j] * a); disc(c, *C[j], .15, col, a)


class Triangle(Painted):
    """Dials: x, y  the chances of 22 and 8.   e0, e1, e2  arrows to the corners, as a share of the way.   push  a throb of all three.   up  the dashed way uphill, enlarged
    k  a walk along `path` (step number), drawn in `color`.   own  the arrow of the answer nearest to the point.   ring  light round the point"""
    def __init__(self, path=None, color=INK, extra=None, z=-4, **v):
        self.path, self.tint, self.extra = path, color, extra; super().__init__(Triangle.paint, z=z, **(dict(a=1., x=.2, y=.5, e0=0., e1=0., e2=0., push=0., up=0., k=0., own=0., ring=0.) | v))
    @property
    def now(self):
        """Where the point is, worked out from the dials and not while painting, so labels may read it too."""
        x, y = self["x"], self["y"]; return walk(self.path, self["k"]) if self["k"] > 0 else np.array([x, y, 1 - x - y])
    def paint(self, c, v):
        a = v["a"]; p = self.now; q = spot(p); C = CORNERS
        if a < .005: return
        net(c, C, a)
        if v["k"] > 0:
            n = int(v["k"]); pts = [spot(x) for x in self.path[:n + 1]] + [q]; stroke(c, pts, .20, self.tint, .15 * a); stroke(c, pts, .06, self.tint, .9 * a)
        beat = 1 + .10 * v["push"] * np.sin(5 * self.time)
        for j in np.argsort([v["e0"], v["e1"], v["e2"]])[::-1]: arrow(c, q, q + v[f"e{j}"] * (C[j] - q), .12 * beat, INK, a)
        if v["own"] > .01: j = int(np.argmax(p)); arrow(c, q, q + v["own"] * (C[j] - q), .14, INK, a)
        if v["up"] > .01: arrow(c, q, q + v["up"] * (TRUE @ C), .13, GOLD, a, .5, dash=True)
        if 0 < v["ring"] < 1: ink(c, GOLD, (1 - v["ring"]) * a); c.set_line_width(.08); c.new_sub_path(); c.arc(*q, .2 + 1.4 * v["ring"], 0, 7); c.stroke()
        light(c, *q, .18, INK, a)
        if self.extra: self.extra(self, c, v)
    def names(self): return VGroup(*[label(s, x, y - .02, 62, GOLD if s == "22" else INK, "BOLD") for s, (x, y) in zip(ANSWERS, NAMES)]).set_z_index(6)
def average(shares, gift): return (np.asarray(shares) * (SCORE + gift)) @ (EYE - P0)


# ---------------------------------------------------------------- the burst
CLOUD = np.array(RUN["cloud"]); BACK = np.array([average(s, 10) @ TRUE < 0 for s in CLOUD])
def burst(m, c, v):
    """gift: the points added to every score (10, or -0.45 with the average taken off). n: how many of the 200 arrows. zoom: how much they are enlarged. ox, oy: where the point is. red: marks those that point backwards. up: the true way uphill"""
    a, z = v["a"], v["zoom"]; O = np.array([v["ox"], v["oy"]]); q = spot(P0)
    if a < .005: return
    net(c, O + (CORNERS - q) * z, .75 * a, 20)
    n = v["n"]; W = (CLOUD * (SCORE + v["gift"])) @ (EYE - P0) @ CORNERS * z
    for k in range(int(np.ceil(n))):
        f = min(1., n - k); col = rgb(INK) * (1 - v["red"]) + rgb(WRONG) * v["red"] if BACK[k] else INK; tip = O + W[k] * (1 - (1 - f) ** 3); al = (.42 if n > 12 else .9) * a
        if v["red"] > 0 and not BACK[k]: al *= 1 - .55 * v["red"]
        arrow(c, O, tip, .045 if n > 12 else .07, col, al, .28)
    if v["up"] > .01: arrow(c, O, O + v["up"] * (TRUE @ CORNERS) * z, .15, BG, .8 * a, .55); arrow(c, O, O + v["up"] * (TRUE @ CORNERS) * z, .11, GOLD, a, .5, dash=True)
    light(c, *O, .20, INK, a)
def Burst(**v): return Painted(burst, live=False, z=-4, **(dict(a=1., gift=10., n=0., zoom=1.35, ox=0., oy=-.3, red=0., up=0.) | v))


# ---------------------------------------------------------------- the plate on a fingertip
SIZE, PITCH = .80, np.radians(58)
class Plate3(Painted):
    """The triangle in perspective, resting on a finger. fx, fy: where the finger is, as chances of 22 and 8. w: the weights sink onto the corners (0 to 1). tip: how strongly the plate tilts towards the heavier side.
    flat: 1 seen from above, as in the triangle; 0 in perspective. e: the three arrows. gift: an equal block on every corner, up or down"""
    def __init__(self, **v): super().__init__(Plate3.paint, z=-4, **(dict(a=1., fx=.2, fy=.5, w=0., tip=1., flat=0., e=0., gift=0., ring=0., hand=1., heavy=0., wob=0.) | v))
    def place(self, r, lift=0.):
        """Where a point of the plate is on the screen. r in the triangle's own plane."""
        f = np.array([self["fx"], self["fy"], 1 - self["fx"] - self["fy"]]) @ CORNERS; lean = (spot(P0) - f) * self["w"] * self["tip"] * .17; n = np.hypot(*lean); lean = lean * min(1, .30 / max(n, 1e-9)); lean = lean + .035 * self["wob"] * np.array([np.sin(2.1 * self.time), np.cos(1.7 * self.time)])
        d = np.asarray(r) - f; z = -lean @ d + lift; u = 1 - self["flat"]; at = f - np.array([-2.75, -1.04]); x, y = (d + at) * (1 + (SIZE * 1.45 - 1) * u); y0 = y * (1 - u) + (y * np.cos(PITCH) + z * np.sin(PITCH) * 1.45) * u; deep = 1 + .035 * y * u
        return np.array([x / deep + self["flat"] * -2.75, y0 / deep + self["flat"] * -1.04 - .02 * u])
    def paint(self, c, v):
        a = v["a"]; u = 1 - v["flat"]
        if a < .005: return
        P = [self.place(x) for x in CORNERS]; f = self.place(np.array([v["fx"], v["fy"], 1 - v["fx"] - v["fy"]]) @ CORNERS); h = v["hand"] * u
        if h > .01:                                        # the finger, from below
            x, y = f; w = .50; g = cairo.LinearGradient(x - w, 0, x + w, 0); [g.add_color_stop_rgba(s, *rgb(k), a * h) for s, k in ((0, "#6E5A52"), (.35, "#D9B8A4"), (.65, "#C9A48F"), (1, "#57463F"))]
            c.set_source(g); c.move_to(x - w, -4.2); c.curve_to(x - w, y - 1.6, x - .92 * w, y - .12, x, y - .06); c.curve_to(x + .92 * w, y - .12, x + w, y - 1.6, x + w, -4.2); c.close_path(); c.fill()
            for q in (1.25, 1.42): stroke(c, [(x - .34, y - q), (x, y - q - .06), (x + .34, y - q)], .025, "#6E5A52", .6 * a * h)
        for d, col in ((-.16 * u, "#3A4358"), (0, None)):  # the edge, and the glass
            c.move_to(P[0][0], P[0][1] + d); c.line_to(P[1][0], P[1][1] + d); c.line_to(P[2][0], P[2][1] + d); c.close_path()
            if col: ink(c, col, .95 * a)
            else: g = cairo.LinearGradient(P[1][0], P[1][1], P[2][0], P[0][1]); g.add_color_stop_rgba(0, *rgb("#28324A"), .90 * a); g.add_color_stop_rgba(.5, *rgb("#3C4966"), .84 * a); g.add_color_stop_rgba(1, *rgb("#232B3E"), .90 * a); c.set_source(g)
            c.fill()
        for i in range(1, 10):
            for j in range(3): b, w = (j + 1) % 3, (j + 2) % 3; s = i / 10; stroke(c, [self.place(s * CORNERS[j] + (1 - s) * CORNERS[b]), self.place(s * CORNERS[j] + (1 - s) * CORNERS[w])], .012, SOFT, .22 * a)
        stroke(c, [*P, P[0]], .05, SOFT, .95 * a); q = self.place(spot(P0))
        if v["e"] > .01: [arrow(c, q, q + v["e"] * (P[j] - q) * .97, .12, INK, a, .42) for j in (0, 1, 2)]
        if v["e"] > .01 or v["ring"] > 0 or v["flat"] > .5: light(c, *q, .17, INK, a)
        if 0 < v["ring"] < 1: ink(c, GOLD, (1 - v["ring"]) * a); c.set_line_width(.08); c.save(); c.translate(*q); c.scale(1, .55); c.new_sub_path(); c.arc(0, 0, .2 + 2.2 * v["ring"], 0, 7); c.restore(); c.stroke()
        for j in (0, 1, 2):                                # the weights: as tall as the answer is likely
            top = 2.9 * P0[j] * v["w"]; drop = 2.5 * (1 - v["w"]); r = .52; x, y = P[j]; al = a * min(1, 3 * v["w"]) * u
            if al < .01: continue
            col = rgb("#E9C95F" if j == 0 else "#C9CFDB"); y += drop; g = cairo.LinearGradient(x - r, 0, x + r, 0); [g.add_color_stop_rgba(s, *(col * k), al) for s, k in ((0, .45), (.35, 1), (1, .38))]
            if v["heavy"] > .01: glow(c, x, y + top / 2, 1.7, GOLD, .8 * v["heavy"] * al)
            oval = lambda yy: (c.save(), c.translate(x, yy), c.scale(r, .24), c.new_sub_path(), c.arc(0, 0, 1, 0, 7), c.restore())
            c.set_source(g); oval(y); c.fill(); c.set_source(g); c.rectangle(x - r, y, 2 * r, top); c.fill(); ink(c, col, al); oval(y + top); c.fill()
            if abs(v["gift"]) > .01:
                s = abs(v["gift"]); yy = y + top + .12; k = GOLD if v["gift"] > 0 else WRONG; ink(c, k, .92 * al); c.rectangle(x - .36, yy, .72, .5 * s); c.fill()
    def crown(self, j): return self.place(CORNERS[j]) + np.array([0, 2.9 * P0[j] * self["w"]])


# ---------------------------------------------------------------- small trees
def mini(c, x, y, sx, sy, p, a=1., bad=None, gold=1.):
    """A whole tree, scaled, with its middle at x and the foot of its trunk at y. The winner is gold, `bad` is red."""
    p = np.asarray(p, float); p = np.maximum(p, 0); p = p / p.sum(); L = layout(p); c.save(); c.translate(x, y - Y0 * sy); c.scale(sx, sy); order = [j for j in range(27) if j not in (WIN, bad)] + [j for j in (bad, WIN) if j is not None]
    for j in order:
        col = rgb("#E8EBF3") * (1 - gold) + rgb("#FFDF6B") * gold if j == WIN else rgb(WRONG) if j == bad else rgb("#E8EBF3"); al = a * (1 if j in (WIN, bad) else .85); ink(c, col, al)
        if L["own"][j] > 1e-4: c.rectangle(L["root"][j // 3] + L["lo"][j] - .01, Y0, L["own"][j] + .02, YT - Y0 + .01); c.fill()
        for k in (0, 1):
            l, r, h = edges(L, j, k); g = max(0., .035 - (r - l).max() / 2); c.move_to(l[0] - g, h[0]); [c.line_to(q - g, w) for q, w in zip(l[1:], h[1:])]; [c.line_to(q + g, w) for q, w in zip(r[::-1], h[::-1])]; c.close_path(); c.fill()
    c.restore(); return lambda j: (x + sx * L["leaf"][j], y + sy * (Y2 - Y0))


FX, FY = [-5.36 + 2.68 * k for k in range(5)], (.62, -2.98)       # where the ten trees stand
def forest(name):
    """Ten runs side by side; dial t runs over 300 steps. Returns (picture, the numbers they end on)."""
    P = np.array(RUN[name]); fav = P[-1].argmax(1)
    def paint(m, c, v):
        if v["a"] < .005: return
        for k in range(10):
            f = v["t"] * 30; p = walk(P[:, k], f); x, y = FX[k % 5], FY[k // 5]; win = fav[k] == WIN
            if v["t"] > .02: glow(c, x, y + 1.35, 1.35, GOLD if win else WRONG, .16 * v["lit"] * v["a"])
            mini(c, x, y, .182, .40, p, v["a"], None if win else fav[k], 1.)
    ends = VGroup(*[label(str(LEAVES[fav[k]]), FX[k % 5], FY[k // 5] + 2.34, 50, GOLD if fav[k] == WIN else WRONG, "BOLD") for k in range(10)]).set_z_index(6)
    return Painted(paint, live=False, a=1., t=0., lit=0.), ends


# ---------------------------------------------------------------- the water line
LX, LW = (-4.0, -.55, 3.05), (1.8, 4.5, 2.7)      # as wide as the answers are likely: 20, 50, 30%
def level(m, c, v):
    """Three columns of scores, as wide as their answers are likely. s: units for one point. y: height of the water line on the screen. gift: points added to all. w: the water line. cut: takes away what is below it. arr: arrows of what is left"""
    a, s, y = v["a"], v["s"], v["y"]; avg = P0 @ SCORE + v["gift"]
    if a < .005: return
    for j in range(3):
        top = y + (SCORE[j] + v["gift"] - avg) * s; foot = y - avg * s; x0 = LX[j] - LW[j] / 2 + .05; w = LW[j] - .1; col = "#FFDF6B" if j == 0 else INK; lo = max(foot, -4.2)
        if top > lo:
            ink(c, col, .95 * a * (1 - .88 * v["cut"])); c.rectangle(x0, lo, w, min(top, y) - lo if top > y else top - lo); c.fill()
            if top > y: rect(c, x0, max(y, lo), w, top - max(y, lo), col, .96 * a)
        if top < y and v["cut"] > .01: rect(c, x0, top, w, y - top, WRONG, .85 * v["cut"] * a)
        if v["arr"] > .01:
            h = (SCORE[j] - .45) * s
            if abs(h) > .5: arrow(c, (LX[j], y + .08 * np.sign(h)), (LX[j], y + h * v["arr"]), .13, BG, a, .5)
    if v["w"] > .01:
        xs = np.linspace(-6.6, -6.6 + 13.2 * v["w"], 90); pts = [(x, y + .035 * np.sin(2.2 * x + 2.4 * m.time)) for x in xs]; stroke(c, pts, .22, "#9FE8E0", .18 * a); stroke(c, pts, .075, "#9FE8E0", a)
def Level(**v): return Painted(level, z=-4, **(dict(a=1., s=.55, y=2.2, gift=10., w=0., cut=0., arr=0.) | v))
WATER = "#9FE8E0"


def coin(c, x, y, r=.32, a=1.): glow(c, x, y, 2.6 * r, GOLD, .7 * a); disc(c, x, y, r, "#FFDF6B", a); ink(c, "#8A6D1F", a); c.set_line_width(.09 * r + .02); c.new_sub_path(); c.arc(x, y, .72 * r, 0, 7); c.stroke()
def card(s, x, y, size=60, color=INK): return big(s, x, y, size / 60 * 1.1, color).set_z_index(5)
def ending(top, name, under, size=88): return VGroup(label(top, 0, 1.0, 40, SOFT), label(name, 0, -.3, size, INK, "BOLD"), label(under, 0, -1.3, 52, GOLD, "BOLD")).set_z_index(25)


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
