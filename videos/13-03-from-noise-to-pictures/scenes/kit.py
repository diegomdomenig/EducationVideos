"""Pieces shared by the scenes of 13.3, painted on the Canvas and Pen of 4.4 (camera pen, plates and handwriting from 12.5). Only words are Manim text.

    Meadow       one steep slope in daylight, seen through a camera. Its grass leans with the wind that wind(x, y, t) gives
    seeds        thousands of dandelion seeds, painted as one array image with a glow that stays the same size on the screen
    daisy, funnel, streamer, card, girl, dog, scarecrow, face, book, fox
Gold is the seeds and the average arrow. All of it is our drawing; the paths and the scarecrows come from data/*.npz (experiments/).
"""
import math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
C |= {k: rgb(v) for k, v in dict(skyt="#F4EAD2", skyb="#FFF9EA", far="#B9C89A", grass="#7FAE55", grassd="#4F8240", grassl="#B4D478", grassk="#38632F", inkd="#26301E", paper="#FBF5E4", seam="#B9A57E", wood="#A8794C", woodd="#6F4A2E", woodl="#CDA173",
    seed="#FFD968", seedo="#C98A1E", seedl="#FFF1B8", petal="#FFFDF4", petald="#DDE2CB", yolk="#F0A63C", poppy="#D9583F", poppyd="#9E3526", skin="#EFC29A", hair="#7A4630", dress="#C8573E", dressd="#9A3E2E", rustdog="#B4683C", rustd="#7F4527", cream="#F6E6C6", brass="#D9A850", brassd="#8A6234", trace="#FFC533", fox="#D9743A", foxd="#A5522A", plum="#86548E", teal="#36807A").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1)); clip1 = lambda x: float(np.clip(x, 0, 1))
TRACE = "#FFC533"; DARK = "#26301E"


class Sc(chefkit.Sc):
    hour = 1.
    def setup(self): super().setup(); HOUR[0] = self.hour
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.35):
        """The old words leave first, then the new picture comes over the old one, so that the screen is never empty."""
        ws = [m for m in self.mobjects if not isinstance(m, (Canvas, ValueTracker))]
        if ws: self.drop(*ws, t=.2)
        old = [m for m in self.mobjects if isinstance(m, Canvas)]; self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); canvas.set_z_index(-4); self.play(canvas.come(t), run_time=t); self.remove(*old); canvas.set_z_index(-5)
        if ins: self.play(*[FadeIn(m) for m in ins], run_time=.25)
    def drop(self, *ms, t=.25): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def pop(self, *ms, t=.3): self.play(*[FadeIn(m, scale=.94) for m in ms], run_time=t)
    def hold(self, end, *ms, t=.25):
        """The last picture stays, and the next scene starts by covering it. Only these words leave."""
        self.until(end - t - .05); ms and self.drop(*ms, t=t); self.until(end)


def plate(s, x, y, size=34, color=INK, weight="SEMIBOLD"):
    t = label(s, x, y - .0034 * size, size, color, weight); return VGroup(RoundedRectangle(width=t.width + .46, height=size * .0215 + .16, corner_radius=.12, stroke_width=0, fill_color="#24301C", fill_opacity=.90).move_to([x, y, 0]), t).set_z_index(8)
def foot(s, x, right):
    q = words(s, 25, "#F3E8DC").move_to([x, -3.42, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .28, height=.48, corner_radius=.09, stroke_width=0, fill_color="#24301C", fill_opacity=.86).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.45, True)
def tag(s="illustration", x=-6.45): return foot(s, x, False)
def bump(q, s=1.1, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def dark(s, x, y, size, color=DARK, weight="SEMIBOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def note(rows, x, y, size=38, gap=.62, color=DARK, weight="SEMIBOLD"):
    """Printed words on a slip of paper, centred."""
    g = VGroup(*[label(s, x, y + ((len(rows) - 1) / 2 - k) * gap - size * .0050, size, color, weight) for k, s in enumerate(rows)]); W = g.width + .8; H = (len(rows) - 1) * gap + size * .0165 + .46
    return VGroup(RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_width=0, fill_color="#24301C", fill_opacity=.35).move_to([x + .07, y - .08, 0]), RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_color="#B9A57E", stroke_width=2.4, fill_color="#FBF5E4", fill_opacity=1).move_to([x, y, 0]), g).set_z_index(8)


