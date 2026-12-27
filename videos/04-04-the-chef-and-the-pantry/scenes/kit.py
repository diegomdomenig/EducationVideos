"""Pieces shared by the scenes of 4.4. Every moving picture is one painted image whose numbers are ValueTrackers: m["busy"], m.to("busy", 1), m.set(busy=1).

    Canvas      the painted image. Scenes subclass it and fill in draw(g, v, t), using the painters below on the pen g
    Pen         cairo lines and shapes, plus tiles() for grids and dots() for thousands of points, plus a soft lamp layer
    chip        a chip from above: memory stacks, wires, the small memory, a field of arithmetic cells
    kitchen     pantry, narrow door, chef
    block       tables on the faces of a box, one small cube inside for every multiplication
    Roof        a roofline inside any rectangle
    sheet       a big table of scores that is squeezed through the door
"""
import json, pathlib, re, sys
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]; sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
from style import *
from scipy.ndimage import gaussian_filter
from PIL import Image

HEARD = json.loads((DATA / "word_times.json").read_text())
SOFT, PANEL, EDGE, SLATE, PALE, WARM, CARROT = "#A7AEBD", "#1B1F2B", "#59617A", "#5A6273", "#DADDE6", "#FFF6DA", "#E8894A"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array([int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())
NIGHT = rgb(BG); C = {k: rgb(v) for k, v in dict(ink=INK, gold=GOLD, red=WRONG, slate=SLATE, pale=PALE, warm=WARM, carrot=CARROT, edge="#59617A", dark="#1A1E29", panel=PANEL, leaf="#7FA36B", blue="#3B82F6", foam="#B9D7FF", wood="#4A4038", idle="#2A3040", hot="#FFF9E6").items()}
W_, H_ = 14.2222, 8.


# ------------------------------------------------------------------ a scene that follows the voice
ENTER = []
class Sc(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def play(self, *a, **k):
        for m in ENTER: self.add(m)          # a canvas that fades in must be on the scene first
        ENTER.clear(); super().play(*a, **k)
    def swap(self, *ins, keep=(), t=.45):
        """Everything else leaves while the next picture arrives, so that the screen is never empty."""
        ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]
        self.play(*[m.gone(t) if isinstance(m, Canvas) else FadeOut(m, rate_func=lambda a: smooth(min(1., 2 * a))) for m in ms if not (isinstance(m, Canvas) and any(isinstance(a, Canvas) for a in ins))], *[a.come(t) if isinstance(a, Canvas) else FadeIn(a, rate_func=lambda a: smooth(max(0., 2 * a - 1))) if isinstance(a, Mobject) else a for a in ins], run_time=t); self.remove(*ms)
    def off(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def close(self, end, t=.5): self.until(end - t - .02); self.swap(t=t); self.until(end)


def start_of(file):
    me = pathlib.Path(file).name; return sum(float(re.search(r"^END = ([\d.]+)", f.read_text(), re.M).group(1)) for f in sorted(HERE.glob("s[0-9]*.py")) if f.name < me)


def plate(s, x, y, size=28, color=INK, edge=None):
    """A label on a dark plate, for places where something shines behind it."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .42, height=size * .0215 + .12, corner_radius=.1, stroke_color=edge or color, stroke_width=1.8 if edge else 0, fill_color="#0E1017", fill_opacity=.86).move_to([x, y, 0]), t).set_z_index(6)


def says(s, x, y, size=28, color=INK, right=False):
    t = label(s, 0, y, size, color); return t.shift(RIGHT * (x - (t.get_right() if right else t.get_left())[0])).set_z_index(5)


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.74, 0], aligned_edge=LEFT).set_z_index(6)
def src(s): return words(s, 18, DIM).move_to([6.75, -3.74, 0], aligned_edge=RIGHT).set_z_index(6)


def count(value, x, y, size=60, color=INK, form="{:,.0f}"):
    """A number that follows value(), always centred at x."""
    g = VGroup().set_z_index(6); last = [None]
    def paint(q):
        s = form.format(value() + 1e-9)
        if s != last[0]: last[0] = s; q.become(label(s, x, y, size, color)); q.set_z_index(6)
    g.add_updater(lambda q: paint(q)); paint(g); return g


def redraw(make):
    """Vector shapes made afresh for every frame."""
    g = VGroup(); g.add_updater(lambda q: q.become(make()) if q is g else q); return g.update()


# ------------------------------------------------------------------ painting
class Pen:
    def __init__(self, w, h):
        self.w, self.h, self.s = w, h, h / H_; self.buf = np.zeros((h, w, 4), np.uint8); self.buf[..., :3] = (NIGHT[::-1] * 255 + .5).astype(np.uint8); self.buf[..., 3] = 255
        self.surf = cairo.ImageSurface.create_for_data(self.buf, cairo.FORMAT_ARGB32, w, h); self.c = cairo.Context(self.surf); self.lh, self.lw = h // 4, w // 4
        self.lb = np.zeros((self.lh, self.lw, 4), np.uint8); self.ls = cairo.ImageSurface.create_for_data(self.lb, cairo.FORMAT_ARGB32, self.lw, self.lh); self.l = cairo.Context(self.ls); self.l.scale(.25, .25); self.lamp = np.zeros((self.lh, self.lw, 3), np.float32); self.add = np.zeros((h, w, 3), np.float32); self.flat = self.add.reshape(-1); self.used = False
        for c in (self.c, self.l): c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)

    X = lambda self, x: (x + W_ / 2) * self.s
    Y = lambda self, y: (H_ / 2 - y) * self.s

    def _path(self, c, pts, close):
        c.new_path(); [c.line_to(self.X(x), self.Y(y)) for x, y in pts]
        if close: c.close_path()

    def _do(self, go, a, lamp, col):
        if a > .003: go(self.c); self.c.set_source_rgba(*map(float, col), float(min(a, 1))); return [(self.c, 1)] + ([(self.l, lamp)] if lamp > .003 else [])
        return []

    def poly(self, pts, col, a=1., lamp=0., close=True):
        if a <= .003: return
        for c, k in ((self.c, 1.), (self.l, lamp)):
            if k > .003: self._path(c, pts, True); c.set_source_rgba(*map(float, col), float(min(1, a * k))); c.fill()

    def line(self, pts, col, w=.03, a=1., lamp=0., close=False, dash=None):
        if a <= .003: return
        for c, k in ((self.c, 1.), (self.l, lamp)):
            if k > .003: self._path(c, pts, close); c.set_line_width(max(w * self.s, 1.) if c is self.c else max(w * self.s, 4.)); c.set_dash([d * self.s for d in dash] if dash else []); c.set_source_rgba(*map(float, col), float(min(1, a * k))); c.stroke(); c.set_dash([])

    def rect(self, x0, y0, x1, y1, col, a=1., lamp=0., r=.06, edge=None, w=.02, ea=1.):
        if x1 <= x0 or y1 <= y0: return
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2) * self.s; X0, X1, Y0, Y1 = self.X(x0), self.X(x1), self.Y(y1), self.Y(y0)
        def path(c): c.new_path(); c.arc(X1 - r, Y0 + r, r, -np.pi / 2, 0); c.arc(X1 - r, Y1 - r, r, 0, np.pi / 2); c.arc(X0 + r, Y1 - r, r, np.pi / 2, np.pi); c.arc(X0 + r, Y0 + r, r, np.pi, 3 * np.pi / 2); c.close_path()
        if a > .003:
            path(self.c); self.c.set_source_rgba(*map(float, col), float(min(1, a))); self.c.fill()
            if lamp > .003: path(self.l); self.l.set_source_rgba(*map(float, col), float(min(1, a * lamp))); self.l.fill()
        if edge is not None and ea > .003: path(self.c); self.c.set_line_width(max(1., w * self.s)); self.c.set_source_rgba(*map(float, edge), float(min(1, ea))); self.c.stroke()

    def disc(self, x, y, r, col, a=1., lamp=0., ring=0.):
        if a <= .003: return
        for c, k in ((self.c, 1.), (self.l, lamp)):
            if k <= .003: continue
            c.new_path(); c.arc(self.X(x), self.Y(y), r * self.s, 0, 7); c.set_source_rgba(*map(float, col), float(min(1, a * k)))
            if ring: c.set_line_width(max(ring * self.s, 1.5)); c.stroke()
            else: c.fill()

    def shade(self, pts, x0, y0, x1, y1, col, a0, a1):
        """A polygon whose opacity runs from a0 at (x0, y0) to a1 at (x1, y1)."""
        p = cairo.LinearGradient(self.X(x0), self.Y(y0), self.X(x1), self.Y(y1)); p.add_color_stop_rgba(0, *map(float, col), float(a0)); p.add_color_stop_rgba(1, *map(float, col), float(a1)); self._path(self.c, pts, True); self.c.set_source(p); self.c.fill()

    def tiles(self, col, box, gap=.16, a=1., lamp=0.):
        """A grid of flat cells: col is rows x columns x 3, row 0 at the top."""
        if a <= .003 or box[2] - box[0] < .002 or box[3] - box[1] < .002: return
        n, m = col.shape[:2]; col = np.clip(col, 0, 1)
        for buf, sc, k in ((self.buf, 1., 1.), (None, .25, lamp)):
            if k <= .003: continue
            x0, x1, y0, y1 = self.X(box[0]) * sc, self.X(box[2]) * sc, self.Y(box[3]) * sc, self.Y(box[1]) * sc; W, H = (self.w, self.h) if buf is not None else (self.lw, self.lh); ix = np.arange(max(0, int(x0)), min(W, int(np.ceil(x1)))); iy = np.arange(max(0, int(y0)), min(H, int(np.ceil(y1))))
            if not len(ix) or not len(iy): return
            u, v = (ix + .5 - x0) / (x1 - x0) * m, (iy + .5 - y0) / (y1 - y0) * n; j, i = np.clip(u.astype(int), 0, m - 1), np.clip(v.astype(int), 0, n - 1); pu, pv = (x1 - x0) / m, (y1 - y0) / n
            edge = lambda f, p: np.clip((.5 - gap / 2 - np.abs(f - .5)) * p + .5, 0, 1) if p > 3 and gap > 0 else np.full(f.shape, 1. if gap <= 0 else (1 - gap))
            mask = (edge(v % 1, pv)[:, None] * edge(u % 1, pu)[None]).astype(np.float32)[..., None] * (a if buf is not None else a * k); part = col[i][:, j].astype(np.float32)
            if buf is not None: self.surf.flush(); s = buf[iy[0]:iy[-1] + 1, ix[0]:ix[-1] + 1, :3]; s[...] = np.clip(s * (1 - mask) + part[..., ::-1] * 255 * mask + .5, 0, 255); self.surf.mark_dirty()
            else: self.lamp[iy[0]:iy[-1] + 1, ix[0]:ix[-1] + 1] += part * mask

    def dots(self, x, y, col, val, r=1.2, lamp=.5):
        """Points of light, added to what is there. col: one colour or one per point; r in pixels of a 1080p frame."""
        k = self.h / 1080; r = max(r * k, .6); px, py = self.X(np.asarray(x)), self.Y(np.asarray(y)); ok = (px > 2) & (px < self.w - 3) & (py > 2) & (py < self.h - 3); px, py = px[ok], py[ok]; val = np.broadcast_to(val, ok.shape)[ok]; col = np.asarray(col, np.float32); col = np.broadcast_to(col, (*ok.shape, 3))[ok]
        if not len(px): return
        self.used = True; m = int(np.ceil(r)); bx, by = np.floor(px).astype(int), np.floor(py).astype(int)
        for dy in range(-m, m + 1):
            for dx in range(-m, m + 1):
                w = np.clip(r + .5 - np.hypot(bx + dx + .5 - px, by + dy + .5 - py), 0, 1) * val
                at = np.clip(by + dy, 0, self.h - 1) * self.w + np.clip(bx + dx, 0, self.w - 1)
                for q in range(3): self._pour(q, at, w * col[:, q])
        if lamp > 0:
            at = np.clip(by // 4, 0, self.lh - 1) * self.lw + np.clip(bx // 4, 0, self.lw - 1); g = lamp * min(1., (2 * r + 1) ** 2 / 16)
            for q in range(3): np.add.at(self.lamp.reshape(-1), at * 3 + q, (val * col[:, q] * g).astype(np.float32))

    def _pour(self, q, at, w):
        if len(at) > 40000: self.add[..., q] += np.bincount(at, w, self.h * self.w).reshape(self.h, self.w).astype(np.float32)
        else: np.add.at(self.flat, at * 3 + q, w.astype(np.float32))

    def done(self, level=1.):
        self.surf.flush(); self.ls.flush(); a = self.buf[..., 2::-1].astype(np.float32) / 255
        if self.used: a = a + self.add * (1 - np.clip(a, 0, 1) * .5)
        l = np.minimum(self.lamp + self.lb[..., 2::-1].astype(np.float32) / 255, 1.6); k = self.lh / 270; g = np.stack([.30 * gaussian_filter(l[..., q], 2.2 * k) + .42 * gaussian_filter(l[..., q], 8 * k) for q in range(3)], -1); g = .30 * (1 - np.exp(-g / .30))          # soft and never strong: the final bloom would turn a wide golden glow green
        g = np.stack([np.asarray(Image.fromarray(g[..., q]).resize((self.w, self.h), Image.BILINEAR)) for q in range(3)], -1); a = a + g * (1 - np.clip(a, 0, 1))
        return a if level > .999 else NIGHT + (np.clip(a, 0, 1) - NIGHT) * level


class Canvas(ImageMobject):
    """draw(g, v, t) paints one frame from the numbers v at time t."""
    base = {}
    def __init__(self, start=0., **v):
        self.v = {k: ValueTracker(float(x)) for k, x in (dict(level=1.) | self.base | v).items()}; self.now = start; w, h = config.pixel_width, config.pixel_height
        super().__init__(np.zeros((h, w, 4), np.uint8), scale_to_resolution=h); self.height = config.frame_height; self.set_z_index(-5); self.setup(); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def setup(self): pass
    def draw(self, g, v, t): pass
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **o): return self.v[k].animate(**o).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def frame(self, w=None, h=None):
        g = Pen(w or config.pixel_width, h or config.pixel_height); v = {k: t.get_value() for k, t in self.v.items()}; self.draw(g, v, self.now); return np.clip(g.done(), 0, 1)
    def fresh(self, dt=0.):
        self.now += dt; a = self.frame(); out = np.full((*a.shape[:2], 4), int(round(255 * self["level"])), np.uint8);          # level is how much of the picture covers what lies below it
        out[..., :3] = a * 255 + .5; self.pixel_array = out; return self
    def come(self, t=.45): ENTER.append(self); self.v["level"].set_value(0.); self.fresh(); return self.v["level"].animate.set_value(1.)
    def gone(self, t=.45): return self.v["level"].animate.set_value(0.)


# ------------------------------------------------------------------ the chip
R = np.random.default_rng(4); ORDER = {}
def order(ny, nx):
    if (ny, nx) not in ORDER: ORDER[ny, nx] = np.random.default_rng(ny * 97 + nx).permutation(ny * nx).reshape(ny, nx) / (ny * nx)
    return ORDER[ny, nx]


def field(g, box, nx, ny, busy, t, a=1., tint=None, lamp=.5, flick=1., ripple=0.):
    """Arithmetic cells. busy: the share that is lit."""
    n = order(ny, nx); ph = (n * 37 + t * (.9 + .8 * ((n * 91) % 1))) % 1 if flick else n; on = np.clip((busy - (n * .82 + .18 * ph)) * 22 + 1, 0, 1) if busy < .999 else np.ones_like(n)
    if busy <= 0: on = on * 0
    on = on * (.80 + .20 * np.sin(t * 5 + n * 50)); col = C["idle"] * (1 + .10 * np.sin(n * 40)[..., None]) * (1 - on[..., None]) + (C["hot"] if tint is None else tint) * on[..., None]; g.tiles(col, box, .22, a, 0.); 
    if busy > 0 and lamp > 0: g.tiles(col * on[..., None], box, 0, a * 0 + 0., 0.); g.lampgrid(on, box, C["warm"] if tint is None else tint, lamp * a)


def _lampgrid(self, on, box, col, k):
    x0, x1, y0, y1 = (int(round(q / 4)) for q in (self.X(box[0]), self.X(box[2]), self.Y(box[3]), self.Y(box[1])))
    if x1 - x0 < 2 or y1 - y0 < 2: return
    im = np.asarray(Image.fromarray(on.astype(np.float32)).resize((x1 - x0, y1 - y0), Image.BILINEAR)); X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x1, self.lw), min(y1, self.lh)
    if X1 > X0 and Y1 > Y0: self.lamp[Y0:Y1, X0:X1] += im[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None] * col * k
Pen.lampgrid = _lampgrid


def stacks(g, box, a=1., fill=1., t=0., nx=2, ny=3):
    """Memory from above: tall blocks of layers."""
    x0, y0, x1, y1 = box; w, h = (x1 - x0) / nx, (y1 - y0) / ny
    for i in range(nx):
        for j in range(ny):
            X0, Y0 = x0 + i * w + w * .06, y0 + j * h + h * .06; X1, Y1 = X0 + w * .88, Y0 + h * .88; g.rect(X0, Y0, X1, Y1, C["panel"], a, 0, .08, C["edge"], .022, a)
            n = 8
            for q in range(n):
                f = float(np.clip(fill * ny * n - (j * n + q), 0, 1)); yy = Y0 + h * .88 * (q + .5) / n; g.line([(X0 + w * .09, yy), (X1 - w * .09, yy)], C["pale"] * .62 + C["slate"] * .2, h * .055, a * (.16 + .55 * f * (.9 + .1 * np.sin(t * 1.5 + q + 3 * j + i))), .10 * f)


def wires(g, x0, x1, y0, y1, t, flow=1., n=7, a=1., speed=1.6, col=None, squeeze=.16, each=5, lw=.022):
    """A bundle of wires that narrows towards the chip, with bytes travelling along them."""
    ym = (y0 + y1) / 2; col = C["pale"] if col is None else col; s = np.linspace(0, 1, 26)
    for k in range(n):
        f = (k - (n - 1) / 2) / max(n - 1, 1); ya, yb = ym + f * (y1 - y0), ym + f * (y1 - y0) * squeeze; q = ease(0, .62, s); xs, ys = x0 + (x1 - x0) * s, ya + (yb - ya) * q; g.line(list(zip(xs, ys)), C["edge"], lw, a * .8)
        if flow > 0:
            p = (np.arange(each) / each + t * speed / 6 + k * .37) % 1; keep = (np.arange(each) * .618 + k * .27) % 1 < flow; p = p[keep]; g.dots(np.interp(p, s, xs), np.interp(p, s, ys), col, .95 * a, 3.2, .9)


def chip(g, box, t, busy=0., flow=1., a=1., cells=(34, 22), sram=0., fill=1., n=7, mem=.30, lamp=.5, doorw=.16):
    """The whole chip inside box, memory at the left. Returns the box of the cell field."""
    x0, y0, x1, y1 = box; w = x1 - x0; xm, xs, xf = x0 + mem * w, x0 + (mem + .115) * w, x0 + (mem + .145) * w; g.rect(x0 - .012 * w, y0 - .02 * w, x1 + .012 * w, y1 + .02 * w, C["dark"], .9 * a, 0, .12, C["edge"], .02, .7 * a)
    stacks(g, (x0, y0, xm, y1), a, fill, t); f = (xf, y0, x1, y1); field(g, f, *cells, busy, t, a, None, lamp); wires(g, xm - .01 * w, xs, y0 + .06 * w, y1 - .06 * w, t, flow, n, a, squeeze=doorw)
    g.rect(xs, y0 + .01 * w, xs + .018 * w, y1 - .01 * w, C["idle"] * (1 - sram) + C["gold"] * sram, a, .5 * sram, .03); return f


# ------------------------------------------------------------------ the kitchen
def carrot(g, x, y, s=.36, rot=0., a=1., lamp=.12):
    co, si = np.cos(rot), np.sin(rot); T = lambda p: [(x + (u * co - v * si) * s, y + (u * si + v * co) * s) for u, v in p]
    for d in (-.22, 0, .22): g.line(T([(.5, .02), (.95, d + .03)]), C["leaf"], .10 * s, a)
    g.poly(T([(.55, .20), (.40, .25), (-.2, .15), (-.92, .015), (-.95, -.02), (-.2, -.15), (.40, -.25), (.55, -.20)]), C["carrot"], a, lamp)
    for u in (-.35, 0, .3): g.line(T([(u, .10), (u + .03, -.02)]), C["carrot"] * .7, .035 * s, a)


def person(g, x, y, t, chop=0., blur=0., look=-1., a=1., s=1.):
    """The chef, seen from the front, at a board. chop: 0 knife up, 1 knife down. blur: many knives at once. Feet of the hat's band at y + 2.1 s."""
    P = lambda u, v: (x + u * s, y + v * s); ink, cloth = C["ink"], C["pale"]
    g.poly([P(-.95, -.4), P(-.80, .62), P(-.42, .92), P(.42, .92), P(.80, .62), P(.95, -.4)], cloth * .80, a, .10); g.poly([P(-.16, .92), P(0, .66), P(.16, .92)], C["red"] * .85, a)
    for v in (.05, .32): g.disc(*P(-.17, v), .045 * s, C["slate"], a); g.disc(*P(.17, v), .045 * s, C["slate"], a)
    g.disc(*P(0, 1.38), .47 * s, C["warm"] * .86, a); bl = 1. if (t % 3.7) > .13 else .15
    for e in (-.17, .17): g.poly([P(e + look * .06 + .055 * np.cos(q), 1.44 + .07 * bl * np.sin(q)) for q in np.linspace(0, 6.28, 12)], C["dark"], a)
    g.line([P(-.13, 1.17), P(0, 1.13), P(.13, 1.17)], C["dark"], .035 * s, a)
    g.rect(x - .46 * s, y + 1.70 * s, x + .46 * s, y + 2.10 * s, ink, a, .25, .05)
    for u, v, r in ((-.36, 2.28, .30), (0, 2.42, .38), (.36, 2.28, .30)): g.disc(*P(u, v), r * s, ink, a, .22)
    shoulder, hand = P(-.78, .55), P(-1.22, -.10); g.line([shoulder, P(-1.12, .28), hand], cloth * .72, .27 * s, a); g.disc(*hand, .13 * s, C["warm"] * .86, a)
    def knife(c, al):
        h = P(1.15 - .23 * c, .75 - .82 * c); an = 1.25 - 1.32 * c; d = np.array([-np.cos(an), np.sin(an)]); nrm = np.array([-d[1], d[0]]) * -1; b0 = np.array(h) + d * .12 * s; tip = b0 + d * 1.05 * s
        g.line([P(.78, .55), P(1.16, .45 - .3 * c), h], cloth * .72, .27 * s, al * a); g.disc(*h, .13 * s, C["warm"] * .86, al * a); g.poly([b0 + nrm * .02, tip, b0 + d * .75 * s - nrm * .20 * s, b0 - nrm * .22 * s], ink, al * a, .5 * al)
    if blur > .01:
        for k in range(9): knife(k / 8, (.10 + .25 * blur * (np.sin(t * 40 + k * 1.7) > -.3)))
    knife(chop, 1 - .6 * blur)


DOOR = -2.05
def kitchen(g, t, v):
    """v: arrive (carrots that have come so far, a number that grows by itself), blur, chop, dim pantry fill, second (0-1 of the second shown), hands (1 or 2 chefs' worth of blur)."""
    a = v.get("ka", 1.); fy = -1.55; g.rect(-7.3, -4.2, DOOR, 4.2, C["dark"] * .75, a, 0, 0); g.shade([(DOOR, -4.2), (7.3, -4.2), (7.3, 4.2), (DOOR, 4.2)], 2.7, 3.6, 2.7, -3.2, C["warm"], .13 * a, .02 * a)
    r = np.random.default_rng(8)
    for j in range(4):
        y = 2.72 - j * 1.12; g.line([(-6.9, y - .30), (-2.65, y - .30)], C["wood"], .085, a)
        for i in range(8):
            for q in (0, 1):
                if (j * 8 + i + .5 * q) / 32 < v.get("stock", 1.): carrot(g, -6.55 + i * .53 + r.uniform(-.04, .04), y - .09 + .17 * q, .29, r.uniform(-.12, .12), a * (.62 + .1 * q), .02)
    # the wall with its narrow door
    g.rect(DOOR - .13, fy + .62, DOOR + .13, 4.3, C["slate"] * .75, a, 0, .02, C["edge"], .02, a); g.rect(DOOR - .13, -4.3, DOOR + .13, fy - .05, C["slate"] * .75, a, 0, .02, C["edge"], .02, a); g.rect(DOOR - .15, fy + .56, DOOR + .15, fy + .64, C["gold"], a, .7, .02); g.rect(DOOR - .15, fy - .07, DOOR + .15, fy + .01, C["gold"], a, .7, .02)
    # a wall of knives behind the chef
    for k in range(26):
        x = -.85 + k * .30; bright = .28 + .72 * v.get("blur", 0) * (.5 + .5 * np.sin(t * 17 + k * 2.4)); g.line([(x, 3.35), (x, 3.05)], C["wood"] * 1.5, .07, a); g.poly([(x - .06, 3.03), (x + .06, 3.03), (x + .06, 2.45), (x - .04, 2.28)], C["pale"], a * bright, .25 * bright)
    n2 = v.get("second_chef", 0.); person(g, 3.1 + .0 * n2, -1.02, t, v.get("chop", 0.), v.get("blur", 0.), -1. , a, 1.18)
    g.rect(-1.1, fy - .42, 7.3, fy - .10, C["wood"] * 1.25, a, 0, .03); g.rect(1.0, fy - .10, 5.1, fy + .02, C["pale"] * .55, a, 0, .03); g.line([(-6.9, fy - .14), (.95, fy - .14)], C["wood"] * 1.1, .10, a)
    # carrots on their way, and their slices
    arr = v.get("arrive", 0.)
    for k in range(int(np.ceil(arr)) + 5):
        x = 2.05 - (k - arr) * 1.35 if k > arr else None
        if x is not None and x > -6.6: carrot(g, x, fy + .20, .44, 0, a, .2)
    done = int(arr); m = min(done, 26)
    for k in range(m): xx = 5.45 + (k % 7) * .22; yy = fy + .04 + (k // 7) * .13; g.poly([(xx + .10 * np.cos(q), yy + .055 * np.sin(q)) for q in np.linspace(0, 6.28, 14)], C["carrot"] * (.85 + .15 * (k % 2)), a, .1)


# ------------------------------------------------------------------ tables on the faces of a box
def turn(p, yaw, pitch):
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch); x, y, z = p[..., 0], p[..., 1], p[..., 2]; X, Z = cy * x + sy * z, -sy * x + cy * z; return np.stack([X, cp * y - sp * Z, sp * y + cp * Z], -1)          # x right, y up, z towards us


def block(g, n, size, at=(0, 0), yaw=.62, pitch=.48, inside=1., faces=(1., 1., 1.), out=.0, reveal=1., needle=-1., t=0., lit=None, small=.60, edge=.5, a=1., tint=None, gain=1., wave=0., cap=1.15, part=1., pivot=(0, 0, 0)):
    """n = (rows, columns, depth). The table at the left is rows x depth, the one on top depth x columns, the result in front rows x columns. reveal: how deep it is filled.
    needle 0-1: a light from one number of the left table through its whole row. part: only this share of each side is there yet, counted from the front left corner at the top; pivot: the point that stays at `at`. out: how far the tables stand off the box. lit: extra light (row, column, depth) -> 0-1."""
    ny, nx, nz = n; sy, sx, sz = size; dist = 16.
    def put(p):
        q = turn(np.asarray(p, float) - np.array(pivot), yaw, pitch); k = dist / (dist - q[..., 2]); return at[0] + q[..., 0] * k, at[1] + q[..., 1] * k, q[..., 2]
    def quad(p, col, al, lamp=0.):
        if al > .003: x, y, _ = put(p); g.poly(list(zip(x, y)), col, al, lamp)
    hot = C["gold"] * .55 + C["hot"] * .45 if tint is None else tint
    # tables, painted before (hidden side) or after the inside; ours face the viewer, so they come last and stay thin
    j, i, k = np.meshgrid(np.arange(nx), np.arange(ny), np.arange(nz)); X, Y, Z = (j + .5) / nx * sx - sx / 2, sy / 2 - (i + .5) / ny * sy, sz / 2 - (k + .5) / nz * sz; vis = np.clip(reveal * nz - k, 0, 1) * inside
    if part < 1: vis = vis * np.clip(part * nx - j, 0, 1) * np.clip(part * ny - i, 0, 1) * np.clip(part * nz - k, 0, 1)
    ni, nk = ny // 2, 0; on_line = (i == ni) & (k == nk) & (j / nx < needle) if needle >= 0 else np.zeros_like(vis, bool); dim = np.where(on_line, 1., 1 - .62 * min(1., max(0., needle) * 6) if needle >= 0 else 1.)
    corner = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * np.array([sx, sy, sz]) / 2 * part + np.array([-sx, sy, sz]) / 2 * (1 - part); cx, cy, _ = put(corner)
    for p in range(8):
        for b in (1, 2, 4):
            if not p & b: g.line([(cx[p], cy[p]), (cx[p | b], cy[p | b])], C["pale"], .016, a * edge * .5)
    if nx * ny * nz <= 700:
        px, py, pz = put(np.stack([X, Y, Z], -1)); d = np.array([sx / nx, sy / ny, sz / nz]) * small / 2
        for q in np.argsort(pz.ravel()):
            i_, j_, k_ = np.unravel_index(q, pz.shape); al = vis[i_, j_, k_] * a
            if al < .01: continue
            c0 = np.array([X[i_, j_, k_], Y[i_, j_, k_], Z[i_, j_, k_]]); pop = 1 + .0 * al; D = d * pop; L = dim[i_, j_, k_]; col = C["slate"] * (1 - L) * .8 + hot * L if needle >= 0 and not on_line[i_, j_, k_] else hot
            al2 = al * (.30 + .70 * L); lk = .55 * L * gain
            f = lambda s: c0 + np.array(s) * D
            quad([f((-1, 1, 1)), f((1, 1, 1)), f((1, 1, -1)), f((-1, 1, -1))], col, al2, lk); quad([f((-1, -1, 1)), f((-1, 1, 1)), f((-1, 1, -1)), f((-1, -1, -1))], col * .66, al2, 0); quad([f((-1, -1, 1)), f((1, -1, 1)), f((1, 1, 1)), f((-1, 1, 1))], col * .82, al2, lk * .6)
    else:
        q_ = np.random.default_rng(3).uniform(-.22, .22, (3, *X.shape)); X, Y, Z = X + q_[0] * sx / nx, Y + q_[1] * sy / ny, Z + q_[2] * sz / nz; px, py, pz = put(np.stack([X, Y, Z], -1)); deep = (pz - pz.min()) / max(np.ptp(pz), 1e-6); per = g.s * g.h / g.h * min(sx / nx, sy / ny, sz / nz); cover = nx * ny * nz * 3.1 / max((np.ptp(cx) * np.ptp(cy) * .7) * g.s ** 2, 1); r = float(np.clip(per * .24 * 1080 / g.h, .55, 5)); w = (.35 + .65 * deep) * vis * dim * gain; w = w * (.75 + .25 * np.sin(t * 3 + (i * 7.1 + j * 3.7 + k * 5.3)))
        if wave: ph = (i / ny + j / nx + k / nz) / 3; w = w * (1 + wave * np.exp(-((ph - (t * .38) % 1.4 + .2) / .07) ** 2) * 2)
        w = w * float(np.clip(cap / max(cover * max(r, .8) ** 2, .35), .035, max(1.25, cap))); sel = w > .002; col = hot if needle < 0 else np.where(on_line[..., None], hot, C["pale"] * .7)[sel]; g.dots(px[sel], py[sel], col, a * w[sel], r, .30)
        if needle > 0:
            s = on_line; lx, ly, _ = put([(-sx / 2 - out, sy / 2 - (ni + .5) / ny * sy, sz / 2 - (nk + .5) / nz * sz), (-sx / 2 + needle * sx, sy / 2 - (ni + .5) / ny * sy, sz / 2 - (nk + .5) / nz * sz)]); g.line(list(zip(lx, ly)), C["gold"], .06, a, 1.3); g.dots(px[s], py[s], C["gold"], a, max(r, 5.5), 1.5)
    o = out
    for which, (nu, nv) in enumerate(((ny, nz), (nz, nx), (ny, nx))):
        al = faces[which] * a
        if al < .004: continue
        if which == 0: f = lambda u, w_: (-sx / 2 - o, sy / 2 - u * sy * part, sz / 2 - w_ * sz * part)
        elif which == 1: f = lambda u, w_: (-sx / 2 + w_ * sx * part, sy / 2 + o, sz / 2 - u * sz * part)
        else: f = lambda u, w_: (-sx / 2 + w_ * sx * part, sy / 2 - u * sy * part, sz / 2 + o)
        col = (C["pale"], C["warm"], C["ink"])[which]; x, y, _ = put([f(0, 0), f(0, 1), f(1, 1), f(1, 0)]); g.poly(list(zip(x, y)), col, al * (.10 if o < .3 else .16), .22); g.line(list(zip(x, y)), col, .028, al * .95, .5, True)
        mu, mv = min(nu, 16), min(nv, 16)
        if nu * nv <= 260:
            m = .10
            for u in range(nu):
                for w_ in range(nv):
                    flare = needle >= 0 and which == 0 and u == ni and w_ == nk; q = [f((u + e) / nu, (w_ + h) / nv) for e, h in ((m, m), (m, 1 - m), (1 - m, 1 - m), (1 - m, m))]; quad(q, C["gold"] if flare else col, al * (1. if flare else .82 if o > .3 else .42), 1.2 if flare else .28)
        else:
            for u in range(1, mu): x, y, _ = put([f(u / mu, 0), f(u / mu, 1)]); g.line(list(zip(x, y)), col, .010, al * .35)
            for w_ in range(1, mv): x, y, _ = put([f(0, w_ / mv), f(1, w_ / mv)]); g.line(list(zip(x, y)), col, .010, al * .35)
            if needle >= 0 and which == 0: x, y, _ = put([f(.5, .02)]); g.disc(x[0], y[0], .07, C["gold"], al, 1.5)
    return put


# ------------------------------------------------------------------ the roof
class Roof:
    """Log axes in a rectangle: across, operations per byte; up, trillion operations a second. peak and band in trillions."""
    def __init__(self, x0=-5.35, y0=-2.75, x1=6.55, y1=3.1, lo=.5, hi=3000., bottom=1., top=2600., peak=989., band=3.35): self.b = (x0, y0, x1, y1); self.r = (np.log10(lo), np.log10(hi), np.log10(bottom), np.log10(top)); self.peak, self.band = peak, band; self.ridge = peak / band
    def X(self, v): return self.b[0] + (np.log10(v) - self.r[0]) / (self.r[1] - self.r[0]) * (self.b[2] - self.b[0])
    def Y(self, v): return self.b[1] + (np.log10(np.maximum(v, 10 ** self.r[2])) - self.r[2]) / (self.r[3] - self.r[2]) * (self.b[3] - self.b[1])
    def top(self, v, peak=None, band=None): return np.minimum(peak or self.peak, v * (band or self.band))
    def p(self, v, peak=None, band=None): return A(self.X(v), self.Y(self.top(v, peak, band)))
    def draw(self, g, reach=1., a=1., grid=1., wait=0., work=0., t=0., lamp=.8, w=.085, flat=None):
        """reach: how much of the roof stands, from left to right."""
        x0, y0, x1, y1 = self.b
        for d in range(int(np.ceil(self.r[0])), int(self.r[1]) + 1): g.line([(self.X(10. ** d), y0), (self.X(10. ** d), y1)], C["edge"], .012, .42 * grid * a)
        for d in range(int(np.ceil(self.r[2])), int(self.r[3]) + 1): g.line([(x0, self.Y(10. ** d)), (x1, self.Y(10. ** d))], C["edge"], .012, .42 * grid * a)
        g.line([(x0, y1), (x0, y0), (x1, y0)], C["pale"], .03, .85 * grid * a)
        if reach <= .002: return
        lx = self.r[0] + (self.r[1] - self.r[0]) * reach; u = 10 ** np.linspace(self.r[0], lx, 90); u = np.sort(np.append(u, self.ridge)) if 10 ** lx > self.ridge else u; pts = [(self.X(q), self.Y(self.top(q))) for q in u]; cut = [p for q, p in zip(u, pts) if q <= self.ridge]; rest = [p for q, p in zip(u, pts) if q >= self.ridge]
        if wait > 0 and len(cut) > 1: g.shade([(cut[0][0], y0), *cut, (cut[-1][0], y0)], 0, self.b[3], 0, y0, C["red"], .34 * wait * a, .05 * wait * a)
        if work > 0 and len(rest) > 1: g.shade([(rest[0][0], y0), *rest, (rest[-1][0], y0)], 0, self.b[3], 0, y0, C["warm"], .30 * work * a, .04 * work * a)
        g.line(pts, C["ink"], w, a, lamp)
    def ring(self, g, v, a=1., col=None, y=None, r=.13, column=1., t=0.):
        """An open ring on the roof, with a column of light below it: calculated, not timed."""
        if a <= .003: return
        col = C["gold"] if col is None else col; x = self.X(v); y = self.Y(self.top(v)) if y is None else y; g.shade([(x - .05, self.b[1]), (x + .05, self.b[1]), (x + .05, y), (x - .05, y)], 0, y, 0, self.b[1], col, .85 * a * column, .12 * a * column); g.disc(x, y, r * 1.0, NIGHT, a); g.disc(x, y, r, col, a, .9, .055)


def axes(roof, size=24):
    y = roof.b[1] - .40; g = VGroup(*[label(s, roof.X(v), y, size, SOFT) for v, s in ((1, "1"), (10, "10"), (100, "100"), (1000, "1,000"))])
    return g.add(*[says(s, roof.b[0] - .12, roof.Y(v) - .08, 20, SOFT, right=True) for v, s in ((1, "1"), (10, "10"), (100, "100"), (1000, "1,000"))])


# ------------------------------------------------------------------ the big table on its way through the door
def pattern(n=64):
    r = np.random.default_rng(12); a = gaussian_filter(r.random((n, n)), .6); a = (a - a.min()) / np.ptp(a); a = a ** 2.2 + .9 * (r.random((n, n)) > .965) + .55 * np.eye(n, k=-1) + .5 * np.eye(n); a[:, 0] += .5; return np.clip(a * np.tri(n), 0, 1.2)
PAT = pattern()


def sheet(g, u, y=0., w=3.6, h=3.6, door=0., narrow=.10, reach=1.5, a=1., col=None, upto=1., t=0., r=2.6, n=64):
    """The table with its middle at x = u. Near the door it is squeezed to pass through. upto: the share of its rows that exist."""
    col = C["pale"] if col is None else col; i, j = np.mgrid[0:n, 0:n]; x = u + ((j + .5) / n - .5) * w; f = narrow + (1 - narrow) * ease(.15, reach, np.abs(x - door)); yy = y + (.5 - (i + .5) / n) * h * f; val = (.16 + .84 * np.minimum(PAT, 1)) * (np.tri(n) * .8 + .2) * (i / n < upto) * a; val = val * (.5 + .5 * f ** .5); s = val > .01
    c2 = np.where((PAT > .8)[..., None], C["hot"], col); g.dots(x[s], yy[s], c2[s], val[s], r, .22)
    e = np.linspace(-.5, .5, 60); xs = u + e * w; fe = narrow + (1 - narrow) * ease(.15, reach, np.abs(xs - door)); up, dn = list(zip(xs, y + .5 * h * fe)), list(zip(xs, y - .5 * h * fe)); g.line(up + dn[::-1], col, .02, a * .65, .2, True)


def door(g, x=0., gap=.42, y=0., a=1., h=4.3):
    for s in (1, -1): y0, y1 = sorted((y + s * gap / 2, y + s * h)); g.rect(x - .11, y0, x + .11, y1, C["slate"] * .8, a, 0, .03, C["edge"], .02, a); g.rect(x - .14, y + s * gap / 2 - .035, x + .14, y + s * gap / 2 + .035, C["gold"], a, .6, .02)
