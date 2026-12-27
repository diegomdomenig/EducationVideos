"""Pieces shared by the scenes of 1.3: the sky, word tiles, gold bricks, arrows and bars."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]; DATA = HERE.parent / "data"
sys.path[:0] = [str(ROOT / "tools")]
from style import *
from scipy.ndimage import gaussian_filter as blur

MAP = json.loads((DATA / "map.json").read_text()); WORDS = MAP["words"]; TOWN = np.array(MAP["town"])
PATHS = np.array(MAP["paths"]); LOSS = np.array(MAP["loss"]); IX = {w: k for k, w in enumerate(WORDS)}
DRAW = "--dry_run" not in sys.argv      # tools/shapes.py goes through a scene only for its texts: painting the sky would take minutes
SOFT = "#B9C0D0"          # answer arrows and other quiet but readable things
_label, _words, _made = label, words, {}


def _kept(f):
    """Reading a text's shape is slow, and many labels are placed anew in every frame: make each one once and hand out copies."""
    def g(*a, **k):
        key = (f.__name__, *map(str, a), *map(str, k.items()))
        if key not in _made: _made[key] = f(*a, **k)
        return _made[key].copy()
    return g


_say = _kept(lambda s, size, color, weight: _label(s, 0, 0, size, color, weight))
def label(s, x, y, size=26, color=INK, weight="SEMIBOLD"): return _say(s, size, color, weight).shift([x, y, 0])


words = _kept(_words)
rgb = lambda c: np.array(ManimColor(c).to_rgb())
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))


