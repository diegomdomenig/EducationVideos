"""Pieces shared by the scenes of 6.5. The bar machine, the three bars, the judge and the leash come from 6.2 (L), the wire, the people, the pot and the tower from 6.1 (K1).

    Steps      the three answers on a scale of steps of e: gold is how far an answer has grown, the crate is what the squeeze took
    Balance    the hero: a large balance, with gold steps and a sealed crate on each pan, all to scale
    field      the wall of every possible answer, running to the horizon
    crate, pen, machinery, sheet_of   smaller things
"""
import importlib.util, json, pathlib, sys
ROOT_ = pathlib.Path(__file__).resolve().parents[3]
FROM = dict(L="06-02-the-leash", K1="06-01-which-answer-is-better", tree="05-04-sample-check-keep")          # the names are spelled out so that cloud.py sends those folders too


def borrow(name, folder, file="kit", as_kit=None):
    """Another video's kit under a name of its own. Its data stay at home, and we don't need them: a missing file reads as {}."""
    was = pathlib.Path.read_text; mine = sys.modules.get("kit")
    pathlib.Path.read_text = lambda self, *a, **k: was(self, *a, **k) if self.exists() else "{}"
    try:
        spec = importlib.util.spec_from_file_location(name, ROOT_ / "videos" / folder / "scenes" / f"{file}.py"); m = importlib.util.module_from_spec(spec); sys.modules[name] = m
        if as_kit: sys.modules["kit"] = as_kit
        spec.loader.exec_module(m)
    finally:
        pathlib.Path.read_text = was
        if as_kit: sys.modules.pop("kit") if mine is None else sys.modules.update(kit=mine)
    return m


K1 = borrow("kit_wire", FROM["K1"]); L = borrow("kit_leash", FROM["L"]); FIRM = borrow("firm_leash", FROM["L"], "s05_firm", L)
from kit_leash import *
HERE = pathlib.Path(__file__).resolve().parent; HEARD = json.loads((HERE.parent / "data/word_times.json").read_text()); L.HEARD = HEARD
VoiceScene = L.VoiceScene; Wire, Crowd, tower, pot, wall, calculator, card = K1.Wire, K1.Crowd, K1.tower, K1.pot, K1.wall, K1.calculator, K1.card
K1.chance = lambda g: 1 / (1 + float(np.exp(-g)))          # here a point is a factor of e, as in 6.2, so one point is 73 to 27
WOOD, WOOD2 = "#C08A4E", "#7A5330"; sm = K1.sm
NEW = best(1.); STEP = np.log(NEW / P); TOOK = float(np.log((P * np.exp(R)).sum()))          # 56, wrong, flattery
assert np.allclose(R - STEP, TOOK) and np.allclose(STEP.round(3), [.145, -.855, 1.145])


