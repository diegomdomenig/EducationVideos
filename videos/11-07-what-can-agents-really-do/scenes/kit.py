"""Pieces shared by the scenes of 11.7, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    Road          the coast road in green evening light: milestones, METR's lanterns, a ribbon of light, the post, the trumpet
    lantern       one task: a paper lantern, lit when the model manages it
    week          five folders tied up with string
    Desk, Graph   the desk by the window, and the graph with its last point
    person, orb, folder, wood, planks, page    small parts
The road runs from left to right on a doubling scale: `lo` and `hi` are its ends in log2 of the minutes a person needs. Heights: SH(share).
Lanterns of sections 2 to 4: METR, Time Horizon 1.1, CC BY 4.0 (data/lanterns.json). Ribbons: our own fits (data/ribbons.json). Everything else is drawn.
"""
import json, math, pathlib, sys, types
from contextlib import contextmanager
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *

C |= {k: rgb(v) for k, v in dict(bottle="#10231F", fern="#2B5B4B", moss="#5D8260", straw="#F2D58A", honey="#F0B45C", hill="#17332B", sea="#24493F", road="#C9AE7E", road2="#8E7650", cream="#F3E4C3", amber="#F0A03C", bulb="#FFD98A", shell="#6F5E4A", brass="#D9A441", wood="#7A5234", dwood="#4A3020", bark="#2C1C14", paper="#EFE2C6", ink2="#3A2A20", skin="#E7B98F", plum="#5A3350", peach="#F7C486", leaf="#6E8A55", rust="#A5553A", rose="#C47A62").items()}
DARK, PAPERC, CREAM = "#2B1D16", "#EFE2C6", "#FFF3D6"
FOLD = [rgb(c) for c in ("#B9684A", "#D09A4E", "#7E9060", "#A97B8C", "#C9B183")]
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * f; lerp = lambda a, b, f: a + (b - a) * f


# ------------------------------------------------------------------ slow moves that run on while other things happen
CLOCK = [None]
class Glider:
    """m.glide("cx", 3, 8) moves a number for eight seconds and doesn't hold up the scene. It reads the scene's clock, so labels that follow it stay in step."""
    def value(self, k):
        g = self.__dict__.setdefault("gl", {}).get(k)
        if g is None: return self.v[k].get_value()
        t0, a, b, T, soft = g; u = (CLOCK[0].renderer.time - t0) / T
        if u >= 1: del self.gl[k]; self.v[k].set_value(b); return b
        u = max(0., u); return a + (b - a) * (u * u * (3 - 2 * u) if soft else u)
    def __getitem__(self, k): return self.value(k)
    def settle(self, *ks): [(self.v[k].set_value(self.value(k)), self.gl.pop(k, None)) for k in ks]
    def glide(self, k, x, T, soft=True): self.settle(k); self.gl[k] = (CLOCK[0].renderer.time, self.v[k].get_value(), float(x), T, soft); return self
    def move(self, T, soft=True, **k): [self.glide(a, b, T, soft) for a, b in k.items()]; return self
    def to(self, k, x, **o): self.settle(k); return self.v[k].animate(**o).set_value(x)


class Canvas(Glider, chefkit.Canvas):
    def set(self, **k): self.settle(*k); return super().set(**k)
    def frame(self, w=None, h=None):
        g = Pen(w or config.pixel_width, h or config.pixel_height); self.draw(g, {k: self.value(k) for k in self.v}, self.now); return np.clip(g.done(), 0, 1)


CAM = dict(z=1., cx=0., cy=0., sway=0.)
class Cam(Canvas):
    """A canvas with a camera: z times as large, looking at (cx, cy). Scenes paint in paint(); labels ask P(x, y) where a point is on the screen."""
    def view(self): z = self["z"]; t = CLOCK[0].renderer.time if CLOCK[0] else 0.; q = self["sway"]; return z, self["cx"] + q * .16 * math.sin(.55 * t), self["cy"]
    def P(self, x, y): z, cx, cy = self.view(); return (x - cx) * z, (y - cy) * z
    def draw(self, g, v, t):
        z, cx, cy = self.view()
        if abs(z - 1) + abs(cx) + abs(cy) < 1e-4: return self.paint(g, v, t)
        with lens(g, cx, cy, z): self.paint(g, v, t)


# ------------------------------------------------------------------ the scene and its words
def fin(*ms): return [FadeIn(m, suspend_mobject_updating=False) for m in ms]
class Sc(chefkit.Sc):
    def setup(self):
        """An empty evening lies below everything, so that no change of picture shows a flat dark frame."""
        super().setup(); CLOCK[0] = self; w, h = config.pixel_width, config.pixel_height; g = Pen(w, h); sky(g, 0.); land(g, 0.); a = np.full((h, w, 4), 255, np.uint8); a[..., :3] = np.clip(g.done(), 0, 1) * 255 + .5
        self.dusk = ImageMobject(a, scale_to_resolution=h); self.dusk.height = config.frame_height; self.dusk.set_z_index(-20); self.add(self.dusk)
    def swap(self, *ins, keep=(), t=.5):
        """The old picture goes first, then the new one comes."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)])
        ms = [m for m in self.mobjects if m not in keep and m not in ins and m is not self.dusk]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]; new = [a for a in ins if isinstance(a, Canvas)]; txt = [m for m in ms if not isinstance(m, Canvas)]; old = [m for m in ms if isinstance(m, Canvas)]
        if ms: self.play(*[FadeOut(m) for m in txt], *[m.gone() for m in old], run_time=t * .5); self.remove(*ms)
        if ins: self.play(*[a.come(t) for a in new], *[FadeIn(a) for a in ins if not isinstance(a, Canvas)], run_time=t * .5)
    def show(self, *ms, t=.3): self.play(*[m.come(t) if isinstance(m, Canvas) else FadeIn(m) for m in ms], run_time=t)
    def off(self, *ms, t=.25): self.play(*[m.gone() if isinstance(m, Canvas) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def trade(self, a, b, t=.4):
        a = a if isinstance(a, (list, tuple)) else [a]; b = b if isinstance(b, (list, tuple)) else [b]; self.off(*a, t=t * .45); self.show(*b, t=t * .55)
    def close(self, end, t=.35): self.until(end - t - .02); self.swap(t=2 * t); self.until(end)


def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def on(s, x, y, size=36, color=DARK, weight="BOLD", left=False):
    """Dark words on paper or wood."""
    t = label(s, x, y, size, color, weight); return (t.shift(RIGHT * (x - t.get_left()[0])) if left else t).set_z_index(5)
def card(s, x, y, size=36, color=DARK, fill=PAPERC, edge="#8A6A48", tilt=0., pad=.5):
    """Words on a slip of paper that fits them, kept inside the frame. Several lines: a list."""
    ls = [s] if isinstance(s, str) else s; gap = size * .0215; t = VGroup(*[label(q, x, y - .0034 * size + gap * ((len(ls) - 1) / 2 - k), size, color, "BOLD") for k, q in enumerate(ls)]); w, h = t.width + pad, gap * len(ls) + .16; X_, Y_ = float(np.clip(x, w / 2 - 6.88, 6.88 - w / 2)), float(np.clip(y, h / 2 - 3.85, 3.85 - h / 2)); t.shift([X_ - x, Y_ - y, 0]); x, y = X_, Y_
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_width=0, fill_color="#000000", fill_opacity=.35).move_to([x + .07, y - .07, 0]), RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_color=edge, stroke_width=2.5, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).rotate(tilt).set_z_index(6)
def gold(s, x, y, size=60): return card(s, x, y, size, fill="#FFE27A", edge="#B98A2E")
def source(s, right=True, y=-3.77):
    t = words(s, 23, CREAM); p = RoundedRectangle(width=t.width + .26, height=.37, corner_radius=.06, stroke_width=0, fill_color="#0E1512", fill_opacity=.88); return VGroup(p, t.move_to(p)).move_to([6.98 if right else -6.98, y, 0], aligned_edge=RIGHT if right else LEFT).set_z_index(8)
def drawn(s="our drawing"): return source(s, False)
def ride(m, where, size=None):
    """A label that follows where() = (x, y), and grows with size() if it's given."""
    m.may_overlap = True; h0 = m.height
    def go(q):
        if size and abs(f := h0 * size() / max(q.height, 1e-6) - 1) > 1e-3: q.scale(1 + f)
        q.move_to(A(*where()))
    m.add_updater(go); go(m); return m
