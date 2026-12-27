"""Pieces shared by the scenes of 9.1. The clock and `Painted` come from 5.1, the river from 8.1, and the hand has a file of its own, hand.py.

    World        the tower, the strip and what lies outside the frame, in one picture with a camera (cx, cy, z). See its docstring for the dials
    Word         a piece of text as ready-made letter shapes. Make it in construct() or as a constant, never while painting
    paint_tile   one tile of the strip: u user, m model, k marker, r a result (its `stamp` turns it from an ordinary tile into a slip of paper), s system
    program, calculator, record, window   what stands on the desk
Blue is only the river. Warm light is the hand and what it brings. Red is what's wrong, gold is surprise.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
from hand import hand, grip, smooth
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, LEAF, VIS, SYS, WARM, BROWN = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#F3E7CB", "#8FE0A6", "#8A93A8", "#FFCF87", "#1D1814"
rgb = lambda c: np.array(ManimColor(c).to_rgb()); clip = lambda x, a=0., b=1.: float(np.clip(x, a, b)); ease = lambda a, b, t: (lambda x: float(x * x * (3 - 2 * x)))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class S(TimedScene):
    """self.on("c1", "minus", 2) waits until the second "minus" of line c1 is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.3): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.3): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def swap(self, old, new, t=.55): self.out(*old, t=t * .5); [m.set(a=0) for m in new if isinstance(m, Painted)]; self.add(*[m for m in new if isinstance(m, Painted)]); self.play(*[m.to("a", 1) if isinstance(m, Painted) else FadeIn(m) for m in new], run_time=t * .5)
    def close(self, end, t=.35):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .24, height=t.height + .16, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return _under(words(s, 20, SOFT).move_to([-6.75, -3.70, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 20, SOFT).move_to([6.75, -3.70, 0], aligned_edge=RIGHT))
def big(s, x, y, size=80, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=36, color=INK, edge=None, fill=PANEL):
    t = label(s, x, y - .0036 * size, size, color, "BOLD"); return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0215 + .26, corner_radius=.14, stroke_color=edge or color, stroke_width=2.5, fill_color=fill, fill_opacity=.96).move_to([x, y, 0]), t).set_z_index(20)
def pop(m, s=1.12, t=.5): return m.animate(rate_func=there_and_back, run_time=t).scale(s)


# ---------------------------------------------------------------- painting
class Painted(ImageMobject):
    def __init__(self, fn, layer=-5, live=True, **v):
        v = {"a": 1.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, _rate=None, **k): return [self.to(a, b, **({"rate_func": _rate} if _rate else {})) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def tick(self, dt): pass
    def fresh(self, dt=0.):
        self.time += dt; self.tick(dt); now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not (self.live and self["a"] > .003): return self
        self.last = now; al = clip(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip(a))
def stroke(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004 or r < .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); [g.add_color_stop_rgba(t, *k, a * (1 - t) ** 2.2) for t in np.linspace(0, 1, 9)]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def box(c, x, y, w, h, r, color, a=1., edge=None, ew=.035):
    if a < .004 or w <= 0 or h <= 0: return
    r = min(r, w / 2, h / 2); c.new_sub_path(); X, Y = x - w / 2, y - h / 2
    for px, py, q in ((X + w - r, Y + r, -.5), (X + w - r, Y + h - r, 0), (X + r, Y + h - r, .5), (X + r, Y + r, 1)): c.arc(px, py, r, q * np.pi, (q + .5) * np.pi)
    c.close_path(); ink(c, color, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a); c.set_line_width(ew); c.stroke()
def halo(c, x, y, w, h, color, a=1., wide=.5):
    """Soft light round a box."""
    for j in range(16):
        q = (j + 1) / 16 * wide; box(c, x, y, w + 2 * q, h + 2 * q, .2 + q, color, .040 * a * (1 - j / 17))
def column(c, x, base, w, h, color=INK, a=1.):
    if h <= 0 or a < .01: return
    k = rgb(color); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgba(0, *(k * .86), a); g.add_color_stop_rgba(.3, *k, a); g.add_color_stop_rgba(1, *(k * .74), a); c.set_source(g); c.rectangle(x - w / 2, base, w, h); c.fill()


class Word:
    """Text as curves round its middle: w.draw(c, x, y, k). y is the middle of its capitals, so that words side by side share a baseline."""
    def __init__(self, s, size=54, color=INK, weight="BOLD"):
        m = label(s, 0, 0, size, color, weight); self.s, self.size, self.color = s, size, color; self.w = m.width; self.cap = size * .0100
        self.parts = [[p for p in q.get_subpaths()] for q in m.family_members_with_points()]
    def path(self, c, part):
        for p in part:
            c.move_to(*p[0][:2])
            for i in range(0, len(p) - 3, 4): c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2])
            c.close_path()
    def draw(self, c, x, y, k=1., a=1., color=None, only=None, left=False):
        if a < .01: return
        c.save(); c.translate(x + (self.w / 2 * k if left else 0), y - self.cap * k / 2); c.scale(k, k); ink(c, self.color if color is None else color, a); c.new_path()
        for i, q in enumerate(self.parts):
            if only is None or i in only: self.path(c, q)
        c.fill(); c.restore()


