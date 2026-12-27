"""Pieces shared by the scenes of 4.5.

    Shot(fn, **v)         a full-frame cairo picture; its numbers are ValueTrackers (S["a"], S.to("a", 1)). "a" is always there and fades the whole shot.
    S.say(s, x, y, ...)   a text that belongs to the shot. s, x, y may be functions; on is a tracker's name or a function from 0 to 1
    chip, tank, slab      a chip with its glass tank; one tank is always 80 GB. The five slabs are the load: SLABS
    tray                  one piece of a list, with its own shade and pattern. A gold rim means "this total is finished"
    STATES, Ring          the ring of four: STATES[k][chip][piece] after k hops; Ring draws it at hop h (a fraction is a tray on its way)
    hoop                  a ring with any number of chips, as a circle of light
    hall                  thousands of chips in a hall, in perspective
Gold: finished totals and the question. Red: what doesn't fit, what fails. Blue only for the rivers of section 7.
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
    def show(self, *shots): [self.add(s, *s.texts) for s in shots]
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
        self.v = {k: ValueTracker(float(x)) for k, x in ({"a": 0.} | v).items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.time, self.last, self.texts = 0., None, []
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self
    def say(self, s, x, y, size=28, color=INK, on=None, edge=0, weight="SEMIBOLD", z=20):
        """edge: 0 centred, 1 left edge at x, -1 right edge at x"""
        k = (lambda: 1.) if on is None else (lambda: self[on]) if isinstance(on, str) else on
        self.texts.append(Follow(s, x, y, size, color, lambda: self["a"] * k(), edge, weight, z)); return self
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


# ---------------------------------------------------------------- woven numbers, slabs, tanks, chips
_tex = {}
def texture(c, a, cell=.085, seed=0):
    """Thousands of numbers as woven light, painted into the current clip."""
    if seed not in _tex:
        n, p = 40, 12; g = np.random.default_rng(seed); q = g.uniform(.25, 1, (n, n)) ** 1.5; t = np.kron(q, np.ones((p, p))); e = np.ones(p); e[0] = e[-1] = .15; e[1] = e[-2] = .6; t *= np.tile(np.outer(e, e), (n, n)); b = np.zeros((n * p, n * p, 4), np.uint8); b[...] = (t * 255).astype(np.uint8)[..., None]
        _tex[seed] = (b, cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, n * p, n * p), p)
    _, s, p = _tex[seed]; q = cairo.SurfacePattern(s); q.set_extend(cairo.EXTEND_REPEAT); q.set_filter(cairo.FILTER_GOOD); z = p / cell; q.set_matrix(cairo.Matrix(z, 0, 0, -z, 0, 0)); c.set_source(q); c.paint_with_alpha(float(np.clip(a, 0, 1)))

SLABS = [("working copy", 2, "#AEB6C8"), ("its blame", 2, "#EDEFF5"), ("finer copy", 4, "#76809A"), ("Adam: which way", 4, "#C4965C"), ("Adam: how large", 4, "#8F6A42")]
def slab(c, x, y, w, h, kind, a=1., cell=.085):
    """x, y: lower left corner."""
    if h < .002 or w < .002 or a < .01: return
    k = rgb(SLABS[kind][2]); c.save(); c.rectangle(x, y, w, h); c.clip(); g = cairo.LinearGradient(0, y + h, 0, y); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *(k * .52), a); c.set_source(g); c.paint(); texture(c, .22 * a, cell, kind)
    if kind == 1 and cell > .05:
        for i in np.arange(x + .16, x + w, .32):
            for j in np.arange(y + .2, y + h, .34): stroke(c, [(i - .06, j + .05), (i, j - .03), (i + .06, j + .05)], .022, "#FFFFFF", .55 * a)
    c.restore(); stroke(c, [(x, y + h), (x + w, y + h)], min(.03, .3 * h), k * .5 + .5, .8 * a)

def glass(c, x, y, w, h, a=1., t=0., lit=0.):
    """An empty tank, x centre and y bottom."""
    c.save(); rounded(c, x - w / 2, y, w, h, .06 * w); c.clip(); g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgb("#4B556F"), (.38 + .3 * lit) * a); g.add_color_stop_rgba(1, *rgb("#232836"), .5 * a); c.set_source(g); c.paint(); c.restore()
def pane(c, x, y, w, h, a=1., color="#C9D1E4", lw=.035):
    """The front of the glass: the edge and a streak of light."""
    ink(c, color, .9 * a); c.set_line_width(lw); rounded(c, x - w / 2, y, w, h, .06 * w); c.stroke(); stroke(c, [(x - .40 * w, y + .12 * h), (x - .40 * w, y + .80 * h)], .028 * min(w, 2), "#FFFFFF", .22 * a)

def tank(c, x, y, w, h, load=(), a=1., lit=0., cell=.085, keep=None, thin=1.):
    """load: five fractions of the tank's height (they may run over the rim). keep: (column, of, how much of the others is left) for slabs cut into columns, per slab."""
    glass(c, x, y, w, h, a, lit=lit); z = y; m = .05 * w
    for k, f in enumerate(load):
        q = f * h * thin
        if q <= 0: continue
        if keep and keep[k]:
            i, n, rest = keep[k]; u = (w - 2 * m) / n
            for j in range(n): slab(c, x - w / 2 + m + j * u, z, u, q, k, a * (1 if j == i else rest), cell)
        else: slab(c, x - w / 2 + m, z, w - 2 * m, q, k, a, cell)
        z += q
    pane(c, x, y, w, h, a)

