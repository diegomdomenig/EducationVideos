"""Pieces shared by the scenes of 2.9: the bill, real tables of weights, a counter, the paper's page, the scales. The building is 2.1's machine.py; tiles, rivers and
painted things come from 2.6, the columns of cells and the word table from 2.1, the grid with its night from 2.3."""
import json, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]; sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
from style import *
from scipy.ndimage import gaussian_filter
import machine
from machine import Machine, XS, PITCH, G0, G1, M0, M1, HIGH, ROOF, WORDS, FOAM as FOAM_, seam
floor = machine.floor

HEARD = json.loads((DATA / "word_times.json").read_text()); COUNT = json.loads((DATA / "count.json").read_text()); PASS = json.loads((DATA / "one_pass.json").read_text()); TAB = {k: v.astype(np.float32) / 127 for k, v in np.load(DATA / "tables.npz").items()}
SOFT, NODE, BLUE, EDGE, FOAM, SLATE, ORANGE, TEAL, VIOLET, WARM, STONE, PALE = "#A7AEBD", "#1B1F2B", "#3B82F6", "#59617A", "#B9D7FF", "#5A6273", "#FF9F43", "#1FA59A", "#C39BFF", "#FFF6DA", "#8B95AE", "#DADDE6"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb(), np.float32); mixc = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())
GROUND, FEET = -2.75, -3.45; TOTAL = 124_439_808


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
    def swap(self, *ins, keep=(), t=.45, up=()):
        """Everything else leaves while the next picture arrives, so that the screen is never empty. ins: objects to fade in, or animations."""
        ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], *[FadeIn(a) if isinstance(a, Mobject) else a for a in ins], run_time=t)


def small(s, x, y):
    t = words(s, 18, SOFT).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.85).move_to(t), t).set_z_index(9)


def tag(s="illustration", x=-6.75): return small(s, x, -3.74)


def says(s, x, y, size=28, color=INK, weight="SEMIBOLD"):
    """One line that starts at x, with its baseline at y."""
    t = label(s, 0, y, size, color, weight); return t.shift(RIGHT * (x - t.get_left()[0]))


def tile(s, x=0., y=0., color=INK, size=30, h=.72, w=None, fill=NODE, text=None):
    t = label(s, x, y - .0034 * size, size, text or color) if s else VGroup(); w = w or (t.width + .44 * size / 30 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.18 * h, stroke_color=color, stroke_width=2.4, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, y, size=34, gap=.12, x=0., gold=(), h=None, blank=1.5):
    """A sentence as word tiles, centred on x. "" is the empty tile."""
    h = h or size * .0265; ts = [tile(w, 0, y, GOLD if k in gold else INK, size, h, None if w else blank) for k, w in enumerate(ws)]; total = sum(t[0].width for t in ts) + gap * (len(ts) - 1); u = x - total / 2
    for t in ts: t.shift(RIGHT * (u + t[0].width / 2 - t[0].get_center()[0])); u += t[0].width + gap
    return VGroup(*ts)


def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .12, corner_radius=.1, stroke_color=edge, stroke_width=1.6, fill_color="#0E1017", fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)


def plus(x, y, r=.2, z=5): return VGroup(Circle(r, stroke_color=FOAM, stroke_width=3, fill_color="#173A86", fill_opacity=1), Line([-r * .5, 0, 0], [r * .5, 0, 0], color=FOAM, stroke_width=4), Line([0, -r * .5, 0], [0, r * .5, 0], color=FOAM, stroke_width=4)).move_to([x, y, 0]).set_z_index(z)


def bend(x, y, s=1., color=INK, w=6): return polyline([[-.5, -.22], [0, -.22], [.46, .34]], color, w).scale(s).move_to([x, y, 0])


def redraw(make):
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)


class Painted(ImageMobject):
    """An image worked out afresh for every frame. Give it pic(), which returns rgba from 0 to 1. Numbers in self.v can be animated: x.to("level", 1)."""
    def __init__(self, x, y, w, h, /, **v):
        self.v = {k: ValueTracker(float(a)) for k, a in v.items()}; self.now, self.px = 0., config.pixel_height / 8; self.W, self.H = int(round(w * self.px)), int(round(h * self.px)); super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height)
        self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self
    def fresh(self, dt=0.): self.now += dt; self.pixel_array = (np.clip(self.pic(), 0, 1) * 255 + .5).astype(np.uint8); return self


