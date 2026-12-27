"""Pieces shared by the scenes of 4.7.

    Painted      a full-frame picture repainted from its numbers (as in 3.7); "a" is its light, so it fades like anything else
    books        a shelf of 1,000 spines, 8 rows of 125, from data/shelf.json. A title that's there only once glows gold
    REPL, KEEP   the ten shelves of the drawn run: each one replaced by the next, or all of them kept
    mini         a small model; page: a page of text as bars; church, rabbit: drawings on paper; bin_: the bin of 3.1; tank: the water of section 2
Gold is what's rare. Red is for errors and for what's lost. No blue except for one tail: no river is shown.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

read = lambda n: json.loads((DATA / n).read_text())
HEARD = read("word_times.json"); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, LEAF = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#EFE9DB"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); clip01 = lambda x: float(np.clip(x, 0, 1)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class S(TimedScene):
    """self.on("c1", "minus") waits until a word is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.4): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def close(self, end, t=.35):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(20)
def src(s): return cite(s).set_z_index(20)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]
def pop(m, s=1.15, t=.45): return m.animate(rate_func=there_and_back, run_time=t).scale(s)
def redraw(f): return always_redraw(f)
def plate(s, x, y, size=28, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .16, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color=DARK, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(12)
def cross(x, y, r=.4, w=10): return VGroup(*[Line(A(x - r, y - s * r), A(x + r, y + s * r), color=WRONG, stroke_width=w) for s in (1, -1)]).set_z_index(14)


# ---------------------------------------------------------------- painting
class Painted(ImageMobject):
    def __init__(self, fn, z=-5, live=False, **v):
        v = dict(a=1., **v) if "a" not in v else v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not (self.live and self["a"] > .003): return self
        self.last = now; al = clip01(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        self.pixel_array = self.paint(al); return self
    def paint(self, al):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); return out


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip01(a))
def stroke(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def shine(c, pts, w, color, a=1.): stroke(c, pts, w * 5, color, .07 * a); stroke(c, pts, w * 2.6, color, .13 * a); stroke(c, pts, w, color, a)
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def light(c, x, y, r, color, a=1.): [disc(c, x, y, r * k, color, a * .05) for k in (3.4, 2.7, 2.1, 1.6)]; disc(c, x, y, r, color, a)
def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)): c.arc(cx, cy, r, a * np.pi, (a + .5) * np.pi)
    c.close_path()
def box(c, x, y, w, h, r, fill, edge=None, a=1., lw=.02):
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill_preserve() if edge else c.fill()
    if edge: ink(c, edge, a); c.set_line_width(lw); c.stroke()
def dashes(c, a, b, w, color, o=1., on=.12, off=.1): ink(c, color, o); c.set_line_width(w); c.set_dash([on, off]); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke(); c.set_dash([])


