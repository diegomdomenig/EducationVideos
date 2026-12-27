"""Pieces shared by the scenes of 3.7.

    Painted      a full-frame picture repainted from its numbers (as in 2.14 and 3.6); "a" is its light, so it fades like anything else
    Day          twenty readings, the curve through them, and its row of sliders
    Hill         how far off the curve is, against the number of sliders
    Library      a wall of 120 million spines, computed pixel by pixel, so that one can fly from a single spine to all of them
    page         a page of text as bars. No words of any real book are ever drawn
Gold is what the voice is on, white is for bars and dots, red is for errors only. No blue: no river is shown.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

read = lambda n: json.loads((DATA / n).read_text())
HEARD = read("word_times.json"); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, LEAF = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#EFE9DB"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); clip01 = lambda x: float(np.clip(x, 0, 1)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class S(TimedScene):
    """self.on("c1", "minus") waits until a word is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.4): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def close(self, end, t=.35):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(20)
def src(s): return cite(s).set_z_index(20)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]
def pop(m, s=1.15, t=.45): return m.animate(rate_func=there_and_back, run_time=t).scale(s)
def redraw(f): return always_redraw(f)
def plate(s, x, y, size=28, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .16, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color=DARK, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(12)
def cross(x, y, r=.4, w=10): return VGroup(*[Line(A(x - r, y - s * r), A(x + r, y + s * r), color=WRONG, stroke_width=w) for s in (1, -1)]).set_z_index(14)


# ---------------------------------------------------------------- painting
class Painted(ImageMobject):
    def __init__(self, fn, z=-5, live=False, **v):
        v = dict(a=1., **v) if "a" not in v else v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not (self.live and self["a"] > .003): return self
        self.last = now; al = clip01(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        self.pixel_array = self.paint(al); return self
    def paint(self, al):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); return out


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip01(a))
def stroke(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def shine(c, pts, w, color, a=1.): stroke(c, pts, w * 5, color, .07 * a); stroke(c, pts, w * 2.6, color, .13 * a); stroke(c, pts, w, color, a)
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def light(c, x, y, r, color, a=1.): [disc(c, x, y, r * k, color, a * .05) for k in (3.4, 2.7, 2.1, 1.6)]; disc(c, x, y, r, color, a)
def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)): c.arc(cx, cy, r, a * np.pi, (a + .5) * np.pi)
    c.close_path()
def box(c, x, y, w, h, r, fill, edge=None, a=1., lw=.02):
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill_preserve() if edge else c.fill()
    if edge: ink(c, edge, a); c.set_line_width(lw); c.stroke()
def dashes(c, a, b, w, color, o=1., on=.12, off=.1): ink(c, color, o); c.set_line_width(w); c.set_dash([on, off]); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke(); c.set_dash([])