# ---------------------------------------------------------------- the river, from 8.1, with a clock of its own so that it can stand still
_r = np.random.default_rng(8); TEX = gaussian_filter(_r.normal(size=(768, 96)), (26, 2.0), mode="wrap"); TEX = (.65 * TEX / TEX.std() + .35 * (lambda q: q / q.std())(gaussian_filter(_r.normal(size=(768, 96)), (9, .9), mode="wrap"))); TEX = np.clip(.42 + .23 * TEX, 0, 1).astype(np.float32)
DEEP, WATER, LIGHT = (rgb(q).astype(np.float32) for q in ("#0B2A63", "#2F74E6", "#B9D7FF"))
def paste(c, a, x, y, w, h, o=1.):
    b = np.ascontiguousarray(a[..., [2, 1, 0, 3]]); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / a.shape[1], -h / a.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(0, 0, a.shape[1], a.shape[0]); c.clip(); c.paint_with_alpha(clip(o)); c.restore()
def water(c, px, phase, x, w, y0, y1, a=1., bright=1., lit=None):
    """The river between y0 and y1. lit: a height at which a light is climbing."""
    z = px / 3; soft = .16; pad = .2; W, H = max(6, int((w + 2 * pad) * z)), max(4, int((y1 - y0) * z)); d = (np.arange(W) + .5) / z - w / 2 - pad; y = y1 - (np.arange(H) + .5) / z
    fy = (y - phase) * 46; i0 = np.floor(fy).astype(int); fr = (fy - i0)[:, None]; cx = d * 13; j0 = np.floor(cx).astype(int); cf = (cx - j0)[None]; T = lambda i, j: TEX[i[:, None] % 768, j[None] % 96]
    q = (T(i0, j0) * (1 - fr) + T(i0 + 1, j0) * fr) * (1 - cf) + (T(i0, j0 + 1) * (1 - fr) + T(i0 + 1, j0 + 1) * fr) * cf; u = np.clip(np.abs(d) / (w / 2), 0, 1); q = (q * (.62 + .38 * (1 - u ** 3))[None])[..., None]
    col = (DEEP + (WATER - DEEP) * np.clip(q * 1.45, 0, 1) + (LIGHT - WATER) * np.clip(q - .66, 0, 1) * 1.5) * bright
    if lit is not None: col = col + (LIGHT - col) * (.85 * np.exp(-((y - lit) / .34) ** 2))[:, None, None]
    al = np.where(np.abs(d) < w / 2, 1., .30 * np.exp(-(np.abs(d) - w / 2) / (soft * .5)))[None, :, None] * np.ones((H, 1, 1)); out = np.empty((H, W, 4), np.uint8); out[..., :3] = np.clip(col, 0, 1) * al * 255; out[..., 3:] = al * 255
    paste(c, out, x, (y0 + y1) / 2, w + 2 * pad, y1 - y0, a)


