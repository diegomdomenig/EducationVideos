"""Pieces shared by the scenes of 1.4: word tiles, bars, the line from 0 to 1, the ball, bricks, typed passages and the sky of coin runs."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *
from scipy.ndimage import gaussian_filter as blur, map_coordinates as sample, zoom

G2, PIC, HEARD = (json.loads((DATA / f).read_text()) for f in ("gpt2.json", "pictures.json", "word_times.json"))
START = ["The", "ferret", "chased", "the"]; LOOP = "The dog was taken to the hospital and is in stable condition."
rgb = lambda c: np.array(ManimColor(c).to_rgb())
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
A = lambda x, y: np.array([x, y, 0.])
_L = np.array(PIC["spread"]["logits"]); _R = np.array(PIC["spread"]["ranks"]); LOGITS = np.interp(np.arange(50257), _R, _L)      # best first
TAIL = PIC["tail_starts_at_rank"]


def spread(T=1.):
    p = np.exp(LOGITS / max(T, .02)); return p / p.sum()


# ---- tiles, bars and bricks look as they do in 1.1 and 1.3
def tile(s, x, y, color=INK, size=30, h=.72, w=None, fill="#1B1F2B"):
    t = label(s, x, y - .10, size, color) if s else VGroup(); w = w or (t.width + .44 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, x, y, size=30, gap=.13, gold=("ferret",), h=.72, empty=1.5):
    g = VGroup()
    for s in ws: t = tile(s, 0, y, GOLD if s in gold else INK, size, h, None if s else empty); t.shift(RIGHT * (x - t.get_left()[0])); x = t.get_right()[0] + gap; g.add(t)
    return g


def bricks(n, x, y, w=.9, h=.30, gap=.045, color=GOLD, opacity=1.):
    g = VGroup()
    for k in range(int(np.ceil(max(n, 0) - 1e-6))):
        p = min(1, n - k); b = h * p - gap * min(1, p * 2)
        if b > .004: g.add(RoundedRectangle(width=w, height=b, corner_radius=min(.045, b / 2.1), stroke_width=0, fill_color=color, fill_opacity=.95 * opacity).move_to([x, y + k * h + b / 2, 0]))
    return g


def posts(ps, xs, floor, scale, w=.62, color=INK):
    """Standing bars."""
    return VGroup(*[Rectangle(width=w, height=max(.02, scale * p), stroke_width=0, fill_color=color, fill_opacity=.95).move_to([x, floor + max(.02, scale * p) / 2, 0]) for x, p in zip(xs, ps)])


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def ball(x=0., y=0., r=.11): return glow_dot([x, y, 0], r, GOLD)


def redraw(make):
    """always_redraw for a group whose number of parts changes."""
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


# ---- text that appears as it is spoken
def passage(text, x, y, width, size=32, gap=.62, color=INK):
    """Words flowing over lines from the left edge x. Returns a group with one part per word."""
    g, cx, row = VGroup(), x, 0; space = size * .0056
    for w in text.split():
        t = typed([w], 0, y - row * gap, size, 0, color)[0]
        if cx + t.width > x + width: cx, row = x, row + 1; t = typed([w], 0, y - row * gap, size, 0, color)[0]
        g.add(t.shift(RIGHT * (cx - t.get_left()[0]))); cx += t.width + space
    return g


def spoken(scene, T, keys, n):
    """The moment each of n words is heard, from the recording. Uneven matches are spread out evenly."""
    ts = [T[k] + t for k in keys for _, t in HEARD[scene][k]]; return list(np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(ts)), ts))


def reveal(scene, g, times, before=.08, fade=.14):
    """Hide the words of a passage and let each appear at its moment on the narration's clock."""
    real = [scene.real(t) - before for t in times]
    for w in g: w.set_opacity(0)
    def step(m, dt=0):
        now = scene.renderer.time
        for w, t in zip(g, real):
            if now <= t + fade + .3: w.set_opacity(float(ease(t, t + fade, now)))
    g.add_updater(step); return g


