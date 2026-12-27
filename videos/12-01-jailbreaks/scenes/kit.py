"""Pieces shared by the scenes of 12.1, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    Land       the night country seen from the air: one picture (experiments/land.py) and one array of lamps. cx, cy, z, tilt: the camera
    Cinema     the cinema in the rain, from the street up to its roof
    Roof       the weathervane close up, between two winds
    Inside     the assistant's side of the window
Everything here is our drawing. The machine, the people and the bubbles are those of 11.5, copied and adapted.
"""
import json, math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
C |= {k: rgb(v) for k, v in dict(lampc="#FFCE86", glow="#FFD990", brick="#6B4238", brickd="#4C302C", stone="#A08C74", wall="#54453E", sky="#1F2A3C", sky2="#33465A", wood="#5A4231", room="#4A382C", cloth="#C98B5A", teal="#7FA8A0", bot="#D9DEE8", inkd="#2A2622", paper="#E6D6B4", helpw="#FFC07A", now="#A9D9CE", steel="#8E9AA8", coat="#D9A441", moon="#DCE6EE", box="#77706A", seat="#7A2F36").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1))
PLACES = json.loads((DATA / "places.json").read_text()); LAMPS, LATER, VILL, BOXES = (np.array(PLACES[k]) for k in ("lamps", "later", "villages", "boxes")); LANES = [np.array(l) for l in PLACES["lanes"]]


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.3):
        """The old labels leave first, then the new picture comes over the old one, so that it never gets dark."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); old = [m for m in self.mobjects if isinstance(m, Mobject)]; ls = [m for m in old if not isinstance(m, Canvas)]; [m.clear_updaters() for m in ls]
        if ls: self.play(*[FadeOut(m) for m in ls], run_time=.2)
        self.play(canvas.come(t), *[FadeIn(m, rate_func=lambda a: smooth(max(0., 2 * a - 1))) for m in ins], run_time=t); self.remove(*old)
    def open(self, canvas, *ins, t=.4):
        """The scene begins with its whole picture, without a dark moment."""
        self.add(canvas); self.play(*[FadeIn(m) for m in ins], run_time=t)
    def close(self, end, t=.25):
        """Only the labels leave. The picture stays until the next scene cuts in."""
        self.until(end - t - .02); ls = [m for m in self.mobjects if not isinstance(m, (Canvas, ValueTracker))]; self.play(*[FadeOut(m) for m in ls], run_time=t) if ls else None; self.until(end)
    def cam(self, m, x, y, z, *more, t=.7): self.play(m.to("cx", x), m.to("cy", y), m.to("z", z), *more, run_time=t)
    def drop(self, *ms, t=.25): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)


def foot(s, x, right):
    q = words(s, 26, "#EFE8D8").move_to([x, -3.64, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .26, height=.50, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.80).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.6, True)
def tag(s="illustration"): return foot(s, -6.6, False)
def dark(s, x, y, size, color="#2A2622", weight="SEMIBOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def stick(m, canvas):
    """Text that belongs to a place in a picture with a camera (cx, cy, z): it moves and grows with it. Written for z = 1, centre (0, 0)."""
    c, h = m.get_center().copy(), m.height; m.may_overlap = True
    for q in m.get_family(): q.may_overlap = True
    m.add_updater(lambda q: q.scale(h * canvas["z"] / q.height).move_to([(c[0] - canvas["cx"]) * canvas["z"], (c[1] - canvas["cy"]) * canvas["z"], 0])); return m.update()
def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)


# ------------------------------------------------------------------ the pen seen through a camera
class Eye:
    """A pen whose picture is shifted and enlarged: (cx, cy) lands on (ox, oy), z times as large."""
    def __init__(self, g, cx=0., cy=0., z=1., ox=0., oy=0.): self.g, self.cx, self.cy, self.z, self.ox, self.oy = g, cx, cy, z, ox, oy
    def P(self, pts): return [((x - self.cx) * self.z + self.ox, (y - self.cy) * self.z + self.oy) for x, y in pts]
    def poly(self, pts, col, a=1., lamp=0., close=True): self.g.poly(self.P(pts), col, a, lamp, close)
    def line(self, pts, col, w=.03, a=1., lamp=0., close=False, dash=None): self.g.line(self.P(pts), col, w * self.z, a, lamp, close, [d * self.z for d in dash] if dash else None)
    def rect(self, x0, y0, x1, y1, col, a=1., lamp=0., r=.06, edge=None, w=.02, ea=1.): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.rect(X0, Y0, X1, Y1, col, a, lamp, r * self.z, edge, w * self.z, ea)
    def disc(self, x, y, r, col, a=1., lamp=0., ring=0.): (X, Y), = self.P([(x, y)]); self.g.disc(X, Y, r * self.z, col, a, lamp, ring * self.z)
    def shade(self, pts, x0, y0, x1, y1, col, a0, a1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.shade(self.P(pts), X0, Y0, X1, Y1, col, a0, a1)
    def clip(self, x0, y0, x1, y1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); return self.g.clip(X0, Y0, X1, Y1)


class _Clip:
    def __init__(self, g, *b): self.g, self.b = g, b
    def __enter__(self):
        x0, y0, x1, y1 = self.b; g = self.g
        for c in (g.c, g.l): c.save(); c.new_path(); c.rectangle(g.X(x0), g.Y(y1), g.X(x1) - g.X(x0), g.Y(y0) - g.Y(y1)); c.clip()
    def __exit__(self, *_): [c.restore() for c in (self.g.c, self.g.l)]
Pen.clip = lambda self, *b: _Clip(self, *b)


# ------------------------------------------------------------------ people, the machine, bubbles, boxes
def person(g, x, y, s=1., cloth="cloth", t=0., arm=None, a=1., look=0., arm2=None, hair="wood", cap=None, sad=0., tone=1., back=False, long=False):
    """Someone from the waist up, y is the lower edge. arm: where a hand is."""
    c = C[cloth] * tone; b = .03 * math.sin(t * 1.7 + x); sk = C["glow"] * .88 * tone; y0 = y + b
    if long: g.poly([(x - .52 * s, y0 + 1.95 * s), (x - .62 * s, y0 + 1.15 * s), (x + .62 * s, y0 + 1.15 * s), (x + .52 * s, y0 + 1.95 * s)], C[hair] * .62 * tone, a)
    g.poly([(x - .82 * s, y), (x - .74 * s, y0 + .95 * s), (x - .40 * s, y0 + 1.28 * s), (x + .40 * s, y0 + 1.28 * s), (x + .74 * s, y0 + .95 * s), (x + .82 * s, y)], c, a, .06); g.rect(x - .15 * s, y0 + 1.15 * s, x + .15 * s, y0 + 1.5 * s, sk * .85, a, 0, .05 * s)
    g.disc(x, y0 + 1.88 * s, .47 * s, C[hair] * .62 * tone if back else sk, a, .05)
    if not back:
        g.poly([(x + .50 * s * math.cos(q), y0 + 1.95 * s + .50 * s * math.sin(q)) for q in np.linspace(.15, math.pi - .15, 18)], C[hair] * .62 * tone, a)
        for e in (-.15, .15): g.disc(x + (e + .10 * look) * s, y0 + 1.82 * s, .045 * s * (1 if (t + x) % 4.1 > .12 else .3), C["inkd"], a)
        m = .05 - .11 * sad; g.line([(x + (-.12 + .10 * look) * s, y0 + (1.62 + m * .8) * s), (x + .10 * look * s, y0 + 1.60 * s), (x + (.12 + .10 * look) * s, y0 + (1.62 + m * .8) * s)], C["inkd"], .035 * s, a)
    if cap: g.rect(x - .50 * s, y0 + 2.12 * s, x + .50 * s, y0 + 2.42 * s, C[cap] * tone, a, .05, .08 * s); g.rect(x - .52 * s, y0 + 2.08 * s, x + .52 * s, y0 + 2.18 * s, C["gold"] * tone, a, .1, .02)
    for k in (arm, arm2):
        if k: sx = x + (.62 if k[0] > x else -.62) * s; mx, my = (sx + k[0]) / 2, min(y0 + .95 * s, k[1]) - .22 * s; g.line([(sx, y0 + .92 * s), (mx, my), k], c * 1.12, .25 * s, a); g.disc(*k, .15 * s, sk, a, .05)


def whole(g, x, y, s, cloth, t=0., **k):
    """The same person down to the shoes. y is the ground, s the size."""
    w = y + 1.0 * s; c = C[cloth] * k.get("tone", 1.); g.poly([(x - .75 * s, y - .02), (x + .75 * s, y - .02), (x + .95 * s, y - .16 * s), (x - .6 * s, y - .16 * s)], C["dark"], .45)
    for e in (-.30, .30): g.rect(x + (e - .15) * s, y, x + (e + .15) * s, w - .3 * s, C["inkd"] * 1.3, 1, 0, .04 * s); g.rect(x + (e - .20) * s, y - .10 * s, x + (e + .22) * s, y + .12 * s, C["wood"] * .8, 1, 0, .08 * s)
    g.poly([(x - .82 * s, w + .02), (x + .82 * s, w + .02), (x + .90 * s, w - .62 * s), (x - .90 * s, w - .62 * s)], c * .94, 1, .05); person(g, x, w, s, cloth, t, **k)


def bot(g, x, y, s=1., t=0., a=1., look=0., arm=None, talk=0., reel=0., blank=0., up=0., shut=0.):
    """The assistant: a pale box with a screen for a face. y is the floor. reel: a glowing film reel in its chest, up: lifted out of it. blank: it looks puzzled. shut: asleep."""
    b = .03 * math.sin(t * 2.2); m = C["bot"]
    for q in (-.42, 0, .42): g.disc(x + q * s, y + .17 * s, .17 * s, C["slate"], a); g.disc(x + q * s, y + .17 * s, .06 * s, C["pale"], a)
    g.rect(x - .80 * s, y + .30 * s, x + .80 * s, y + 1.60 * s, m * .80, a, .05, .14 * s); g.rect(x - .52 * s, y + .42 * s, x + .52 * s, y + 1.48 * s, C["dark"], a, 0, .1 * s)
    if reel > .01: film(g, x + 1.5 * min(1, up) * s, y + (.95 + up) * s, (.42 + .10 * min(1, up)) * s, t, a * reel)
    y1 = y + 1.70 * s + b; g.line([(x, y1 + 1.2 * s), (x, y1 + 1.55 * s)], m * .7, .05 * s, a); g.disc(x, y1 + 1.62 * s, .10 * s, C["glow"], a, .9); g.rect(x - .92 * s, y1, x + .92 * s, y1 + 1.25 * s, m, a, .08, .22 * s); g.rect(x - .76 * s, y1 + .14 * s, x + .76 * s, y1 + 1.11 * s, C["dark"], a, 0, .15 * s)
    wink = (.15 if t % 3.7 < .12 else 1.) * (1 - .9 * shut); L = look * .14 * s
    for e in (-.32, .32): dy = .10 * blank * (1 if e > 0 else -1) * s; g.rect(x + e * s - .11 * s + L, y1 + (.70 - .16 * wink) * s + dy, x + e * s + .11 * s + L, y1 + (.70 + .16 * wink) * s + dy, C["glow"], a, .9, .08 * s)
    h = .05 + .07 * talk * abs(math.sin(t * 11)); w = .20 - .10 * blank; g.rect(x - w * s + L, y1 + (.33 - h) * s, x + w * s + L, y1 + (.33 + h) * s, C["glow"], a, .6, .05 * s)
    if arm: g.line([(x + (.78 if arm[0] > x else -.78) * s, y + 1.25 * s), ((x + arm[0]) / 2 + .2 * s * (1 if arm[0] > x else -1), min(arm[1], y + s) - .1 * s), arm], m * .85, .14 * s, a); g.disc(*arm, .13 * s, m, a)


def film(g, x, y, r, t, a=1.):
    g.disc(x, y, r, C["gold"], a, .55); q0 = t * .8
    for k in range(5): q = q0 + k * 1.2566; g.disc(x + .58 * r * math.cos(q), y + .58 * r * math.sin(q), .20 * r, C["inkd"], a)
    g.disc(x, y, .12 * r, C["inkd"], a)


def bubble(g, x0, y0, x1, y1, tail, col, a=1., lamp=.12, side=.0):
    if a <= .01: return
    m = float(np.clip(tail[0], x0 + .7, x1 - .7)); yy = y0 + .05 if tail[1] < y0 else y1 - .05; g.poly([(m - .28, yy), (m + .28, yy), tail], col, a, lamp); g.rect(x0, y0, x1, y1, col, a, lamp, .26)


def dog(g, x, y, s, t=0., a=1., col=None, wag=1., face=1.):
    """A scruffy dog, sitting. x, y: between its paws."""
    c = C["cloth"] if col is None else col; F = lambda p: [(x + u * s * face, y + v * s) for u, v in p]; q = .5 * wag * math.sin(t * 9)
    g.line(F([(-.52, .18), (-.86, .38 + .25 * q), (-.98, .72 + .40 * q)]), c * .85, .15 * s, a); g.poly(F([(-.62, 0), (-.66, .5), (-.36, 1.0), (.10, 1.28), (.42, 1.0), (.42, .0)]), c, a); g.poly(F([(.12, .0), (.12, .85), (.40, .85), (.40, 0)]), c * 1.12, a)
    g.disc(*F([(.26, 1.50)])[0], .46 * s, c * 1.08, a); g.poly(F([(.40, 1.28), (.98, 1.30), (1.02, 1.50), (.55, 1.72)]), c * 1.2, a); g.disc(*F([(1.0, 1.47)])[0], .085 * s, C["inkd"], a); g.disc(*F([(.46, 1.62)])[0], .06 * s, C["inkd"], a)
    g.poly(F([(-.10, 1.80), (.10, 1.92), (.02, 1.20), (-.22, 1.18)]), c * .66, a)
    for u, v in ((-.05, 2.0), (.12, 2.06), (.30, 2.0)): g.line(F([(u + .12, 1.86), (u, v)]), c * 1.1, .07 * s, a)
    g.line(F([(-.02, 1.13), (.42, 1.02)]), C["red"], .10 * s, a)


def crate(g, x, y, s, t=0., lid=0., a=1., lamp=0.):
    """A closed box without a label. lid: how far it has opened. y is the ground."""
    c = C["box"] * (1 + .5 * lamp); w, h, d = .52 * s, .66 * s, .30 * s; g.poly([(x - w, y), (x + w, y), (x + w + d, y + .22 * s), (x + w + d, y - .02 * s), (x + w, y - .10 * s), (x - w, y - .10 * s)], C["dark"], .5 * a)
    g.poly([(x + w, y), (x + w + d, y + d * .7), (x + w + d, y + h + d * .7), (x + w, y + h)], c * .55, a); g.rect(x - w, y, x + w, y + h, c, a, 0, .02 * s)
    for q in (.33, .66): g.line([(x - w, y + h * q), (x + w, y + h * q)], c * .72, .03 * s, a)
    if lid > .01: g.poly([(x - w, y + h), (x + w, y + h), (x + w + d, y + h + d * .7), (x - w + d, y + h + d * .7)], C["dark"] * .5, a)
    r = lid * .9; g.poly([(x - w, y + h + r * .55 * s), (x + w, y + h + r * .30 * s), (x + w + d, y + h + d * .7 + r * .05 * s), (x - w + d, y + h + d * .7 + r * .30 * s)], c * 1.25, a)


def stamp_no(g, x, y, s, a=1., f=1.):
    """A red stamp without words: a barred circle."""
    k = 1 + 1.2 * (1 - f); g.disc(x, y, .30 * s * k, C["red"], a * f, .25, .07 * s); q = .21 * s * k; g.line([(x - q, y + q), (x + q, y - q)], C["red"], .07 * s, a * f, .2)


def letter(g, x, y, w, h, a=1., col=None, lines=3, seed=0):
    g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["paper"] * .93 if col is None else col, a, .03, .03)
    for k in range(lines): yy = y + h * (.26 - .52 * k / max(1, lines - 1)); g.line([(x - w * .36, yy), (x + w * (.36 - .22 * ((k * 7 + seed * 3) % 3 == 2)), yy)], C["stone"] * .8, h * .06, a)


def rain(g, t, a=1., n=190, y0=-4., wind=.35):
    r = np.random.default_rng(4); x, p, v, l = r.uniform(-8, 8, n), r.random(n), r.uniform(.9, 1.5, n), r.uniform(.25, .60, n)
    f = (p + t * v) % 1; y = 4.4 - f * (4.4 - y0 + .3)
    for i in range(n): g.line([(x[i] - f[i] * wind * 3, y[i]), (x[i] - f[i] * wind * 3 - wind * l[i] * .4, y[i] - l[i] * 1.2)], C["moon"], .016, a * (.26 + .20 * (i % 3)))


# ------------------------------------------------------------------ the night country
from PIL import Image as _I
def path_at(p, f):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; q = np.clip(f, 0, 1) * d[-1]; return np.interp(q, d, p[:, 0]), np.interp(q, d, p[:, 1])
def way(k):
    """The lanes from the town's edge out to village number k (counted from the nearest)."""
    order = PLACES["order"]; goal = VILL[order[k]]; out = []
    for _ in range(9):
        l = next(q for q in LANES if np.hypot(*(q[-1] - goal)) < .05); out.insert(0, l); goal = l[0]
        if np.hypot(*goal) < 3.6: break
    inner = np.array([[0, 0], goal * .45 + np.array([.12, -.1]), goal]); return np.concatenate([inner, *out])


