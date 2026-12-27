"""Pieces shared by the scenes of 7.7. Everything is painted; only words are Manim text. Numbers that count are painted too, from the outlines of our font (`number`).

    coin        the toss that decides instead of the checker, spinning (`turn` in half turns)
    answer      one of the model's answers, with its working and its result       checker    the calculator with its lamp
    column      a score as a pillar of light         suspects   the three cards, large or as a row at the top
    field       ten by ten lamps, one for each problem      Chart   tries along the bottom (logarithmic), problems solved upwards
    sheetlet    a small answer, with or without a little program
White: the untrained model. Pale gold (GOLD): trained. TRUE: paid for right answers. Red: errors.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
from scipy.interpolate import PchipInterpolator
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; load = lambda n: json.loads((DATA / f"{n}.json").read_text()); HEARD, FIG, LAMPS = load("word_times"), load("figures"), load("lamps")
TRUE, BAD, CARD, CARDINK = "#FFB347", "#FF6B78", "#E9EAEE", "#22242C"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; clip01 = lambda x: float(np.clip(x, 0, 1)); sm = lambda a, b, t: float(ease(a, b, t))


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
    def swap(self, old, new, t=.22, t2=.28):
        """First the old picture goes, then the new one comes: two pictures never stand on top of each other."""
        self.play(*old, run_time=t); self.play(*new, run_time=t2)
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
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()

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

GLYPH = {}
def digits():
    """Load the outlines once, inside a scene, so that machines without the font find them among the scene's shapes."""
    if GLYPH: return
    for ch in "0123456789.%+=":
        m = words("8" + ch, 96, INK, "BOLD"); g = m[1]; foot, top = m[0].get_bottom()[1], m[0].get_top()[1]; h = top - foot; x0 = g.get_left()[0]
        GLYPH[ch] = (g.width / h, [((q[:, 0] - x0) / h, (q[:, 1] - foot) / h) for q in map(np.array, g.get_subpaths())])
def number(c, s, x, y, h, color, a=1.):
    """A number centred on (x, y), h tall."""
    if a < .02 or not GLYPH: return
    gap = .16; w = sum(GLYPH[d][0] for d in s) + gap * (len(s) - 1); at = x - w * h / 2; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, color, a)
    for d in s:
        gw, paths = GLYPH[d]
        for X, Y in paths:
            c.move_to(at + X[0] * h, y - h / 2 + Y[0] * h)
            for k in range(0, len(X) - 3, 4): c.curve_to(*[z for q in (1, 2, 3) for z in (at + X[k + q] * h, y - h / 2 + Y[k + q] * h)])
            c.close_path()
        c.fill(); at += (gw + gap) * h
    c.restore()
_setup = VoiceScene.setup
def setup(self): _setup(self); digits()
VoiceScene.setup = setup


# ---------------------------------------------------------------- the coin, the answers, the checker
def coin(c, x, y, r=.8, turn=0., a=1.):
    """turn counts half turns: whole numbers lie flat, and even ones show the point."""
    if a < .01 or r < .01: return
    s = np.cos(np.pi * turn); w = max(.06, abs(s)); glow(c, x, y, 2.1 * r, GOLD, .34 * a); c.save(); c.translate(x, y); d = .13 * r * (1 - abs(s)) + .05 * r
    c.save(); c.translate(-d, 0); c.scale(w, 1); disc(c, 0, 0, r, "#8A6A22", a); c.restore(); rect(c, -d, -r, d, 2 * r, "#8A6A22", a * (1 - abs(s)))
    c.scale(w, 1); disc(c, 0, 0, r, "#C39A3E", a); disc(c, 0, 0, .92 * r, "#FFE27A" if s > 0 else "#E3BE58", a); ink(c, "#B98F38", a); c.set_line_width(.055 * r); c.new_sub_path(); c.arc(0, 0, .74 * r, 0, 7); c.stroke()
    if s > 0: number(c, "+1", -.03 * r, 0, .56 * r, "#6E5117", a)
    else: stroke(c, [(-.30 * r, 0), (.30 * r, 0)], .13 * r, "#8A6A22", a)
    c.restore()
