"""Pieces shared by the scenes of 9.4. The clock, `Painted`, `Word`, the tiles and the hand come from 9.1; the city of lamps has a file of its own, lamps.py.

    pages     the whole strip, folded into rows of small pages. The first one carries the gold line
    slip      what a compaction leaves
    table     the garden table with twelve plates and one big one
    cake      one cake. The marzipan cake is pale green
    Meter     the bar beside the city. Its number comes from lamps.share, and is worked out before anything is painted
Gold is only the line about Mia. White is for shares and scores, red for the wrong cake and for deleted mail. No blue, because we never look at the river.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
from hand import hand, grip
import lamps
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

def paste(c, a, x, y, w, h, o=1.):
    b = np.ascontiguousarray(a[..., [2, 1, 0, 3]]); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / a.shape[1], -h / a.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(0, 0, a.shape[1], a.shape[0]); c.clip(); c.paint_with_alpha(clip(o)); c.restore()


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


# ---------------------------------------------------------------- small things
GOLDB, CREAM, INKB, RED = "#FFE680", "#F1E9D6", "#23242B", WRONG
_rnd = np.random.default_rng(12).random((400, 5))
def poly(c, P, color, a=1.): ink(c, color, a); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
def oval(c, x, y, rx, ry, color, a=1.):
    if a < .004 or rx <= 0 or ry <= 0: return
    c.save(); c.translate(x, y); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink(c, color, a); c.fill()
def shade(c, x0, y0, x1, y1, stops): g = cairo.LinearGradient(x0, y0, x1, y1); [g.add_color_stop_rgba(t, *rgb(k), a) for t, k, a in stops]; c.set_source(g)
def leaf(c, x, y, w, h, a=1., lines=6, seed=0, tone=CREAM, gold=0., title=None, dim=0., skip=0.):
    """A page with writing on it. gold: how strongly its third line shines."""
    if a < .01: return
    t = rgb(tone) * (1 - .72 * dim); rect(c, x + .03 * w, y - .03 * w, w, h, "#000000", .35 * a); rect(c, x, y, w, h, t, a); r = _rnd[(seed * 7) % 300: (seed * 7) % 300 + lines, 0]; g = h * .82 / lines; top = y + h * .41
    if title is not None: q = min(1., w * .86 / title.w, h * .16 / title.cap); title.draw(c, x - w * .43, top - .10 * h, q, a, INKB, left=True); top -= h * (.22 + skip); g = h * (.60 - skip) / lines
    for i in range(lines):
        lw = w * .82 * (.5 + .48 * r[i]); Y = top - (i + .6) * g
        if gold > .01 and i == 2: glow(c, x, Y, w * (.9 + .4 * gold), GOLDB, .75 * gold * a); rect(c, x, Y, w * .86, g * .72, GOLDB, gold * a)
        rect(c, x - w * .41 + lw / 2, Y, lw, g * .34, mix(rgb("#8B8470") * (1 - .6 * dim), rgb(INKB), gold * (i == 2)), a)


COLS, ROWSN = 25, 8
def page_at(i, x0=-6.55, x1=6.55, y0=3.05, y1=-3.05): return x0 + (i % COLS) * (x1 - x0) / (COLS - 1), y0 + (i // COLS) * (y1 - y0) / (ROWSN - 1)
def pages(m, c, v):
    """The strip of two hundred pages, folded into eight rows. n: how many are there. gold: the first page's third line. dim: the pages go dark. beam 0..1: a light that runs from the last page (0) to the first (1). qx, qy, k: middle and size. flat: the press on it."""
    a, dim = v["a"], v.get("dim", 0.); c.save(); c.translate(v.get("qx", 0.), v.get("qy", 0.)); k = v.get("k", 1.); c.scale(k, k * (1 - v.get("flat", 0.))); at = 199 * (1 - v.get("beam", -1)) if 0 <= v.get("beam", -1) <= 1 else None
    for i in range(int(np.ceil(v["n"]))):
        x, y = page_at(i); s = ease(0, 1, v["n"] - i); near = 0. if at is None else float(np.exp(-((i - at) / 5) ** 2)); first = i == 0 and v["gold"] > .01
        if near > .03: glow(c, x, y, .9, "#FFFFFF", .6 * near * a)
        leaf(c, x, y, .43, .66, a * s, 6, i, dim=0. if first else dim * (1 - near), gold=v["gold"] if first else 0.)
    if at is not None: x, y = page_at(at) if at % COLS < COLS - 1 else page_at(int(at)); glow(c, x, y, 1.7, "#FFFFFF", .55 * a)
    if v["gold"] > .01 and v["n"] >= 1: x, y = page_at(0); glow(c, x, y, 1.9, GOLDB, .5 * v["gold"] * a); leaf(c, x, y, .43 * (1 + .5 * v["gold"]), .66 * (1 + .5 * v["gold"]), a, 6, 0, gold=v["gold"])
    c.restore()


