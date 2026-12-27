"""Pieces shared by the scenes of 11.2, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    RIGHT_, A_OK, B_OK     the results of the two models on 500 questions: 367 both right, 33 only A, 18 only B, 82 both wrong
    Sheets                 A's sheet and B's sheet, 25 by 20 tiles each
    Field                  the endless field of questions, and the square cut out of it
    Threads                every answer of A tied to B's answer to the same question, above the ruler of the gap
    Coins                  one coin per question that splits the models
    Hill, Leads            rounds of 51 tosses, and the lead that luck gives with n coins
    Versions               27 equally good models
A is amber, B is teal. Gold marks a surprise, red a wrong answer. Behind every picture lies a faint warm light (WarmPen, Sc.setup). All results are invented or simulated; the sums are in experiments/coins.py.
"""
import json, math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


chefkit = borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
from chefkit import *

SUMS = json.loads((DATA / "coins.json").read_text()); AT, BT, SAND = "#FFC48A", "#86D9C9", "#DCCFBD"          # words about A, words about B, quiet words
C |= {k: rgb(v) for k, v in dict(a="#F0A055", b="#45AE9F", bad="#6B1F33", badhi="#B53A50", idle="#3B302B", edge="#85705E", dark="#1E1714", pale="#F3E0C2", panel="#2B211D", sand="#C48A58", cream="#F8E8CC", copper="#B4632F", stone="#4A3A3A").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * f

# ------------------------------------------------------------------ warm light behind everything, and pictures that change without a dark gap
def ground(x, y):
    """The colour of the background: night, with a faint lamp behind the middle of the picture."""
    e = np.exp(-(np.asarray(x, np.float32) / 6.2) ** 2 - ((np.asarray(y, np.float32) - .2) / 3.5) ** 2)[..., None]; return NIGHT * (1 - e * np.array([0, .1, .35], np.float32)) + e * np.array([.115, .058, .022], np.float32)
_ground = {}
def backdrop(w, h):
    if (w, h) not in _ground: y, x = np.mgrid[0:h, 0:w]; _ground[w, h] = np.clip(ground((x + .5) / w * W_ - W_ / 2, H_ / 2 - (y + .5) / h * H_) * 255 + np.random.default_rng(1).random((h, w, 1)), 0, 255).astype(np.uint8)          # the noise keeps the slope free of steps
    return _ground[w, h]
class WarmPen(Pen):
    def __init__(self, w, h): super().__init__(w, h); self.buf[..., :3] = backdrop(w, h)[..., ::-1]; self.surf.mark_dirty()
chefkit.Pen = WarmPen
_Sc = Sc
class Sc(_Sc):
    """bye(scene) sends the old picture away during the next play(). An old canvas stays below the new one until that covers it, so the screen never goes dark in between."""
    going = ()
    def setup(self):
        super().setup(); a = backdrop(config.pixel_width, config.pixel_height); self.floor = ImageMobject(np.dstack([a, np.full(a.shape[:2], 255, np.uint8)]), scale_to_resolution=config.pixel_height); self.floor.height = config.frame_height; self.floor.set_z_index(-20); self.add(self.floor)
    def play(self, *a, **k):
        old, self.going = self.going, ()
        if old:
            new = bool(chefkit.ENTER); quick = lambda x: smooth(min(1., 2 * x)); a = [*a, *[m.gone() if isinstance(m, Canvas) else FadeOut(m, rate_func=quick) for m in old if not (new and isinstance(m, Canvas))]]
        super().play(*a, **k)
        if old: self.remove(*old)
    def swap(self, *ins, keep=(), t=.45): super().swap(*ins, keep=(*keep, self.floor), t=t)
    def close(self, end, t=.2): super().close(end, min(t, .2))


# ------------------------------------------------------------------ the results
_p = np.random.default_rng(112).permutation(500); BOTH, ONLY_A, ONLY_B, NONE = _p[:367], _p[367:400], _p[400:418], _p[418:]
A_OK, B_OK = np.zeros(500, bool), np.zeros(500, bool); A_OK[np.r_[BOTH, ONLY_A]] = True; B_OK[np.r_[BOTH, ONLY_B]] = True
assert A_OK.sum() == 400 and B_OK.sum() == 385 and (A_OK != B_OK).sum() == 51
SWAPS = list(zip(BOTH[:59], NONE[:59]))          # shuffling B's answers: each exchange turns two level threads into two steep ones
EASY = np.r_[NONE[:28], ONLY_B[:5], ONLY_A[:6]]          # questions that turn easy
half = lambda k: 196 * math.sqrt((k / 500 - .0009) / 500)          # half-width of the gap's range, in points, if k questions split the models


# ------------------------------------------------------------------ words
def bye(scene, t=0): scene.going = [m for m in scene.mobjects if m is not scene.floor]; [m.clear_updaters() for m in scene.going if not isinstance(m, Canvas)]
def plate(s, x, y, size=28, color=INK, edge=None):
    """A label on a dark, warm plate, for places where something shines behind it."""
    q = chefkit.plate(s, x, y, size, color, edge); q[0].set_fill("#17100D", .9); return q


def bump(q, s=1.15, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)


def stamp(s, x, y, size=60, color=INK, turn=-6):
    """The verdict of a count, as a rubber stamp."""
    t = label(s, x, y - .0045 * size, size, color, "BOLD"); w, h = t.width + .75, size * .0215 + .42
    g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.16, stroke_color=color, stroke_width=6, fill_color="#17100D", fill_opacity=.93), RoundedRectangle(width=w - .2, height=h - .2, corner_radius=.1, stroke_color=color, stroke_width=2)).move_to([x, y, 0]); g.add(t); return g.rotate(turn * DEGREES).set_z_index(8)


