"""Pieces shared by the scenes of 4.6. The scene class, the painting helpers, Shot and the chip come from 4.5's kit.

    Shot(fn, **v)    a full-frame cairo picture; its numbers are ValueTrackers (S["a"], S.to("a", 1)). "a" is always there and fades the whole shot
    S.say(...)       a text that belongs to the shot
    num              digits and short words painted with the pen, for walls of numbers
    ruler, light     the ruler with its marks, and a weight as a point of light
    bricks           surprise, one gold brick per bit (1.1)
    switches         a strip of little switches, the bits that hold one weight
    Table            the real table h.3.mlp.c_proj as one image, turned on its side: 768 rows down, 3,072 columns across
    FAR, SAMPLE      its real weights: all beyond 0.5, and 6,000 drawn at random
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, NODE, EDGE, PANEL, HOT = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#FFF6E4"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: a + (b - a) * t
LIN = rate_functions.linear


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
    def show(self, *shots): [(self.add(s, *s.texts), setattr(s, "scene", self)) for s in shots]
    def drop(self, *shots): [self.remove(s, *s.texts) for s in shots]
    def go(self, s, t=1., rate=None, **v): self.play(*[s.to(k, x) for k, x in v.items()], run_time=t, **({"rate_func": rate} if rate else {}))
    def swap(self, old, new, t=.7):
        """Old picture down, new one up, with a short overlap so that the screen never goes empty."""
        self.show(new); self.play(old.to("a", 0.), new.to("a", 1.), run_time=t); self.drop(old)
    def finish(self, end, *shots, t=.35):
        self.until(end - t - .05); self.play(*[s.to("a", 0.) for s in shots], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- painting with cairo
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.fill()
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); c.arc(x + w - r, y + r, r, -np.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, np.pi / 2); c.arc(x + r, y + h - r, r, np.pi / 2, np.pi); c.arc(x + r, y + r, r, np.pi, 1.5 * np.pi); c.close_path()
def glow(c, x, y, r, color, a=1.):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.fill()
def arrow(c, p, q, w, color, a=1., head=None):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < 1e-3 or a < .01: return
    d /= n; h = min(head or 4.2 * w, .6 * n); s = np.array([-d[1], d[0]]) * h * .55; e = q - d * h * .8; stroke(c, [p, e], min(w, h * .5), color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()


class Follow(VGroup):
    """A text repainted from functions of the shot. New shapes are made only when the words change."""
    def __init__(self, s, x, y, size, color, a, edge=0, weight="SEMIBOLD", z=20):
        super().__init__(); f = lambda q: q if callable(q) else (lambda: q)
        self.f = [f(q) for q in (s, x, y, a, color)]; self.size, self.edge, self.w, self.z, self.key = size, edge, weight, z, None; self.now(); self.add_updater(lambda m, dt=0: m.now())
    def now(self):
        a = float(np.clip(self.f[3](), 0, 1))
        if a < .01 and self.key: 
            if self.lit: self.submobjects[0].set_opacity(0); self.lit = 0
            return self
        s, x, y, col = self.f[0](), self.f[1](), self.f[2](), self.f[4]()
        if (s, col) != self.key:
            if self.key: self.submobjects[0].set_opacity(0)          # Manim may still be drawing the old words until the animation ends
            self.key = (s, col); t = label(s, 0, 0, self.size, col, self.w).set_z_index(self.z); self.submobjects = [t]; self.off = t.get_center().copy() + A(self.edge * t.width / 2, 0); self.lit = 1
        t = self.submobjects[0]; t.move_to(self.off + A(x, y))
        if a != self.lit: t.set_opacity(a); self.lit = a
        return self


class Shot(ImageMobject):
    def __init__(self, fn, z=-5, live=True, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in ({"a": 0.} | v).items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.time, self.last, self.texts, self.scene = 0., None, [], None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self
    def say(self, s, x, y, size=28, color=INK, on=None, edge=0, weight="SEMIBOLD", z=20):
        """edge: 0 centred, 1 left edge at x, -1 right edge at x"""
        k = (lambda: 1.) if on is None else (lambda: self[on]) if isinstance(on, str) else on
        self.texts.append(Follow(s, x, y, size, color, lambda: self["a"] * k(), edge, weight, z)); self.scene and self.scene.add(self.texts[-1]); return self          # also when it's already on screen
    def cite(self, s, on=None): return self.say(s, 6.75, -3.78, 18, SOFT, on, -1)
    def tag(self, s="illustration", on=None): return self.say(s, -6.75, -3.78, 18, SOFT, on, 1)
    def fresh(self, dt=0.):
        self.time += dt; v = {k: t.get_value() for k, t in self.v.items()}; now = tuple(v.values())
        if now == self.last and not (self.live and v["a"] > .004): return self
        self.last = now; W, H = self.W, self.H
        if v["a"] < .004: self.pixel_array = np.zeros((H, W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(W / 2, H / 2); c.scale(H / 8, -H / 8); self.fn(self, c, v); s.flush(); k = min(1., v["a"])
        a = np.ndarray((H, W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al * k
        list(TEAM.map(part, range(0, H, 40))); self.pixel_array = out; return self



def glass(c, x, y, w, h, a=1., t=0., lit=0.):
    """An empty tank, x centre and y bottom."""
    c.save(); rounded(c, x - w / 2, y, w, h, .06 * w); c.clip(); g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgb("#4B556F"), (.38 + .3 * lit) * a); g.add_color_stop_rgba(1, *rgb("#232836"), .5 * a); c.set_source(g); c.paint(); c.restore()

def pane(c, x, y, w, h, a=1., color="#C9D1E4", lw=.035):
    """The front of the glass: the edge and a streak of light."""
    ink(c, color, .9 * a); c.set_line_width(lw); rounded(c, x - w / 2, y, w, h, .06 * w); c.stroke(); stroke(c, [(x - .40 * w, y + .12 * h), (x - .40 * w, y + .80 * h)], .028 * min(w, 2), "#FFFFFF", .22 * a)


def body(c, x, y, s, a=1., hot=0., bad=0.):
    """The chip itself: a dark square with pins. s: side."""
    if a < .01: return
    p = .055 * s; n = 7
    for i in range(n):
        u = (i - (n - 1) / 2) * s * .125
        for d in ((u, s / 2, 0, p), (u, -s / 2, 0, -p), (s / 2, u, p, 0), (-s / 2, u, -p, 0)): stroke(c, [(x + d[0], y + d[1]), (x + d[0] + d[2], y + d[1] + d[3])], .032 * s, "#8A92A8", .8 * a)
    if hot > .01: glow(c, x, y, s * 1.15, WRONG if bad > .5 else HOT, .32 * hot * a)
    g = cairo.LinearGradient(0, y + s / 2, 0, y - s / 2); u, d = (rgb("#343B4E"), rgb("#1A1E2A")) if bad < .5 else (rgb("#7A2230"), rgb("#3A1420")); g.add_color_stop_rgba(0, *u, a); g.add_color_stop_rgba(1, *d, a); c.set_source(g); rounded(c, x - s / 2, y - s / 2, s, s, .07 * s); c.fill_preserve(); ink(c, WRONG if bad > .5 else "#8A92A8", a); c.set_line_width(.018 * s + .008); c.stroke()


def bar(c, x, y, w, h, color, a=1., tex=0.):
    """A horizontal bar from its left edge, y centre."""
    if w < .004: return
    k = rgb(color); g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(1, *(k * .72), a); c.set_source(g); rounded(c, x, y - h / 2, w, h, .07); c.fill()

def title(S, *lines, on="ti", y=.35, size=76): [S.say(s, 0, y - 1.15 * k, size, INK, on, weight="BOLD", z=26) for k, s in enumerate(lines)]; return S

def shade(c, a, x=0., y=0., w=12., h=3.4):
    """A soft dark cushion behind a title."""
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(w / 2, h / 2); g = cairo.RadialGradient(0, 0, .2, 0, 0, 1); g.add_color_stop_rgba(0, *rgb(BG), .94 * a); g.add_color_stop_rgba(.6, *rgb(BG), .8 * a); g.add_color_stop_rgba(1, *rgb(BG), 0); c.set_source(g); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()

def page(c, x, y, w, h, a=1.): rect(c, x - w / 2 + .1, y - h / 2 - .1, w, h, "#000000", .4 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a)

def print_lines(c, x, y, w, n, a=1., gap=.17, seed=3):
    r = np.random.default_rng(seed)
    for k in range(n): stroke(c, [(x, y - k * gap), (x + w * (.6 if k == n - 1 else r.uniform(.96, 1)), y - k * gap)], .035, "#9A9484", a)


# ---------------------------------------------------------------- this video's own pieces
D = np.load(DATA / "table.npz"); FAR, SAMPLE, GROUPS, GIANTS = D["far"].astype(float), D["sample"].astype(float), D["group"].astype(float), D["giants"].astype(float)
LOW, HIGH = -4.139, 17.102; GAP = (HIGH - LOW) / 15; MARKS = LOW + GAP * np.arange(16); BUSY = 3          # MARKS[3] = 0.109, where nearly everything lands
WARM, NIGHT = "#FFF3D6", "#0C0E15"
_glyph = {}
def _path(ch):
    if ch not in _glyph:
        t = label("0" + ch, 0, 0, 40, INK, "SEMIBOLD")[1]; z = label("0", 0, 0, 40, INK, "SEMIBOLD")[0]; k = 1 / z.height; b = label("0" + ch, 0, 0, 40, INK, "SEMIBOLD")[0].get_bottom()[1]; subs = [q for m in ([t] + list(t.submobjects)) if len(m.points) for q in m.get_subpaths()]; x0 = min(q[:, 0].min() for q in subs); x1 = max(q[:, 0].max() for q in subs)
        _glyph[ch] = ([(q - [x0, b, 0])[:, :2] * k for q in subs], (x1 - x0) * k)
    return _glyph[ch]
def num(c, s, x, y, h, color=INK, a=1., edge=0, step=None):
    """Digits with height h, baseline at y. step: fixed width for every sign, so that changing digits don't dance."""
    if a < .01: return
    w = [(step or 0) if step else (_path(q)[1] + .16 if q != " " else .5) for q in s]; total = sum(w) * h; x -= total * {0: .5, 1: 0., -1: 1.}[edge]; ink(c, color, a); c.new_path()
    for q, u in zip(s, w):
        if q != " ":
            P, g = _path(q); d = x + ((u - g) / 2 if step else 0) * h
            for p in P:
                c.move_to(d + p[0, 0] * h, y + p[0, 1] * h)
                for i in range(0, len(p) - 3, 4): c.curve_to(*[z for r in p[i + 1:i + 4] for z in (d + r[0] * h, y + r[1] * h)])
                c.close_path()
        x += u * h
    c.fill()