def body(c, x, y, s, a=1., hot=0., bad=0.):
    """The chip itself: a dark square with pins. s: side."""
    if a < .01: return
    p = .055 * s; n = 7
    for i in range(n):
        u = (i - (n - 1) / 2) * s * .125
        for d in ((u, s / 2, 0, p), (u, -s / 2, 0, -p), (s / 2, u, p, 0), (-s / 2, u, -p, 0)): stroke(c, [(x + d[0], y + d[1]), (x + d[0] + d[2], y + d[1] + d[3])], .032 * s, "#8A92A8", .8 * a)
    if hot > .01: glow(c, x, y, s * 1.15, WRONG if bad > .5 else HOT, .32 * hot * a)
    g = cairo.LinearGradient(0, y + s / 2, 0, y - s / 2); u, d = (rgb("#343B4E"), rgb("#1A1E2A")) if bad < .5 else (rgb("#7A2230"), rgb("#3A1420")); g.add_color_stop_rgba(0, *u, a); g.add_color_stop_rgba(1, *d, a); c.set_source(g); rounded(c, x - s / 2, y - s / 2, s, s, .07 * s); c.fill_preserve(); ink(c, WRONG if bad > .5 else "#8A92A8", a); c.set_line_width(.018 * s + .008); c.stroke()

def chip(c, x, y, s, load=(), a=1., hot=0., bad=0., keep=None, lit=0., cell=.085):
    body(c, x, y, s, a, hot, bad); tank(c, x, y - .38 * s, .74 * s, .76 * s, load, a, lit, cell, keep)
FULL = [q * 70 / 80 for _, q, _ in SLABS]          # in tanks: 1.75, 1.75, 3.5, 3.5, 3.5
COPY = [q / 16 * .92 for _, q, _ in SLABS]         # the load when we pretend that it fits

def pages(c, x, y, n, w=.9, a=1., gap=.075, on=None):
    """A stack of n pages seen from the front edge; y is the bottom. on: the page that's being read."""
    for k in range(int(np.ceil(n))): j = .04 * w * np.sin(k * 2.4); rect(c, x - w / 2 + j, y + gap * k, w, gap * .72, "#FFFFFF" if on is not None and int(on) == k else PAPER, min(1, n - k) * a * (1 if on is None or int(on) == k else .72))