# ------------------------------------------------------------------ a pen seen through a camera
class Eye:
    """A pen whose picture is shifted and enlarged: (cx, cy) lands on (ox, oy), z times as large."""
    def __init__(self, g, cx=0., cy=0., z=1., ox=0., oy=0.): self.g, self.cx, self.cy, self.z, self.ox, self.oy = g, cx, cy, z, ox, oy; self.s = g.s
    def P(self, pts): return [((x - self.cx) * self.z + self.ox, (y - self.cy) * self.z + self.oy) for x, y in pts]
    def poly(self, pts, col, a=1., lamp=0., close=True): self.g.poly(self.P(pts), col, a, lamp, close)
    def line(self, pts, col, w=.03, a=1., lamp=0., close=False, dash=None): self.g.line(self.P(pts), col, w * self.z, a, lamp, close, [d * self.z for d in dash] if dash else None)
    def rect(self, x0, y0, x1, y1, col, a=1., lamp=0., r=.06, edge=None, w=.02, ea=1.): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.rect(X0, Y0, X1, Y1, col, a, lamp, r * self.z, edge, w * self.z, ea)
    def disc(self, x, y, r, col, a=1., lamp=0., ring=0.): (X, Y), = self.P([(x, y)]); self.g.disc(X, Y, r * self.z, col, a, lamp, ring * self.z)
    def shade(self, pts, x0, y0, x1, y1, col, a0, a1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.shade(self.P(pts), X0, Y0, X1, Y1, col, a0, a1)
    def tiles(self, col, box, gap=.16, a=1., lamp=0.): (X0, Y0), (X1, Y1) = self.P([box[:2], box[2:]]); self.g.tiles(col, (X0, Y0, X1, Y1), gap, a, lamp)
    def round(self, x, y, r): (X, Y), = self.P([(x, y)]); return self.g.round(X, Y, r * self.z)


class _Round:
    """Everything painted inside the with-block stays within a circle."""
    def __init__(self, g, x, y, r): self.g, self.q = g, (x, y, r)
    def __enter__(self):
        x, y, r = self.q
        for c in (self.g.c, self.g.l): c.save(); c.new_path(); c.arc(self.g.X(x), self.g.Y(y), r * self.g.s, 0, 7); c.clip()
    def __exit__(self, *_): [c.restore() for c in (self.g.c, self.g.l)]
Pen.round = lambda self, x, y, r: _Round(self, x, y, r)
oval = lambda x, y, rx, ry, n=36, a0=0., a1=2 * math.pi: [(x + rx * math.cos(q), y + ry * math.sin(q)) for q in np.linspace(a0, a1, n)]



# ------------------------------------------------------------------ handwriting
_arc = lambda cx, cy, rx, ry, a, b, n=16: [(cx + rx * math.cos(math.radians(q)), cy + ry * math.sin(math.radians(q))) for q in np.linspace(a, b, n)]
DIGIT = {"0": [_arc(.3, .5, .26, .48, 90, 450, 22)], "1": [[(.12, .76), (.36, 1), (.36, 0)]], "2": [_arc(.3, .72, .25, .27, 165, -38) + [(.05, 0), (.58, 0)]], "3": [_arc(.28, .75, .23, .24, 150, -88) + _arc(.28, .26, .27, .26, 88, -150)], "4": [[(.42, 0), (.42, 1), (.02, .32), (.6, .32)]],
         "5": [[(.54, 1), (.13, 1), (.08, .56)] + _arc(.28, .32, .27, .31, 128, -150)], "6": [[(.48, .98), (.24, .76), (.09, .46)] + _arc(.3, .28, .25, .28, 160, -200, 22)], "7": [[(.03, 1), (.57, 1), (.22, 0)]], "8": [_arc(.3, .75, .21, .24, 270, -90, 20) + _arc(.3, .26, .26, .26, 90, -270, 20)], "9": [_arc(.3, .72, .25, .27, 0, -360, 20) + [(.54, .5), (.46, .25), (.3, 0)]], "-": [[(.1, .45), (.5, .45)]], "+": [[(.05, .45), (.55, .45)], [(.3, .2), (.3, .7)]], "=": [[(.05, .6), (.55, .6)], [(.05, .3), (.55, .3)]], "?": [_arc(.3, .74, .24, .25, 165, -60) + [(.3, .42), (.3, .28)], [(.3, .04), (.3, .0)]]}


def num(g, s, x, y, h, col=None, w=None, a=1., th=0., lamp=0.):
    """A handwritten number, centred at (x, y), h high."""
    col = C["inkd"] if col is None else col; s = str(s); W = len(s) * .74 - .14; co, si = math.cos(th), math.sin(th)
    for i, ch in enumerate(s):
        for st in DIGIT.get(ch, []): p = [((u + i * .74 - W / 2) * h, (v - .5) * h) for u, v in st]; g.line([(x + u * co - v * si, y + u * si + v * co) for u, v in p], col, w or .11 * h, a, lamp)


def arrow(g, x0, y0, x1, y1, col, w=.09, a=1., lamp=0.):
    L = math.hypot(x1 - x0, y1 - y0)
    if L < .06: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L; h = min(.55 * L, 3.6 * w); bx, by = x1 - ux * h, y1 - uy * h; g.line([(x0, y0), (bx, by)], C["inkd"], w * 1.9, .62 * a); g.line([(x0, y0), (bx, by)], col, w, a, lamp); g.poly([(x1, y1), (bx - uy * h * .52, by + ux * h * .52), (bx + uy * h * .52, by - ux * h * .52)], col, a, lamp)

# ------------------------------------------------------------------ the wind, as in experiments/wind.py
Z = np.load(DATA / "paths.npz"); DAISY, CURVE = Z["daisies"].astype(float), Z["curve"].astype(float); PATH = {k: Z[k].astype(np.float32) for k in ("exact", "blur1", "blur4")}; GAP = .133
def target(x, t, D=DAISY):
    t = min(t, .985); l = (t * (x @ D.T) - t * t * (D ** 2).sum(1) / 2) / (1 - t) ** 2; l -= l.max(1, keepdims=True); w = np.exp(l); return (w / w.sum(1, keepdims=True)) @ D
def at_time(kind, t):
    """Where all the seeds are at moment t of the trip."""
    p = PATH[kind]; k = clip1(t) * (len(p) - 1); i = min(int(k), len(p) - 2); return p[i] + (p[i + 1] - p[i]) * (k - i)


# ------------------------------------------------------------------ the meadow
SX, SY = 2.62, 1.62          # one step of the calculation on the screen: the slope is seen a little from below, so a circle looks wide
_r = np.random.default_rng(33); _n = gaussian_filter(_r.normal(0, 1, (256, 256)), 9, mode="wrap"); _n /= abs(_n).max(); _m = gaussian_filter(_r.normal(0, 1, (256, 256)), 3, mode="wrap"); _m /= abs(_m).max()
SPREAD = np.clip(np.random.default_rng(7).normal(0, 1, (4000, 2)), -2.3, 2.3).astype(np.float32); JIT = np.clip(_r.normal(0, .8, (4000, 2)), -1.4, 1.4).astype(np.float32); PHASE = _r.random((64, 64)); PHASE2 = _r.random((64, 64)); POPPY = _r.random((64, 64))


HOUR = [1.]; NOW = {}
_L = dict(skyt=("#8FB4D6", "#5FA9DD", "#9B8FBE"), skyb=("#FBE3D2", "#E9F5F3", "#FFC97A"), hill=("#9FB9C0", "#9CC08E", "#C08E62"), cloud=("#FFF1EA", "#FFFFFF", "#FFC08A"), haze=("#DCE6E2", "#D6E6B0", "#FFCF82"), sun=("#FFF3D8", "#FFFFFF", "#FFE9A8"))
_G = dict(gain=((.74, .90, 1.06), (1.04, 1.03, .92), (1.32, .90, .52)), long=(.65, 0., 1.), mist=(.62, .22, .42), sx=(-4.7, 1., 4.6), sy=(1.45, 9., .75), dx=(1.7, .22, -2.7), dy=(-.10, -.10, -.07))
def daylight(h):
    """The one light of the film. h: 0 early morning, 1 noon, 2 golden evening. Colours of the sky, the tint of the grass, and how far shadows (dx, dy per height) reach."""
    h = float(np.clip(h, 0, 2)); i = min(int(h), 1); f = h - i; mix = lambda a: np.asarray(a[i], float) + (np.asarray(a[i + 1], float) - np.asarray(a[i], float)) * f
    return {k: mix([rgb(c) for c in q]) for k, q in _L.items()} | {k: mix(q) for k, q in _G.items()}
def cast(g, x, y, w, h, a=1.):
    """The shadow of something w wide and h high that stands at (x, y)."""
    if not NOW: return
    X, Y = x + NOW["dx"] * h, y + NOW["dy"] * h; n = 9; L = math.hypot(X - x, Y - y) + 1e-6; q = [(x + (X - x) * k / n, y + (Y - y) * k / n, w * (.55 - .22 * k / n)) for k in range(n + 1)]
    ex, ey = -(Y - y) / L, (X - x) / L; ey = .55 * ey; ex = ex if abs(ex) > .3 else math.copysign(.3, ex or 1); g.poly([(u + ex * m, b + ey * m) for u, b, m in q] + [(u - ex * m, b - ey * m) for u, b, m in q[::-1]], C["inkd"], .26 * a)


YB, NEARK = -4., .078
class Meadow(Canvas):
    """cx, cy, z: the camera, in the numbers of the calculation. ang: 0 straight above, like a map; 1 from the foot of the hill, with horizon and sky. hour: the light, if not the scene's own.
    lean: how strongly the grass follows wind(); gust: the plain breeze. top: where the slope ends."""
    base = dict(cx=0., cy=0., z=1., lean=0., gust=1., top=2.32, dim=0., ang=0., hour=-1., front=1.)
    def Q(self, X, Y, v=None):
        """From a place on the map to a place on the screen, however the camera is tilted."""
        v = v or self; e = v["ang"]; X, Y = np.asarray(X, float), np.asarray(Y, float)
        if e < .001: return X, Y
        u = Y - YB; d = 1 + NEARK * e * np.maximum(u, -3); return X / d, YB + u * (1 - .02 * e) / d
    def far(self, Y, v): return 1 + NEARK * v["ang"] * np.maximum(np.asarray(Y, float) - YB, -3)
    def P(self, x, y, v=None): v = v or self; return self.Q((np.asarray(x) - v["cx"]) * SX * v["z"], (np.asarray(y) - v["cy"]) * SY * v["z"], v)
    def crest(self, x, v): return v["top"] + v["ang"] * (.10 * np.sin(x * .9 + .6) + .02 * np.sin(x * 3.1) - .030 * x ** 2)
    def wind(self, x, y, v): return np.zeros_like(x), np.zeros_like(y)
    def ground(self, g, v, t):
        z = v["z"]; e = v["ang"]; h, w = g.h // 4, g.w // 4; X = ((np.arange(w) + .5) / w * W_ - W_ / 2)[None]; Y = (H_ / 2 - (np.arange(h) + .5) / h * H_)[:, None]; o = Y - YB; u = o / np.maximum((1 - .02 * e) - NEARK * e * o, .12); u = np.minimum(u, 14.); d = 1 + NEARK * e * u; wx = X * d / (SX * z) + v["cx"]; wy = (u + YB) / (SY * z) + v["cy"] + 0 * wx
        def tex(n, a, b): i = np.floor(a).astype(int); p = a - i; j = np.floor(b).astype(int); q = b - j; f = lambda dj, di: n[(j + dj) % 256, (i + di) % 256]; return (f(0, 0) * (1 - p) + f(0, 1) * p) * (1 - q) + (f(1, 0) * (1 - p) + f(1, 1) * p) * q
        L = NOW; k = tex(_n, wx * 22, wy * 22) * .8 + tex(_m, wx * 22, wy * 22) * .25; s = gustwave(X, Y, t) * .16 * v["gust"]; b = .50 + .55 * k + s + .030 * Y * (1 - e) - .72 * float(L["long"]) * np.clip(tex(_n, wx * 4 + 3, wy * 30 + wx * 6) * 2.2 - .05, 0, 1) * np.clip(1.25 - .1 * Y, .5, 1); b = np.clip(b, 0, 1)[..., None]
        c = np.where(b < .5, C["grassd"] + (C["grass"] - C["grassd"]) * b * 2, C["grass"] + (C["grassl"] - C["grass"]) * (b * 2 - 1)) * L["gain"]; m = (e * float(L["mist"]) * np.clip((o - 1.2) / 3.6, 0, 1) ** 1.6)[..., None]; c = c + (L["haze"] - c) * m
        sx, sy = float(L["sx"]), 3.4; glow = float(L["long"]) * np.exp(-((X - sx) ** 2 / 26 + (Y - sy) ** 2 / 14))[..., None]; c = c + (L["haze"] - c) * .34 * glow
        im = Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).resize((g.w, g.h), Image.BICUBIC); g.surf.flush(); g.buf[..., 2::-1] = np.asarray(im); g.surf.mark_dirty()
    def tufts(self, g, v, t):
        """Grass whose spacing on the screen stays much the same at every zoom: two octaves fade into each other."""
        z = v["z"]; o = math.log2(z); lo = math.floor(o)
        for oc, al in ((lo, 1.), (lo + 1, (o - lo) ** 1.0)):
            if al < .04: continue
            f = 2. ** oc; dx, dy = .155 / f, .175 / f; wd = 1 + .62 * v["ang"]; up_ = 4.2 + 1.6 * v["ang"]; i0, i1 = math.floor((-7.4 * wd / (SX * z) + v["cx"]) / dx), math.ceil((7.4 * wd / (SX * z) + v["cx"]) / dx); j0, j1 = math.floor((-4.5 / (SY * z) + v["cy"]) / dy), math.ceil((up_ / (SY * z) + v["cy"]) / dy)
            i, j = np.meshgrid(np.arange(i0, i1 + 1), np.arange(j0, j1 + 1)); i, j = i.ravel(), j.ravel(); keep = ~((oc > lo) & (i % 2 == 0) & (j % 2 == 0)); i, j = i[keep], j[keep]; a, b = PHASE[j % 64, i % 64], PHASE2[(j + 7 * oc) % 64, i % 64]
            x, y = (i + .9 * (a - .5) + .5 * (j % 2)) * dx, (j + .9 * (b - .5)) * dy; ok = y < self.crest(x, v) - .02; x, y, a, b = x[ok], y[ok], a[ok], b[ok]; X, Y = self.P(x, y, v); ok = abs(X) < 7.5; x, y, a, b, X, Y = (q[ok] for q in (x, y, a, b, X, Y)); de = self.far((y - v["cy"]) * SY * z, v); s = np.sqrt(z / f) * (.75 + .5 * b) / de ** .9 * (1 + .25 * v["ang"])
            ln = v["lean"]; U, V = (self.wind(x, y, v) if ln > .01 else (0 * x, 0 * y)); m = np.hypot(U * SX, V * SY) + 1e-9; q = np.tanh(m * .55) * ln; ux, uy = U * SX / m * q, V * SY / m * q
            sway = (.20 * np.sin(t * 1.9 + X * .8 + a * 6) + .42 * gustwave(X, Y, t)) * v["gust"] * (1 - .75 * ln); lx = (.36 * ux + .20 * sway) * s; ly = (.36 * uy + .05) * s; up = .26 * s * (1 - .55 * q); light = np.clip(.45 + .5 * (b - .5) + .30 * gustwave(X, Y, t) * v["gust"] + .35 * q, 0, .999)
            for n in range(6):
                k = np.flatnonzero((light * 6).astype(int) == n)
                if not len(k): continue
                col = mixc(C["grassk"], C["grass"], n / 2.2) if n < 2.2 else mixc(C["grass"], C["grassl"] * 1.06, (n - 2) / 3); col = np.clip(col * NOW["gain"], 0, 1); c = g.c; c.new_path()
                for q_ in k:
                    for e in (-.055, 0., .055): x0, y0 = X[q_] + e * s[q_] * 1.3, Y[q_] - .10; x1, y1 = x0 + lx[q_] + e * .9, y0 + up[q_] * (1 - 3 * abs(e)) + ly[q_]; c.move_to(g.X(x0), g.Y(y0)); c.curve_to(g.X(x0), g.Y(y0 + .5 * up[q_]), g.X(x0 + .35 * lx[q_]), g.Y(y0 + .8 * (y1 - y0)), g.X(x1), g.Y(y1))
                c.set_line_width(.040 * g.s); c.set_source_rgba(*map(float, np.clip(col, 0, 1)), .85 * al); c.stroke()
    def flowers(self, g, v, t):
        """Poppies, away from the middle so that they never look like daisies on the spiral."""
        z = v["z"]
        for k in range(46):
            x, y = (POPPY[k, 0] - .5) * 5.6, (POPPY[k, 1] - .53) * 4.7
            if (x / 2.2) ** 2 + (y / 2.15) ** 2 < 1 or y > self.crest(x, v) - .1: continue
            X, Y = self.P(x, y, v); de = float(self.far((y - v["cy"]) * SY * z, v))
            if abs(X) < 7.6 and abs(Y) < 4.4: poppy(g, X, Y, .15 * (1 + .5 * v["ang"]) / de * min(3, z ** .8) * (.8 + .5 * POPPY[k, 2]), t + k)
    def sky(self, g, v, t):
        e = v["ang"]; x = np.linspace(-5.2, 5.2, 120) / v["z"] + v["cx"]; X, Y = self.P(x, self.crest(x, v), v); L = NOW
        if Y.min() > 4.2: return
        lo = float(Y.max()); c = g.c; line = [(a, b + .02 * math.sin(a * 9) + .02 * math.sin(a * 23)) for a, b in zip(X, Y)]; c.save(); c.new_path(); c.move_to(g.X(-9), g.Y(5)); [c.line_to(g.X(a), g.Y(b)) for a, b in line]; c.line_to(g.X(9), g.Y(5)); c.close_path(); c.clip()
        lift = 6.4 * (1 - e); base = lo - .55 * e; g.rect(-7.3, -4, 7.3, 4.4, L["skyb"], 1, 0, 0); g.shade([(-7.3, base), (7.3, base), (7.3, 4.2), (-7.3, 4.2)], 0, base + .3, 0, base + 3.6, L["skyt"], 0, 1); sx, sy = float(L["sx"]), lo + float(L["sy"])
        if sy < 5.5: [g.disc(sx, sy, .50 + .13 * q, L["sun"], .035 + .05 * (1 - q / 22) ** 3, 0) for q in range(22, 0, -1)]; g.disc(sx, sy, .46, L["sun"], 1, 0)
        for k, (cx, cy, cs) in enumerate(((-5.2, 1.95, 1.0), (-1.4, 2.55, .72), (2.6, 2.05, 1.15), (6.3, 2.75, .8), (9.6, 1.75, .9))):
            q = ((cx + .10 * t + 9) % 18) - 9; y = lo + cy; [g.poly(oval(q + a * cs, y + b * cs - .05, m * cs, n * cs), mixc(L["cloud"], L["skyt"], .30), .75) for a, b, m, n in ((-.8, -.02, .55, .22), (0, .0, .75, .34), (.8, -.02, .6, .22))]; [g.poly(oval(q + a * cs, y + b * cs + .04, m * cs, n * cs), L["cloud"], .95) for a, b, m, n in ((-.75, 0, .45, .20), (-.1, .12, .62, .34), (.65, .03, .52, .23))]
        for k, (h, am, f, mx) in enumerate(((.95, .34, .42, .55), (.62, .26, .63, .30), (.30, .20, .95, .08))):
            col = mixc(mixc(L["hill"], C["grass"] * L["gain"], .15 + .28 * k), L["skyb"], mx); pts = [(q, base + (h + .30) * (.45 + .55 * e) + am * math.sin(q * f + 1.7 * k + .4) + .08 * math.sin(q * f * 3.1 + k)) for q in np.linspace(-7.4, 7.4, 70)]; g.poly([(-7.4, -4)] + pts + [(7.4, -4)], col)
            if e > .3 and k: [g.poly(oval(q + .16 * m, y + (.05 + .13 * (m % 2)) * u, .17 * u, (.14 + .05 * (m % 2)) * u), col * (.80 + .05 * (m % 2))) for n, (q, y) in enumerate(pts) for u in [(.55 + .35 * k) * (.6 + .8 * PHASE[n % 64, k])] if PHASE2[n // 4, 3 + k] > .52 for m in range(3)]
        c.restore(); g.line(line, np.clip(C["grass"] * L["gain"], 0, 1), .07, .9, 0)
    def fore(self, g, v, t):
        """Tall grass and poppies right in front of us. They sink out of the frame when the camera goes up."""
        e = v["ang"] * v["front"]
        if e < .02: return
        y0 = -4.25 - 2.4 * (1 - e); L = NOW
        for k in range(150):
            a, b, c_ = PHASE[k % 64, k // 64], PHASE2[k % 64, k // 64], POPPY[k % 64, 5 + k // 64]; x = -7.4 + 14.8 * (k + a) / 150; h = (.45 + 1.15 * (abs(x) / 7.1) ** 1.8) * (.55 + .75 * b); sw = .22 * h * (float(gustwave(x, -4, t)) + .5 * math.sin(t * 1.7 + 9 * a)) + .25 * h * (c_ - .5); col = np.clip(mixc(C["grassk"], C["grass"], .15 + .75 * c_) * L["gain"], 0, 1); w = .045 + .03 * b
            g.poly([(x - w, y0), (x - .5 * w + .35 * sw, y0 + .6 * h), (x + sw, y0 + h), (x + .7 * w + .35 * sw, y0 + .6 * h), (x + w, y0)], col)
            if k % 6 == 4 and (2.6 < abs(x) < 4.0 or abs(x) > 6.75): poppy(g, x + sw, y0 + h * 1.05 + .12, .24 + .10 * b, t + k)
    def draw(self, g, v, t):
        NOW.clear(); NOW.update(daylight(v["hour"] if v["hour"] >= 0 else HOUR[0])); self.ground(g, v, t); self.sky(g, v, t); self.tufts(g, v, t); self.flowers(g, v, t)
        if v["dim"] > .01: g.rect(-7.3, -4.2, 7.3, 4.2, C["inkd"], v["dim"], 0, 0)
        self.over(g, v, t); self.fore(g, v, t)
    def over(self, g, v, t): pass


def gustwave(X, Y, t):
    """Bands of wind that run through the grass from left to right."""
    return np.sin(X * .62 + Y * .34 - t * 1.5) * .6 + np.sin(X * 1.13 - Y * .57 - t * 2.1 + 1.) * .4


def poppy(g, x, y, s, t=0.):
    x2 = x + .10 * s * math.sin(t * 1.7); g.line([(x, y - 1.1 * s), (x2, y)], C["grassk"], .10 * s); [g.poly(oval(x2 + .42 * s * math.cos(q), y + .30 * s * math.sin(q), .55 * s, .45 * s, 16), C["poppy"] * k) for q, k in ((2.4, .86), (.7, .92), (4.6, 1.05))]; g.disc(x2, y, .20 * s, C["inkd"])


def daisy(g, x, y, r, t=0., a=1., glow=0.):
    """r: the whole flower."""
    if r * g.s < 5: g.disc(x, y, r, C["petal"], a); g.disc(x, y, r * .4, C["yolk"], a); return
    g.poly(oval(x + .10 * r, y - .16 * r, 1.02 * r, .92 * r), C["grassk"], .45 * a); n = 13
    for ring, k in ((0, .86), (1, 1.)):
        for i in range(n): q = 2 * math.pi * (i + .5 * ring) / n + .03 * math.sin(t * 1.2); c, s_ = math.cos(q), math.sin(q); p = [(u * c - w * s_, u * s_ + w * c) for u, w in ((.22, -.06), (.55, -.15), (.88, -.13), (1., 0), (.88, .13), (.55, .15), (.22, .06))]; g.poly([(x + u * r, y + w * r * .94) for u, w in p], C["petal"] * k, a, glow)
    g.disc(x, y, .31 * r, C["yolk"], a); [g.disc(x + .17 * r * math.cos(q), y + .17 * r * math.sin(q), .045 * r, C["yolk"] * .78, a) for q in np.linspace(0, 6.28, 9)[:-1]]


def seeds(g, X, Y, size=2.4, core=1., glow=.5, spread=.165, shine=1., shadow=.35, col=None):
    """All the seeds as one image. size: the core, in pixels of a 1080p frame. glow: how much light the seeds share; spread: its width on the screen, the same at every zoom."""
    X, Y = np.asarray(X, np.float32), np.asarray(Y, np.float32); ok = (abs(X) < 7.9) & (abs(Y) < 4.8); X, Y = X[ok], Y[ok]
    if not len(X): return
    g.surf.flush(); k = g.h / 1080; pad = 24; h, w = g.h // 4, g.w // 4; px, py = g.X(X), g.Y(Y); buf = g.buf[..., 2::-1].astype(np.float32) / 255
    if glow > .003:
        qx, qy = px / 4 + pad, py / 4 + pad; i, j = np.floor(qx - .5).astype(int), np.floor(qy - .5).astype(int); fx, fy = qx - .5 - i, qy - .5 - j; W, H = w + 2 * pad, h + 2 * pad; d = np.zeros(W * H)
        for dx, dy, u in ((0, 0, (1 - fx) * (1 - fy)), (1, 0, fx * (1 - fy)), (0, 1, (1 - fx) * fy), (1, 1, fx * fy)): I, J = i + dx, j + dy; o = (I >= 0) & (I < W) & (J >= 0) & (J < H); d += np.bincount(J[o] * W + I[o], u[o], W * H)
        s = spread * g.s / 4; d = gaussian_filter(d.reshape(H, W).astype(np.float32), s)[pad:-pad, pad:-pad] * (2 * math.pi * s * s); a = 1 - np.exp(-glow * d); up = lambda m: np.asarray(Image.fromarray(m.astype(np.float32)).resize((g.w, g.h), Image.BILINEAR)); a = up(a)[..., None]
        if shadow: sh = np.roll(a, (int(9 * k), int(5 * k)), (0, 1)); buf = buf * (1 - shadow * sh)
        hot = np.clip((a - .55) / .45, 0, 1) ** 2; buf = buf + (C["seed"] + (C["seedl"] - C["seed"]) * hot * .55 - buf) * a * shine
    if core > .003:
        r = max(size * k, .7); m = int(math.ceil(r)) + 1; bx, by = np.floor(px).astype(int), np.floor(py).astype(int); d = np.zeros(g.w * g.h, np.float32); dk = np.zeros(g.w * g.h, np.float32); off = 1.3 * k + .5
        for dy in range(-m - 1, m + 3):
            for dx in range(-m - 1, m + 3):
                o = (bx + dx >= 0) & (bx + dx < g.w) & (by + dy >= 0) & (by + dy < g.h); at = (by[o] + dy) * g.w + bx[o] + dx; ex, ey = bx[o] + dx + .5 - px[o], by[o] + dy + .5 - py[o]; d += np.bincount(at, np.clip(r + .5 - np.hypot(ex, ey), 0, 1), g.w * g.h).astype(np.float32)
                if shadow: dk += np.bincount(at, np.clip(r + .9 - np.hypot(ex - off, ey - off), 0, 1), g.w * g.h).astype(np.float32)
        if shadow: buf = buf * (1 - .45 * core * (1 - clip1(glow * 1.2)) * np.clip(dk, 0, 1).reshape(g.h, g.w, 1))
        a = np.clip(d, 0, 1).reshape(g.h, g.w, 1) * core; buf = buf + ((C["seedl"] if col is None else col) - buf) * a
    g.buf[..., 2::-1] = np.clip(buf * 255 + .5, 0, 255).astype(np.uint8); g.surf.mark_dirty()


def fluff(g, x, y, s, th=0., a=1., col=None):
    """One dandelion seed from close by."""
    col = C["seedl"] if col is None else col; co, si = math.cos(th), math.sin(th); P = lambda u, w: (x + (u * co - w * si) * s, y + (u * si + w * co) * s)
    g.line([P(0, -.62), P(0, .12)], C["woodd"], .05 * s, a); g.poly([P(-.055, -.60), P(.055, -.60), P(.03, -.92), P(-.03, -.92)], C["woodd"], a)
    for q in np.linspace(.25, math.pi - .25, 11): e = P(.62 * math.cos(q), .12 + .50 * math.sin(q)); g.line([P(0, .12), e], col, .032 * s, a, .25); g.disc(*e, .055 * s, col, a, .3)


def star(g, x, y, s, th=0., a=1.):
    """A seed from above, near enough to see its hairs."""
    g.disc(x + .02, y - .03, s * .9, C["inkd"], .16 * a); [g.line([(x - s * math.cos(q + th), y - s * math.sin(q + th)), (x + s * math.cos(q + th), y + s * math.sin(q + th))], C["trace"], .028, a, .12) for q in (0, .79, 1.57, 2.36)]; g.disc(x, y, .32 * s, C["seedl"], a, .2); g.disc(x, y, .16 * s, C["woodd"], a)


# ------------------------------------------------------------------ small pictures, 40 by 40 squares, on cards in the grass
S = np.load(DATA / "scarecrows.npz"); dec = lambda u: u.astype(np.float32) / 255 * 3.2 - 1.6; col_of = lambda x: np.clip((x + 1) / 2, 0, 1)
EIGHT, MEAN, FORTY, WHOLE, WINDOW, SLEEVES, STARTS = (dec(S[k]) for k in ("eight", "mean", "forty", "whole", "window", "sleeves", "starts")); SHARES = S["shares"]
COPIES, CLEAN = S["copies"], S["clean"]
def film(a, u): k = clip1(u) * (len(a) - 1); i = min(int(k), len(a) - 2); return a[i] + (a[i + 1] - a[i]) * (k - i)
def fade(noise, pic, t): return (1 - t) * noise + t * pic


from PIL import ImageDraw
def painted(size, draw, z=12):
    im = Image.new("RGB", (size * z, size * z)); draw(ImageDraw.Draw(im), z); return np.asarray(im.resize((size, size), Image.LANCZOS), np.float32) / 127.5 - 1
def _light(d, z):
    p = lambda *q: [(x * z, y * z) for x, y in q]
    for k in range(40): f = k / 40; d.rectangle(p((0, k), (40, k + 1)), fill=(int(250 - 6 * f), int(226 - 40 * f), int(190 - 60 * f)))
    d.ellipse(p((27, 5), (35, 13)), fill=(255, 246, 214)); d.rectangle(p((0, 29), (40, 40)), fill=(84, 142, 126)); [d.line(p((x, y), (x + 5, y)), fill=(150, 192, 170), width=z // 2) for x, y in ((3, 32), (28, 34), (31, 31), (8, 37), (22, 38))]
    d.polygon(p((0, 34), (6, 28), (24, 28), (30, 34), (26, 40), (0, 40)), fill=(110, 92, 74)); d.polygon(p((12, 30), (20, 30), (18.4, 11), (13.6, 11)), fill=(250, 244, 232)); [d.polygon(p((12 + k * .085 * 1.0 + .0, 30 - k), (20 - k * .085, 30 - k), (20 - (k + 4) * .085, 26 - k), (12 + (k + 4) * .085, 26 - k)), fill=(206, 78, 58)) for k in (1, 9)]
    d.rectangle(p((13, 7), (19, 11)), fill=(255, 226, 120)); d.rectangle(p((12.4, 10.4), (19.6, 11.6)), fill=(90, 56, 44)); d.polygon(p((12.4, 7), (19.6, 7), (16, 3.4)), fill=(170, 58, 44)); d.polygon(p((19, 8), (40, 3), (40, 13), (19, 10)), fill=(255, 240, 180))
LIGHT = painted(40, _light)
HAIRC, SKINC, TOPC, BACKC = [(74, 48, 36), (180, 110, 54), (44, 38, 40), (214, 170, 96), (128, 66, 44), (150, 144, 140)], [(240, 200, 166), (196, 144, 106), (146, 100, 74), (246, 214, 186), (222, 174, 134)], [(196, 90, 66), (70, 130, 112), (140, 90, 140), (220, 170, 80), (110, 130, 80)], [(232, 214, 180), (206, 220, 190), (236, 206, 196), (222, 214, 226)]
def face(k, dx=0., tint=0):
    """A small painted portrait of nobody. dx, tint: tiny differences between two that are almost alike."""
    r = np.random.default_rng(k + 11); h, s, c, b = HAIRC[r.integers(6)], SKINC[r.integers(5)], TOPC[r.integers(5)], BACKC[r.integers(4)]; long, w, my, ey, bang = r.integers(3), r.uniform(8.6, 10.6), r.uniform(.4, 1.8), r.uniform(-.8, .8), r.uniform(2.5, 5.5); h, c = [tuple(int(np.clip(q + tint * m, 0, 255)) for q, m in zip(o, (1, .6, .4))) for o in (h, c)]
    def go(d, z):
        p = lambda *q: [((x + dx) * z, y * z) for x, y in q]; d.rectangle([0, 0, 40 * z, 40 * z], fill=b)
        if long: d.ellipse(p((20 - w - 3.4, 6), (20 + w + 3.4, 26 + 6 * (long - 1))), fill=h); d.rectangle(p((20 - w - 3.4, 16), (20 + w + 3.4, 26 + 6 * (long - 1))), fill=h)
        d.ellipse(p((7, 31), (33, 52)), fill=c); d.rectangle(p((17, 26), (23, 34)), fill=tuple(int(q * .9) for q in s)); d.ellipse(p((20 - w, 8), (20 + w, 31)), fill=s); d.pieslice(p((20 - w - 1.2, 5.4), (20 + w + 1.2, 27)), 180, 360, fill=h); d.ellipse(p((20 - w + .6, 16 - bang / 2), (20 + w - .6, 24)), fill=s)
        for e in (-1, 1): d.ellipse(p((20 + e * 4.2 - 1.2, 18.4 + ey), (20 + e * 4.2 + 1.2, 21 + ey)), fill=(50, 36, 34)); d.line(p((20 + e * 4.2 - 1.8, 16.6 + ey), (20 + e * 4.2 + 1.8, 16.4 + ey)), fill=h, width=z // 2); d.ellipse(p((20 + e * 6 - 1.5, 22.6), (20 + e * 6 + 1.5, 24.4)), fill=tuple(int(a * .75 + e2 * .25) for a, e2 in zip(s, (220, 90, 80))))
        d.line(p((20, 20.6), (19.3, 23.4), (20.5, 23.6)), fill=tuple(int(q * .78) for q in s), width=z // 2); d.arc(p((16.4, 22.6 - my), (23.6, 27.6)), 25, 155, fill=(166, 74, 66), width=int(z * .8))
    return painted(40, go)


def pic(g, x, y, h, img, a=1., stake=0., frame="wood", glow=0., gap=0., tick=None):
    """A picture on a wooden card. (x, y): its middle; stake: how far its post goes down."""
    r = h / 2; b = .055 * h + .02
    if stake > 0: cast(g, x, y - r - stake, h * .8, h * .9 + stake, .8 * a); g.rect(x - .045 * h - .02, y - r - stake, x + .045 * h + .02, y - r, C["woodd"], a, 0, .02)
    g.rect(x - r - b + .06 * h ** .5, y - r - b - .07 * h ** .5, x + r + b + .06 * h ** .5, y + r + b - .07 * h ** .5, C["inkd"], .28 * a, 0, .05); [g.rect(x - r - b - q, y - r - b - q, x + r + b + q, y + r + b + q, C["trace"], .22 * glow * a, .2 * glow, .1) for q in (.16, .10, .05)] if glow > .01 else None
    g.rect(x - r - b, y - r - b, x + r + b, y + r + b, mixc(C[frame], C["trace"], .7 * glow), a, 0, .05); g.tiles(col_of(img), (x - r, y - r, x + r, y + r), gap, a)


def bar(g, x, y, w, h, a=1., col=None): g.rect(x - w / 2 + .05, y - .04, x + w / 2 + .05, y + h - .04, C["inkd"], .3 * a, 0, .04); g.rect(x - w / 2, y, x + w / 2, y + h, C["ink"] if col is None else col, a, .08, .04)


# ------------------------------------------------------------------ things on the slope
def streamer(g, x, y, th, on=1., s=1., t=0., a=1., col=None):
    """A paper ribbon on a stick. on: how stiffly it stands in the wind; at 0 it hangs."""
    col = C["petal"] if col is None else col; g.line([(x, y - 1.0 * s), (x, y)], C["woodd"], .09 * s, a); up, dn = [], []
    for u in np.linspace(0, 1, 18): L = 1.75 * s * u; w = .10 * s * math.sin(5 * u - t * 6) * u * (.35 + .65 * on); cx = x + L * math.cos(th) * on + .10 * s * math.sin(u * 4 + t) * (1 - on) - w * math.sin(th) * on; cy = y + L * math.sin(th) * on - .95 * s * u * (1 - on) + w * math.cos(th) * on; nx, ny = (-math.sin(th) * on + (1 - on), math.cos(th) * on); q = .16 * s * (1 - .25 * u); up.append((cx + nx * q, cy + ny * q)); dn.append((cx - nx * q, cy - ny * q))
    g.poly([(p + .05 * s, q - .07 * s) for p, q in up + dn[::-1]], C["inkd"], .28 * a); g.poly(up + dn[::-1], col, a, .1); g.disc(x, y, .10 * s, C["poppy"], a)


def girl(g, x, y, s=1., t=0., look=1., blow=0., clock=1., book=0., mood=1., a=1.):
    """Sitting in the grass. (x, y): the ground beneath her. look: 1 right, -1 left. clock: the dandelion in her hand still has its seeds."""
    cast(g, x, y + .05 * s, 1.1 * s, 2.1 * s, a); b = .02 * math.sin(t * 1.8) * s; X = lambda u: x + u * s * (1 if look > 0 else -1); Y = lambda w: y + w * s + b
    g.poly(oval(x, y + .02 * s, 1.15 * s, .26 * s), C["grassk"], .45 * a); g.poly([(X(-.86), Y(0)), (X(-.60), Y(.55)), (X(-.30), Y(1.28)), (X(.28), Y(1.28)), (X(.55), Y(.62)), (X(1.00), Y(.10)), (X(.92), Y(-.02))], C["dress"], a); g.poly([(X(-.86), Y(0)), (X(-.6), Y(.55)), (X(-.30), Y(1.28)), (X(-.12), Y(1.28)), (X(-.42), Y(0))], C["dressd"], .55 * a); [g.disc(X(u), Y(w), .045 * s, C["cream"], .9 * a) for u, w in ((-.1, .9), (.2, .55), (-.35, .4), (.5, .25), (.05, .2), (-.05, .62))]
    for u in (.70, .95): g.poly(oval(X(u), Y(.03), .20 * s, .11 * s), C["woodd"], a)
    g.poly([(X(-.14), Y(1.2)), (X(.14), Y(1.2)), (X(.12), Y(1.42)), (X(-.12), Y(1.42))], C["skin"] * .92, a); hx, hy = X(.06), Y(1.78); g.poly(oval(X(-.02), Y(1.84), .50 * s, .52 * s), C["hair"], a); [g.poly(oval(X(u), Y(1.42 + .02 * math.sin(t * 2 + u)), .15 * s, .30 * s), C["hair"], a) or g.disc(X(u), Y(1.66), .09 * s, C["poppy"], a) for u in (-.48, .47)]
    g.poly(oval(hx, hy - .02 * s, .41 * s, .42 * s), C["skin"], a); g.poly([(X(-.36), Y(1.90)), (X(-.2), Y(2.22)), (X(.2), Y(2.26)), (X(.46), Y(1.96)), (X(.2), Y(2.04)), (X(-.05), Y(2.0))], C["hair"], a); shut = .12 if (t + .7) % 4.1 < .13 or blow > .5 else 1.
    for u in (-.06, .28): g.poly(oval(X(u), Y(1.78), .052 * s, .068 * s * shut), C["inkd"], a); g.disc(X(u + .02 + (.05 if u > 0 else -.09)), Y(1.63), .075 * s, C["poppy"], .28 * a)
    if blow > .1: g.disc(X(.17), Y(1.55), .055 * s, C["dressd"], a)
    else: g.line([(X(.04), Y(1.58)), (X(.12), Y(1.58 - .05 * mood)), (X(.22), Y(1.59))], C["dressd"], .032 * s, a)
    if book > .01:
        bx, by, w = X(.45), Y(.78), .92 * s; g.poly([(bx - w, by - .55 * s), (bx, by - .66 * s), (bx + w, by - .55 * s), (bx + w, by + .60 * s), (bx, by + .50 * s), (bx - w, by + .60 * s)], C["woodd"], a); g.poly([(bx - w * .95, by - .50 * s), (bx, by - .60 * s), (bx, by + .54 * s), (bx - w * .95, by + .64 * s)], C["paper"], a); g.poly([(bx + w * .95, by - .50 * s), (bx, by - .60 * s), (bx, by + .54 * s), (bx + w * .95, by + .64 * s)], C["paper"] * .95, a)
        for e in (-1, 1):
            for r in range(2): q = .5 + 1.1 * r + e; u, v = bx + e * .45 * w, by + (.28 - .56 * r) * s; k = clip1(book * 5 - (r + (e + 1))); arrow(g, u - .22 * s * math.cos(q), v - .16 * s * math.sin(q), u + .22 * s * math.cos(q), v + .16 * s * math.sin(q), C["hair"], .035 * s, a); k > .05 and g.line([(u + .20 * s, v - .10 * s), (u + .27 * s, v - .18 * s), (u + .27 * s + .15 * s * k, v + .12 * s * k)], C["grassk"], .05 * s, a)
        [g.disc(bx + e * w, by - .1 * s, .11 * s, C["skin"], a) for e in (-1, 1)]
    else:
        kx, ky = X(.92), Y(1.52); g.line([(X(.22), Y(1.10)), (X(.62), Y(.82)), (kx - .04 * s, ky - .42 * s)], C["skin"] * .96, .15 * s, a); g.line([(kx - .06 * s, ky - .62 * s), (kx, ky)], C["grassk"], .045 * s, a); g.disc(kx, ky, .07 * s, C["wood"], a)
        if clock > .02: [g.line([(kx, ky), (kx + .30 * s * math.cos(q), ky + .30 * s * math.sin(q))], C["petal"], .018 * s, .8 * clock * a) or g.disc(kx + .30 * s * math.cos(q), ky + .30 * s * math.sin(q), .055 * s, C["petal"], .85 * clock * a) for q in np.linspace(0, 6.28, 17)[:-1]]


def dog(g, x, y, s=1., t=0., look=1., tilt=0., up=0., lie=0., a=1.):
    """A rust-brown dog. tilt: its head on one side; up: it looks up; lie: it has lain down."""
    cast(g, x, y + .05 * s, 1.1 * s, 1.5 * s * (1 - .5 * lie), a); e = 1 if look > 0 else -1; X = lambda u: x + e * u * s; Y = lambda w: y + w * s * (1 - .42 * lie); o, d = C["rustdog"], C["rustd"]; g.poly(oval(x, y + .02 * s, .95 * s, .2 * s), C["grassk"], .45 * a); wag = .16 * math.sin(t * 7) * (1 - .6 * lie)
    g.line([(X(-.62), Y(.25)), (X(-.95), Y(.50 + wag)), (X(-1.02), Y(.86 + wag))], o, .17 * s, a); g.poly([(X(-.78), Y(0)), (X(-.80), Y(.55)), (X(-.35), Y(1.02)), (X(.22), Y(1.20)), (X(.50), Y(.9)), (X(.50), Y(0))], o, a); g.poly([(X(.14), Y(1.05)), (X(.48), Y(.95)), (X(.52), Y(.25)), (X(.25), Y(.35))], C["cream"], .9 * a); [g.line([(X(u), Y(.6)), (X(u + .03), Y(.08))], o * k, .19 * s, a) for u, k in ((.18, .85), (.40, 1.))]; [g.poly(oval(X(u), Y(.05), .16 * s, .08 * s), C["cream"], a) for u in (.25, .48, -.40)]
    hx, hy = X(.46), y + (1.42 - .72 * lie) * s + .02 * s * math.sin(t * 2); th = e * (.32 * up - .0) + .42 * tilt * math.sin(min(1., 1.) * 1.57); c, q_ = math.cos(th), math.sin(th); P = lambda u, w: (hx + (e * u * c - w * q_) * s, hy + (e * u * q_ + w * c) * s)
    g.poly([P(*p) for p in oval(0, 0, .42, .38)], o, a); g.poly([P(*p) for p in oval(.36, -.10, .30, .20)], C["cream"], a); g.poly([P(*p) for p in oval(.60, -.03, .095, .075)], C["inkd"], a); g.line([P(.34, -.20), P(.46, -.24), P(.58, -.18)], d, .03 * s, a); shut = .15 if (t + 1.9) % 3.7 < .13 else 1.; g.poly([P(*p) for p in oval(.16, .08, .06, .075 * shut)], C["inkd"], a); shut > .5 and g.disc(*P(.18, .11), .02 * s, C["ink"], a); g.poly([P(-.10, .34), P(-.40, .32), P(-.52, -.10), P(-.40, -.30), P(-.18, -.05)], d, a)


def foxy(g, x, y, s=1., t=0., look=1., up=0., a=1.):
    cast(g, x, y + .05 * s, 1.3 * s, 2.1 * s, a); e = 1 if look > 0 else -1; X = lambda u: x + e * u * s; Y = lambda w: y + w * s; o, d = C["fox"], C["foxd"]; g.poly(oval(x, y + .02 * s, 1.1 * s, .22 * s), C["grassk"], .45 * a); w = .06 * math.sin(t * 1.7); g.poly([(X(-.5), Y(.1)), (X(-1.0), Y(.0)), (X(-1.55), Y(.35 + w)), (X(-1.62), Y(.95 + w)), (X(-1.30), Y(1.25 + w)), (X(-1.12), Y(.70)), (X(-.6), Y(.55))], o, a); g.poly([(X(-1.62), Y(.80 + w)), (X(-1.62), Y(.95 + w)), (X(-1.30), Y(1.25 + w)), (X(-1.22), Y(.92 + w))], C["cream"], a)
    g.poly([(X(-.72), Y(0)), (X(-.74), Y(.5)), (X(-.30), Y(1.02)), (X(.20), Y(1.32)), (X(.46), Y(1.0)), (X(.48), Y(0))], o, a); g.poly([(X(.12), Y(1.2)), (X(.46), Y(1.05)), (X(.48), Y(.35)), (X(.24), Y(.40))], C["cream"], a); [g.line([(X(u), Y(.6)), (X(u + .02), Y(.07))], d if k else o, .16 * s, a) for u, k in ((.16, 1), (.38, 0))]
    hx, hy = X(.36), Y(1.60 + .015 * math.sin(t * 2)); th = e * .38 * up; c, q = math.cos(th), math.sin(th); P = lambda u, v: (hx + (e * u * c - v * q) * s, hy + (e * u * q + v * c) * s); [g.poly([P(u - .16, .18), P(u - .05, .74), P(u + .18, .26)], k, a) for u, k in ((-.24, d), (.10, o))]; g.poly([P(.04, .28), P(.07, .58), P(.20, .30)], C["cream"], .8 * a); g.poly([P(-.46, .10), P(-.30, .36), P(.10, .42), P(.40, .20), P(.86, -.12), (P(.82, -.22)), P(.30, -.34), P(-.20, -.36), P(-.44, -.15)], o, a); g.poly([P(.02, -.10), P(.40, .0), P(.82, -.16), P(.80, -.22), P(.30, -.34), P(-.20, -.36), P(-.30, -.22)], C["cream"], a); g.disc(*P(.86, -.13), .07 * s, C["inkd"], a); shut = .15 if (t + .9) % 3.9 < .13 else 1.; g.poly([P(*p) for p in oval(.20, .10, .055, .075 * shut)], C["inkd"], a); shut > .5 and g.disc(*P(.22, .13), .02 * s, C["ink"], a)


def basket(g, x, y, s, a=1.):
    g.poly([(x - 1.25 * s, y + .9 * s), (x + 1.25 * s, y + .9 * s), (x + 1.0 * s, y), (x - 1.0 * s, y)], C["wood"], a)
    for r in range(4): Y = y + (.12 + .22 * r) * s; w = (1.02 + .06 * r) * s; [g.line([(x - w + 2 * w * k / 12, Y + .05 * s * (-1) ** (k + r)), (x - w + 2 * w * (k + .8) / 12, Y - .05 * s * (-1) ** (k + r))], C["woodl"] if (k + r) % 2 else C["woodd"], .09 * s, .8 * a) for k in range(12)]
    g.line([(x - 1.3 * s, y + .92 * s), (x + 1.3 * s, y + .92 * s)], C["woodd"], .15 * s, a)


def dialk(g, x, y, r, f, a=1.):
    """A brass dial with a pointer, f from 0 to 1."""
    g.disc(x + .06 * r, y - .09 * r, 1.05 * r, C["inkd"], .3 * a); g.disc(x, y, 1.04 * r, C["brassd"], a); g.disc(x, y, .94 * r, C["brass"], a); g.disc(x, y, .72 * r, C["paper"], a); q = math.radians(225 - 270 * f)
    if r * g.s > 22: [g.line([(x + .78 * r * math.cos(p), y + .78 * r * math.sin(p)), (x + .90 * r * math.cos(p), y + .90 * r * math.sin(p))], C["inkd"], .05 * r, .8 * a) for p in np.radians(np.linspace(225, -45, 9))]
    g.poly([(x + .66 * r * math.cos(q), y + .66 * r * math.sin(q)), (x + .13 * r * math.cos(q + 1.57), y + .13 * r * math.sin(q + 1.57)), (x - .13 * r * math.cos(q + 1.57), y - .13 * r * math.sin(q + 1.57))], C["poppy"], a); g.disc(x, y, .14 * r, C["inkd"], a)


# ------------------------------------------------------------------ the flight, used in three scenes
class Flight(Meadow):
    """kind: which paths. time: 0 scattered, 1 landed. The grass shows the wind of that moment. girl, dog: how visible they are."""
    kind = "exact"; WIDTH = .150
    base = Meadow.base | dict(time=0., show=1., blow=0., clock=1., girl=1., dog=1., lie=0., flowers=1., trail=0., thin=0., tilt=0., heap=1.)
    def wind(self, x, y, v):
        t = v["time"]; p = np.stack([x, y], 1); q = (target(p, min(t, .9)) - p) / max(1 - t, .12); return q[:, 0], q[:, 1]
    def under(self, g, v, t): pass
    def over(self, g, v, t):
        z, T_ = v["z"], v["time"]; X, Y = self.P(DAISY[:, 0], DAISY[:, 1], v); r = .046 * 2.1 * z; self.under(g, v, t)
        if v["flowers"] > .01 and (T_ > .9 or z > 1.5): [daisy(g, a, b, r, t, v["flowers"]) for a, b in zip(X, Y) if abs(a) < 7.4 + r and abs(b) < 4.2 + r]
        near = sm(3.2, 5.5, z); p = at_time(self.kind, T_) + JIT * (.004 + .012 * near) * T_ ** 8 + SPREAD * (self.WIDTH / np.array([SX, SY]) / z * T_ ** 9 * (1 - sm(1.25, 3.4, z))) + .012 * np.stack([np.sin(t * 1.1 + JIT[:, 0] * 9), np.cos(t * .9 + JIT[:, 1] * 9)], 1) * (1 - T_) ; X, Y = self.P(p[:, 0], p[:, 1], v)
        f = T_ ** 9; closer = sm(1.45, 6.0, z); a = v["show"]; core = 1 - near
        if a > .01:
            seeds(g, X, Y, 3.0 + .9 * closer, core * a, (.010 + .062 * f) * (1 - .8 * closer), .17, a * (1 - .25 * near), col=mixc(C["seedl"], C["seedo"], f * (1 - .5 * closer))); f_ = f * a * core
            if f_ > .02: seeds(g, X[1::3], Y[1::3], 2.5, f_, 0., shadow=0, col=C["seed"]); seeds(g, X[::3], Y[::3], 1.9, f_, 0., shadow=0, col=C["petal"])
            if f_ > .3:
                for k in range(0, 4000, 29):
                    q = max(0., math.sin(t * 1.6 + k * .77)) ** 14 * f_
                    if q > .08 and abs(X[k]) < 7.3: l = .15 * q; [g.line([(X[k] - l * m, Y[k] - l * n), (X[k] + l * m, Y[k] + l * n)], C["petal"], .022, q, .5) for m, n in ((1, 0), (0, 1), (.45, .45), (.45, -.45))]; g.disc(X[k], Y[k], .035, C["petal"], q, .5)
        if near > .02 and a > .01:
            for k in np.flatnonzero((abs(X) < 7.6) & (abs(Y) < 4.4)): star(g, X[k], Y[k], .105 * (z / 6.5) ** .7, JIT[k, 0], near * a)
        self.extra(g, v, t)
        if v["girl"] > .01: girl(g, -5.75 + .35 * v["ang"], -3.72 + .1 * v["ang"], .78 + .62 * v["ang"], t, 1, v["blow"], v["clock"], a=v["girl"])
        if v["dog"] > .01: dog(g, 5.95 - .45 * v["ang"], -3.74 + .1 * v["ang"], .74 + .56 * v["ang"], t, -1, v["tilt"], .8 * (1 - v["lie"]), v["lie"], v["dog"])
    def extra(self, g, v, t): pass


def ending(title):
    """The card at the end of the film."""
    b = RoundedRectangle(width=8.3, height=1.85, corner_radius=.25, stroke_width=0, fill_color="#24301C", fill_opacity=.62).move_to([-1.95, 2.45, 0]).set_z_index(8); return b, VGroup(label("Next", -1.95, 2.92, 34, "#F6E9C8"), label(title, -1.95, 2.12, 56, INK)).set_z_index(9)


class Plain(Meadow):
    """The slope with nobody on it, for things that stand in front of it."""
    base = Meadow.base | dict(cy=-.35)


def tile(g, x, y, h, img, a=1.):
    """A piece of a picture without a frame."""
    r = h / 2; g.tiles(col_of(img), (x - r, y - r, x + r, y + r), 0., a)
