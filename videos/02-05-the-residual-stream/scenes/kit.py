"""Pieces shared by the scenes of 2.5: towers of thin floors, the small layer worked by hand, the cup, one river on its own, and the ladder of blocks. The building itself is 2.1's machine.py."""
import json, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]; sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
import style
def _words(s, size=26, color="#F5F5F5", weight="MEDIUM", **k):
    """style.words, but Pango never gets a line so wide that it breaks it in two."""
    z = 4 if len(s) * size < 700 else 2 if len(s) * size < 1500 else 1; return style.Text(s, font=style.FONT, font_size=size * z, color=color, weight=weight, **k).scale(1 / z)
style.words = _words
from style import *
import machine
from machine import Machine, XS, PITCH, G0, G1, M0, M1, HIGH, ROOF, ARCS
floor = machine.floor

HEARD = json.loads((DATA / "word_times.json").read_text()); LENS = json.loads((DATA / "lens.json").read_text())
SOFT, NODE, BLUE, EDGE, FOAM, SLATE = "#A7AEBD", "#1B1F2B", "#3B82F6", "#59617A", "#B9D7FF", "#5A6273"; A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mixc = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())


def start_of(file):
    """Seconds of the video before this scene, so that the water flows on across the cuts."""
    me = pathlib.Path(file).name; return sum(float(re.search(r"^END = ([\d.]+)", f.read_text(), re.M).group(1)) for f in sorted(HERE.glob("s[0-9]*.py")) if f.name < me)


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.12): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *ms, t=.35): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t)
    def clear_but(self, *keep, t=.4):
        ms = [m for m in self.mobjects if m not in keep]
        if ms: self.out(*ms, t=t)


# ---- small things
def tag(s="illustration", x=-6.75): return words(s, 18, DIM).move_to([x, -3.72, 0], aligned_edge=LEFT if x < 0 else RIGHT).set_z_index(8)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): t = label(s, 0, y, size, color, weight); return t.shift(RIGHT * (x - t.get_left()[0]))


def tile(s, x=0., y=0., color=INK, size=30, h=.72, w=None, fill=NODE, text=None):
    t = label(s, x, y - .0034 * size, size, text or color) if s else VGroup(); w = w or (t.width + .44 * size / 30 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.18 * h, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def plate(s, x, y, size=30, color=INK, edge=EDGE):
    """A name on a dark plate, readable in front of the rivers."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .22 + .009 * size, height=size * .0215 + .12, corner_radius=.1, stroke_color=edge, stroke_width=1.6, fill_color="#0E1017", fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)


def blame(a, b, width=3.5, tip=.13, opacity=1.):
    """1.2's thin white arrow, from a to b."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a)
    return VGroup(Line(a, b - u * tip, stroke_width=width, color="#FFFFFF", stroke_opacity=opacity), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=opacity).scale(tip).rotate(np.arctan2(u[1], u[0]) - PI / 2).move_to(b - u * tip * .5)).set_z_index(7)


def plus(x, y, r=.2, z=5): return VGroup(Circle(r, stroke_color=FOAM, stroke_width=3, fill_color="#173A86", fill_opacity=1), Line([-r * .5, 0, 0], [r * .5, 0, 0], color=FOAM, stroke_width=4), Line([0, -r * .5, 0], [0, r * .5, 0], color=FOAM, stroke_width=4)).move_to([x, y, 0]).set_z_index(z)
def bend(x, y, s=1., color=INK, w=6): return polyline([[-.5, -.22], [0, -.22], [.46, .34]], color, w).scale(s).move_to([x, y, 0])
def nudge(m, k=1.12): return m.animate(rate_func=there_and_back).scale(k)
def lift(a, b, color=INK, w=7, tw=.5): return ShowPassingFlash(Line(a, b, color=color, stroke_width=w).set_z_index(6), time_width=tw)


def fraction(parts, x, y, size=44, gap=.16):
    """One line made of coloured pieces, starting at x: [("1", GOLD), ("× 3", INK), ...]."""
    g = VGroup()
    for s, c in parts: m = typed([s], x, y, size, 0, c, "SEMIBOLD")[0]; g.add(m); x = m.get_right()[0] + gap
    return g


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)