# ---------------------------------------------------------------- pages, always as bars
def bars(seed, n=9):
    """The words of a page, as (row, start, width), one bar for a word."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        x, stop = 0., 1. if i < n - 1 else r.uniform(.4, .8)
        while x < stop - .05: w = min(r.uniform(.06, .20), stop - x); out.append((i, x, w)); x += w + .035
    return out


def page(c, x, y, w, h, seed, a=1., n=9, paper=LEAF, color="#4A4B52", lit=0., upto=1., wrong=(), title=True):
    """A page whose lower left corner is x, y. lit: how gold it is; upto: how much of it is written."""
    if a < .004: return
    rect(c, x + .02 * w, y - .025 * h, w, h, "#000000", .35 * a); rect(c, x, y, w, h, rgb(paper) * (1 - lit) + rgb(GOLD) * lit, a); m = .1 * w; top = y + h * (.90 if not title else .80); gap = (top - y - .05 * h) / n; q = bars(seed, n)
    if title: rect(c, x + m, y + h * .87, w * .5, h * .045, color, .9 * a)
    for k, (i, u, v) in enumerate(q[:int(np.ceil(len(q) * upto))]): rect(c, x + m + u * (w - 2 * m), top - (i + .72) * gap, v * (w - 2 * m), gap * .42, WRONG if k in wrong else color, a * (1 if k in wrong else .78))


def brick(c, x, y, w, h, a=1.): box(c, x - w / 2, y, w, h * .86, min(.05, h * .3), GOLD, None, a); rect(c, x - w / 2 + .04 * w, y + .04 * h, w * .92, h * .16, "#B98A2E", .55 * a)



# ---------------------------------------------------------------- the shelf
SH = read("shelf.json"); FIRST = np.array(SH["first"]); N, R_, C_ = 1000, 8, 125; W0, H0 = 12.6, 6.6


def _places():
    """Which title stands in which slot, for the first shelf and for the nine after it, replaced or kept. A title that survives stays where it was."""
    r = np.random.default_rng(4); clumps = []
    for t, n in enumerate(FIRST):
        while n > 0: k = min(n, int(r.integers(3, 8))) if n > 2 else n; clumps.append([t] * k); n -= k
    r.shuffle(clumps); first = np.array([t for q in clumps for t in q]); out = {}
    for name, key in (("repl", "drawn_replace"), ("keep", "drawn_keep")):
        cur, seq = first, [first]
        for k, cnt in enumerate(SH[key]):
            left = np.array(cnt).copy(); nxt = np.full(N, -1)
            for s_ in np.random.default_rng(50 + k).permutation(N):
                if left[cur[s_]] > 0: nxt[s_] = cur[s_]; left[cur[s_]] -= 1
            free = np.flatnonzero(nxt < 0); nxt[free] = np.repeat(np.arange(200), left); seq.append(nxt); cur = nxt
        out[name] = seq
    return out


_p = _places(); REPL, KEEP = _p["repl"], _p["keep"]; kinds = lambda s_: len(set(s_.tolist())); assert [kinds(q) for q in REPL[1:]] == [164, 141, 124, 110, 101, 88, 78, 74, 73] and kinds(KEEP[9]) == 149
single = lambda s_: np.bincount(s_, minlength=200)[s_] == 1
_t = np.random.default_rng(9); _base = [rgb(q) for q in ("#8E96A8", "#A39A8A", "#7F8B86", "#9A8C99", "#6F788C", "#B3AC9C", "#86807A", "#9FA9A4")]
TONE = np.array([np.clip(_base[_t.integers(0, 8)] * _t.uniform(.62, 1.02), 0, 1) for _ in range(200)]); TALL = _t.uniform(.74, .95, 200); BAND = _t.integers(0, 4, 200); TONE[0], TALL[0], BAND[0] = rgb("#C9CDD8"), .93, 1
JIT = np.random.default_rng(2).random(N)


def book_(c, x, y, w, h, t, a=1., gold=0., dim=0.):
    """One spine of title t standing at x, y (lower left)."""
    if a < .01: return
    hh = h * TALL[t]; col = TONE[t] * (1 - gold) + rgb(GOLD) * gold; col = rgb(BG) + (col - rgb(BG)) * (1 - dim)
    if gold > .05 and w > .3: [rect(c, x - .05 * k, y - .012 * k, w * .9 + .1 * k, hh + .05 * k, GOLD, .028 * gold * a * (1 - dim)) for k in range(1, 9)]
    elif gold > .05 and dim < .6: rect(c, x - w * .75, y - h * .03, w * 2.4, hh * 1.09, GOLD, .10 * gold * a * (1 - dim)); rect(c, x - w * .3, y, w * 1.5, hh * 1.04, GOLD, .22 * gold * a * (1 - dim))
    rect(c, x, y, w * .90, hh, col, a); d = col * .55 + rgb(BG) * .15
    if BAND[t] in (1, 3): rect(c, x, y + hh * .80, w * .90, hh * .06, d, a)
    if BAND[t] in (2, 3): rect(c, x, y + hh * .16, w * .90, hh * .06, d, a)


def boards(c, x, y, w, h, a=1.):
    p = h / R_
    for i in range(R_): rect(c, x - .08, y + i * p - .045 * p, w + .16, .055 * p, "#5B5144", a)
    for q in (x - .16, x + w + .06): rect(c, q, y - .05 * p, .10, h + .05 * p, "#4A4238", a)


def spot(k, x, y, w, h): i, j = divmod(k, C_); return x + j * w / C_, y + (R_ - 1 - i) * h / R_       # lower left corner of slot k; the first row is on top


def books(c, x, y, w, h, now, nxt=None, u=0., a=1., glow=1., dim=0., upto=1., only=None, wood=True, flash=True):
    """The shelf. nxt, u: the next shelf, and how far the change has got; upto: how much of it is filled; only(t): a title's own light, 0 to 1."""
    if a < .01: return
    if wood: boards(c, x, y, w, h, a)
    g0 = single(now); g1 = single(nxt) if nxt is not None else g0; bw, bh = w / C_, h / R_ * .93
    for k in range(int(N * min(1, upto))):
        X, Y = spot(k, x, y, w, h); t = now[k]; g = float(g0[k]); o = 1.
        if nxt is not None and u > 0:
            q = clip01((u * 1.35 - JIT[k] * .9) / .45)
            if nxt[k] != t:
                if q < .5:
                    o = 1 - 2 * q
                    if g and flash and q > 0: rect(c, X, Y, bw * .9, bh * TALL[t], WRONG, .8 * o * a); g *= 1 - q
                else: t, g, o = nxt[k], float(g1[k]), 2 * q - 1
            else: g = g + (float(g1[k]) - g) * q
        d = dim if only is None else 1 - (1 - dim) * only(t)
        book_(c, X, Y, bw, bh, t, a * o, g * glow, d)


