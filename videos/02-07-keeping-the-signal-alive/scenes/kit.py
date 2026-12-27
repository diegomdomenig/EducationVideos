"""Pieces shared by the scenes of 2.7: the glowing towers, bell curves, the cloud in space, and one river seen from close by with its blocks, beads and gold.
Each picture that moves is one painted image. The machine comes from 2.1's folder, see machine() below."""
import json, pathlib, sys
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
from machine import TEX, WATER, DEEP, FOAM, Paint

SOFT, PANEL, WARM, EDGE, SLATE = "#B9C0D0", "#1B1F2B", "#FFF6DA", "#4A5268", "#5A6273"
D_ = json.loads((DATA / "towers.json").read_text()); SIZES = {s: np.array(D_[f"plain x{s}"]) for s in ("0.9", "1", "1.1")}; CUP = json.loads((DATA / "cup.json").read_text())
A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
def says(s, size=30, color=INK, weight="SEMIBOLD"): return typed([s], 0, 0, size, 0, color, weight)[0]


def everything_out(scene, *keep, t=.45):
    k = set(VGroup(*[m for m in keep if isinstance(m, VMobject)]).get_family()) | set(keep); out = [o for o in scene.mobjects if o not in k]
    if out: scene.play(*[FadeOut(o) for o in out], run_time=t)


def redraw(make):
    """always_redraw for a group whose number of parts changes."""
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; norm = lambda s: "".join(c for c in s.lower() if c.isalnum())
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


def root(inside="d", size=30, color=INK):
    """A square root sign over a short text, with its baseline at y = 0."""
    t = says(inside, size, color); h = size * .0118; x = size * .0085; t.shift(RIGHT * (x * 1.35 - t.get_left()[0])); r = t.get_right()[0] + size * .002
    s = VMobject(stroke_color=color, stroke_width=size * .09).set_points_as_corners([A(0, h * .40), A(x * .30, h * .48), A(x * .68, -h * .10), A(x * 1.15, h * 1.12), A(r, h * 1.12)]); s.joint_type = LineJointType.ROUND; return VGroup(t, s)


def beside(*parts, gap=.12, x=0., y=0.):
    """Pieces that share a baseline at y = 0, set in a row and centred on x."""
    cx = 0
    for p in parts: p.shift(RIGHT * (cx - p.get_left()[0])); cx = p.get_right()[0] + gap
    return VGroup(*parts).shift(A(x - (cx - gap) / 2, y))


def pill(s, x, y, size=30, color=INK, w=None, h=None):
    t = label(s, x, y - size * .0036, size, color); h = h or size * .021
    return VGroup(RoundedRectangle(width=w or t.width + .44, height=h, corner_radius=h / 2, stroke_color=color, stroke_width=2.4, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), t)


def bell(x, y, s, h=1., color=INK, reach=2.4, fill=.22, width=3.2):
    """A bell curve of spread s (in screen units) standing on y; it gets lower as it widens. Cut off at x ± reach."""
    s = max(s, .006); u = np.linspace(-min(reach, 3.6 * s), min(reach, 3.6 * s), 90); v = h * min(1.25, (.36 / s) ** .6) * np.exp(-u * u / 2 / s / s)
    line = polyline(np.column_stack([x + u, y + v]), color, width); body = Polygon(*[A(x + a, y + b) for a, b in zip(u, v)], A(x + u[-1], y), A(x + u[0], y), stroke_width=0, fill_color=color, fill_opacity=fill); line.joint_type = LineJointType.ROUND; return VGroup(body, line)


def bead(x, y, r=.13, on=1.): return VGroup(Circle(r * 2.1, stroke_width=0, fill_color=INK, fill_opacity=.06 * on), Circle(r * 1.5, stroke_width=0, fill_color=INK, fill_opacity=.12 * on), Circle(r, stroke_color=INK, stroke_width=2, fill_color="#A9B0C4", fill_opacity=1)).move_to([x, y, 0])


def cells(values, size, x, y):
    """A small grey drawing, such as 2.5's cup."""
    a = np.array(values, float); a = np.clip(.42 + a * .24, 0, 1); lo, hi = rgb("#1C202B"), rgb("#EDEFF5"); im = np.zeros((*a.shape, 4)); im[..., :3] = lo + (hi - lo) * a[..., None]; im[..., 3] = 1; q = max(4, int(size * config.pixel_height / 8 / a.shape[0]))
    big = np.kron(im, np.ones((q, q, 1))); big[::q, :, :3] *= .72; big[:, ::q, :3] *= .72; m = ImageMobject((big * 255).astype(np.uint8)); m.stretch_to_fit_height(size).stretch_to_fit_width(size).move_to([x, y, 0]); return m