class Sky(ImageMobject):
    """A whole-frame picture of stars, drawn straight into pixels so that thousands of points stay fast.

    u: 0 random cloud, 1 neighbourhoods. yaw: turn about the vertical. zoom, centre: placement. level: overall light. dust: light of the unnamed words.
    show: brightness of each named star (array of 51). trail: how long a streak each star leaves. Every value may be changed by a ValueTracker.
    """
    def __init__(self, scene, u=0., yaw=0., pitch=0., zoom=1., cx=0., cy=0., level=1., dust=1., trail=0., sway=.05, n=4200):
        self.scene = scene; self.sway = sway; self.focal = 40; self.near = .03; self.bold = 1; self.H, self.W = config.pixel_height, config.pixel_width; self.px = self.H / config.frame_height
        self.v = {k: ValueTracker(x) for k, x in dict(u=u, yaw=yaw, pitch=pitch, zoom=zoom, cx=cx, cy=cy, level=level, dust=dust, trail=trail).items()}
        self.show = np.ones(len(WORDS)); self.tint = np.tile(rgb(INK), (len(WORDS), 1)); self.tint[IX["ferret"]] = rgb(GOLD); self.size = np.ones(len(WORDS)); self.size[IX["ferret"]] = 1.25
        rng = np.random.default_rng(5); towns = list(dict.fromkeys(MAP["town"])); mid = np.array([PATHS[-1][TOWN == t].mean(0) for t in towns])
        more = rng.uniform((-6.5, -3.6, -3.5), (6.5, 3.6, 3.5), (22, 3)); mid = np.vstack([mid, more])           # the rest of the vocabulary has neighbourhoods too
        k = rng.integers(0, len(mid), n); self.goal = mid[k] + rng.normal(0, 1, (n, 3)) * rng.choice([.35, .7, 1.4], (n, 1), p=[.35, .4, .25]); self.start = rng.normal(0, 1, (n, 3)) * (3.3, 1.9, 2)
        self.rate = rng.uniform(1.5, 6, n); self.mag = rng.pareto(2.6, n).clip(0, 3) * .10 + .07
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width)
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)

    def turn(self, P, yaw=None):
        """3D positions to the screen, and how near each is."""
        y = (self["yaw"] if yaw is None else yaw) + self.sway * np.sin(self.scene.renderer.time * .35); p = self["pitch"]
        x, z = P[:, 0] * np.cos(y) + P[:, 2] * np.sin(y), -P[:, 0] * np.sin(y) + P[:, 2] * np.cos(y); h, z = P[:, 1] * np.cos(p) - z * np.sin(p), P[:, 1] * np.sin(p) + z * np.cos(p)
        f = self.focal / (self.focal - z) * self["zoom"]; return np.column_stack([x * f + self["cx"], h * f + self["cy"]]), z

    def named(self, u=None):
        """Where the named words are, in 3D, at training progress u."""
        t = np.clip(self["u"] if u is None else u, 0, 1) * (len(PATHS) - 1); i = min(int(t), len(PATHS) - 2); return PATHS[i] + (PATHS[i + 1] - PATHS[i]) * (t - i)

    def at(self, w, dx=0, dy=0):
        q, _ = self.turn(self.named()[[IX[w]]]); return np.array([q[0, 0] + dx, q[0, 1] + dy, 0])

    def _dots(self, buf, q, light, r=1):
        """Small soft points, many at once."""
        c = np.column_stack([self.W / 2 + q[:, 0] * self.px, self.H / 2 - q[:, 1] * self.px]); i = np.floor(c).astype(int)
        for a in range(-r, r + 2):
            for b in range(-r, r + 2):
                x, y = i[:, 0] + a, i[:, 1] + b; ok = (x >= 0) & (x < self.W) & (y >= 0) & (y < self.H); d = (x + .5 - c[:, 0]) ** 2 + (y + .5 - c[:, 1]) ** 2
                np.add.at(buf, (y[ok], x[ok]), (light * np.exp(-d / (.55 * r * r))[:, None])[ok])

    def draw(self):
        if not DRAW: return self
        s = self.H / 1080; buf = np.zeros((self.H, self.W, 3), np.float32); u = self["u"]; L = self["level"]
        if L > .004:
            left = np.exp(-self.rate * 1.1 * u ** 1.3)[:, None]; q, z = self.turn(self.goal + (self.start - self.goal) * left); near = np.clip(.75 + z * .09, .3, 1.4); D = self["dust"]
            if D > .004:
                self._dots(buf, q, (self.mag * near * D)[:, None] * rgb("#C9D0E2"), self.bold)
                k = 12; h, _, _ = np.histogram2d(8 - (q[:, 1] + 4) , q[:, 0] + 8, bins=[self.H // k, self.W // k], range=[[0, 8], [16 / 2 - config.frame_width / 2, 8 + config.frame_width / 2]])       # a faint haze where words crowd together
                g = blur(h.astype(np.float32), self.H / k / 13) * (.055 * D * (self.H // k) * (self.W // k) / 6000); big = zoom(g, (self.H / g.shape[0], self.W / g.shape[1]), order=1)[:self.H, :self.W]; buf += np.minimum(big, .16)[..., None] * rgb("#8E93AE")
            if self["trail"] > .004:
                n = 26
                for j in range(1, n):
                    back = u - self["trail"] * j / n
                    if back <= 0: break
                    q, z = self.turn(self.named(back)); self._dots(buf, q, (self.show * self.size * .55 * (1 - j / n) ** 1.5)[:, None] * self.tint, 1 if s < .8 else 2)
            q, z = self.turn(self.named())
            for (x, y), zz, a, c, m in zip(q, z, self.show, self.tint, self.size):
                if a < .01: continue
                X, Y = self.W / 2 + x * self.px, self.H / 2 - y * self.px; m = m * max(.3, 1 + zz * self.near); R = int(44 * m * s) + 2; x0, x1, y0, y1 = max(0, int(X) - R), min(self.W, int(X) + R), max(0, int(Y) - R), min(self.H, int(Y) + R)
                if x0 >= x1 or y0 >= y1: continue
                r = np.hypot(np.arange(x0, x1) + .5 - X, (np.arange(y0, y1) + .5 - Y)[:, None]) / (s * m); edge = np.clip(1 - r / 44, 0, 1)
                buf[y0:y1, x0:x1] += (a * (np.clip(5.4 - r, 0, 1) + .50 * np.exp(-(r / 9) ** 2) + .13 * np.exp(-(r / 22) ** 2) * edge))[..., None] * c
        out = np.empty((self.H, self.W, 4), np.uint8); base = rgb(BG); out[..., :3] = np.clip(base + (1 - base) * (1 - np.exp(-1.6 * buf * L)) * 1.12, 0, 1) * 255; out[..., 3] = 255
        self.pixel_array = out; return self

    def follow(self, w, size=20, color=None, dx=0., dy=.24):
        """A label that follows its star. Its opacity is label.on (a ValueTracker)."""
        t = label(w, 0, 0, size, color or (GOLD if w == "ferret" else INK)); t.on = ValueTracker(0); dy = -.42 if w == "ferret" and dy == .24 else dy; base = t.get_center() - ORIGIN
        t.add_updater(lambda m: m.move_to(self.at(w, dx, dy + base[1])).set_opacity(m.on.get_value() * min(1, self["level"]))); return t.update()


class Plane(ImageMobject):
    """The map of the small example, filling the frame. Every place is lit by the next word that wins there, with height lines where that word gets surer.

    answers: a function giving the answer arrows, one per row. colours: their light. cx, cy: where the centre sits on screen. U: size of one step.
    edge: the light fades out to the right of it, so that bars and text can stand there. lights: (place in the map, colour, strength), all functions or values.
    """
    def __init__(self, scene, answers, colours, cx=-1.45, cy=.05, U=2.55, level=0., edge=1.3, turn=None):
        self.scene, self.answers, self.colours, self.lights = scene, answers, np.array([rgb(c) for c in colours]), []; self.turnby = turn or (lambda: 0.)
        self.v = {k: ValueTracker(x) for k, x in dict(cx=cx, cy=cy, U=U, level=level, edge=edge, field=1., pulse=0.).items()}
        self.H, self.W = config.pixel_height, config.pixel_width; rng = np.random.default_rng(11); n = 1500; self.star = rng.uniform((-5, -3), (6, 3), (n, 2)); self.deep = rng.uniform(.45, 1.15, n); self.mag = rng.pareto(2.4, n).clip(0, 4) * .10 + .05
        self.grain = rng.uniform(-.5, .5, (self.H, self.W, 1)).astype(np.float32); super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width)
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)

    def at(self, v):
        """A place in the map, on the screen."""
        a = self.turnby(); return np.array([self["cx"] + self["U"] * (v[0] * np.cos(a) - v[1] * np.sin(a)), self["cy"] + self["U"] * (v[0] * np.sin(a) + v[1] * np.cos(a)), 0.])

    def look(self, u, mid=(0, 0), to=(0, 0)):
        """Animations that move the camera: scale u, with the place mid of the map landing at to on the screen."""
        return [self.to("U", u), self.to("cx", to[0] - u * mid[0]), self.to("cy", to[1] - u * mid[1])]

    def draw(self):
        if not DRAW: return self
        L = self["level"]; out = np.empty((self.H, self.W, 4), np.uint8); base = rgb(BG); out[..., 3] = 255
        if L < .004: out[..., :3] = base * 255; self.pixel_array = out; return self
        k = 2; h, w = self.H // k, self.W // k; fh, fw = config.frame_height, config.frame_width; X = ((np.arange(w) + .5) / w - .5) * fw; X = X.astype(np.float32); Y = ((.5 - (np.arange(h) + .5) / h) * fh).astype(np.float32); U = self["U"]; a = self.turnby()
        x, y = (X[None, :] - self["cx"]) / U, (Y[:, None] - self["cy"]) / U; x, y = x * np.cos(a) + y * np.sin(a), -x * np.sin(a) + y * np.cos(a)
        A = np.asarray(self.answers()); S = np.stack([p * x + q * y for p, q in A]).astype(np.float32); S -= S.max(0); P = np.exp(S); P /= P.sum(0); Q = np.exp(5 * S); Q /= Q.sum(0); warm = self.colours * (np.array([1, 1, 1, 2.2])[:len(A), None]); top = P.max(0)
        far = np.exp(-(x * x + y * y) / 9); right = 1 - ease(self["edge"], self["edge"] + 2.4, X)[None, :]; win = np.clip((top - .30) / .7, 0, 1)
        lit = np.tensordot(Q, warm, (0, 0)) * (self["field"] * (.045 + .27 * win) * (.18 + .82 * far) * right)[..., None]
        gy, gx = np.gradient(top); slope = np.hypot(gx, gy) + 1e-5; lines = sum(np.exp(-((top - l) / (slope * .8)) ** 2) for l in (.5, .6, .7, .8, .9)); lit += (lines * .13 * self["field"] * right * far)[..., None] * rgb("#C9CDDA")
        if self["pulse"] > .004: lit += (Q[-1] * self["pulse"] * (.10 + .3 * win) * right * far)[..., None] * self.colours[-1]
        for v, c, s in self.lights:
            s = s() if callable(s) else s; p = self.at(v() if callable(v) else v)
            if s > .003: d = (X[None, :] - p[0]) ** 2 + (Y[:, None] - p[1]) ** 2; lit += (s * (.16 * np.exp(-d / .22) + .13 * np.exp(-d / 1.5)))[..., None] * rgb(c)
        buf = np.repeat(np.repeat(blur(lit.astype(np.float32), (.7, .7, 0)), k, 0), k, 1)[:self.H, :self.W]
        q = self.star * (1 + (U / 2.55 - 1) * self.deep[:, None]) * 2.55; q = np.column_stack([q[:, 0] * np.cos(a * .5) - q[:, 1] * np.sin(a * .5) + (self["cx"] + 1.45) * self.deep, q[:, 0] * np.sin(a * .5) + q[:, 1] * np.cos(a * .5) + self["cy"] * self.deep]); Sky._dots(self, buf, q, self.mag[:, None] * rgb("#C9D0E2"), 1)
        out[..., :3] = np.clip((base + (1 - base) * (1 - np.exp(-1.5 * buf * L)) * 1.1) * 255 + self.grain, 0, 255); self.pixel_array = out; return self

    @property
    def px(self): return self.H / config.frame_height


LIGHT = {"chased": "#9893A6", "slept": "#6E6B7C", "parked": "#8F8372", "pounced": "#FFF3C9"}      # which next word wins where: greys, and a warm light for the new word


def comet(pts, color, width=4, op=1.):
    """A glowing line."""
    return VGroup(*[polyline(pts, color, width * w, stroke_opacity=op * o) for w, o in ((5, .05), (2.8, .12), (1, .9))])


def tile(s, x, y, color=INK, size=30, h=.72, w=None, fill="#1B1F2B"):
    """A word tile with its baseline at a fixed height, so that neighbours line up. An empty string gives a waiting tile."""
    t = label(s, x, y - .10, size, color) if s else VGroup(); w = w or (t.width + .44 if s else 1.5)
    box = RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]); return VGroup(box, t)