_SP = {}
def sprite(key, slots, glow=1.):
    """A shelf as a ready picture, for scenes that show many."""
    if (key, glow) not in _SP:
        k = config.pixel_height / 8; s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((W0 + .5) * k), int((H0 + .3) * k)); c = cairo.Context(s_); c.translate(.25 * k, (H0 + .12) * k); c.scale(k, -k); rect(c, -.16, -.1, W0 + .32, H0 + .1, "#141722", 1); books(c, 0, 0, W0, H0, slots, glow=glow); s_.flush(); _SP[(key, glow)] = s_
    return _SP[(key, glow)]


def place(c, key, slots, x, y, w, h, a=1., dark=0., glow=1.):
    """The ready picture of a shelf, x, y its lower left corner."""
    if a < .01: return
    k = config.pixel_height / 8; s_ = sprite(key, slots, glow); c.save(); c.translate(x, y); c.scale(w / W0, h / H0); c.translate(-.25, H0 + .12); c.scale(1 / k, -1 / k); c.set_source_surface(s_); c.paint_with_alpha(a)
    c.restore()
    if dark > .01: rect(c, x - .16 * w / W0, y - .06, w * 1.026, h + .06, BG, dark * a)


# ---------------------------------------------------------------- models, bins, drawings
def mini(c, x, y, h=2., a=1., lit=0., seed=1, floors=6):
    """A small model, its foot at x, y."""
    w = h * .62; box(c, x - w / 2, y, w, h, .05 * h, "#171A24", INK, a, .03); s_ = h * .9 / floors; r = np.random.default_rng(seed)
    for k in range(floors):
        yy = y + h * .05 + s_ * k; box(c, x - w * .43, yy + s_ * .10, w * .86, s_ * .34, .02, "#8D95A9", None, .85 * a); box(c, x - w * .43, yy + s_ * .56, w * .86, s_ * .30, .02, "#5A6273", None, .9 * a)
        for j in range(5):
            if r.random() < lit: rect(c, x - w * .36 + j * w * .15, yy + s_ * .18, w * .09, s_ * .18, GOLD, a)


def bin_(c, x, y, w, h, a=1.):
    """The glass bin of 3.1, open at the top. x, y: lower left corner."""
    rect(c, x, y, w, h, "#1A1F2B", .55 * a)
def bin_front(c, x, y, w, h, a=1.):
    stroke(c, [(x, y + h), (x, y), (x + w, y), (x + w, y + h)], .05, "#A7B0C4", .85 * a); c.set_source_rgba(1, 1, 1, .055 * a); c.move_to(x + w * .12, y + h); c.line_to(x + w * .24, y + h); c.line_to(x + w * .10, y); c.line_to(x + .06, y); c.line_to(x + .06, y + h * .3); c.close_path(); c.fill()


def shape(c, pts, fill, edge=None, a=1., lw=.03):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); ink(c, fill, a); c.fill_preserve() if edge else c.fill()
    if edge: ink(c, edge, a); c.set_line_width(lw); c.stroke()
def oval(c, x, y, rx, ry, fill, a=1., rot=0., edge=None, lw=.03):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink(c, fill, a); c.fill_preserve() if edge else c.fill()
    if edge: ink(c, edge, a); c.set_line_width(lw); c.stroke()