def endcard(scene, title, end, at=(0, 0)):
    n = VGroup(label("Next", at[0], at[1] + 1.0, 36, CREAM), label(title, at[0], at[1] - .1, 47, INK, "BOLD")).set_z_index(9); scene.play(FadeIn(n), run_time=.4); scene.until(end - .4); scene.play(FadeOut(n), run_time=.35); scene.until(end)


@contextmanager
def lens(g, cx, cy, z, px=0., py=0.):
    """A camera for one painting: what lies at (cx, cy) lands at (px, py), z times as large."""
    s0 = g.s; s = g.s = s0 * z; X0, Y0 = g.X, g.Y; old = {k: g.__dict__[k] for k in ("X", "Y") if k in g.__dict__}; g.X = lambda x: (x - cx) * s + (px + W_ / 2) * s0; g.Y = lambda y: (H_ / 2 - py) * s0 - (y - cy) * s
    if old: ax, ay = X0(0.), Y0(0.); g.X = lambda x: X0(px + (x - cx) * z); g.Y = lambda y: Y0(py + (y - cy) * z)
    try: yield
    finally:
        g.s = s0
        for k in ("X", "Y"): g.__dict__.pop(k, None)
        g.__dict__.update(old)


# ------------------------------------------------------------------ small parts
def lantern(g, x, y, s, lit, t, k=0, a=1., pole=0., icon=None, flick=0.):
    """A paper lantern, s high. lit 0: a dark paper shell. pole: it hangs from the end of a pole that long."""
    if a < .02: return
    sw = .07 * math.sin(t * 1.1 + k * 1.7) if s > .5 else .05 * math.sin(t * 1.3 + k); y = y + .035 * math.sin(t * .9 + k * 2.3) * min(1., .5 + s); f = lit * (1 - flick * (.5 + .5 * math.sin(t * 9 + k * 4)) * .9) * (.94 + .06 * math.sin(t * 3.1 + k * 1.3)); co, si = math.cos(sw), math.sin(sw); P = lambda u, v: (x + s * (u * co - v * si), y + s * (u * si + v * co))
    if pole > .01: top = P(0, .62); g.line([(x + .42 * s, y - pole), (x + .42 * s, y + .78 * s), top], C["dwood"], .055 * s, a)
    body = mixc(C["shell"], C["amber"], f); q = np.linspace(-1, 1, 7); side = [P(.40 * (1 - .32 * v * v), .42 * v) for v in q]; body_ = side + [P(-.40 * (1 - .32 * v * v), .42 * v) for v in q[::-1]]
    g.poly(body_, body, a, 1.0 * f)
    if s > .24:
        mid = [P(.40 * r * (1 - .32 * v * v), .42 * v) for r, vs in ((.55, q), (-.55, q[::-1])) for v in vs]; g.poly(mid, mixc(C["shell"] * 1.18, C["bulb"], f), .75 * a)
        if f > .05: g.disc(*P(0, -.04), .17 * s, C["hot"], .75 * a * f)
        for v in (-.24, 0, .24): w = .40 * (1 - .32 * (v / .42) ** 2); g.line([P(-w, v), P(0, v - .02), P(w, v)], C["dwood"], .010 * s, .35 * a)
    elif f > .05: g.disc(*P(0, -.02), .20 * s, C["hot"], .8 * a * f)
    for v in (.46, -.46): g.poly([P(-.20, v - .05), P(.20, v - .05), P(.20, v + .05), P(-.20, v + .05)], C["dwood"], a)
    g.line([P(0, -.5), P(.02 * math.sin(t * 2 + k), -.72)], C["rust"], .05 * s, a)
    if s > .24: g.line([P(-.14, .5), P(0, .64), P(.14, .5)], C["dwood"], .03 * s, a)
    if icon: icon(g, x, y, s, a)


def ic(draw):
    """An emblem in dark ink on the lantern's paper, drawn on a unit square."""
    def go(g, x, y, s, a): draw(lambda u, v: (x + u * s, y + v * s), g, s, a)
    return go
INK2 = C["ink2"]
def _word(P, g, s, a): [g.line([P(-.2, v), P(w, v)], INK2, .022 * s, .7 * a) for v, w in ((.18, .2), (.09, .14), (-.10, .2), (-.19, .08))]; g.line([P(-.2, 0), P(-.02, 0)], INK2, .045 * s, a); g.line([P(.15 * math.cos(u) - .11, .065 * math.sin(u)) for u in np.linspace(0, 6.3, 24)], C["rust"], .022 * s, a)
def _lock(P, g, s, a): g.poly([P(-.15, -.2), P(.15, -.2), P(.15, .04), P(-.15, .04)], INK2, .9 * a); g.line([P(-.09, .04)] + [P(-.0 + .1 * math.cos(u) - .0, .1 + .1 * math.sin(u)) for u in np.linspace(3.0, .5, 14)], INK2, .04 * s, .9 * a); g.disc(*P(0, -.06), .035 * s, C["bulb"], a)
def _file(P, g, s, a): g.poly([P(-.14, -.2), P(.14, -.2), P(.14, .1), P(.04, .2), P(-.14, .2)], INK2, .85 * a); [g.line([P(-.08, v), P(.08, v)], C["bulb"], .02 * s, a) for v in (.06, -.02)]; g.line([P(-.08, -.12), P(.02, -.12)], C["rust"], .035 * s, a)
def _script(P, g, s, a): g.line([P(-.2, .2), P(-.2, -.2), P(.22, -.2)], INK2, .025 * s, a); g.line([P(-.17 + .37 * f, .17 - .33 * (1 - math.exp(-3.4 * f))) for f in np.linspace(0, 1, 16)], C["rust"], .042 * s, a)
def _cards(P, g, s, a):
    for u, r in ((-.09, .22), (.0, 0.), (.09, -.22)): co, si = math.cos(r), math.sin(r); g.poly([P(u + p * co - q * si, -.02 + p * si + q * co) for p, q in ((-.085, -.15), (.085, -.15), (.085, .15), (-.085, .15))], C["cream"], a); g.line([P(u + p * co - q * si, -.02 + p * si + q * co) for p, q in ((-.085, -.15), (.085, -.15), (.085, .15), (-.085, .15), (-.085, -.15))], INK2, .018 * s, a)
    g.poly([P(0, .07), P(.05, -.02), P(0, -.11), P(-.05, -.02)], C["rust"], a)