# ---------------------------------------------------------------- pages, always as bars
def bars(seed, n=9):
    """The words of a page, as (row, start, width), one bar for a word."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        x, stop = 0., 1. if i < n - 1 else r.uniform(.4, .8)
        while x < stop - .05: w = min(r.uniform(.06, .20), stop - x); out.append((i, x, w)); x += w + .035
    return out


def page(c, x, y, w, h, seed, a=1., n=9, paper=LEAF, color="#4A4B52", lit=0., upto=1., wrong=(), title=True):
    """A page whose lower left corner is x, y. lit: how gold it is; upto: how much of it is written."""
    if a < .004: return
    rect(c, x + .02 * w, y - .025 * h, w, h, "#000000", .35 * a); rect(c, x, y, w, h, rgb(paper) * (1 - lit) + rgb(GOLD) * lit, a); m = .1 * w; top = y + h * (.90 if not title else .80); gap = (top - y - .05 * h) / n; q = bars(seed, n)
    if title: rect(c, x + m, y + h * .87, w * .5, h * .045, color, .9 * a)
    for k, (i, u, v) in enumerate(q[:int(np.ceil(len(q) * upto))]): rect(c, x + m + u * (w - 2 * m), top - (i + .72) * gap, v * (w - 2 * m), gap * .42, WRONG if k in wrong else color, a * (1 if k in wrong else .78))


def brick(c, x, y, w, h, a=1.): box(c, x - w / 2, y, w, h * .86, min(.05, h * .3), GOLD, None, a); rect(c, x - w / 2 + .04 * w, y + .04 * h, w * .92, h * .16, "#B98A2E", .55 * a)


# ---------------------------------------------------------------- the day, its curve and its sliders
D = read("day.json"); TT, YY = np.array(D["t"]) * 24, np.array(D["y"]); SIZES = D["sizes"]; HOURS = np.linspace(0, 24, 401); CURVES = np.array(D["curves"]); SL = np.zeros((len(SIZES), 500))
for _k, _s in enumerate(D["sliders"]): SL[_k, :len(_s)] = _s
AGREE, YA = np.array(D["agree"]["curve"]), np.array(D["agree"]["y"]); SA = np.r_[D["agree"]["sliders"], np.zeros(480)]; PAIR = D["pair"]; at_size = lambda p: float(SIZES.index(p)); LIMIT = 20.


def slider_row(c, y, vals, count, x0=-6.3, x1=6.3, h=.54, a=1., gap=.62, color=GOLD):
    """A row of sliders whose knobs sit at vals (cut off at the ends). count may be a fraction while a new one arrives."""
    n = int(np.ceil(count - 1e-6)); g = min(gap, (x1 - x0) / max(count, 1)); s = (x0 + x1) / 2 - g * count / 2; r = min(.105, g * .36); lw = min(.035, g * .3)
    for k in range(n):
        X = s + g * (k + .5); o = a * clip01(count - k)
        if g > .055: stroke(c, [(X, y - h), (X, y + h)], lw, "#3B4256", o)
        v = np.clip(vals[k] / LIMIT, -1, 1) * h
        if g > .055: stroke(c, [(X, y), (X, y + v)], lw * 1.3, color, .55 * o); disc(c, X, y + v, r, color, o)
        else: rect(c, X - g * .36, y + min(v, 0) - .012, g * .72, abs(v) + .024, color, o)
    stroke(c, [(s, y), (s + g * count, y)], .008, "#5B6480", .7 * a)


class Day(Painted):
    """p: place in SIZES; agree: 1 when the two close readings agree; t0, t1, y0, y1: the part of the day in view; l, r, b, h: where on the screen; row: light of the sliders."""
    def __init__(self, p=5, z=-5, **k):
        v = dict(p=at_size(p) if p else 0., agree=0., t0=0., t1=24., y0=0., y1=32., l=-6.3, r=6.3, b=-1.45, h=5., row=1., curve=1., dots=20., ghost=0., grid=1., rowy=-2.68, haze=0., thin=1.); v.update(k); super().__init__(self.fn_, z, **v)
    def at(self, t, y): return A(self["l"] + (t - self["t0"]) / (self["t1"] - self["t0"]) * (self["r"] - self["l"]), self["b"] + (y - self["y0"]) / (self["y1"] - self["y0"]) * self["h"])
    @staticmethod
    def state(p, agree=0.):
        i = int(min(np.floor(p), len(SIZES) - 1)); j = min(i + 1, len(SIZES) - 1); f = float(ease(0, 1, p - i)); cu, sl, n = mix(CURVES[i], CURVES[j], f), mix(SL[i], SL[j], f), mix(SIZES[i], SIZES[j], f); return mix(cu, AGREE, agree), mix(sl, SA, agree), n
    def fn_(self, m, c, v):
        X = lambda t: v["l"] + (t - v["t0"]) / (v["t1"] - v["t0"]) * (v["r"] - v["l"]); Y = lambda y: v["b"] + (y - v["y0"]) / (v["y1"] - v["y0"]) * v["h"]; cu, sl, n = Day.state(v["p"], v["agree"]); g = v["grid"]
        if g > .01:
            for q in (0, 10, 20, 30):
                if v["y0"] <= q <= v["y1"]: stroke(c, [(v["l"], Y(q)), (v["r"], Y(q))], .012, "#2E3446", g)
            for q in range(0, 25, 6):
                if v["t0"] <= q <= v["t1"]: stroke(c, [(X(q), v["b"]), (X(q), v["b"] + v["h"])], .012, "#262B3A", g)
        c.save(); c.rectangle(v["l"] - .05, v["b"] - .6, v["r"] - v["l"] + .1, 9); c.clip()
        if v["ghost"] > .01:
            for k in range(1, int(np.ceil(n))): q = sl[k] / k * np.cos(np.pi * k * HOURS / 24); stroke(c, list(zip(X(HOURS), Y(5 + q * .55 + 0 * k)))[::3], .022, SOFT, .42 * v["ghost"] * clip01(n - k))
        w = .055 * v["thin"]; pts = list(zip(X(HOURS), Y(cu)))
        if v["curve"] > .01: k = max(2, int(len(pts) * min(1, v["curve"]))); shine(c, pts[:k], w, GOLD)
        c.restore(); ys = mix(YY, YA, v["agree"])
        for k in range(20):
            o = clip01(v["dots"] - k); q = X(TT[k])
            if o > 0 and v["l"] - .1 <= q <= v["r"] + .1: light(c, q, Y(ys[k]) + (1 - o) * .5, .085 * v["thin"] * (2.2 if v["t1"] - v["t0"] < 5 else 1), INK, o)
        if v["row"] > .01: slider_row(c, v["rowy"], sl, n, a=v["row"])
    def marks(self):
        """Names of the hours and degrees, for the whole day."""
        return VGroup(*[label(s, self.at(q, 0)[0], self["b"] - .32, 19, DIM) for q, s in ((0, "midnight"), (6, "6:00"), (12, "noon"), (18, "18:00"), (24, "midnight"))], *[left_of(f"{q}°", self["l"] + .06, self.at(0, q)[1] + .07, 19, DIM) for q in (10, 20, 30) if self["y0"] < q < self["y1"]])


# ---------------------------------------------------------------- the hill
DD = read("double_descent.json"); HX, HY = np.array(DD["waves"], float), np.array(DD["unseen"][1]); off_by = lambda n: float(np.interp(np.log10(n), np.log10(HX), HY))
_fine = np.unique(np.r_[np.linspace(0, np.log10(500), 260), np.log10(HX)]); FX, FY = _fine, np.interp(_fine, np.log10(HX), HY)


class Hill(Painted):
    """The median error against the number of sliders, on a stretched scale. lo, hi: the part of it in view, in powers of ten; upto: how much of the line is drawn; dot: light of the marker at n (a power of ten too)."""
    def __init__(self, z=-5, **k):
        v = dict(lo=-.08, hi=2.78, l=-6.2, r=6.3, b=-2.55, h=5.6, top=9., upto=2.7, n=0., dot=0., line=1., promise=0., stop=0., dim=0.); v.update(k); super().__init__(self.fn_, z, **v)
    def x(self, lg): return self["l"] + (lg - self["lo"]) / (self["hi"] - self["lo"]) * (self["r"] - self["l"])
    def y(self, e): return self["b"] + e / self["top"] * self["h"]
    def on(self, n, dy=0.): return A(self.x(np.log10(n)), self.y(off_by(n)) + dy)
    def fn_(self, m, c, v):
        X = lambda lg: v["l"] + (lg - v["lo"]) / (v["hi"] - v["lo"]) * (v["r"] - v["l"]); Y = lambda e: v["b"] + e / v["top"] * v["h"]
        for e in (2, 4, 6, 8): stroke(c, [(v["l"], Y(e)), (v["r"], Y(e))], .010, "#2A3040")
        stroke(c, [(v["l"], v["b"]), (v["r"], v["b"])], .025, "#7C8496"); k = FX <= v["upto"]; pts = list(zip(X(FX[k]), Y(FY[k]))); pts += [(X(v["upto"]), Y(np.interp(v["upto"], FX, FY)))]; c.save(); c.rectangle(v["l"] - .08, -4, v["r"] - v["l"] + .2, 8); c.clip()
        if v["upto"] > 0 and v["line"] > .01: c.move_to(pts[0][0], v["b"]); [c.line_to(*q) for q in pts]; c.line_to(pts[-1][0], v["b"]); c.close_path(); ink(c, GOLD, .07 * v["line"]); c.fill(); shine(c, pts, .06, GOLD, v["line"] * (1 - .5 * v["dim"]))
        if v["promise"] > .01: u = np.linspace(np.log10(17), np.log10(17) + (np.log10(60) - np.log10(17)) * v["promise"], 40); e = 1.86 + 7.3 * ((u - u[0]) / (np.log10(60) - np.log10(17))) ** 1.25; c.set_dash([.14, .13]); stroke(c, list(zip(X(u), Y(e))), .045, WRONG); c.set_dash([])
        c.restore()
        if v["stop"] > .01: q = X(np.log10(5)); dashes(c, (q, v["b"]), (q, Y(8.6)), .03, INK, .8 * v["stop"])
        if v["dot"] > .01: light(c, X(v["n"]), Y(np.interp(v["n"], FX, FY)), .13, INK, v["dot"])
    def ticks(self, ns=(1, 5, 20, 100, 500), names=None, size=22, y=-.36, color=SOFT): return VGroup(*[label((names or {}).get(n, str(n)), self.x(np.log10(n)), self["b"] + y, size, color) for n in ns])
    def degrees(self): return VGroup(*[left_of(f"{e}°", self["l"] - .02, self.y(e) + .07, 20, DIM) for e in (2, 4, 6, 8)])


# ---------------------------------------------------------------- weights
class Wall(ImageMobject):
    """A wall of weights, as in 3.6."""
    def __init__(self, x, y, w, h, cell=.125, seed=1, level=1.):
        self.v = dict(level=ValueTracker(level)); self.px = config.pixel_height / 8; self.W, self.H = int(w * self.px), int(h * self.px); r = np.random.default_rng(seed); n, m = int(round(h / cell)), int(round(w / cell)); z = r.beta(1.3, 2.6, (n, m)); self.last = None
        ey, ex = (np.arange(self.H) + .5) / self.H * n, (np.arange(self.W) + .5) / self.W * m; iy, ix = ey.astype(int), ex.astype(int); fy, fx = np.abs(ey - iy - .5), np.abs(ex - ix - .5); self.g = (.16 + .80 * z)[np.ix_(iy, ix)] * (np.clip((.36 - fy) * 9 + .5, 0, 1)[:, None] * np.clip((.36 - fx) * 9 + .5, 0, 1)[None])
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.set_z_index(-4); self.fresh(); self.add_updater(lambda q, dt: q.fresh())
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def fresh(self):
        lv = self.v["level"].get_value()
        if lv == self.last: return self
        self.last = lv; out = np.empty((self.H, self.W, 4), np.uint8); out[..., :3] = rgb("#DDE3F0") * 255; out[..., 3] = self.g * 255 * np.clip(lv, 0, 1); self.pixel_array = out; return self


def tower(x, y, n, w=1., h=1., color="#7C8496", fill="#1C202C", gap=.18, sw=3): p = h / n; return VGroup(*[RoundedRectangle(width=w, height=p * (1 - gap), corner_radius=min(.12, p * .25, w * .2), stroke_color=color, stroke_width=sw, fill_color=fill, fill_opacity=1).move_to([x, y - h / 2 + (k + .5) * p, 0]) for k in range(n)])


# ---------------------------------------------------------------- the library
class Library(Painted):
    """Everything the model has read, as spines. At zoom 1 the frame holds 120 million; the lit patch is what fits, one in 238.
    zoom is a power of ten. more: a second patch, one in 54; one: light of a single spine; lit: light of the patch; rest: light of everything else."""
    PW, PH, NC, NR = .93, .5138, 2312, 218; CW, CH = PW / NC, PH / NR
    LUT = np.random.default_rng(5).random(65536).astype(np.float32)
    def __init__(self, z=-5, **k):
        v = dict(zoom=0., cx=0., cy=0., lit=1., rest=1., more=0., one=0., gold=1.); v.update(k); super().__init__(None, z, **v)
    def at(self, x, y): z = 10 ** self["zoom"]; return A((x - self["cx"]) * z, (y - self["cy"]) * z)
    def paint(self, al):
        v = {k: t.get_value() for k, t in self.v.items()}; z = 10 ** v["zoom"]; out = np.empty((self.H, self.W, 4), np.uint8); X = v["cx"] + ((np.arange(self.W) + .5) / self.px - self.W / self.px / 2) / z; Y = v["cy"] + (4 - (np.arange(self.H) + .5) / self.px) / z
        need = max(0., np.log2(5.0 * 1080 / self.H * (self.H / 1080) / (self.CW * z * self.px))); k0 = int(np.floor(need)); f = float(ease(.0, 1., need - k0)); G, P = rgb(GOLD).astype(np.float32), rgb("#8E97AD").astype(np.float32); one = 1 / (z * self.px)
        inx = lambda s: np.clip((self.PW * s / 2 - np.abs(X)) / one + .5, 0, 1).astype(np.float32); iny = lambda s: np.clip((self.PH * s / 2 - np.abs(Y)) / one + .5, 0, 1).astype(np.float32); big = np.sqrt(238 / 54)
        def level(k):
            w, h = self.CW * 2 ** k, self.CH * 2 ** k; u, t = X / w + .5 * (k == 0), Y / h + .5 * (k == 0); i, j = np.floor(u).astype(np.int64), np.floor(t).astype(np.int64); fu, ft = (u - i).astype(np.float32), (t - j).astype(np.float32); e, g = one / w, one / h
            ex = np.clip((np.minimum(fu, 1 - fu) - .07) / max(e, .04) + .5, 0, 1); ey = np.clip((np.minimum(ft, 1 - ft) - .05) / max(g, .02) + .5, 0, 1); band = (np.clip(1 - np.abs(ft - .78) / .035, 0, 1) + np.clip(1 - np.abs(ft - .24) / .03, 0, 1)); return i * 73856093 + 977 * k, j * 19349663, ex, ey, band
        L = [level(k0), level(k0 + 1)] if f > .002 else [level(k0)]; wt = [1 - f, f]; ix, iy = inx(1.), iny(1.); bx, by = inx(big), iny(big)
        def strip(s):
            q = slice(s, s + 40); a = 0.
            for (hi, hj, ex, ey, band), w in zip(L, wt if len(L) > 1 else [1.]):
                r = self.LUT[(hi[None] ^ hj[q, None]) & 65535]; a = a + w * (.20 + .62 * r) * ex[None] * ey[q, None] * (1 - .35 * band[q, None] * (r > .4))
            inside = iy[q, None] * ix[None]; second = by[q, None] * bx[None] * (1 - inside); lum = a * (.62 * v["rest"] * (1 - inside) + (1 - .72 * v["one"]) * (.25 * (1 - v["lit"]) + 1.25 * v["lit"]) * inside + .55 * v["more"] * second); g = (inside * v["gold"] * v["lit"] + second * .55 * v["more"])[..., None]; col = P * (1 - g) + G * g; o = np.empty(lum.shape + (4,), np.float32); o[..., :3] = np.clip(rgb(BG) + (col - rgb(BG)) * np.clip(lum, 0, 1)[..., None] * 1.0, 0, 1) * 255; o[..., 3] = 255 * al
            if v["one"] > .01:
                w = max(self.CW * .43, 1.6 * one); h = max(self.CH * .45, 3.2 * one); m = np.clip((w - np.abs(X)) / one + .5, 0, 1)[None] * np.clip((h - np.abs(Y[q])) / one + .5, 0, 1)[:, None]; halo = np.exp(-(np.maximum(np.abs(X) - w, 0)[None] ** 2 + np.maximum(np.abs(Y[q]) - h, 0)[:, None] ** 2) / (.16 / z) ** 2) * .45; n = (np.maximum(m, halo) * v["one"])[..., None]; o[..., :3] = o[..., :3] * (1 - n) + 255 * rgb("#FFF2B8") * n
            out[q] = o
        list(TEAM.map(strip, range(0, self.H, 40))); return out


# ---------------------------------------------------------------- what was read off the papers' figures
CAR = read("recited_by_copies.json"); FIT = read("fits_or_not.json")