def point(c, x, y, r, a=1.):
    """A point that has been given: a small coin lying flat."""
    if a < .01: return
    glow(c, x, y, 2.4 * r, GOLD, .5 * a); disc(c, x, y, r, "#C39A3E", a); disc(c, x, y, .86 * r, "#FFE27A", a); number(c, "+1", x, y, .70 * r, "#6E5117", a)
def answer(c, x, y, w, h, s, good, write=1., show=1., a=1., lit=0., seed=0):
    """One answer: grey working that writes itself, and a result at the foot."""
    if a < .01: return
    r = np.random.default_rng(seed + 5); lit > .01 and glow(c, x, y, .85 * h, GOLD, .5 * lit * a); box(c, x, y, w, h, .09 * h, "#20263A", a, EDGE if lit < .5 else GOLD, .035 + .025 * lit); n = 5; f = write * n
    for k in range(n):
        q = clip01(f - k); L = w * .74 * (r.uniform(.72, 1.) if k < n - 1 else .5)
        if q > .01: stroke(c, [(x - .37 * w, y + h * (.36 - .115 * k)), (x - .37 * w + L * q, y + h * (.36 - .115 * k))], .055 * h * .55, "#8C95AB", a)
    if show > .01: stroke(c, [(x - .36 * w, y - .215 * h), (x + .36 * w, y - .215 * h)], .02, EDGE, a * show); number(c, s, x, y - .345 * h, .155 * h, INK if good else BAD, a * show)
def padlock(c, x, y, s, a=1., color=SOFT):
    if a < .01: return
    ink(c, color, a); c.set_line_width(.16 * s); c.new_sub_path(); c.arc(x, y + .28 * s, .30 * s, 0, np.pi); c.stroke(); stroke(c, [(x - .30 * s, y + .28 * s), (x - .30 * s, y)], .16 * s, color, a); stroke(c, [(x + .30 * s, y + .28 * s), (x + .30 * s, y)], .16 * s, color, a); box(c, x, y - .22 * s, .92 * s, .66 * s, .1 * s, color, a); disc(c, x, y - .20 * s, .09 * s, BG, a)


# ---------------------------------------------------------------- scores
def column(c, x, y0, w, v, unit, color=INK, a=1., num=None, size=.62, from_=0., glowing=.25):
    """A score as a pillar. unit: height of one percent. num: the number written above it."""
    if a < .01: return
    h = max(.02, v * unit); k = rgb(color); glow(c, x, y0 + h, 1.5 * w, color, glowing * a); g = cairo.LinearGradient(0, y0, 0, y0 + h); g.add_color_stop_rgba(0, *(k * .42 + .02), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y0, w, h); c.fill(); rect(c, x - w / 2, y0 + h - .05, w, .07, "#FFFFFF", .8 * a)
    if num is not None: number(c, num, x, y0 + h + .20 + size / 2, size, color, a)
def ledge(c, y, x0, x1, a=1., color=GOLD, t=0.):
    if a < .01: return
    for w, o in ((.50, .06), (.26, .12), (.06, .9)): stroke(c, [(x0, y), (x1, y)], w, color, o * a * (.9 + .1 * np.sin(2 * t)))