# ---------------------------------------------------------------- cakes
CAKES = dict(apple=("#C98A4B", "#E3B36D"), chocolate=("#4B2C20", "#6A3F2C"), cherry=("#F2DDD8", "#FBEFEA"), carrot=("#B8733A", "#F4EBDC"), marzipan=("#A9C98F", "#BFDCA4"), cheese=("#D9B878", "#F6E9C6"), plum=("#8A5B4A", "#6E3C5C"), lemon=("#EFE3B4", "#F8F2D4"), strawberry=("#F3D2CC", "#FBE9E4"))
def cake(c, x, y, k, kind, a=1., candles=0., lit=0., time=0., stand=1.):
    """One cake, about 3 wide and 1.7 high at k = 1, its foot at y."""
    side, top = (rgb(q) for q in CAKES[kind]); c.save(); c.translate(x, y); c.scale(k, k)
    if stand: oval(c, .06, -.10, 1.95, .34, "#000000", .35 * a); oval(c, 0, 0, 1.9, .34, "#AAB2C2", a); oval(c, 0, .05, 1.84, .31, "#E7ECF4", a)
    w, h, e = 1.5, 1.05, .30; g = cairo.LinearGradient(-w, 0, w, 0); [g.add_color_stop_rgba(t, *np.clip(side * f, 0, 1), a) for t, f in ((0, .62), (.3, 1.08), (.6, .95), (1, .55))]; c.set_source(g)
    c.save(); c.scale(1, e / w); c.new_path(); c.arc(0, .06 * w / e, w, np.pi, 2 * np.pi); c.restore(); c.line_to(w, h); c.line_to(-w, h); c.close_path(); c.fill(); oval(c, 0, h, w, e, top, a); oval(c, -.25, h + .04, w * .72, e * .62, "#FFFFFF", .16 * a)
    if kind in ("cherry", "strawberry", "marzipan", "lemon", "plum", "carrot", "chocolate"):
        for i in range(9):
            t = 2 * np.pi * i / 9 + .2; X, Y = 1.12 * np.cos(t), h + .22 * np.sin(t); q = {"cherry": "#B3203A", "strawberry": "#C93A44", "marzipan": "#F6F0DE", "lemon": "#F3D86B", "plum": "#4E2745", "carrot": "#E08435", "chocolate": "#8C5A3E"}[kind]; oval(c, X, Y + .05, .13, .10 if kind != "marzipan" else .055, q, a); oval(c, X - .04, Y + .09, .04, .025, "#FFFFFF", .5 * a)
    if kind == "marzipan":                                                # a rose of marzipan
        for r, q in ((.34, "#D98C93"), (.25, "#E9A5A9"), (.16, "#F5C4C4"), (.07, "#D98C93")): oval(c, 0, h + .20 + (.34 - r) * .4, r, r * .62, q, a)
    if kind == "apple": [stroke(c, [(-1.1 + .44 * i, h - .16), (-.9 + .44 * i, h + .18)], .06, "#A86B2F", .8 * a) for i in range(6)]
    if kind == "chocolate": [poly(c, [(-w + .33 * i, h - .02), (-w + .33 * i + .30, h - .02), (-w + .33 * i + .15, h - .22 - .22 * _rnd[i, 1])], "#5B3424", a) for i in range(9)]
    for i in range(int(candles)):
        t = 2 * np.pi * i / 12; X, Y = 1.0 * np.cos(t), h + .19 * np.sin(t); rect(c, X, Y + .22, .06, .44, "#F4F6FA", a); o = clip(lit * 14 - i)
        if o > .01: f = 1 + .15 * np.sin(9 * time + 2 * i); glow(c, X, Y + .56, .55, "#FFD28A", .75 * o * a); oval(c, X, Y + .56, .045, .12 * f, "#FFF3C9", o * a)
    c.restore()