_t = np.random.default_rng(4); SPARK = _t.random((700, 4))
def tower(c, px, phase, x, foot, w, h, a=1., pulse=None, bright=1., floors=6):
    """The model from outside: floors with a river through the middle. pulse 0..1: a light climbs from the foot to the roof."""
    if a < .01: return
    gap = .07; fh = h / floors; rw = min(.26 * w, 1.15); lit = None if pulse is None else foot + pulse * h; glow(c, x, foot + h / 2, .75 * h, "#33415F", .35 * a)
    for i in range(floors):
        y = foot + fh * (i + .5); near = 0. if lit is None else float(np.exp(-((y - lit) / (.8 * fh)) ** 2)); edge = mix(rgb(EDGE), rgb(INK), .55 * near); box(c, x, y, w, fh - gap, .13, rgb("#1A1F2D") * (1 + .5 * near), a, edge, .03)
        for j in range(54):                                                                         # small lights on both sides of the river
            u, v, s, q = SPARK[i * 54 + j]; side = -1 if j % 2 else 1; X = x + side * (rw / 2 + .22 + u * (w / 2 - rw / 2 - .42)); Y = y + (v - .5) * (fh - .34); on = (.10 + .16 * (.5 + .5 * np.sin(phase * (2 + 3 * s) + 9 * q)) + .75 * near * (q > .45)) * a; disc(c, X, Y, .045, "#DCE3F2", on)
    water(c, px, phase, x, rw, foot, foot + h, a, bright, lit)


# ---------------------------------------------------------------- tiles
KIND = dict(u=(VIS, "#16291F"), m=(INK, PANEL), k=(SOFT, "#363D50"), s=(SYS, "#20242F"), x=(INK, PANEL), r=(INK, PANEL)); TH = 1.62; GAP = .13
class Tile:
    def __init__(self, s, kind="m", size=54, h=TH):
        self.s, self.kind, self.h = s, kind, h; self.text = Word(s, size); self.w = max(self.text.w + .56, .92)
def paper(c, x, y, w, h, tilt, a=1., wave=.030):
    """A slip of paper with a stamped edge, slightly crooked."""
    c.save(); c.translate(x, y); c.rotate(tilt)
    def line(d):
        n = max(3, int(w / .17)); k = max(3, int(h / .17)); P = []
        for (x0, y0), (x1, y1), m in (((-w / 2, h / 2), (w / 2, h / 2), n), ((w / 2, h / 2), (w / 2, -h / 2), k), ((w / 2, -h / 2), (-w / 2, -h / 2), n), ((-w / 2, -h / 2), (-w / 2, h / 2), k)):
            t = np.linspace(0, 1, m * 8, endpoint=False); b = -wave * 2 * np.abs(np.sin(np.pi * m * t)); nx, ny = (y1 - y0) / np.hypot(x1 - x0, y1 - y0), -(x1 - x0) / np.hypot(x1 - x0, y1 - y0); P += list(zip(x0 + (x1 - x0) * t - nx * b - nx * wave, y0 + (y1 - y0) * t - ny * b - ny * wave))
        c.move_to(P[0][0] + d, P[0][1] - d); [c.line_to(p + d, q - d) for p, q in P[1:]]; c.close_path()
    line(.07); ink(c, "#000000", .4 * a); c.fill(); line(0); g = cairo.LinearGradient(0, h / 2, 0, -h / 2); g.add_color_stop_rgba(0, *rgb("#FFF6E0"), a); g.add_color_stop_rgba(1, *rgb("#EED9AE"), a); c.set_source(g); c.fill(); c.restore()
def paint_tile(c, t, x, y, k=1., a=1., stamp=0., lit=0., wrong=0., bad=()):
    """k: size. stamp: how much a result looks like a slip of paper. lit: warm light. wrong: turns the letters `bad` red."""
    if a < .01 or k < .02 or abs(x) > 60: return
    e, f = KIND[t.kind]; w, h = t.w * k, t.h * k
    if lit > .01: halo(c, x, y, w, h, WARM, lit * a, .42)
    q = stamp if t.kind == "r" else 0.
    if q < .99: box(c, x, y, w, h, .16 * k, mix(rgb(f), rgb("#5B4526"), .55 * lit) if lit else f, a * (1 - q), mix(rgb(e), rgb(WARM), lit) if lit else e, .04 * k); t.text.draw(c, x, y, k, a * (1 - q))
    if q > .01: paper(c, x, y, w * 1.02, h * 1.02, -.045, a * q); c.save(); c.translate(x, y); c.rotate(-.045); t.text.draw(c, 0, 0, k, a * q, "#33240F"); c.restore()
    if wrong > .01: t.text.draw(c, x, y, k, a * wrong, WRONG, bad)