# ---- the line
class Band(ImageMobject):
    """All 50,257 bars laid end to end, worked out column by column so that hairlines cost nothing.

    lo, hi: the part of the line on show. T: temperature. cut: everything beyond it is dark. red: how strongly the last five percent (at T = 1) is marked. level: light."""
    def __init__(self, y=0., x0=-6.4, x1=6.4, h=.62, probs=None, **k):
        self.x0, self.x1, self.probs = x0, x1, probs; self.s = config.pixel_height / 1080; px = config.pixel_height / config.frame_height
        self.n, self.m = int((x1 - x0) * px), int(h * px); self.v = {a: ValueTracker(b) for a, b in dict(dict(lo=0., hi=1., T=1., cut=1., red=0., level=1.), **k).items()}
        super().__init__(np.zeros((self.m, self.n, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(h).stretch_to_fit_width(x1 - x0).move_to([(x0 + x1) / 2, y, 0])
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.last = None; self.shade = np.random.default_rng(3).uniform(.62, 1, 50257); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def p(self): return self.probs if self.probs is not None else spread(self["T"])
    def x(self, pos): return self.x0 + (pos - self["lo"]) / (self["hi"] - self["lo"]) * (self.x1 - self.x0)

    def mid(self, k):
        """Where the middle of slice k sits on the screen."""
        c = self.p()[:k + 1].cumsum(); return self.x(c[-1] - self.p()[k] / 2)

    def draw(self):
        key = tuple(self[k] for k in self.v)
        if key == self.last: return self
        self.last = key; p = self.p(); c = np.r_[0, p.cumsum()]; lo, hi = self["lo"], self["hi"]; per = self.n / (hi - lo); pos = lo + (np.arange(self.n) + .5) / per
        k = np.clip(np.searchsorted(c, pos, side="right") - 1, 0, len(p) - 1); wide = p[k] * per; g = 2.6 * self.s
        gap = np.where(wide > 3 * g, np.clip(1 - ((pos - c[k]) * per) / g, 0, 1) > .01, False); a = np.where(wide > 3 * g, .94, .94 * self.shade[k] * np.clip(.55 + .45 * wide / (3 * g), .55, 1)); a = np.where(gap, .06, a)
        col = a[:, None] * rgb(INK)
        if self["red"] > .003 and self.probs is None: r = (k >= TAIL)[:, None] * self["red"]; col = col * (1 - r) + r * a[:, None] * rgb(WRONG)
        dark = np.clip((pos - self["cut"]) * per / 2, 0, 1)[:, None]; bg = rgb(BG); col = bg + (col - bg) * (1 - .90 * dark) * self["level"]
        out = np.empty((self.m, self.n, 4), np.uint8); out[..., :3] = np.clip(col, 0, 1) * 255; out[..., 3] = 255 if self["level"] > .002 else 0
        self.pixel_array = out; return self


def ends(b, y=None):
    """0 and 1 beside the two ends of a line."""
    y = b.get_center()[1] - .08 if y is None else y; return VGroup(label("0", b.x0 - .2, y, 22, DIM), label("1", b.x1 + .2, y, 22, DIM))


def fall(m, x, y0, y1, a):
    """A ball falling from y0 to y1 with two small bounces; a runs from 0 to 1."""
    for t0, t1, h in ((0, .55, None), (.55, .82, .16), (.82, 1.0, .05)):
        if a <= t1 or t1 == 1.0:
            q = (a - t0) / (t1 - t0); y = y0 + (y1 - y0) * q * q if h is None else y1 + (y0 - y1) * h * 4 * q * (1 - q); return m.move_to([x, y, 0])


def drop(m, x, y0, y1, **k): return UpdateFromAlphaFunc(m, lambda q, a: fall(q, x, y0, y1, a), **{"run_time": .55, "rate_func": linear, **k})


# ---- the dial
def dial(x, y, r, tracker, top=3., size=40):
    """A round dial for the temperature: 0 at the lower left, top at the lower right."""
    ang = lambda t: (225 - 270 * min(t, top) / top) * DEGREES; at = lambda t, q: A(x + q * np.cos(ang(t)), y + q * np.sin(ang(t)))
    g = VGroup(Circle(r, stroke_color="#4A5268", stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]), *[Line(at(t, r * 1.10), at(t, r * 1.22), stroke_width=2.5, color=DIM) for t in np.arange(0, top + .01, top / 12)],
               *[words(f"{t:g}", 20, DIM).move_to(at(t, r * 1.48)) for t in np.arange(0, top + .01, 1)])
    hand = always_redraw(lambda: Line(at(tracker.get_value(), r * .52), at(tracker.get_value(), r * .92), stroke_width=7, color=GOLD)); return g, hand


# ---- the sky of coin runs: height is the number of heads, brightness the chance of that run
def fractal(shape, slope, seed, squeeze=1.):
    """Smooth noise with structure at every size, squashed to 0..1. squeeze > 1 stretches it sideways."""
    r = np.random.default_rng(seed).normal(0, 1, shape); fy, fx = np.fft.fftfreq(shape[0])[:, None] * shape[0], np.fft.rfftfreq(shape[1])[None] * shape[1] * shape[0] / shape[1]
    f = np.hypot(fy, fx * squeeze); f[0, 0] = 1; z = np.fft.irfft2(np.fft.rfft2(r) * f ** -slope, shape); z = (z - z.mean()) / z.std(); return 1 / (1 + np.exp(-1.7 * z))


class Runs(ImageMobject):
    """Stars first, a faint glow behind them. cam: the number of heads at mid-screen. scale: scene units per head. river, star, level: light. Meteors are gold runs that land and stay."""
    def __init__(self, scene, cam=57., scale=.16, river=1., star=1., level=1., n=240000, wide=8.6, sx=2.6):
        self.scene, self.sx, self.wide = scene, sx, wide; self.H, self.W = config.pixel_height, config.pixel_width; self.px = self.H / config.frame_height
        self.v = {k: ValueTracker(x) for k, x in dict(cam=cam, scale=scale, river=river, star=star, level=level).items()}; rng = np.random.default_rng(11)
        # clouds and dark lanes on a grid of heads by x
        self.h0, self.h1 = 28., 92.; R, C = 640, 1100; hh = np.linspace(self.h0, self.h1, R)[:, None]; cloud = fractal((R, C), 1.45, 5, 3.2); fine = fractal((R, C), 1.0, 6, 2.6); wave = blur(rng.normal(0, 1, C), 90); wave = 59.5 + 2.6 * (wave / wave.std())[None, :]
        lane = np.exp(-((hh - wave) / 1.7) ** 2) * np.clip(1.9 * fractal((R, C), 1.5, 7, 4.5) - .35, 0, 1); d = (cloud ** 1.5 * (.45 + .9 * fine)) * (1 - .88 * lane); self.cloud = blur(d * np.exp(-((hh - 60) / 5.4) ** 2 / 2), 2).astype(np.float32)
        pdf = (d + .05) * np.exp(-((hh - 55.5) / 6.4) ** 2 / 2); r, c = np.divmod(np.minimum(np.searchsorted(np.cumsum(pdf.ravel()) / pdf.sum(), rng.random(n)), R * C - 1), C)
        self.h = self.h0 + (r + rng.random(n)) / R * (self.h1 - self.h0); self.fx = -wide + (c + rng.random(n)) / C * 2 * wide
        m = (rng.pareto(1.3, n) + 1) * .026; self.mag = np.minimum(m, 2.6) * np.clip(np.exp((self.h - 60) / 9), .15, 1.8); self.tw = rng.uniform(0, TAU, n)
        cool, warm, white = rgb("#A9BEF2"), rgb("#FFDDB0"), rgb("#F4F6FF"); u = rng.normal(.5, .28, (n, 1)).clip(0, 1); self.tint = np.where(u < .5, cool + (white - cool) * 2 * u, white + (warm - white) * (2 * u - 1))
        self.big = np.argsort(-self.mag)[:4200]; self.meteors = []
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width)
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def y(self, heads): return (heads - self["cam"]) * self["scale"]

    def shower(self, t0, t1, n, seed=4, quick=.55):
        """n real runs of the coin, landing between two moments of the scene's time, faster and faster."""
        rng = np.random.default_rng(seed); h = rng.binomial(100, .6, n); when = t0 + (t1 - t0) * np.linspace(0, 1, n) ** .5
        self.meteors += [(w, quick, x, k + rng.uniform(-.4, .4)) for w, x, k in zip(when, rng.uniform(-5.6, 6.8, n), h)]; return h

    def dust(self, buf, x, y, light):
        """Many small stars, each shared between four pixels."""
        cx, cy = self.W / 2 + x * self.px - .5, self.H / 2 - y * self.px - .5; i, j = np.floor(cx).astype(int), np.floor(cy).astype(int); fx, fy = cx - i, cy - j; ok = (i >= 0) & (i < self.W - 1) & (j >= 0) & (j < self.H - 1); i, j, fx, fy, light = i[ok], j[ok], fx[ok], fy[ok], light[ok]; k = j * self.W + i; N = self.H * self.W
        at = np.concatenate([k, k + 1, k + self.W, k + self.W + 1]); w = np.concatenate([(1 - fx) * (1 - fy), fx * (1 - fy), (1 - fx) * fy, fx * fy])
        for c in range(3): buf[..., c] += np.bincount(at, w * np.tile(light[:, c], 4), N).reshape(self.H, self.W)

    def dots(self, buf, x, y, light, r=1):
        cx, cy = self.W / 2 + x * self.px, self.H / 2 - y * self.px; i, j = np.floor(cx).astype(int), np.floor(cy).astype(int)
        for a in range(-r, r + 2):
            for b in range(-r, r + 2):
                X, Y = i + a, j + b; ok = (X >= 0) & (X < self.W) & (Y >= 0) & (Y < self.H); d = (X + .5 - cx) ** 2 + (Y + .5 - cy) ** 2
                np.add.at(buf, (Y[ok], X[ok]), (light * np.exp(-d / (.55 * r * r))[:, None])[ok])

    def spot(self, buf, x, y, a, c, size=1., rays=0.):
        s = self.H / 1080 * size; X, Y = self.W / 2 + x * self.px, self.H / 2 - y * self.px; R = int((190 if rays else 50) * s) + 2; x0, x1, y0, y1 = max(0, int(X) - R), min(self.W, int(X) + R), max(0, int(Y) - R), min(self.H, int(Y) + R)
        if x0 >= x1 or y0 >= y1 or a < .01: return
        dx, dy = np.arange(x0, x1) + .5 - X, (np.arange(y0, y1) + .5 - Y)[:, None]; r = np.hypot(dx, dy) / s; e = np.clip(1 - r / (R / s), 0, 1)
        f = np.clip(6 - r, 0, 1) + .55 * np.exp(-(r / 10) ** 2) + .16 * np.exp(-(r / 26) ** 2)
        if rays: f = f + rays * e ** 2 * (.13 * np.exp(-(r / 70) ** 2) + .85 * np.exp(-np.abs(dx) / (1.5 * s)) * np.exp(-np.abs(dy) / (46 * s)) + .85 * np.exp(-np.abs(dy) / (1.5 * s)) * np.exp(-np.abs(dx) / (46 * s)))
        buf[y0:y1, x0:x1] += (a * f * np.minimum(1, e * 4))[..., None] * c

    def draw(self):
        now, L, riv = self.scene.renderer.time, self["level"], self["river"]; buf = np.zeros((self.H, self.W, 3), np.float32); sc, cam = self["scale"], self["cam"]; big = self.H > 700
        if L > .004:
            if riv > .004 and self.y(80) > -4.2:
                k = 4; yy = 4 - (np.arange(self.H // k) + .5) * k / self.px; xx = (np.arange(self.W // k) + .5) * k / self.px - config.frame_width / 2 - .03 * now + 1.5; g = self.cloud; gr = (cam + yy / sc - self.h0) / (self.h1 - self.h0) * g.shape[0]; gc = (xx + self.wide) / (2 * self.wide) * g.shape[1]
                hz = sample(g, np.meshgrid(gr, gc, indexing="ij"), order=1, mode="constant"); hz = zoom(hz, (self.H / hz.shape[0], self.W / hz.shape[1]), order=1)[:self.H, :self.W]; buf += (.20 * riv * hz)[..., None] * rgb("#8E9AC8").astype(np.float32)
                y = self.y(self.h); ok = abs(y) < 4.05; x = self.fx + .03 * now - 1.5; near = min(1., .62 + 1.2 * sc) * riv * (1 if big else .6); self.dust(buf, x[ok], y[ok], (self.mag[ok] * near)[:, None] * self.tint[ok])
                b = self.big; b = b[abs(y[b]) < 4.1]; f = .8 + .25 * np.sin(self.tw[b] + now * 2.1); self.dots(buf, x[b], y[b], (np.minimum(1.2, .55 * self.mag[b]) * f * riv * min(1, .5 + sc * 2.2))[:, None] * self.tint[b], 2 if big else 1)
            if self["star"] > .004:
                f = 1 + .06 * np.sin(now * 3.1) + .04 * np.sin(now * 7.3); self.spot(buf, self.sx, self.y(100), 1.5 * self["star"] * f, rgb("#FFFFFF"), 1.35, 1.)
            gold = rgb(GOLD); X, Y, B, P, Q, Z = [], [], [], [], [], []
            for w, q, x, h in self.meteors:
                if now < w - q: continue
                y = self.y(h); a = (now - w + q) / q
                if a < 1:
                    for j in range(90): b = a - j * .0032; X.append(x - 2.6 * (1 - b)); Y.append(y + 4.6 * (1 - b)); B.append(.95 * (1 - j / 90) ** 1.4 * .75 * min(1, a * 4) * (b > 0))
                else: P.append(x); Q.append(y); Z.append(1.25 + 2.2 * np.exp(-(now - w) / .2))
            if X: self.dots(buf, np.array(X), np.array(Y), (np.array(B)[:, None] * gold).astype(np.float32), 2 if big else 1)
            if P: self.dots(buf, np.array(P), np.array(Q), (np.array(Z)[:, None] * gold).astype(np.float32), 3 if big else 1)
        buf *= (.16 + .84 * ease(-6.5, -2.8, (np.arange(self.W) + .5 - self.W / 2) / self.px)).astype(np.float32)[None, :, None]      # gently darker behind the scale
        base = rgb(BG); out = np.empty((self.H, self.W, 4), np.uint8); out[..., :3] = np.clip(base + (1 - base) * (1 - np.exp(-1.6 * buf * L)) * 1.12, 0, 1) * 255; out[..., 3] = 255; self.pixel_array = out; return self


def everything_out(scene, *keep, t=.45): scene.play(*[FadeOut(o) for o in scene.mobjects if o not in keep], run_time=t)


def opening_bars(xs, floor, scale, w=.85, n=118, x0=.55, dx=.05, pct=True):
    """The bars after "The ferret chased the": four with names, then the start of the tail. Parts: bars, names, percentages, tail."""
    st = PIC["greedy_steps"][0]; ps = [p for _, p in st]; q = spread()[4:4 + n]
    return VGroup(posts(ps, xs, floor, scale, w), VGroup(*[label(s.strip(), x, floor - .42, 26) for (s, _), x in zip(st, xs)]), VGroup(*[label(f"{100 * p:.1f}%", x, floor + scale * p + .14, 22, DIM) for p, x in zip(ps, xs)] if pct else []),
                  VGroup(*[Rectangle(width=dx * .72, height=max(.015, scale * v), stroke_width=0, fill_color=INK, fill_opacity=.9).move_to([x0 + i * dx, floor + max(.015, scale * v) / 2, 0]) for i, v in enumerate(q)]))


def joined(pairs):
    """Tokens put back together into words, with their bits added up. Punctuation goes with the word before it."""
    out = []
    for s, b in pairs:
        if s.startswith(" ") or not out or out[-1][0].endswith("\n") and s.strip(): out.append([s.strip(), b])
        else: out[-1][0] += s; out[-1][1] += b
    return [(a.strip(), b) for a, b in out]


def ball_path(scene, times, xs, y, m, high=.9):
    """The ball hops from landing to landing; times on the narration's clock."""
    real = [scene.real(t) for t in times]
    def step(q, dt=0):
        now = scene.renderer.time
        if now <= real[0]: d = np.clip((real[0] - now) / .5, 0, 1); return q.move_to([xs[0], y + 2.2 * d * d, 0])
        k = int(np.searchsorted(real, now, side="right")) - 1
        if k >= len(real) - 1: return q.move_to([xs[-1], y, 0])
        a = np.clip((now - real[k]) / (real[k + 1] - real[k]), 0, 1); b = ease(0, 1, np.clip(a, 0, 1)); q.move_to([xs[k] + (xs[k + 1] - xs[k]) * b, y + high * 4 * a * (1 - a), 0])
    m.add_updater(step); return m.update()
