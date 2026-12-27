"""Pieces shared by the scenes of 3.4. The first half (labels, painting, landscapes) comes from 3.2, so that the ravine and the ball look the same.

    Painted, Land, Ravine, ball      as in 3.2
    LOSS, run(..)                    Pocket's invented line, and how it's drawn
    dial, tower, page, save, glass   the things at the controls
    Hall                             thousands of small lights, one image
    writing, Sheet                   what Pocket types, on its lit page
Gold is surprise, red is for a run that blows up, no blue.
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

HEARD = json.loads((DATA / "word_times.json").read_text()); OPT = json.loads((DATA / "opt.json").read_text()); SETTLE = json.loads((DATA / "settle.json").read_text()); TEAM = ThreadPoolExecutor(3)
STEP, PPL = (np.array(OPT[k]) for k in ("step size, 1e-4, by thousand updates", "validation perplexity by thousand updates"))
SOFT, NODE, EDGE, SLATE, PANEL, PLAIN = "#B9C0D0", "#1B1F2B", "#59617A", "#5A6273", "#0E1017", "#99A2B6"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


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
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def dip(self, gone, come, t=.6):
        """Through black from one full picture to the next."""
        d = veil(1., 14); pics = [m for m in gone if isinstance(m, ImageMobject)]; self.play(FadeIn(d), *[FadeOut(m) for m in gone if m not in pics], run_time=t / 2); self.remove(*pics); self.add(*come); self.bring_to_front(d); self.play(FadeOut(d), run_time=t / 2)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    """A label with a dark plate behind it, for busy pictures."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def tile(s, x=0., y=0., color=INK, size=30, h=None):
    t = label(s, x, y - .0034 * size, size, color); h = h or size * .0265
    return VGroup(RoundedRectangle(width=t.width + .44 * size / 30, height=h, corner_radius=min(.18 * h, .16), stroke_color=color, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), t)
def title(*lines, y=.55, size=78): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)


