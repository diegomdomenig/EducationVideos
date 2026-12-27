"""Pieces shared by the scenes of 9.5. The clock, `Painted`, `Word`, tiles, the garden and the cake come from 9.4 and 9.1, the hand has its own file.

    House     the doll's house, cut open. lamps, power, the figure, the front that closes, curtains, a second beam on the fridge
    Street    five hundred of them as ONE image. Which window goes dark when comes from data/street.json, so every house is an evening of our toy
    Stairs    5.7's staircase: the chance of a coin after every move
    Long      a staircase of hundreds of steps (invented): a flat wash of paint, a note pinned to one step, a critic's tower that lights the steps
    street_camera, coin, tower
Pale gold: coins and credit gained. Red: credit lost. White: chances. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
from hand import hand, grip
HEARD, TOY, STREET = (json.loads((DATA / f"{n}.json").read_text()) for n in ("word_times", "house", "street")); TEAM = ThreadPoolExecutor(3)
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
def big(s, x, y, size=80, color=INK, z=22):
    """A bold line, made smaller if it would come too close to the edge."""
    m = label(s, x, y - .0050 * size, size, color, "BOLD"); room = 2 * (6.6 - abs(x))
    if m.width > room: size *= room / m.width; m = label(s, x, y - .0050 * size, size, color, "BOLD")
    return m.set_z_index(z)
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
    q = lambda s: rgb(s) * (1 - nt) + rgb(s) * np.array([.26, .30, .46]) * nt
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
    if v.get("big", 0) > .01: cake(c, 0, -.90 + 1.6 * (1 - ease(0, 1, v["big"])), 1.28, m.kind, a * clip(v["big"] * 2), 12 if v.get("cand", 0) > .5 else 0, v.get("lit", 0.), t, 0); nt > .1 and glow(c, 0, .9, 5.5, "#FFC670", .30 * v.get("lit", 0.) * a)


# ---------------------------------------------------------------- numbers and quotations
DIG = {}
def digits():
    if not DIG: DIG.update({s: Word(s, 60, INK) for s in "0123456789%,"})
def number(c, s, x, y, k=1., a=1., color=INK, left=False):
    w = sum(DIG[q].w + .06 for q in s) * k; X = x if left else x - w / 2
    for q in s: d = DIG[q]; c.save(); d.draw(c, X, y, k, a, color, left=True); c.restore(); X += (d.w + .06) * k
def card(s, x, y, size=44, color=INK, edge=EDGE): return plate(s, x, y, size, color, edge).set_z_index(24)
def quote(rows, who, y=.2, size=46, mark=None, w=12.4, gap=.95):
    """A sentence from a paper on a lit page. mark: (row, words) to go under a white marker."""
    h = len(rows) * gap + 1.9; g = VGroup(sheet(w, h).move_to([0, y, 0])); top = y + h / 2 - .95; L = [label(r, 0, top - gap * i, size, INKB, "SEMIBOLD") for i, r in enumerate(rows)]; g.add(*L, label(who, 0, y - h / 2 + .42, 28, "#5B5748")); return g.set_z_index(26)
def under(m, piece, color="#23242B", buff=.10):
    """A thick line under part of a label."""
    f = m.text.replace(" ", ""); p = piece.replace(" ", ""); i = f.index(p); q = VGroup(*m.family_members_with_points()[i:i + len(p)]); return Line([q.get_left()[0], q.get_bottom()[1] - buff, 0], [q.get_right()[0], q.get_bottom()[1] - buff, 0], stroke_width=9, color=color).set_z_index(27)


# ---------------------------------------------------------------- the coin, the street camera, the critic's tower
COIN, RIM = "#FFE680", "#B8932A"
def coin(c, x, y, r, a=1., turn=0., shine=.6):
    """turn: spinning about its upright axis."""
    if a < .01: return
    w = max(.16, abs(np.cos(turn))); shine > 0 and glow(c, x, y, 2.6 * r, COIN, shine * a); oval(c, x, y, r * w, r, RIM, a); oval(c, x, y, r * .90 * w, r * .90, COIN, a); oval(c, x, y, r * .70 * w, r * .70, RIM, .55 * a); oval(c, x, y, r * .62 * w, r * .62, "#FFEFA6", a)
def street_camera(c, x, y, k, at=None, a=1., t=0., on=0., foot=None):
    """A camera on a post, with its head at (x, y), looking at the point `at`."""
    if a < .01: return
    foot = y - 4 * k if foot is None else foot; stroke(c, [(x, y), (x, foot)], .13 * k, "#8A93A8", a); stroke(c, [(x - .4 * k, foot), (x + .4 * k, foot)], .16 * k, "#8A93A8", a); at = at or (x - 3, y - 1); q = np.arctan2(at[1] - y, at[0] - x); c.save(); c.translate(x, y); c.rotate(q)
    box(c, .05 * k, 0, 1.25 * k, .66 * k, .12 * k, "#D8DEEA", a, "#59617A", .04 * k); box(c, .78 * k, 0, .30 * k, .46 * k, .06 * k, "#59617A", a); disc(c, .93 * k, 0, .15 * k, "#0E1017", a); disc(c, -.38 * k, .12 * k, .07 * k, "#FF9A5C" if on > .5 and t % 1 < .6 else "#5B4A40", a); c.restore()
def beam(c, x, y, tx, ty, w, h, a=1.):
    """A cone of light from (x, y) onto a window w wide and h high."""
    if a < .01: return
    g = cairo.LinearGradient(x, y, tx, ty); g.add_color_stop_rgba(0, 1, 1, .92, .50 * a); g.add_color_stop_rgba(1, 1, 1, .92, .14 * a); s = np.sign(x - tx) or 1.; c.new_path(); c.move_to(x, y); c.line_to(tx - s * w / 2, ty + h / 2); c.line_to(tx - s * w / 2, ty - h / 2); c.line_to(tx + s * w / 2, ty - h / 2); c.close_path(); c.set_source(g); c.fill(); c.rectangle(tx - w / 2, ty - h / 2, w, h); ink(c, "#FFFFFF", .85 * a); c.set_line_width(.05); c.stroke()
def tower(c, x, foot, k, a=1., on=1., t=0.):
    """The critic: a model of its own, that only gives a number. About 2.2 wide and 5 high at k = 1."""
    if a < .01: return
    c.save(); c.translate(x, foot); c.scale(k, k); glow(c, 0, 3.4, 3.4, "#FFFFFF", .20 * on * a); poly(c, [(-1.0, 0), (1.0, 0), (.78, 4.0), (-.78, 4.0)], "#3A4154", a); poly(c, [(-1.0, 0), (-.35, 0), (-.28, 4.0), (-.78, 4.0)], "#4C556C", a); box(c, 0, 4.45, 2.3, 1.15, .16, "#2A3040", a, "#8A93A8", .06)
    for r in range(6):
        for q in range(4): o = on * (.45 + .55 * np.sin(2.3 * t + 1.7 * r + 2.9 * q) ** 2); rect(c, (-.54 + .36 * q) * (1 - .035 * r), .45 + .60 * r, .20, .30, "#FFF6DF", (.18 + .75 * o) * a)
    c.restore()


# ---------------------------------------------------------------- the house
ROOMS = ("hall", "kitchen", "living", "bedroom"); SPOT = dict(hall=(-.15, -2.62), kitchen=(-3.15, -2.62), living=(3.0, -2.62), bedroom=(-1.15, .92)); WIN = ((0., -1.15, 1.15, 1.15), (-3.75, -1.15, 1.7, 1.5), (3.75, -1.15, 1.7, 1.5), (0., 1.95, 1.5, 1.25))
WALLP = ("#D0906A", "#DDBE7E", "#B7A06F", "#CC9A98"); BOX = ((-1.75, 1.75, -2.9, .55), (-5.6, -1.95, -2.9, .55), (1.95, 5.6, -2.9, .55), (-2.75, 2.75, .80, 3.1)); BULB = ((0., -.35), (-3.6, -.35), (3.6, -.35), (.35, 2.25))
def person(c, x, y, k=1., a=1., t=0., arm=0.):
    """The learner: a small figure of light, standing at (x, y). arm: how high it reaches."""
    if a < .01: return
    y += .05 * k * abs(np.sin(5 * t)); glow(c, x, y + .62 * k, 1.35 * k, "#FFFFFF", .55 * a); c.new_path(); c.move_to(x - .27 * k, y); c.curve_to(x - .30 * k, y + .75 * k, x - .16 * k, y + .92 * k, x, y + .92 * k); c.curve_to(x + .16 * k, y + .92 * k, x + .30 * k, y + .75 * k, x + .27 * k, y); c.close_path(); ink(c, "#FFFDF4", a); c.fill(); disc(c, x, y + 1.15 * k, .21 * k, "#FFFFFF", a)
    if arm > .01: stroke(c, [(x + .12 * k, y + .70 * k), (x + .52 * k, y + (.62 + .75 * arm) * k)], .12 * k, "#FFFDF4", a)
def fridge(c, x, y, on=1., melt=0., t=0., a=1.):
    s = .012 * np.sin(38 * t) * on; box(c, x + s, y + 1.02, 1.12, 2.04, .10, "#D9DEE8", a, "#8A93A8", .04); stroke(c, [(x - .54, y + 1.45), (x + .54, y + 1.45)], .035, "#8A93A8", a); rect(c, x - .38, y + 1.72, .07, .30, "#6B7488", a); rect(c, x - .38, y + 1.10, .07, .42, "#6B7488", a)
    box(c, x + .10, y + .62, .66, .66, .08, mix(rgb("#3B4152"), rgb("#EAF6FF"), .25 + .75 * on), a); h = 1 - .75 * melt; box(c, x + .10, y + .46, .46, .24, .03, "#D66F86", a); oval(c, x + .10, y + .60, .23, .17 * h, "#FFF3E2", a); oval(c, x + .02, y + .60 + .08 * h, .12, .11 * h, "#F6C9D2", a)
    if melt > .01: oval(c, x + .62, y - .03, 1.30 * melt, .15 * min(1., 1.5 * melt), "#F7DDE0", a); oval(c, x + .5, y - .01, .75 * melt, .08 * melt, "#FFF6EF", a); [oval(c, x + .02 + .15 * j, y + .34 - ((t * .7 + .37 * j) % 1) * .4, .03, .055, "#FFF3E2", a) for j in range(3)]
    if on > .5: [stroke(c, [(x + .72 + .13 * j, y + 1.75 + .10 * np.sin(q + 7 * t)) if False else (x + .70 + .14 * j + .035 * np.sin(9 * t + 2 * q), y + 1.45 + .22 * q) for q in np.linspace(0, 2, 8)], .035, "#FFFFFF", .55 * a) for j in range(2)]
def switchbox(c, x, y, p, a=1., hot=0.):
    """The main switch. p 1: on, lever up."""
    hot > .01 and glow(c, x, y, 1.1, "#FFFFFF", .7 * hot * a); box(c, x, y, .50, .80, .06, "#5B6377", a, "#C9D0DE", .035); rect(c, x, y, .12, .52, "#20242F", a); Y = y + .26 * (2 * p - 1); stroke(c, [(x, y), (x, Y)], .10, "#C9D0DE", a); box(c, x, Y, .32, .15, .05, "#FFFFFF" if p > .5 else "#B9C0D0", a)
def house(c, v, lamps, t=0., a=1.):
    """v: power, fx, fy (the figure), who (how visible it is), arm, front 0..1, melt, curt (curtains), hot (light on the switch), build 0..1 (from the plan to the house). lamps: four numbers, hall kitchen living bedroom."""
    p, front, b = v.get("power", 1.), ease(0, 1, v.get("front", 0.)), v.get("build", 1.); L = [clip(q * p) for q in lamps]
    if b < .999:                                                             # the plan: white lines on the ground
        o = a * clip(1.3 - b); c.set_dash([.22, .16]); [(ink(c, "#DCE3F0", .85 * o), c.set_line_width(.05), c.rectangle(x0, y0, x1 - x0, y1 - y0), c.stroke()) for x0, x1, y0, y1 in BOX[:3]]; stroke(c, [(-5.95, .68), (0, 3.62), (5.95, .68), (-5.95, .68)], .05, "#DCE3F0", .85 * o); c.set_dash([])
        c.save(); c.rectangle(-7, -3.2, 14, 7.0 * b); c.clip()
    glow(c, 0, -.4, 8.2, WARM, .16 * np.mean(L) * a); poly(c, [(-6.15, .55), (0, 3.75), (6.15, .55)], "#5A3B33", a); poly(c, [(-5.55, .72), (0, 3.52), (5.55, .72)], "#241E22", a); rect(c, 0, -1.2, 11.7, 3.7, "#7A5C48", a); rect(c, 0, -3.0, 12.2, .22, "#59504C", a)
    for i, (x0, x1, y0, y1) in enumerate(BOX):
        l = L[i]; col = rgb(WALLP[i]); c.save(); c.new_path()
        if i == 3: c.move_to(-4.2, y0); c.line_to(4.2, y0); c.line_to(0, 3.40); c.close_path()
        else: c.rectangle(x0, y0, x1 - x0, y1 - y0)
        c.clip(); bx, by = BULB[i]; ink(c, col * .13 + rgb("#14151D") * .6, a); c.paint(); l > .01 and (ink(c, col, .55 * l * a), c.paint(), glow(c, bx, by, 3.0, "#FFE3A3", .85 * l * a))
        rect(c, (x0 + x1) / 2, y0 + .06, 9, .14, mix(rgb("#201A18"), rgb("#7B5334"), l), a); sh = lambda q: mix(rgb(q) * .22, rgb(q), .15 + .85 * l)
        if i == 0:
            rect(c, -.95, -1.95, .95, 1.85, sh("#7E4F35"), a); rect(c, -.95, -1.95, .72, 1.6, sh("#94603F"), a); disc(c, -.62, -1.95, .06, sh("#FFE0A0"), a)
            [stroke(c, [(.42 + .52 * s, -2.9), (.42 + .52 * s, .8)], .07, sh("#8A6A4A"), .9 * a) for s in (0, 1)] and [stroke(c, [(.42, y), (.94, y)], .06, sh("#8A6A4A"), .9 * a) for y in np.arange(-2.6, .7, .36)]
        elif i == 1: rect(c, -2.55, -2.42, .95, .95, sh("#8C6A52"), a); rect(c, -2.55, -1.92, 1.05, .10, sh("#E7E0D2"), a); disc(c, -2.6, -1.72, .16, sh("#C9604E"), a)
        elif i == 2: box(c, 4.2, -2.45, 2.1, .65, .16, sh("#8E4F4F"), a); box(c, 4.2, -2.05, 2.1, .65, .16, sh("#A45E5C"), a); rect(c, 4.45, -.85, .95, .70, sh("#E6DCC4"), a); poly(c, [(4.05, -1.15), (4.45, -.65), (4.85, -1.15)], sh("#6E8A5E"), a)
        else: box(c, 2.0, 1.12, 2.0, .42, .10, sh("#E8DED0"), a); box(c, 2.1, 1.28, 1.9, .28, .12, sh("#B06A62"), a); box(c, 1.2, 1.40, .5, .26, .10, sh("#FFFFFF"), a)
        stroke(c, [(bx, by + .25), (bx, by + 1.6)], .035, sh("#40352E"), a); poly(c, [(bx - .36, by), (bx + .36, by), (bx + .16, by + .30), (bx - .16, by + .30)], mix(rgb("#3B332F"), rgb("#FFEFC4"), l), a); l > .01 and (glow(c, bx, by, .9, "#FFF1C9", l * a), oval(c, bx, by - .03, .16, .12, "#FFFFFF", l * a)); c.restore()
    fridge(c, -4.85, -2.80, p, v.get("melt", 0.), t, a); switchbox(c, 1.42, -1.55, p, a, v.get("hot", 0.)); person(c, v.get("fx", 0.), v.get("fy", -2.62), .95, v.get("who", 1.) * a, t, v.get("arm", 0.))
    if front > .005:
        for h in (-1, 1):
            c.save(); c.translate(h * 6.15, 0); c.scale(front, 1); c.translate(-h * 6.15, 0); c.rectangle(min(0, h * 7) - .01, -3.2, 7.02, 7.2); c.clip(); facade(c, L, a, v.get("curt", 0.)); c.restore()
    if b < .999: c.restore()
def facade(c, L, a=1., curt=0.):
    q = .34 + .66 * float(np.mean(L)) * (1 - .55 * ease(0, 1, curt)); T = lambda k: rgb(k) * q
    poly(c, [(-6.15, .55), (0, 3.75), (6.15, .55)], T("#7A4F43"), a); poly(c, [(-4.9, .72), (0, 3.28), (4.9, .72)], T("#A48A76"), a); rect(c, 0, -1.2, 11.7, 3.7, T("#A48A76"), a); [stroke(c, [(-5.8, y), (5.8, y)], .025, T("#8A7260"), .8 * a) for y in np.arange(-2.6, .5, .42)]; rect(c, 0, .60, 12.3, .16, T("#6B463C"), a); rect(c, 0, -3.0, 12.2, .22, T("#59504C"), a); rect(c, 0, -2.38, 1.05, 1.1, T("#6B4433"), a)
    for i, (x, y, w, h) in enumerate(WIN):
        l = L[i] * (1 - ease(0, 1, curt)); glow(c, x, y, 2.3, "#FFC777", .65 * l * a); rect(c, x, y, w + .22, h + .22, T("#EFE7DA"), a); rect(c, x, y, w, h, mix(rgb("#11131B"), rgb("#FFDF98"), l), a); l > .01 and glow(c, x, y + .2, .8, "#FFFFFF", .7 * l * a)
        if curt > .01: d = ease(0, 1, curt); [rect(c, x + s * (w / 2 - w / 4 * d), y, w / 2 * d, h, "#4A2F3A", a) for s in (-1, 1)]; [stroke(c, [(x + s * (w / 2 - w / 2 * d * f), y - h / 2), (x + s * (w / 2 - w / 2 * d * f), y + h / 2)], .03, "#6B4654", a) for s in (-1, 1) for f in (.33, .66, 1.)]
        stroke(c, [(x, y - h / 2), (x, y + h / 2)], .06, T("#EFE7DA"), a); stroke(c, [(x - w / 2, y), (x + w / 2, y)], .06, T("#EFE7DA"), a)
class House(Painted):
    """The house with everything round it. l0..l3 the lamps, hx hy k where the house stands, cam 0..1 the camera on its post, look 0..1 its beams, spy 0..1 the beam on the fridge, coin 0..1 a coin falls into the slot in the street."""
    def __init__(self, layer=-5, **v): self.extra = None; super().__init__(House.paint, layer, **(dict(l0=1., l1=1., l2=1., l3=1., power=1., fx=-.15, fy=-2.62, who=1., arm=0., front=0., melt=0., curt=0., hot=0., build=1., hx=0., hy=-.12, k=1.05, cam=0., look=0., spy=0., coin=0.) | v))
    def paint(self, c, v):
        a, k, t = v["a"], v["k"], self.time; g = v["hy"] - 3.1 * k; shade(c, 0, g, 0, g - 1.5, [(0, "#2A2C36", 1.), (1, BG, 1.)]); c.rectangle(-7.3, -4.2, 14.6, g + 4.2); c.fill(); c.save(); c.translate(v["hx"], v["hy"]); c.scale(k, k); house(c, v, [v[f"l{i}"] for i in range(4)], t); c.restore()
        X, Y = 6.1, 1.9
        if v["cam"] > .01:
            for i, (x, y, w, h) in enumerate(WIN): beam(c, X - .75, Y - .2, v["hx"] + x * k, v["hy"] + y * k, w * k, h * k, ease(.2 * i, .2 * i + .4, v["look"]) * v["cam"])
            beam(c, X - .75, Y - .2, v["hx"] - 4.85 * k, v["hy"] - 1.8 * k, 1.3 * k, 2.2 * k, v["spy"] * v["cam"]); street_camera(c, X, Y, .95 * v["cam"], (X - 3, Y - .9), 1., t, max(v["look"], v["spy"]), v["hy"] - 3.1 * k - .05)
        q = v["coin"]
        if q > .001: y0, y1 = 3.6, -3.42; u = min(1., q / .8); y = y0 + (y1 - y0) * u * u; box(c, 0, -3.62, 1.5, .22, .08, "#D8DEEA", clip(q * 6)); rect(c, 0, -3.60, .95, .07, "#0E1017", clip(q * 6)); q < .8 and coin(c, 0, y + .25, .52, 1., 9 * q); q >= .8 and glow(c, 0, -3.5, 3.0 * (1.6 - q), COIN, (1 - q) * 4)
        if self.extra: self.extra(self, c, v)
# the figure's moves, as animations: self.play(*go(H, "kitchen"), run_time=.5)
def go(H, room): x, y = SPOT[room]; return [H.to("fx", x), H.to("fy", y)]
def lamp(H, room, on=0.): return [H.to(f"l{ROOMS.index(room)}", on, rate_func=rush_from)]


# ---------------------------------------------------------------- five hundred of them, as one image
CW, CH = 14.4 / 25, 8.2 / 20
class Street(Painted):
    """u runs through the rounds in `seq` (keys of data/street.json): u = 1.5 is the middle of the second evening. z, zx, zy: the camera; z = 1 shows all five hundred houses. dark: everything steps back. slow: share of an evening after which the last house is asleep."""
    def __init__(self, seq, names=None, layer=-5, **v):
        self.seq = [np.array(STREET["evenings"][s], int) for s in seq]; self.names = [Word(n, 60) for n in names] if names else None; self.sprites = {}; self.wait = np.random.default_rng(3).uniform(0, 2.2, 500); super().__init__(Street.paint, layer, **(dict(u=0., z=1., zx=0., zy=0., dark=0., pile=1.) | v))
    def state(self, u):
        i = int(clip(u, 0, len(self.seq) - 1e-4)); E = self.seq[i]; f = clip(u - i, 0, 1); now = f * 38 - self.wait; S = lambda t: np.clip((now - np.where(t < 0, 999, t)) * 2.5, 0, 1); start = 1.
        lit = (1 - np.stack([S(E[:, j]) for j in range(4)], 1)) * (1 - S(E[:, 4]))[:, None]; return i, lit * start, np.where(E[:, 6] > 0, now - E[:, 5], -1)
    def cells(self, px):
        w, h = int(round(CW * px)), int(round(CH * px))
        if (w, h) not in self.sprites:
            def one(L):
                s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.translate(w / 2, h / 2 - .03 * px); c.scale(px * .0455, -px * .0520); c.set_source_rgb(*rgb("#161822")); c.paint(); facade(c, L); s.flush(); return np.ndarray((h, w, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))[..., :3].astype(np.float32)
            base = one([0, 0, 0, 0]); self.sprites[(w, h)] = base, np.stack([one([float(j == q) for q in range(4)]) - base for j in range(4)])
        return self.sprites[(w, h)]
    def paint(self, c, v):
        i, lit, won = self.state(v["u"]); z = v["z"]; c.save(); c.scale(z, z); c.translate(-v["zx"], -v["zy"]); at = lambda n: (-7.2 + CW * (n % 25 + .5), 4.1 - CH * (n // 25 + .5)); hx, hy = 7.3 / z, 4.2 / z; near = [n for n in range(500) if abs(at(n)[0] - v["zx"]) < hx + CW and abs(at(n)[1] - v["zy"]) < hy + CH]
        if len(near) < 90:
            rect(c, 0, 0, 30, 20, "#161822")
            for n in near: x, y = at(n); c.save(); c.translate(x, y - .03); c.scale(.0455, .0520); facade(c, lit[n]); c.restore()
        else:
            base, D = self.cells(self.px); h, w = base.shape[:2]; F = base[None, :, None] + np.einsum("rcj,jhwk->rhcwk", lit.reshape(20, 25, 4).astype(np.float32), D, optimize=True); F = np.clip(F, 0, 255).reshape(20 * h, 25 * w, 3).astype(np.uint8); paste(c, np.dstack([F[..., ::-1], np.full(F.shape[:2], 255, np.uint8)]), 0, 0, 14.4, 8.2)
        v["dark"] > .01 and rect(c, 0, 0, 40, 30, BG, v["dark"])
        for n in np.flatnonzero(won > 0): x, y = at(n); f = min(1., won[n] / 9); o = v["pile"] * clip(1.6 - won[n] / 22); o > .02 and coin(c, x + .02 * np.sin(n), y + .08 + .42 * ease(0, 1, f), .115, o, won[n] * .5 + n, .5)
        c.restore()
        if self.names: W = self.names[i]; box(c, 0, 3.35, W.w + .9, .95, .2, "#0B0C12", .90, EDGE, .03); W.draw(c, 0, 3.35)


# ---------------------------------------------------------------- the staircase of one evening
class Stairs(Painted):
    """values: the chance of a coin (0 to 100) at the start and after each move. n: how many steps are there. cr 0..1: the change of each step lights up, gold or red. top: the height of `full` percent."""
    def __init__(self, values, names, full=22., x0=-6.6, x1=6.6, foot=-1.8, top=2.55, size=42, layer=-5, **v):
        self.val, self.x0, self.x1, self.foot, self.un = values, x0, x1, foot, (top - foot) / full; w = (x1 - x0) / len(values); self.w = w; self.num = [Word(f"{q:.0f}", 58) for q in values]; self.nm = [[Word(q, size, SOFT, "SEMIBOLD") for q in s.split()] for s in names]; super().__init__(Stairs.paint, layer, **(dict(n=float(len(values)), cr=0., fall=1., walk=-1.) | v))
    def paint(self, c, v):
        w, F, U = self.w, self.foot, self.un; stroke(c, [(self.x0, F), (self.x1, F)], .05, EDGE)
        for i, q in enumerate(self.val):
            o = ease(0, 1, v["n"] - i)
            if o < .01: continue
            prev = self.val[i - 1] if i else 0.; last = q == 0 and i; h = (prev + (q - prev) * o if i else q * o); h = prev + (q - prev) * v["fall"] if last and o > .98 else h; x = self.x0 + (i + .5) * w; top = F + h * U; shade(c, 0, F, 0, max(top, F + .1), [(0, "#3A4154", o), (1, "#C9D0DE", o)]); c.rectangle(x - w * .47, F, w * .94, max(.03, h * U)); c.fill()
            if i and v["cr"] > .01 and abs(q - prev) > .2:
                y0, y1 = F + prev * U, F + q * U; col = COIN if q > prev else WRONG; big_ = abs(q - prev) > 5; big_ and glow(c, x, (y0 + y1) / 2, 2.6, col, .35 * v["cr"]); rect(c, x, (y0 + y1) / 2, w * .94, max(.07, abs(y1 - y0)), col, (.92 if col == COIN else .80) * v["cr"])
            y = min(top, F + (prev * U if i and not last else 99)) - .45 if not last else F + 2.0; o > .6 and self.num[i].draw(c, x, y, min(1., w / 1.35), o, "#161822" if not last else INK); [W.draw(c, x, F - .50 - .62 * j, min(1., w * .97 / W.w), o) for j, W in enumerate(self.nm[i])]
        if v["walk"] >= 0: X, Y = self.stand(v["walk"]); person(c, X, Y, 1.05, 1., self.time)
    def stand(self, p):
        """Where the learner stands after p moves."""
        q = np.append(self.val[:-1], 0.); i = int(clip(p, 0, len(q) - 1)); f = ease(.25, .85, p - i); h = lambda j: self.foot + q[min(j, len(q) - 1)] * self.un; return self.x0 + (i + .5 + f) * self.w, h(i) + (h(i + 1) - h(i)) * f + .35 * np.sin(np.pi * f)


# ---------------------------------------------------------------- hundreds of steps
class Long(Painted):
    """An invented run of 240 steps. grow 0..1 draws it, wash 0..1 one grade over every step, pin 0..1 a note on step `at`, scan 0..1 the critic's light runs along and gives each step its own credit, tow the tower. zoom on nothing: it always fills the frame."""
    def __init__(self, note=("a hint",), at=96, jump=0., foot=-2.9, top=2.6, seed=5, calm=1., notecol=CREAM, layer=-5, **v):
        r = np.random.default_rng(seed); q = np.cumsum(np.where(r.random(240) < .16, r.normal(.018, .055, 240), 0) * calm); q = q - np.linspace(0, q[-1], 240) + np.linspace(.18, .18 + .52 * (1 if not jump else .25), 240); q[at:] += jump; self.q = np.clip(q, .05, .97); self.at, self.F, self.tall = at, foot, top - foot; self.nt = [Word(s, 40, INKB) for s in note]; self.nc = notecol; self.way = 0.; super().__init__(Long.paint, layer, **(dict(grow=1., wash=0., pin=0., scan=0., tow=0., bad=0., x0=-6.9, x1=6.9, coin=0., pace=0.) | v))
    def tick(self, dt): self.way = min(.965, self.way + dt * self["pace"])          # pace: the learner climbs by this share of the run every second
    def paint(self, c, v):
        x0, x1, F, H, t = v["x0"], v["x1"], self.F, self.tall, self.time; n = 240; w = (x1 - x0) / n; m = int(np.ceil(v["grow"] * n)); Y = F + self.q * H; stroke(c, [(x0, F), (x1, F)], .04, EDGE)
        if m < 1: return
        c.new_path(); c.move_to(x0, F); [(c.line_to(x0 + i * w, Y[i]), c.line_to(x0 + (i + 1) * w, Y[i])) for i in range(m)]; c.line_to(x0 + m * w, F); c.close_path(); g = cairo.LinearGradient(0, F, 0, F + H); g.add_color_stop_rgba(0, *rgb("#2C3242"), 1); g.add_color_stop_rgba(1, *rgb("#A9B2C6"), 1); c.set_source(g); c.fill_preserve(); W = v["wash"]
        if W > .01: c.save(); c.clip(); c.rectangle(x0, F, (x1 - x0) * W, 9); ink(c, COIN, .78); c.fill(); c.restore()
        c.new_path(); P = [p for i in range(m) for p in ((x0 + i * w, Y[i]), (x0 + (i + 1) * w, Y[i]))]; stroke(c, P, .055, "#FFFFFF", .95)
        if self.way > 0 and v["pace"] > 0: i = self.way * n; j = int(i); person(c, x0 + i * w, float(np.interp(i, range(n), np.convolve(np.pad(Y, 3, 'edge'), np.ones(7) / 7, 'valid'))) + .04, 1.15, 1., t) if j < m else None
        s = v["scan"] * n
        for i in range(1, m):
            if i < s and abs(self.q[i] - self.q[i - 1]) > .004:
                up = self.q[i] > self.q[i - 1]; col = COIN if up else WRONG; x = x0 + (i + .5) * w; ym = (Y[i] + Y[i - 1]) / 2; d = abs(Y[i] - Y[i - 1]); glow(c, x, ym, .22 + .8 * d, col, .75); rect(c, x, ym, max(w, .09), d + .10, col)
        if v["tow"] > .01:
            tx, ty = 5.7, F; tower(c, tx, ty, .92 * ease(0, 1, v["tow"]), 1., 1., t)
            if 0 < v["scan"] < 1: i = int(min(m - 1, s)); X, Z = x0 + i * w, Y[i]; g = cairo.LinearGradient(tx, ty + 4.2, X, Z); g.add_color_stop_rgba(0, 1, 1, .94, .55); g.add_color_stop_rgba(1, 1, 1, .94, .12); c.set_source(g); c.move_to(tx - .4, ty + 4.2); c.line_to(X - .25, F); c.line_to(X + .25, F); c.close_path(); c.fill(); glow(c, X, Z, .9, "#FFFFFF", .8)
        if v["bad"] > .01: X = x0 + (self.at + .5) * w; b = v["bad"] * (.75 + .25 * np.sin(5 * t)); glow(c, X, Y[self.at], 1.2, WRONG, .9 * b); rect(c, X, (F + Y[self.at]) / 2, .16, Y[self.at] - F, WRONG, v["bad"])
        if v["pin"] > .01:
            p = ease(0, 1, v["pin"]); X, Z = x0 + (self.at + .5) * w, Y[self.at]; wd = max(q.w for q in self.nt) + .7; hh = .72 * len(self.nt) + .45; Q = Z + 1.0 + hh / 2 + 2.5 * (1 - p); cx = clip(X + .55, -6.8 + wd / 2, 6.8 - wd / 2); glow(c, X, Z, 1.1, "#FFFFFF" if self.nc == CREAM else COIN, .7 * p); stroke(c, [(X, Q), (X, Z + .02)], .05, "#D8DEEA", p); c.save(); c.translate(cx, Q); c.rotate(-.035); rect(c, .07, -.08, wd, hh, "#000000", .4 * p); rect(c, 0, 0, wd, hh, self.nc, p); [q.draw(c, 0, (len(self.nt) - 1) * .36 - .72 * j, 1., p) for j, q in enumerate(self.nt)]; c.restore(); disc(c, X, Q + hh / 2 - .12, .10, WRONG, p)
        if v["coin"] > .01: coin(c, x1 - .35, 3.1, .5 * v["coin"], 1., 1.2 * t)