def church(c, x, y, s=1., a=1., line="#4A4234", wall="#C3B99F", roof="#8D7F66"):
    """A parish church, its lower left corner at x, y; about 4.6 wide and 4.4 high at s = 1."""
    c.save(); c.translate(x, y); c.scale(s, s); L = .035
    shape(c, [(1.45, 0), (4.35, 0), (4.35, 1.25), (1.45, 1.25)], wall, line, a, L); shape(c, [(1.45, 1.25), (4.55, 1.25), (4.15, 2.25), (1.45, 2.25)], roof, line, a, L)
    for k in range(3): q = 1.85 + .85 * k; c.new_path(); c.move_to(q - .19, .28); c.line_to(q - .19, .72); c.curve_to(q - .17, .92, q - .05, 1.02, q, 1.06); c.curve_to(q + .05, 1.02, q + .17, .92, q + .19, .72); c.line_to(q + .19, .28); c.close_path(); ink(c, "#6B624F", a); c.fill_preserve(); ink(c, line, a); c.set_line_width(L); c.stroke(); stroke(c, [(q, .28), (q, 1.02)], .025, wall, a)
    for k in range(1, 6): stroke(c, [(1.5, 1.25 + k * .165), (4.52 - k * .066, 1.25 + k * .165)], .014, line, .45 * a)
    shape(c, [(0, 0), (1.5, 0), (1.5, 3.5), (0, 3.5)], wall, line, a, L)
    for k in range(4): shape(c, [(.0 + k * .4, 3.5), (.3 + k * .4, 3.5), (.3 + k * .4, 3.78), (.0 + k * .4, 3.78)], wall, line, a, L)
    for q in (1.35, 2.45): stroke(c, [(0, q), (1.5, q)], L, line, a)
    for q, z in ((.75, 2.7), (.75, 1.6)): shape(c, [(q - .16, z), (q + .16, z), (q + .16, z + .42), (q, z + .62), (q - .16, z + .42)], "#6B624F", line, a, L)
    shape(c, [(.45, 0), (1.05, 0), (1.05, .62), (.75, .98), (.45, .62)], "#5B4630", line, a, L); stroke(c, [(.75, 3.78), (.75, 4.45)], L, line, a); stroke(c, [(.60, 4.22), (.90, 4.22)], L, line, a)
    r = np.random.default_rng(3)
    for _ in range(34): q, z = r.uniform(.08, 1.3), r.uniform(.1, 3.3); stroke(c, [(q, z), (q + .14, z)], .014, line, .35 * a)
    c.restore()


def rabbit(c, x, y, s=1., tail="#2B2822", face=1, a=1., fur="#9B8260", line="#3A3226", hop=0.):
    """A jackrabbit whose feet stand at x, y; about 1.5 high at s = 1. hop: 0 to 1 through one jump."""
    j = np.sin(np.pi * hop); c.save(); c.translate(x, y + .55 * j * s); c.scale(s * face, s); c.rotate(.22 * np.cos(np.pi * hop) * (hop > 0)); L = .03
    oval(c, -.60, .42, .19, .17, tail, a, 0, line, L)
    oval(c, .30, .16 - .05 * j, .07, .24, fur, a, -.15 + .9 * j, line, L); oval(c, 0, .48, .55, .36, fur, a, .18, line, L); oval(c, -.27, .36, .30, .30, fur, a, 0, line, L); oval(c, -.16 - .22 * j, .07, .30, .08, fur, a, -.5 * j, line, L)
    for q, z in ((.40, .32), (.54, .10)): oval(c, q, 1.32, .085, .40, fur, a, z - .75 * j * .4, line, L); oval(c, q, 1.32, .035, .28, "#D9B9A0", a, z - .75 * j * .4)
    oval(c, .56, .84, .25, .20, fur, a, -.25, line, L); disc(c, .64, .89, .035, line, a); disc(c, .80, .81, .03, line, a); c.restore()


def spark(x, y, col=INK): return glow_dot(A(x, y), .07, col)


# ---------------------------------------------------------------- the tank, in trillions of tokens
FOOT = -3.35; UNIT = .046          # a trillion tokens, in frame units, at zoom 1
_w = np.random.default_rng(8); BITS = _w.random((620, 5))