class Pixels(ImageMobject):
    """An image given by a function of time that returns rgba, 0 to 1. Blocky unless smooth=True."""
    def __init__(self, make, x, y, w, h, smooth_=False):
        self.make, self.now = make, 0.; super().__init__(self.pic(), scale_to_resolution=config.pixel_height); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear" if smooth_ else "nearest"]); self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.add_updater(lambda m, dt: m.fresh(dt))
    def pic(self): return (np.clip(self.make(self.now), 0, 1) * 255 + .5).astype(np.uint8)
    def fresh(self, dt=0.): self.now += dt; self.pixel_array = self.pic(); return self


# ---- towers
GLASS, WALL = "#2C3242", "#3A4256"
class Tower(VGroup):
    """n thin floors on top of each other. self.f[k] is floor k from the bottom."""
    def __init__(self, n, x, y0, step, w=2.6, fill=WALL, edge="#8089A0"):
        super().__init__(); self.n, self.x, self.y0, self.step, self.w = n, x, y0, step, w; self.f = VGroup(*[RoundedRectangle(width=w, height=step * .74, corner_radius=min(.05, step * .3), stroke_color=edge, stroke_width=1.1, fill_color=fill, fill_opacity=1).move_to([x, y0 + step * (k + .5), 0]) for k in range(n)]); self.add(self.f)
    def y(self, k): return self.y0 + self.step * k
    @property
    def top(self): return self.y0 + self.step * self.n


def glow_up(tower, seconds, color="#FFFFFF", k0=0, k1=None):
    """A band of light that runs up through the floors."""
    fs = tower.f[k0:k1 or tower.n]; n = len(fs); base = [f.get_fill_color() for f in fs]
    def step(m, a):
        c = -4 + a * (n + 8)
        for k, f in enumerate(fs): f.set_fill(mixc(base[k], color, .85 * np.exp(-((k - c) / 2.2) ** 2)))
    return UpdateFromAlphaFunc(fs, step, run_time=seconds, rate_func=linear)


def static(x, y, w, h, level=lambda: 1., rows=36, cols=30, tint=(1., .82, .85), rate=9):
    """Grey noise that keeps changing, one row of cells per floor, with gaps between the floors."""
    r = np.random.default_rng(3); F = r.random((14, rows, cols)); Q = 4
    def make(t):
        v = np.repeat(np.repeat(F[int(t * rate) % 14], Q, 0), 1, 1); out = np.zeros((rows * Q, cols, 4)); out[..., :3] = (.10 + .62 * v)[..., None] * np.array(tint); lv = level(); lv = np.broadcast_to(np.asarray(lv, float), (rows,))[::-1]; out[..., 3] = np.repeat(lv, Q)[:, None]; out[::Q, :, 3] = 0; return out
    return Pixels(make, x, y, w, h)


def photo(kind, n=32):
    """A tiny made-up photograph, 32 by 32, in the spirit of the data set. No blue in it."""
    from PIL import Image, ImageDraw
    r = np.random.default_rng(dict(frog=1, truck=2, ship=3)[kind]); S = 256; y = np.linspace(0, 1, S)[:, None, None]; g = lambda a, b: (np.array(a) * (1 - y) + np.array(b) * y) * np.ones((S, S, 3))
    if kind == "frog":
        im = Image.fromarray(g((66, 74, 40), (120, 96, 60)).astype("uint8")); d = ImageDraw.Draw(im); [d.ellipse([a, b, a + 60, b + 26], fill=(int(c), int(c * .8), int(c * .5))) for a, b, c in zip(r.integers(-20, 240, 30), r.integers(0, 250, 30), r.integers(50, 120, 30))]
        d.ellipse([52, 96, 212, 206], fill=(108, 158, 62)); d.ellipse([30, 150, 104, 222], fill=(88, 134, 50)); d.ellipse([160, 150, 236, 222], fill=(88, 134, 50)); d.ellipse([66, 58, 196, 158], fill=(126, 178, 72)); [d.ellipse([a, 40, a + 46, 88], fill=(146, 196, 84)) for a in (70, 146)]; [d.ellipse([a, 50, a + 26, 78], fill=(22, 24, 18)) for a in (80, 156)]; d.arc([84, 84, 178, 138], 20, 160, fill=(60, 90, 34), width=7); d.ellipse([96, 150, 168, 206], fill=(196, 206, 140))
    elif kind == "truck":
        im = Image.fromarray(g((196, 186, 168), (150, 140, 126)).astype("uint8")); d = ImageDraw.Draw(im); d.rectangle([0, 188, 256, 256], fill=(74, 72, 74)); d.rectangle([24, 70, 158, 184], fill=(214, 208, 196)); d.rectangle([24, 160, 158, 184], fill=(150, 144, 136)); d.polygon([(162, 98), (208, 98), (236, 140), (236, 188), (162, 188)], fill=(196, 62, 44)); d.polygon([(172, 108), (203, 108), (222, 140), (172, 140)], fill=(52, 58, 62)); d.rectangle([20, 184, 240, 196], fill=(44, 42, 44))
        for a in (56, 116, 196): d.ellipse([a - 22, 178, a + 22, 222], fill=(24, 24, 26)); d.ellipse([a - 9, 191, a + 9, 209], fill=(160, 158, 154))
    else:
        im = Image.fromarray(g((236, 186, 128), (214, 140, 96)).astype("uint8")); d = ImageDraw.Draw(im); d.rectangle([0, 176, 256, 256], fill=(70, 92, 88)); [d.line([(a, b), (a + 40, b)], fill=(150, 146, 120), width=4) for a, b in zip(r.integers(0, 230, 24), r.integers(184, 250, 24))]
        d.polygon([(18, 142), (238, 142), (208, 196), (44, 196)], fill=(56, 46, 50)); d.rectangle([20, 142, 236, 150], fill=(176, 58, 44)); d.rectangle([62, 104, 186, 142], fill=(238, 232, 220)); d.rectangle([84, 78, 160, 104], fill=(224, 216, 204)); d.rectangle([108, 38, 136, 78], fill=(188, 60, 44)); d.rectangle([108, 38, 136, 48], fill=(40, 36, 40)); [d.rectangle([a, 114, a + 12, 128], fill=(70, 70, 76)) for a in range(72, 180, 20)]
    a = np.asarray(im.resize((n, n), Image.BOX), float) / 255 + r.normal(0, .025, (n, n, 1)); return np.dstack([np.clip(a, 0, 1), np.ones((n, n))])


