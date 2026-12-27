"""What the scenes of 1.2 share: the nine-weight network, the surprise bricks, the score sheet and the field of a million dials."""
import json, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools")]
from style import *
DATA = json.loads((HERE.parent / "data/nine_weights.json").read_text()); STEPS = json.loads((HERE.parent / "data/averaged_steps.json").read_text())
WORDS = json.loads((HERE.parent / "data/word_times.json").read_text()) if (HERE.parent / "data/word_times.json").exists() else {}
NODE = "#1B1F2B"; num = lambda v, d=1: f"{v:+.{d}f}".replace("-", "−")
rgb = lambda c: np.array(ManimColor(c).to_rgb())


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""

    def t(self, line, word=None, n=0, d=0.0):
        if word is None: return self.T[line] + d
        hits = [s for w, s in WORDS[self.sid][line] if w == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in WORDS[self.sid][line]]}")
        return self.T[line] + hits[n] + d

    def on(self, line, word=None, n=0, d=-.1): self.until(self.t(line, word, n, d))
    def clear_all(self, t=.4, keep=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=t)
    def turn(self, old, new, t=.4, *also):
        """Replace old by new without ever showing both: out first, then in."""
        self.play(*[FadeOut(m) for m in old], run_time=t * .4); self.play(*[FadeIn(m) for m in new], *also, run_time=t * .6)

    def focus(self, n, *on, low=.2, arrows={}, tags=True, t=.4, also=()):
        """Light what is being discussed and dim the rest. Keys: nodes h k s, lamps a b, wires with their pills hs ks ... and "text". No keys: light everything."""
        here = {id(m) for top in self.mobjects for m in top.get_family()}; anims = []
        for k in ("a", "b", "h", "k", "s", *ORDER, "text"):
            parts = [d[k] for d in (n.wires, n.pills, n.nodes, n.vals, n.names, n.lamps, n.tiles, arrows, n.tags if tags else {}) if k in d] + ([n.text] if k == "text" else [])
            anims += [m.animate.set_opacity(1 if not on or k in on else low) for m in parts if any(id(q) in here for q in m.get_family())]
        self.play(*anims, *also, run_time=t)

    def swap(self, a, b, t=.35, **k): self.play(FadeOut(a, shift=UP * .1), FadeIn(b, shift=UP * .1), run_time=t, **k)


# ---------------------------------------------------------------- small parts
def tile(s, size=28, h=.62, color=INK, pad=.2, w=None):
    t = label(s, 0, 0, size, color, "MEDIUM"); w = w or t.width + 2 * pad; base = -.105 * size / 28
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.11, stroke_color=color, stroke_width=2, fill_color=NODE, fill_opacity=1), t.shift(UP * base))


def pill(s, at, color=INK, stroke=DIM):
    t = words(s, 23, color, "SEMIBOLD"); return VGroup(RoundedRectangle(width=max(.78, t.width + .28), height=.44, corner_radius=.21, stroke_color=stroke, stroke_width=1.8, fill_color="#262B39", fill_opacity=1), t).move_to(at)


def tag(v, at, size=23, d=1):
    t = words(v if isinstance(v, str) else num(v, d), size, INK, "SEMIBOLD"); return VGroup(RoundedRectangle(width=t.width + .24, height=.42 * size / 23, corner_radius=.09, stroke_color=WRONG, stroke_width=2.4, fill_color="#1A1218", fill_opacity=1), t).move_to(at)