def dots(c, xs, ys, r, color, a=1.):
    """Many points of one colour in a single path."""
    ink(c, color, a); c.new_path()
    for x, y in zip(xs, ys): c.new_sub_path(); c.arc(x, y, r, 0, 6.3)
    c.fill()
def light(c, x, y, r=.12, color=WARM, a=1., halo=1.):
    glow(c, x, y, r * 4, color, .45 * a * halo); disc(c, x, y, r, color, a); disc(c, x, y, r * .55, "#FFFFFF", .8 * a)

def ruler(c, x0, x1, y, marks, h=.62, a=1., hot=None, tall=.62, dim=None, w=.05):
    """A bar of lit glass with its marks on the upper edge, y. marks: their places. hot: index of a mark that glows. dim: strength of each mark."""
    if a < .01: return
    m = .16; g = cairo.LinearGradient(0, y, 0, y - h); g.add_color_stop_rgba(0, *rgb("#7C8496"), .95 * a); g.add_color_stop_rgba(.18, *rgb("#454C5E"), .95 * a); g.add_color_stop_rgba(1, *rgb("#232836"), .95 * a); c.set_source(g); rounded(c, x0 - m, y - h, x1 - x0 + 2 * m, h, .09); c.fill_preserve(); ink(c, "#C9D1E4", .8 * a); c.set_line_width(.028); c.stroke()
    for i, q in enumerate(marks):
        if -7.6 < q < 7.6: stroke(c, [(q, y), (q, y - h * tall)], w, WARM if hot == i else INK, a * (1 if dim is None else dim[i]))
    if hot is not None: glow(c, marks[hot], y - .1, .9, WARM, .5 * a)