def _robot(P, g, s, a): g.poly([P(-.11, .06), P(.11, .06), P(.11, .24), P(-.11, .24)], INK2, .9 * a); g.poly([P(-.15, -.14), P(.15, -.14), P(.15, .04), P(-.15, .04)], INK2, .9 * a); [g.poly([P(u - .025, .13), P(u + .025, .13), P(u + .025, .18), P(u - .025, .18)], C["bulb"], a) for u in (-.05, .05)]; [g.poly([P(u - .045, -.25), P(u + .045, -.25), P(u + .045, -.15), P(u - .045, -.15)], INK2, .9 * a) for u in (-.08, .08)]
def _copy(P, g, s, a):
    for u, v, c in ((-.06, .05, INK2), (.05, -.05, C["wood"])): g.poly([P(u - .12, v - .15), P(u + .12, v - .15), P(u + .12, v + .15), P(u - .12, v + .15)], c, a); [g.line([P(u - .07, v + w), P(u + e, v + w)], C["cream"], .018 * s, a) for w, e in ((.08, .07), (.02, .03), (-.04, .06))]
def _blank(P, g, s, a): g.poly([P(-.14, -.2), P(.14, -.2), P(.14, .2), P(-.14, .2)], C["cream"], a); g.line([P(-.14, -.2), P(.14, -.2), P(.14, .2), P(-.14, .2), P(-.14, -.2)], INK2, .018 * s, a); g.line([P(-.05, .06), P(-.02, .11), P(.05, .09), P(.04, .02), P(0, -.02), P(0, -.06)], C["rust"], .03 * s, a); g.disc(*P(0, -.12), .02 * s, C["rust"], a)
ICON = {k: ic(f) for k, f in dict(word=_word, lock=_lock, file=_file, script=_script, cards=_cards, robot=_robot, copy=_copy, blank=_blank).items()}


SHIRTS = [rgb(c) for c in ("#B9785A", "#8C6A86", "#D9A867", "#6F7F5E", "#C98F72", "#7A5A6E", "#E3C28E")]
def person(g, x, y, h, t, k=0, a=1., walk=0., arms=0., sit=0., lit=.0):
    """A small figure seen from the front, feet at y."""
    c = SHIRTS[k % len(SHIRTS)]; b = .02 * h * math.sin(t * 2.1 + k * 1.9); P = lambda u, v: (x + u * h, y + b + v * h); st = .07 * walk * math.sin(t * 7 + k)
    for s_ in (-1, 1): g.line([P(.06 * s_, .36), (x + (.07 + st * s_) * s_ * h, y)], C["ink2"], .095 * h, a)
    g.poly([P(-.15, .34), P(.15, .34), P(.17, .66), P(.10, .74), P(-.10, .74), P(-.17, .66)], c, a, .12 + lit)
    for s_ in (-1, 1): g.line([P(.16 * s_, .66), P(.21 * s_, .42 + .45 * arms)], c * .85, .07 * h, a); g.disc(*P(.21 * s_, .42 + .45 * arms), .04 * h, C["skin"], a)
    g.disc(*P(0, .87), .115 * h, C["skin"], a, .1 + lit); g.poly([P(.118 * np.cos(q), .89 + .12 * np.sin(q)) for q in np.linspace(.15, 2.99, 14)], (C["bark"], C["wood"], C["dwood"])[k % 3], a)


def orb(g, x, y, r, t, a=1., lit=.5, k=0):
    """A model: a glass ball with warm light moving inside."""
    g.disc(x, y, r, C["plum"] * .75, a, .1); g.disc(x, y, r, C["peach"], .85 * a, .2, .05 * r + .02)
    n = 26; q = np.arange(n); u = q * 2.4 + t * (.3 + .1 * (q % 3)) + k; d = r * .78 * np.sqrt((q + .5) / n); g.dots(x + d * np.cos(u), y + d * np.sin(u) * .9, C["bulb"], a * (.35 + .65 * lit) * (.6 + .4 * np.sin(t * 3 + q)), 4.5 * min(1.6, max(.5, r)), .7); g.disc(x - .38 * r, y + .45 * r, .13 * r, C["ink"], .7 * a)


def wood(g, x0, y0, x1, y1, n, col, a=1., upright=False, seed=0):
    r = np.random.default_rng(seed); g.rect(x0, y0, x1, y1, col * .7, a, 0, .03)
    for k in range(n):
        c = col * r.uniform(.86, 1.10); d = (x1 - x0 if upright else y1 - y0) / n; b = (x0 + k * d + .012, y0, x0 + (k + 1) * d - .012, y1) if upright else (x0, y0 + k * d + .012, x1, y0 + (k + 1) * d - .012); g.rect(*b, c, a, 0, .02)
        for q in range(2): f = r.uniform(.2, .8); g.line([(b[0] + f * d, b[1] + .05), (b[0] + (f + .03) * d, b[3] - .05)] if upright else [(b[0] + .05, b[1] + f * d), (b[2] - .05, b[1] + (f + .03) * d)], col * .62, .012, .5 * a)


def planks(g, t=0., dark=1., seed=1, warm=1.):
    """Warm wood from edge to edge, with lamplight in the middle."""
    r = np.random.default_rng(seed); n = 9; g.poly([(-8, -5), (8, -5), (8, 5), (-8, 5)], C["dwood"] * .9 * dark)
    for k in range(n):
        y0 = -4.05 + k * .9; c = C["dwood"] * r.uniform(.95, 1.2) * dark; g.rect(-7.3, y0 + .015, 7.3, y0 + .885, c, 1, 0, .01)
        for q in range(4): f = r.uniform(.1, .9); xs = np.linspace(-7.3, 7.3, 24); g.line([(x, y0 + .9 * f + .03 * math.sin(x * .8 + q + k)) for x in xs], C["bark"], .014, .5)
    for q in range(9): g.poly([(7.8 * (1 - .1 * q) * np.cos(u), 4.6 * (1 - .1 * q) * np.sin(u)) for u in np.linspace(0, 6.28, 40)], C["honey"], .036 * warm)