# ---------------------------------------------------------------- the strip with the learner's own lines and the house's replies
class Strip(Painted):
    """Lines one below the other: (text, "m") the learner's own, on a dark tile, (text, "r") the house's, on paper that the hand of 9.1 stamps. n: how many are there; between two whole numbers the hand is at work. cover 0..1: the house's lines go under a cover."""
    def __init__(self, rows, x=0., top=2.9, pitch=1.5, w=12.8, size=48, layer=-5, **v): self.rows = [(Word(s, size, INK if k == "m" else "#33240F"), k) for s, k in rows]; self.x, self.top, self.pitch, self.w = x, top, pitch, w; super().__init__(Strip.paint, layer, **(dict(n=float(len(rows)), cover=0., own=0., hot=0., ray=-1.) | v))
    def paint(self, c, v):
        busy = None
        for i, (W, k) in enumerate(self.rows):
            f = clip(v["n"] - i); y = self.top - i * self.pitch; h = self.pitch - .28; q = min(1., (self.w - .7) / W.w); wd = W.w * q + .8; X = self.x - self.w / 2 + wd / 2 if k == "m" else self.x + self.w / 2 - wd / 2
            if f < .01: continue
            r = max(0., 1 - abs(v["ray"] - i - .5) / .8); r > .01 and halo(c, X, y, wd, h, "#FFFFFF" if k == "m" else WARM, r, .4)
            if k == "m": o = ease(0, .6, f); v["own"] > .01 and halo(c, X, y, wd, h, "#FFFFFF", .8 * v["own"], .35); box(c, X, y, wd, h, .16, PANEL, o, INK, .045); W.draw(c, X, y, q, o)
            else:
                way, lift = grip(f); on = 1. if f >= .5 else 0.
                if on or way > .01: d = np.array([2.6, -7.]) * (1 - way) * (0 if on else 1); c.save(); c.translate(X + d[0], y + d[1]); c.rotate(-.012 * (1 if i % 4 else -1)); v["hot"] > .01 and halo(c, 0, 0, wd, h, WARM, v["hot"], .45); paper(c, 0, 0, wd, h, 0., 1.); W.draw(c, 0, 0, q); g = v["cover"]; g > .01 and (box(c, 0, 0, wd + .08, h + .08, .08, "#0B0C12", .86 * g), stroke(c, [(-wd / 2, -h / 2), (wd / 2, h / 2)], .03, EDGE, .7 * g)); c.restore()
                if f < .999: at = np.array([X + .30 * wd, y - .1]); busy = at + (np.array([9.5, -8.]) - at) * (1 - way) + np.array([0, .12 * lift])
        if busy is not None: hand(c, self.px, busy, (11., -9.), "press", 1., k=1.35)


def fading(*ms, t=.3): return [m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms]