def slam(s, **o): return FadeIn(s, scale=1.8, rate_func=rush_into, run_time=o.get("run_time", .28))


# ------------------------------------------------------------------ tiles
def paper(g, box, ok, hue, t, mark=1., a=1., gap=.16, lamp=.16, edge=True, soft=0., bright=1., sweep=0.):
    """500 marked answers. mark: how far the wave of marking has come. ok may be between 0 and 1."""
    ok = np.asarray(ok, np.float32).reshape(20, 25); i, j = np.mgrid[0:20, 0:25]; tw = .90 + .10 * np.sin(t * 1.6 + i * 1.7 + j * 2.3); m = np.clip((mark * 1.25 - (i / 20 * .5 + j / 25 * .5)) / .25, 0, 1) if mark < 1 else np.ones((20, 25))
    col = C["bad"] * tw[..., None] * (1 - ok[..., None]) + hue * tw[..., None] * ok[..., None]; col = C["idle"] * 1.35 * (1 - m[..., None]) + col * m[..., None]; edge_ = np.exp(-((m - .5) / .25) ** 2) * (mark < 1); col = mixc(C["dark"] * 1.25, col, bright) + edge_[..., None] * .5
    if 0 < sweep < 1: col = col + (np.exp(-((i / 20 * .5 + j / 25 * .5 - sweep * 1.4 + .2) / .10) ** 2) * .55)[..., None]
    if soft: col = mixc(col, np.full_like(col, .30) * tw[..., None], soft)
    g.tiles(col, box, gap, a)
    if lamp: g.lampgrid((ok * m).astype(np.float32), box, hue, lamp * a * (1 - soft))
    if edge: g.rect(box[0] - .1, box[1] - .1, box[2] + .1, box[3] + .1, C["ink"], 0, 0, .12, C["edge"], .025, a)