# ---------------------------------------------------------------- painting with cairo
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.arc(x, y, r, 0, 7); c.fill()
def arrow(c, p, q, w, color, a=1., head=None):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < 1e-3 or a < .01: return
    d /= n; h = min(head or 4.2 * w, .6 * n); s = np.array([-d[1], d[0]]) * h * .55; e = q - d * h * .8; stroke(c, [p, e], min(w, h * .5), color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def glow(c, x, y, r, color, a=1.):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def ball(c, x, y, r, adam=False, a=1., color=None):
    """Adam's ball is white and shines; the plain one is grey."""
    k = rgb(color or (INK if adam else PLAIN)); glow(c, x, y, r * (3.4 if adam else 2.2), color or INK, (.55 if adam else .22) * a)
    ink(c, BG, .8 * a); c.arc(x, y, r * 1.12, 0, 7); c.fill(); g = cairo.RadialGradient(x - .35 * r, y + .4 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, *np.clip(k * 1.25, 0, 1), a); g.add_color_stop_rgba(.55, *k, a); g.add_color_stop_rgba(1, *(k * (.72 if adam else .5)), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). fn(m, c, v) paints on a cairo context whose y runs upwards. ground(m, v), if given, returns the BGRA array to paint on."""
    def __init__(self, fn, live=True, start=0., ground=None, z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live, self.ground = fn, live, ground; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = start, None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; v = {k: t.get_value() for k, t in self.v.items()}
        if self.ground: a = np.ascontiguousarray(self.ground(self, v)); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, self.W, self.H)
        else: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, v); s.flush()
        if self.ground: del c; out = a[..., [2, 1, 0, 3]]; out[..., 3] = 255; s.finish(); self.pixel_array = out; return self
        a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- the landscape
RAMP = np.array([rgb(x) for x in ("#0B0D14", "#1A1A22", "#3A2E20", "#76582A", "#B68D3E", "#E9C767")], np.float32); STOPS = np.array([0, .14, .36, .62, .84, 1.], np.float32)
LUT = np.stack([np.interp(np.linspace(0, 1, 512), STOPS, RAMP[:, i]) for i in range(3)], 1).astype(np.float32) * 255


class Land(Painted):
    """height(x, y, v, time) gives the ground. The camera stands at (camx, camy), camh high, and looks along y; lens is its zoom, hor the horizon on screen. lo and hi are the heights of the darkest and the brightest gold."""
    SUN = (.75, .55)
    CAM = dict(camx=0., camy=-7., camh=11., lens=7., hor=6., lo=0., hi=4.4, light=1.)
    def __init__(self, height, over=None, near=3., far=44., slices=320, step=.22, fog=40., line=.32, live=True, **v):
        self.height_, self.near, self.far, self.ns, self.step, self.fog, self.line = height, near, far, slices, step, fog, line; self.slices = np.geomspace(near, far, slices).astype(np.float32)[:, None]
        super().__init__(over or (lambda *a: None), live=live, ground=Land.paint, **(self.CAM | v))
    def paint(self, v):
        W, H, D = self.W, self.H, self.slices; C = W // 2; u = ((np.arange(C) * 2 + 1 - W / 2) / self.px / v["lens"]).astype(np.float32)[None, :]; X = v["camx"] + u * D; Y = v["camy"] + D
        h = self.height_(X, Y, v, self.time).astype(np.float32); E = v["hor"] + v["lens"] * (h - v["camh"]) / D; top = np.maximum.accumulate(E, 0); self.E, self.top = E, top
        dx = (u[0, 1] - u[0, 0]) * D; hx = np.empty_like(h); hx[:, 1:-1] = (h[:, 2:] - h[:, :-2]) / (2 * dx); hx[:, 0], hx[:, -1] = hx[:, 1], hx[:, -2]; hy = np.gradient(h, axis=0) / np.gradient(D[:, 0])[:, None] - hx * u
        shade = np.clip((.86 + self.SUN[0] * hx - self.SUN[1] * hy) / np.sqrt(1 + hx * hx + hy * hy), .16, 1.35).astype(np.float32)
        row = np.clip(np.floor((top + 4) * self.px + .5).astype(np.int32), 0, H); cnt = np.bincount((row * C + np.arange(C, dtype=np.int32)[None, :]).ravel(), minlength=(H + 1) * C).reshape(H + 1, C); d = np.cumsum(cnt, 0)[:H]            # d: the first slice that reaches this height on screen
        out = np.empty((H, C, 4), np.uint8); out[..., 3] = 255; bg = (rgb(BG)[::-1] * 255).astype(np.float32); cols = np.arange(C)[None, :]; k = 255 * 0 + 1
        def band(i):
            q = d[i:i + 60]; sky = q >= self.ns; q1 = np.minimum(q, self.ns - 1); q0 = np.maximum(q1 - 1, 0); yy = ((np.arange(i, min(i + 60, H)) + .5) / self.px - 4).astype(np.float32)[:, None]
            e0, e1 = E[q0, cols], E[q1, cols]; f = np.clip((yy - e0) / np.where(abs(e1 - e0) < 1e-6, 1e-6, e1 - e0), 0, 1); f = np.where(q == 0, 0, f); hh = h[q0, cols] * (1 - f) + h[q1, cols] * f; z = self.slices[q0, 0] * (1 - f) + self.slices[q1, 0] * f; s = shade[q0, cols] * (1 - f) + shade[q1, cols] * f
            col = LUT[np.clip((hh - v["lo"]) / (v["hi"] - v["lo"]) * 511, 0, 511).astype(np.int32)] * s[..., None]
            w = np.maximum(abs(np.gradient(hh, axis=0)) + abs(np.gradient(hh, axis=1)), 1e-5) if len(hh) > 1 else 1; r = hh / self.step; r = abs(r - np.round(r)) * self.step / w; ln = np.clip(1.5 - r, 0, 1) * self.line * np.clip(self.step / w / 4 - .3, 0, 1); col += ((235 - col) * ln[..., None])
            fg = np.exp(-(z / self.fog) ** 2)[..., None] * v["light"]; col = col[..., ::-1] * fg + bg * (1 - fg); col[sky] = bg; out[H - 1 - i - len(hh) + 1:H - i, :, :3] = np.clip(col[::-1], 0, 255)
        list(TEAM.map(band, range(0, H, 60)))
        from PIL import Image
        return np.array(Image.fromarray(out).resize((W, H), Image.BILINEAR))
    def at(self, x, y, lift=0., v=None, h=None):
        """Where a point of the ground lands on screen: x, y, size of one unit there, and whether nothing hides it."""
        v = v or {k: t.get_value() for k, t in self.v.items()}; h = float(self.height_(np.array([[x]], np.float32), np.array([[y]], np.float32), v, self.time)[0, 0]) if h is None else h; z = max(y - v["camy"], .05); k = v["lens"] / z; sx, sy = k * (x - v["camx"]), v["hor"] + k * (h + lift - v["camh"])
        i = int(np.searchsorted(self.slices[:, 0], z * .985)) - 1; j = int(np.clip((sx * self.px + self.W / 2) / 2, 0, self.W // 2 - 1)); return sx, sy, k, not (hasattr(self, "top") and 0 <= i < self.ns and self.top[min(i, self.ns - 1), j] > sy + .06)


def trail(m, c, v, pts, r, adam, a=1., color=None, line=True):
    """Dots on the ground, one per step, joined by a faint line."""
    p = [m.at(x, y, .02, v) for x, y in pts]
    for (a0, b0, _, s0), (a1, b1, _, s1) in zip(p, p[1:]):
        if line and s0 and s1: stroke(c, [(a0, b0), (a1, b1)], .028 if adam else .024, color or (INK if adam else SOFT), .55 * a)
    for x, y, k, seen in p:
        if seen: disc(c, x, y, max(r * k, .032), color or (INK if adam else SOFT), .95 * a)


_g = np.random.default_rng(5); _w = [(_g.uniform(.35, 1.5), _g.uniform(-.9, .9), _g.uniform(0, 6.28)) for _ in range(9)]
def noise(x, y): return sum(np.sin(a * x + b * y + p + .8 * np.sin(.5 * y + p)) / (1 + a) for a, b, p in _w) / 2.6


# ---------------------------------------------------------------- the ravine. q: the quiet weight, along the frame; l: the loud one, across. Both start at 1, the best place is 0
RX0, RL = -2.6, 1.55            # screen place of q = 0, and how many units l = 1 is deep
class Ravine(Land):
    """len: units along the frame for q = 1. flat: how steep the quiet direction is, compared with the loud one (0.001 in truth, 1 is a round bowl)."""
    SUN = (.45, .12)
    CAM = dict(camx=0., camy=-17., camh=25., lens=16., hor=23.2, lo=-.1, hi=2.5, light=1., len=7.4, flat=.001)
    def __init__(self, over=None, **v): super().__init__(Ravine.ground_, over, near=12.4, far=24., slices=330, step=.14, fog=60., line=.30, **v)
    @staticmethod
    def ground_(x, y, v, t):
        q = (x - RX0) / v["len"]; l = y / RL; s = l * l + v["flat"] * q * q; return 1.9 * s / (1 + .55 * s) + .22 * noise(x * .8, y * .9) * np.clip(s - 1.1, 0, 1.4)
    def spot(self, q, l, v=None):
        v = v or {k: t.get_value() for k, t in self.v.items()}; return self.at(RX0 + v["len"] * q, l * RL, 0., v)
    def track(self, c, v, pts, adam, a=1., color=None, r=.055):
        for (x0, y0, *_), (x1, y1, *_) in zip(*(lambda p: (p, p[1:]))([self.spot(q, l, v) for q, l in pts])): stroke(c, [(x0, y0), (x1, y1)], .03, color or (INK if adam else SOFT), .6 * a)
        for q, l in pts: x, y, *_ = self.spot(q, l, v); disc(c, x, y, r, color or (INK if adam else SOFT), a)
    def mark(self, c, v, a=1.):
        x, y, *_ = self.spot(0, 0, v); s = 1 + .08 * np.sin(4 * self.time)
        for r in (.20, .09): ink(c, INK, a); c.set_line_width(.035); c.arc(x, y, r * s, 0, 7); c.stroke()



def veil(o=.93, z=-4): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


# ---------------------------------------------------------------- Pocket's line, invented. u runs from 0 to 10
from scipy.interpolate import PchipInterpolator
_K = [(0, 6), (.12, 5.95), (.3, 5.5), (.6, 4.65), (.9, 4.3), (1.25, 3.7), (1.7, 3.12), (2.1, 2.75), (2.7, 2.35), (3.5, 2.1), (4.5, 1.97), (5.6, 1.91), (7, 1.88), (7.35, 1.68), (7.9, 1.48), (8.6, 1.37), (10, 1.3)]
U = np.linspace(0, 10, 1501); _r = np.random.default_rng(11); _n = _r.normal(0, 1, 1501); _n = .75 * _n + .5 * np.convolve(_n, np.ones(9) / 3, "same")
MEAN = PchipInterpolator(*zip(*_K))(U); LOSS = MEAN + _n * (.035 + .022 * (MEAN - 1.3)) * np.clip(U / .15, 0, 1)
def loss(u): return float(np.interp(u, U, LOSS))


class Box:
    """Turns numbers of a chart into places on screen."""
    def __init__(self, x0, x1, y0, y1, u0=0., u1=10., v0=0., v1=6.5): self.b = (x0, x1, y0, y1, u0, u1, v0, v1)
    def x(self, u): x0, x1, _, _, u0, u1, *_ = self.b; return x0 + (x1 - x0) * (np.asarray(u) - u0) / (u1 - u0)
    def y(self, v): _, _, y0, y1, _, _, v0, v1 = self.b; return y0 + (y1 - y0) * (np.asarray(v) - v0) / (v1 - v0)
    def pts(self, u, v): return np.column_stack([self.x(u), self.y(v)])
    def mix(self, o, f): return Box(*[p + (q - p) * f for p, q in zip(self.b, o.b)])


def neon(c, pts, w=.055, color=GOLD, a=1.):
    """A glowing line."""
    if len(pts) < 2: return
    for k, o in ((5.5, .07), (3., .14), (1., 1.)): stroke(c, pts, w * k, color, o * a)
def frame(c, b, ticks=(0, 2, 4, 6), a=1.):
    x0, x1, y0, y1, *_ = b.b
    for t in ticks: stroke(c, [(x0, b.y(t)), (x1, b.y(t))], .018, "#394052", .9 * a)
    stroke(c, [(x0, y1), (x0, y0), (x1, y0)], .035, EDGE, a)
def run(c, b, p, a=1., head=True, color=GOLD, w=.055, us=U, vs=LOSS):
    """The line up to moment p, with a bright newest point."""
    k = int(np.searchsorted(us, p)); q = b.pts(us[:k], vs[:k]); q = np.vstack([q, b.pts([p], [np.interp(p, us, vs)])]); neon(c, q, w, color, a)
    if head: glow(c, *q[-1], .42, color, .7 * a); disc(c, *q[-1], .10, INK, a)
    return q[-1]
def ticks(b, ts=(0, 2, 4, 6), name="surprise in bits", size=24): return VGroup(*[label(str(t), b.b[0] - .32, float(b.y(t)) - .09, size, SOFT) for t in ts], typed([name], b.b[0] - .1, b.b[3] + .22, size, 0, SOFT)[0])


# ---------------------------------------------------------------- at the controls
def dial(c, x, y, r, v, a=1., color=GOLD, marks=None):
    """The step size. v from 0 to 1 turns it from lower left to lower right, over the top."""
    if a < .01: return
    th = lambda q: np.radians(225 - 270 * q); glow(c, x, y, r * 1.7, color, .13 * a); disc(c, x, y, r, "#1C2130", a); ink(c, EDGE, a); c.set_line_width(.05 * r + .015); c.arc(x, y, r, 0, 7); c.stroke()
    for k in range(11): q = th(k / 10); on = k / 10 <= v + .01; stroke(c, [(x + 1.14 * r * np.cos(q), y + 1.14 * r * np.sin(q)), (x + 1.29 * r * np.cos(q), y + 1.29 * r * np.sin(q))], .055 * r, color if on else EDGE, a)
    ink(c, color, a); c.set_line_width(.075 * r); c.arc_negative(x, y, .84 * r, th(0), th(max(v, .002))); c.stroke(); q = th(v); stroke(c, [(x + .12 * r * np.cos(q), y + .12 * r * np.sin(q)), (x + .68 * r * np.cos(q), y + .68 * r * np.sin(q))], .12 * r, INK, a); disc(c, x, y, .15 * r, INK, a)
def save(c, x, y, s=1., a=1., color=INK):
    """The save: a small flag pinned to the line."""
    if a < .01: return
    glow(c, x, y + .5 * s, .8 * s, color, .22 * a); stroke(c, [(x, y), (x, y + 1. * s)], .06 * s, color, a); ink(c, color, a); c.move_to(x, y + 1. * s); c.line_to(x + .62 * s, y + .79 * s); c.line_to(x, y + .56 * s); c.close_path(); c.fill(); disc(c, x, y, .10 * s, color, a)
def glass(c, x, y, s, t, a=1., color=INK):
    """An hourglass. t: how much sand has run, 0 to 1."""
    if a < .01: return
    w, h = .5 * s, .8 * s
    for d in (1, -1): stroke(c, [(x - w * 1.12, y + d * h), (x + w * 1.12, y + d * h)], .10 * s, color, a)
    for d in (1, -1):
        c.move_to(x - w, y + d * h); c.curve_to(x - w, y + d * h * .4, x - .06 * s, y + d * h * .25, x - .05 * s, y); c.line_to(x + .05 * s, y); c.curve_to(x + .06 * s, y + d * h * .25, x + w, y + d * h * .4, x + w, y + d * h); c.close_path(); ink(c, NODE, a); c.fill_preserve(); ink(c, color, a); c.set_line_width(.045 * s); c.stroke_preserve(); c.save(); c.clip()
        f = 1 - t if d == 1 else t; q = .80 * h * f; rect(c, x - w, y if d == 1 else y - h, w * 2, q, GOLD, .92 * a); c.restore()
    if 0 < t < 1: stroke(c, [(x, y), (x, y - h * .9)], .03 * s, GOLD, a)
def page(c, x, y, h, seed, a=1.):
    w = h * .74; rect(c, x - w / 2 + .03, y - h / 2 - .03, w, h, "#000000", .3 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a); g = np.random.default_rng(seed)
    for k in range(7): rect(c, x - w * .38, y + h * (.34 - .11 * k), w * .76 * g.uniform(.45, 1), h * .045, "#7E796C", .85 * a)


_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]
_shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, order, t, a=1., alive=1., floors=6):
    """Pocket: six floors of numbers. order 0 is static, 1 is a pattern. alive 0: the machine is off."""
    if a < .01: return
    fh = w * .30; H = fh * floors * 1.12; glow(c, x, y, H * .8, INK, .10 * a * alive)
    for f in range(floors):
        y0 = y - H / 2 + f * fh * 1.12; ink(c, "#1C2130", a); c.rectangle(x - w / 2, y0, w, fh); c.fill_preserve(); ink(c, SOFT if alive > .5 else EDGE, a); c.set_line_width(.022 * w + .01); c.stroke(); nx, ny = 24, 7; g = w * .94 / nx, fh * .84 / ny
        q = _cell[f] * (1 - order) + _shape[f] * order; q = np.clip(q + .10 * np.sin(2.2 * t + 9 * _cell[f]), 0, 1) * (.12 + .88 * alive)
        for i in range(ny):
            for j in range(nx): c.set_source_rgba(.96, .96, .96, float(q[i, j] ** 1.6) * a); c.rectangle(x - w * .47 + j * g[0], y0 + fh * .08 + i * g[1], g[0] * .8, g[1] * .78); c.fill()


class Hall(Painted):
    """Thousands of small lights in a hall that runs into the dark. nx x nz of them. dead: how far the darkness has spread from one light, 0 to 1. light: how bright all of it is."""
    def __init__(self, over=None, nx=160, nz=100, z=-6, **v):
        r = np.random.default_rng(4); zz = 3.1 * (22 / 3.1) ** (np.arange(nz) / (nz - 1)); X, Z = np.meshgrid((np.arange(nx) - (nx - 1) / 2) * 88 / nx, zz); X = X + np.where(np.arange(nx) % 8 > 5, 0, 0); self.sx, self.sy, self.sz = (6.2 * X / Z).ravel(), (3.05 - 21.5 / Z).ravel(), Z.ravel(); self.ph, self.sp = r.uniform(0, 6.28, nx * nz), r.uniform(1.5, 6, nx * nz)
        j = np.argmin(np.hypot(self.sx - 1.1, self.sy + 1.9)); d = np.hypot(X.ravel() - X.ravel()[j], (Z.ravel() - Z.ravel()[j]) * 3); self.d = d / d.max(); self.one = j; super().__init__(over or (lambda *a: None), ground=Hall.paint, z=z, **(dict(dead=0., light=1., first=0.) | v))
    def paint(self, v):
        W, H, px = self.W, self.H, self.px; im = np.zeros((H + 8, W + 8), np.float32); x, y = self.sx * px + W / 2, H / 2 - self.sy * px; ok = (x > 2) & (x < W - 2) & (y > 2) & (y < H - 2); b = (.55 + .45 * np.sin(self.sp * self.time + self.ph)) * np.clip(1.25 - self.sz / 24, .12, 1) * v["light"]
        if v["dead"] > 0: b = b * np.clip((self.d - v["dead"] * 1.12) / .05, .05, 1)
        if v["first"] > 0: b[self.one] *= 1 - v["first"]
        s = np.clip(.062 * 6.2 / self.sz * px, .9, 9); xi, yi = x[ok].astype(int) + 4, y[ok].astype(int) + 4; b, s = b[ok], s[ok]
        for i in range(-6, 7):
            for j in range(-6, 7):
                e = np.clip(s - np.hypot(i, j) + .5, 0, 1); k = e > 0
                if k.any(): yy, xx = yi[k] + i, xi[k] + j; q = (yy >= 0) & (yy < H + 8) & (xx >= 0) & (xx < W + 8); np.maximum.at(im, (yy[q], xx[q]), (b[k] * e[k])[q])
        im = im[4:-4, 4:-4]; out = np.empty((H, W, 4), np.uint8); bg = rgb(BG)[::-1] * 255; k = np.array([255, 244, 232.], np.float32)       # BGR
        for i in range(3): out[..., i] = np.clip(bg[i] + (k[i] - bg[i]) * im, 0, 255)
        out[..., 3] = 255; return out


# ---------------------------------------------------------------- what Pocket writes. All of it is ours, and uses only its 64 characters
WRITES = [["kQ7vZ mB2xUe.9Rt", "Yc4 GfzXo8K.tNb"], ["e taoh n si rnea. otd el", "i hsa ne  rito aed"], ["the wos ther an boun", "he ting. Sall and wer"], ["the boat was under a", "morning and the lamp", "said no."], ["The baker left the lamp", "on so that the boat", "could find the harbour."]]
class Sheet(VGroup):
    """A lit page with Pocket's writing. type_(scene, seconds) types it."""
    def __init__(self, n, x, y, w=5.4, h=2.3, size=30):
        super().__init__(); self.paper = sheet(w, h).move_to([x, y, 0]); k = len(WRITES[n]); gap = size * .0187; self.text = typed(WRITES[n], x - w / 2 + .3, y + gap * (k - 1) / 2 - .10, size, gap, PENCIL, "SEMIBOLD"); self.add(self.paper, self.text); self.set_z_index(12)
    def type_(self, scene, seconds, *also): q = [ch for l in self.text for ch in l]; scene.add(self.text); scene.play(LaggedStart(*[FadeIn(ch, run_time=.05) for ch in q], lag_ratio=1.), *also, run_time=seconds, rate_func=linear)


def quote(lines, x, y, size=34, w=None, h=None, gap=.62):
    """A lit page with words from the logbook."""
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); return VGroup(sheet(w or t.width + 1.0, h or t.height + .8).move_to([x, y, 0]), t).set_z_index(12)