def page(g, x, y, w, h, rot=0., lines=7, seed=0, a=1., col=None, lamp=.03):
    """A sheet of paper with grey writing, turned by rot."""
    co, si = math.cos(rot), math.sin(rot); P = lambda u, q: (x + u * w * co - q * h * si, y + u * w * si + q * h * co); col = C["paper"] if col is None else col; r = np.random.default_rng(seed)
    box = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)]; g.poly([(p[0] + .06, p[1] - .07) for p in (P(*b) for b in box)], C["bark"], .5 * a); g.poly([P(*b) for b in box], col, a, lamp)
    for k in range(lines): q = .38 - .76 * k / max(1, lines - 1); e = r.uniform(.05, .38); g.line([P(-.4, q), P(e if k else -.05, q)], C["ink2"], min(.06, .28 * h / (lines + 2)) * (1.5 if k == 0 else 1), .55 * a)


def tray(g, x, y, r, f, col, a=1.):
    """A clock face of which the share f has gone by."""
    g.disc(x + .06, y - .07, r * 1.06, C["bark"], .5 * a); g.disc(x, y, r * 1.06, C["brass"], a, .1); g.disc(x, y, r * .95, C["cream"], a, .05)
    if f > .002: g.poly([(x, y)] + [(x + .86 * r * math.sin(u), y + .86 * r * math.cos(u)) for u in np.linspace(0, 6.2832 * min(f, .9999), max(3, int(60 * f) + 3))], col, .9 * a, .15)
    for k in range(12): u = k * math.pi / 6; g.line([(x + .80 * r * math.sin(u), y + .80 * r * math.cos(u)), (x + .90 * r * math.sin(u), y + .90 * r * math.cos(u))], C["ink2"], .035 * r, a)
    u = 6.2832 * f; g.line([(x, y), (x + .74 * r * math.sin(u), y + .74 * r * math.cos(u))], C["ink2"], .05 * r, a); g.disc(x, y, .07 * r, C["ink2"], a)


def folder(g, x, y, w, h, col, a=1., rot=0., full=1.):
    """A thick folder, seen from the front, with papers looking out at the top."""
    co, si = math.cos(rot), math.sin(rot); P = lambda u, v: (x + u * w * co - v * h * si, y + u * w * si + v * h * co)
    g.poly([(p[0] + .05 * w, p[1] - .04 * w) for p in (P(-.5, -.5), P(.5, -.5), P(.5, .46), P(-.5, .46))], C["bark"], .45 * a); g.poly([P(-.5, -.5), P(.5, -.5), P(.5, .5), P(.1, .5), P(.02, .56), P(-.42, .56), P(-.5, .5)], col * .74, a)
    for k in range(4): e = .02 * k; g.poly([P(-.46 + e, -.4), P(.46 - .5 * e, -.4), P(.46 - .5 * e, .53 - .02 * k), P(-.46 + e, .54 - .025 * k)], C["paper"] * (.86 + .05 * k), a)
    g.poly([P(-.5, -.5), P(.5, -.5), P(.5, .40), P(-.5, .40)], col, a, .05); g.shade([P(-.5, -.5), P(.5, -.5), P(.5, .40), P(-.5, .40)], *P(0, .4), *P(0, -.5), C["cream"], .26 * a, 0.); g.poly([P(-.38, .06), P(.38, .06), P(.38, .28), P(-.38, .28)], C["cream"], a)
    for k in range(2): g.line([P(-.38, -.18 - .12 * k), P(.1 - .2 * k, -.18 - .12 * k)], col * .6, .02 * w, .8 * a)


def week(g, x, y, s, t=0., tie=1., a=1.):
    """The tied-up week: five folders side by side, 5.6 s wide and 2.6 s tall, its foot at y."""
    g.poly([(x - 2.9 * s, y - .05 * s), (x + 3.0 * s, y - .05 * s), (x + 3.2 * s, y - .22 * s), (x - 2.7 * s, y - .22 * s)], C["bark"], .45 * a)
    for k in range(5): folder(g, x + (k - 2) * 1.09 * s, y + 1.28 * s, 1.12 * s, 2.45 * s, FOLD[k], a)
    if tie > .01:
        z = [(x + u * 2.79 * s * min(1, 2 * tie), y + (.92 + .03 * math.sin(6 * u)) * s) for u in np.linspace(-1, 1, 24)]; g.line([(p[0], p[1] - .05 * s) for p in z], C["bark"], .10 * s, .4 * a * tie); g.line(z, C["cream"], .085 * s, a * tie); g.line([(p[0], p[1]) for p in z], C["rust"], .03 * s, .8 * a * tie, 0, False, (.12 * s, .12 * s))
        for q in (-1, 1): g.line([(x + q * (.42 * math.sin(u)) * s, y + (.92 + .30 * math.sin(2 * u) * .9) * s) for u in np.linspace(0, math.pi, 22)], C["cream"], .085 * s, a * tie); g.line([(x, y + .92 * s), (x + q * .20 * s, y + .55 * s), (x + q * .34 * s, y + .34 * s + .03 * s * math.sin(2 * t + q))], C["cream"], .075 * s, a * tie)
        g.disc(x, y + .92 * s, .10 * s, C["cream"], a * tie)


# ------------------------------------------------------------------ the road of lanterns
LAN = json.loads((DATA / "lanterns.json").read_text()); RIB = json.loads((DATA / "ribbons.json").read_text()); TASKS = LAN["GPT-5 tasks (id, minutes for a person, share of tries that worked)"]; OTHER = LAN["the same tasks, in the same order, for three other models (null: not tried)"]
half = lambda q: [0. if s is None else (1. if s >= .5 else 0.) for s in q]
LOG = np.log2([max(t[1], .5 * (1 + .9 * ((k * .618) % 1)) * .5) for k, t in enumerate(TASKS)]); LIT = np.array([half(OTHER["GPT-4 0314"]), half(OTHER["o1 (Inspect)"]), half([t[2] for t in TASKS]), half(OTHER["Claude Mythos Preview (early)"])])
CURVE = [(LAN["curves"][k]["intercept"], LAN["curves"][k]["coefficient"]) for k in ("GPT-4 0314", "o1 (Inspect)", "GPT-5 (Inspect)", "Claude Mythos Preview (early)")]
ALL, NOSCRIPT, NOCARDS = RIB["all"], RIB["without the training script"], RIB["without the card game"]; MANY = np.array(RIB["families drawn again"])
FLOOR, CEIL = -1.45, 3.30; SH = lambda p: FLOOR + (CEIL - FLOOR) * p; HALF = SH(.5); EGG, FILM, DAY, WEEK, YEAR = 2., math.log2(120), math.log2(480), math.log2(2400), math.log2(120000)
BANDS = (-2.1, 0., math.log2(15), math.log2(60), math.log2(240), math.log2(960), 11.6)