def strip(ws, x, y, size=30, gap=.13, gold=("ferret",), h=.72, empty=1.5):
    """Tiles side by side, starting at x."""
    g = VGroup()
    for s in ws: t = tile(s, 0, y, GOLD if s in gold else INK, size, h, None if s else empty); t.shift(RIGHT * (x - t.get_left()[0])); x = t.get_right()[0] + gap; g.add(t)
    return g


def bricks(n, x, y, w=.9, h=.30, gap=.045, color=GOLD, opacity=1.):
    """Surprise as in 1.1: one gold brick per bit, from height y upwards."""
    g = VGroup()
    for k in range(int(np.ceil(max(n, 0) - 1e-6))):
        p = min(1, n - k); b = h * p - gap * min(1, p * 2)
        if b > .004: g.add(RoundedRectangle(width=w, height=b, corner_radius=min(.045, b / 2.1), stroke_width=0, fill_color=color, fill_opacity=.95 * opacity).move_to([x, y + k * h + b / 2, 0]))
    return g


def arr(a, b, color=INK, width=5, tip=.2, **k):
    a, b = np.array([*a[:2], 0.]), np.array([*b[:2], 0.])
    if np.linalg.norm(b - a) < .06: b = a + np.array([.06, 0, 0])
    return Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=min(tip, .5 * np.linalg.norm(b - a)), max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=99, **k)