# ---------------------------------------------------------------- trays and the ring of four
TRAY = ["#D5DAE6", "#C4965C", "#8590AA", "#E3D3AE"]
def tray(c, x, y, w, h, kind, a=1., gold=0., hot=0.):
    """x, y: centre."""
    if a < .01: return
    k = rgb(TRAY[kind]); 
    if gold > .01: glow(c, x, y, 1.15 * w, GOLD, .20 * gold * a)
    if hot > .01: glow(c, x, y, 1.1 * w, HOT, .28 * hot * a)
    c.save(); rounded(c, x - w / 2, y - h / 2, w, h, .1 * w); c.clip(); ink(c, k * .34 + rgb(NODE) * .35, a); c.paint(); ink(c, k, .34 * a); c.set_line_width(.022)
    if kind == 1: [(c.move_to(x + q, y - h), c.line_to(x + q + 2 * h, y + h)) for q in np.arange(-3 * w, 2 * w, .13)]; c.stroke()
    if kind == 2: [disc(c, x + i, y + j, .022, k, .5 * a) for i in np.arange(-w / 2, w / 2 + .01, .13) for j in np.arange(-h / 2, h / 2 + .01, .13)]
    if kind == 3: [(c.move_to(x - w, y + j), c.line_to(x + w, y + j)) for j in np.arange(-h, h, .11)]; c.stroke()
    c.restore(); rounded(c, x - w / 2, y - h / 2, w, h, .1 * w); ink(c, mix(k, rgb(GOLD), gold), a); c.set_line_width(.032 + .035 * gold); c.stroke()

START = [[3, 1, 4, 2], [1, 2, 5, 0], [4, 1, 1, 3], [2, 3, 2, 3]]
def play_ring():
    s = [[r[:] for r in START]]
    for r in range(6):
        a = s[-1]; b = [q[:] for q in a]
        for q in range(4): p = (q - r) % 4; to = (q + 1) % 4; b[to][p] = a[q][p] if r > 2 else a[to][p] + a[q][p]
        s.append(b)
    return s
STATES = play_ring(); TOTAL = STATES[-1][0]; assert TOTAL == [10, 7, 12, 8]
SEAT = [(-4.35, 1.95), (4.35, 1.95), (4.35, -1.95), (-4.35, -1.95)]          # clockwise: A, B, C, D

