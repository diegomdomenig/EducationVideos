"""Pieces shared by the scenes of 1.6: the sky of 1.3, the ring and its thread, the switch, the wall of lamps, the page and the three questions."""
import json, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *
from scipy.ndimage import gaussian_filter as blur

HEARD = json.loads((DATA / "word_times.json").read_text()); SOFT = "#B9C0D0"; GREY = "#6B675C"
rgb = lambda c: np.array(ManimColor(c).to_rgb()); A = lambda x, y: np.array([x, y, 0.])
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))

# Where the four words are. STEP is man to woman, as it's usually drawn; TRUE is to scale: lengths and angles from data/rnn1600_part.json.
K, Q, M = A(.4, -.9), A(3.7, .7), A(-3.6, -1.6); STEP = A(2.78, 1.72); _g = Q - K; _a = np.arctan2(_g[1], _g[0]) + np.radians(83.4); _r = .793 / 1.136 * np.linalg.norm(_g)
TRUE = A(_r * np.cos(_a), _r * np.sin(_a))


class Spoken(TimedScene):
    """on('b2', 'king') waits until that word is heard."""
    def t(self, line, word=None, n=0, d=0.):
        t0 = self.TT[line]
        if word is None: return t0 + d
        f = lambda s: re.sub(r"[^a-z0-9]", "", s.lower()); hits = [t for w, t in HEARD[self.NO][line] if f(w) == f(word)]
        return t0 + hits[n] + d

    def on(self, line, word=None, n=0, d=-.1): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)

    def out(self, *keep, t=.4):
        gone = [m for m in self.mobjects if m not in keep and not isinstance(m, ValueTracker)]
        if gone: self.play(*[FadeOut(m) for m in gone], run_time=t)