def garden(m, c, v):
    """A long table on the lawn. food 0..1 fills eleven... twelve plates. big: what stands on the big plate: 0 nothing, 1 the cake `m.kind`. lit: candles. call: the empty plate glows. night 0..1."""
    a, nt, t = v["a"], v.get("night", 0.), m.time; k = 1 - .55 * nt
    q = lambda s: rgb(s) * (1 - nt) + rgb(s) * np.array([.40, .37, .41]) * nt
    shade(c, 0, 4, 0, .6, [(0, ManimColor(q("#8FB6C9")), a), (1, ManimColor(q("#DCE5CF")), a)]); c.rectangle(-7.2, .4, 14.4, 3.7); c.fill()
    for i in range(26): u = _rnd[i]; oval(c, -7.4 + 15 * i / 25, 1.25 + .5 * u[0], .9 + .4 * u[1], .9 + .5 * u[2], q(["#4F7A4A", "#5C8A52", "#416B43"][i % 3]), a)
    shade(c, 0, 1.2, 0, -4, [(0, ManimColor(q("#7FA561")), a), (1, ManimColor(q("#4E7A3E")), a)]); c.rectangle(-7.2, -4.1, 14.4, 5.3); c.fill()
    pts = [(-7.2 + 14.4 * i / 40, 3.45 - .75 * np.sin(np.pi * ((i / 40 * 2) % 1))) for i in range(41)]; stroke(c, pts, .025, q("#3A3A3A"), a)
    for i in range(1, 40, 2): x, y = pts[i]; flag = ["#E8EDF5", "#C9D2E2", "#F4F6FA"][i // 2 % 3]; poly(c, [(x - .19, y), (x + .19, y), (x + .02 * np.sin(t * 2 + i), y - .42)], q(flag), a); nt > .02 and glow(c, x, y - .05, .5, "#FFD28A", .7 * nt * a)
    poly(c, [(-5.6, .75), (5.6, .75), (7.6, -3.2), (-7.6, -3.2)], "#000000", .22 * a); shade(c, 0, .9, 0, -2.9, [(0, ManimColor(q("#E9EDF2")), a), (1, ManimColor(q("#FBFCFE")), a)]); c.move_to(-5.3, .9); c.line_to(5.3, .9); c.line_to(7.0, -2.75); c.line_to(-7.0, -2.75); c.close_path(); c.fill(); poly(c, [(-7.0, -2.75), (7.0, -2.75), (7.0, -3.35), (-7.0, -3.35)], q("#C4CBD6"), a)
    spots = [(-4.35 + 1.74 * i, .42, .62) for i in range(6)] + [(-5.5 + 2.2 * i, -2.05, .82) for i in range(6)]; FOOD = ["#7FA05A", "#D9A25A", "#C9604E", "#8DB06A", "#E3C79A", "#B5794B"]
    for i, (x, y, r) in enumerate(spots):
        oval(c, x + .05, y - .06, r, r * .36, "#000000", .20 * a); oval(c, x, y, r, r * .36, q("#D5DBE5"), a); oval(c, x, y + .015, r * .74, r * .25, q("#FFFFFF"), a); f = clip(v["food"] * 13 - i)
        if f > .01: [oval(c, x + .30 * r * np.cos(j * 2.1 + i), y + .07 + .10 * r * np.sin(j * 2.1 + i) + .3 * (1 - f), r * .27, r * .17, q(FOOD[(i + j) % 6]), f * a) for j in range(4)]
    if v.get("call", 0) > .01: glow(c, 0, -.70, 3.2, "#FFFFFF", .75 * v["call"] * a)
    oval(c, .08, -.92, 2.15, .60, "#000000", .22 * a); oval(c, 0, -.82, 2.1, .58, q("#CBD3DF"), a); oval(c, 0, -.79, 1.65, .43, q("#F7F9FC"), a)
    if v.get("big", 0) > .01: cake(c, 0, -.90 + 1.6 * (1 - ease(0, 1, v["big"])), 1.28, m.kind, a * clip(v["big"] * 2), 12 if v.get("cand", 0) > .5 else 0, v.get("lit", 0.), t, 0); nt > .1 and glow(c, 0, .6, 7.0, "#FFC670", .42 * v.get("lit", 0.) * a)


# ---------------------------------------------------------------- the message and the slip
class Letter(Painted):
    """Lines of writing on paper that appear one after another. n: how many are there. gold: line `mark` is under the marker. gap: opens an empty line before line `hole`. seek -1..n: a light over a line."""
    def __init__(self, lines, x=0., y=0., w=13.2, size=46, pitch=1.18, mark=None, hole=None, layer=-5, bold=(), **v):
        self.words = [Word(s, size, INKB, "BOLD" if i in bold else "SEMIBOLD") for i, s in enumerate(lines)]; self.w, self.pitch, self.mark, self.hole = w, pitch, mark, hole; super().__init__(Letter.paint, layer, **(dict(n=float(len(lines)), gold=0., gap=0., seek=-9., find=0., px=x, py=y, k=1.) | v))
    def paint(self, c, v):
        a, L = v["a"], len(self.words); h = L * self.pitch + .8 + v["gap"] * self.pitch; c.translate(v["px"], v["py"]); c.scale(v["k"], v["k"]); w = self.w; rect(c, .12, -.12, w, h, "#000000", .4 * a); shade(c, 0, h / 2, 0, -h / 2, [(0, "#FBF5E6", a), (1, "#E9DFC6", a)]); c.rectangle(-w / 2, -h / 2, w, h); c.fill()
        if self.mark is not None and v["gold"] > .01: glow(c, 0, h / 2 - .4 - (self.mark + .5) * self.pitch, w * .62, GOLDB, .35 * v["gold"] * a)
        for i, q in enumerate(self.words):
            y = h / 2 - .4 - (i + .5 + (v["gap"] if self.hole is not None and i >= self.hole else 0)) * self.pitch; p = clip(v["n"] - i); k = min(1., (w - 1.) / q.w); x0 = -w / 2 + .5
            if p < .005: continue
            if i == self.mark and v["gold"] > .01: rect(c, x0 + (q.w * k + .3) / 2 * v["gold"] - .15, y, (q.w * k + .3) * v["gold"], self.pitch * .74, GOLDB, a)
            c.save(); c.rectangle(-w / 2, y - self.pitch, .5 + q.w * k * p + .06, 2 * self.pitch); c.clip(); q.draw(c, x0, y, k, a, left=True); c.restore()
        if v["gap"] > .02 and self.hole is not None: y = h / 2 - .4 - (self.hole + .5 * v["gap"]) * self.pitch; rect(c, 0, y, w - .7, self.pitch * .74 * v["gap"], "#2A2720", .92 * a)
        if v["seek"] > -1: y = h / 2 - .4 - (v["seek"] + .5) * self.pitch; glow(c, -w * .2 + .8 * np.sin(3 * self.time), y, 2.6, "#FFFFFF", .8 * a); halo(c, 0, y, w - .6, self.pitch * .7, "#FFFFFF", 1.1 * a, .3)


def slab(c, x, y, w, h, a=1.):
    """A steel plate of the press."""
    shade(c, 0, y + h / 2, 0, y - h / 2, [(0, "#8D97AB", a), (.12, "#5C657A", a), (.85, "#3A4254", a), (1, "#1D222E", a)]); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill(); [disc(c, x - w / 2 + .5 + i * (w - 1) / 9, y, .10, "#7E889D", a) for i in range(10)]
def envelope(c, x, y, w, h, bad=0., a=1.):
    f = mix(rgb("#D9DEE8"), rgb(RED), bad); rect(c, x + .04 * w, y - .04 * w, w, h, "#000000", .35 * a); rect(c, x, y, w, h, f, a); stroke(c, [(x - w / 2, y + h / 2), (x, y - .05 * h), (x + w / 2, y + h / 2)], .035 * w, f * .55, a)
    if bad > .5: s = .22 * h; stroke(c, [(x - s, y - s - .06 * h), (x + s, y + s - .06 * h)], .07 * h, "#FFFFFF", a); stroke(c, [(x + s, y - s - .06 * h), (x - s, y + s - .06 * h)], .07 * h, "#FFFFFF", a)
def almond(c, x, y, k, turn, a=1.):
    c.save(); c.translate(x, y); c.rotate(turn); c.scale(k, k); c.move_to(0, .62); c.curve_to(.42, .30, .40, -.45, 0, -.5); c.curve_to(-.40, -.45, -.42, .30, 0, .62); ink(c, "#A9683A", a); c.fill_preserve(); ink(c, "#6E3F20", a); c.set_line_width(.045); c.stroke(); [stroke(c, [(q, .30 - abs(q)), (q * 1.25, -.32 + abs(q) * .5)], .028, "#7D4A28", .8 * a) for q in (-.18, -.06, .06, .18)]; c.restore()


# ---------------------------------------------------------------- 9.2's loop, small
def ball(c, x, y, r, a=1., t=0., busy=0.):
    glow(c, x, y, 1.9 * r, WARM, (.12 + .30 * busy) * a); disc(c, x, y, r, "#59617A", a); disc(c, x, y, .94 * r, "#151925", a)
    for i in range(18): u, z, w = _rnd[60 + i, :3]; q = t * (.3 + .5 * z) + 6.28 * u; d = r * (.2 + .5 * w); disc(c, x + d * np.cos(q), y + d * np.sin(q * .8 + z), .06 * r * (1 + z), WARM, (.25 + .65 * busy) * a)
    g = cairo.RadialGradient(x - .35 * r, y + .42 * r, 0, x - .35 * r, y + .42 * r, .8 * r); g.add_color_stop_rgba(0, .8, .85, .95, .55 * a); g.add_color_stop_rgba(1, .8, .85, .95, 0); c.set_source(g); c.new_path(); c.arc(x, y, .94 * r, 0, 7); c.fill()
def screen(c, x, y, r, a=1.):
    box(c, x, y + .12 * r, 2.0 * r, 1.42 * r, .10 * r, "#8A93A8", a); box(c, x, y + .12 * r, 1.82 * r, 1.24 * r, .06 * r, "#0C0E15", a); rect(c, x, y - .69 * r, .32 * r, .26 * r, "#8A93A8", a); box(c, x, y - .86 * r, r, .13 * r, .05 * r, "#8A93A8", a); stroke(c, [(x - .6 * r, y + .42 * r), (x - .38 * r, y + .24 * r), (x - .6 * r, y + .06 * r)], .085 * r, INK, a); rect(c, x, y + .06 * r, .42 * r, .09 * r, INK, a)
def ring(c, x, y, R, u, a=1., t=0.):
    """u: rounds run so far."""
    at = lambda q: (x + R * np.cos(-np.pi / 2 - 2 * np.pi * q), y + R * np.sin(-np.pi / 2 - 2 * np.pi * q)); P = [at(k / 90) for k in range(91)]; lw = .10 * R ** .5
    for k, o in ((3.6, .06), (2.2, .12), (1., .9)): stroke(c, P, lw * k, WARM, o * a)
    [disc(c, *at(u - .012 * k), lw * (1.25 - .04 * k), WARM, .5 * (1 - k / 22) * a) for k in range(22)]; X, Y = at(u); glow(c, X, Y, 6 * lw, WARM, .9 * a); disc(c, X, Y, 1.3 * lw, "#FFFFFF", a); s = .34 * R; leaf(c, *at(0), 1.1 * s, 1.45 * s, a, 4, 2); ball(c, *at(1 / 3), s, a, t, .5); screen(c, *at(2 / 3), s, a)
def clock(c, x, y, r, hours, a=1.):
    disc(c, x + .06, y - .06, r, "#000000", .35 * a); disc(c, x, y, r, "#7C8496", a); disc(c, x, y, r * .92, "#F4F1E8", a); [stroke(c, [(x + .80 * r * np.sin(q), y + .80 * r * np.cos(q)), (x + .88 * r * np.sin(q), y + .88 * r * np.cos(q))], .05 * r, "#4A4D57", a) for q in np.arange(12) * np.pi / 6]
    for q, l, w in ((hours / 12, .48, .10), (hours % 1, .74, .065)): q = 2 * np.pi * q; stroke(c, [(x, y), (x + l * r * np.sin(q), y + l * r * np.cos(q))], w * r, "#23242B", a)


# ---------------------------------------------------------------- the city and its bar
DIG = {}
def digits():
    if not DIG: DIG.update({s: Word(s, 60, INK) for s in "0123456789%,"})
def number(c, s, x, y, k=1., a=1., color=INK, left=False):
    w = sum(DIG[q].w + .06 for q in s) * k; X = x if left else x - w / 2
    for q in s: d = DIG[q]; c.save(); d.draw(c, X, y, k, a, color, left=True); c.restore(); X += (d.w + .06) * k
class City(Painted):
    def __init__(self, layer=-6, **v): super().__init__(lamps.city, layer, **(dict(n=3., lead=8., d=30., tilt=36., turn=20., gx=-1., gy=-.4, reach=14., wave=1e4, dim=1.) | v))
    def tick(self, dt): self.drift = getattr(self, "drift", 0.) + dt * .8          # the flight never quite stops
class Meter(Painted):
    """The gold lamp's share as a white bar, and the number of words. Both numbers are worked out in tick, from the city's own dials, before painting."""
    def __init__(self, city, x=5.5, layer=5, **v):
        digits(); self.city, self.x = city, x; self.part = self.count = 0.; self.nuts = Word("“nuts”", 46, "#FFE680"); self.unitw = Word("words", 42, SOFT); self.tick(0); super().__init__(Meter.paint, layer, **(dict(words=1.) | v))
    def tick(self, dt): self.part = lamps.share(self.city["n"], self.city["lead"]); q = 10 ** self.city["n"]; self.count = int(round(q, -3)) if q > 9500 else int(round(q, -2)) if q > 1050 else int(round(q))
    def paint(self, c, v):
        a, x = v["a"], self.x; box(c, x, 0, 2.6, 7.6, .25, "#0C0E16", .85 * a); rect(c, x, .60, 1.2, 4.1, "#2A3040", a); h = 4.1 * self.part; rect(c, x, -1.45 + h / 2, 1.2, h, "#F5F5F5", a); number(c, f"{round(100 * self.part)}%", x, 3.18, 1.0, a); self.nuts.draw(c, x, -1.90, 1., a); s = f"{self.count:,}"; k = min(.85, 2.3 / sum(DIG[q].w + .06 for q in s)); number(c, s, x, -2.68, k, a * v["words"], INK); self.unitw.draw(c, x, -3.36, 1., a * v["words"])


# ---------------------------------------------------------------- words over a picture
def card(s, x, y, size=44, color=INK, edge=EDGE): return plate(s, x, y, size, color, edge).set_z_index(24)
def quote(rows, who, y=.2, size=46, mark=None, w=12.4, gap=.95):
    """A sentence from a paper on a lit page. mark: (row, words) to go under a white marker."""
    h = len(rows) * gap + 1.9; g = VGroup(sheet(w, h).move_to([0, y, 0])); top = y + h / 2 - .95; L = [label(r, 0, top - gap * i, size, INKB, "SEMIBOLD") for i, r in enumerate(rows)]; g.add(*L, label(who, 0, y - h / 2 + .42, 28, "#5B5748")); return g.set_z_index(26)
def under(m, piece, color="#23242B", buff=.10):
    """A thick line under part of a label. Letters that were joined into one shape are taken to stand before that part."""
    f = m.text.replace(" ", ""); p = piece.replace(" ", ""); g = m.family_members_with_points(); i = f.index(p) + len(g) - len(f); q = VGroup(*g[i:i + len(p)]); return Line([q.get_left()[0], q.get_bottom()[1] - buff, 0], [q.get_right()[0], q.get_bottom()[1] - buff, 0], stroke_width=9, color=color).set_z_index(27)


# ---------------------------------------------------------------- the strip at work, the baker's list, the request
BOARD = ["apple", "chocolate", "cherry", "carrot", "marzipan", "cheese", "plum", "lemon", "strawberry"]; PRICE = [34, 38, 36, 32, 39, 35, 33, 34, 37]
class Race(Painted):
    """The hand lays page after page on the strip. u: pages laid so far."""
    def __init__(self, **v):
        digits(); self.names = [Word(s, 60, INKB) for s in ("Band 1", "Band 2", "Parking", "Band 3", "Tents", "Band 4", "Rules", "Band 5")]; self.sub = [Word(s, 54, INKB) for s in ("€900", "€1,200", "zone B", "€750", "6 × 12 m", "€1,450", "page 3", "€820")]; self.pg = Word("pages", 44, SOFT); self.one = Word("page", 44, SOFT); self.said = "0"; self.turns = 0.; super().__init__(Race.paint, -5, **(dict(u=0., count=1., hours=2., hand=1.) | v))
    def tick(self, dt): self.said = str(int(round(self["count"]))); self.turns = .1 + self["u"] * .5
    def paint(self, c, v):
        a, u = v["a"], v["u"]; i = int(u); f = u - i; y = -1.50; W, H, P = 3.1, 3.55, 3.35; rect(c, 0, y, 14.6, 3.95, DARK, a); [stroke(c, [(-7.3, y + s * 1.975), (7.3, y + s * 1.975)], .03, EDGE, a) for s in (-1, 1)]; slide = ease(.58, 1., f); put = f > .40; slow = v["hand"]
        for j in range(max(0, i - 5), i + 1):
            x = 1.9 - (i - j + slide) * P + P * .0
            if j == i and not put: continue
            leaf(c, x, y, W, H, a, 5, j, title=self.names[j % 8], skip=.18); q = self.sub[j % 8]; q.draw(c, x - W * .43, y + .36, min(.72, W * .8 / q.w), a, "#6B5B34", left=True)
        ring(c, 0, 2.15, 1.18, self.turns, a, self.time); clock(c, -4.7, 2.15, 1.32, v["hours"], a); number(c, self.said, 4.7, 2.45, 1.45, a); (self.one if self.said == '1' else self.pg).draw(c, 4.7, 1.35, 1., a)
        if slow > .01 and f > 0:
            w, l = grip(f); aim = np.array([1.9 + .8, y - .9 + .5 * l]); base = np.array([13.5, -6.0]); at = base + (aim - base) * w
            if not put: q = self.names[i % 8]; X, Y = at[0] - .8, at[1] + .9; leaf(c, X, Y, W, H, a * slow, 5, i, title=q, skip=.18); s = self.sub[i % 8]; s.draw(c, X - W * .43, Y + .36, min(.72, W * .8 / s.w), a * slow, "#6B5B34", left=True)
            hand(c, self.px, at, base, "press", a * slow, k=1.6)


class Board(Painted):
    """The baker's nine cakes. at: where the light is (0 to 8). lit: how strong it is."""
    def __init__(self, names=BOARD, prices=PRICE, **v): self.k, self.w = names, [Word(f"{n}  €{p}", 40, INK) for n, p in zip(names, prices)]; super().__init__(Board.paint, -5, **(dict(at=0., lit=0., only=0.) | v))
    def spot(self, i): return -4.55 + 4.55 * (i % 3), 2.55 - 2.42 * (i // 3)
    def paint(self, c, v):
        a = v["a"]
        for i, n in enumerate(self.k):
            x, y = self.spot(i); near = v["lit"] * clip(1 - abs(v["at"] - i) * 1.2); near > .01 and halo(c, x, y, 4.0, 2.05, "#FFFFFF", 1.3 * near * a, .4); box(c, x, y, 4.3, 2.26, .2, mix(rgb("#1D2230"), rgb("#454E66"), near), a * (1 - .6 * v["only"] * (near < .5))); cake(c, x, y - .36, .70, n, a * (1 - .75 * v["only"] * (near < .5))); self.w[i].draw(c, x, y - .80, min(1., 3.85 / self.w[i].w), a * (1 - .75 * v["only"] * (near < .5)))


class Request(Painted):
    """The cake that was chosen, the request on the strip below it, and the hand that waits. come: the hand. wait: the glow."""
    def __init__(self, kind, words_, **v): self.kind = kind; self.tl = [Tile(s, q, 46) for s, q in words_]; super().__init__(Request.paint, -5, **(dict(n=0., come=0., wait=0., ks=1.72) | v))
    def paint(self, c, v):
        a = v["a"]; glow(c, 0, 1.4, 5.2, "#FFFFFF", (.18 + .10 * v["wait"] * np.sin(2.2 * self.time)) * a); cake(c, 0, -.10 + .25 * (v['ks'] > 1.5), v['ks'], self.kind, a); y = -2.05; rect(c, 0, y, 14.6, 2.0, DARK, a); [stroke(c, [(-7.3, y + s), (7.3, y + s)], .03, EDGE, a) for s in (-1, 1)]; tot = sum(t.w + GAP for t in self.tl) - GAP; k = min(1., 13.4 / tot); x = -tot * k / 2; v["wait"] > .01 and halo(c, 0, y, tot * k, 1.6, WARM, 1.1 * v["wait"] * a, .5)
        for i, t in enumerate(self.tl): paint_tile(c, t, x + t.w * k / 2, y - .4 * (1 - ease(0, 1, v["n"] - i)), k, a * ease(0, 1, v["n"] - i)); x += (t.w + GAP) * k
        if v["come"] > .01: at = np.array([13., -7.]) + (np.array([3.4 + .05 * np.sin(1.3 * self.time), -1.55 + .10 * np.sin(1.9 * self.time)]) - np.array([13., -7.])) * ease(0, 1, v["come"]); hand(c, self.px, at, (13.5, -7.2), "rest", a, k=1.5)


class Press(Painted):
    """The pages of the strip under a press. down: 0 open, 1 shut. up: the upper plate goes away again and leaves the slip. top: how much of the frame it may use."""
    def __init__(self, room=6.6, foot=-3.35, layer=-5, **v): self.room, self.foot = room, foot; super().__init__(Press.paint, layer, **(dict(down=0., up=0., dim=.3, gold=0.) | v))
    def paint(self, c, v):
        a, R, F = v["a"], self.room, self.foot; k = R / 6.8; h = R * (1 - .965 * ease(0, 1, v["down"])); s = h / R; gone = v["up"]
        if gone < .01: pages(self, c, dict(a=a, n=200., gold=v["gold"], dim=v["dim"], beam=-1., qx=0., qy=F + h / 2, k=k, flat=1 - s))
        hot = ease(.75, 1, v["down"]) * (1 - ease(.3, 1, gone)); hot > .01 and [glow(c, x, F + .15, 3.6, "#FFF3D6", .9 * hot * a) for x in (-6.2 * k, 0, 6.2 * k)]
        if gone > .01: o = ease(0, .3, gone); rect(c, 0, F + .20, 6.0, .34, CREAM, o * a)
        W = 13.6 * k + .5; slab(c, 0, F - .32, W, .60, a); slab(c, 0, F + h + .42 + (8. if gone else 0) * ease(0, 1, gone), W, .80, a)


class Hundred(Painted):
    """A hundred inboxes. n: how many are there. scan 0..1: a light passes over them. red: how many had mail deleted. sort: 25 that kept the rule go left, each with a white tag, and 75 that lost it go right. y0: height of the first row."""
    def __init__(self, layer=-5, **v):
        r = np.random.default_rng(6); self.lost = np.zeros(100, bool); self.lost[r.permutation(100)[:75]] = True; L, K = np.flatnonzero(self.lost), np.flatnonzero(~self.lost); hit = np.concatenate([r.choice(L, 28, False), r.choice(K, 2, False)]); self.rank = np.full(100, 999); self.rank[r.permutation(hit)] = np.arange(30)
        first = lambda I: sorted(I, key=lambda i: (self.rank[i] > 100, i)); self.to_ = {}
        for q, i in enumerate(first(K)): self.to_[i] = (-6.2 + .86 * (q % 4), q // 4)
        for q, i in enumerate(first(L)): self.to_[i] = (-2.4 + .86 * (q % 11), q // 11)
        super().__init__(Hundred.paint, layer, **(dict(n=100., scan=-1., red=0., sort=0., y0=2.15) | v))
    def paint(self, c, v):
        s = ease(0, 1, v["sort"])
        for i in range(100):
            a = v["a"] * ease(0, 6, v["n"] - i * .94); x0, r0 = -5.94 + 1.32 * (i % 10), i // 10; x1, r1 = self.to_[i]; x, r = x0 + (x1 - x0) * s, r0 + (r1 - r0) * s; y = v["y0"] - (.58 + .15 * s) * r; near = float(np.exp(-((i / 100 - v["scan"] * 1.2 + .1) / .05) ** 2)); bad = float(self.rank[i] < v["red"])
            near > .02 and halo(c, x, y, 1.1, .48, "#FFFFFF", 1.6 * near * a, .22); envelope(c, x, y, 1.16 - .42 * s, .49, bad, a)
            if s > .3:
                o = (s - .3) / .7 * a
                if not self.lost[i]: rect(c, x, y + .32, .60, .10, "#F5F5F5", o)