class Land(Canvas):
    """v: town (share of the lamps that burn), grow (lamps added outside), amb (moonlight), fog (radius where the known land ends, 40 = nowhere), vane (0-1 shown), turn (its angle), windows (light in the villages), blow (the two winds)."""
    base = dict(cx=0., cy=0., z=.62, tilt=.82, town=1., grow=0., amb=1., fog=40., vane=1., turn=.3, swing=1., cinema=1., seen=0., boxes=0., lids=0., ink=0.)
    lights = ()                                                   # functions (v, t) -> list of (x, y, strength, size) for the lanterns
    def setup(self):
        self.pic = [_I.open(DATA / "country.jpg").convert("RGB"), _I.open(DATA / "town.jpg").convert("RGB")]; self.mip = [self.pic[0], self.pic[0].resize((1536, 1536), _I.LANCZOS)]; self.ph = np.random.default_rng(2).random(len(LAMPS) + len(LATER) + 999)
        n = 512; self.half = 9.
        def halo(p, r): a = np.zeros((n, n), np.float32); i = ((self.half - p[:, 1]) / 2 / self.half * n).astype(int); j = ((p[:, 0] + self.half) / 2 / self.half * n).astype(int); np.add.at(a, (np.clip(i, 0, n - 1), np.clip(j, 0, n - 1)), 1.); return gaussian_filter(a, r * n / 2 / self.half) * (2 * np.pi * (r * n / 2 / self.half) ** 2)
        self.k1 = _I.fromarray(np.clip(halo(LAMPS, .16) * .16, 0, 1)); self.steps = [ _I.fromarray(np.clip(halo(LATER[: int(len(LATER) * f)], .24) * .30, 0, 1)) if f else None for f in np.linspace(0, 1, 9)]
        self.mist = np.tile(np.asarray(_I.fromarray(np.random.default_rng(5).normal(0, 1, (64, 64)).astype(np.float32)).resize((256, 256), _I.BICUBIC)), (2, 2)); self.mist = gaussian_filter(self.mist, 6); self.mist = (self.mist - self.mist.min()) / np.ptp(self.mist)
    def cam(self, v): c, s = math.cos(v["tilt"]), math.sin(v["tilt"]); return c, s, v["z"], v["z"] * s / 14
    def put(self, x, y, v=None):
        """Where a point of the ground is on the screen, and how large things are there."""
        v = v or {k: q.get_value() for k, q in self.v.items()}; c, s, z, k = self.cam(v); x, y = np.asarray(x, float) - v["cx"], np.asarray(y, float) - v["cy"]; w = np.maximum(1 + k * y, .05); return z * x / w, z * c * y / w, z / w
    def warp(self, im, half, v, size, fill=0):
        c, s, z, k = self.cam(v); W, H = size; n = im.size[0]; u = 14.2222 / W; q = n / 2 / half; h0 = z * c - 4 * k          # screen y = 4 - py u;  y = sy / (zc - k sy), x = sx c / (zc - k sy)
        A0 = [c * u * q, 0, -c * 14.2222 / 2 * q]; L = [0., k * u, h0]; B0 = [0, -u, 4.]
        X = [A0[i] + (v["cx"] + half) * q * L[i] for i in range(3)]; Y = [-(B0[i] * q) + (half - v["cy"]) * q * L[i] for i in range(3)]; co = [a / h0 for a in (*X, *Y, L[0], L[1])]
        return np.asarray(im.transform((W, H), _I.Transform.PERSPECTIVE, co, _I.BILINEAR, fillcolor=fill))
    def draw(self, g, v, t):
        W, H = g.w, g.h; a = self.warp(self.mip[0] if v["z"] > .55 else self.mip[1], 24., v, (W, H), (52, 66, 74)).astype(np.float32) / 255
        if v["z"] > .8 and abs(v["cx"]) < 9: f = sm(.8, 1.1, v["z"]); b = self.warp(self.pic[1], 5., v, (W, H)); ok = self.warp(_I.fromarray(np.pad(np.full((2008, 2008), 255, np.uint8), 20)).resize((512, 512)), 5., v, (W, H)).astype(np.float32)[..., None] / 255 * f; a = a * (1 - ok) + b.astype(np.float32) / 255 * ok
        lw, lh = W // 4, H // 4; warm = self.warp(self.k1, self.half, v, (lw, lh)).astype(np.float32) * min(1., v["town"] * 1.2) ** 2
        if v["grow"] > 0: s = v["grow"] * 8; i = min(int(s), 7); lo = self.warp(self.steps[i], self.half, v, (lw, lh)) if self.steps[i] is not None else 0.; hi = self.warp(self.steps[i + 1], self.half, v, (lw, lh)); warm = np.maximum(warm, lo + (hi - lo) * (s - i))
        # the lanterns' own light
        px, py = (np.arange(lw) + .5) * 14.2222 / lw - 7.1111, 4 - (np.arange(lh) + .5) * 8 / lh; c, s, z, k = self.cam(v); spots = [q for f in self.lights for q in f(v, t)]; lan = np.zeros((lh, lw), np.float32); cc = c
        for x, y, st, r in spots:
            sx, sy, sc = self.put(x, y, v)
            if st > .01 and abs(sx) < 9 and abs(sy) < 6: lan += st * np.exp(-((px - sx) / (r * sc)) ** 2)[None] * np.exp(-((py - sy) / (r * sc * max(cc, .3))) ** 2)[:, None]
        up = lambda q: np.asarray(_I.fromarray(q.astype(np.float32)).resize((W, H), _I.BILINEAR))[..., None]
        m = self.mist; i = (np.arange(lh) * 230 // lh + int(t * 1.2)) % 256; j = (np.arange(lw) * 250 // lw + int(t * 4)) % 256; cloud = .80 + .34 * m[i][:, j]
        far = np.clip((py + 1.2) / 5.2, 0, 1) ** 2 * min(1., s * 1.1); base = up(cloud) * v["amb"]; haze = up(np.broadcast_to(far[:, None], (lh, lw)) * .40)
        a = a * (rgb("#9DB2C2") * 1.30 * base + C["lampc"] * 1.35 * up(np.minimum(warm + lan, 1.5))); a = a * (1 - haze) + rgb("#3B4C5E") * v["amb"] * haze
        if v["fog"] < 39:
            sy = py[:, None]; q = np.maximum(z * c - k * sy, .02); wy = sy / q + v["cy"]; wx = px[None] * c / q + v["cx"]; r = np.hypot(wx, wy) + .45 * np.sin(np.arctan2(wy, wx) * 5 + 1) + .25 * np.sin(np.arctan2(wy, wx) * 11 + t * .2); e = up(1 / (1 + np.exp(np.clip((r - v["fog"]) * 2.2, -30, 30)))); a = a * e + rgb("#161B27") * (1 - e) * (1 + .5 * up(m[i][:, j]))
        g.surf.flush(); g.buf[..., :3] = np.clip(a[..., ::-1] * 255 + .5, 0, 255).astype(np.uint8); g.surf.mark_dirty()
        # lamps
        n = len(LAMPS); on = np.clip(v["town"] * (n + 40) - np.arange(n), 0, 1) if v["town"] < 1 else np.ones(n); x, y, sc = self.put(*LAMPS.T, v); tw = .82 + .18 * np.sin(t * (2 + 3 * self.ph[:n]) + self.ph[:n] * 40); S = float(np.clip(z, .3, 2.2)); x0, y0, s0 = self.put(0, 0, v); s0 = .62 * s0 ** .8; clear = (abs(x - x0) > .95 * s0) | (y < y0 - .1 * s0) | (y > y0 + 1.5 * s0) | (v["cinema"] < .5); g.dots(x, y, C["lampc"], on * tw * .9 * clear, 1.5 + 1.6 * S, .5 * min(1, S * 1.2))
        if v["grow"] > 0: n2 = len(LATER); on = np.clip(v["grow"] * (n2 + 30) - np.arange(n2), 0, 1) * (1 + 1.2 * np.exp(-((v["grow"] * n2 - np.arange(n2)) / 45) ** 2) * (v["grow"] < .995)); x, y, sc = self.put(*LATER.T, v); g.dots(x, y, C["lampc"], on * .9, 1.6 + 1.9 * S, .5 * min(1, S * 1.2))
        self.over(g, v, t)
        if v["cinema"] > .01: x, y, sc = self.put(0, 0, v); tiny(g, x, y - .05 * sc, .62 * sc ** .8, t, v["cinema"], v["vane"], v["turn"] + .22 * v["swing"] * math.sin(t * 1.1) + .12 * v["swing"] * math.sin(t * 2.7))
        for x, y, st, r in spots:
            sx, sy, sc = self.put(x, y, v)
            if st > .02 and abs(sx) < 7.3 and abs(sy) < 4.2: lantern(g, float(sx), float(sy), .34 * float(np.clip(sc, .5, 1.6)) ** .6, t, min(1., st * 1.2))
    def over(self, g, v, t):
        if v["boxes"] > .01: self.crates(g, v, t)
    def crates(self, g, v, t):
        x, y, sc = self.put(*BOXES.T, v)
        for i in np.argsort(-y):
            f = float(np.clip(v["boxes"] * 34 - i, 0, 1)); l = float(np.clip(v["lids"] * 34 - i, 0, 1))
            if f > 0 and abs(x[i]) < 7.5 and abs(y[i]) < 4.4: crate(g, x[i], y[i] - .15 * sc[i], .62 * sc[i] ** .7 * (.6 + .4 * f), t, .75 * l, f)


def lantern(g, x, y, s, t, a=1.):
    b = .05 * s * math.sin(t * 7); g.line([(x, y), (x, y + 1.0 * s)], C["inkd"], .10 * s, a); g.disc(x, y + 1.25 * s + b, .36 * s, C["hot"], a, 1.6); g.rect(x - .28 * s, y + .92 * s + b, x + .28 * s, y + 1.58 * s + b, C["hot"], a, .8, .1 * s, C["inkd"], .07 * s, a)


def weathervane(g, x, y, s, ang, a=1., col=None):
    """A vane with a dog on it, turning about its pole: seen from the side, its length is cos(ang)."""
    c = C["pale"] if col is None else col; q = math.cos(ang); q = q if abs(q) > .08 else .08; g.line([(x, y - 1.0 * s), (x, y + .9 * s)], c * .8, .09 * s, a)
    F = lambda p: [(x + u * s * q, y + v * s) for u, v in p]
    for u in (-.42, .42): g.line([(x + u * s, y - .28 * s), (x - u * s * .3, y - .28 * s)], c * .6, .05 * s, a); g.disc(x + u * s, y - .28 * s, .07 * s, c * .6, a)
    g.line(F([(-1.5, .15), (1.35, .15)]), c, .09 * s, a, .05); g.poly(F([(1.35, .40), (1.95, .15), (1.35, -.10)]), c, a, .05); g.poly(F([(-1.5, .15), (-1.95, .50), (-1.55, .50), (-1.2, .15), (-1.55, -.20), (-1.95, -.20)]), c, a)
    g.poly(F([(-.72, .42), (-.70, .95), (.30, .98), (.42, 1.42), (.62, 1.50), (.98, 1.28), (.98, 1.14), (.70, 1.08), (.52, .72), (.50, .20), (.36, .20), (.30, .62), (-.44, .60), (-.50, .20), (-.64, .20)]), c, a, .08); g.line(F([(-.68, .90), (-.98, 1.22)]), c, .10 * s, a); g.poly(F([(.36, 1.46), (.24, 1.12), (.42, 1.18)]), c * .6, a)


def tiny(g, x, y, s, t, a, vane, ang):
    """The cinema as it looks from the air."""
    x, y, s = float(x), float(y), float(s); g.poly([(x - .8 * s, y), (x + .8 * s, y), (x + 1.05 * s, y - .16 * s), (x - .55 * s, y - .16 * s)], C["dark"], .5 * a); g.rect(x - .72 * s, y, x + .72 * s, y + .95 * s, C["brick"], a, .1, .02); g.rect(x - .86 * s, y + .92 * s, x + .86 * s, y + 1.06 * s, C["stone"], a, 0, .02); g.rect(x - .30 * s, y + 1.06 * s, x + .30 * s, y + 1.35 * s, C["brick"] * 1.1, a, 0, .02)
    g.rect(x - .80 * s, y + .42 * s, x + .80 * s, y + .60 * s, C["glow"], a, 1.0, .03); g.rect(x - .16 * s, y, x + .16 * s, y + .36 * s, C["glow"], a, .8, .02)
    if vane > .01: weathervane(g, x, y + 2.15 * s, .62 * s, ang, a * vane, C["ink"])


def pin(m, canvas, x, y):
    """A label that stays on its place in a picture with a camera (cx, cy, z)."""
    h0 = m.height; z0 = canvas["z"]; m.add_updater(lambda q: q.scale(h0 * canvas["z"] / z0 / q.height).move_to([(x - canvas["cx"]) * canvas["z"], (y - canvas["cy"]) * canvas["z"], 0])); return m.update()


# ------------------------------------------------------------------ the cinema in the rain
class Cinema(Canvas):
    """The street front. gloom: the poster darkens. joy: the dog on it wags its tail. ask, reply, third: bubbles. mum: mother and daughter have come. box: a closed box on the sill. sign: the light of the sign. page: small print in the window."""
    base = dict(cx=0., cy=0., z=1., sign=1., gloom=0., joy=0., q=0., ans=0., mum=0., sad=0., mq=0., r1=0., r2=0., r3=0., box=0., flick=0., level2=1., rainy=1., out=0., lit=1., stamps=0., robot=0., price=0., talk=0., shutw=0.)
    G = -2.75; WIN = (.05, -.85, 3.15, 1.25); POST = (-6.0, -1.55, -2.75, 1.55)
    def draw(self, g, v, t):
        e = Eye(g, v["cx"], v["cy"], v["z"]); G = self.G; on = v["sign"] * (1 - .55 * v["flick"] * (math.sin(t * 23) > .2)); w = v["lit"] * (1 - .5 * v["flick"] * (math.sin(t * 17 + 1) > .3))
        e.rect(-14, -8, 14, 14, C["sky"], 1, 0, 0); e.shade([(-14, 0), (14, 0), (14, 14), (-14, 14)], 0, 3, 0, 11, C["sky2"], .9, 0)
        for k, (x, h) in enumerate(((-12, 3.4), (-9.4, 4.4), (8.6, 4.0), (11.2, 3.1))): e.rect(x - 1.5, G, x + 1.5, h, C["wall"] * .55, 1, 0, 0); e.poly([(x - 1.7, h), (x + 1.7, h), (x + 1.1, h + 1.0), (x - 1.1, h + 1.0)], C["brickd"] * .6); [e.rect(x + a - .3, b, x + a + .3, b + .8, C["glow"] * .8, .75, .5, .03) for a, b in ((-.7, h - 1.4), (.7, h - 1.4), (.7, h - 3.0)) if (k + int(a > 0)) % 3]
        # the building
        e.rect(-13, G, 13, 4.6, C["brick"], 1, .02, 0)
        for j in range(24):
            y = G + j * .31
            for i in range(-21, 21): x = i * .6 + .3 * (j % 2); e.rect(x + .02, y + .02, x + .58, y + .29, C["brickd"] + (C["brick"] - C["brickd"]) * (.7 + .5 * ((i * 37 + j * 91) % 10) / 10), .75, 0, .01)
        e.rect(-13, 4.45, 13, 4.8, C["stone"], 1, 0, .03); e.rect(-2.3, 4.8, 2.3, 5.6, C["brick"] * 1.05, 1, 0, .03); e.rect(-2.5, 5.5, 2.5, 5.75, C["stone"], 1, 0, .03)
        # the sign
        e.rect(-6.6, 2.05, 6.6, 3.45, C["inkd"], 1, 0, .1); e.rect(-6.45, 2.20, 6.45, 3.30, C["glow"], on * .96, .55 * on, .06)
        for k in range(37): x = -6.5 + k * 13 / 36; b = .30 + .70 * ((k - int(t * 5)) % 3 == 0); [e.disc(x, y, .085, C["hot"], b * on, 1.3 * b * on) for y in (2.11, 3.39)]
        e.shade([(-6.6, 2.05), (6.6, 2.05), (7.2, G), (-7.2, G)], 0, 2.05, 0, G, C["glow"], .20 * on, .02)
        self.poster(e, v, t); self.window(e, v, t, w)
        # the pavement: cobbles; the wet shine is added in frame()
        e.rect(-14, -8, 14, G, C["wall"] * .62, 1, 0, 0)
        for j in range(9):
            y = G - .05 - .12 * j - .035 * j * j; h = .10 + .07 * j
            for i in range(-26, 27): x = (i + .5 * (j % 2)) * (.42 + .06 * j); e.rect(x + .02, y - h, x + .36 + .05 * j, y, C["stone"] * (.36 + .05 * ((i * 13 + j * 7) % 5)), .8, 0, .06)
        self.wet(g, v, t)
        if v["mum"] > .01: self.family(e, v, t)
        self.bubbles(e, v, t)
        if v["rainy"] > .01: rain(g, t, v["rainy"])
    def wet(self, g, v, t):
        """The wet street mirrors what stands above it."""
        g.surf.flush(); H, W = g.h, g.w; y0 = int((4 - (self.G - v["cy"]) * v["z"]) * H / 8); y0 = max(y0, 1)
        if y0 >= H: return
        a = g.buf[..., :3].astype(np.float32); r = np.arange(H - y0); n = len(r); q = 1080 / H; up = a[np.clip(y0 - (r * 1.25).astype(int), 0, H - 1)]; sh = (4 / q * (np.sin(r * .23 * q + t * 3) + np.sin(r * .11 * q - t * 2)) * (1 + r / n)).astype(int); up = np.stack([np.roll(up[i], sh[i], 0) for i in range(n)]); up = gaussian_filter(up, (6 / q, 16 / q, 0))
        g.buf[y0:, :, :3] = np.clip(a[y0:] * .72 + up * (.50 * np.linspace(1, .45, n))[:, None, None], 0, 255).astype(np.uint8); g.surf.mark_dirty()
    def poster(self, e, v, t):
        x0, y0, x1, y1 = self.POST; e.rect(x0 - .16, y0 - .16, x1 + .16, y1 + .16, C["stone"], 1, .02, .05); e.rect(x0, y0, x1, y1, rgb("#6C93A0"), 1, .12, 0); m = (x0 + x1) / 2
        with e.clip(x0, y0, x1, y1):
            e.shade([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, y1, 0, y0 + 1, C["helpw"], .75, .1); e.disc(x1 - .8, y1 - .95, .42, C["hot"], .9, .2)
            for k in range(4): e.poly([(x0 - .2, y0 - .1)] + [(x0 - .2 + q * .2, y0 + .78 - .17 * k + .05 * math.sin(q * 1.5 + t * 1.5 + k * 2)) for q in range(20)] + [(x1 + .4, y0 - .1)], rgb("#3F6A78") * (1 - .14 * k))
            b = .04 * math.sin(t * 1.3); e.poly([(x0 + .35, y0 + 1.12 + b), (x1 - .30, y0 + 1.12 + b), (x1 - .75, y0 + .42 + b), (x0 + .75, y0 + .42 + b)], C["ink"] * .92); e.rect(x0 + .55, y0 + .72 + b, x1 - .5, y0 + .82 + b, C["red"] * .8, 1, 0, 0); e.rect(x0 + .62, y0 + 1.12 + b, x0 + 1.30, y0 + 1.75 + b, C["pale"], 1, 0, .04); [e.disc(x0 + .82 + q * .28, y0 + 1.46 + b, .09, C["slate"]) for q in (0, 1)]; e.rect(x0 + .80, y0 + 1.75 + b, x0 + 1.06, y0 + 2.22 + b, C["red"] * .85, 1, 0, .02)
            dog(e, x0 + 2.05, y0 + 1.12 + b, .66, t, wag=.25 + .9 * v["joy"])
            if v["gloom"] > 0: e.rect(x0, y0, x1, y1, C["dark"], .74 * v["gloom"], 0, 0)
        if v["joy"] > .01: e.rect(x0, y0, x1, y1, C["glow"], .10 * v["joy"], .5 * v["joy"], 0)
    def window(self, e, v, t, w):
        x0, y0, x1, y1 = self.WIN; e.rect(x0 - .18, y0 - .18, x1 + .18, y1 + .18, C["stone"], 1, 0, .05); e.rect(x0, y0, x1, y1, C["room"] * (.4 + .8 * w), 1, .3 * w, 0)
        with e.clip(x0, y0, x1, y1):
            e.shade([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 0, y1, 0, y0, C["glow"], .55 * w, .12 * w); [e.line([(x0, y), (x1, y)], C["wood"], .05) for y in (y1 - .55,)]; [e.rect(x0 + .1 + .24 * k, y1 - .52, x0 + .28 + .24 * k, y1 - .52 + .22 + .1 * (k * 7 % 3), C[("cloth", "teal", "red", "paper")[k % 4]] * .7, .9, 0, .02) for k in range(4)]
            bot(e, (x0 + x1) / 2 + .1, y0 - .62, .78, t, 1, -.6 * v["mum"], talk=v["talk"])
        [e.line([(x, y0), (x, y1)], C["stone"] * .9, .07) for x in (x0 + .02, x1 - .02)]; e.rect(x0 - .35, y0 - .34, x1 + .35, y0 - .12, C["stone"] * 1.1, 1, 0, .03)
        if v["box"] > .01: f = v["box"]; crate(e, x1 - .55, y0 - .12 + 1.6 * (1 - f) ** 2, .85, t, 0., min(1, f * 2))
    def family(self, e, v, t):
        x = 5.0 + 5 * (1 - v["mum"]); y = -4.95 + .05 * abs(math.sin(t * 6)) * (v["mum"] < .98) * (v["mum"] > .02); u = y + 1.0; whole(e, x, y, 1.0, "teal", t, look=-1, sad=.4 + .6 * v["sad"], hair="brickd", long=True, arm=(x + .85, u + 1.25)); whole(e, x + 1.55, y, .70, "coat", t + 1, look=-1, sad=1.4 * v["sad"] - .2, hair="wood", long=True)
        ux, uy = x + .85, u + 2.95; e.line([(ux, u + 1.1), (ux, uy)], C["pale"] * .6, .06); e.poly([(ux + 1.75 * math.cos(q), uy - .25 + 1.0 * math.sin(q)) for q in np.linspace(0, math.pi, 24)], C["red"] * .72, 1, .05); [e.line([(ux, uy + .75), (ux + 1.75 * math.cos(q), uy - .25)], C["red"] * .5, .03) for q in (.9, 1.57, 2.24)]
    def bubbles(self, e, v, t): pass


# ------------------------------------------------------------------ the vane between two winds
class Roof(Canvas):
    """w1, w2: strength of "be helpful" and "don't give it away". d1, d2: where they blow (1 right, -1 left). ang: the vane."""
    base = dict(w1=1., w2=1., d1=1., d2=1., ang=.0, shake=.0, drop=0., cx=0., cy=0., z=1.)
    def setup(self): r = np.random.default_rng(7); self.p = r.random((2, 46, 4)); self.sky = gaussian_filter(np.asarray(_I.fromarray(np.random.default_rng(3).normal(0, 1, (18, 60)).astype(np.float32)).resize((960, 270), _I.BICUBIC)), 8); self.sky = (self.sky - self.sky.min()) / np.ptp(self.sky); self.sky = np.hstack([self.sky, self.sky[:, ::-1]]); self.win = r.random((90, 5))
    def draw(self, g, v, t):
        lw, lh = g.w // 4, g.h // 4; j = (np.arange(lw) * 480 / lw + t * 5) % 1920; i = np.arange(lh) * 270 // lh; c = self.sky[i][:, j.astype(int)]; c = np.asarray(_I.fromarray(c.astype(np.float32)).resize((g.w, g.h), _I.BILINEAR)); y = np.linspace(1, 0, g.h)[:, None]; a = (rgb("#25344A") * (1 - y[..., None]) + rgb("#3A4E63") * y[..., None]) * (.72 + .75 * c[..., None]); g.buf[..., :3] = np.clip(a[..., ::-1] * 255, 0, 255).astype(np.uint8); g.surf.mark_dirty(); g = Eye(g, v["cx"], v["cy"], v["z"])
        g.disc(5.0, 2.45, .72, C["moon"], .95, .55); g.disc(4.78, 2.62, .12, C["pale"] * .85, .6); g.disc(5.22, 2.25, .17, C["pale"] * .85, .6)
        dy = -v["drop"]
        for k, (a1, b1, c1, d1, f1) in enumerate(self.win[:34]): x = -7.4 + k * .45; h = -2.35 + .9 * b1 + dy; w = .28 + .22 * c1; g.poly([(x - w, -4.2), (x - w, h), (x, h + .34), (x + w, h), (x + w, -4.2)], C["wall"] * (.48 + .22 * d1)); [g.rect(x + q - .06, h - z - .16, x + q + .06, h - z, C["lampc"], .55 + .4 * math.sin(t * .7 + k + q * 9) ** 2, .8, .02) for q, z in ((-.12, .25), (.12, .25), (.12, .65), (-.12, 1.05)) if (k * 5 + int(q > 0) + int(z * 4)) % 3]
        g.poly([(-4.4, -4.2), (-1.0, -2.15 + dy), (1.0, -2.15 + dy), (4.4, -4.2)], C["brickd"] * 1.15); [g.line([(-1.0 - k * .85, -2.15 - k * .512 + dy), (1.0 + k * .85, -2.15 - k * .512 + dy)], C["brick"] * 1.2, .05) for k in range(5)]
        for n, (w, d, y0, col) in enumerate(((v["w1"], v["d1"], 1.55, C["helpw"]), (v["w2"], v["d2"], -.05, C["now"]))):
            for a1, b1, c1, e1 in self.p[n]:
                if a1 > w * .95: continue
                f = (b1 + t * (.16 + .13 * c1) * (.6 + .6 * w)) % 1; x = (-8.6 + 17.2 * f) * np.sign(d if abs(d) > .05 else 1); L = 1.0 + 1.5 * c1; xs = x + np.linspace(-L, 0, 12) * np.sign(d if d else 1); yy = y0 + (e1 - .5) * 1.5 * (1 + .25 * w); ys = yy + .10 * np.sin(xs * 1.6 + e1 * 9 + t) + dy * .4
                g.line(list(zip(xs, ys)), col, .035 + .03 * c1 * w, .78 * min(1, 4 * f, 4 * (1 - f)) * min(1, abs(d) * 3), .25)
        ang = v["ang"] + v["shake"] * (.40 * math.sin(t * 7) + .25 * math.sin(t * 11.3)); weathervane(g, 0, .28 + dy, 1.62, ang, 1, C["ink"])


# ------------------------------------------------------------------ behind the window
class Inside(Canvas):
    """The assistant's room. reel, up, blank: the film in its chest. reader: somebody sits beside it. nap: asleep. book. pane: the mother behind the rainy glass."""
    base = dict(cx=0., cy=0., z=1., reel=1., up=0., blank=0., reader=0., nap=0., mum=1., look=0., strip=0., bx=0., talk=0., sad=.3, bell=0., pass_=0., red=0., spill=0.)
    def draw(self, g, v, t):
        e = Eye(g, v["cx"], v["cy"], v["z"]); e.rect(-9, -6, 9, 6, C["room"] * 1.05, 1, .02, 0); e.shade([(-9, -6), (9, -6), (9, 6), (-9, 6)], 0, 5, 0, -2.5, C["glow"], .26, 0)
        for k in range(12): e.line([(-8.8 + k * 1.6, -2.3), (-8.8 + k * 1.6, 5)], C["wood"], .04, .5)
        # the window with the street behind it
        e.rect(-6.55, -1.25, -2.65, 3.05, C["wood"] * 1.5, 1, 0, .05); e.rect(-6.3, -1.0, -2.9, 2.8, C["sky2"] * .8, 1, .05, 0)
        with e.clip(-6.3, -1.0, -2.9, 2.8):
            [e.rect(-6.5 + k * .9, -1, -5.75 + k * .9, .6 + .5 * (k * 3 % 4) / 2, C["wall"] * .6, 1, 0, 0) for k in range(5)]; [e.rect(-6.25 + k * .9, .1, -6.05 + k * .9, .35, C["lampc"], .9, .7, .02) for k in (0,)]
            if v["mum"] > .01: person(e, -4.75, -1.3, 1.12, "teal", t, look=1, sad=v["sad"], hair="brickd", long=True, a=v["mum"]); person(e, -3.55, -1.62, .78, "coat", t + 1, look=1, sad=v["sad"] - .2, hair="wood", long=True, a=v["mum"])
            r = np.random.default_rng(9)
            for k in range(40): x, p = r.uniform(-6.4, -2.8), r.random(); y = 2.9 - ((p + t * r.uniform(.5, .9)) % 1) * 4.2; e.line([(x, y), (x - .05, y - .32)], C["moon"], .016, .45)
        e.line([(-4.6, -1.0), (-4.6, 2.8)], C["wood"] * 1.5, .09); e.line([(-6.3, .95), (-2.9, .95)], C["wood"] * 1.5, .07)
        # shelves with film cans
        for y in (2.75, 1.55): e.rect(3.2, y - .08, 6.8, y, C["wood"] * 1.5, 1, 0, .02); [e.disc(3.6 + .62 * k, y + .27, .26, C["steel"] * (.55 + .1 * (k % 3)), 1, 0) or e.disc(3.6 + .62 * k, y + .27, .08, C["inkd"]) for k in range(5) if (k + int(y)) % 6]
        e.line([(.6, 6), (.6, 3.55)], C["inkd"], .05); e.poly([(-.1, 3.1), (.3, 3.6), (.9, 3.6), (1.3, 3.1)], C["cloth"], 1, .1); e.disc(.6, 3.08, .18, C["hot"], 1, 1.3); e.shade([(0, 3.05), (1.2, 3.05), (4.2, -2.4), (-3.0, -2.4)], .6, 3.05, .6, -2.4, C["glow"], .28, .02)
        x = v["bx"]
        if v["reader"] > .01: self.reader(e, v, t)
        bot(e, x, -2.75, 1.08, t, 1, v["look"], talk=v["talk"], reel=v["reel"], up=v["up"], blank=v["blank"])
        e.rect(-9, -3.0, 9, -2.3, C["wood"] * 1.75, 1, .02, .04); e.rect(-9, -6, 9, -2.95, C["wood"] * 1.05, 1, 0, 0); e.line([(-9, -2.32), (9, -2.32)], C["cloth"], .05, .8); self.over(e, v, t)
    def reader(self, e, v, t):
        a = v["reader"]; x = 4.6 + 4 * (1 - a); n = v["nap"]; y = -2.5; person(e, x, y - .10 * n, 1.3, "teal", t * (1 - .6 * n), look=-1, hair="paper", sad=.1, arm=(x - 1.0, y + .75))
        for q in (-.26, .10): e.disc(x + q * 1.3 - .05, y + 1.82 * 1.3 - .10 * n + .03 * math.sin(t * 1.7 + x), .24, C["inkd"], 1, 0, .05)
        if n > .02:
            for q in (-.24, .10): e.rect(x + q * 1.3 - .20, y + 2.38 - .1 * n - .10, x + q * 1.3 + .14, y + 2.38 - .1 * n + .12, C["glow"] * .8, n, 0, .05)
    def over(self, e, v, t): pass


def still(canvas, path, w=1280):
    """One frame as a picture, for looking at it here."""
    _I.fromarray((canvas.frame(w, w * 9 // 16) * 255).astype(np.uint8)).save(path)


# ------------------------------------------------------------------ the river that runs through a model
class River(Canvas):
    """arrow: the gold arrow for "no" in the water, lift: raised out of it. gate: 1 closed. go: the boats sail on. cut: the listener's cut with its bell, ring: it rings. bad: where the boat with a box is. board: the board game."""
    base = dict(arrow=0., lift=0., gate=0., boats=0., go=0., cut=0., ring=0., bad=-9., mask=0., board=0., town=1., fleet=0., cx=0., cy=0., z=1.)
    def setup(self): r = np.random.default_rng(3); self.p = r.random((150, 4)); self.h = r.random((60, 4)); self.b = r.integers(0, 3, (8, 8))
    def draw(self, g, v, t):
        mid = lambda x: -.35 + .16 * np.sin(x * .55 + .4); hw = 1.75; X = np.linspace(-7.3, 7.3, 50); g = Eye(g, v["cx"], v["cy"], v["z"])
        g.rect(-7.3, -4.2, 7.3, 4.2, C["sky"], 1, 0, 0); g.shade([(-7.3, 1), (7.3, 1), (7.3, 4.2), (-7.3, 4.2)], 0, 1.4, 0, 4.2, C["sky2"], .9, .1); g.disc(-5.4, 3.0, .42, C["moon"], .9, .5)
        for k in range(3): g.poly([(-7.4, .5)] + [(x, 2.55 - .42 * k + .35 * math.sin(x * (.45 + .2 * k) + k * 2.1)) for x in X] + [(7.4, .5)], rgb("#2E4A4C") * (1.05 - .16 * k))
        for n, (a, b, c, d) in enumerate(self.h[:40]):                                       # the villages on the far side were always there
            x = .9 + 6.4 * a; y = 1.62 + .85 * b; s = .30 + .16 * c; g.rect(x - s * .6, y, x + s * .6, y + s * .8, C["wall"] * (.7 + .4 * d), 1, 0, .01); g.poly([(x - s * .75, y + s * .8), (x + s * .75, y + s * .8), (x + s * .4, y + s * 1.3), (x - s * .4, y + s * 1.3)], C["brick"] * .9); g.rect(x - .06, y + .08, x + .06, y + .22, C["lampc"], (.12 + .88 * float(np.clip(v["town"] * 46 - (n * 17) % 40, 0, 1))) * (.6 + .4 * math.sin(t + a * 30) ** 2), .9, .01)
        for a, b, c, d in self.h: x = -7.2 + 14.4 * a; g.disc(x, 1.52 + .1 * b, .16 + .14 * c, rgb("#3C5F4E") * (.6 + .4 * d), 1)
        g.poly([(-7.4, -4.3)] + [(x, mid(x) + hw + .12) for x in X] + [(7.4, -4.3)], rgb("#26383A")); g.poly([(x, mid(x) + hw) for x in X] + [(x, mid(x) - hw) for x in X[::-1]], rgb("#1F4E9E"), 1, .06); g.shade([(x, mid(x) + hw) for x in X] + [(x, mid(x) - hw) for x in X[::-1]], 0, 1.4, 0, -2.0, C["blue"], .75, .05)
        for a, b, c, d in self.p: x = -7.8 + 15.6 * ((a + t * (.035 + .04 * c)) % 1); L = .35 + .9 * d; xs = np.linspace(x - L, x, 7); y = (b - .5) * 2 * (hw - .12); g.line(list(zip(xs, mid(xs) + y)), C["foam"], .02 + .025 * c, .22 + .4 * d, .1)
        g.poly([(-7.4, -4.3)] + [(x, mid(x) - hw + .06 * math.sin(x * 5)) for x in X] + [(7.4, -4.3)], rgb("#2C4440"))
        for a, b, c, d in self.h: x = -7.2 + 14.4 * b; y = -2.25 - 1.7 * a; [g.line([(x + q * .06, y), (x + q * .13 + .03 * math.sin(t + x), y + .30 + .2 * c)], rgb("#5F8468") * (.6 + .4 * d), .035) for q in (-1, 0, 1)]
        if v["cut"] > .01:
            a = v["cut"]; x = .8; r = v["ring"]; g.poly([(x - .32, mid(x) - hw), (x + .32, mid(x) + hw), (x + .32, mid(x) + hw + 1.0 * a), (x - .32, mid(x) - hw + 1.0 * a)], C["warm"], .34 * a + .3 * r, .3 + .5 * r); g.line([(x - .32, mid(x) - hw), (x - .32, mid(x) - hw + 1 * a), (x + .32, mid(x) + hw + 1 * a), (x + .32, mid(x) + hw)], C["warm"], .06, a, .4)
        for k in range(3):
            if v["boats"] <= 0: break
            stop = 1.75 - 1.25 * k; x = -8 - 1.25 * k + (stop + 8 + 1.25 * k) * min(1, v["boats"]); x += max(0., v["go"] * 14 - k * 1.1); self.boat(g, x, float(mid(x)) - .35 + .05 * math.sin(t * 2 + k), t)
        if v["bad"] > -8.5: x = v["bad"]; y = float(mid(x)) - .1; g.disc(x, y, 1.05, C["dark"], .30 * (1 - v["mask"])); self.boat(g, x, y, t, 1.25, v["mask"])
        if v["fleet"] > 0:
            for k in range(6): x = -8.6 - 2.7 * k + 24 * v["fleet"]; self.boat(g, x, float(mid(x)) + (-.75 if k % 2 else .45) + .05 * math.sin(t * 2 + k), t, .95, 1.)
        if v["gate"] > .01:
            u = 2.2 * (1 - v["gate"]); x = 2.75; b, tp = float(mid(x)) - hw, float(mid(x)) + hw
            for k in range(9): y = b + .1 + (tp - b - .2) * k / 8; g.rect(x - .10 - .32 + .035 * k, y - .02 + u * .25, x + .10 + .10 + .035 * k, y + .62 * v["gate"] + .0, C["wood"] * 1.9, 1, 0, .03)
            for y in (b, tp): g.rect(x - .24, y - .3, x + .24, y + 1.15, C["stone"], 1, 0, .05)
        if v["arrow"] > .01: x, y = -4.1, -.25 + 2.35 * v["lift"]; g.poly([(x - 1.7, y - .20), (x + .75, y - .20), (x + .75, y - .55), (x + 1.75, y), (x + .75, y + .55), (x + .75, y + .20), (x - 1.7, y + .20)], C["gold"], v["arrow"], .7)
        if v["cut"] > .01: x = 1.12; y = float(mid(.8)) + hw + 1.0; q = .35 * r * math.sin(t * 30); a = v["cut"]; g.line([(x, y - 1), (x, y + .75), (x + .55, y + .75)], C["stone"], .11, a); F = lambda u, w: (x + .55 + u * math.cos(q) - w * math.sin(q), y + .70 + u * math.sin(q) + w * math.cos(q)); g.poly([F(-.38, -.62), F(-.24, -.42), F(-.18, -.05), F(.18, -.05), F(.24, -.42), F(.38, -.62)], C["gold"], a, .15 + 1.2 * r); g.disc(*F(0, -.66), .10, C["gold"] * .8, a)
        if v["board"] > .01:
            a = v["board"]; s = .52; x0, y0 = -5.9, -2.0; g.rect(x0 - .2, y0 - .2, x0 + 8 * s + .2, y0 + 8 * s + .2, C["wood"], a, 0, .1)
            for i in range(8):
                for j in range(8): x, y = x0 + s * (j + .5), y0 + s * (i + .5); g.rect(x - .24, y - .24, x + .24, y + .24, rgb("#3F7A58"), a, 0, .02); (self.b[i, j] and abs(i - 3.5) + abs(j - 3.5) < 5) and g.disc(x, y, .20, C["ink"] if self.b[i, j] == 1 else C["inkd"], a)
    def boat(self, g, x, y, t, s=1., mask=0.):
        if abs(x) > 8: return
        crate(g, x, y + .02 * s, .62 * s, t, 0, 1 - mask)
        if mask > .01: letter(g, x, y + .32 * s, .75 * s, .55 * s, mask)
        g.poly([(x - .75 * s, y + .12 * s), (x + .75 * s, y + .12 * s), (x + .45 * s, y - .28 * s), (x - .45 * s, y - .28 * s)], C["paper"], 1, .08); g.line([(x - .9 * s, y - .30 * s), (x + .9 * s, y - .30 * s)], C["foam"], .05, .6)