def gathered(lit):
    """Where each lantern stands when every stretch of the road is stacked up, the lit ones at the bottom: a lantern's height is then its place in the share."""
    x, y = np.zeros(len(LOG)), np.zeros(len(LOG)); b = np.clip(np.searchsorted(BANDS, LOG, "right") - 1, 0, 5)
    for k in range(6):
        i = np.flatnonzero(b == k); i = i[np.lexsort((LOG[i], -lit[i]))]; w = BANDS[k + 1] - BANDS[k]; c = max(1, round((len(i) * w * .83 / 4.75) ** .5)); r = math.ceil(len(i) / c)
        for j, q in enumerate(i): row = j // c; n = min(c, len(i) - row * c); x[q] = BANDS[k] + w * (.5 + ((j % c) - (n - 1) / 2) / c * .86); y[q] = SH((j // c + .5) / r)
    return x, y
GATHER = [gathered(l) for l in LIT]; _r = np.random.default_rng(5); FREE = SH(_r.uniform(.04, .97, len(LOG))); ORDER_ = _r.permutation(len(LOG)) / len(LOG)
def spread(x, y, gap=.42):
    """Push lanterns apart so that none hides another."""
    x, y = x * .83, y.copy()
    for _ in range(140):
        dx, dy = x[:, None] - x[None], y[:, None] - y[None]; d = np.hypot(dx, dy) + 1e-6; f = np.clip(gap - d, 0, None) / d * .28; np.fill_diagonal(f, 0); y = np.clip(y + (f * dy).sum(1), SH(.03), SH(.98)); x = x + .30 * (f * dx).sum(1)
    return x / .83, y
FREEX, FREE = spread(LOG, FREE)
_q = np.random.default_rng(11); NEWX = np.sort(np.r_[_q.normal(6.6, 1.9, 118).clip(1.2, 11.0), _q.uniform(7.0, 10.9, 59)]); NEWY = SH(_q.uniform(.05, .95, 177)); NEWX, NEWY = spread(NEWX, NEWY, .52); NEWL = (_q.random(177) < 1 / (1 + np.exp(-(5.02 - .447 * NEWX + .6)))).astype(float)          # section 5: 177 shorter tasks, a drawing
FIVE = [(12.0, .24, 1), (11.75, .80, 0), (12.95, .50, 0), (13.1, .90, 0), (14.05, .68, 0)]
chance = lambda a, b, l: 1 / (1 + np.exp(-(a + b * l)))


def sky(g, t, night=0.):
    """Evening after the sun: bottle green above, straw and honey at the sea. No other film of the part has this light."""
    full = [(-20, -20), (20, -20), (20, 20), (-20, 20)]; d = 1 - .55 * night; g.poly(full, C["fern"] * d); g.shade(full, 0, -.2, 0, 4.2, C["bottle"], 0., 1.); g.shade(full, 0, -2.0, 0, .9, C["moss"] * d, 1., 0.); g.shade(full, 0, -2.0, 0, -.55, C["straw"], .92 * d, 0.); g.shade(full, 0, -2.0, 0, -1.5, C["honey"], .8 * d, 0.)
    r = np.random.default_rng(8); n = 70; g.dots(r.uniform(-7, 7, n), r.uniform(1.2, 4, n), C["cream"], (.20 + .16 * np.sin(t * 1.5 + np.arange(n))) * (1 + night), 1.6, .1)
    for k in range(5):
        x = (r.uniform(-9, 9) + t * (.04 + .015 * k)) % 20 - 10; y = r.uniform(-1.2, .3); w = r.uniform(2.0, 4.2); g.poly([(x + w * np.cos(u), y + .07 * np.sin(u)) for u in np.linspace(0, 6.28, 24)], C["straw"], .16 * d)


def land(g, t, night=0.):
    """Sea, headlands and the road with its edge of stones."""
    d = 1 - .45 * night; full = [(-20, -1.95), (20, -1.95), (20, -20), (-20, -20)]; g.poly(full, C["sea"] * d); g.shade(full, 0, -1.95, 0, -2.6, C["straw"], .55 * d, 0.)
    r = np.random.default_rng(2)
    for k in range(26): x, y = r.uniform(-7.4, 7.4), r.uniform(-2.25, -1.99); g.line([(x, y), (x + r.uniform(.2, .8), y)], C["straw"], .018, (.35 + .25 * math.sin(t * 2 + k)) * d)
    for q, (x0, w, h) in enumerate(((-6.6, 3.2, .62), (6.9, 2.6, .42), (3.6, 1.5, .16))): g.poly([(x0 + w * u, -1.97 + h * max(0, 1 - u * u) ** 1.3 * (1 + .12 * math.sin(9 * u + q))) for u in np.linspace(-1, 1, 40)], C["hill"] * (1 + .25 * q) * d)
    xs = np.linspace(-7.4, 12.2, 54); top = [(x, -2.27 + .035 * math.sin(x * .9)) for x in xs]; g.poly([(-7.4, -4.6), *top, (12.2, -4.6)], C["hill"] * 1.15 * d); g.poly([(x, y - .07) for x, y in top] + [(x, -3.02 + .03 * math.sin(x * .7)) for x in xs[::-1]], C["road"] * d, 1, .06); g.shade([(-7.4, -2.3), (12.2, -2.3), (12.2, -3.05), (-7.4, -3.05)], 0, -2.3, 0, -3.05, C["road2"] * d, 0., .7)
    for k in range(78): x = -7.3 + k * .25; g.disc(x, -3.06 + .02 * math.sin(3 * k), .055 + .02 * math.sin(5 * k), C["cream"] * .62 * d)