def crate(c, x, y, w, h=None, a=1., lock=1., lit=0.):
    """A sealed wooden crate; (x, y) is the middle of its foot."""
    h = w if h is None else h
    if a < .01 or min(w, h) < .02: return
    q = min(w, h); glow(c, x, y + h / 2, .95 * max(w, h), GOLD, (.08 + .35 * lit) * a); g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgb(WOOD2), a); g.add_color_stop_rgba(1, *rgb(WOOD), a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
    for k in range(1, 4): stroke(c, [(x - w / 2 + .05 * q, y + h * k / 4), (x + w / 2 - .05 * q, y + h * k / 4)], .022 * q, "#5B3C20", a)
    b = .11 * q; ink(c, "#E0AE6C", a); c.set_line_width(b); c.rectangle(x - w / 2 + b / 2, y + b / 2, w - b, h - b); c.stroke()
    if lock > .01:
        for sx in (-1, 1):
            for sy in (0, 1): disc(c, x + sx * (w / 2 - b * .5), y + b * .5 + sy * (h - b), .032 * q, "#4A3018", a * lock)


def pen_(c, x, y, s=1., a=1.):
    """A fountain pen whose nib is at (x, y)."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(-.62); c.scale(s, s); glow(c, 0, 1.6, 2.0, GOLD, .16 * a)
    ink(c, GOLD, a); c.move_to(0, 0); c.line_to(-.17, .55); c.line_to(.17, .55); c.close_path(); c.fill(); stroke(c, [(0, .08), (0, .42)], .025, "#7A5B1E", a)
    box(c, 0, .72, .40, .36, .06, "#8A90A0", a); box(c, 0, 2.0, .50, 2.3, .16, "#39435C", a, SOFT, .04); box(c, 0, 1.15, .54, .12, .03, GOLD, a); stroke(c, [(.14, 1.3), (.14, 2.9)], .05, "#8E9AB4", .7 * a); c.restore()


# ---------------------------------------------------------------- every possible answer
_f = np.random.default_rng(12); ROWS, COLS = 34, 61; _h = .05 + .42 * _f.random((ROWS, COLS)) ** 5 + .05 * _f.random((ROWS, COLS)); _h[_f.random((ROWS, COLS)) < .012] = 1.0
def spot(i, k, h=0.):
    """Where bar i (from the middle) of row k stands; h: a height above its foot."""
    z = 1 + .23 * k; return i * 1.05 / z, 1.55 - 4.55 / z + h * 1.7 / z, 1 / z
def field(c, t, a=1., two=1., lit=-9., Z=1., dark=0., cx=0., cy=-2.3, rows=1.):
    """Thousands of answers out to the horizon. two: the pair in front stands out. lit: a window of light over the rows. Z, cx, cy: zoom about a point."""
    if a < .01: return
    c.save(); c.translate(cx, cy); c.scale(Z, Z); c.translate(-cx, -cy); g = cairo.LinearGradient(0, 1.0, 0, 2.6); g.add_color_stop_rgba(0, *rgb("#5D6B8F"), .30 * a); g.add_color_stop_rgba(1, *rgb("#5D6B8F"), 0); c.set_source(g); c.rectangle(-30, .9, 60, 2); c.fill()
    for k in range(int(ROWS * rows) - 1, -1, -1):
        near = 1 - k / ROWS; hot = float(np.exp(-((lit - k) / 1.6) ** 2)); col = rgb("#8792AE") * (.35 + .65 * near); col = col + (rgb(GOLD) - col) * hot; s0 = spot(0, k)[2]; ink(c, col * (1 - .75 * dark * (1 - hot)), a)
        for i in range(COLS):
            q = i - COLS // 2; x, y, s = spot(q, k)
            if abs(x) * Z > 9 + abs(cx) * Z or (k == 0 and abs(q) <= 2): continue
            h = _h[k, i] * 1.7 * s * (1 + .12 * np.sin(2.1 * t + i * 1.7 + k)); c.rectangle(x - .36 * s, y, .72 * s, h)
        c.fill()
    for q, h in ((-1, 1.1), (1, 1.55)):
        if two > .01: x, y, s = spot(q * 1.1, 0); bar(c, x, y, .95, h * 1.25, INK, a * two)
    c.restore()


# ---------------------------------------------------------------- the machinery
WHO4 = ("the model", "frozen copy", "judge", "critic")
def machinery(c, t, v, y=.35, w=2.5, xs=(-5.0, -1.67, 1.67, 5.0)):
    """Four large models in a row and the loop that runs through them. a0..a3: each one's light, ring, turn."""
    o = v["ring"]
    if o > .01:
        ang = np.linspace(0, 2 * np.pi, 140); pts = [(6.45 * np.cos(q), y + 2.35 * np.sin(q)) for q in ang]; stroke(c, pts, .42, GOLD, .08 * o); stroke(c, pts, .10, GOLD, .75 * o)
    for k, x in enumerate(xs):
        up = (1 - v[f"a{k}"]) * 5; tower(c, x, y + up, w, t + k, v[f"a{k}"], 4, .27)
        if k == 1 and v[f"a{k}"] > .01: box(c, x, y + up, w * 1.10, w * 1.33, .1, "#9FB8D8", .34 * v[f"a{k}"], "#DCEAFF", .05)
    if o > .01:
        for k in range(5): z = -v["turn"] * 2 * np.pi - k * 2 * np.pi / 5; light(c, 6.45 * np.cos(z), y + 2.35 * np.sin(z), .17, GOLD, o)


# ---------------------------------------------------------------- steps of e
SX, SU, S0 = (-4.35, 0., 4.35), 1.72, -.82          # columns, height of a step, the height at which the starting model stands
class Steps(Painted):
    """v0..v2 visible; r0..r2 how far each has grown, as a share of its steps; press 0..1: 0 before the squeeze (steps = points), 1 after it; c0..c2 the crates; coin0..coin2; w: how much of the pressing plate you see"""
    def __init__(self, z=-5, **v): super().__init__(Steps.paint, z=z, **(dict(a=1., v0=1., v1=1., v2=1., r0=1., r1=1., r2=1., press=1., c0=0., c1=0., c2=0., coin0=0., coin1=0., coin2=0., w=0., lit=0.) | v))
    def now(self, j): return (float(R[j]) - TOOK * self["press"]) * self[f"r{j}"]
    def y(self, j): return S0 + SU * self.now(j)
    def paint(self, c, v):
        a = v["a"]
        for n in range(-1, 3): dashed(c, [(-6.7, S0 + SU * n), (6.7, S0 + SU * n)], .035 if n else .06, SOFT if n else INK, (.35 if n else .8) * a)
        for j, x in enumerate(SX):
            al = a * v[f"v{j}"]; h = SU * self.now(j); y = S0 + min(0, h)
            if al < .01: continue
            if h < 0: al *= 1 - v[f"c{j}"]
            if abs(h) > .01:
                col = GOLD if h > 0 else SOFT; g = cairo.LinearGradient(0, y, 0, y + abs(h)); g.add_color_stop_rgba(0, *(rgb(col) * .72), al); g.add_color_stop_rgba(1, *rgb(col), al); glow(c, x, S0 + h / 2, 1.7, col, .16 * al); c.set_source(g); c.rectangle(x - .81, y, 1.62, abs(h)); c.fill()
                if h < 0: hatch(c, x - .81, y, 1.62, abs(h), .8 * al)
            al = a * v[f"v{j}"]
            if v[f"c{j}"] > .01: crate(c, x, S0 + h, 1.62, SU * (float(R[j]) - self.now(j)), al * v[f"c{j}"], lit=v["lit"])
            for i in range(int(R[j])): coin(c, x - 1.45, S0 + SU * (i + 1) + 2.5 * (1 - v[f"coin{j}"]), .36, al * min(1, 2 * v[f"coin{j}"]), 1. if j == 2 else 0.)
            if v["w"] > .01: yy = S0 + SU * (float(R[j]) - TOOK * v["press"]); box(c, x, yy + .13, 1.8, .26, .06, "#8A90A0", al * v["w"], INK, .03); arrow(c, (x, yy + 1.0), (x, yy + .30), .12, INK, al * v["w"], .3)


# ---------------------------------------------------------------- the balance
BL, BU = 4.1, 1.70          # half the beam, height of one step
class Balance(Painted):
    """tilt (the angle, right side down when positive), pin (it's locked), g0, g1 (gold steps), k0, k1 (crates), size (of both crates), up (both lifted off), swing"""
    def __init__(self, z=-5, extra=None, **v): self.extra = extra; super().__init__(Balance.paint, z=z, **(dict(a=1., tilt=0., pin=1., g0=0., g1=0., k0=0., k1=0., size=1., up=0., y=3.0, s0=float(STEP[0]), s1=float(STEP[2]), Z=1., oy=0.) | v))
    def pan(self, k): s = (-1, 1)[k]; th = self["tilt"] + .006 * np.sin(1.7 * self.time) * (1 - self["pin"]); return s * BL * np.cos(th), self["y"] - s * BL * np.sin(th) - 4.35
    def paint(self, c, v):
        a = v["a"]
        if a < .01: return
        c.save(); c.translate(0, v["oy"]); c.scale(v["Z"], v["Z"]); y = v["y"]; glow(c, 0, .2, 6.5, INK, .05 * a); box(c, 0, y - 3.15, .34, 6.3, .1, "#4B5162", a, "#8A90A0", .04); box(c, 0, y - 6.4, 3.0, .34, .12, "#4B5162", a, "#8A90A0", .04)
        ends = [(self.pan(k)[0], self.pan(k)[1] + 4.35) for k in (0, 1)]; stroke(c, ends, .62, INK, .05 * a); stroke(c, ends, .30, "#59617A", a); stroke(c, ends, .22, "#D5DBE8", a); disc(c, 0, y, .40, "#59617A", a); disc(c, 0, y, .30, GOLD if v["pin"] > .5 else "#D5DBE8", a)
        if v["pin"] > .01: box(c, 0, y - .62, .30, .8, .08, GOLD, a * v["pin"]); box(c, 0, y - .62, 1.0, .22, .08, GOLD, a * v["pin"])
        for k in (0, 1):
            x, yy = self.pan(k); e = ends[k]
            for d in (-1.95, 1.95): stroke(c, [e, (x + d, yy)], .045, SOFT, a)
            disc(c, *e, .13, INK, a); box(c, x, yy - .10, 4.25, .20, .1, "#D5DBE8", a); glow(c, x, yy, 2.4, INK, .07 * a)
            h = BU * v[f"s{k}"]; gx = x - 1.1; al = a * v[f"g{k}"]; dy = 3 * (1 - v[f"g{k}"])
            if al > .01: g = cairo.LinearGradient(0, yy, 0, yy + h); g.add_color_stop_rgba(0, *(rgb(GOLD) * .72), al); g.add_color_stop_rgba(1, *rgb(GOLD), al); glow(c, gx, yy + h / 2 + dy, 1.2, GOLD, .25 * al); c.set_source(g); c.rectangle(gx - .75, yy + dy, 1.5, h); c.fill()
            q = BU * TOOK * v["size"]; crate(c, x + .95, yy + 3.2 * (1 - v[f"k{k}"]) + 5 * v["up"], q, q, a * min(1, 1.6 * v[f"k{k}"]) * min(1, 1.6 * (1 - v["up"])))
        if self.extra: self.extra(self, c, v)
        c.restore()
    def follow(self, m, k, dx, dy):
        """m stays at a fixed place on pan k."""
        m.add_updater(lambda q: q.move_to([self["Z"] * (self.pan(k)[0] + dx), self["oy"] + self["Z"] * (self.pan(k)[1] + dy), 0])); return m.update()


def page(lines, x, y, w, h, size=34, gap=.62, n=5):
    """A lit sheet with a heading and grey lines."""
    s = sheet(w, h).move_to([x, y, 0]); t = typed(lines, x - w / 2 + .55, y + h / 2 - .95, size, gap, PENCIL, "BOLD"); b = ink_lines(w - 1.1, n, .30).move_to([x, 0, 0]); b.shift(UP * (t.get_bottom()[1] - .45 - b.get_top()[1])); g = VGroup(s, b, t).set_z_index(3); g.t, g.b, g.s = t, b, s; return g
def big_(s, x, y, size=100, color=INK): return label(s, x, y - .0052 * size, size, color, "BOLD").set_z_index(6)


def boxed(s, x, y, w, size=80, color=GOLD, h=1.3):
    """A line on a dark plate, for words that stand in front of a picture."""
    t = big_(s, x, y, size, color).set_z_index(10); return VGroup(RoundedRectangle(width=max(w, t.width + .7), height=h, corner_radius=.16, stroke_width=3, stroke_color=color, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]).set_z_index(9), t)