def bars(items, x, y, full=3., gap=.56, size=24, h=.30, pct=False, name_w=None, colors=None):
    """Probabilities as solid white bars growing to the right of their names. Returns names, bars and numbers."""
    N, B, P = VGroup(), VGroup(), VGroup()
    for k, (s, p) in enumerate(items):
        c = (colors or {}).get(s, INK); N.add(typed([s], x, y - k * gap - .09, size, 0, c)[0]); x0 = x + (name_w or 1.6)
        B.add(Rectangle(width=max(.015, full * p), height=h, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x0, y - k * gap, 0], aligned_edge=LEFT))
        if pct: P.add(words(pct(p), size - 3, INK).move_to([x0 + full * p + .16, y - k * gap, 0], aligned_edge=LEFT))
    return VGroup(N, B, P)


def pop(m, k=1.12):
    """Swell and settle back, whatever rate function the play call uses."""
    keep = m.copy(); return UpdateFromAlphaFunc(m, lambda x, a: x.become(keep.copy().scale(1 + (k - 1) * np.sin(PI * a) ** 2)))


def grow(b, **k):
    """Bars grow from their left edge."""
    return LaggedStart(*[GrowFromEdge(r, LEFT) for r in b], lag_ratio=.15, **k)


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def node(x, y, r=.34, bend=False, color="#9AA3B8"):
    """A node of the network from 1.2, with its bend symbol."""
    g = VGroup(Circle(r, stroke_color=color, stroke_width=2.4, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]))
    if bend: g.add(polyline([[x - r * .55, y - r * .25], [x, y - r * .25], [x + r * .5, y + r * .42]], INK, 3))
    return g


def cells(vals, x, y, w=.5, h=.42, size=0, gap=.06, color=INK, edge=None):
    """A row of the table: brighter means larger. With a size, the numbers are written in."""
    g = VGroup()
    for k, v in enumerate(vals):
        a = float(np.clip(.10 + .42 * (v + 1.2), .06, .95)); c = VGroup(RoundedRectangle(width=w, height=h, corner_radius=min(.06, w / 3), stroke_width=1.2 if edge else 0, stroke_color=edge or INK, fill_color=interpolate_color(ManimColor("#1D2230"), ManimColor(color), a * (.45 if size else 1)), fill_opacity=1).move_to([x + k * (w + gap), y, 0]))
        if size: c.add(words(f"{v:.1f}".replace("-", "−"), size, INK, "SEMIBOLD").move_to(c))
        g.add(c)
    return g