# ---------------------------------------------------------------- pictures painted afresh for every frame
class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["cam"], m.to("cam", 3). It is only repainted when a number changed, or always if live."""
    live = False
    def __init__(self, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; a = np.clip(self.draw(), 0, 1); self.pixel_array = (a * 255 + .5).astype(np.uint8); return self
    def surface(self):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); return s, c
    def pixels(self, s):
        """Straight (not premultiplied) colour and opacity."""
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32) / 255; o = np.zeros_like(a); al = a[..., 3:]; o[..., :3] = a[..., 2::-1] / np.maximum(al, 1e-6); o[..., 3:] = al; return o


def over(top, under):
    """One straight-alpha picture on another."""
    a, b = top[..., 3:], under[..., 3:]; al = a + b * (1 - a); out = np.zeros_like(top); out[..., :3] = (top[..., :3] * a + under[..., :3] * b * (1 - a)) / np.maximum(al, 1e-6); out[..., 3:] = al; return out


GRAIN = np.clip(np.abs(np.random.default_rng(12).normal(size=(100, 34))) * .55, 0, 1) ** 1.3


class Towers(Painted):
    """Up to three towers. Every floor is a strip that is bright where many of the signal's numbers lie, so its width is the size of the signal.
    lit: floors reached so far    n: how many floors fit in the frame (4 is a close look)    norm: 0 plain, 1 a normaliser in the middle of every floor
    down: floors the blame has come down    light: strength of the signal's light    x0 x1 x2, l0 l1 l2: place and visibility of each    warm: from pale to gold
    s0 s1 s2: factor per floor, used when floors != 100 or real=False
    g0 g1 g2: the floors show their random weights, and a faint band of light runs up through them again and again (needs live = True)"""
    BASE, TALL, HALF, UNIT = -2.62, 5.7, 1.78, .36
    def __init__(self, floors=100, real=True, half=None, unit=None, **v):
        self.floors, self.real = floors, real; self.HALF = half or self.HALF; self.UNIT = unit or self.UNIT
        super().__init__(**(dict(lit=0., n=floors, norm=0., down=0., light=1., x0=-4.35, x1=0., x2=4.35, l0=1., l1=1., l2=1., warm=0., s0=.9, s1=1., s2=1.1, wall=1., g0=0., g1=0., g2=0.) | v))
    def top(self): return self.BASE + self.TALL
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; px, H, W = self.px, self.H, self.W; out = np.zeros((H, W, 4), np.float32); y = (H / 2 - np.arange(H) - .5) / px; rows = np.flatnonzero((y > self.BASE) & (y < self.top())); f = (y[rows] - self.BASE) / self.TALL * v["n"]; i = np.floor(f).astype(int); u = f - i; tall = self.TALL / v["n"] * px
        for k, name in enumerate(("0.9", "1", "1.1")):
            lv, x0, s = v[f"l{k}"], v[f"x{k}"], v[f"s{k}"]
            if lv < .004: continue
            c0, c1 = max(0, int((x0 - self.HALF) * px + W / 2)), min(W, int((x0 + self.HALF) * px + W / 2)); x = (np.arange(c0, c1) + .5 - W / 2) / px - x0
            if c1 <= c0: continue
            up = SIZES[name][np.clip(i + 1, 0, 100)] if self.real else s ** (i + 1.); fixed = np.where(u < .45, s, 1.); size = np.where(v["norm"] > .5, fixed, up) if v["norm"] in (0., 1.) else up ** (1 - v["norm"]) * fixed ** v["norm"]
            sp = np.maximum(size * self.UNIT, 1e-9); amp = np.minimum(1.12, np.maximum(size, 1e-9) ** -.62); thin = np.minimum(1, sp * px / 1.1); sp = np.maximum(sp, 1.1 / px); g = (amp * thin)[:, None] * np.exp(-np.clip(x[None, :] / sp[:, None], -9, 9) ** 2 / 2)
            seen = np.clip(v["lit"] - f + .5, 0, 1); front = np.exp(-((v["lit"] - f) / (.012 * v["n"] + .1)) ** 2) * (0 < v["lit"] < v["n"] + 1); gap = 1 - ease(3.5, 8, tall) * (1 - np.clip(np.minimum(u, 1 - u) * tall / 1.4 - .15, .28, 1)); side = np.clip((self.HALF - np.abs(x)) / .10, 0, 1)
            g = g * (seen * gap * v["light"] * (1 + .5 * front))[:, None] * side[None, :]; wall = rgb("#191C27"); line = rgb("#2E3446"); floor = ease(3.5, 8, tall) * (np.minimum(u, 1 - u) * tall < .8); base = wall + (line - wall) * (.8 * floor)[:, None]; base = np.repeat(base[:, None, :], len(x), 1)
            rim = np.abs(self.HALF - np.abs(x)) * px < 2.0; base[:, rim] = rgb(EDGE); ink = rgb(WARM) + (rgb(GOLD) - rgb(WARM)) * v["warm"]; col = base * v["wall"] + (ink - base * v["wall"]) * np.clip(g, 0, 1)[..., None]
            if v[f"g{k}"] > .004:
                gc = GRAIN[np.clip(i, 0, 99)][:, np.clip(((x / self.HALF + 1) / 2 * 34).astype(int), 0, 33)]; ph = (self.time * .42 + .25) % 1.25 - .1; band = np.exp(-((f / v["n"] - ph) / .085) ** 2); w_ = np.clip(gc * v[f"g{k}"] * (.15 + .75 * band[:, None]), 0, .95) * side; col = col + (rgb(WARM) - col) * w_[..., None]
            if v["down"] > 0:
                j = v["n"] - f; wide = np.minimum(.42 * (s ** j), self.HALF - .06); th = np.minimum(1, wide * px / .9); d = np.maximum(wide, .9 / px); on = np.clip(v["down"] - j + .5, 0, 1) * th * (.92 - .42 * ease(.45, 1.6, wide)); chev = .80 + .20 * np.sign(np.sin(2 * np.pi * ((y[rows][:, None] + np.abs(x)[None, :] * .55 * -1 + self.time * .9) / .62))); b = np.clip((d[:, None] - np.abs(x)[None, :]) * px + .5, 0, 1) * on[:, None] * chev; col = col + (rgb(INK) - col) * b[..., None]
            al = np.maximum(v["wall"], np.clip(g, 0, 1)) * lv; sl = np.ix_(rows, np.arange(c0, c1)); a = al if np.ndim(al) else np.full(g.shape, al); keep = a[..., None] >= out[sl][..., 3:]; new = np.dstack([col, a]); out[sl] = np.where(keep, new, out[sl])
        return out


class Space(Painted):
    """Signals of three numbers as points. The view is set by the angle to the diagonal (tilt: 90 is the sheet seen edge-on) and a turn round it. Up on the screen is the diagonal,
    so taking away the average is a fall straight down onto the sheet.   press, round: 0 to 1    globe, ring, sheet, axes, cloud, gold, twin: visibility    far: how far out the twin starts"""
    live = False
    def __init__(self, **v):
        r = np.random.default_rng(11); p = np.array([1.5, .8, -.1]) + r.normal(size=(460, 3)) * np.array([1.8, 1.5, 1.7]); q = np.linalg.norm(p - p.mean(1, keepdims=True), axis=1); p = p[(q > .35) & (q < 4.9)][:300]; self.P = p; self.G = np.array([5., 2., -1.])
        d = np.ones(3) / 3 ** .5; e1 = np.array([1, 0, -1]) / 2 ** .5; self.B = np.stack([e1, np.cross(d, e1), d]); super().__init__(**(dict(tilt=66., turn=25., zoom=.62, x=1.6, y=-.9, press=0., round=0., cloud=0., gold=0., sheet=0., ring=0., globe=0., axes=0., twin=0., far=10., trail=0., span=5.4) | v))
    def move(self, p):
        q = p - self["press"] * p.mean(-1, keepdims=True); r = np.linalg.norm(q, axis=-1, keepdims=True); return q * (1 - self["round"] + self["round"] * 3 ** .5 / r)
    def eye(self, p):
        """World to screen, with depth towards the viewer."""
        a, t = np.radians(self["turn"]), np.radians(self["tilt"]); u, v, w = (np.asarray(p) @ self.B.T).T; x, y = u * np.cos(a) - v * np.sin(a), u * np.sin(a) + v * np.cos(a); z = self["zoom"]; return np.stack([self["x"] + z * x, self["y"] + z * (w * np.sin(t) + y * np.cos(t)), z * (w * np.cos(t) - y * np.sin(t))], -1)
    def on_sheet(self, r, k=120): a = np.linspace(0, 2 * np.pi, k); return np.stack([r * np.cos(a), r * np.sin(a), 0 * a], 1) @ self.B
    def draw(self):
        s, c = self.surface(); L = lambda p, w, col, a: (c.set_source_rgba(*rgb(col), a), c.set_line_width(w), c.move_to(*p[0][:2]), [c.line_to(*q[:2]) for q in p[1:]], c.stroke())
        def dot(p, r, col, a, halo=2.4):
            for k, o in ((halo, .10), (halo * .7, .16), (1, 1.)): c.arc(p[0], p[1], r * k, 0, 7); c.set_source_rgba(*rgb(col), a * o); c.fill()
        P, z = self.move(self.P), self["zoom"]; E = self.eye(P); g, sh, R = self["globe"], self["sheet"], 3 ** .5; order = np.argsort(E[:, 2])
        def points(which, dim=1.):
            for k in which: near = .5 + .5 * np.clip(E[k, 2] / (3 * z) + .5, 0, 1); dot(E[k], .036 + .016 * near, WARM, self["cloud"] * near * dim, 2.2)
        if g > .01:
            o = self.eye(np.zeros(3)); q = cairo.RadialGradient(o[0] - .3 * R * z, o[1] + .35 * R * z, .1, *o[:2], R * z); q.add_color_stop_rgba(0, *rgb("#5E667C"), .55 * g); q.add_color_stop_rgba(1, *rgb("#232838"), .75 * g); c.arc(*o[:2], R * z, 0, 7); c.set_source(q); c.fill()
        points([k for k in order if E[k, 2] < 0], .55 if g > .5 else 1)
        if sh > .01:
            e = self.eye(self.on_sheet(self["span"])); c.move_to(*e[0][:2]); [c.line_to(*q[:2]) for q in e[1:]]; c.close_path(); c.set_source_rgba(*rgb("#C9D0E0"), .13 * sh); c.fill_preserve(); c.set_source_rgba(*rgb("#C9D0E0"), .65 * sh); c.set_line_width(.022); c.stroke()
            for r in (1.8, 3.6): L(self.eye(self.on_sheet(r)), .012, "#C9D0E0", .22 * sh * (1 - self["ring"]))
        for k, ax in enumerate(np.eye(3) * 6.2): a = self["axes"]; L(self.eye(np.array([-ax * .35, ax])), .018, "#7C8496", .75 * a)
        if g > .01:
            for lat in (-60, -30, 30, 60):
                a = np.radians(lat); e = self.eye(self.on_sheet(R * np.cos(a)) + R * np.sin(a) * self.B[2]); f = e[:, 2] > 0
                for q in range(len(e) - 1):
                    if f[q]: L(e[q:q + 2], .010, "#B9C0D0", .38 * g)
        if self["ring"] > .01:
            e = self.eye(self.on_sheet(R, 200))
            for w, o in ((.16, .08), (.09, .16), (.035, 1.)):
                for q in range(199): L(e[q:q + 2], w, GOLD if g < .5 else SOFT, self["ring"] * o * (1 if e[q, 2] > 0 or g < .5 else .25))
        points([k for k in order if E[k, 2] >= 0])
        G = self.eye(self.move(self.G)); a = self["gold"]
        if self["trail"] > .01: L([self.eye(self.G), G], .02, GOLD, .7 * a * self["trail"]); dot(self.eye(self.G), .05, GOLD, .35 * a * self["trail"], 1.2)
        if a > .01: dot(G, .10, GOLD, a, 2.8)
        if self["twin"] > .01:
            f = self["far"]; q = self.G - self.G.mean(); q = q * 3 ** .5 / np.linalg.norm(q) * f; e = self.eye(q); L([self.eye(q * 0), self.eye(q * max(1, 1))], .016, GOLD, .55 * self["twin"]); dot(e, .11, "#FFFFFF", self["twin"], 2.8)
        return self.pixels(s)


class River(Painted):
    """One river from close by, always equally wide, with a block beside it at every stop. World y runs upwards, stop k is at y = 2k.
    cam, zoom    what is in view        gold: share of the word's own copy at the start        keep: what one stop leaves of it (1: everything)
    seat: the normaliser's place, 0 on the river after the "+", 1 on the reading line        beads, blocks, water: visibility        curve: beads become S-shaped curves
    down: how many stops the blame has come down from stop top, thinner at every stop by keep        first: blocks below this stop are missing    fall: how many beads have dropped, counted from stop fall0"""
    live = True; GAP, HALF = 2., .36
    def __init__(self, **v): self.word = [g for g in words("block", 33, INK).move_to([0, 0, 0]).family_members_with_points()]; super().__init__(**(dict(cam=2., zoom=1., x=-2.6, gold=1., keep=1., seat=0., beads=0., blocks=1., water=1., curve=0., down=0., top=24., fade=.7071, first=1., last=99., pour=1., fall=0., fall0=3.) | v))
    def Y(self, y): return (y - self["cam"]) * self["zoom"]
    def bead_at(self, k): z, b = self["zoom"], self["seat"]; return A(self["x"] + (-self.HALF * z - .62 * z) * b, self.Y(self.GAP * k + .17 * (1 - b) - 1.45 * b))
    def draw(self):
        v = {k: t.get_value() for k, t in self.v.items()}; z, xr, px, H, W = v["zoom"], v["x"], self.px, self.H, self.W; half = self.HALF * z; ys = (H / 2 - np.arange(H) - .5) / px / z + v["cam"]; out = np.zeros((H, W, 4), np.float32)
        c0, c1 = int((xr - half * 1.9) * px + W / 2), int((xr + half * 1.9) * px + W / 2); x = ((np.arange(c0, c1) + .5 - W / 2) / px - xr) / half; u = np.clip(x, -1, 1)
        def tex(speed, seed, zoom=1.): fy = (ys[:, None] * zoom - self.time * speed) * 92 + seed; i0 = np.floor(fy).astype(int); fr = fy - i0; cx = ((u + 1) * 26 + seed).astype(int) % 64; return TEX[i0 % 1024, cx[None, :]] * (1 - fr) + TEX[(i0 + 1) % 1024, cx[None, :]] * fr
        t = tex(.62, 7); rim = (1 - np.abs(u) ** 2.6)[None, :]; tone = np.clip(t * (.42 + .58 * rim) * 1.15, 0, 1.2)[..., None]; col = DEEP * .9 + (WATER * 1.08 - DEEP * .9) * np.clip(tone * 1.55, 0, 1) + (FOAM - WATER) * np.clip(tone - .60, 0, 1) * 1.5
        stops = np.maximum(0, ys / self.GAP - v["first"] + 1); n = np.floor(stops) + ease(0, .10, stops % 1) - 0.; n = np.where(stops > 0, np.maximum(n, 0), 0); n = np.minimum(n, np.maximum(0, v["last"] - v["first"] + 1)); share = v["gold"] * v["keep"] ** n * .62; q = tex(.62, 431, 1.25); order = np.sort(TEX.ravel()[::16]); cut = np.interp(1 - share, np.linspace(0, 1, len(order)), order)[:, None]; m = (np.clip((q - cut) / .05, 0, 1) * (share > 1e-5)[:, None] * rim ** .4)[..., None]; col = col + (rgb(GOLD) * (.80 + .35 * t[..., None]) - col) * m * .92
        edge = np.clip((1 - np.abs(x)) * half * px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(np.abs(x) - 1, 0) * 3.2) * .22 * (np.abs(x) > 1); al = (edge + halo * (1 - edge)) * v["water"]; col = np.where((np.abs(x) > 1)[None, :, None], WATER, col); out[:, c0:c1, :3] = np.clip(col, 0, 1); out[:, c0:c1, 3] = al[None, :]
        if v["down"] > 0:                    # blame, on the same road
            j = v["top"] - ys / self.GAP; k = np.maximum(0, np.floor(j)) + ease(.0, .10, np.maximum(j, 0) % 1) * (j > 0); k = np.maximum(k, 0); wide = .80 * v["fade"] ** k; seen = np.clip((v["down"] - j) * 14, 0, 1) * (j > -.6); chev = .78 + .22 * np.sign(np.sin(2 * np.pi * (ys[:, None] * z - np.abs(x)[None, :] * .22 + self.time * .9) / .52)); b = np.clip((wide[:, None] - np.abs(x)[None, :]) * half * px + .5, 0, 1) * seen[:, None] * chev; out[:, c0:c1, :3] = out[:, c0:c1, :3] * (1 - .50 * seen[:, None, None] * edge[None, :, None]); out[:, c0:c1, :3] += (rgb(INK) - out[:, c0:c1, :3]) * b[..., None]
        s, c = self.surface(); grey = rgb("#8D95A9"); path = lambda p, w, col, a: (c.set_source_rgba(*col, a), c.set_line_width(w), c.move_to(*p[0]), [c.line_to(*q) for q in p[1:]], c.stroke())
        lo, hi = int(np.floor((v["cam"] - 5 / z) / self.GAP)), int(np.ceil((v["cam"] + 5 / z) / self.GAP)) + 1
        for k in range(max(lo, int(np.ceil(v["first"]))), min(hi, int(v["last"])) + 1):
            a = v["blocks"]; yk = self.Y(self.GAP * k); e = xr - half; bx = e - 2.05 * z; y0, y1 = yk - 1.45 * z, yk - .17 * z; w, h = .93 * z, .42 * z; mid = (y0 + y1) / 2
            if a > .01:
                path([(e, y0), (bx, y0), (bx, mid - h)], .024 * z ** .5, grey, a); p = [(bx, mid + h), (bx, y1), (e, y1)]; path(p, .085 * z, WATER * 1.0, a * v["pour"]); path(p, .03 * z, FOAM, a * .55 * v["pour"])
                c.new_sub_path(); r = .07 * z; [c.arc(bx + sx * (w - r), mid + sy * (h - r), r, t0 * np.pi / 2, (t0 + 1) * np.pi / 2) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3))]; c.close_path(); c.set_source_rgba(*rgb("#2A2F3D"), a); c.fill_preserve(); c.set_source_rgba(*rgb("#A9B0C4"), a); c.set_line_width(.022); c.stroke()
                c.arc(xr - half * .55, y1, .105 * z, 0, 7); c.set_source_rgba(*DEEP, a); c.fill_preserve(); c.set_source_rgba(*FOAM, a); c.set_line_width(.018); c.stroke(); d = .055 * z; path([(xr - half * .55 - d, y1), (xr - half * .55 + d, y1)], .022 * z, FOAM, a); path([(xr - half * .55, y1 - d), (xr - half * .55, y1 + d)], .022 * z, FOAM, a)
            if a > .3 and z > .55:
                for g in self.word:          # "block", as outlines: the render machines don't have the font
                    for sub in g.get_subpaths():
                        q = sub[:, :2] * z + (bx, mid); c.move_to(*q[0]); [c.curve_to(*q[n + 1], *q[n + 2], *q[n + 3]) for n in range(0, len(q) - 3, 4)]; c.close_path()
                c.set_source_rgba(*rgb(SOFT), a); c.fill()
            b = v["beads"]
            if b > .01:
                x0, y0b = self.bead_at(k)[:2]; y0b -= (v["fall"] > 0) * 11 * z * float(np.clip(v["fall"] - (k - v["fall0"]), 0, 1)) ** 2; big = .17 * z * (1 + 1.5 * v["curve"])
                for q, o in ((2.0, .07), (1.5, .13)): c.arc(x0, y0b, big * q ** (1 - .6 * v["curve"]), 0, 7); c.set_source_rgba(*rgb(INK), o * b); c.fill()
                c.arc(x0, y0b, big, 0, 7); c.set_source_rgba(*(rgb("#C3C9D8") * (1 - v["curve"]) + rgb(PANEL) * v["curve"]), b); c.fill_preserve(); c.set_source_rgba(*rgb(INK), b); c.set_line_width(.026); c.stroke()
                if v["curve"] > .05: t_ = np.linspace(-1, 1, 30); path([(x0 + q * big * .68, y0b + np.tanh(q * 3) * big * .52) for q in t_], .035, rgb(GOLD), b * v["curve"])
        return over(self.pixels(s), out)


def pinned(river, m, dx, k, dy=0.):
    """Let a label or bell travel with stop k of the river."""
    off = m.get_center() - np.array([0, 0, 0]); m.add_updater(lambda q: q.move_to(A(dx, river.Y(river.GAP * k) + dy * river["zoom"]) + (0 if off is None else 0))); return m.update()


def machine(**k):
    import machine as m; return m, m.Machine(**k)