def pairs(c, x, y, n=9, s=1., a=1., t=0.):
    """A stack of pairs that people have voted on: two small cards on each sheet, one of them lit."""
    for k in range(n):
        yy = y + .30 * s * k; dx = .10 * s * np.sin(2.3 * k); box(c, x + dx, yy, 3.0 * s, .50 * s, .06 * s, "#2B3348", a, SOFT, .035 * s)
        for q in (-1, 1): box(c, x + dx + q * .72 * s, yy, 1.18 * s, .26 * s, .04 * s, GOLD if (q > 0) == (k % 3 > 0) else "#59617A", a)
def lamp_ring(c, x, y, rx, ry, t, a=1., n=4):
    ang = np.linspace(0, 2 * np.pi, 120); pts = [(x + rx * np.cos(q), y + ry * np.sin(q)) for q in ang]; stroke(c, pts, .32, GOLD, .08 * a); stroke(c, pts, .10, GOLD, .8 * a)
    for k in range(n): z = -1.5 * t - k * 2 * np.pi / n; light(c, x + rx * np.cos(z), y + ry * np.sin(z), .16, GOLD, a)


def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - .0146 * size * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
class Bars(L.Bars):
    """6.2's three bars, with more air between the two rows of a name."""
    def names(self, z=1): return VGroup(label("56", BX[0], BY - .88, 76, GOLD, "BOLD"), *[VGroup(label(s, BX[j], BY - .60, 43, INK, "BOLD"), label(t, BX[j], BY - 1.27, 43, INK, "BOLD")) for j, s, t in ((1, "wrong", "numbers"), (2, "“What a great", "question!”"))]).set_z_index(z)