def tiles(s, kind="m", size=54): return [Tile(w, kind, size) for w in s.split("|")]
def ask(*what, size=54): return [Tile("ask", "k", size), *[Tile(w, "m", size) for w in what], Tile("over", "k", size)]


# ---------------------------------------------------------------- the desk
def program(m, c, x, y, now=-1., a=1., gone=0., k=1.):
    """Five lines, 6 wide and 4.8 high. now: which one is lit (0 to 4). gone: crosses out the second one. k: size."""
    if k != 1.: c.save(); c.translate(x, y); c.scale(k, k); program(m, c, 0., 0., now, a, gone); c.restore(); return
    box(c, x + .1, y - .1, 6., 4.8, .2, "#000000", .35 * a); box(c, x, y, 6., 4.8, .2, "#15181F", a, WARM, .04)
    for i, w in enumerate(LINES):
        Y = y + 1.78 - .89 * i; on = clip(2.6 - abs(now - i) * 4)
        if on > .01: box(c, x, Y, 5.6, .80, .12, WARM, .92 * on * a)
        w.draw(c, x - 2.6, Y, 1., a * (1 - .55 * gone * (i == 1)), "#2B1D0A" if on > .5 else INK, left=True)
        if i == 1 and gone > .01: stroke(c, [(x - 2.7, Y), (x - 2.7 + (w.w + .2) * gone, Y)], .09, WRONG, a)
def calculator(c, x, y, k=1., shown=None, a=1., press=0., color=INK):
    """3.9 wide and 4.8 high. shown: a Word for its display."""
    c.save(); c.translate(x, y); c.scale(k, k); box(c, .1, -.1, 3.9, 4.8, .32, "#000000", .35 * a); box(c, 0, 0, 3.9, 4.8, .32, "#39332C", a, "#8C7C67", .04); box(c, 0, 1.55, 3.4, 1.15, .12, "#C9D6B4", a)
    if shown is not None: q = min(1., 3.1 / max(shown.w, .1)); shown.draw(c, 1.55 - shown.w * q / 2, 1.55, q, a, "#1D2A14" if color is INK else color)
    for i in range(4):
        for j in range(4): on = clip(1 - abs(((press * 16) % 16) - (i * 4 + j))) if 0 < press < 1 else 0.; box(c, -1.32 + .88 * j, .50 - .74 * i, .72, .56, .10, mix(rgb("#6B6152" if j < 3 else "#A5793D"), rgb("#FFF0CF"), on), a)
    c.restore()
def record(c, x, y, w, h, rows, n=9., a=1., curl=1.):
    """A roll of paper that keeps a list of what the hand has done. rows: Words. n: how many of them are printed."""
    rect(c, x + .1, y - .1, w, h, "#000000", .35 * a); g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); g.add_color_stop_rgba(0, *rgb("#CDBB93"), a); g.add_color_stop_rgba(.10, *rgb("#FBF1D9"), a); g.add_color_stop_rgba(1, *rgb("#EADBB8"), a); c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
    for i, r in enumerate(rows): r.draw(c, x - w / 2 + .35, y + h / 2 - .75 - .95 * i, 1., a * clip(n - i), left=True)
    box(c, x, y + h / 2, w + .5, .42, .2, "#7A6A50", a, "#B7A27C", .03)