class River(ImageMobject):
    """Water between y0 and y1. level, bright, top, foot and wide can be animated: r.to("top", 3). turn=True lets it run from left to right instead, then x is its height."""
    def __init__(self, x, y0=-4.4, y1=4.4, w=.52, gold=False, seed=6, start=0., level=1., bright=0., top=None, foot=None, pad=.5, wmax=None, turn=False):
        self.box, self.seed, self.gold, self.now, self.turn = (x, y0, y1), seed, gold, start, turn; self.v = {k: ValueTracker(float(a)) for k, a in dict(level=level, bright=bright, top=y1 if top is None else top, foot=y0 if foot is None else foot, wide=w, pulse=0., pulsey=y0).items()}; self.px = config.pixel_height / 8; self.W, self.H = int(((wmax or w) + 2 * pad) * self.px), int((y1 - y0) * self.px)
        super().__init__(np.zeros((self.W, self.H, 4) if turn else (self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); a, b = y1 - y0, self.W / self.px; self.stretch_to_fit_height(b if turn else a).stretch_to_fit_width(a if turn else b).move_to([(y0 + y1) / 2, x, 0] if turn else [x, (y0 + y1) / 2, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.fresh(); return self
    def fresh(self, dt=0.):
        self.now += dt; _, y0, y1 = self.box; lv, up, top, foot, wide, pu, py = (self.v[k].get_value() for k in ("level", "bright", "top", "foot", "wide", "pulse", "pulsey")); half = max(wide, .01) / 2; d = (np.arange(self.W) + .5 - self.W / 2) / self.px; y = y1 - (np.arange(self.H) + .5) / self.px; u = np.clip(d / half, -1, 1); z = max(wide, .1) / .26; up = (up + pu * 1.6 * np.exp(-((y - py) / .8) ** 2))[:, None]
        fy = (y[:, None] / z - self.now * .62) * 92 + 131 * self.seed; i0 = np.floor(fy).astype(int); fr = (fy - i0).astype(np.float32); cx = ((u + 1) * 26 + self.seed * 7); c0 = np.floor(cx).astype(int); cf = cx - c0; T = machine.TEX; row = lambda i: T[i % 1024, c0[None] % 64] * (1 - cf) + T[i % 1024, (c0[None] + 1) % 64] * cf; tex = row(i0) * (1 - fr) + row(i0 + 1) * fr
        tone = np.clip(tex * (.42 + .58 * (1 - np.abs(u) ** 2.6))[None] * (1.1 + .28 * up) + .1 * up, 0, 1.25)[..., None]; D, Wt, F = machine.DEEP, machine.WATER, machine.FOAM; col = np.clip(D * .9 + (Wt * 1.08 - D * .9) * np.clip(tone * 1.55, 0, 1) + (F - Wt) * np.clip(tone - .6, 0, 1) * (1.5 + .1 * up[..., None]), 0, 1)
        core = np.clip((half - np.abs(d)) * self.px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(np.abs(d) - half, 0) / .085) * .26 * (1 + 1.3 * np.clip(up, 0, 1.5)); ends = (np.clip((y - foot) / .3, 0, 1) * np.clip((top - y) / .3, 0, 1))[:, None]; a = (core[None] + (1 - core)[None] * halo) * ends * lv
        out = np.zeros((self.H, self.W, 4)); out[..., :3] = col * core[None, :, None] + Wt * (1 - core)[None, :, None]; out[..., 3] = a
        if self.gold: g = np.exp(-((d - half - .035) / .015) ** 2 / 2)[None] * ends * lv * .95; out[..., :3] = out[..., :3] * (1 - g[..., None]) + machine.SUN * g[..., None]; out[..., 3] = np.maximum(out[..., 3], g)
        if self.turn: out = out[::-1].transpose(1, 0, 2)
        self.pixel_array = (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8); return self


class Cells(Painted):
    """A list of numbers as one bar of thin cells, lying (default) or standing. vals from -1 to 1: light for large, dark for small. part: how much of it is shown."""
    def __init__(self, vals, x, y, w, h, color=INK, dark="#1A1E2A", **v): self.vals, self.col, self.dk = np.asarray(vals, float), rgb(color), rgb(dark); super().__init__(x, y, w, h, **(dict(part=1., level=1., gain=1.) | v)); self.fresh()
    def pic(self):
        stand = self.H > self.W; n = self.H if stand else self.W; k = (np.arange(n) + .5) / n; i = np.minimum((k * len(self.vals)).astype(int), len(self.vals) - 1); q = np.clip(.5 + .5 * self.vals[i], .04, 1)[:, None] * self["gain"]; c = self.dk + (self.col - self.dk) * np.clip(q, 0, 1); al = (k <= self["part"]) * self["level"]; out = np.ones((self.H, self.W, 4), np.float32); line = np.column_stack([c, al]); out[:] = line[:, None] if stand else line[None]; return out



def row(y=GROUND, ws=WORDS, h=.54, size=17): return VGroup(*[tile(w, XS[0] + PITCH * k, y, GOLD if k == 12 else INK, size, h, .90) for k, w in enumerate(ws)])


def feet(m, y=FEET):
    """The words, small, at the lower edge: each stays under its river wherever the view goes."""
    g = row(y).set_z_index(5)
    for k, t in enumerate(g): t.k = k; t.add_updater(lambda q: q.move_to([m.at(XS[q.k], 0)[0], y, 0]))
    return g.update()


def column(vals, x, y, w=.42, h=.19, gap=.045, level=1.):
    """A row of the table, stood on end: numbers as light."""
    mixc = lambda v: interpolate_color(ManimColor("#232838"), ManimColor(INK), float(np.clip(v, 0, 1)) * .92)
    return VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=.035, stroke_color="#59617A", stroke_width=1, fill_color=mixc(v), fill_opacity=1).move_to([x, y + (h + gap) * (k + .5), 0]) for k, v in enumerate(vals)]).set_opacity(level)


def light(seed, n=8): return np.random.default_rng(seed).beta(.75, .9, n)


class Band(ImageMobject):
    """The table of 1.3 as a low, wide band: a few of its 50,257 rows."""
    def __init__(self, x, y, w=12.4, h=.90, rows=5, seed=4):
        r = np.random.default_rng(seed); s = config.pixel_height / 8; W, H = int(w * s), int(h * s); n = int(w / .16); v = r.beta(.7, 1.1, (rows, n)); im = np.zeros((H, W, 4), np.uint8); px, py = W / n, H / rows; g = max(1, int(round(.022 * s)))
        X, Y = np.arange(W), np.arange(H); i, j = np.minimum((Y / py).astype(int), rows - 1), np.minimum((X / px).astype(int), n - 1); on = ((Y % py) >= g)[:, None] & ((X % px) >= g)[None, :]; val = 38 + 175 * v[i][:, j]; im[..., :3] = np.where(on, val, 0)[..., None]; im[..., 3] = np.where(on, 255, 0); fade = np.clip(np.minimum(X, W - X) / (.9 * s), 0, 1); im[..., 3] = im[..., 3] * fade[None, :]
        super().__init__(im, scale_to_resolution=config.pixel_height); self.height = h; self.move_to([x, y, 0]); self.rowh = h / rows



class Grid(ImageMobject):
    """Rows ask, columns are looked at. Painted afresh for every frame.

    level  all of it            att   how strongly attention shows (row by row: a0, a1 ...)     f0, f1 ...  light of each row
    night  0 to 1: the dark comes in from the upper right      may   an even pale tone on every allowed square
    quiz   gold rims on the square after each row's last word  fill  gold inside them           gap   space between the rows
    cols   how many columns are on show
    dx     slides the whole grid to the side
    mix    0: looks scattered at random, 1: the attention given (default: the cheat)"""
    def __init__(self, x=-4.3, y=2.72, s=.44, n=13, m=13, att=None, **v):
        self.xb, self.y0, self.s, self.n, self.m = x, y, s, n, m; W = np.zeros((n, m)); cheat = np.eye(13)
        if att is None: W[:min(n, 13), :min(13, m)] = cheat[:n, :m]
        else: W[:] = att
        self.W = W; r = np.random.default_rng(8); q = r.dirichlet(np.ones(m) * .45, n); self.R = q
        base = dict(level=1., att=1., night=0., may=0., quiz=0., fill=0., gap=0., mix=1., cols=99., dx=0.) | {f"a{i}": 1. for i in range(n)} | {f"f{i}": 1. for i in range(n)}; self.v = {k: ValueTracker(float(z)) for k, z in (base | v).items()}
        self.px = config.pixel_height / 8; self.bx0, self.bx1 = x - .35, x + m * s + .35; self.w_ = int((self.bx1 - self.bx0) * self.px); self.h_ = config.pixel_height; self.last = None
        super().__init__(np.zeros((self.h_, self.w_, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(8).stretch_to_fit_width(self.w_ / self.px).move_to([(self.bx0 + self.bx1) / 2, 0, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh())

    x0 = property(lambda self: self.xb + self["dx"])
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, z): return self.v[k].animate.set_value(z)
    def rows(self, letter, z, but=()): return [self.to(f"{letter}{i}", z) for i in range(self.n) if i not in but]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; self.fresh(); return self
    def top(self): return self.y0 + (self.n - 1) / 2 * self["gap"]
    def at(self, i, j): return A(self.x0 + (j + .5) * self.s, self.top() - (i + .5) * self.s - i * self["gap"])

    def fresh(self):
        now = tuple(t.get_value() for t in self.v.values())
        if now == self.last: return self
        self.last = now; g = self.__getitem__; self.set_x((self.bx0 + self.bx1) / 2 + g("dx")); n, m, s, px = self.n, self.m, self.s, self.px; I, J = np.mgrid[:n, :m]; light = (self.W * g("mix") + self.R * (1 - g("mix"))) * np.array([g(f"a{i}") for i in range(n)])[:, None] * g("att"); row = np.array([g(f"f{i}") for i in range(n)])[:, None]
        future = J > I; reach = (J - I - .0) / m; dark = np.where(future, ease(0, .16, g("night") * 1.16 - (1 - reach)), 0); light = np.clip(light, 0, 1) ** .6 * (1 - dark); base, warm, pale, gold = rgb("#2B3142"), rgb(WARM), rgb("#7F88A0"), rgb(GOLD)
        tone = base + (pale - base) * (g("may") * ~future)[..., None]; col = tone + (warm - tone) * light[..., None]; hole = rgb("#161822"); col = col * (1 - dark[..., None]) + hole * dark[..., None]; q = (J == I + 1); rim = q * g("quiz"); fill = q * g("fill"); col = col * (1 - fill[..., None]) + gold * fill[..., None]
        yy = 4 - (np.arange(self.h_) + .5) / px; xx = self.bx0 + (np.arange(self.w_) + .5) / px; pitch = s + g("gap"); fi = (self.top() - yy) / pitch; fj = (xx - self.xb) / s; i = np.floor(fi).astype(int); j = np.floor(fj).astype(int); okr, okc = (i >= 0) & (i < n), (j >= 0) & (j < m); i, j = np.clip(i, 0, n - 1), np.clip(j, 0, m - 1)
        dy = np.abs((fi - i) * pitch - s / 2); dx = np.abs((fj - j) * s - s / 2); half, rad = s * .455, s * .16; qx, qy = dx[None, :] - half + rad, dy[:, None] - half + rad; d = np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - rad
        cover = np.clip(.5 - d * px, 0, 1) * okr[:, None] * okc[None, :]; ix = np.ix_(i, j); c = col[ix]; dk = dark[ix]
        stripe = (((xx[None, :] + yy[:, None]) / .105) % 1 < .16) * dk; c = c + (rgb(WRONG) - c) * (stripe * .42)[..., None]; r = np.clip(1.2 - np.abs(d + .018) * px / (px * .016), 0, 1) * rim[ix]; c = c + (gold - c) * r[..., None]
        fade = (row * np.clip(g("cols") - J, 0, 1))[ix] * g("level"); a = cover * fade; glow = np.maximum(light, fill)[ix] * cover * fade; k = 4; H, W = self.h_ // k * k, self.w_ // k * k; small = glow[:H, :W].reshape(H // k, k, W // k, k).mean((1, 3)); halo = gaussian_filter(small, .10 * px / k); halo = np.repeat(np.repeat(halo, k, 0), k, 1); full = np.zeros_like(a); full[:H, :W] = halo * .45
        tot = 1 - (1 - a) * (1 - full); out = (a[..., None] * c + ((1 - a) * full)[..., None] * warm) / np.maximum(tot, 1e-6)[..., None]; pic = np.empty((self.h_, self.w_, 4), np.uint8); pic[..., :3] = np.clip(out, 0, 1) * 255; pic[..., 3] = np.clip(tot, 0, 1) * 255; self.pixel_array = pic; return self



# ---- numbers that run
class Counter(VGroup):
    """A whole number with commas, centred on x (or ending there with right=True). n is a tracker; digits keep a fixed width, so nothing jitters."""
    def __init__(self, n=0, x=0., y=0., size=60, color=INK, right=False, weight="SEMIBOLD"):
        super().__init__(); self.n = ValueTracker(float(n)); self.x, self.y, self.right, self.col = x, y, right, color; self.glyph = {c: label(c, 0, 0, size, color, weight) for c in "0123456789,"}; self.dw = max(self.glyph[c].width for c in "0123456789") * 1.12; self.cw = self.dw * .52; self.was = None; self.glyph = {c: next(g for g in t.family_members_with_points()) for c, t in self.glyph.items()}; self.add(*[VMobject() for _ in range(13)]); self.add_updater(lambda m: m.fresh()); self.fresh()
    def to(self, v): return self.n.animate.set_value(v)
    def fresh(self):
        s = f"{int(round(self.n.get_value())):,}"
        if s == self.was: return self
        self.was = s; W = sum(self.cw if c == "," else self.dw for c in s); u = self.x - (W if self.right else W / 2)      # the slots stay the same objects: Manim lists what moves once, when an animation starts
        for q, c in zip(self.submobjects, s + " " * 13):
            if c == " ": q.set_points(np.zeros((0, 3))); continue
            w = self.cw if c == "," else self.dw; q.match_style(self.glyph[c]); q.set_points(self.glyph[c].points + A(u + w / 2 - self.glyph[c].get_center()[0], self.y)); u += w
        return self
    def last(self, n): return VGroup(*[q for q in self.submobjects if len(q.points)][-n:])
    def set_z_index(self, z, family=True): super().set_z_index(z, family); return self


# ---- weights
def wall(tex, W, H, cells):
    """A crop of real weights stretched over W x H pixels, `cells` cells wide."""
    n = tex.shape[0]; s = W / cells; i, j = (np.arange(H) / s).astype(int), (np.arange(W) / s).astype(int); return tex[i[:, None] % n, j[None] % n]


class Table(Painted):
    """A square of GPT-2's own weights. level: how visible; real: 0 is static, 1 the trained numbers; cut: twelve slices drift apart; lit: brightness; sweep: a band of light that has passed so far."""
    def __init__(self, x, y, w, h=None, color=PALE, key=("b0", 0), cells=36, **v):
        h = h or w; T_ = TAB[key[0]][key[1]] if isinstance(key, tuple) else TAB[key]; self.T, self.col, self.n = T_, rgb(color), cells; self.R = np.random.default_rng(7 + cells).normal(0, .45, T_.shape).astype(np.float32); super().__init__(x, y, w, h, **(dict(level=1., real=1., cut=0., lit=1., edge=1.) | v)); self.seen = None; self.fresh()
    def fresh(self, dt=0.):
        now = tuple(t.get_value() for t in self.v.values())
        if now == getattr(self, "seen", None): return self
        self.seen = now; return super().fresh(dt)
    def pic(self):
        r = self["real"]; t = wall(self.T * r + self.R * (1 - r), self.W, self.H, self.n); out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = self.col * np.clip(.40 + .52 * t, .07, 1.)[..., None] * self["lit"]; e = max(2, int(.02 * self.px)); f = self["edge"]
        for q in (np.s_[:e], np.s_[-e:], np.s_[:, :e], np.s_[:, -e:]): out[q][..., :3] = out[q][..., :3] * (1 - f) + (self.col * .9 + .1) * f
        out[..., 3] = self["level"]; c = self["cut"]
        if c > .01: u = (np.arange(self.W) + .5) / self.W * 12; out[:, np.abs(u - np.rint(u)) * self.W / 12 < c * .035 * self.px, 3] = 0
        return out


class House(Painted):
    """All twelve floors, twelve real squares on each: four of attention (violet), eight of the MLP (stone). lit: a floor's resting light; wave: height of a band of light, in floors; bright: all alight; off: how many of the two hundred cells have been tried."""
    def __init__(self, x, y, w, h, **v):
        super().__init__(x, y, w, h, **(dict(level=1., lit=.42, wave=-4., bright=0., off=-1., real=1.) | v)); W, H = self.W, self.H; f = (np.arange(H)[::-1] + .5) / H * 12; q = (np.arange(W) + .5) / W * 12; self.f, self.q = f, q; T = np.zeros((H, W), np.float32); N = np.zeros_like(T); r = np.random.default_rng(3)
        for b in range(12):
            for k in range(12):
                ys, xs = np.flatnonzero(f.astype(int) == b), np.flatnonzero(q.astype(int) == k); T[np.ix_(ys, xs)] = wall(TAB[f"b{b}"][k], len(xs), len(ys), 15); N[np.ix_(ys, xs)] = wall(r.normal(0, .45, (96, 96)), len(xs), len(ys), 15)
        self.T, self.N = T, N; gx, gy = np.abs(q - np.rint(q)) * W / 12, np.abs(f - np.rint(f)) * H / 12; self.gap = (np.clip((gx - .022 * self.px), 0, 1)[None] * np.clip((gy - .05 * self.px), 0, 1)[:, None]).astype(np.float32); self.col = np.where((q < 4)[None, :, None], rgb(VIOLET), rgb(STONE) * 1.15).astype(np.float32) * np.ones((H, 1, 1), np.float32); self.spots = np.column_stack([r.random(200) * W * .96 + W * .02, r.random(200) * H * .96 + H * .02]); self.fresh()
    def pic(self):
        if not hasattr(self, "T"): return np.zeros((self.H, self.W, 4))
        r = self["real"]; t = self.T * r + self.N * (1 - r); g = self["lit"] + (1.15 - self["lit"]) * np.maximum(np.exp(-((self.f - self["wave"]) / .75) ** 2), self["bright"]); out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = self.col * (np.clip(.40 + .55 * t, .06, 1.1) * g[:, None].astype(np.float32))[..., None]; out[..., 3] = self.gap * self["level"]; n = self["off"]
        if n >= 0:
            for i in range(max(0, int(n) - 5), min(200, int(n) + 1)):
                x, y = self.spots[i].astype(int); s = int(.10 * self.px); k = max(0, 1 - (n - i) / 5); box = np.s_[max(0, y - s):y + s, max(0, x - s):x + s]; out[box][..., :3] = out[box][..., :3] * (1 - k) + rgb(GOLD) * k; s = int(.06 * self.px); box = np.s_[max(0, y - s):y + s, max(0, x - s):x + s]; out[box][..., :3] *= 1 - k; out[box][..., 3] = self["level"]
        return out


# ---- the bill
class Bill(Painted):
    """One column, to scale: a million numbers is .05 high. words, places, norm run from 0 to 1, blocks from 0 to 12. missing: 0 to 1 slides the top block out to the left."""
    X, FOOT, UNIT, WIDE = 5.72, -3.45, .05, 1.2
    def __init__(self, **v):
        super().__init__(self.X, self.FOOT + 3.2, self.WIDE, 6.4, **(dict(words=0., places=0., blocks=0., norm=0., level=1., gold=0.) | v)); self.set_z_index(6); self.fresh()
    def top(self): return self.FOOT + self.UNIT * (38.597 * self["words"] + .786 * self["places"] + 7.088 * self["blocks"])
    def total(self): return 38_597_376 * self["words"] + 786_432 * self["places"] + 7_087_872 * self["blocks"] + 1_536 * self["norm"]
    def pic(self):
        if not hasattr(self, "tx"): self.tx = [wall(TAB["words"], self.W, self.H, 60), wall(TAB["b3"][1], self.W, self.H, 60)]
        y = (self.H - np.arange(self.H) - .5) / self.px / self.UNIT; q = (np.arange(self.W) + .5) / self.W; out = np.zeros((self.H, self.W, 4), np.float32); a, b = 38.597 * self["words"], .786 * self["places"]; blocks = 7.088 * self["blocks"]; e = 1.3 / self.px / self.UNIT
        w = y < a; p = (y >= a) & (y < a + b + (.4 if b > .3 else 0)); k = (y - a - b) / 7.088; z = (y >= a + b) & (y < a + b + blocks); out[w, :, :3] = rgb(PALE) * np.clip(.62 + .33 * self.tx[0][w], .1, 1)[..., None]
        out[z, :, :3] = (np.where((q < 1 / 3)[None, :, None], rgb(VIOLET), rgb(STONE)) * np.clip(.62 + .33 * self.tx[1][z], .1, 1)[..., None]); seams = z & (np.abs(k - np.rint(k)) * 7.088 < e); out[seams, :, :3] = rgb("#10131B"); out[p, :, :3] = rgb(GOLD); out[w | p | z, :, 3] = self["level"]; g = self["gold"]
        if g > 0: t = z & (k > np.ceil(self["blocks"] - 1e-6) - 1); out[t, :, :3] = out[t, :, :3] * (1 - .55 * g) + rgb(GOLD) * .55 * g
        return out
def frame(): return Rectangle(width=Bill.WIDE + .12, height=TOTAL / 1e6 * Bill.UNIT + .12, stroke_color=EDGE, stroke_width=2.4, fill_color="#0E1017", fill_opacity=.9).move_to([Bill.X, Bill.FOOT + TOTAL / 2e6 * Bill.UNIT, 0]).set_z_index(5)
def total_of(b, size=30, y=3.22):
    c = Counter(b.total(), Bill.X, y, size, INK); c.set_z_index(7); c.add_updater(lambda m: m.n.set_value(b.total()), index=0); return c
def line_item(name, n, y, x=1.7): return VGroup(plate(name, x, y + .52, 34, SOFT), plate(n, x, y - .52, 48, GOLD))
SIDE = dict(zoom=.80, camx=1.6)          # the machine moves left to make room for the bill


# ---- the paper
ROWS = [("117M", "12", "768"), ("345M", "24", "1024"), ("762M", "36", "1280"), ("1542M", "48", "1600")]
class Paper(VGroup):
    """Table 2 of the GPT-2 paper, rebuilt on a lit sheet. .cells[row][column]; .y[row]; .left is where the table starts."""
    def __init__(self, x=0., y=0., w=9.4, h=7.3, size=50, gap=.98, head=True):
        super().__init__(); self.paper = sheet(w, h); u = [-w * .32, 0, w * .32]; top = h / 2 - 1.55; self.top = VGroup(words("Language Models are Unsupervised Multitask Learners", 24, "#33363F", "SEMIBOLD").move_to([0, h / 2 - .45, 0])) if head else VGroup(); self.heads = VGroup(*[label(s, a, top, size * .62, "#5B5E68") for s, a in zip(("Parameters", "Layers", "dmodel"), u)]); self.y = [top - .92 - gap * k for k in range(4)]
        self.cells = VGroup(*[VGroup(*[label(s, a, b, size, PENCIL, "BOLD" if a == u[0] else "SEMIBOLD") for s, a in zip(r, u)]) for r, b in zip(ROWS, self.y)]); rule = lambda b, t: Line([-w * .45, b, 0], [w * .45, b, 0], color="#4A4D57", stroke_width=t); self.rules = VGroup(rule(top + .55, 4), rule(top - .24, 2), rule(self.y[-1] - .36, 4)); self.cap = words("Table 2. Architecture hyperparameters for the 4 model sizes.", min(21, 2.35 * w), "#4A4D57").move_to([0, self.y[-1] - .72, 0])
        self.add(self.paper, self.top, self.heads, self.rules, self.cells, self.cap); self.shift([x, y, 0]); self.at = [b + y for b in self.y]; self.size = size
    def marker(self, k, col=0, color="#FFD34D"): c = self.cells[k][col]; return Rectangle(width=c.width + .36, height=self.size * .0170 + .18, stroke_width=0, fill_color=color, fill_opacity=.95).move_to([c.get_center()[0], self.at[k] + self.size * .0044, 0])
RADFORD = "Radford et al. 2019, page 4"


# ---- the scales
def scales(x, y, tilt, arm=2.15, k=5.2, ghost=None, names=("full", "empty"), size=32):
    """Drawn for a tilt given by a function: the score of "full" minus that of "empty". "full" hangs on the left."""
    def make():
        a = np.radians(np.clip(k * tilt(), -27, 27)); u = A(np.cos(a), np.sin(a)); P = A(x, y); L, R = P - u * arm, P + u * arm; g = VGroup(Line(A(x, y), A(x, y - 2.55), color=EDGE, stroke_width=11), Line(A(x - .75, y - 2.55), A(x + .75, y - 2.55), color=EDGE, stroke_width=11))
        for s in (-1, 1): g.add(Line(P + A(s * (arm + .12), 0), P + A(s * (arm + .42), 0), color=EDGE, stroke_width=5))
        if ghost is not None and ghost()[0] > .01: o, z = ghost(); b = np.radians(np.clip(k * z, -27, 27)); v = A(np.cos(b), np.sin(b)); g.add(DashedLine(P - v * arm, P + v * arm, color=GOLD, stroke_width=6, dash_length=.16).set_opacity(o))
        g.add(Line(L, R, color=INK, stroke_width=12), Circle(.16, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(P))
        for q, n, on in ((L, 0, tilt() > .02), (R, 1, tilt() < -.02)):
            c = GOLD if on else SOFT; pan = q + A(0, -1.05); g.add(Line(q, pan + A(-.72, 0), color=SOFT, stroke_width=2.4), Line(q, pan + A(.72, 0), color=SOFT, stroke_width=2.4), ArcBetweenPoints(pan + A(-.78, 0), pan + A(.78, 0), angle=1.5, color=c, stroke_width=6)); t = NAMES[(names[n], c, size)].copy(); g.add(t.shift(pan + A(0, .14)))
        return g
    for n in names:
        for c in (GOLD, SOFT): NAMES.setdefault((n, c, size), label(n, 0, 0, size, c))
    return redraw(make)
NAMES = {}
GAP = {n: [s["full minus empty"] for s in PASS[n]["steps"]] for n in ("cup", "bottle")}       # start, then after each of the 24 additions


# ---- a model as a map
def city(name, x, y, s, plain=False, lines=True):
    """A square of side s, areas to scale: words, places, then attention and MLPs, block by block. Returns a group: [0] words, [1] places, [2] attention, [3] MLPs, [4] streets."""
    q = COUNT["sizes"][name]; t = q["total"]; w = s * q["words"] / t; p = max(s * q["places"] / t, .008); r = s - w - p; m = r / 3; L = x - s / 2; box = lambda a, b, c: Rectangle(width=max(b, .012), height=s, stroke_width=0, fill_color=c, fill_opacity=1).move_to([a + b / 2, y, 0]); g = VGroup(box(L, w, PALE), box(L + w, p, GOLD), box(L + w + p, m, VIOLET), box(L + w + p + m, 2 * m, STONE)); st = VGroup(); n = {"GPT-2 small": 12, "GPT-2 XL": 48, "GPT-3 6.7B": 32, "GPT-3 175B": 96}[name]
    if lines:
        k = min(n, 48); st.add(*[Line([L + w + p, y - s / 2 + s * i / k, 0], [L + s, y - s / 2 + s * i / k, 0], color="#12141C", stroke_width=2.2 if k < 20 else 1.1) for i in range(1, k)], *[Line([L + w + p + r * i / 12, y - s / 2, 0], [L + w + p + r * i / 12, y + s / 2, 0], color="#12141C", stroke_width=(4 if i == 4 else 1.8) * min(1, s / 4)) for i in range(1, 12)])
    return g.add(st)


# ---- the machine beside the bill
def feet8(m, y=-3.42, ws=WORDS, size=15, z=.8):
    """The words under their rivers, for a machine drawn at .8."""
    g = VGroup(*[tile(w, 0, y, GOLD if k == 12 else INK, size, .46, PITCH * z - .05) for k, w in enumerate(ws)]).set_z_index(5)
    for k, t in enumerate(g): t.k = k; t.add_updater(lambda q: q.move_to([m.at(XS[q.k], 0)[0], y, 0]))
    return g.update()


class Stream(Painted):
    """Real weights running past. at: how far it has run, in screens."""
    def __init__(self, x=0, y=0, w=14.24, h=8, cells=70, big=None, **v): super().__init__(x, y, w, h, **(dict(at=0., level=1., lit=.75) | v)); self.big = np.concatenate([TAB[f"b{b}"][k] for b in (0, 5, 9) for k in (0, 3, 5, 9)]) if big is None else big; self.cells = cells; self.set_z_index(-5); self.fresh()
    def pic(self):
        s = self.W / self.cells; i = (np.arange(self.H) / s + self["at"] * self.H / s).astype(int) % len(self.big); j = (np.arange(self.W) / s).astype(int) % self.big.shape[1]; t = self.big[i[:, None], j[None]]; out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = rgb(PALE) * (np.clip(.36 + .42 * t, .06, 1) * self["lit"])[..., None]; g = ((np.arange(self.W) % s) < 1.5)[None] | (((np.arange(self.H) + self["at"] * self.H) % s) < 1.5)[:, None]; out[g, :3] = rgb(BG); out[..., 3] = self["level"]; return out


def far(x=-4.2, stretch=2., **k): return Machine(**(dict(zoom=.149, merge=1., stretch=stretch, cam=25.2, camx=-x / (.149 * stretch), others=0., number=0.) | k))