def picture(kind, x, y, s):
    a = photo(kind); m = Group(RoundedRectangle(width=s + .1, height=s + .1, corner_radius=.05, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([x, y, 0]), Pixels(lambda t: a, x, y, s, s)); m[1].clear_updaters(); return m


# ---- the cup
CUPS = np.load(DATA / "scramble.npz")
class Cup(Group):
    """The picture after k layers. row: "plain" (replace) or "added". self.k is a tracker, so the layers can run."""
    def __init__(self, row, x, y, s, k=0., edge=INK):
        P = CUPS[row] / 255.; self.k = ValueTracker(k); tr = self.k
        def make(t): v = P[int(np.clip(round(tr.get_value()), 0, 36))]; return np.dstack([v * .97 + .02, v * .97 + .02, v * .95 + .035, np.ones_like(v)])
        self.frame = RoundedRectangle(width=s + .14, height=s + .14, corner_radius=.06, stroke_color=edge, stroke_width=3, fill_color="#0C0E14", fill_opacity=1).move_to([x, y, 0]); self.im = Pixels(make, x, y, s, s); super().__init__(self.frame, self.im)


# ---- one river on its own, painted like the ones in machine.py
class River(ImageMobject):
    """Water between y0 and y1. level, bright, top, foot and wide can be animated: r.to("top", 3)."""
    def __init__(self, x, y0=-4.4, y1=4.4, w=.52, gold=False, seed=6, start=0., level=1., bright=0., top=None, foot=None, pad=.5, wmax=None, off=None):
        self.box, self.seed, self.gold, self.now, self.off = (x, y0, y1), seed, gold, start, 131 * seed if off is None else off; self.v = {k: ValueTracker(float(a)) for k, a in dict(level=level, bright=bright, top=y1 if top is None else top, foot=y0 if foot is None else foot, wide=w, pulse=0., pulsey=y0).items()}; self.px = config.pixel_height / 8; self.W, self.H = int(((wmax or w) + 2 * pad) * self.px), int((y1 - y0) * self.px)
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(y1 - y0).stretch_to_fit_width(self.W / self.px).move_to([x, (y0 + y1) / 2, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))

    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.fresh(); return self

    def fresh(self, dt=0.):
        self.now += dt; _, y0, y1 = self.box; lv, up, top, foot, wide, pu, py = (self.v[k].get_value() for k in ("level", "bright", "top", "foot", "wide", "pulse", "pulsey")); half = max(wide, .01) / 2; d = (np.arange(self.W) + .5 - self.W / 2) / self.px; y = y1 - (np.arange(self.H) + .5) / self.px; u = np.clip(d / half, -1, 1); z = max(wide, .1) / .26; up = (up + pu * 1.6 * np.exp(-((y - py) / .8) ** 2))[:, None]
        fy = (y[:, None] / z - self.now * .62) * 92 + self.off; i0 = np.floor(fy).astype(int); fr = (fy - i0).astype(np.float32); cx = ((u + 1) * 26 + self.seed * 7); c0 = np.floor(cx).astype(int); cf = cx - c0; T = machine.TEX; row = lambda i: T[i % 1024, c0[None] % 64] * (1 - cf) + T[i % 1024, (c0[None] + 1) % 64] * cf; tex = row(i0) * (1 - fr) + row(i0 + 1) * fr
        tone = np.clip(tex * (.42 + .58 * (1 - np.abs(u) ** 2.6))[None] * (1.1 + .28 * up) + .1 * up, 0, 1.25)[..., None]; D, Wt, F = machine.DEEP, machine.WATER, machine.FOAM; col = np.clip(D * .9 + (Wt * 1.08 - D * .9) * np.clip(tone * 1.55, 0, 1) + (F - Wt) * np.clip(tone - .6, 0, 1) * (1.5 + .1 * up[..., None]), 0, 1)
        core = np.clip((half - np.abs(d)) * self.px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(np.abs(d) - half, 0) / .085) * .26 * (1 + 1.3 * np.clip(up, 0, 1.5)); ends = (np.clip((y - foot) / .3, 0, 1) * np.clip((top - y) / .3, 0, 1))[:, None]; a = (core[None] + (1 - core)[None] * halo) * ends * lv
        out = np.zeros((self.H, self.W, 4)); out[..., :3] = col * core[None, :, None] + Wt * (1 - core)[None, :, None]; out[..., 3] = a
        if self.gold: g = np.exp(-((d - half - .035) / .015) ** 2 / 2)[None] * ends * lv * .95; out[..., :3] = out[..., :3] * (1 - g[..., None]) + machine.SUN * g[..., None]; out[..., 3] = np.maximum(out[..., 3], g)
        self.pixel_array = (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8); return self


# ---- the ladder: one river with twelve blocks along it, each a gallery behind the water and a room beside it
class Ladder:
    """Drawn for close reading: .blocks[n] = VGroup(shell, gallery, room, bend, reading line, stream, plus, plus). n counts from 0."""
    def __init__(self, x, y0=-3.55, step=.592, w=.46, left=.75, right=1.45, **river):
        self.x, self.y0, self.step = x, y0, step; self.river = River(x, w=w, **river); self.blocks = VGroup(); self.behind = VGroup(); self.front = VGroup(); half = w / 2
        for n in range(12):
            y = y0 + step * n; h = step * .86; sh = RoundedRectangle(width=left + right, height=h, corner_radius=.07, stroke_color=EDGE, stroke_width=1.8, fill_color="#171A24", fill_opacity=1).move_to([x + (right - left) / 2, y + h / 2, 0]); ga = RoundedRectangle(width=left + right - .1, height=h * .44, corner_radius=.04, stroke_width=0, fill_color="#2F364A", fill_opacity=1).move_to([x + (right - left) / 2, y + h * .27, 0])
            rx = x + half + .62; ry = y + h * .70; ro = RoundedRectangle(width=.56, height=h * .42, corner_radius=.05, stroke_color="#8D95A9", stroke_width=1.6, fill_color=SLATE, fill_opacity=1).move_to([rx, ry, 0]); be = bend(rx, ry, .24, INK, 2.6); st = Line([rx - .28, ry, 0], [x + half * .3, ry, 0], color=BLUE, stroke_width=5); st0 = Line([x + half + .55, y + h * .27, 0], [x + half * .3, y + h * .27, 0], color=BLUE, stroke_width=5)
            self.behind.add(VGroup(sh, ga)); self.front.add(VGroup(ro, be, st, st0, plus(x, y + h * .27, .075), plus(x, ry, .075)))
        self.behind.set_z_index(-2); self.front.set_z_index(3)
        for g in self.front: g[4].set_z_index(5); g[5].set_z_index(5)
    def y(self, n, half=0): """Height of the first (0) or second (1) addition of block n, from 1."""; h = self.step * .86; return self.y0 + self.step * (n - 1) + h * (.70 if half else .27)
    def mid(self, n): return self.y0 + self.step * (n - 1) + self.step * .43
    def all(self): return Group(self.behind, self.river, self.front)


def cells(vals, x, y, w=.34, h=.34, gap=.05, color=None):
    """Signed numbers as a row of squares: light for plus, a dark hatch of the same grey for minus."""
    return VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=.05, stroke_color=EDGE, stroke_width=1.2, fill_color=mixc("#1B1F2B", color or INK, .08 + .9 * float(np.clip(v, 0, 1))), fill_opacity=1).move_to([x + (w + gap) * (k - (len(vals) - 1) / 2), y, 0]) for k, v in enumerate(vals)])