_rain = np.random.default_rng(2).random((230, 4))
def rainy(c, x, y, w, h, time, a=1., frame=.17):
    """A window with rain behind it."""
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); g.add_color_stop_rgba(0, *rgb("#2C333D"), a); g.add_color_stop_rgba(.72, *rgb("#5E6873"), a); g.add_color_stop_rgba(1, *rgb("#3A4046"), a); c.set_source(g); c.paint()
    for i in range(9): u = _rain[i]; bw = w * (.07 + .09 * u[0]); bh = h * (.16 + .30 * u[1]); X = x - w / 2 + w * (i + .5) / 9; rect(c, X, y - h / 2 + bh / 2, bw, bh, "#262B33", a); [rect(c, X + (j - .5) * bw * .4, y - h / 2 + bh * (.3 + .2 * r), bw * .16, bh * .07, "#FFD48A", .75 * a) for j in range(2) for r in range(3) if (i * 7 + j * 3 + r) % 4]
    for u, v, s, q in _rain: X = x - w / 2 + ((u - .06 * time * s) % 1) * w; Y = y + h / 2 - ((v + time * (.55 + .5 * s)) % 1) * h * 1.1; stroke(c, [(X, Y), (X - .05, Y - .30 * (.6 + s))], .022, "#DDE6F0", (.25 + .45 * q) * a)
    c.restore(); ink(c, "#A98757", a); c.set_line_width(frame); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke(); stroke(c, [(x, y - h / 2), (x, y + h / 2)], frame * .6, "#A98757", a); stroke(c, [(x - w / 2, y), (x + w / 2, y)], frame * .6, "#A98757", a)
def bow(c, x, y, s, a=1.):
    """A neat bow of white ribbon."""
    for q in (-1, 1): c.move_to(x, y); c.curve_to(x + q * .5 * s, y + .75 * s, x + q * 1.35 * s, y + .55 * s, x + q * 1.15 * s, y); c.curve_to(x + q * 1.3 * s, y - .5 * s, x + q * .5 * s, y - .45 * s, x, y); ink(c, "#E9EDF5", a); c.fill_preserve(); ink(c, "#8E97A8", a); c.set_line_width(.035); c.stroke(); stroke(c, [(x, y), (x + q * .35 * s, y - .6 * s), (x + q * .7 * s, y - 1.25 * s)], .17 * s, "#D3DAE6", a)
    box(c, x, y, .42 * s, .40 * s, .1, "#F7F9FC", a, "#8E97A8", .03)


LINES = [Word(s, 41) for s in ("let the model write", "stop at “over”", "do what it asks", "add the result", "go on")]
FRONT, OUTSIDE = (15.5, -5.0), (19.6, -8.4)          # where the arm comes from, seen from inside the frame and from the desk
CLOSE = dict(cx=10.28, cy=0., z=.83, pan=2.6, tx=2.6)               # the view of the desk: frame and strip move over, so that the camera can come nearer
STRIP, XE = -1.98, 3.5                               # the height of the strip, and where its written end stays


