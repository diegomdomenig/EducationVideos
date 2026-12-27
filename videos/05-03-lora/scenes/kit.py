"""Pieces shared by the scenes of 5.3. The scene class, the painting helpers and Shot are the ones of 4.5 and 4.6.

    tower, grain         the two files: GPT-3 as a tower of 96 floors, and the small file as a gold cube
    frozen, sheet        a table of GPT-3 under frost, and the sheet of changes in front of it, painted from pairs
    edges                the gold column and row that make a sheet
    board                the multiplication table with its edges
    PAIRS                four made-up pairs, a column and a row each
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
    T, sid, texts = {}, "", ()
    def setup(self):
        """Make every digit, and every text that grows or counts, once at the start: the machines that draw this have no font and need the shapes."""
        super().setup(); [_path(ch) for ch in "0123456789-.,"]; [label(s, 0, 0, z, col, w) for some, z, col, w in self.texts for s in some]
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def at(self, line, s=0.): self.until(self.T[line] + s)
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

# ---------------------------------------------------------------- this video's own pieces
WARM = "#FFF3D6"; ICE = "#DCE6F5"; N = 192; CITE = "Hu et al. 2021, LoRA"
_r = np.random.default_rng(11)
def _wave(sharp):
    v = gaussian_filter(_r.normal(size=N), sharp, mode="wrap"); return v / np.abs(v).max()
PAIRS = [(_wave(q), _wave(w)) for q, w in ((5, 6), (3.5, 9), (8, 3.5), (3, 3))]; _amp = (1., .8, .8, .7)
def change(ks): return sum(k * a * np.outer(p, q) for k, a, (p, q) in zip(ks, _amp, PAIRS) if k > 0) if any(k > 0 for k in ks) else np.zeros((N, N))

def image(c, rgba, x, y, w, h, a=1., smooth=False):
    """A small picture (straight colour, 0 to 1), stretched to w by h, x and y its centre."""
    if a < .01: return
    p = np.clip(rgba, 0, 1); n, m = p.shape[:2]; b = np.empty((n, m, 4), np.uint8); al = p[..., 3:]; b[..., :3] = (p[..., 2::-1] * al * 255); b[..., 3:] = al * 255; b = np.ascontiguousarray(b)
    s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, m, n); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / m, -h / n); q = cairo.SurfacePattern(s); q.set_filter(cairo.FILTER_GOOD if smooth else cairo.FILTER_NEAREST); c.set_source(q); c.paint_with_alpha(float(min(a, 1))); c.restore()

_g = rgb(GOLD); _w = rgb("#EDF1FA")
def tint(M, k=1.15):
    """Gold for up, white for down, clear for nothing."""
    o = np.empty((*M.shape, 4)); up = (M > 0)[..., None]; o[..., :3] = np.where(up, _g, _w * .92); o[..., 3] = np.clip(np.abs(M) * k, 0, 1) ** .8 * np.where(M > 0, 1., .72); return o

_ice = np.random.default_rng(3).normal(size=(N, N)); _ice = gaussian_filter(_ice, .35); _ice = np.clip(.5 + .28 * _ice / _ice.std(), .05, 1)
def frozen(c, x, y, w, a=1., t=0., frost=1.):
    """A real-looking table of weights, dim, under a thin layer of ice. The pattern is made up."""
    if a < .01: return
    o = np.empty((N, N, 4)); o[..., :3] = _ice[..., None] * rgb("#7D879E") * .74 + .03; o[..., 3] = 1; image(c, o, x, y, w, w, a)
    if frost > .01:
        for k in range(3): u = ((t * .05 + k / 3) % 1) * 2.6 - .8; c.save(); c.rectangle(x - w / 2, y - w / 2, w, w); c.clip(); g = cairo.LinearGradient(x - w / 2 + u * w, y + w / 2, x - w / 2 + (u + .28) * w, y - w / 2 * .2); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, *rgb(ICE), .13 * a * frost); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint(); c.restore()
    ink(c, ICE, .75 * a); c.set_line_width(.035); c.rectangle(x - w / 2, y - w / 2, w, w); c.stroke()

def sheet(c, x, y, w, M, a=1., upto=1., back=.55, rim=True):
    """The sheet of changes. upto: how far the light has swept, from the top left corner."""
    if a < .01 or upto < .005: return
    o = tint(M); n = len(M); i = (np.arange(n) + .5) / n; d = np.maximum(i[:, None], i[None, :]); f = np.clip((upto * 1.06 - d) / .05, 0, 1); hot = np.exp(-((upto * 1.06 - d) / .03) ** 2) * (upto < .995); o[..., 3] = np.clip(o[..., 3] * f + .8 * hot, 0, 1); o[..., :3] += hot[..., None] * .4
    if back > .01: q = min(1., upto * 1.03) * w; rect(c, x - w / 2, y + w / 2 - q, q, q, "#0B0D13", back * a)
    image(c, o, x, y, w, w, a)
    if rim: ink(c, GOLD, .8 * a * min(1, upto * 1.2)); c.set_line_width(.03); c.rectangle(x - w / 2, y - w / 2, w, w); c.stroke()

def strip(c, x, y, w, h, v, a=1., gold=True):
    """One column or row of numbers, x and y its centre."""
    if a < .01: return
    o = tint(v[:, None] if h > w else v[None, :], 1.3); o[..., :3] = o[..., :3] * o[..., 3:] + rgb("#2A2618") * (1 - o[..., 3:]); o[..., 3] = 1; image(c, o, x, y, w, h, a); ink(c, GOLD, a); c.set_line_width(.028); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()
def edges(c, x, y, w, k=0, a=1., off=0., gap=.13, thick=.24, slot=0):
    """Pair number k beside the sheet at x, y: its column at the left, its row on top. slot: how far out."""
    p, q = PAIRS[k]; d = w / 2 + gap + thick / 2 + slot * (thick + .07) + off
    if a > .01: glow(c, x - d, y, .5, GOLD, .10 * a)
    strip(c, x - d, y, thick, w, p, a); strip(c, x, y + d, w, thick, q, a)

_fl = np.random.default_rng(8).random((96, 40)); _fl = .16 + .62 * _fl ** 2.2
def tower(c, x, y, w, h, a=1., t=0., lit=0., gold=0., floors=96, busy=1.):
    """GPT-3: 96 floors, one per block. x centre, y the ground. gold: how far up the queries' and values' tables glow, 0 to 1."""
    if a < .01: return
    f = _fl[:floors] * (1 + .25 * busy * np.sin(t * 1.3 + _fl[:floors] * 60)) + .12 * lit; o = np.empty((floors, 40, 4)); o[..., :3] = f[..., None] * rgb("#D5DDEE"); o[..., 3] = 1
    if gold > .01: g = np.clip(gold * floors * 1.05 - np.arange(floors)[::-1], 0, 1); o[:, 8:14, :3] += (rgb(GOLD) - o[:, 8:14, :3]) * g[:, None, None] * .95; o[:, 26:32, :3] += (rgb(GOLD) - o[:, 26:32, :3]) * g[:, None, None] * .95
    q = .16 * w; c.move_to(x + w / 2, y); c.line_to(x + w / 2 + q, y + q * .55); c.line_to(x + w / 2 + q, y + h + q * .55); c.line_to(x + w / 2, y + h); c.close_path(); ink(c, "#232938", a); c.fill()
    c.move_to(x - w / 2, y + h); c.line_to(x - w / 2 + q, y + h + q * .55); c.line_to(x + w / 2 + q, y + h + q * .55); c.line_to(x + w / 2, y + h); c.close_path(); ink(c, "#59627A", a); c.fill()
    image(c, o, x, y + h / 2, w, h, a); per = h / floors
    if per > .035:
        ink(c, "#0B0D13", .75 * a); c.set_line_width(max(.012, per * .16))
        for k in range(floors + 1): c.move_to(x - w / 2, y + k * per); c.line_to(x + w / 2, y + k * per)
        c.stroke()
    ink(c, "#AEB8CE", .8 * a); c.set_line_width(min(.03, .012 * w)); c.rectangle(x - w / 2, y, w, h); c.stroke()

def grain(c, x, y, s, a=1., t=0., halo=1.):
    """The small file: a gold cube, x and y its middle, s its size."""
    if a < .01: return
    if halo > .01: glow(c, x, y, s * 2.6 * (1 + .05 * np.sin(t * 2)), GOLD, .42 * a * halo)
    h, u = s * .5, s * .29; P = lambda *p: [(c.move_to if i == 0 else c.line_to)(x + q[0], y + q[1]) for i, q in enumerate(p)]
    for pts, col in ((((-h, u), (0, 0), (0, -2 * u), (-h, -u)), "#D9B95C"), (((h, u), (0, 0), (0, -2 * u), (h, -u)), "#A98A3B"), (((-h, u), (0, 2 * u), (h, u), (0, 0)), "#FFF0B4")): P(*pts); c.close_path(); ink(c, col, a); c.fill_preserve(); ink(c, "#FFF8DC", .55 * a); c.set_line_width(.02 * min(s, 1.5)); c.stroke()

_wall = np.random.default_rng(4).random((8, 24)); _pat = [change(k) for k in ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 1), (0, 1, 1, 1), (1, 0, 1, 1))]; _pat = [np.array([[m[i:i + 16, j:j + 16].mean() for j in range(0, N, 16)] for i in range(0, N, 16)]) for m in _pat]
def prefixes(s): return sorted({s[:n].rstrip() for n in range(1, len(s) + 1)} - {""})

def tables(c, a=1., gold=0., t=0., y=.22, w=13.6, h=6.95):
    """The 192 tables for queries and values, two in each of 96 blocks. gold: how many of them have their sheet, 0 to 1."""
    dx, dy = w / 24, h / 8; s = min(dx, dy) * .84
    for r in range(8):
        for q in range(24):
            X, Y = -w / 2 + (q + .5) * dx, y + h / 2 - (r + .5) * dy; rect(c, X - s / 2, Y - s / 2 * 1.3, s, s * 1.3, "#39415A", a * (.42 + .3 * _wall[r, q] + .42 * max(0., np.sin(t * 1.4 + 40 * _wall[r, q])) ** 6)); g = np.clip(gold * 1.35 - .35 * (q + r * .6) / 28, 0, 1); g = np.clip(gold * 30 - (q + r * .8), 0, 1)
            if g > .01: rect(c, X - s / 2, Y - s / 2 * 1.3, s, s * 1.3, "#12100A", .8 * a * g); image(c, tint(_pat[(r * 5 + q * 3) % 6], 2.2), X, Y, s, s * 1.3, a * g)
            ink(c, GOLD if g > .5 else "#7C86A0", .8 * a); c.set_line_width(.022); c.rectangle(X - s / 2, Y - s / 2 * 1.3, s, s * 1.3); c.stroke()

def board(c, col, row, x=.35, y=-.3, dx=1.12, dy=.62, a=1., cells=1., lines=1., known=None, hot=None, big=.27, edge=1.):
    """A table made of one column and one row, with its numbers. cells: strength of the products (a number or 10 x 10). hot: (row, column, strength) of a crossing."""
    X = lambda j: x + (j - 4.5) * dx; Y = lambda i: y + (4.5 - i) * dy; cells = np.broadcast_to(np.asarray(cells, float), (10, 10)); top = 100.
    for i in range(10):
        for j in range(10):
            v = col[i] * row[j]; k = cells[i, j]; rounded(c, X(j) - dx * .46, Y(i) - dy * .44, dx * .92, dy * .88, .07); ink(c, "#171B26", a * lines); c.fill_preserve(); ink(c, "#343B4E", a * lines); c.set_line_width(.018); c.stroke()
            if k > .01: rounded(c, X(j) - dx * .46, Y(i) - dy * .44, dx * .92, dy * .88, .07); ink(c, GOLD if v >= 0 else "#EDF1FA", a * k * (.06 + .62 * min(1, abs(v) / top) ** .8)); c.fill(); s = f"{abs(v):.0f}"; m = "-" if v < -.5 else ""; num(c, m + s, X(j), Y(i) - big / 2, big, INK, a * k)
    for i in range(10):
        for (px, py), v in (((X(-1) - .12, Y(i)), col[i]), ((X(i), Y(-1) + .12), row[i])):
            rounded(c, px - dx * .44, py - dy * .44, dx * .88, dy * .88, .07); ink(c, "#4A3F1C", a * edge); c.fill_preserve(); ink(c, GOLD, a * edge); c.set_line_width(.035); c.stroke(); num(c, ("-" if v < -.5 else "") + f"{abs(v):.0f}", px, py - big * .55, big * 1.1, GOLD, a * edge)
    if hot:
        i, j, k = hot
        if k > .01:
            rounded(c, X(0) - dx * .48, Y(i) - dy * .47, (j + .5) * dx, dy * .94, .07); ink(c, GOLD, .42 * k * a); c.fill(); rounded(c, X(j) - dx * .48, Y(i) - dy * .47, dx * .96, (i + .94) * dy, .07); c.fill()
            rounded(c, X(j) - dx * .48, Y(i) - dy * .47, dx * .96, dy * .94, .07); ink(c, GOLD, k * a); c.set_line_width(.06); c.stroke()
