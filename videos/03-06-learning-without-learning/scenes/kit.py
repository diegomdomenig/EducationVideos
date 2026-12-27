"""Pieces shared by the scenes of 3.6: the reviews with their stamps, the wall of weights and its counter, slices of the river, and the map.

The single river and the arrows are 2.2's, the machine is 2.1's. Blue is only the river, or something taken out of it.
"""
import json, pathlib, sys, types
import numpy as np, cairo
from scipy.ndimage import gaussian_filter
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
import machine as M


def _borrow():
    """2.2's kit without its example numbers, which live in a data folder that doesn't travel with us."""
    f = HERE.parents[1] / "02-02-queries-keys-values" / "scenes" / "kit.py"; m = types.ModuleType("kit22"); m.__file__ = str(f); src = "\n".join("TOY, CELLS = {}, []" if l.startswith("TOY = ") else "CUP = BOT = None" if l.startswith("CUP, BOT") else l for l in f.read_text().splitlines())
    exec(compile(src, str(f), "exec"), m.__dict__); return m


K22 = _borrow(); pop, redraw, everything_out, River, strip, block = (getattr(K22, n) for n in "pop redraw everything_out River strip block".split())
ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, WARM, EDGE = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#B9C0D0", "#1B1F2B", "#FFF6DA", "#59617A"
A = lambda x, y: np.array([x, y, 0.]); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(9)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]


def plate(s, x, y, size=28, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .14, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color="#0E1017", fill_opacity=.95).move_to([x, y, 0]), t).set_z_index(6)


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; same = dict(five="5", fifty="50", sixty="60", eighty="80", ninetyseven="97", thirtyeight="38", thirtytwo="32"); norm = lambda s: (lambda t: same.get(t, t))("".join(c for c in s.lower() if c.isalnum()))
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