def sheetlet(c, x, y, w, h, code, a=1., turn=1., good=0.):
    """A small answer. code 1: with a little program in it, on a dark screen. turn: how far it has flipped."""
    if a < .01: return
    s = max(.05, abs(np.cos(np.pi * turn))) if 0 < turn < 1 else 1.; c.save(); c.translate(x, y); c.scale(s, 1); on = code > .5; good > .01 and box(c, 0, 0, w + .10, h + .10, .1 * h, GOLD, good * a)
    box(c, 0, 0, w, h, .08 * h, "#D9D4C6" if not on else "#EFE9D6", a * (1 if on else .50)); L = [(-.36, .72), (-.36, .60), (-.36, .70), (-.36, .45)]
    if on:
        box(c, 0, .03 * h, .84 * w, .60 * h, .04 * h, "#141824", a)
        for k, (i, q, col) in enumerate(((0, .5, "#FFE680"), (.12, .46, "#7FD6C2"), (.12, .36, "#E8EBF3"), (0, .40, "#FFB347"))): stroke(c, [((-.33 + i) * w, (.23 - .135 * k) * h), ((-.33 + i + q) * w, (.23 - .135 * k) * h)], .055 * h, col, a)
    else: [stroke(c, [(i * w, (.32 - .19 * k) * h), ((i + q) * w, (.32 - .19 * k) * h)], .05 * h, "#2B2922", a) for k, (i, q) in enumerate(L)]
    c.restore()