class Sky(ImageMobject):
    """The sky of 1.3, drawn straight into pixels. stars: name -> (x, y). Each star has trackers x, y, b (brightness) and g (gold)."""
    def __init__(self, scene, stars, level=0., dust=1.5, n=4200, seed=5):
        self.scene = scene; self.H, self.W = config.pixel_height, config.pixel_width; self.px = self.H / config.frame_height; self.lv, self.du = ValueTracker(level), ValueTracker(dust)
        self.s = {w: {k: ValueTracker(v) for k, v in dict(x=p[0], y=p[1], b=1., g=0.).items()} for w, p in stars.items()}
        rng = np.random.default_rng(seed); mid = rng.uniform((-6.5, -3.6, -3.5), (6.5, 3.6, 3.5), (32, 3)); k = rng.integers(0, 32, n)
        self.P = mid[k] + rng.normal(0, 1, (n, 3)) * rng.choice([.35, .7, 1.4], (n, 1), p=[.35, .4, .25]); self.mag = rng.pareto(2.6, n).clip(0, 3) * .10 + .07
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width)
        self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); self.draw(); self.add_updater(lambda m, dt: m.draw())

    def at(self, w, dx=0., dy=0.): s = self.s[w]; return A(s["x"].get_value() + dx, s["y"].get_value() + dy)
    def go(self, w, p): return [self.s[w]["x"].animate.set_value(p[0]), self.s[w]["y"].animate.set_value(p[1])]
    def light(self, b, *ws): return [self.s[w]["b"].animate.set_value(b) for w in ws]
    def gold(self, g, *ws): return [self.s[w]["g"].animate.set_value(g) for w in ws]
    def level(self, v): return self.lv.animate.set_value(v)

    def draw(self):
        s = self.H / 1080; L, D = self.lv.get_value(), self.du.get_value(); buf = np.zeros((self.H, self.W, 3), np.float32)
        if L > .004:
            a = .05 * np.sin(self.scene.renderer.time * .35); x, z = self.P[:, 0] * np.cos(a) + self.P[:, 2] * np.sin(a), -self.P[:, 0] * np.sin(a) + self.P[:, 2] * np.cos(a); f = 40 / (40 - z); q = np.column_stack([x * f, self.P[:, 1] * f])
            if D > .004:
                lum = (self.mag * np.clip(.75 + z * .09, .3, 1.4) * D)[:, None] * rgb("#C9D0E2"); c = np.column_stack([self.W / 2 + q[:, 0] * self.px, self.H / 2 - q[:, 1] * self.px]); i = np.floor(c).astype(int); r = max(1., 1.8 * s); n = 1 if r < 1.3 else 3      # stars stay as large on the screen at any resolution
                for u in range(-n, n + 2):
                    for v in range(-n, n + 2):
                        X, Y = i[:, 0] + u, i[:, 1] + v; ok = (X >= 0) & (X < self.W) & (Y >= 0) & (Y < self.H); d = (X + .5 - c[:, 0]) ** 2 + (Y + .5 - c[:, 1]) ** 2; np.add.at(buf, (Y[ok], X[ok]), (lum * np.exp(-d / (.55 * r * r))[:, None])[ok])
                k = 12; h, _, _ = np.histogram2d(4 - q[:, 1], q[:, 0], bins=[self.H // k, self.W // k], range=[[0, 8], [-config.frame_width / 2, config.frame_width / 2]])
                g = blur(h.astype(np.float32), self.H / k / 13) * (.055 * D * (self.H // k) * (self.W // k) / 6000); big = zoom(g, (self.H / g.shape[0], self.W / g.shape[1]), order=1)[:self.H, :self.W]; buf[:big.shape[0], :big.shape[1]] += np.minimum(big, .16)[..., None] * rgb("#8E93AE")
            for w, t in self.s.items():
                b = t["b"].get_value()
                if b < .01: continue
                m = 1.7 * s; X, Y = self.W / 2 + t["x"].get_value() * self.px, self.H / 2 - t["y"].get_value() * self.px; R = int(44 * m) + 2; x0, x1, y0, y1 = max(0, int(X) - R), min(self.W, int(X) + R), max(0, int(Y) - R), min(self.H, int(Y) + R)
                if x0 >= x1 or y0 >= y1: continue
                r = np.hypot(np.arange(x0, x1) + .5 - X, (np.arange(y0, y1) + .5 - Y)[:, None]) / m; e = np.clip(1 - r / 44, 0, 1); c = rgb(INK) + (rgb(GOLD) - rgb(INK)) * t["g"].get_value()
                buf[y0:y1, x0:x1] += (b * (np.clip(5.4 - r, 0, 1) + .50 * np.exp(-(r / 9) ** 2) + .13 * np.exp(-(r / 22) ** 2) * e))[..., None] * c
        out = np.empty((self.H, self.W, 4), np.uint8); base = rgb(BG); out[..., :3] = np.clip(base + (1 - base) * (1 - np.exp(-1.6 * buf * L)) * 1.12, 0, 1) * 255; out[..., 3] = 255; self.pixel_array = out; return self

    def called(self, w, dx=0., dy=.34, size=32, text=None):
        """A label that follows its star and dims with it. Fade it with label.on."""
        t = label(text or w, 0, 0, size); t.on = ValueTracker(0); c = t.get_center().copy()
        def step(m, dt=0): b = self.s[w]["b"].get_value(); m.move_to(self.at(w, dx, dy) + A(0, c[1])).set_color(interpolate_color(ManimColor(INK), ManimColor(GOLD), self.s[w]["g"].get_value())).set_opacity(m.on.get_value() * min(1, self.lv.get_value()) * (.22 + .78 * min(1, b)))
        t.add_updater(step); step(t); return t


def show(*labels, v=1): return [l.on.animate.set_value(v) for l in labels]


def arr(a, b, color=INK, width=6, tip=.26, **k):
    a, b = A(*a[:2]), A(*b[:2]); n = np.linalg.norm(b - a)
    if n < .06: b = a + A(.06, 0); n = .06
    return Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=min(tip, .5 * n), max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=99, **k)


def ring(p, r=.24):
    """Where the sum lands. No word lives here, so it's a ring and not a star."""
    return VGroup(*[Circle(r, stroke_color=GOLD, stroke_width=w, stroke_opacity=o, fill_opacity=0) for w, o in ((26, .06), (16, .10), (6, 1))]).move_to(p)


class Thread(VGroup):
    """A gold thread from a (a function giving a point) to wherever its trackers bx, by point. k: how much of it is out."""
    def __init__(self, a, b, r=.24):
        super().__init__(*[CubicBezier(ORIGIN, RIGHT * .01, RIGHT * .02, RIGHT * .03, stroke_color=GOLD, stroke_width=w, stroke_opacity=0) for w in (18, 10, 4.5)]); self.a, self.r = a, r; self.bx, self.by, self.k = ValueTracker(b[0]), ValueTracker(b[1]), ValueTracker(0); self.add_updater(lambda m, dt=0: m.fresh()); self.fresh()

    def fresh(self):
        a = self.a(); b = A(self.bx.get_value(), self.by.get_value()); d = b - a; n = np.linalg.norm(d); k = self.k.get_value()       # always the same three curves: new ones would leave a ghost behind while they move
        if k < .01 or n < self.r + .12: [c.set_stroke(opacity=0) for c in self]; return self
        u = d / n; p = a + u * self.r; q = p + (b - u * .14 - p) * k; side = A(-u[1], u[0]) * .06 * n
        for c, o in zip(self, (.08, .14, 1)): c.set_points(np.array([p, p + (q - p) / 3 + side, p + (q - p) * 2 / 3 + side, q])).set_stroke(opacity=o)
        return self

    def to(self, p): return [self.bx.animate.set_value(p[0]), self.by.animate.set_value(p[1])]
    def out(self, k=1): return self.k.animate.set_value(k)


class Switch(VGroup):
    """A wall switch. flip(True) turns the rule on."""
    def __init__(self, x, y, on=False, scale=1., caption=True):
        super().__init__(); self.states = {}
        for s in (False, True):
            plate = RoundedRectangle(width=.98, height=1.5, corner_radius=.14, stroke_color=INK, stroke_width=2.6, fill_color="#262C3B", fill_opacity=1); up, lo = ("#F1E3A0", "#8E8455") if s else ("#59617A", "#A3ABC0")
            top, bot = (.34, .52) if s else (.52, .34); rock = VGroup(Rectangle(width=.5, height=top, stroke_width=0, fill_color=up, fill_opacity=1).move_to([0, top / 2, 0]), Rectangle(width=.5, height=bot, stroke_width=0, fill_color=lo, fill_opacity=1).move_to([0, -bot / 2, 0]), RoundedRectangle(width=.56, height=.92, corner_radius=.05, stroke_color="#0D0F15", stroke_width=3, fill_opacity=0).move_to([0, (top - bot) / 2, 0]))
            g = VGroup(plate, rock); lamp = Circle(.06, stroke_width=0, fill_color=GOLD if s else "#3B4358", fill_opacity=1).move_to([0, .62, 0]); g.add(lamp, label("on" if s else "off", 0, -1.12, 27, GOLD if s else SOFT)); self.states[s] = g.scale(scale, about_point=ORIGIN).shift([x, y, 0])
        self.on = on; self.body = self.states[on].copy(); self.add(self.body)
        if caption: self.cap = typed(["leave out the", "question's words"], x + .76 * scale, y + .06, 26, .42, INK); self.add(self.cap)

    def flip(self, on, t=.16): self.on = on; return Transform(self.body, self.states[on].copy(), run_time=t, rate_func=rush_into)


class Wall(ImageMobject):
    """Eight thousand lamps in one image, 100 across and 80 down. lit and tone are arrays the scene may change at any time."""
    CELL = 12
    def __init__(self, x=0., y=0., height=6.0):
        self.lit = np.zeros(8000); self.gold = np.zeros(8000); self.rim = .10; self.seen = None; c = self.CELL; q = (np.arange(c) + .5 - c / 2) / c; d = np.hypot(q, q[:, None]); self.core = np.clip((.30 - d) / .07 + .5, 0, 1); self.halo = np.exp(-(d / .30) ** 2) * .55
        super().__init__(np.zeros((80 * c, 100 * c, 4), np.uint8)); self.stretch_to_fit_height(height).stretch_to_fit_width(height * 1.25).move_to([x, y, 0]); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"]); self.draw(); self.add_updater(lambda m, dt=0: m.draw())

    def draw(self):
        now = (self.lit.tobytes(), self.gold.tobytes(), self.rim)
        if now == self.seen: return self
        self.seen = now; L, G = self.lit.reshape(80, 100), self.gold.reshape(80, 100)[..., None]; tone = rgb("#FFF6DC") * (1 - G) + rgb("#FFC93C") * G; base = rgb(BG)
        k = lambda a, m: np.einsum("ij,kl->ikjl", a, m).reshape(80 * self.CELL, -1); wide = lambda t: np.repeat(np.repeat(t, self.CELL, 0), self.CELL, 1)
        img = base + k(np.full((80, 100), self.rim), self.core)[..., None] * rgb("#9AA6C8"); a = np.clip(k(L, self.core) + k(L, self.halo), 0, 1)[..., None]; img = img * (1 - a) + wide(tone) * a
        out = np.empty((*img.shape[:2], 4), np.uint8); out[..., :3] = np.clip(img, 0, 1) * 255; out[..., 3] = 255; self.pixel_array = out; return self


_W = json.loads((DATA / "rnn1600_questions.json").read_text()); ORDER = np.argsort([("JNV".index(c)) for c in _W["kind"]], kind="stable")      # adjectives, nouns, verbs
ANSWERS = {k: np.array([c == "1" for c in _W[k]], float)[ORDER] for k in ("rule", "no rule", "lazy", "add only")}
WAVE = (lambda x, y, r: .75 * x + .25 * y + .10 * r)(np.tile(np.linspace(0, 1, 100), 80), np.repeat(np.linspace(0, 1, 80), 100), np.random.default_rng(3).random(8000))


def kinds(wall):
    """What each band of the wall is: 30 rows of adjectives, 20 of nouns, 30 of verbs."""
    h = wall.height; top = wall.get_top()[1]; x = wall.get_left()[0] - .22; g = VGroup()
    for s, a, b in (("adjectives", 0, 30), ("nouns", 30, 50), ("verbs", 50, 80)):
        y0, y1 = top - h * a / 80 - .05, top - h * b / 80 + .05; g.add(Line([x, y0, 0], [x, y1, 0], stroke_width=2.5, color=DIM)); t = label(s, 0, (y0 + y1) / 2 - .09, 24, SOFT); g.add(t.shift(RIGHT * (x - .18 - t.get_right()[0])))
    return g


def tile(s, x, y, color=INK, size=30, h=.72, w=None, fill="#1B1F2B"):
    t = label(s, x, y - .10, size, color) if s else VGroup(); w = w or (t.width + .44 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def question(n, s, y=0., size=46, x=0.):
    """One of the three questions: the number in a red pen circle, a red line under the words."""
    t = label(s, 0, y, size); d = label(str(n), 0, y, size, WRONG, "BOLD"); g = VGroup(d, t); t.next_to(d, RIGHT, buff=.62).set_y(t.get_y()); t.shift(UP * (label(s, 0, y, size).get_y() - t.get_y())); g.shift(RIGHT * (x - g.get_center()[0])); r = size / 100
    return VGroup(pen_circle(d.get_center(), .92 * r, .92 * r), d, t, pen([[u, y - .30 - .02 * np.sin(4 * u), 0] for u in np.linspace(t.get_left()[0], t.get_right()[0], 9)]))


def ask(q, t=1.3): return AnimationGroup(Create(q[0], run_time=.45), FadeIn(q[1], run_time=.4), FadeIn(q[2], shift=RIGHT * .12, run_time=.5), Succession(Wait(.45), Create(q[3], run_time=t - .5)))


def ink(s, x, y, z, w="MEDIUM", col=PENCIL): return label(s, x, y, z, col, w)


def ranking(rows, x, y, size=28, full=2.4, gap=.56, top=.785):
    """Closeness of the nearest words, as solid bars."""
    g = VGroup()
    for k, (w, v) in enumerate(rows):
        yy = y - k * gap; n = typed([w], x, yy - .10, size)[0]; b = Rectangle(width=full * v / top, height=.27, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x + 1.45, yy, 0], aligned_edge=LEFT); g.add(VGroup(n, b, words(f"{v:.2f}", size - 4).move_to([x + 1.45 + full * v / top + .14, yy, 0], aligned_edge=LEFT)))
    return g


def corner(s): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.4); scene.until(end - .4); scene.play(FadeOut(nx), FadeOut(ti), run_time=.4)