class Ring(Shot):
    """h: hops done. one: 1 shows only the first piece. gap: how far the lists have come apart. track: the round track. done: gold rims allowed. nums: 0 hides the numbers (new weights in the second lap)."""
    TW, TH, DX = .66, .78, .74
    def __init__(self, extra=None, **v):
        self.extra = extra; super().__init__(Ring.paint, **(dict(h=0., one=0., gap=0., track=0., stale=0., nums=1., cards=1., tilt=0.) | v))
        for q in range(4):
            self.say("ABCD"[q], lambda q=q: SEAT[q][0] - 1.86, lambda q=q: SEAT[q][1] - .11, 32, SOFT, "cards")
            for p in range(4): self.say(lambda q=q, p=p: str(self.value(q, p)), lambda q=q, p=p: self.slot(q, p)[0], lambda q=q, p=p: self.slot(q, p)[1] - .125, 34, INK, lambda q=q, p=p: self["nums"] * self["cards"] * self.shine(q, p), weight="BOLD")
        for q in range(4):
            self.say(lambda q=q: str(STATES[min(self.k, 5)][q][self.piece(q)]), lambda q=q: self.way(q)[0], lambda q=q: self.way(q)[1] - .125, 34, INK, lambda q=q: self["nums"] * self.moving(q), weight="BOLD", z=24)
            self.say(lambda q=q: f"+{START[(q + 1) % 4][self.piece(q)]}", lambda q=q: self.slot((q + 1) % 4, self.piece(q))[0], lambda q=q: self.slot((q + 1) % 4, self.piece(q))[1] + (.93 if q in (3, 0) else -1.18), 30, INK, lambda q=q: self["nums"] * self.moving(q) * float(self.k < 3) * ease(.35, .6, self["h"] - self.k), weight="BOLD", z=24)
    k = property(lambda self: int(min(5, np.floor(self["h"] + 1e-6)))); piece = lambda self, q: (q - self.k) % 4
    def value(self, q, p): return START[q][p] if p and self["one"] > .5 else STATES[int(min(6, np.floor(self["h"] + 1e-6)))][q][p]
    def finished(self, q, p): h = int(np.floor(self["h"] + 1e-6)); return h >= 3 and not (p and self["one"] > .5) and any((p + 3 + j) % 4 == q for j in range(min(h - 3, 3) + 1))
    def shine(self, q, p):
        one = 1 if p == 0 else 1 - .86 * self["one"]; return one * (1 if self.finished(q, p) else 1 - .72 * self["stale"])
    def slot(self, q, p): x, y = SEAT[q]; return x + (p - 1.5) * (self.TW + (self.DX - self.TW) * self["gap"]) + .22, y
    def moving(self, q):
        f = self["h"] - self.k
        if self["h"] >= 6 or f < .02 or f > .985: return 0.
        return 1. if self["one"] < .5 or (self.piece(q) == 0) else 0.
    def way(self, q):
        """Where the tray on its way from chip q is: out of its slot, along the track, into the neighbour's."""
        p = self.piece(q); f = float(ease(0, 1, self["h"] - self.k)); (x, y), (X, Y) = self.slot(q, p), self.slot((q + 1) % 4, p)
        if q % 2: return x, mix(y, Y, f)
        lane = .82 * np.sign(y); return mix(x, X, float(ease(.12, .88, f))), y + (lane - y) * float(ease(0, .24, f) - ease(.76, 1, f))
    def paint(self, c, v):
        if not hasattr(self, "extra"): return
        if v["track"] > .01:
            for w, o in ((.62, .10), (.34, .16), (.05, .8)): ink(c, "#8A92A8" if w < .1 else "#C9D1E4", o * v["track"]); c.set_line_width(w); rounded(c, -4.35, -1.95, 8.7, 3.9, 1.2); c.stroke()
            for k in range(26):
                s = (k / 26 + self.time * .035) % 1 * 25.2; P = [(-4.35, 1.95), (4.35, 1.95), (4.35, -1.95), (-4.35, -1.95), (-4.35, 1.95)]; L = np.r_[0, np.cumsum([8.7, 3.9, 8.7, 3.9])]; x, y = (np.interp(s, L, [q[i] for q in P]) for i in (0, 1)); disc(c, x, y, .035, HOT, .8 * v["track"])
        for q in range(4):
            x, y = SEAT[q]; a = v["cards"]; rounded(c, x - 2.2, y - .72, 4.0, 1.44, .16); g = cairo.LinearGradient(0, y + .7, 0, y - .7); g.add_color_stop_rgba(0, *rgb("#2B3142"), a); g.add_color_stop_rgba(1, *rgb("#171B26"), a); c.set_source(g); c.fill_preserve(); ink(c, "#8A92A8", a); c.set_line_width(.035); c.stroke()
            for i in range(9): [stroke(c, [(x - 1.9 + i * .42, y + s * .72), (x - 1.9 + i * .42, y + s * .82)], .06, "#8A92A8", .8 * a) for s in (1, -1)]
            for p in range(4): px, py = self.slot(q, p); f = self.finished(q, p); tray(c, px, py, self.TW, self.TH, p, a * self.shine(q, p), float(f))
        for q in range(4):
            if self.moving(q): x, y = self.way(q); tray(c, x, y, self.TW, self.TH, self.piece(q), 1, float(v["h"] >= 3), 1.)
        if self.extra: self.extra(self, c, v)
    def hop(self, scene, n, travel=.85, rest=.3):
        for _ in range(n): scene.play(self.to("h", round(self["h"]) + 1.), run_time=travel, rate_func=LIN); rest and scene.wait(rest)