def bricks(bits, x, y, w=1.05, h=.36, gap=.06):
    """Surprise as in 1.1: one gold brick per bit, stacked upwards from y."""
    g = VGroup(); k = 0
    while bits - k > .004:
        f = min(1, bits - k); g.add(RoundedRectangle(width=w, height=max(h * f, .02), corner_radius=min(.05, h * f / 2.2), stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([x, y + k * (h + gap), 0], aligned_edge=DOWN)); k += 1
    return g


def mark(ok, at, r=.17):
    if ok: return VMobject(stroke_color=INK, stroke_width=5).set_points_as_corners([[-r, 0, 0], [-r * .25, -r * .75, 0], [r * 1.1, r * .9, 0]]).shift(at)
    return VGroup(Line([-r, -r, 0], [r, r, 0], color=WRONG, stroke_width=5), Line([-r, r, 0], [r, -r, 0], color=WRONG, stroke_width=5)).shift(at)


class Bars(VGroup):
    """The guess: two solid white bars, smiled and frowned."""
    def __init__(self, p, x=4.25, y=2.75, full=1.75, size=25, gap=.62, h=.36):
        super().__init__(); self.x, self.y, self.full, self.size, self.gap, self.h = x, y, full, size, gap, h; self.p = ValueTracker(p)
        self.names = VGroup(*[typed([s], 0, y - k * gap - .0036 * size, size, 0, INK, "MEDIUM") for k, s in enumerate(("smiled", "frowned"))])
        for m in self.names: m.shift(RIGHT * (x - .15 - m.get_right()[0]))
        self.live = always_redraw(self.draw); self.add(self.names, self.live)

    def draw(self):
        g = VGroup()
        for k, q in enumerate((self.p.get_value(), 1 - self.p.get_value())):
            w = max(.02, q * self.full); yy = self.y - k * self.gap
            g.add(Rectangle(width=w, height=self.h, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([self.x, yy, 0], aligned_edge=LEFT))
            g.add(typed([f"{100 * q:.0f}%"], self.x + w + .12, yy - .0036 * self.size, self.size - 1, 0, INK, "SEMIBOLD"))
        return g


# ---------------------------------------------------------------- the network
P = dict(a=(-5.0, -2.45), b=(.6, -2.45), h=(-5.0, -.35), k=(.6, -.35), s=(-2.2, 1.72)); P = {k: np.array([*v, 0.]) for k, v in P.items()}
WIRES = dict(ah=("a", "h"), bh=("b", "h"), ak=("a", "k"), bk=("b", "k"), hs=("h", "s"), ks=("k", "s"))
PILLS = dict(ah=(-5.0, -1.45), bh=(-3.43, -.94), hc=(-6.35, -.35), ak=(-.97, -.94), bk=(.6, -1.45), kc=(1.98, -.35), hs=(-3.6, .67), ks=(-.8, .67), sc=(-.62, 1.72)); PILLS = {k: np.array([*v, 0.]) for k, v in PILLS.items()}
ORDER = ["ah", "bh", "hc", "ak", "bk", "kc", "hs", "ks", "sc"]
TAGS = dict(ah=(-5.92, -1.45), bh=(-2.72, -.62), hc=(-6.35, -.9), ak=(-1.68, -.62), bk=(1.52, -1.45), kc=(1.98, -.9), hs=(-4.62, 1.04), ks=(.24, 1.04), sc=(.33, 1.72), s=(-3.3, 1.72), h=(-6.1, .37), k=(1.74, .37), a=(-5.86, -2.45), b=(1.46, -2.45)); TAGS = {k: np.array([*v, 0.]) for k, v in TAGS.items()}
START = [1, 1, 0, 1, 1, -1, -4, 3, 3]; R = dict(a=.34, b=.34, h=.5, k=.5, s=.5)
BLAME = dict(zip(ORDER, [v["blame"] for v in DATA["blame"].values()])) | dict(s=-.8, h=3.2, k=-2.4, a=.8, b=.8)
SENT = {"happy": (0, 0), "not happy": (1, 0), "unhappy": (0, 1), "not unhappy": (1, 1)}
weight = lambda k, v, d=0: (f"{v:+.{d}f}" if k[-1] == "c" else f"×{v:.{d}f}").replace("-", "−").replace("×−", "×−")


def wire(i, j, pull=.0):
    u = P[j] - P[i]; u = u / np.linalg.norm(u); return Line(P[i] + u * (R[i] + pull), P[j] - u * (R[j] + pull), color="#59617A", stroke_width=3)


class Net:
    """Parts are kept apart so that a scene can bring them in one at a time. all() is everything that is always there."""
    def __init__(self, sentence="not unhappy"):
        self.wires = {k: wire(*v) for k, v in WIRES.items()}
        self.wires |= {k: Line(P[n] + d * .5, PILLS[k] - d * .35, color="#59617A", stroke_width=3) for k, n, d in (("hc", "h", LEFT), ("kc", "k", RIGHT), ("sc", "s", RIGHT))}
        self.pills = {k: pill(weight(k, v), PILLS[k]) for k, v in zip(ORDER, START)}
        self.nodes = {k: Circle(R[k], stroke_color=INK, stroke_width=2.8, fill_color=NODE, fill_opacity=1).move_to(P[k]) for k in "hks"}
        self.lamps = {k: self.lamp(k, SENT[sentence][i]) for i, k in enumerate("ab")}
        self.names = {k: label(s, P[k][0] + dx, P[k][1] + dy, 21, "#A7AEBD", "MEDIUM") for k, s, dx, dy in (("h", "first", 0, .72), ("k", "second", 0, .72), ("s", "score", -.95, .42))}
        self.tiles = {k: tile(s, 25, .52).move_to([P[k][0], -3.28, 0]) for k, s in (("a", "not"), ("b", "un"))}
        self.vals = self.values(sentence); self.text = self.sentence(sentence); self.tags = {k: tag(BLAME[k], v) for k, v in TAGS.items()}
        for z, group in ((2, self.nodes), (3, self.vals), (3, self.lamps), (3, self.pills), (4, self.tags)): [m.set_z_index(z) for m in group.values()]

    @staticmethod
    def lamp(k, on):
        c = Circle(R[k], stroke_color=INK if on else DIM, stroke_width=2.6, fill_color=INK if on else NODE, fill_opacity=1).move_to(P[k])
        return VGroup(c, words(str(on), 28, BG if on else DIM, "BOLD").move_to(P[k])).set_z_index(3)

    @staticmethod
    def values(s):
        f = DATA["forward"][s]; return {k: words(f"{f[n]:.0f}".replace("-", "−"), 36, INK, "BOLD").move_to(P[k]).set_z_index(3) for k, n in (("h", "first"), ("k", "second"), ("s", "score"))}

    @staticmethod
    def sentence(s, x=-2.2, y=-3.34, size=21):
        full = words(f"She was {s}. So she …", size, DIM, "MEDIUM"); n = 6                         # letters without spaces
        if s.startswith("not"): full[n:n + 3].set_color(INK); n += 3
        if "un" in s: full[n:n + 2].set_color(INK)
        return full.move_to([x, y, 0]).shift(DOWN * 0)

    def stage(self): return VGroup(*self.wires.values(), *self.pills.values(), *self.nodes.values(), *self.names.values(), *self.tiles.values())
    def all(self): return VGroup(self.stage(), *self.lamps.values(), *self.vals.values(), self.text)


def surprise(bits, x=-2.2, y=2.62, d=1, side=1):
    """The stack above the network, with its label."""
    b = bricks(bits, x, y); return VGroup(b, typed([f"{bits:.{d}f} bits"], x + .7, y + .08, 24, 0, GOLD, "SEMIBOLD"), typed(["surprise"], x - 1.72, y + .08, 22, 0, "#A7AEBD", "MEDIUM"))


def up(lines, t=.6, lag=0, color=INK):
    """Light running along wires: a bright core in a soft glow."""
    beam = lambda l: AnimationGroup(*[ShowPassingFlash(l.copy().set_z_index(1).set_stroke(color, w, o), time_width=.6) for w, o in ((38, .05), (26, .09), (16, .18), (7, 1))])
    return LaggedStart(*[beam(l) for l in lines], lag_ratio=lag, run_time=t)


def fall(lines, t=.6, lag=0, color="#FFFFFF"): return up([l.copy().reverse_points() for l in lines], t, lag, color)


def aura(k, color=INK, r=1.15, o=.02):
    """The light a node holds, behind it. FadeIn when a value or a blame arrives."""
    return VGroup(*[Circle(q, stroke_width=0, fill_color=color, fill_opacity=o).move_to(P[k]) for q in R[k] + (r + .25 - R[k]) * np.linspace(.12, 1, 22) ** 1.7]).set_z_index(1)


def flare(*ks, color=INK, o=.05): return [FadeIn(aura(k, color, o=o * .42), rate_func=there_and_back, remover=True) for k in ks]


def drop(i, j, side=.17, pull=.12):
    """Blame: a thin white arrow running back down beside a wire. i is below, j above."""
    a, b = (P[x] if isinstance(x, str) else np.array(x, float) for x in (i, j)); u = (a - b) / np.linalg.norm(a - b); n = np.array([-u[1], u[0], 0]) * side
    ri, rj = (R.get(x, 0) if isinstance(x, str) else 0 for x in (i, j)); s, e = b + u * (rj + pull) + n, a - u * (ri + pull) + n
    return VGroup(Line(s, e - u * .1, stroke_width=2.6, color="#FFFFFF"), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.1).rotate(np.arctan2(u[1], u[0]) - PI / 2).move_to(e - u * .05))


def grow(a, t=.5): return AnimationGroup(Create(a[0], rate_func=linear), Succession(Wait(t * .7), FadeIn(a[1], run_time=t * .3)), run_time=t)


def pour(i, j, w0, w1):
    """Light pouring down from j to i, as wide as the blame it carries: w0 at the top, w1 at the bottom. Lies behind everything."""
    a, b = (P[x] if isinstance(x, str) else np.array(x, float) for x in (i, j)); u = (a - b) / np.linalg.norm(a - b); n = np.array([-u[1], u[0], 0]); b, a = b + u * R.get(j if isinstance(j, str) else "", 0), a - u * R.get(i if isinstance(i, str) else "", 0)
    return VGroup(*[Polygon(b + n * w0 * k / 2, a + n * w1 * k / 2, a - n * w1 * k / 2, b - n * w0 * k / 2, stroke_width=0, fill_color="#FFFFFF", fill_opacity=.04) for k in np.linspace(1.5, .25, 9)]).set_z_index(-1)


WIDE = lambda b: .06 + .16 * abs(b)          # how wide a blame's light is


def ring(k, color=GOLD, grow=.16): return RoundedRectangle(width=.78 + grow, height=.44 + grow, corner_radius=.28, stroke_color=color, stroke_width=4).move_to(PILLS[k]).set_z_index(5)


def head(at, down=True, size=.1): return Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(size).rotate(PI if down else 0).move_to(at)


def first_blame(): return VGroup(Line([-2.2, 2.6, 0], [-2.2, 2.36, 0], stroke_width=3, color="#FFFFFF"), head([-2.2, 2.31, 0]))


def stem(k):
    """The way from a weight up to the bricks."""
    via = {"ah": "h", "bh": "h", "hc": "h", "ak": "k", "bk": "k", "kc": "k"}.get(k); return polyline([PILLS[k], *([P[via]] if via else []), P["s"], [-2.2, 2.62, 0]], INK, 8).set_z_index(1)


class Chart(VGroup):
    """Surprise against the weight that starts at -4: for one sentence it falls for ever, averaged over all four it is a valley. mix goes from one to the other."""
    def __init__(self, x0=-5.4, x1=5.4, y0=-2.75, y1=2.9, lo=-6.0, hi=0.0, top=6.2):
        super().__init__(); self.x0, self.x1, self.y0, self.y1, self.lo, self.hi, self.top = x0, x1, y0, y1, lo, hi, top; self.mix, self.at = ValueTracker(0.), ValueTracker(-4.); v = DATA["valley"]; self.ws, self.a, self.b = (np.array(v[k]) for k in ("weight", "ours", "average"))
        self.axes_ = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=DIM, stroke_width=2.5), Line([x0, y0, 0], [x0, y1, 0], color=DIM, stroke_width=2.5), *[VGroup(Line([self.X(w), y0, 0], [self.X(w), y0 - .1, 0], color=DIM, stroke_width=2.5), label(f"{w}".replace("-", "−"), self.X(w), y0 - .47, 24, "#A7AEBD")) for w in range(int(lo), int(hi) + 1)])
        self.line = always_redraw(self.draw); self.ball = always_redraw(lambda: glow_dot(self.on() + UP * .13, .13, INK))

    def X(self, w): return self.x0 + (w - self.lo) / (self.hi - self.lo) * (self.x1 - self.x0)
    def value(self, w): m = self.mix.get_value(); return float(np.interp(w, self.ws, self.a) * (1 - m) + np.interp(w, self.ws, self.b) * m)
    def Y(self, v): return self.y0 + v / (self.top - self.mix.get_value() * 4.0) * (self.y1 - self.y0)          # zooms in on the valley
    def on(self, w=None): w = self.at.get_value() if w is None else w; return np.array([self.X(w), self.Y(self.value(w)), 0])
    def slope(self, w): return (self.value(w + .05) - self.value(w - .05)) / .1

    def tangent(self, w=None, half=1.0, color=GOLD):
        w = self.at.get_value() if w is None else w; p, d = self.on(w), self.on(w + .06) - self.on(w - .06); d = d / np.linalg.norm(d); return Line(p - d * half, p + d * half, color=color, stroke_width=6)

    def draw(self):
        pts = [self.on(w) for w in np.linspace(self.lo, self.hi, 130)]; pts = [p for p in pts if p[1] <= self.y1 + .05]; below = [np.array([p[0], self.y0, 0]) for p in (pts[-1], pts[0])]
        return VGroup(Polygon(*pts, *below, stroke_width=0, fill_color=GOLD, fill_opacity=.10), polyline(pts, "#FFFFFF", 5))