# ---- the small layer: two numbers in at the bottom, four weights, two numbers out at the top
class Layer:
    """Everything hangs on (x, y), the middle of the slab. Row k of the table makes output k."""
    def __init__(self, x=-4.0, y=0., w=5.2, h=3.2, dx=2.3, dy=1.36):
        self.x, self.y, self.dx, self.dy = x, y, dx, dy; self.slab = RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color="#8089A0", stroke_width=2.5, fill_color="#222735", fill_opacity=1).move_to([x, y, 0]); self.low, self.high = y - h / 2 - .98, y + h / 2 + .98
    def cx(self, j): return self.x + (j - .5) * self.dx
    def cy(self, i): return self.y + (.5 - i) * self.dy
    def weights(self, vals, color=INK, edge="#59617A"): return VGroup(*[tile(vals[i][j], self.cx(j), self.cy(i), edge, 48, 1.06, 1.9, "#12151E", color) for i in (0, 1) for j in (0, 1)])
    def ins(self, vals, color=INK): return VGroup(*[tile(v, self.cx(j), self.low, INK, 52, 1.06, 1.6, NODE, color) for j, v in enumerate(vals)])
    def outs(self, vals, color=INK, edge=INK): return VGroup(*[tile(v, self.cx(j), self.high, edge, 52, 1.06, 1.6, NODE, color) for j, v in enumerate(vals)])
    def wires(self): return VGroup(*[Line([self.cx(j), a, 0], [self.cx(j), b, 0], color=SOFT, stroke_width=3) for j in (0, 1) for a, b in ((self.low + .53, self.slab.get_bottom()[1]), (self.slab.get_top()[1], self.high - .53))]).set_z_index(-1)
    def row(self, i): return RoundedRectangle(width=self.dx + 2.16, height=1.26, corner_radius=.14, stroke_color=GOLD, stroke_width=4).move_to([self.x, self.cy(i), 0]).set_z_index(4)