def tank(m, c, v):
    """level, zoom, a glass of 560 trillion; towers t0, t1, t2; ghost levels at 200 and 300; pour, drip: streams from a model and from people."""
    z = v["zoom"]; t = m.time; Y = lambda q: FOOT + q * UNIT * z; half = 5.6 * (z ** .45); L = v["level"]; top = Y(L); g = v["glass"]; sway = lambda x: (.045 + .05 * v["rough"]) * np.sin(1.5 * x + 1.6 * t) + .025 * np.sin(3.7 * x - 2.3 * t)
    xs = np.linspace(-half, half, 90); c.save(); c.rectangle(-half, FOOT, 2 * half, 12); c.clip()
    c.move_to(-half, FOOT); [c.line_to(q, top + sway(q)) for q in xs]; c.line_to(half, FOOT); c.close_path(); c.clip()
    gr = cairo.LinearGradient(0, FOOT, 0, max(top, FOOT + .5)); gr.add_color_stop_rgba(0, .30, .285, .25, g); gr.add_color_stop_rgba(1, .50, .475, .41, g); c.set_source(gr); c.rectangle(-half, FOOT, 2 * half, 12); c.fill()
    hgt = max(top - FOOT, .01); n = int(np.clip(620 * hgt * half / 26, 60, 620))
    for k in range(n):
        q = BITS[k]; x = ((q[0] + .010 * t * (1 + q[2]) + .02 * np.sin(t * .7 + 9 * q[1])) % 1 * 2 - 1) * half; y = FOOT + ((q[1] + .008 * np.sin(t * .9 + 20 * q[2]))) * hgt; s_ = (.075 + .07 * q[3]); c.save(); c.translate(x, y); c.rotate(3 * q[4] + .4 * np.sin(t * .6 + 7 * q[0])); rect(c, -s_ * .75, -s_, 1.5 * s_, 2 * s_, LEAF, (.16 + .34 * q[2]) * g); rect(c, -s_ * .45, s_ * .3, .9 * s_, .22 * s_, "#4A4B52", .5 * g); rect(c, -s_ * .45, -s_ * .2, .9 * s_, .22 * s_, "#4A4B52", .5 * g); c.restore()
    c.restore(); stroke(c, [(q, top + sway(q)) for q in xs], .035, LEAF, .95 * g)
    for q, o in ((200, v["g2"]), (300, v["g3"])):
        if o > .01: rect(c, -half, Y(q - 100), 2 * half, (Y(q) - Y(q - 100)) * o, "#807A69", .42 * g); dashes(c, (-half, Y(q - 100) + (Y(q) - Y(q - 100)) * o), (half, Y(q - 100) + (Y(q) - Y(q - 100)) * o), .03, LEAF, .8 * o * g, .2, .14)
    for k, (q, x) in enumerate(((.3, -3.4), (15, -.55), (33, 2.3))):
        u = v[f"t{k}"]
        if u > .01:
            w = 1.35 * z ** .45; h = q * UNIT * z * u; rect(c, x * z ** .45 - w / 2 - .05, FOOT, w + .1, h + .05, "#0E1017", .8 * g); box(c, x * z ** .45 - w / 2, FOOT, w, max(h, .014), min(.05, h / 3), "#E9EDF5", None, g); n_ = max(1, int(h / .17))
            for i in range(1, n_): stroke(c, [(x * z ** .45 - w / 2 + .06, FOOT + i * h / n_), (x * z ** .45 + w / 2 - .06, FOOT + i * h / n_)], .02, "#7C8496", .7 * g)
    e = min(4.6, Y(560)); stroke(c, [(-half, e), (-half, FOOT), (half, FOOT), (half, e)], .06, "#A7B0C4", .9 * g); rect(c, -half + .16, FOOT + .2, .10, e - FOOT - .3, "#FFFFFF", .07 * g)
    for q in range(100, 501, 100):
        if v["scale"] > .01 and Y(q) < 4.1: stroke(c, [(half - .30, Y(q)), (half, Y(q))], .03, "#A7B0C4", v["scale"] * g)


TANK = dict(level=100., zoom=1., glass=1., rough=0., g2=0., g3=0., t0=0., t1=0., t2=0., scale=1.)


# ---------------------------------------------------------------- the hall: every shelf stays, the first one glows at the far end
def hall(c, n, a=1., first=1., rest=1., x=0., y=-3.55, w=9., h=3.2):
    """n: how many shelves stand in front of the first (may be a fraction while one arrives)."""
    n0 = int(np.ceil(n - 1e-6)); back = min(1., n); s0 = mix(1., .70, back); fw, fh = w * s0, h * mix(1., .70, back); fy = mix(y, y + h + .20 * 8 + .12 - .05, clip01(n / 2.) if n < 2 else 1.) if n < 9 else y + h + .20 * 8 + .07
    if first > .6 and n > .3:
        for k in (4, 3, 2, 1): rect(c, x - fw / 2 - .12 * k, fy - .1 * k, fw + .24 * k, fh + .2 * k, GOLD, .035 * first * a)
    place(c, "r0", REPL[0], x - fw / 2, fy, fw, fh, a, dark=1 - first)
    for k in range(1, n0 + 1):                           # k = 1 stands right in front of the first one
        d = max(0., n - k); e = clip01(n - k + 1); s_ = 1 - .028 * d; yy = y + .20 * d; q = place(c, f"k{k}", KEEP[k], x - w * s_ / 2 + (1 - e) * 9, yy, w * s_, h * (1 - .012 * d), a * clip01(e * 3), dark=clip01(.10 * min(d, 3) + 1 - rest))
def far(y=-3.55, h=3.2, w=9., x=0.): return x - w * .35, y + h + 1.67, w * .70, h * .70          # where the first shelf stands in a full hall