def bricks(c, x, y, n, w=1.0, h=.27, a=1., color=GOLD):
    """y: the ground. n may be a fraction."""
    for k in range(int(np.ceil(n))):
        q = min(1, n - k) * h; g = cairo.LinearGradient(0, y + k * h + q, 0, y + k * h); v = rgb(color); g.add_color_stop_rgba(0, *v, a); g.add_color_stop_rgba(1, *(v * .74), a); c.set_source(g); c.rectangle(x - w / 2, y + k * h + .02, w, max(q - .035, .01)); c.fill()

def switches(c, x, y, bits, s=.5, a=1., gap=.12, color=WARM):
    """Little switches in a row, x centre. bits: 0 to 1 each."""
    n = len(bits)
    for i, b in enumerate(bits):
        px = x + (i - (n - 1) / 2) * (s + gap); rounded(c, px - s / 2, y - s * .85, s, s * 1.7, s * .22); ink(c, "#1B1F2B", a); c.fill_preserve(); ink(c, mix(rgb("#59617A"), rgb(color), b), a); c.set_line_width(.045 * s / .5); c.stroke()
        yy = y + s * (-.38 + .76 * b); rounded(c, px - s * .32, yy - s * .32, s * .64, s * .64, s * .14); ink(c, mix(rgb("#59617A"), rgb(color), b), a); c.fill(); b > .5 and glow(c, px, yy, s * 1.0, color, .35 * a)