class Canal(ImageMobject):
    """A River lying on its side, flowing to the right: from x0 to x1 at height y."""
    def __init__(self, y, x0, x1, w=.5, **k):
        self.r = River(0, x0, x1, w, **k); self.r.clear_updaters(); super().__init__(np.rot90(self.r.pixel_array, -1), scale_to_resolution=config.pixel_height); self.stretch_to_fit_width(x1 - x0).stretch_to_fit_height(self.r.W / self.r.px).move_to([(x0 + x1) / 2, y, 0]); self.add_updater(lambda m, dt: m.fresh(dt)); self.fresh()
    def to(self, k, x): return self.r.to(k, x)
    def set(self, **k): self.r.set(**k); return self.fresh()
    def fresh(self, dt=0.): self.r.fresh(dt); self.pixel_array = np.rot90(self.r.pixel_array, -1).copy(); return self


def page(lines, w, h, x, y, size=40, gap=.72, top=.75, bars=5):
    """A lit page with one readable passage, and grey bars for the rest. Returns (sheet, lines)."""
    s = sheet(w, h).move_to([x, y, 0]); g = typed(lines, x - w / 2 + .5, y + h / 2 - top, size, gap, PENCIL, "SEMIBOLD"); low = g.get_bottom()[1] - .55; b = ink_lines(w - 1.0, bars, .3).shift([x - w / 2 + .5, low, 0]) if bars else VGroup(); return VGroup(s, b).set_z_index(1), g.set_z_index(3)


def mark(line, color="#F2C94C"): return highlight(line, color, .8).set_z_index(2)


def strip(x, y, w, h, seed, n=28, k=1.):
    """A list of numbers as one row of grey cells. Returns an image; its values are in .val."""
    v = np.random.default_rng(seed).normal(0, 1, n) if np.isscalar(seed) else np.asarray(seed); Q = 6; a = np.repeat(np.clip(.42 + .24 * v * k, .10, 1), Q); a[::Q] = .0; out = np.ones((1, n * Q, 4)); out[0, :, :3] = a[:, None] * np.array([.97, .98, 1.]); m = Pixels(lambda t: out, x, y, w, h); m.clear_updaters(); m.val = v; return m