def hoop(c, x, y, r, n, t, a=1., size=1., wave=None, squash=1., bad=None):
    """n chips on a circle. Few: little chips. Many: a circle of light. Lights run round all the time."""
    if a < .01: return
    few = float(1 - ease(20, 70, n)); ink(c, "#C9D1E4", .13 * a); c.set_line_width(.34 * size); c.save(); c.translate(x, y); c.scale(1, squash); c.arc(0, 0, r, 0, 2 * np.pi); c.restore(); c.stroke()
    m = int(min(round(n), 420)); th = np.pi / 2 - 2 * np.pi * np.arange(m) / m; rad = np.clip(2.2 * r / max(n, 1), .022, .30) * size; pulse = .5 + .5 * np.cos(th * max(2, min(m // 4, 9)) + t * 5)
    for q, p in zip(th, pulse):
        px, py = x + r * np.cos(q), y + r * squash * np.sin(q); e = 0 if wave is None else np.exp(-((((np.pi / 2 - q) / (2 * np.pi) - wave + .5) % 1 - .5) / .03) ** 2)
        if few > .5: body(c, px, py, rad * 2.1, a, .35 + .5 * p)
        else: disc(c, px, py, rad * (1 + .5 * p + 2.6 * e), HOT, a * (.4 + .55 * p)); 
        if few <= .5 and e > .1: glow(c, px, py, .5 * e, HOT, .5 * a)
    if few < .5:
        for w, o in ((.26, .10), (.12, .22)): ink(c, HOT, o * a); c.set_line_width(w * size); c.save(); c.translate(x, y); c.scale(1, squash); c.arc(0, 0, r, 0, 2 * np.pi); c.restore(); c.stroke()


def hall(c, t, a=1., beat=0., eye=2.5, dark=0., tint=None, near=2.2, sway=0., H=1.9):
    """Rows of chips in a hall, running away into the distance. eye: height of the camera."""
    r = np.random.default_rng(4); ph = r.uniform(0, 6.28, (64, 90)); g = cairo.LinearGradient(0, H + .9, 0, H - 1.6); g.add_color_stop_rgba(0, *rgb("#3A4052"), 0); g.add_color_stop_rgba(.4, *rgb("#59617A"), .30 * a); g.add_color_stop_rgba(1, *rgb("#59617A"), 0); c.set_source(g); c.rectangle(-7.2, H - 1.6, 14.4, 2.5); c.fill()
    for j in range(63, -1, -1):
        z = near + j * .62; f = 5.2 / z; y = H - eye * f; y2 = H - eye * 5.2 / (z + .40); w = .78 * f; fog = np.exp(-j / 26)
        if y2 < -4.2: continue
        for i in range(-45, 45):
            x = (i + .5 + sway) * f * 1.05
            if abs(x) > 7.6: continue
            k = .30 + .70 * (.5 + .5 * np.sin(ph[j, i] + 2.3 * t)) * (1 - beat) + beat * .7 * max(0, np.cos(2.6 * t - .12 * j)); k *= 1 - dark; col = rgb("#2A3040") * (1 - k) + rgb(HOT) * k if tint is None else tint(i, j, k)
            q = .40 / .62 * 0 + f; s2 = 5.2 / (z + .40); x2 = (i + .5 + sway) * s2 * 1.05; ink(c, col, a * (.25 + .75 * fog)); c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); c.line_to(x2 + .39 * s2, y2); c.line_to(x2 - .39 * s2, y2); c.close_path(); c.fill()
            if j < 14:
                e = lambda p, q: (mix(x, x2, q) + p * mix(w, .78 * s2, q), mix(y, y2, q)); pts = [e(-.3, .2), e(.3, .2), e(.3, .8), e(-.3, .8), e(-.3, .2)]; stroke(c, pts, .012 * f, "#12141C", .5 * a)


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