class World(Painted):
    """tiles: a list of Tile. res: the number of the tile that the hand brings.
    n: how many tiles are written; the model's come out of the tower's roof. grip 0..1: one visit of the hand, which lays down tile `res`; touch 0..1: one visit in which it only touches the request.
    flow: 1 the river runs, 0 it stands still. span: light on the request (tiles `req`). stamp: how much the result looks like paper. wrong: red digits.
    fold: 0 strip, 1 the tiles in `rows`, large, without the tower. seek: a light on tile number seek - 1, for the puzzle. blink: an empty tile at the end.
    cx, cy, z: the camera. out: light on the desk. hx, hy, ha: a hand held at a point of the desk or strip. pose: 0 press, 1 open palm. bx, by: where the arm comes from."""
    def __init__(self, tiles, res=None, req=(), rows=(), bad=(), desk=None, front=None, layer=-5, pitch=2.32, most=1.18, **v):
        self.tiles, self.res, self.req, self.rows, self.bad, self.desk, self.front, self.pitch, self.most = tiles, res, req, rows, bad, desk, front, pitch, most; self.phase = 0.; self.L = np.r_[0, np.cumsum([t.w + GAP for t in tiles])]
        super().__init__(World.paint, layer=layer, **(dict(n=0., grip=0., touch=0., flow=1., span=0., stamp=1., wrong=0., fold=0., seek=0., look=0., blink=0., pan=0., tw=1., tx=0., strip=1., cx=0., cy=0., z=1., out=0., hx=3., hy=-2., ha=0., pose=0., heat=1., bx=FRONT[0], by=FRONT[1], now=-1., press=0., show=0., line=0., gone=0., gx=-99., gy=0., pale=1.) | v))
    def tick(self, dt): self.phase += dt * .8 * self["flow"]
    def slide(self, v):
        n = v["n"] + (smooth(0, .3, v["grip"]) if v["grip"] > 0 else 0) + .9 * clip(v["blink"]); n = clip(n, 0, len(self.tiles)); i = int(n); f = ease(0, .8, n - i); e = self.L[i] + (self.L[min(i + 1, len(self.tiles))] - self.L[i]) * f; return min(-6.5, XE - e) + v["pan"]
    def place(self, i, v):
        """Middle and size of tile i."""
        t = self.tiles[i]; x, y, k = self.slide(v) + self.L[i] + t.w / 2, STRIP, 1.
        if v["fold"] > .001 and self.rows:
            for r, row in enumerate(self.rows):
                if i in row:
                    tot = sum(self.tiles[j].w + GAP for j in row) - GAP; K = min(self.most, 13. / tot); X = -tot * K / 2 + sum(self.tiles[j].w + GAP for j in row if j < i) * K + t.w * K / 2; Y = ((len(self.rows) - 1) / 2 - r) * self.pitch; f = ease(0, 1, v["fold"]); return x + (X - x) * f, y + (Y - y) * f, 1 + (K - 1) * f, 1.
            return x, y, k, 1 - v["fold"]
        return x, y, k, 1.
    def spot(self, i, right=.5):
        """A point on tile i for the fingertips, in this moment."""
        v = {k: t.get_value() for k, t in self.v.items()}; x, y, k, _ = self.place(i, v); return x + (right - .5) * self.tiles[i].w * k, y
    def paint(self, c, v):
        c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); px = self.px * v["z"]; far = v["z"] < .999 or abs(v["cx"]) > .001
        if far: rect(c, v["cx"], v["cy"], 40, 30, BROWN); [glow(c, 13, 1, 9, "#5B4327", .55 * v["out"])]; c.save(); c.rectangle(-7.11, -4, 14.22, 8); c.clip(); rect(c, 0, 0, 14.22, 8, BG)
        n = v["n"]; i = min(int(n), len(self.tiles)); f = n - i; new = self.tiles[i] if i < len(self.tiles) and f > 0 else None; own = new is not None and new.kind in "mkx"; up = 1 - v["fold"]
        tower(c, px, self.phase, v["tx"], -.92, 8.4, 4.55, v["tw"] * up, f / .55 if own and f < .6 else None, .55 + .45 * v["flow"])
        if v["strip"] * up > .01: rect(c, 0, STRIP, 14.6, TH + .42, DARK, v["strip"] * up); [stroke(c, [(-7.3, STRIP + s * (TH / 2 + .21)), (7.3, STRIP + s * (TH / 2 + .21))], .025, EDGE, v["strip"] * up) for s in (-1, 1)]
        for r in range(len(self.rows) if v["fold"] > .01 else 0): y = ((len(self.rows) - 1) / 2 - r) * self.pitch; h = (TH + .30) * self.most; rect(c, 0, y, 14.6, h, DARK, v["fold"]); [stroke(c, [(-7.3, y + q * h / 2), (7.3, y + q * h / 2)], .025, EDGE, v["fold"]) for q in (-1, 1)]
        if v["span"] > .01 and self.req:
            a, b = self.place(self.req[0], v), self.place(self.req[-1], v)
            if v["fold"] < .01: x0, x1 = a[0] - self.tiles[self.req[0]].w / 2, b[0] + self.tiles[self.req[-1]].w / 2; halo(c, (x0 + x1) / 2, STRIP, x1 - x0 + .1, TH + .1, WARM, 1.2 * v["span"], .55)
        for j in range(i):
            x, y, k, a = self.place(j, v)
            if abs(x) < 7.2 + self.tiles[j].w: paint_tile(c, self.tiles[j], x, y, k, a * v["strip"], v["stamp"], max(v["span"] * (j in self.req), v["look"] * clip(1 - abs(v["seek"] - 1 - j) * 1.3)), v["wrong"] if self.tiles[j].kind == "x" else 0., self.bad)
        if new is not None:
            x, y, k, _ = self.place(i, v)
            if own and v["tw"] > .5: g = ease(.45, 1., f); a = ease(.45, .58, f); q = np.sin(np.pi * g); X, Y = mix(v["tx"], x, g ** 1.2), mix(3.55, y, g ** 1.9) + .25 * q; paint_tile(c, new, X, Y, (.45 + .55 * g) * k, a, v["stamp"])
            else: g = ease(0, .7, f); paint_tile(c, new, x, y - .5 * (1 - g), k, g, v["stamp"])
        if v["blink"] > .01 and i < len(self.tiles): x, y, k, _ = self.place(i, v); w = self.tiles[i].w; box(c, x, y, w, TH, .16, DARK, v["blink"], WARM if self.tiles[i].kind == "r" else INK, .05); rect(c, x - w / 2 + .35, y, .07, .85, INK, v["blink"] * (np.sin(self.time * 6) > -.2))
        arms, carried = [], None; base = (v["bx"], v["by"]); pose = ("press", "open", clip(v["pose"]))
        if 0 < v["touch"] < 1 and self.req:
            w, l = grip(v["touch"]); x, y, *_ = self.place(self.req[len(self.req) // 2], v); aim = np.array([x + .3, y - .1 + .35 * l]); arms.append((np.array(base) + (aim - base) * (.42 + .58 * w), "press", 1.)); glow(c, x, y, 2.6, WARM, .30 * w * (1 - l))
        if 0 < v["grip"] < 1 and self.res is not None:
            t = self.tiles[self.res]; w, l = grip(v["grip"]); x, y, k, _ = self.place(self.res, v); aim = np.array([x + .30 * t.w, y - .22 + .45 * l]); laid = v["grip"] > .42; out = np.array(base) + (aim - base) * .42; from_ = np.array([v["gx"], v["gy"]]) if v["gx"] > -90 and not laid else out; at = from_ + (aim - from_) * w; hit = clip(1 - abs(v["grip"] - .45) / .10)
            if hit > 0: halo(c, x, y, t.w, TH, "#FFE9BE", 1.6 * hit, .8)
            if laid: paint_tile(c, t, x, y, k * (1 - .05 * hit), 1., v["stamp"])
            else: carried = (t, at[0] - .30 * t.w, at[1] + .22, k * (1 + .10 * l), 1., v["stamp"])
            arms.append((at, "press", 1.))
        if far:
            c.restore()
            for j in range(5): ink(c, WARM, .10 * v["out"]); c.set_line_width(.08 + .16 * j); c.rectangle(-7.11, -4, 14.22, 8); c.stroke()
            ink(c, "#FFE4B5", .95); c.set_line_width(.07); c.rectangle(-7.11, -4, 14.22, 8); c.stroke()
            if self.desk: self.desk(self, c, v)
        if v["ha"] > .01: arms.append((np.array([v["hx"], v["hy"]]), pose, v["ha"]))
        if carried: paint_tile(c, *carried)                              # above the desk, so that the edge of the frame doesn't cut it
        for at, p, a in arms: hand(c, px, at, base, p, a, heat=v["heat"], palm=clip(v["pose"]) if not isinstance(p, str) else 0., arm=9. if far else 6.)
        if self.front: self.front(self, c, v)


# the sum of the film: 0-5 question, 6-10 "I'll work it out.", 11 ask, 12 calculator, 13-15 the sum, 16 over, 17 the result, 18-20 the answer
SUM = lambda last="1743754", kind="r": tiles("What|is|4817|×|362|?", "u") + tiles("I'll|work|it|out|.") + ask("calculator", "4817", "×", "362") + [Tile(last, kind)] + tiles("It's|" + ("1,743,754" if kind == "r" else "1,742,354") + "|.", "m" if kind == "r" else "m")
REQ = range(11, 17); RES = 17; ROWS = [range(6, 13), range(13, 18), range(18, 21)]