class Table:
    """The table as a picture. lit: 1 as released, 0 gone. left: how brightly the 555 that landed elsewhere show."""
    def __init__(self):
        p = D["picture"].astype(np.float32) / 255; b = np.zeros((*p.shape, 4), np.uint8); v = np.clip(p * 1.75 - .12, 0, 1) ** 1.1; col = rgb("#FFF3D6")[::-1]; b[..., :3] = (v[..., None] * col * 255); b[..., 3] = 255; self.b = b; self.s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, p.shape[1], p.shape[0]); self.n = p.shape
        e = D["elsewhere"]; self.e = np.column_stack([e[:, 0] / 3072, e[:, 1] / 768]); self.dark = D["dark"]
    def draw(self, c, x, y, w, h, a=1., lit=1., left=0., dark=0., t=0., upto=1.):
        c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); ink(c, "#07080C", a); c.paint()
        if lit > .01: c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / self.n[1], -h / self.n[0]); q = cairo.SurfacePattern(self.s); q.set_filter(cairo.FILTER_GOOD); c.set_source(q); c.paint_with_alpha(float(np.clip(a * lit * (.9 + .1 * np.sin(t * 1.7)), 0, 1))); c.restore()
        if dark > .01:
            for col, g in self.dark: rect(c, x - w / 2 + g / 96 * w, y + h / 2 - (col + .5) / 768 * h - .02, w / 96, .04, "#07080C", dark * a)
        if left > .01:
            m = int(len(self.e) * upto); X, Y = x - w / 2 + self.e[:m, 0] * w, y + h / 2 - self.e[:m, 1] * h; dots(c, X, Y, .075, GOLD, .16 * left * a); dots(c, X, Y, .026, WARM, left * a)
        c.restore(); ink(c, "#8A92A8", a); c.set_line_width(.03); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()

QUOTE = ("She poured water from the bottle into the cup", "until the cup was")
def quote(S, y=2.6, size=44, on=None): S.say(QUOTE[0], 0, y, size, SOFT, on); S.say(QUOTE[1], 0, y - .72, size, SOFT, on); return S
def typing(S, s, x, y, size, key, a, b, color=INK, edge=1, weight="BOLD"):
    """A line that types itself while the tracker `key` runs from a to b."""
    return S.say(lambda: s[:max(1, int(round(len(s) * np.clip((S[key] - a) / (b - a), 0, 1))))].rstrip() or s[0], x, y, size, color, lambda: float(S[key] > a), edge, weight)