SA, SB = (-6.75, -1.75, -.35, 3.37), (.35, -1.75, 6.75, 3.37)
class Sheets(Canvas):
    base = dict(mark=1., easy=0., soft=0., bright=1., sweep=0., z=1., px=0., py=.81, knock=0.)          # z, px, py: the camera. knock: the jolt of a stamp
    def ok(self, who):
        b = (A_OK if who == "a" else B_OK).astype(float); n = self.v["easy"].get_value() * len(EASY); q = np.clip(n - np.arange(len(EASY)), 0, 1); b[EASY] = np.maximum(b[EASY], q); return b
    def score(self, who):
        i, j = np.mgrid[0:20, 0:25]; m = np.clip((self["mark"] * 1.25 - (i / 20 * .5 + j / 25 * .5)) / .25, 0, 1).ravel() > .5; return int((self.ok(who) > .5)[m].sum())
    def draw(self, g, v, t):
        z = v["z"]; cam = lambda b: tuple((q - (v["px"], v["py"])[i % 2]) * z + (0, .81 - .10 * v["knock"])[i % 2] for i, q in enumerate(b))
        for who, box, hue in (("a", cam(SA), C["a"]), ("b", cam(SB), C["b"])): paper(g, box, self.ok(who), hue, t, v["mark"], soft=v["soft"], bright=v["bright"], sweep=v["sweep"])
        if 0 < v["easy"] < 1:
            q = EASY[min(len(EASY) - 1, int(v["easy"] * len(EASY)))]
            for box in (SA, SB): x, y = box[0] + (q % 25 + .5) * 6.4 / 25, box[3] - (q // 25 + .5) * 5.12 / 20; g.disc(x, y, .30, C["warm"], .5, 1.4)


# ------------------------------------------------------------------ the field of questions
NX, NY = 64, 36
_f = np.random.default_rng(37); FIELD = (_f.random((NY, NX)) < .8); W0 = (19, 8); FIELD[W0[1]:W0[1] + 20, W0[0]:W0[0] + 25] = A_OK.reshape(20, 25)
class Field(Canvas):
    """zoom 0: only the sheet, large; 1: the whole field. hop: which of the places the square is cut from (fractions are on the way). two: a second square."""
    base = dict(zoom=0., hop=0., flip=0., two=0., dim=1., cut=1.); places = [W0]; other = (37, 12)
    def __init__(self, places=None, start=0., **v): self.places = places or [W0]; super().__init__(start, **v)
    def at(self):
        h = float(np.clip(self["hop"], 0, len(self.places) - 1)); i = min(int(h), max(len(self.places) - 2, 0)); f = sm(0, .7, h - i); p, q = np.array(self.places[i], float), np.array(self.places[min(i + 1, len(self.places) - 1)], float); return p + (q - p) * f, f
    def score(self, place=None):
        if place is None: h = self["hop"]; place = self.places[min(int(h + .5), len(self.places) - 1)]
        x, y = place; return int(FIELD[y:y + 20, x:x + 25].sum())
    def draw(self, g, v, t):
        z = v["zoom"]; s = np.exp(np.log(.262) * (1 - z) + np.log(W_ / NX) * z); (wx, wy), f = self.at(); c0 = np.array([W0[0] + 12.5, W0[1] + 10.]); mid = np.array([NX / 2, NY / 2]); c = c0 + (mid - c0) * z; oy = .45 * (1 - z); X = lambda x: (x - c[0]) * s; Y = lambda y: -(y - c[1]) * s + oy
        i, j = np.mgrid[0:NY, 0:NX]; tw = .9 + .1 * np.sin(t * 1.5 + i * 1.7 + j * 2.3); ok = FIELD.astype(float).copy()
        if v["flip"] > .5: q = int(np.flatnonzero(~A_OK)[37]); ok[W0[1] + q // 25, W0[0] + q % 25] = 1.
        col = (C["bad"] * (1 - ok[..., None]) + C["a"] * ok[..., None]) * tw[..., None]; inside = np.zeros((NY, NX)); spots = [(wx, wy, C["a"])] + ([(*self.other, C["b"])] if v["two"] > .01 else [])
        for k, (a, b, _) in enumerate(spots): inside = np.maximum(inside, np.clip(np.minimum(np.minimum(j + 1 - a, a + 25 - j), np.minimum(i + 1 - b, b + 20 - i)), 0, 1) * (v["two"] if k else 1))
        rest = .30 * min(1, z * 3) * v["dim"]; k = rest + (1 - rest) * inside * v["cut"]
        if v["two"] > .01: m = np.clip(np.minimum(np.minimum(j + 1 - self.other[0], self.other[0] + 25 - j), np.minimum(i + 1 - self.other[1], self.other[1] + 20 - i)), 0, 1)[..., None] * v["two"]; col = col * (1 - m) + (C["bad"] * (1 - ok[..., None]) + C["b"] * ok[..., None]) * m
        near = mixc(ground(X(j + .5), Y(i + .5)), C["dark"], min(1, z * 3)); g.tiles(col * k[..., None] + near * (1 - k[..., None]), (X(0), Y(NY), X(NX), Y(0)), .16, 1)
        for q, (a, b, hue) in enumerate(spots):
            w = (v["two"] if q else 1.) * v["cut"]; lift = .10 * np.sin(np.pi * f) if not q else 0; box = (X(a) - .06 - lift, Y(b + 20) - .06 - lift, X(a + 25) + .06 + lift, Y(b) + .06 + lift); g.line([(box[0], box[1]), (box[2], box[1]), (box[2], box[3]), (box[0], box[3])], hue, .07, w, .9, close=True)


# ------------------------------------------------------------------ the ruler of the gap
gx = lambda p, x0=-6.2, x1=6.2, lo=-4., hi=10.: x0 + (p - lo) / (hi - lo) * (x1 - x0)


def ruler_(g, y, w, t, a=1., ghost=0., h=.34, tall=.95, free=True):
    """The gap in points, with a line at zero. w: half the width of its range. The bar turns gold at its left end once it's clear of zero."""
    if a <= .01: return
    g.line([(-6.5, y - h - .18), (6.5, y - h - .18)], C["edge"], .035, a)
    for p in range(-4, 11): g.line([(gx(p), y - h - .18), (gx(p), y - h - .18 + (.13 if p % 2 else .2))], C["edge"], .03, a)
    if ghost: g.rect(gx(3 - ghost), y - h, gx(3 + ghost), y + h, C["pale"], .13 * a, 0, .12, C["pale"], .03, .5 * a)
    clear = float(np.clip((3 - w) / .15, 0, 1)); x0, x1 = gx(3 - w), gx(3 + w); li = .95 + .05 * np.sin(t * 2); g.rect(x0, y - h, x1, y + h, C["a"] * li, .96 * a, .35, .12); x0 < gx(0) and g.rect(x0, y - h, gx(0), y + h, C["b"] * li, a, .35, .12); g.line([(x0, y - h - .1), (x0, y + h + .1)], mixc(C["ink"], C["gold"], clear), .09, a, .5 + .9 * clear); g.line([(x1, y - h - .1), (x1, y + h + .1)], C["ink"], .09, a, .4); g.disc(gx(3), y, .12, C["dark"], a)
    g.line([(gx(0), y - h - .3), (gx(0), y + tall)], C["ink"], .055, a, .7)


def rulerwords(y, size=30, drop=1.0):
    """0, and which side is whose. They sit under the axis."""
    return VGroup(label("0", gx(0), y - drop - .1, size + 4, INK), label("B is better", gx(-2.55), y - drop - .1, size, BT), label("A is better, by points", gx(6.3), y - drop - .1, size, AT), label("3", gx(3), y - drop - .1, size + 4, INK))


class Gap(Canvas):
    base = dict(w=5.09, ghost=0., y=0.)
    def draw(self, g, v, t): ruler_(g, v["y"], v["w"], t, 1., v["ghost"], .85, 2.0)


# ------------------------------------------------------------------ the threads
_r = np.random.default_rng(5); RANK = _r.permutation(500) / 500; UPS = 1.35 + 2.1 * (_r.permutation(500) + .5) / 500; LOWS = -.95 + .95 * (_r.permutation(500) + .5) / 500
class Threads(Canvas):
    """tie: how many questions are tied. both, none: 1 while those level threads hang there, 0 once they've dropped away. shuf: how many of the 59 exchanges of B's answers are done. ruler: light of the ruler."""
    base = dict(tie=0., both=1., none=1., shuf=0., ruler=1., glow=0., steep=1.); XA, XB, RY = -5.0, 5.0, -2.35
    def w(self):
        if self["shuf"] > 0: return half(51 + 2 * self["shuf"])
        f = self["tie"]; return math.sqrt((1 - f) * half(169) ** 2 + f * half(51) ** 2)
    def split(self): return 51 + 2 * int(round(self["shuf"]))
    def draw(self, g, v, t):
        b = B_OK.astype(float).copy(); s = v["shuf"]
        for k, (p, q) in enumerate(SWAPS):
            f = sm(0, 1, s - k) if s > k else 0.
            if f > 0: b[p], b[q] = 1 - f, f
        ya = np.where(A_OK, UPS, LOWS); yb = LOWS + (UPS - LOWS) * b; q = np.linspace(0, 1, 15); e = q * q * (3 - 2 * q); moved = np.zeros(500, bool); moved[[i for z in SWAPS[:int(np.ceil(s))] for i in z]] = True
        level = (A_OK == B_OK) & ~moved; order_ = np.r_[np.flatnonzero(level), np.flatnonzero(~level)]
        for i in order_:
            p = float(np.clip((v["tie"] * 1.12 - RANK[i]) / .12, 0, 1))
            if p <= 0: continue
            keep = 1.
            if level[i]: keep = v["both"] if A_OK[i] else v["none"]
            else: keep = v["steep"]
            if keep < .01: continue
            sag = (1 - keep) ** 2 * 1.2; m = max(2, int(np.ceil(p * 15))); xs = self.XA + (self.XB - self.XA) * np.minimum(q[:m], p); ys = ya[i] + (yb[i] - ya[i]) * e[:m] - sag * np.sin(np.pi * q[:m]); tw = .8 + .2 * np.sin(t * 2 + i)
            if level[i]: col, a, w, l = (C["cream"] * .72 if A_OK[i] else C["badhi"]), (.36 if A_OK[i] else .62) * tw, .013, .05
            else: col, a, w, l = (C["a"] if A_OK[i] else C["b"] * .92), .95 * tw, .026 + .014 * v["glow"], .30 + .3 * v["glow"]
            g.line(list(zip(xs, ys)), col, w, a * keep, l * keep)
        on = np.ones(500); lev = A_OK == B_OK; on[lev & A_OK] = .25 + .75 * v["both"]; on[lev & ~A_OK] = .25 + .75 * v["none"]
        for x, y, ok, hue in ((self.XA, ya, A_OK, C["a"]), (self.XB, yb, b > .5, C["b"] * 1.1)):
            jit = .16 * np.random.default_rng(3).uniform(-1, 1, 500); g.dots(x + jit, y, np.where(np.asarray(ok)[:, None], hue, C["badhi"]), on, 2.6, .5)
        ruler_(g, self.RY, self.w(), t, v["ruler"])


def threadwords():
    return VGroup(label("A", -6.35, 3.05, 58, AT), label("B", 6.35, 3.05, 58, BT), label("right", -6.2, 2.2, 30, SAND), label("wrong", -6.2, -.6, 30, "#E07886"), label("right", 6.2, 2.2, 30, SAND), label("wrong", 6.2, -.6, 30, "#E07886"))


# ------------------------------------------------------------------ coins
def coin(g, x, y, r, phase, a=1., lamp=.25):
    """A on one face, B on the other."""
    c = math.cos(phase); face = c > 0; k = max(abs(c), .06); z = np.linspace(0, 2 * np.pi, 22 if r < .5 else 60)[:-1]; col = C["a"] if face else C["b"]; rim = mixc(C["copper"], col, .35 if face else .0); ink = C["dark"]; el = lambda s: list(zip(x + s * r * np.cos(z), y + s * r * k * np.sin(z)))
    g.poly(el(1.), rim, a, lamp); g.poly(el(.86), col * .80, a, 0.); k > .25 and g.poly([(px + r * .04, py - r * .05 * k) for px, py in el(.78)], col, a, 0.)
    if k > .25: h = np.linspace(.35, .78, 6) * np.pi; g.line(list(zip(x + .92 * r * np.cos(h), y + .92 * r * k * np.sin(h))), C["cream"], r * .10, a * .85)          # light on the rim
    if k < .25: return
    P = lambda q: [(x + r * .56 * u, y + r * .56 * k * w) for u, w in q]; w = r * .13
    if face: g.line(P([(-.75, -.95), (0, .95), (.75, -.95)]), ink, w, a); g.line(P([(-.45, -.25), (.45, -.25)]), ink, w, a)
    else:
        h = np.linspace(-np.pi / 2, np.pi / 2, 8); g.line(P([(-.55, -.95), (-.55, .95), (-.05, .95)] + [(.0 + .5 * np.cos(q), .49 + .46 * np.sin(-q)) for q in h] + [(-.55, .03)]), ink, w, a); g.line(P([(-.05, .03)] + [(.05 + .6 * np.cos(q), -.46 + .49 * np.sin(-q)) for q in h] + [(-.55, -.95)]), ink, w, a)


def pile(na, nb, per=8, s=.70, y0=-2.35, x=3.45, seed=0):
    """Places and faces of na + nb coins in two blocks. The coins keep their numbers from throw to throw."""
    n = na + nb; face = np.zeros(n, bool); face[np.random.default_rng(seed).permutation(n)[:na]] = True
    if seed == 0: face = np.arange(n) < na
    P = np.zeros((n, 2)); k = [0, 0]
    for i in range(n): q = 0 if face[i] else 1; P[i] = ((-x, x)[q] + (k[q] % per - (per - 1) / 2) * s, y0 + (k[q] // per + .5) * s); k[q] += 1
    return P, face


class Coins(Canvas):
    """poses: (places, faces). stage 2.4 is 40% of the way from pose 2 to pose 3, in the air."""
    base = dict(stage=0., a=1.)
    cap = 1.45
    def __init__(self, poses, r=.31, high=1.7, start=0., **v): self.poses, self.r, self.high = poses, r, high; super().__init__(start, **v)
    def counts(self): P, F = self.poses[int(round(np.clip(self["stage"], 0, len(self.poses) - 1)))]; return int(F.sum()), int((~F).sum())
    def draw(self, g, v, t):
        s = float(np.clip(v["stage"], 0, len(self.poses) - 1)); i = min(int(s), len(self.poses) - 2) if len(self.poses) > 1 else 0; u = s - i; P0, F0 = self.poses[i]; P1, F1 = self.poses[min(i + 1, len(self.poses) - 1)]; n = len(P0); r = np.random.default_rng(i + 1); d = r.uniform(0, .22, n); turns = r.integers(2, 4, n)
        for k in range(n):
            f = float(np.clip((u - d[k]) / .78, 0, 1)); e = f * f * (3 - 2 * f); x, y = P0[k] + (P1[k] - P0[k]) * e; y += self.high * (.6 + .8 * d[k] / .22) * 4 * f * (1 - f) if f < 1 else 0; ph0, ph1 = (0 if F0[k] else np.pi), (0 if F1[k] else np.pi); ph = ph0 + (ph1 - ph0 + 2 * np.pi * turns[k]) * f if 0 < f < 1 else (ph1 if f >= 1 else ph0)
            y = min(y, max(self.cap, P1[k][1], P0[k][1])); idle = .18 * np.sin(t * 1.6 + k * 1.3) if f in (0., 1.) else 0; coin(g, x, y, self.r, ph + idle, v["a"])


# ------------------------------------------------------------------ hills
PK = np.array([math.comb(51, k) for k in range(52)], float) / 2 ** 51
class Hill(Canvas):
    """A million rounds of 51 tosses: how many show A. fill: how many rounds are in. tail: gold on the rounds that are at least as lopsided as 33 to 18."""
    base = dict(fill=0., tail=0.); Y0, HH, SX = -2.45, 47., .345
    x = staticmethod(lambda k: (k - 25.5) * Hill.SX)
    def rounds(self): return 10 ** int(6 * self["fill"] + 1e-6)          # 1, 10, 100, up to a million: few numbers, each of them readable
    def draw(self, g, v, t):
        n = self.rounds(); f = v["fill"]; r = np.random.default_rng(int(f * 400)); p = r.multinomial(max(n, 1), PK) / max(n, 1) if 0 < f < .999 else PK * (f > 0); grow = sm(0, .55, f); g.line([(-6.9, self.Y0 - .04), (6.9, self.Y0 - .04)], C["edge"], .035)
        for k in range(8, 44):
            h = p[k] * self.HH * grow; x = self.x(k); far = k >= 33 or k <= 18; hue = C["a"] if k > 25 else C["b"]; col = mixc(hue, C["gold"], v["tail"]) if far else hue * (1 - .52 * v["tail"])
            if h > .004: g.rect(x - .15, self.Y0, x + .15, self.Y0 + h, col, 1, (.12 + .8 * v["tail"] * far), .03)
        if 0 < f < 1:
            q = np.random.default_rng(int(t * 40)); m = int(30 + 160 * f); k = q.choice(52, m, p=PK); y = self.Y0 + PK[k] * self.HH * grow + q.random(m) ** .7 * (3.9 - self.Y0 - PK[k] * self.HH * grow); g.dots(self.x(k) + q.uniform(-.13, .13, m), y, C["pale"], .85, 3., .6)


class Leads(Canvas):
    """The lead of one side by luck alone. rows: (number of coins, height of the floor, scale). n0, n1: the coins of each row. show0, show1: their light. tail: gold from a lead of 15."""
    base = dict(n0=51., n1=169., show0=1., show1=0., tail=0., grow=1.); SX = .152
    def __init__(self, floors=(-2.75, .55), scale=26., start=0., **v): self.floors, self.tallness = floors, scale; super().__init__(start, **v)
    def draw(self, g, v, t):
        lead = np.arange(-41, 42, 2)
        for q, y0 in enumerate(self.floors):
            a, n = v[f"show{q}"], v[f"n{q}"]
            if a < .01: continue
            p = 2 / np.sqrt(2 * np.pi * n) * np.exp(-lead ** 2 / (2 * n)); g.line([(-6.7, y0 - .04), (6.7, y0 - .04)], C["edge"], .035, a)
            for l, z in zip(lead, p):
                far = abs(l) >= 15; h = z * self.tallness * v["grow"]; x = l * self.SX
                if h > .006: g.rect(x - .125, y0, x + .125, y0 + h, mixc(C["a"] if l > 0 else C["b"], C["gold"], v["tail"]) if far else (C["a"] if l > 0 else C["b"]) * (1 - .52 * v["tail"]), a, .1 + .7 * v["tail"] * far, .03)
            x = 14 * self.SX
            if v["tail"] > .01: [g.line([(z, y0 - .04), (z, y0 + 1.75)], C["gold"], .045, a * v["tail"], .6) for z in (-x, x)]


# ------------------------------------------------------------------ 27 equally good versions
SEED27 = 875          # chosen so that the 40 runs on screen are typical: 32 reach 80%, and none leaves the frame
_q = np.random.default_rng(SEED27); RUN = np.array(SUMS["one_typical_run"]) / 5; TRIES = np.vstack([RUN[None], _q.binomial(500, .77, (60, 27)) / 5])
def _together(n=40):
    """The same, but all 27 take one exam and tend to find the same questions hard (correlation 0.69)."""
    r = np.random.default_rng(9); out = []
    for _ in range(n): z = math.sqrt(.9) * r.standard_normal((500, 1)) + math.sqrt(.1) * r.standard_normal((500, 27)) < .738847; out.append(z.sum(0) / 5)
    return np.array(out)
TOGETHER = _together()


class Versions(Canvas):
    """go: how much of the exam is done. many: how many further runs have been played, share: the same with one exam for all, measured from the average. solo: only the best is left. sink: it takes a fresh exam."""
    base = dict(go=0., many=0., share=0., on=0., solo=0., sink=0., bar=0.); y = staticmethod(lambda p: -.5 + (p - 77) * .58); X = np.linspace(-5.15, 4.95, 27)
    def runs(self): return (TOGETHER - TOGETHER.mean(1, keepdims=True) + 77) if self["on"] > .5 else TRIES
    def vals(self):
        R_ = self.runs(); m = self["share"] if self["on"] > .5 else self["many"]; i = min(int(m), len(R_) - 1); f = sm(.0, .75, m - i); return R_[i] + (R_[min(i + 1, len(R_) - 1)] - R_[i]) * f
    def best(self): return float(self.vals().max())
    def draw(self, g, v, t):
        p = self.vals(); go = v["go"]; r = np.random.default_rng(int(t * 24)); done = max(go, .02); wob = (1 - go) ** .7 * 3.2 / math.sqrt(done * 6); shake = np.sin(t * 9 + np.arange(27) * 2.1) * np.sin(t * 5.3 + np.arange(27)) * min(wob, 3.) * (go < 1); val = 77 + (p - 77) * go + shake * (go > 0); win = int(np.argmax(p)); yl = self.y(77.)
        g.line([(-5.5, yl), (5.2, yl)], C["ink"], .07, .9, .3)
        if v["bar"] > .01: yb = self.y(80.); g.line([(-5.5, yb), (5.2, yb)], C["cream"], .07, v["bar"], .3, dash=[.22, .16])
        top = p.max() if go >= 1 else None
        if (v["many"] > .5 or v["on"] > .5) and v["solo"] < .5:
            m = v["share"] if v["on"] > .5 else v["many"]; past = self.runs()[:int(m) + 1].max(1); k = np.random.default_rng(1).uniform(5.6, 6.75, len(past)); g.dots(k, self.y(past), C["gold"], .8, 10., .8)
        for k in range(27):
            is_ = k == win and go >= .98; a = 1. if is_ else 1 - .80 * v["solo"]; q = val[k] if not is_ else val[k] + (77.2 - val[k]) * v["sink"]; x, y = self.X[k], self.y(q); hue = C["gold"] if is_ else C["b"] * 1.1; hue = mixc(hue, C["pale"], v["sink"]) if is_ else hue; g.line([(x, yl), (x, y)], hue, .13 + .09 * is_ + .10 * is_ * v["solo"], .75 * a, .2); g.disc(x, y, .175 + .12 * is_ + .16 * is_ * v["solo"], hue, a, .5 + .9 * is_)