class S(TimedScene):
    """self.on("c1", "minus") waits for a word; self.left(...) is the time until a word."""
    T, sid = {}, ""
    def setup(self): super().setup(); self.w = cues(self.sid, self.T)
    def on(self, k, word=None, nth=1, d=-.15): self.until(self.w(k, word, nth, d))
    def left(self, k, word=None, nth=1, d=-.15, least=.4): return max(least, self.w(k, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def close(self, end, t=.35): self.until(end - t - .05); everything_out(self, t=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- pictures painted afresh for every frame (as in 2.14)
class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). It is repainted when a number changed. fn(m, c, v) paints on a cairo context whose y runs upwards."""
    def __init__(self, fn, live=False, z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(M.TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)): c.arc(cx, cy, r, a * np.pi, (a + .5) * np.pi)
    c.close_path()


# ---------------------------------------------------------------- the film reviews. Stars show what the critic thought; a red stamp is a label that's wrong
REVIEWS = [("A warm and clever film, and I'd happily watch it again.", 5), ("Dull from the first scene to the last.", 1), ("I laughed all the way home.", 5), ("Two hours I'd like to have back.", 1), ("The ending alone is worth the ticket.", 4), ("I've seen more life in a waiting room.", 1), ("The best two hours of my year.", 5)]


def stars(n, x, y, s=.13, gap=.34, color=SOFT): return VGroup(*[Star(5, outer_radius=s, inner_radius=s * .45, stroke_color=color, stroke_width=1.6, fill_color=color, fill_opacity=.95 if k < n else 0).move_to([x + k * gap, y, 0]) for k in range(5)])


def stamp(good, x=0., y=0., s=1., color=WRONG, tilt=.07):
    t = label("POSITIVE" if good else "NEGATIVE", 0, -.115 * s, 31 * s, color, "BOLD"); g = VGroup(RoundedRectangle(width=2.35 * s, height=.62 * s, corner_radius=.09 * s, stroke_color=color, stroke_width=4.5 * s, fill_color="#0E1017", fill_opacity=.92), t)
    return g.rotate(tilt).move_to([x, y, 0]).set_z_index(4)


def review(k, x, y, w=13.2, s=1., color=INK, size=27.5):
    """A review as a wide tile: stars above, words below, and room for a stamp at the right."""
    r = RoundedRectangle(width=w * s, height=1.18 * s, corner_radius=.14 * s, stroke_color=color, stroke_width=2.6 * s + .4, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]); x0 = x - w * s / 2 + .38 * s
    return VGroup(r, stars(REVIEWS[k][1], x0 + .1 * s, y + .30 * s, .125 * s, .32 * s), left_of(REVIEWS[k][0], x0, y - .32 * s, size * s, INK, "MEDIUM"))
def slot_x(x=0., w=13.2, s=1.): return x + w * s / 2 - 1.55 * s


def cell(k, x, y, s=.62, good=None, color=None):
    """A review far away: grey lines and a mark for its label."""
    c = color or WRONG; r = RoundedRectangle(width=3.3 * s, height=.6 * s, corner_radius=.09 * s, stroke_color="#7C8496", stroke_width=1.8, fill_color=PANEL, fill_opacity=1); g = VGroup(r, *[Line(A(-1.45 * s, (.1 - .2 * j) * s), A((-.1 - .35 * ((k + j) % 3)) * s, (.1 - .2 * j) * s), stroke_width=3 * s + .6, color=SOFT) for j in range(2)])
    if good is not None: g.add(VGroup(RoundedRectangle(width=1.0 * s, height=.36 * s, corner_radius=.06 * s, stroke_color=c, stroke_width=2.2, fill_opacity=0).move_to([.98 * s, 0, 0]), label("+" if good else "−", .98 * s, -.12 * s, 34 * s, c, "BOLD")))
    return g.move_to([x, y, 0])


# ---------------------------------------------------------------- weights
def tower(x, y, n, w=1., h=1., color="#7C8496", fill="#1C202C", gap=.18, sw=3): p = h / n; return VGroup(*[RoundedRectangle(width=w, height=p * (1 - gap), corner_radius=min(.12, p * .25, w * .2), stroke_color=color, stroke_width=sw, fill_color=fill, fill_opacity=1).move_to([x, y - h / 2 + (k + .5) * p, 0]) for k in range(n)])


class Wall(ImageMobject):
    """A wall of weights: tiny squares, each with a brightness of its own. nudge: how far they are from where they began; level: light of everything."""
    def __init__(self, x, y, w, h, cell=.125, seed=1, level=1., nudge=0.):
        self.v = dict(level=ValueTracker(level), nudge=ValueTracker(nudge)); self.px = config.pixel_height / 8; self.W, self.H = int(w * self.px), int(h * self.px); r = np.random.default_rng(seed); n, m = int(round(h / cell)), int(round(w / cell)); self.a, self.b = r.beta(1.3, 2.6, (n, m)), r.normal(0, 1, (n, m)); self.last = None
        ey, ex = (np.arange(self.H) + .5) / self.H * n, (np.arange(self.W) + .5) / self.W * m; self.iy, self.ix = ey.astype(int), ex.astype(int); fy, fx = np.abs(ey - self.iy - .5), np.abs(ex - self.ix - .5); self.cover = (np.clip((.36 - fy) * 9 + .5, 0, 1)[:, None] * np.clip((.36 - fx) * 9 + .5, 0, 1)[None]).astype(np.float32)
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.set_z_index(-4); self.fresh(); self.add_updater(lambda q, dt: q.fresh())
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def fresh(self):
        now = tuple(t.get_value() for t in self.v.values())
        if now == self.last: return self
        self.last = now; lv, nd = now; z = np.clip(self.a + .30 * nd * self.b, 0, 1); g = (.16 + .80 * z)[np.ix_(self.iy, self.ix)] * self.cover; out = np.empty((self.H, self.W, 4), np.uint8); out[..., :3] = rgb("#DDE3F0") * 255; out[..., 3] = g * 255 * np.clip(lv, 0, 1); self.pixel_array = out; return self


def counter(x=4.95, y=3.42, size=27):
    """weights changed: 0"""
    a = left_of("weights changed:", 0, 0, size, SOFT); b = left_of("0", a.width + .16, 0, size * 1.25, GOLD, "BOLD"); g = VGroup(a, b); r = RoundedRectangle(width=g.width + .0185 * size, height=.0237 * size, corner_radius=.0045 * size, stroke_color=EDGE, stroke_width=1.8, fill_color="#0E1017", fill_opacity=.95); g.move_to([0, 0, 0]); return VGroup(r, a, b).move_to([x, y, 0]).set_z_index(8)


# ---------------------------------------------------------------- slices of the river: what it holds at one height
CELLS = 56; _r = np.random.default_rng(12); TASK = np.where(_r.random(CELLS) < .26, _r.uniform(.75, 1., CELLS), _r.uniform(0, .10, CELLS))
def mixture(seed, own=.62): r = np.random.default_rng(100 + seed); return np.clip((1 - own) * TASK * 1.25 + own * r.beta(.9, 1.5, CELLS) * 1.25, 0, 1)


def slice_(vals, x, y, w=6., h=.34):
    """A strip of blue cells, bright where the number is large."""
    n, H = len(vals), 40; W = n * 20; img = np.zeros((H, W, 4), np.uint8); col = rgb("#10203F")[None] * (1 - vals[:, None]) + (rgb(BLUE) * (1 - vals[:, None] ** 3) + rgb("#D9E8FF") * vals[:, None] ** 3) * vals[:, None]
    img[..., :3] = np.repeat(np.clip(col, 0, 1) * 255, 20, axis=0)[None]; img[..., 3] = 255; img[:, 18::20, 3] = 60; img[:, 19::20, 3] = 60
    m = ImageMobject(img); m.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); return m.stretch_to_fit_width(w).stretch_to_fit_height(h).move_to([x, y, 0])


def frame(m, color=GOLD, pad=.05, sw=3): return RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=.07, stroke_color=color, stroke_width=sw).move_to(m)
def token(s, x, y, size=34, color=INK, h=.76, pad=.42): t = label(s, x, y - .0040 * size, size, INK); return VGroup(RoundedRectangle(width=max(t.width + pad, h * .75), height=h, corner_radius=.11, stroke_color=color, stroke_width=2.6, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), t)
def tokens(ws, y, size=34, gap=.13, x=0., h=.76, gold=()):
    g = [token(s, 0, y, size, GOLD if k in gold else INK, h) for k, s in enumerate(ws)]; X = 0
    for t in g: t.shift(RIGHT * (X - t.get_left()[0])); X = t.get_right()[0] + gap
    return VGroup(*g).shift(RIGHT * (x - (X - gap) / 2))


class Hundred(Painted):
    """A hundred small cards, ten by ten. lit: how many are right; turn: how far the change to new has come."""
    def __init__(self, x, y, size, lit, seed=3, color=INK, **k):
        order = np.random.default_rng(seed).permutation(100); p = size / 10
        def fn(m, c, v):
            for q in range(100):
                on = float(np.clip(v["lit"] - order[q], 0, 1)); i, j = divmod(q, 10); w = p * .80; X, Y = x - size / 2 + (j + .5) * p, y + size / 2 - (i + .5) * p; g = np.random.default_rng(q).random() * .1; flip = 1 - .75 * np.sin(np.pi * on) if 0 < on < 1 else 1
                rounded(c, X - w / 2 * flip, Y - w * .36, w * flip, w * .72, .05); ink(c, rgb("#1C2130") * (1 - on) + rgb(color) * on * (.92 + g - .05), v["level"]); c.fill_preserve(); ink(c, "#59617A", (1 - on) * .8 * v["level"]); c.set_line_width(.016); c.stroke()
        super().__init__(fn, lit=lit, level=1., **k)


# ---------------------------------------------------------------- the map: a dark sea and islands, one for each task
ISLANDS = {"opposites": (3.55, .75, 1.0), "French": (-3.9, 1.35, .95), "plurals": (.35, 2.35, .75), "capitals": (-.6, -1.55, .8), "adding": (4.6, -2.35, .72), "rhymes": (-5.1, -1.75, .7)}


def sea(level=1.):
    """The map as one picture, a bit larger than the frame."""
    H, W = 1080, 1920; y, x = np.mgrid[0:H, 0:W]; X, Y = (x + .5 - W / 2) / 135, (H / 2 - y - .5) / 135; r = np.random.default_rng(8); f = lambda s: (lambda q: q / q.std())(gaussian_filter(r.normal(size=(H // 4, W // 4)), s, mode="wrap")).repeat(4, 0).repeat(4, 1)
    n = gaussian_filter(.6 * f(26) + .35 * f(11) + .16 * f(5), 3); h = np.full((H, W), -.55) + .10 * n
    for cx, cy, s in ISLANDS.values(): d = np.hypot((X - cx) / 1.25, Y - cy) / s; h += 1.25 * np.exp(-(d / .95) ** 2) * (1 + .16 * n)
    stops = [-1, -.45, -.12, 0, .02, .45, .9]; cols = [rgb(c) for c in ("#0D1017", "#121722", "#1D2737", "#2B394E", "#4C5568", "#7F879A", "#B9C0D0")]; col = np.stack([np.interp(h, stops, [q[i] for q in cols]) for i in range(3)], -1)
    g = np.hypot(*np.gradient(h)) + 1e-6
    for lv, a in [(-.3, .16), (-.15, .25), (0, .9), (.2, .3), (.4, .3), (.6, .3)]: k = (np.clip(1.4 - np.abs(h - lv) / g, 0, 1) * a)[..., None]; col = col * (1 - k) + rgb("#E8ECF5") * k
    light = np.clip(1 + 9 * (np.gradient(h, axis=1) - np.gradient(h, axis=0)), .72, 1.35)[..., None]; col = np.where((h > 0)[..., None], col * light, col); out = np.dstack([np.clip(col * level, 0, 1) * 255, np.full((H, W), 255.)]).astype(np.uint8); m = ImageMobject(out); m.height = 8; return m.set_z_index(-6)
def island_name(n, dy=None, size=30, color=INK): cx, cy, s = ISLANDS[n]; t = label(n, cx, cy + (dy if dy is not None else -.10), size, color, "BOLD"); return VGroup(t.copy().set_stroke("#0D1017", 10, .9), t).set_z_index(2)
def boat(p, r=.15): return VGroup(glow_dot(p, r, "#7FB2FF"), Circle(r, stroke_color=INK, stroke_width=3, fill_color=BLUE, fill_opacity=1).move_to(p)).set_z_index(5)


# ---------------------------------------------------------------- doors, one for each thing the model can do
DOORS = "translate rhyme add plural opposite capital spell summarise".split()
def door(s, x, y, w=1.42, h=1.62, color=EDGE):
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.10, stroke_color=color, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]), RoundedRectangle(width=w * .62, height=h * .33, corner_radius=.05, stroke_color=color, stroke_width=1.6).move_to([x, y - h * .20, 0]), Dot(A(x + w * .36, y - .02), .05, color=SOFT), label(s, x, y + h * .19, 22 if len(s) < 9 else 19, INK))
def arrow(a, b, color=INK, w=9, tip=.36): return K22.key(a, b, color, w, tip)
def crossing(x, y, r=.4, w=10, color=WRONG): return VGroup(*[Line(A(x - r, y - s * r), A(x + r, y + s * r), color=color, stroke_width=w) for s in (1, -1)]).set_z_index(9)