def milestone(g, kind, x, s, a, t):
    """A small thing on the road for each length: egg, film, day, week, year."""
    if a < .02: return
    y = -2.92; g.poly([(x + .62 * s * np.cos(u), y + .07 * np.sin(u)) for u in np.linspace(0, 6.28, 20)], C["bark"], .35 * a)
    if kind == 0:
        g.poly([(x - .24 * s, y), (x + .24 * s, y), (x + .17 * s, y + .20 * s), (x + .30 * s, y + .36 * s), (x - .30 * s, y + .36 * s), (x - .17 * s, y + .20 * s)], C["rust"], a); g.poly([(x + .25 * s * np.cos(u), y + (.55 + (.36 if np.sin(u) > 0 else .25) * np.sin(u)) * s) for u in np.linspace(0, 6.28, 30)], C["cream"], a, .15)
    elif kind == 1:
        g.disc(x, y + .48 * s, .46 * s, C["bark"], a); g.disc(x, y + .48 * s, .46 * s, C["brass"], a, .1, .05 * s); u0 = t * .8; [g.disc(x + .25 * s * math.cos(u0 + q * 1.2566), y + (.48 + .25 * math.sin(u0 + q * 1.2566)) * s, .10 * s, C["straw"], a) for q in range(5)]; g.disc(x, y + .48 * s, .06 * s, C["straw"], a)
    elif kind == 2: tray(g, x, y + .52 * s, .46 * s, (t * .08) % 1, C["honey"], a)
    elif kind == 3: week(g, x, y + .02, .235 * s, t, 1., a)
    else:
        g.rect(x - .46 * s, y, x + .46 * s, y + .88 * s, C["cream"], a, .06, .04); g.rect(x - .46 * s, y + .68 * s, x + .46 * s, y + .88 * s, C["rust"], a, 0, .04)
        for q in range(12): g.rect(x + (-.39 + .205 * (q % 4)) * s, y + (.50 - .19 * (q // 4)) * s, x + (-.25 + .205 * (q % 4)) * s, y + (.62 - .19 * (q // 4)) * s, FOLD[q % 5], a, 0, .02)


def post(g, x, top, a=1., glow=.4):
    """A wooden post with a brass ring at `top`."""
    if a < .02: return
    y0 = -2.75; g.poly([(x - .3, y0), (x + .3, y0), (x + .5, y0 - .08), (x - .1, y0 - .08)], C["bark"], .4 * a); g.rect(x - .105, y0, x + .105, top - .30, C["wood"] * 1.12, a, 0, .03, C["dwood"], .02, a); g.line([(x - .04, y0 + .1), (x - .03, top - .4)], C["dwood"], .018, .6 * a); g.disc(x, top, .30, C["dwood"], a, 0, .13); g.disc(x, top, .30, C["brass"], a, glow, .08)


def trumpet(g, lo, hi, n, a, warm=1., sh=None):
    """n ribbons as one array: how much light falls on every pixel."""
    if n < 1 or a < .01: return
    w, h = g.w // 2, g.h // 2; n = int(min(n, len(MANY))); l = lo + ((np.arange(w) + .5) / w * W_ - W_ / 2 + 6.6) / 13.2 * (hi - lo); y = (sh or SH)(chance(MANY[:n, :1], MANY[:n, 1:], l[None])); p = (H_ / 2 - y) / H_ * h; dens = np.zeros((h + 2) * w, np.float32); i = np.floor(p).astype(int); f = (p - i).astype(np.float32); at = np.arange(w)[None]
    for q, k in ((0, 1 - f), (1, f)): dens += np.bincount((np.clip(i + q, 0, h + 1) * w + at).ravel(), k.ravel(), len(dens)).astype(np.float32)
    dens = gaussian_filter(dens.reshape(h + 2, w)[:h], (.55, .4)); v = np.clip(1 - np.exp(-dens * (.10 + 14 / max(n, 24))), 0, 1); z = np.clip(np.log1p(dens) / np.log1p(.10 * n + 6), 0, 1)[..., None]; z2 = np.clip(z * 2 - 1, 0, 1); z1 = np.clip(z * 2, 0, 1)
    col = (rgb("#9A5F22") * (1 - z1) + C["brass"] * 1.02 * z1) * (1 - z2) + rgb("#FFE9A8") * z2; col = np.clip(col * (1 + .14 * np.sin(np.linspace(0, 9, h))[:, None, None] * z1 * (1 - z2)), 0, 1); up = lambda q: np.asarray(Image.fromarray(q.astype(np.float32)).resize((g.w, g.h), Image.BILINEAR)); m = up(v)[..., None] * a
    g.surf.flush(); b = g.buf[..., :3]; b[...] = np.clip(b * (1 - m) + np.stack([up(col[..., q]) for q in (2, 1, 0)], -1) * 255 * m + .5, 0, 255); g.surf.mark_dirty(); g.lamp += np.stack([np.asarray(Image.fromarray((v * v * col[..., q]).astype(np.float32)).resize((g.lw, g.lh), Image.BILINEAR)) for q in range(3)], -1) * .22 * a * warm


class Road(Cam):
    """lo, hi: ends of the road. m0..m4: milestones. rise: lanterns leave the ground. light: how far the light has run (0 to 1). stack: gathered in stretches. model: 0 GPT-4, 1 o1, 2 GPT-5, 3 Mythos Preview.
    a, b: the ribbon's curve; draw: how much of it is drawn; post, at: the post and its place when it's free (at < -50: on the ribbon's half). many: ribbons of the trumpet. new: section 5's lanterns; dim: how far the darkness has come from the left."""
    base = CAM | dict(lo=-2.4, hi=13.2, m0=1., m1=1., m2=1., m3=1., m4=1., rise=0., light=0., stack=0., model=2., a=CURVE[2][0], b=CURVE[2][1], draw=0., post=0., at=-99., many=0., tube=1., new=0., dim=-3., five=0., fade=0., night=0., half=0., range=0., tall=0., orb=0., big=0., four=0., script=1., cards=0.)
    def x(self, l): return (l - self["lo"]) / (self["hi"] - self["lo"]) * 13.2 - 6.6
    def mid(self): return -self["a"] / self["b"] if self["at"] < -50 else self["at"]
    def ends(self, v=None): f = sm(0, 1, (v or self)["tall"]); return lerp(FLOOR, -3.0, f), lerp(CEIL, 3.75, f)
    def ring(self): e = self.ends(); return self.P(self.x(self.mid()), (e[0] + e[1]) / 2)
    def paint(self, g, v, t):
        sky(g, t, v["night"]); land(g, t, v["night"]); k = 13.2 / (v["hi"] - v["lo"]); X = lambda l: (l - v["lo"]) * k - 6.6
        e0, e1 = self.ends(v); sh = lambda p: e0 + (e1 - e0) * p; hf = sh(.5); re = lambda y: sh((y - FLOOR) / (CEIL - FLOOR))
        stones_ = lambda: [milestone(g, q, X(l), 1.35, v[f"m{q}"], t) for q, l in enumerate((EGG, FILM, DAY, WEEK, YEAR))]
        if v["tall"] < .02: stones_()
        mid = -v["a"] / v["b"] if v["at"] < -50 else v["at"]
        if v["rise"] > .01 and v["fade"] < .99:
            i = int(np.clip(math.floor(v["model"]), 0, 2)); f = v["model"] - i; e = f * f * (3 - 2 * f); lit = LIT[i] * (1 - e) + LIT[i + 1] * e; gx, gy = [GATHER[i][q] * (1 - e) + GATHER[i + 1][q] * e for q in (0, 1)]; s = v["stack"]; s = s * s * (3 - 2 * s); xs = X(FREEX * (1 - s) + gx * s); ys = FREE * (1 - s) + gy * s; size = .40 * (1 - s) + .33 * s
            for q in np.argsort(-ys):
                up = sm(ORDER_[q] * .7, ORDER_[q] * .7 + .3, v["rise"])
                if up < .01 or abs(xs[q]) > 7.4: continue
                on_ = lit[q] * sm(0, .04, v["light"] * 1.05 - (LOG[q] + 2) / 14.); near = .5 * math.exp(-((xs[q] - X(mid)) / .7) ** 2) * v["post"] if v["at"] > -50 else 0.
                lantern(g, xs[q], lerp(-2.6, ys[q], up), size * (1 + .35 * near), on_, t, q, min(1, up * 2) * (1 - v["fade"]) * (.78 + .22 * max(on_, near)))
        if v["new"] > .01:
            for q in range(177):
                up = sm((q % 13) / 13 * .6, (q % 13) / 13 * .6 + .4, v["new"]); x = X(NEWX[q])
                if abs(x) < 7.4 and up > .01: a = up * (1 - .93 * sm(-.6, .6, v["dim"] - NEWX[q])) * (1 - v["fade"]); lantern(g, x, lerp(-2.6, re(NEWY[q]), up), .36, NEWL[q], t, q, a, 0)
        if v["five"] > .01:
            for q, (l, p, on_) in enumerate(FIVE):
                here = (v["script"] if q == 0 else 1 - v["cards"] if q == 1 else 1.); lantern(g, X(l), lerp(-2.6, sh(p), min(1, v["five"])) + 6 * (1 - here), .62 + .28 * v["big"], on_, t, q, min(1, v["five"]) * (1 - v["fade"]), 0, ICON[("script", "cards", "robot", "copy", "blank")[q]])
        if v["many"] >= 1: trumpet(g, v["lo"], v["hi"], v["many"], v["tube"], 1., sh)
        if v["tall"] >= .02: stones_()
        if v["half"] > .01: g.line([(-6.9, hf), (-6.9 + 13.8 * v["half"], hf)], C["cream"], .035, .9, .2, False, (.16, .14))
        if v["range"] > .01:
            x0, x1 = X(math.log2(780)), X(math.log2(2645 * 60)); m = X(math.log2(40.3 * 60)); a0, a1 = lerp(m, x0, v["range"]), lerp(m, x1, v["range"]); g.line([(a0, hf), (a1, hf)], C["bark"], .20, .6); g.line([(a0, hf), (a1, hf)], C["gold"], .11, 1, .8); [g.line([(x, hf - .28), (x, hf + .28)], C["gold"], .11, 1, .6) for x in (a0, a1)]
        if v["draw"] > .005:
            l = np.linspace(v["lo"] - .4, v["lo"] - .4 + (v["hi"] - v["lo"] + (.8 if v["draw"] < .999 else 6.)) * v["draw"], 120); pts = list(zip(X(l), sh(chance(v["a"], v["b"], l)))); g.line(pts, C["brass"], .17, .55, .9); g.line(pts, C["hot"], .075, 1, .9)
        post(g, X(mid), lerp(-2.0, hf, v["post"]), min(1, 3 * v["post"]))
        if v["four"] > .01: l4 = (math.log(4) - v["a"]) / v["b"]; post(g, X(l4), lerp(-2.0, sh(.8), v["four"]), min(1, 3 * v["four"]), .8)
        if v["orb"] > .01: orb(g, -8.2 + 14.6 * (v["orb"]), -2.45, .42, t, 1., .8)


NAMES_ = ("4 min", "2 h", "8 h", "40 h", "1 year")
def inside(m, p, w): return (float(np.clip(p[0], w - 6.95, 6.95 - w)), p[1]) if m["z"] < 1.02 and abs(p[0]) < 7.1 else p          # a word at the frame's edge stays readable
def stones(m, which=range(5), size=44, names=NAMES_):
    """The milestones' words, which walk with the road."""
    g = VGroup()
    for q in which: k = label(names[q], 0, 0, size, CREAM, "BOLD").set_z_index(6); up = float(k.get_center()[1]); g.add(ride(k, lambda q=q, up=up, k=k: inside(m, m.P(m.x((EGG, FILM, DAY, WEEK, YEAR)[q]), -3.46 + up), k.width / 2), lambda: m["z"] ** .7))
    return g
def side_sign(m, s, size=40, dy=.35, fill=PAPERC, dx=1.85):
    """A board to the right of the post's ring, above the slope."""
    c = card(s, 0, 0, size, fill=fill); w = c.width; return ride(c, lambda: (min(m.ring()[0] + dx + w / 2, 6.9 - w / 2), min(m.ring()[1] + dy, 3.85 - c.height / 2)))
def post_sign(m, s, size=40, dy=.95, dx=0., fill=PAPERC):
    """A board on the post, above its ring."""
    return ride(card(s, 0, 0, size, fill=fill), lambda: (float(np.clip(m.ring()[0] + dx, -5.6, 5.6)), m.ring()[1] + dy))


# ------------------------------------------------------------------ the desk and the graph
def room(g, t, evening=0., wide=1.):
    """A desk by a window. Morning is straw-coloured, evening green outside with a lamp inside."""
    wall = mixc(rgb("#C9A877"), rgb("#5E4433"), evening); full = [(-8, -5), (8, -5), (8, 5), (-8, 5)]; g.poly(full, wall); g.shade(full, 0, 4, 0, -2, C["bark"], .45, 0.)
    x0, y0, x1, y1 = -3.9, .15, 3.9, 3.72; g.rect(x0 - .22, y0 - .22, x1 + .22, y1 + .22, C["cream"] * (1 - .45 * evening), 1, 0, .06); g.rect(x0, y0, x1, y1, mixc(rgb("#F6E3AE"), C["fern"] * .7, evening), 1, .35 * (1 - evening), .02); box = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; g.shade(box, 0, y0, 0, y0 + 2.2, C["honey"], .75, 0.)
    for q, h in ((0, .7), (1, .4)): xs = np.linspace(x0, x1, 40); g.poly([(x0, y0)] + [(x, y0 + h * (.6 + .4 * math.sin(x * (1.1 + .5 * q) + 2 * q))) for x in xs] + [(x1, y0)], mixc(C["leaf"], C["hill"], .35 + .6 * evening) * (1 - .2 * q))
    for q in range(4): bx = x0 + (t * .1 + q * 2.3) % (x1 - x0); g.line([(bx - .1, 2.6 + .2 * math.sin(q * 3 + t)), (bx, 2.55 + .2 * math.sin(q * 3 + t)), (bx + .1, 2.62 + .2 * math.sin(q * 3 + t))], C["dwood"], .025, .6)
    g.rect(-.09, y0, .09, y1, C["cream"] * (1 - .45 * evening)); g.rect(x0, 1.95, x1, 2.09, C["cream"] * (1 - .45 * evening))
    wood(g, -7.4, -4.3, 7.4, -1.1, 5, mixc(rgb("#A8713F"), C["wood"], .5 * evening), 1, False, 3); g.shade([(-8, -1.1), (8, -1.1), (8, -4.3), (-8, -4.3)], 0, -1.1, 0, -4.2, C["straw"], .22, 0.)
    lamp(g, -6.0, -1.7, 1.3, .25 + .75 * evening)


def lamp(g, x, y, s, on_=1., a=1.):
    """A desk lamp."""
    g.poly([(x - .5 * s, y), (x + .5 * s, y), (x + .35 * s, y + .14 * s), (x - .35 * s, y + .14 * s)], C["brass"] * .8, a); g.line([(x, y + .1 * s), (x - .2 * s, y + .95 * s), (x + .30 * s, y + 1.75 * s)], C["brass"], .08 * s, a)
    if on_ > .05:
        for q in range(4): g.poly([(x + .15 * s, y + 1.45 * s), (x + .85 * s, y + 1.35 * s), (x + (1.9 - .2 * q) * s, y - .1 * s), (x - (.5 - .2 * q) * s, y - .1 * s)], C["bulb"], .09 * on_ * a, .06 * on_)
    g.poly([(x + .02 * s, y + 1.42 * s), (x + .98 * s, y + 1.30 * s), (x + .62 * s, y + 1.98 * s), (x + .24 * s, y + 2.02 * s)], C["rust"], a, .1); g.disc(x + .5 * s, y + 1.36 * s, .13 * s, C["hot"], a * on_, on_)


class Desk(Cam):
    """tie: the string. fan: the folders come apart. sort: two piles. evening. lap: the laptop's lid (1 open)."""
    base = CAM | dict(drop=5., tie=1., fan=0., sort=0., evening=0., zoom=1., lap=0.)
    AT = [(-3.6, -2.0), (-1.45, -2.0), (3.7, -2.0), (.7, -2.0), (5.6, -2.0)]
    def spot(self, k, v=None):
        v = v or {q: self[q] for q in self.base}; f, s = sm(0, 1, v["fan"]), sm(0, 1, v["sort"]); x = lerp((k - 2) * 1.09 * 1.35, (k - 2) * 2.45, f); y = -3.25 + 1.28 * 1.35; X = [-4.6, -2.9, 2.9, -1.2, 4.6][k]; y += 7 * (1 - sm(0, 1, v["drop"] - k)); return lerp(x, X, s), lerp(y, y + .05 * (k % 2), s), lerp(0, .10 * (k - 2) * .6, f) * (1 - s)
    def paint(self, g, v, t):
        room(g, t, v["evening"]); L = v["lap"]
        if v["fan"] < .005 and v["sort"] < .005 and v["drop"] > 4.99: week(g, 0, -3.25, 1.35, t, v["tie"])
        else:
            for k in range(5): x, y, r = self.spot(k, v); folder(g, x, y, 1.12 * 1.35, 2.45 * 1.35, FOLD[k], 1., r)
        if L > .01: x, y = 5.35, -3.0; g.poly([(x - 1.35, y), (x + 1.35, y), (x + 1.55, y - .5), (x - 1.55, y - .5)], C["cream"] * .62, L); h = 1.75 * v["zoom"]; g.poly([(x - 1.3, y), (x + 1.3, y), (x + 1.3, y + h), (x - 1.3, y + h)], C["bark"], L); h > .3 and g.poly([(x - 1.18, y + .1), (x + 1.18, y + .1), (x + 1.18, y + h - .1), (x - 1.18, y + h - .1)], C["straw"], L * .9, .3)


DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri")
def days(m):
    """The folders' names, which stay on them."""
    g = VGroup()
    for k, s in enumerate(DAYS):
        q = label(s, 0, 0, 34, DARK, "BOLD").set_z_index(5); q.now_r = 0.; q.now_s = 1.
        def go(z, k=k): x, y, r = m.spot(k); z.rotate(r - z.now_r); z.now_r = r; f = m["z"] / z.now_s; z.scale(f) if abs(f - 1) > 1e-3 else None; z.now_s *= f if abs(f - 1) > 1e-3 else 1.; z.move_to(A(*m.P(x - .17 * 3.3 * math.sin(r), y + .17 * 3.3 * math.cos(r))))
        q.may_overlap = True; q.add_updater(go); go(q); g.add(q)
    return g


POINTS = [((int(c["released"][:4]) - 2023) + (int(c["released"][5:7]) - 1) / 12, c["half at minutes"] / 60) for c in LAN["curves"].values()] + [(3.86, 40.3)]          # year since 2023, hours
class Graph(Canvas):
    """Points climbing in the evening sky. n: how many. top: hours at the frame's upper edge. low, high: ends of the last point's range. Seven points from METR's 1.1 file, the last from its update of November 2026."""
    base = dict(n=8., top=46., low=40.3, high=40.3, pulse=0., line=1.)
    def y(self, h, top=None): return -2.75 + 6.3 * h / (top or self["top"])
    X = staticmethod(lambda u: -5.9 + 11.6 * u / 4.05)
    def draw(self, g, v, t):
        sky(g, t); full = [(-8, -5), (8, -5), (8, -2.75), (-8, -2.75)]; g.poly(full, C["hill"]); g.line([(-6.9, -2.75), (6.9, -2.75)], C["cream"], .035, .9); Y = lambda h: self.y(h, v["top"])
        for h in ((8, 16, 24, 32, 40) if v["top"] < 150 else (500, 1000, 1500, 2000, 2500)):
            if Y(h) < 3.9: g.line([(-6.9, Y(h)), (6.9, Y(h))], C["cream"], .016, .22)
        P = [(self.X(u), Y(h)) for u, h in POINTS]; n = v["n"]
        if v["line"] > .01: xs = np.linspace(P[0][0], self.X(3.86), 60); k = math.log(40.3 / .5) / (3.86 - .9); ys = [Y(40.3 * math.exp(-k * (3.86 - (x + 5.9) * 4.05 / 11.6))) for x in xs]; m = int(60 * min(1, n / 8)); m > 1 and g.line(list(zip(xs, ys))[:m], C["bulb"], .075, .85 * v["line"], .5, False, (.20, .16))
        for k, (x, y) in enumerate(P):
            a = float(np.clip(n - k, 0, 1)); last = k == 7; r = .23 + (.07 + .05 * math.sin(4 * t) * v["pulse"]) * last
            if last and v["high"] > v["low"] + .1: g.line([(x, Y(v["low"])), (x, min(5, Y(v["high"])))], C["gold"], .11, 1, .8); [g.line([(x - .28, Y(h)), (x + .28, Y(h))], C["gold"], .09, 1, .5) for h in (v["low"], v["high"])]
            g.disc(x, y, r * 1.7, C["bulb"], .22 * a, .5); g.disc(x, y, r, C["gold"] if last else C["bulb"], a, 1.); g.disc(x, y, r * .5, C["hot"], a)


class Paper(Canvas):
    """One large sheet on a wooden table in lamplight."""
    base = dict(w=12.6, h=6.5, rot=-.008, y=.1)
    def draw(self, g, v, t): planks(g, t, 1., 12, 1.2); page(g, 0, v["y"], v["w"], v["h"], v["rot"], 0, 0, 1., C["paper"], .1); [g.line([(-5.6, y), (-5.6 + w, y)], C["ink2"], .08, .25) for y, w in ((-2.0, 10.3), (-2.45, 9.4), (-2.9, 6.1))]