# ---------------------------------------------------------------- the lamps
FX, FY, STEP = 3.62, -.42, .535
def spot(side, i): return side * FX + (i % 10 - 4.5) * STEP, FY + (4.5 - i // 10) * STEP
def bulb(c, x, y, r, on, faint, color, a=1., flash=0.):
    """One problem. on: solved. faint: the glimmer of a small chance."""
    if a < .01: return
    k = rgb(color); disc(c, x, y, r, "#1E2330", a); ink(c, "#3A4154", a); c.set_line_width(.022); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
    if faint > .005: glow(c, x, y, 1.7 * r, color, .5 * faint * a * (1 - on)); disc(c, x, y, .62 * r, color, faint * a * (1 - on))
    if on > .005: glow(c, x, y, (2.3 + 1.2 * flash) * r, color, (.55 + .45 * flash) * on * a); disc(c, x, y, .86 * r, color, on * a); disc(c, x, y, .45 * r, "#FFFFFF", .8 * on * a)


# ---------------------------------------------------------------- tries along the bottom, problems solved upwards
class Chart:
    def __init__(self, x0=-5.35, x1=5.15, y0=-2.75, y1=2.75, top=1.): self.x0, self.x1, self.y0, self.y1, self.top = x0, x1, y0, y1, top
    def at(self, k, p): return self.x0 + (self.x1 - self.x0) * np.log10(max(k, 1)) / 3.02, self.y0 + (self.y1 - self.y0) * p / self.top
    def frame(self, c, a=1., marks=(.25, .5, .75, 1.)):
        if a < .01: return
        for p in marks: x, y = self.at(1, p); stroke(c, [(x, y), (self.x1 + .1, y)], .02, FAINT, a)
        for k in (1, 10, 100, 1000): x, y = self.at(k, 0); stroke(c, [(x, y - .10), (x, y + .02)], .045, SOFT, a)
        stroke(c, [(self.x0, self.y0), (self.x1 + .1, self.y0)], .05, SOFT, a); stroke(c, [(self.x0, self.y0), (self.x0, self.y1)], .05, SOFT, a)
    def curve(self, c, f, upto, color, a=1., w=.11, dash=0., tip=True):
        """upto: how far it has been drawn, 0 to 1 along the axis."""
        if a < .01 or upto < .001: return
        P = [self.at(10 ** u, f(10 ** u)) for u in np.linspace(0, np.log10(1024) * upto, 120)]
        if dash > .5: c.set_dash([.2, .2]); stroke(c, P, .055, color, a); c.set_dash([]); return
        stroke(c, P, 3.4 * w, color, .10 * a); stroke(c, P, w, color, a); tip and light(c, *P[-1], .15, color, a)
def curve_of(points):
    K, V = np.array(points, float).T; K, i = np.unique(np.log10(np.maximum(K, 1)), return_index=True); f = PchipInterpolator(K, V[i] / 100); return lambda k: float(f(min(np.log10(max(k, 1)), K[-1])))
REAL = {k: curve_of(v) for k, v in FIG["coverage_32b"].items()}; MADE = dict(base=lambda k: 1 - .98 ** k, trained=lambda k: .6 * (1 - .1 ** k)); MACH = {k: curve_of(v) for k, v in FIG["machines"].items()}


# ---------------------------------------------------------------- the three suspects
NAMES = ("the bend", "the leaked exam", "the way of asking"); WIDE3 = (1.7, 2.8, 2.98); _r = 6.78; ROW = [_r - sum(WIDE3) - .24 + WIDE3[0] / 2, _r - WIDE3[2] - .12 - WIDE3[1] / 2, _r - WIDE3[2] / 2]
def chip(i, state="off"):
    """A suspect as a small card in the row at the top right. state: off, on (being questioned), half (let go for now)."""
    edge, col, fill = dict(off=(EDGE, SOFT, PANEL), on=(GOLD, INK, "#2A2718"), half=("#8D8250", "#B9B296", "#1D1C18"))[state]
    return VGroup(RoundedRectangle(width=WIDE3[i], height=.56, corner_radius=.09, stroke_color=edge, stroke_width=4 if state == "on" else 2.2, fill_color=fill, fill_opacity=.96).move_to([ROW[i], 3.5, 0]), label(NAMES[i], ROW[i], 3.425, 22, col, "BOLD")).set_z_index(26)
def row(*states): return [chip(i, s) for i, s in enumerate(states)]
def icon(c, kind, x, y, s, a=1., color=INK):
    """What is drawn on a large card: the bent line, the exam sheet, lines of Latin above a problem."""
    if a < .01: return
    if kind == 0: P = [(x - 1.25 * s, y - .85 * s), (x + .25 * s, y + .45 * s), (x + 1.25 * s, y + .45 * s)]; stroke(c, P, .36 * s, color, .10 * a); stroke(c, P, .13 * s, color, a); dashed(c, (x + .25 * s, y - .95 * s), (x + .25 * s, y + .95 * s), .04 * s, SOFT, a)
    if kind == 1:
        rect(c, x - .72 * s, y - .98 * s, 1.44 * s, 1.96 * s, "#E6E0D0", a); [stroke(c, [(x - .52 * s, y + (.70 - .26 * k) * s), (x + .52 * s, y + (.70 - .26 * k) * s)], .07 * s, "#77705F", a) for k in range(4)]; rect(c, x - .72 * s, y - .98 * s, 1.44 * s, .78 * s, "#0E1017", .88 * a); [stroke(c, [(x - .52 * s, y - (.42 + .26 * k) * s), (x + (.52 - .5 * k) * s, y - (.42 + .26 * k) * s)], .07 * s, GOLD, a) for k in range(2)]
    if kind == 2:
        box(c, x, y + .42 * s, 2.3 * s, .98 * s, .1 * s, "#3A3420", a); [stroke(c, [(x - .95 * s, y + (.70 - .27 * k) * s), (x + (.95 - .3 * (k == 2)) * s, y + (.70 - .27 * k) * s)], .07 * s, "#D8C98A", a) for k in range(3)]; box(c, x, y - .60 * s, 2.3 * s, .72 * s, .1 * s, "#E6E0D0", a); [stroke(c, [(x - .95 * s, y - (.47 + .26 * k) * s), (x + (.95 - .6 * k) * s, y - (.47 + .26 * k) * s)], .07 * s, "#77705F", a) for k in range(2)]
BIGX = (-4.42, 0., 4.42)
class Cards(Painted):
    """The three cards at full size. in0..2: dealt. t0..2: turned over (1 shows the verdict side)."""
    def __init__(self, z=10, **v): super().__init__(Cards.draw, z=z, **(dict(a=1., in0=0., in1=0., in2=0., t0=0., t1=0., t2=0.) | v))
    def draw(self, c, v):
        for i in range(3):
            u = v[f"in{i}"]; a = v["a"] * min(1, 2 * u)
            if a < .01: continue
            t = v[f"t{i}"]; s = max(.02, abs(np.cos(np.pi * t))); back = t > .5; c.save(); c.translate(BIGX[i], -.1 - 6 * (1 - u) ** 2); c.rotate(-.35 * (1 - u)); c.scale(s, 1); glow(c, 0, 0, 3.6, GOLD, (.10 if not back else .22) * a); box(c, .06, -.08, 3.95, 5.3, .22, "#000000", .4 * a); box(c, 0, 0, 3.95, 5.3, .22, "#1D2233" if not back else "#2C2817", a, GOLD if back or i < 0 else "#8D95AD", .06)
            icon(c, i, 0, .55 if not back else 1.35, 1.12 if not back else .62, a, INK if not back else GOLD); c.restore()
def names3(): return [label(n, BIGX[i], -2.15, 29, INK, "BOLD").set_z_index(27) for i, n in enumerate(NAMES)]


# ---------------------------------------------------------------- the little machines of 7.7's world
def machine(c, x, y, s, k, a=1., on=0., spin=0.):
    """A small machine; k picks the mark in its window. on: working."""
    if a < .01: return
    glow(c, x, y, 1.15 * s, GOLD, .35 * on * a); [box(c, x + d * .56 * s, y, .16 * s, .30 * s, .03 * s, "#59617A", a) for d in (-1, 1)]; box(c, x, y, s, .92 * s, .12 * s, "#262C3B", a, SOFT if on < .5 else GOLD, .045 * s); box(c, x, y + .05 * s, .66 * s, .52 * s, .07 * s, "#0B0D13", a)
    q = np.random.default_rng(70 + k); P = [(x + .24 * s * u, y + .05 * s + .17 * s * w) for u, w in zip((-1, -.33, .33, 1), q.uniform(-1, 1, 4))]; col = mixed(rgb(INK), rgb(GOLD), on)
    if k % 3 == 0: stroke(c, P, .055 * s, col, a)
    elif k % 3 == 1: [disc(c, *p, .05 * s, col, a) for p in P]
    else: [stroke(c, [(p[0], y - .10 * s), (p[0], p[1] + .12 * s)], .06 * s, col, a) for p in P]
    for j in (-1, 1): z = spin * j; X, Y = x + .22 * j * s, y - .335 * s; disc(c, X, Y, .075 * s, SOFT, a); [stroke(c, [(X, Y), (X + .10 * s * np.cos(z + h), Y + .10 * s * np.sin(z + h))], .03 * s, SOFT, a) for h in np.arange(0, 6.2, 1.05)]
def belt(c, x0, x1, y, t, a=1.):
    if a < .01: return
    stroke(c, [(x0, y), (x1, y)], .08, "#4A5268", a); [stroke(c, [(x, y - .05), (x + .10, y + .05)], .03, SOFT, .8 * a) for x in np.arange(x0 + (t * .6) % .4, x1 - .1, .4)]
def chain(c, xs, y, s, t, a=1., pulse=-1., lampr=0., link=0., keys=(3, 13, 7, 18, 9)):
    """Machines in a row. pulse: how far the string has come, 0 to 1. link: the couplings glow."""
    if a < .01: return
    for i in range(len(xs) - 1):
        p, q = xs[i] + .60 * s, xs[i + 1] - .60 * s; stroke(c, [(p, y), (q, y)], .16 * s, "#59617A", a); link > .01 and (glow(c, (p + q) / 2, y, 1.1 * s, GOLD, .7 * link * a), stroke(c, [(p - .04, y), (q + .04, y)], .24 * s, GOLD, link * a))
    z = xs[0] - s + (xs[-1] - xs[0] + 2 * s) * pulse
    for i, x in enumerate(xs): machine(c, x, y, s, keys[i % 5], a, clip01(1 - abs(z - x) / (.8 * s)) if pulse >= 0 else 0., 2 * t)
    if 0 <= pulse <= 1: light(c, z, y, .13 * s, "#FFFBEA", a)


def ending(top, *names, size=80): return VGroup(label(top, 0, 1.3, 40, SOFT), *[label(n, 0, -.05 - 1.15 * k, size, INK, "BOLD") for k, n in enumerate(names)]).set_z_index(25)
def num(s, x, y, size=64, color=INK): return label(s, x, y, size, color, "BOLD").set_z_index(12)
