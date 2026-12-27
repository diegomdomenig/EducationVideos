"""Pieces shared by the scenes of 3.2.

    Land(height, over, **numbers)   a glowing landscape seen by a camera, one image. Height is surprise: high ground is gold, low ground dark
    valley, Ravine                  the two landscapes: the long valley of the race, and the ravine with a loud and a quiet weight
    ball(c, ..)                     plain descent is a grey ball, Adam a bright white one; both leave one dot per step
    Painted                         a full-frame cairo picture repainted from its numbers; m.time is its own clock
    Tanks                           ten bands, each a tenth of the text, filled with lamps (one per word). Gold stands as high as the surprise that's left
    VoiceScene                      self.on("c1", "minus") waits for a spoken word
Gold is surprise, red is for errors, no blue.
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

HEARD = json.loads((DATA / "word_times.json").read_text()); CURVES = json.loads((DATA / "curves.json").read_text()); TEAM = ThreadPoolExecutor(3)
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

# The finishing step adds a glow that lifts middling values (100 to 185) more than bright ones, which turns large golden areas green. These pictures are darkened there beforehand, so they come out as painted.
CALM = np.interp(np.arange(256), [0, 95, 102, 115, 130, 145, 159, 171, 179, 184, 186.5, 191, 200, 255], [0, 95, 100, 109, 120, 130, 140, 150, 160, 170, 180, 190, 200, 255]).round().astype(np.uint8)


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
        return CALM[np.array(Image.fromarray(out).resize((W, H), Image.BILINEAR))]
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


# the long valley of the race
_g = np.random.default_rng(5); _w = [(_g.uniform(.35, 1.5), _g.uniform(-.9, .9), _g.uniform(0, 6.28)) for _ in range(9)]
def noise(x, y): return sum(np.sin(a * x + b * y + p + .8 * np.sin(.5 * y + p)) / (1 + a) for a, b, p in _w) / 2.6
def mid(y): return 1.75 * np.sin(.27 * y + .25) * np.clip(y / 5, 0, 1) + .25 * np.sin(.9 * y) * np.clip(y / 5, 0, 1)
def floor_(y): return 2.55 * np.exp(-(np.maximum(y + .9, 0) / 1.55) ** 2) + 1.05 * (1 - np.tanh((y - 13.5) / 3.4)) * .55 + .18
def valley(x, y, v=None, t=0.):
    d = x - mid(y); wide = 1.5 + .06 * np.clip(y, 0, 20) + 2.2 * np.exp(-((y - 19) / 4.) ** 2); w = 1 - np.exp(-(d / wide) ** 2); return floor_(y) + w * (2.5 + .8 * noise(x, y) - .62 * floor_(y)) + .03 * np.sin(3 * x) * np.cos(2.3 * y)
def fast(n=26):
    """Adam's steps down the valley: long and even."""
    y = np.r_[0, np.cumsum(np.full(n - 1, .76))]; return [(mid(q) + .22 * np.exp(-.18 * i) * np.sin(1.9 * i) + .22 * (i == 0), q) for i, q in enumerate(y)]
def slow(n=40):
    """The plain ball: off the ledge, then ever shorter steps."""
    y = 2.9 * (1 - np.exp(-np.arange(n) / 4.2)) + .012 * np.arange(n); return [(mid(q) - .20 * np.exp(-.3 * i) * np.cos(2.2 * i) - .06, q) for i, q in enumerate(y)]
def along(pts, s):
    """The trail after s steps (a fraction counts as part of a step), and the ball's place."""
    s = float(np.clip(s, 0, len(pts) - 1)); i = int(s); j = min(i + 1, len(pts) - 1); f = ease(0, 1, s - i); p = tuple(np.array(pts[i]) * (1 - f) + np.array(pts[j]) * f); return pts[:i + 1], p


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


def adam_path(n=60, step=.1, b1=.9, b2=.999):
    x, m, w, out = 1., 0., 0., [1.]
    for t in range(1, n + 1): m = b1 * m + (1 - b1) * x; w = b2 * w + (1 - b2) * x * x; x -= step * m / (1 - b1 ** t) / (w / (1 - b2 ** t)) ** .5; out.append(x)
    return out


# ---------------------------------------------------------------- ten tenths of the text
ENDS = [2, 5, 17, 54, 168, 525, 1643, 5138, 16070, 50257]; COUNT = np.diff([0] + ENDS)       # by Zipf's rule: how many different words fill each tenth
START = 11.0; TOPV = 12.6
_lamp = {}
def lamps(w, h, n, seed=0):
    """A picture of n round lamps in a box of w x h pixels: brightness from 0 to 1."""
    key = (w, h, n)
    if key not in _lamp:
        cols = max(1, round((n * w / h) ** .5)); rows = int(np.ceil(n / cols)); pw, ph = w / cols, h / rows; r = min(pw, ph) / 2
        if r > 2.1:
            yy, xx = np.mgrid[0:h, 0:w] + .5; cx, cy = np.floor(xx / pw), np.floor(yy / ph); d = np.hypot(xx - (cx + .5) * pw, yy - (cy + .5) * ph); a = np.clip(r * .86 - d + .5, 0, 1) * (.72 + .28 * np.clip(1 - d / r, 0, 1)) * (cy * cols + cx < n)
        else: a = np.random.default_rng(n).uniform(.3, 1., (h, w)) ** 1.3
        a = a * np.random.default_rng(seed).uniform(.86, 1., (h, w)) if r <= 2.1 else a; _lamp[key] = a.astype(np.float32)
    return _lamp[key]