class Calendar(VGroup):
    """116 days, four rows of a month each."""
    def __init__(self, x=0., y=0., s=.36, gap=.06):
        super().__init__(*[RoundedRectangle(width=s, height=s, corner_radius=.05, stroke_width=0, fill_color=FAINT, fill_opacity=1).move_to([x + (k % 29 - 14) * (s + gap), y + (1.5 - k // 29) * (s + gap), 0]) for k in range(116)])


def big_strip(last="frowned", size=34, y=2.3):
    ts = [tile(s, size, .82, pad=.23) for s in ("She", "was", "not", "un", "happy", ".", "So", "she")]; blank = tile(last, size, .82, pad=.2); blank[1].set_opacity(0); blank[0].set_stroke(GOLD, 3)
    g = VGroup(*ts, blank).arrange(RIGHT, buff=.14); ts[4].next_to(ts[3], RIGHT, buff=.03); [m.shift(LEFT * .11) for m in (*ts[5:], blank)]; g.move_to([0, y, 0]); return g, ts, blank


# ---------------------------------------------------------------- pictures made of pixels
class Pixels(ImageMobject):
    """A picture drawn afresh from draw(**state). Change it with set(...) or animate through trackers in a lambda."""
    def __init__(self, draw, state):
        self.maker, self.state, self.last = draw, state, None; s = state(); self.last = tuple(s.values())
        super().__init__(draw(**s), scale_to_resolution=config.pixel_height); self.height = config.frame_height; self.move_to(ORIGIN); self.alpha = 1.0
        self.add_updater((lambda m, dt: m.fresh()) if "time" in s else (lambda m: m.fresh()))

    def fresh(self):
        s = self.state()
        if tuple(s.values()) != self.last: self.last = tuple(s.values()); self.pixel_array = self.maker(**s)


W, H = lambda: config.pixel_width, lambda: config.pixel_height
AZ, EL = np.radians(-10), np.radians(29)


def place(u, v, h, size=1.0, cx=0., cy=0., lift=.55, az=None):
    """Where a point of the score sheet sits on screen. u: "not", v: "un", h: score. Happy is left, not unhappy is right."""
    AZ_ = AZ if az is None else az; s, d = u + v - 1, v - u; X = s * np.cos(AZ_) + d * np.sin(AZ_); D = d * np.cos(AZ_) - s * np.sin(AZ_)
    return cx + X * 4.6 * size, cy + D * 4.6 * np.sin(EL) * size + h * lift * np.cos(EL) * size


def score_sheet(w):
    """Heights over the square for a set of nine weights."""
    return lambda u, v: w[6] * np.maximum(0, w[0] * u + w[1] * v + w[2]) + w[7] * np.maximum(0, w[3] * u + w[4] * v + w[5]) + w[8]


CORNER = {"happy": (0, 0), "not happy": (1, 0), "unhappy": (0, 1), "not unhappy": (1, 1)}


def beside(m, c, p, gap=.2):
    """Put a corner's label next to the point p where the sheet meets its post."""
    x, y = p[:2]; w, h = m.width / 2, m.height / 2
    return m.move_to([x - gap - w, y + .05, 0] if c == "happy" else [x + gap + w, y + .05, 0] if c == "not unhappy" else [x - gap - w, y + .16 + h, 0] if c == "unhappy" else [x + .15 + w, y - .2 - h, 0])


def heights_of(k):
    if k[0] == "net": return score_sheet(k[1:])
    if k[0] == "flat": return lambda u, v: k[1] * u + k[2] * v + k[3]
    if k[0] == "blend": a, b, x = heights_of(k[1]), heights_of(k[2]), k[3]; return lambda u, v: a(u, v) * (1 - x) + b(u, v) * x
    return lambda u, v: .8 + sum(c * np.maximum(0, a * u + b * v - d) for a, b, d, c in ((1, 0, .0, -4), (1, 0, .25, 9), (1, 0, .5, -11), (1, 0, .75, 10), (0, 1, .0, 3), (0, 1, 1 / 3, -9), (0, 1, 2 / 3, 10), (1, 1, .75, -3), (1, 1, 1.25, 5)))      # "many"


def draw_sheet(heights, size=1.0, cx=0., cy=0., crease=0.0, at=1.0, n=36, alpha=1.0, lift=.55, posts=True, floor=1.0, line=1.0, az=None):
    """The score sheet over its floor, back to front. heights: a tuple of (kind, numbers): ("net", nine weights) or ("flat", a, b, c)."""
    q = 2; w, h = W() * q, H() * q; k = h / 8; im = Image.new("RGB", (w, h), (18, 20, 28)); dr = ImageDraw.Draw(im, "RGBA")
    f = heights_of(heights); g = lambda u, v, z: (lambda p: (w / 2 + p[0] * k, h / 2 - p[1] * k))(place(u, v, z, size, cx, cy, lift, az))
    lo, mid, hi = rgb("#3F414B") * 255, rgb("#A4A7B0") * 255, rgb(GOLD) * 255; e = np.linspace(0, 1, n + 1); cells = [(i, j) for i in range(n) for j in range(n)]      # each cell is two triangles, so that a crease stays sharp
    depth = lambda c: (c[1] - c[0]) * np.cos(AZ if az is None else az) - (c[0] + c[1]) * np.sin(AZ if az is None else az); cells.sort(key=depth, reverse=True)
    lw = max(1, int(round(k * .011))); corner = {(0, 0): (0, 0), (1, 0): (1, 0), (0, 1): (0, 1), (1, 1): (1, 1)}

    def post(c):
        a, b = g(*c, 0), g(*c, f(*c)); r = k * .055; dr.line([a, b], fill=(245, 245, 245, 210), width=int(k * .035)); dr.ellipse([b[0] - r * 1.6, b[1] - r * 1.6, b[0] + r * 1.6, b[1] + r * 1.6], fill=(245, 245, 245, 255)); dr.ellipse([a[0] - r * .8, a[1] - r * .5, a[0] + r * .8, a[1] + r * .5], fill=(167, 174, 189, 255))
    if posts: post((0, 1))
    for i, j in cells:
        u0, u1, v0, v1 = e[i], e[i + 1], e[j], e[j + 1]; tri = []
        for c in (((u0, v1), (u1, v0), (u1, v1)), ((u0, v0), (u1, v0), (u0, v1))):
            z = [f(*p) for p in c]; m = sum(z) / 3; (x0, y0), (x1, y1), (x2, y2) = c; det = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
            gu, gv = ((z[1] - z[0]) * (y2 - y0) - (z[2] - z[0]) * (y1 - y0)) / det, ((z[2] - z[0]) * (x1 - x0) - (z[1] - z[0]) * (x2 - x0)) / det
            nrm = np.array([-(gu + gv) * .16, 1.0, -(gv - gu) * .1]); nrm /= np.linalg.norm(nrm); light = min(1.0, .62 + .46 * max(0, nrm @ np.array([-.55, .8, .25])))
            x = np.clip(m / 2.6, -1, 1); col = mid + (hi - mid) * x ** .8 if x > 0 else mid + (lo - mid) * (-x) ** .7; tri.append((c, z, tuple(np.clip(col * light, 0, 255).astype(int))))

        def paint(sign):                   # the pieces of this cell above or below zero
            for c, z, col in tri:
                o = []
                for (p, y), (p2, y2) in zip(zip(c, z), list(zip(c, z))[1:] + [(c[0], z[0])]):
                    if y * sign >= 0: o.append((*p, y))
                    if y * y2 < 0: s = y / (y - y2); o.append((p[0] + (p2[0] - p[0]) * s, p[1] + (p2[1] - p[1]) * s, 0.0))
                if len(o) > 2 and max(abs(y) for *_, y in o) > 0: dr.polygon([g(*p) for p in o], fill=(*col, 236))
            for a, b in (((u0, v0), (u1, v0)),) * (j % 6 == 0) + (((u0, v0), (u0, v1)),) * (i % 6 == 0):
                if f(*a) * sign >= 0 and f(*b) * sign >= 0: dr.line([g(*a, f(*a)), g(*b, f(*b))], fill=(255, 255, 255, int(54 * line)), width=lw)
        paint(-1); c = ((u0, v0), (u1, v0), (u1, v1), (u0, v1)); dr.polygon([g(*p, 0) for p in c], fill=(124, 132, 150, int(34 * floor)))
        for a, b in ((c[0], c[1]),) * (j % 6 == 0) + ((c[0], c[3]),) * (i % 6 == 0): dr.line([g(*a, 0), g(*b, 0)], fill=(167, 174, 189, int(70 * floor)), width=lw)
        paint(1)
    for a, b in (((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))):
        t = np.linspace(0, 1, 40); pu, pv = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; dr.line([g(x, y, 0) for x, y in ((a), (b))], fill=(167, 174, 189, int(150 * floor)), width=lw * 2)
        dr.line([g(x, y, f(x, y)) for x, y in zip(pu, pv)], fill=(255, 255, 255, 200), width=lw * 2)
    if posts: post((0, 0)); post((1, 1)); post((1, 0))
    if crease > 0:
        t = np.linspace(max(0, at - 1), min(1, at), 2); glow = Image.new("RGBA", (w // 4, h // 4), (255, 255, 255, 0)); pts = [g(x, at - x, f(x, at - x)) for x in t]
        ImageDraw.Draw(glow).line([(a / 4, b / 4) for a, b in pts], fill=(255, 255, 255, int(230 * crease)), width=int(k * .13 / 4)); glow = glow.filter(ImageFilter.GaussianBlur(k * .09 / 4)).resize((w, h)); im.paste(glow, (0, 0), glow)
        ImageDraw.Draw(im, "RGBA").line(pts, fill=(255, 255, 255, int(255 * crease)), width=lw * 3)
    out = np.dstack([np.array(im.resize((w // q, h // q), Image.LANCZOS)), np.zeros((h // q, w // q), np.uint8)]); out[..., 3] = int(255 * alpha); return out


COLS, ROWS = 1600, 625                     # one million exactly
WIN = (-6.7, 6.7, -3.45, 1.784)              # left, right, bottom, top of the field on screen
_r = np.random.default_rng(12)
_smooth = lambda n, s: gaussian_filter(_r.normal(size=n), s, mode="wrap")
_a, _b = np.exp(1.1 * _r.normal(size=ROWS) * .6 + 7 * _smooth(ROWS, 9) * 1.2), np.exp(1.1 * _r.normal(size=COLS) * .6 + 9 * _smooth(COLS, 14) * 1.2)
LIT = np.outer(_a, _b) * np.exp(.55 * _r.normal(size=(ROWS, COLS))); LIT = np.clip(LIT / np.percentile(LIT, 96), 0, 1) ** .6
GRAIN, STAR, PHASE = _r.random((ROWS, COLS)).astype(np.float32), _r.random((ROWS, COLS)).astype(np.float32), _r.random((ROWS, COLS)).astype(np.float32) * 6.283
STAR = np.clip((STAR - .982) / .018, 0, 1) ** 1.5 * .9 + .25 * (STAR > .982)          # one dial in fifty-five shines
CLOUD = sum(gaussian_filter(_r.normal(size=(ROWS // 5, COLS // 5)), s_, mode="wrap") * s_ for s_ in (24, 10, 4)); CLOUD = np.clip(.5 + CLOUD / CLOUD.std() * .24, 0, 1).astype(np.float32).repeat(5, 0).repeat(5, 1)      # drifts of brighter and darker dials
LIT = LIT.astype(np.float32); STROKES = _r.random((220, 3)); STROKES[:, 0] = (_r.permutation(220) + STROKES[:, 0]) / 220; FEW = _r.random((46, 3)); FEW[:, 0] = (_r.permutation(46) + .5 + .5 * (FEW[:, 0] - .5)) / 46


def draw_field(cell, front=None, alpha=1.0, win=WIN, time=0.0):
    """A million lights. cell is the size of one dial in screen units, front the height the wave of blame has reached, time drives the shimmer."""
    w, h = W(), H(); k = h / 8; x0, x1, y0, y1 = win; xs = (np.arange(w) + .5 - w / 2) / k; ys = (h / 2 - np.arange(h) - .5) / k
    cx, cy = np.where((xs > x0) & (xs < x1))[0], np.where((ys > y0) & (ys < y1))[0]; u, v = (xs[cx] - x0) / cell, (y1 - ys[cy]) / cell; px = cell * k
    at = np.ix_(np.clip(v.astype(int), 0, ROWS - 1), np.clip(u.astype(int), 0, COLS - 1)); Y = ys[cy]; far = 1 - np.clip((px - 2.2) / 2.8, 0, 1)
    grain, star, lit = GRAIN[at], STAR[at] * (.62 + .38 * np.sin(PHASE[at] + time * 1.5)), LIT[at]; s = np.clip((Y - front) * 4 + .5, 0, 1)[:, None] if front is not None else 0.0
    sway = CLOUD[at] * (1 + .30 * np.sin(xs[cx][None, :] * .9 + Y[:, None] * .7 - time * .9)); star = star * (.35 + 1.1 * sway); dot = 1.0
    if far < 1: d = np.hypot(*np.meshgrid(u % 1 - .5, v % 1 - .5)); dot = far + (1 - far) * (np.clip((.33 - d) * px + .5, 0, 1) + .30 * np.exp(-(d / .3) ** 2)); star = star * far + (1 - far) * np.clip(star * 1.2 + grain ** 2 * .35 * (.8 + .2 * np.sin(PHASE[at] + time * 1.5)), 0, 1)
    if far > 0: star = star * (1 - far) + far * np.clip(star + 2.6 * gaussian_filter(star, .75 * h / 1080), 0, 1)
    a = (.015 + (.03 + .30 * grain ** 3) * (.25 + 1.3 * sway) + star) * (1 - s) + s * np.clip(lit ** 1.5 * (.30 + .85 * grain) + .45 * star, 0, 1) * .85
    if front is not None: g = np.where(Y > front, np.exp(-np.abs(Y - front) / .55), np.exp(-((Y - front) / .16) ** 2))[:, None]; a = a + g * (.16 + 1.1 * lit * (.4 + .6 * grain) + .5 * star)
    a = np.clip(a * dot, 0, 1) * np.outer(v < ROWS, u < COLS) * alpha; out = np.zeros((h, w, 4), np.uint8); out[..., :3] = 255 if front is not None else 245; out[np.ix_(cy, cx, [3])] = (a * 255).astype(np.uint8)[..., None]
    if front is not None and y0 - .3 < front < y1 + .3:     # the wave itself: short strokes, all pointing down
        im = Image.fromarray(out); lay = Image.new("RGBA", (w * 2, h * 2), (255, 255, 255, 0)); dr = ImageDraw.Draw(lay); q2 = 2 * k; small = x1 - x0 < 8
        for a_, b_, c_ in (FEW if small else STROKES):
            x, top = x0 + a_ * (x1 - x0), front + b_ ** 1.6 * (.75 if small else 1.3); l = .26 + .12 * c_
            if top > y1 + .12 or top - l < y0: continue
            q = int(255 * alpha * (1 - b_ ** 2) * (.6 + .4 * c_)); X, Y_ = w + x * q2, h - top * q2; Z = Y_ + l * q2; r = q2 * .042; dr.line([X, Y_, X, Z], fill=(255, 255, 255, q), width=max(2, round(q2 * .02))); dr.polygon([(X - r, Z), (X + r, Z), (X, Z + 2 * r)], fill=(255, 255, 255, q))
        lay = lay.resize((w, h), Image.LANCZOS); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .07))); im.alpha_composite(lay); out = np.array(im)
    return out