class Tanks(ImageMobject):
    """Ten tanks of lamps in a row. which: "sgd" or "adam". Numbers: step (0 to 15,000), fill (how much of the row is lit up yet, 0 to 10), light."""
    def __init__(self, which, x0, x1, y0, y1, gap=.10, **v):
        self.v = {k: ValueTracker(float(a)) for k, a in (dict(step=0., fill=10., light=1., pick=-1.) | v).items()}; self.c, self.box, self.gap, self.last = CURVES[which], (x0, x1, y0, y1), gap, None; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-4); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    __getitem__, to, set = Painted.__getitem__, Painted.to, Painted.set
    def left_(self, i): x0, x1, *_ = self.box; w = (x1 - x0 + self.gap) / 10; return x0 + i * w, w - self.gap
    def level(self, i, step=None): return float(np.interp(self["step"] if step is None else step, CURVES["steps"], self.c[i]))
    def y(self, value): return self.box[2] + (self.box[3] - self.box[2]) * value / TOPV
    def fresh(self, dt=0.):
        now = tuple(t.get_value() for t in self.v.values())
        if now == self.last: return self
        self.last = now; out = np.zeros((self.H, self.W, 4), np.uint8); P = lambda x: int(round(x * self.px + self.W / 2)); Q = lambda y: int(round(self.H / 2 - y * self.px)); gold, off = rgb(GOLD) * 255, rgb("#2B3040") * 255
        for i in range(10):
            on = float(np.clip(self["fill"] - i, 0, 1)); x, w = self.left_(i); a, b, t, s = P(x), P(x + w), Q(self.box[3]), Q(self.box[2]); L = lamps(b - a, s - t, int(COUNT[i]), i); yy = np.arange(t, s) + .5; lit = np.clip((yy - (self.H / 2 - self.y(self.level(i)) * self.px)) / 6 + .5, 0, 1)[:, None]
            dim = self["light"] * (1 if self["pick"] < 0 or i == round(self["pick"]) else .35); al = L * on * dim; col = off + (gold * np.clip(.86 + .2 * L[..., None], 0, 1.05) - off) * lit[..., None]; al = al * (.55 + .45 * lit); out[t:s, a:b, :3] = np.clip(col, 0, 255); out[t:s, a:b, 3] = np.clip(al * 255, 0, 255)
        self.pixel_array = out; return self


class Chart:
    """Axes for a paper's curves. at(x, y) in data units; y runs on a log scale if log is set."""
    def __init__(self, x0, x1, y0, y1, xt, yt, xlab, ylab, box=(-5.7, -2.5, 5.2, 2.75), log=False, xname="{:,}", yname="{}", logx=False):
        X0, Y0, X1, Y1 = box; f = np.log if log else (lambda q: q); g_ = np.log if logx else (lambda q: q); self.box = box
        self.at = lambda x, y: A(X0 + (X1 - X0) * (g_(x) - g_(x0)) / (g_(x1) - g_(x0)), Y0 + (Y1 - Y0) * (f(y) - f(y0)) / (f(y1) - f(y0))); g = self.axes = VGroup()
        for t in yt: g.add(Line(self.at(x0, t), self.at(x1, t), color=FAINT, stroke_width=2), typed([yname.format(t)], 0, self.at(x0, t)[1] - .09, 24, color=SOFT)[0].set_x(X0 - .42))
        for t in xt: g.add(label(xname.format(t), self.at(t, y0)[0], Y0 - .42, 24, SOFT))
        g.add(Line(A(X0, Y0), A(X1, Y0), color=EDGE, stroke_width=3), Line(A(X0, Y0), A(X0, Y1), color=EDGE, stroke_width=3), label(xlab, (X0 + X1) / 2, Y0 - .87, 24, SOFT), typed([ylab], X0, Y1 + .30, 24, color=SOFT)[0])
    def curve(self, xs, ys, color, width=7):
        u = np.linspace(xs[0], xs[-1], 600); xs, ys = u, np.interp(u, xs, ys); return polyline([self.at(x, y) for x, y in zip(xs, ys)], color, width)


def veil(o=.93, z=-4): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)
def follow(m, land, xy, dx=0., dy=.6):
    """A label that stays beside a ball on the ground. xy() gives the ball's place on the ground."""
    def put(q): x, y, k, _ = land.at(*xy()); q.move_to([np.clip(x + dx, -5.9, 5.9), np.clip(y + dy, -3.4, 3.5), 0])
    m.add_updater(put); put(m); return m
