"""Pieces shared by the scenes of 12.4. The clock, `Painted`, `Word` and the strokes come from 11.6's kit.

    lane, shop, bench, pegs, dinner, dusk, lagoon     the painted places: the locksmith's lane, his workshop, the row of coats, the table under the vine
    person, coat, lock, page, plates, gauge, drum     the people and things in them
The black coat with the red lining is the villain. Red is only for the crack, the lining and bad answers, white bars are shares of answers. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT, RED, BRASS = "#E2D6CB", "#171019", "#FFC977", "#F8EDD6", "#1B1426", "#FF4D5E", "#D9A448"
_C = {}
def rgb(c):
    if isinstance(c, np.ndarray): return c
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / (b - a))); mix = lambda a, b, t: rgb(a) * (1 - t) + rgb(b) * t; lerp = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(11).random((400, 6))


class S(TimedScene):
    """self.on("c1", "outside") waits until that word of line c1 is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.3): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.2): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def swap(self, old, new, t=.4, slide=False):
        """The new picture comes up over the old one, so the frame is never empty. slide: the old one moves away to the left instead, and two texts never cross."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)])
        ps, qs = [m for m in new if isinstance(m, Painted)], [m for m in new if not isinstance(m, Painted)]; early, late = squish_rate_func(smooth, 0, .4), squish_rate_func(smooth, .6, 1)
        [m.set(a=1. if slide else 0.).set_z_index(-6 if slide else -4) for m in ps]; self.add(*ps)
        moves = [m.to("sx", -14.6, rate_func=rush_into) for m in old if isinstance(m, Painted)] if slide else [m.to("a", 1) for m in ps]
        self.play(*moves, *[FadeOut(m, rate_func=early) for m in old if not isinstance(m, Painted)], *[FadeIn(m, rate_func=late) for m in qs], run_time=.55 if slide else t); self.remove(*old); [m.set_z_index(-5) for m in ps]
    def close(self, end, t=.2):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .26, height=t.height + .18, stroke_width=0, fill_color=NIGHT, fill_opacity=.80).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return _under(words(s, 30, SOFT).move_to([-6.72, -3.66, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 30, SOFT).move_to([6.72, -3.66, 0], aligned_edge=RIGHT))
def big(s, x, y, size=64, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=40, color=INK):
    t = label(s, x, y - .0036 * size, size, color, "BOLD"); return VGroup(RoundedRectangle(width=t.width + .7, height=size * .0215 + .30, corner_radius=.16, stroke_width=0, fill_color=NIGHT, fill_opacity=.90).move_to([x, y, 0]), t).set_z_index(22)


class Painted(ImageMobject):
    skip = False        # peek.py sets this while it jumps from moment to moment
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 1., "sx": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = 0.
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, **k): return [self.to(a, b) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; al = clip(self["a"]); self.set_x(self["sx"])
        if Painted.skip: return self
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- strokes and shapes
def ink(c, color, a=1.): c.set_source_rgba(*rgb(color), clip(a))
def line(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def poly(c, pts, color, a=1.): ink(c, color, a); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
def rect(c, x, y, w, h, color, a=1.):
    if w > 0 and h > 0 and a > .004: ink(c, color, a); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, max(r, .001), 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004 or r < .01: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); [g.add_color_stop_rgba(t, *k, clip(a) * (1 - t) ** 2.2) for t in np.linspace(0, 1, 9)]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def fade(c, x, y, w, h, stops):
    """A rectangle whose colour changes from its top to its bottom."""
    g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); [g.add_color_stop_rgba(t, *rgb(k), a) for t, k, a in stops]; c.set_source(g); c.rectangle(x - w / 2, y - h / 2, w, h); c.fill()
def rounded(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * PI / 2, (k + 1) * PI / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, color=None, a=1., edge=None, ew=.035):
    if a < .004 or w <= 0 or h <= 0: return
    rounded(c, x, y, w, h, r)
    if color is not None: ink(c, color, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a); c.set_line_width(ew); c.stroke()
def still(m, name, fn, over=1.15, _kept={}):
    """A picture that never changes: painted once, a little larger than the frame."""
    key = (name, m.W)
    if key not in _kept:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(m.W * over), int(m.H * over)); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(m.W * over / 2, m.H * over / 2); c.scale(m.px, -m.px); fn(c); s.flush(); _kept[key] = s
    return _kept[key]
def lay(m, c, s, a=1.):
    w, h = s.get_width() / m.px, s.get_height() / m.px; c.save(); c.translate(-w / 2, h / 2); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(s, 0, 0); c.paint_with_alpha(clip(a)); c.restore()
class at:
    """with at(c, x, y, k, turn): draw in a moved, scaled and turned place."""
    def __init__(self, c, x=0., y=0., k=1., turn=0.): self.c, self.p = c, (x, y, k, turn)
    def __enter__(self): x, y, k, r = self.p; self.c.save(); self.c.translate(x, y); self.c.rotate(r); k = max(k, .001); self.c.scale(k, k)
    def __exit__(self, *_): self.c.restore()


class Word:
    """Text as curves round its middle: w.draw(c, x, y, k). y is the middle of its capitals."""
    def __init__(self, s, size=54, color=PENCIL, weight="BOLD", **k):
        m = words("x" + s, size, color, weight, **k); foot = m[0].get_bottom()[1]; m.remove(m[0]); m.shift([-m.get_center()[0], -foot, 0]); self.s, self.size, self.color = s, size, color; self.w = m.width; self.cap = size * .0100
        self.parts = [q.get_subpaths() for q in m.family_members_with_points()]
    def draw(self, c, x, y, k=1., a=1., color=None, left=False, room=99.):
        if a < .01: return
        k = min(k, room / self.w); c.save(); c.translate(x + (self.w / 2 * k if left else 0), y - self.cap * k / 2); c.scale(k, k); ink(c, self.color if color is None else color, a); c.new_path()
        for q in self.parts:
            for p in q:
                c.move_to(*p[0][:2])
                for i in range(0, len(p) - 3, 4): c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2])
                c.close_path()
        c.fill(); c.restore()


def sign(c, w, x, y, a=1., k=1., color=None, solid=.92, pad=1.):
    """Large words on a dark plate that fits them."""
    if a > .01: box(c, x, y, w.w * k + .8 * pad, w.cap * k + .85 * pad, .28 * pad, NIGHT, solid * a); w.draw(c, x, y, k, a, color)
def title(self, a, b=None, size=112):
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); return g
def next_card(a, b, size=88): return VGroup(big("Next", 0, 2.0, 44, LAMP), big(a, 0, .45, size), big(b, 0, -1.05, size))
def bubble(c, x, y, w, h, ws, a=1., show=99., gap=.68, k=1., tail=-1, color=CREAM):
    if a < .01: return
    with at(c, x, y, k):
        poly(c, [(tail * w * .34 - .3, -h / 2 + .1), (tail * w * .34 + .3, -h / 2 + .1), (tail * w * .40, -h / 2 - .55)], color, a); box(c, 0, 0, w, h, .35, color, a)
        z = min(1, (w - .9) / max(q.w for q in ws)); [q.draw(c, -w / 2 + .45, ((len(ws) - 1) / 2 - i) * gap, z, a * clip(show - i), left=True) for i, q in enumerate(ws)]


# ---------------------------------------------------------------- the lane
def bez(c, pts):
    """A closed outline: a start and then triples of control points."""
    c.new_path(); c.move_to(*pts[0]); [c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2]) for i in range(1, len(pts) - 2, 3)]; c.close_path()
def fillbez(c, pts, color, a=1.): ink(c, color, a); bez(c, pts); c.fill()
WALLS = ["#D98C62", "#F0D3A6", "#C9785A", "#EBC08E", "#E3A57C", "#F2DDB8", "#CF8463"]; DOORS = ["#C98F2E", "#7FA07A", "#E07A62", "#5F8A78", "#D9A14A", "#B5604C", "#8FB08A"]; ROOFS = ["#9A4A3A", "#B25A41", "#8A4238", "#A85340"]
def facade(c, x, w, h, i, r, y0=-1.9, lit=0., door=True):
    """One house of the lane, standing on y0."""
    wall = rgb(WALLS[i % 7]); fade(c, x, y0 + h / 2, w, h, [(0, mix(wall, "#FFE3B0", .30), 1), (1, mix(wall, "#7A4038", .22), 1)])
    for _ in range(16): X, Y = x + r.uniform(-.45, .45) * w, y0 + r.uniform(.1, .95) * h; rect(c, X, Y, r.uniform(.2, .6), r.uniform(.05, .12), mix(wall, "#FFFFFF" if r.random() < .5 else "#8A4A3A", .25), .5)
    poly(c, [(x - w / 2 - .15, y0 + h), (x + w / 2 + .15, y0 + h), (x + w / 2 - .05, y0 + h + .62), (x - w / 2 + .05, y0 + h + .62)], ROOFS[i % 4])
    for j in range(int(w / .22)): disc(c, x - w / 2 + .11 + .22 * j, y0 + h + .02, .115, mix(ROOFS[i % 4], "#FFB98A", .25 * (j % 2)))
    dx = x + (-.22 if i % 2 else .22) * w
    if door: box(c, dx, y0 + .86, .98, 1.78, .12, mix(wall, "#FFF1D6", .6)); box(c, dx, y0 + .82, .80, 1.66, .08, DOORS[i % 7]); [box(c, dx, y0 + .50 + .72 * q, .54, .56, .05, mix(DOORS[i % 7], "#3A2020", .18)) for q in (0, 1)]; disc(c, dx + .28, y0 + .80, .05, "#F6D58A")
    n = max(1, int(w / 1.1))
    for q in range(n):
        for lv in range(1 if h < 4 else 2):
            X, Y = x + (q - (n - 1) / 2) * w / n, y0 + 2.75 + 1.35 * lv
            if Y + .5 > y0 + h: continue
            box(c, X, Y, .62, .86, .05, mix(mix("#6B4A4A", "#FFE9B8", .35), "#FFD78E", lit), 1, "#FBEBD0", .06); line(c, [(X, Y - .4), (X, Y + .4)], .035, "#FBEBD0")
            for s in (-1, 1): rect(c, X + s * .46, Y, .24, .92, DOORS[(i + 2) % 7]); [line(c, [(X + s * .46 - .09, Y - .35 + .14 * z), (X + s * .46 + .09, Y - .35 + .14 * z)], .02, mix(DOORS[(i + 2) % 7], "#2A1818", .35)) for z in range(6)]
            box(c, X, Y - .56, .8, .16, .04, "#8C5238"); [disc(c, X - .32 + .11 * z, Y - .44 + .04 * (z % 2), .075, ("#F0826C", "#F7E0B0", "#8FAE74")[(z + q) % 3]) for z in range(7)]
def _lane(c, lit=0.):
    fade(c, 0, 1.6, 17, 7, [(0, "#EFA36E", 1), (.55, "#FBCB8D", 1), (1, "#FFE9BF", 1)]); r = np.random.default_rng(3); glow(c, 1.1, 1.3, 5.5, "#FFF3CC", 1.); disc(c, 1.1, 1.35, .5, "#FFFBEA")
    for x, h in ((-1.6, .9), (.2, 1.3), (2.0, 1.0), (3.6, .7)): fillbez(c, [(x - 2.2, -1.9), (x - 1, -1.9 + h * 1.7), (x + 1, -1.9 + h * 1.7), (x + 2.2, -1.9)], "#C9996E", .55)
    for x, w, h, i in ((-.75, 1.5, 2.7, 3), (2.95, 1.6, 2.9, 5), (.62, .9, 2.0, 4)): c.save(); facade(c, x, w, h, i, r, -1.75, lit); c.restore()
    for x, w, h, i in ((-6.9, 2.7, 5.0, 0), (-4.35, 2.5, 4.3, 1), (-2.25, 1.8, 3.6, 2), (4.75, 2.2, 4.1, 6), (6.95, 2.4, 4.9, 3)): facade(c, x, w, h, i, r, -1.95, lit)
    fade(c, 0, -3.3, 17, 2.8, [(0, "#E2B184", 1), (.35, "#C08C68", 1), (1, "#7E5349", 1)])
    for j in range(11):
        y = -1.98 - 2.5 * (j / 10) ** 1.5; s = .20 + .42 * (j / 10)
        for q in np.arange(-8 + (j % 2) * s, 8, 2 * s): c.save(); c.translate(q + r.uniform(-.04, .04), y - s * .3); c.scale(1, .42); disc(c, 0, 0, s * .92, mix("#D9A67C", "#94634F", r.random()), .55); c.restore()
    fade(c, 0, -2.15, 17, .5, [(0, "#5A3336", .55), (1, "#5A3336", 0)])
def washing(c, y, t, x0=-5.0, x1=5.2, a=1., seed=0):
    sag = lambda u: y - 1.0 * (1 - (2 * u - 1) ** 2) * .55; line(c, [(lerp(x0, x1, u), sag(u)) for u in np.linspace(0, 1, 30)], .03, "#5E3E38", a)
    for i in range(8):
        u = (i + .8) / 9; X, Y = lerp(x0, x1, u), sag(u); k = ("#F8EDD6", "#E2907A", "#9DB58C", "#EFC978", "#F3D9C4")[(i + seed) % 5]; w = .72 + .2 * U[i, 0]; h = .75 + .5 * U[i, 1]; s = .10 * np.sin(1.3 * t + i * .9)
        fillbez(c, [(X - w / 2, Y), (X - w / 6, Y - .02), (X + w / 6, Y - .02), (X + w / 2, Y), (X + w / 2 + s * .5, Y - h / 2), (X + w / 2 + s, Y - h * .8), (X + w / 2 + s, Y - h), (X + w / 6 + s, Y - h - .10 - s * .5), (X - w / 6 + s, Y - h + .08), (X - w / 2 + s, Y - h), (X - w / 2 + s, Y - h * .8), (X - w / 2 + s * .5, Y - h / 2), (X - w / 2, Y)], k, a); line(c, [(X - w * .15 + s * .4, Y - .12), (X - w * .10 + s, Y - h * .85)], .04, mix(k, "#8A5A4A", .3), .6 * a)
        for q in (-1, 1): box(c, X + q * w * .36, Y, .07, .2, .02, "#B98B5A", a)
def swallows(c, t, a=1.):
    for i in range(5): X = -8 + ((3.1 * i + (1.0 + .25 * i) * t) % 16); Y = 3.1 + .5 * np.sin(.7 * t + 2 * i) - .22 * i; f = .13 * np.sin(6 * t + 2 * i); line(c, [(X - .30, Y + .10 + f), (X, Y), (X + .30, Y + .10 + f)], .05, "#4A2E38", .85 * a); line(c, [(X, Y), (X - .22, Y - .06)], .03, "#4A2E38", a)
def cat(c, x, y, k, t, color="#3B2A2E"):
    with at(c, x, y, k):
        w = .18 * np.sin(1.7 * t); ink(c, color); c.set_line_width(.12); c.move_to(.42, .12); c.curve_to(.95, .1, .95 + w, .5, .75 + w, .85); c.stroke()
        fillbez(c, [(-.45, 0), (-.5, .6), (-.2, .85), (.05, .75), (.4, .7), (.6, .3), (.5, 0)], color); disc(c, -.25, .95, .27, color); poly(c, [(-.5, 1.05), (-.46, 1.38), (-.24, 1.18)], color); poly(c, [(-.04, 1.05), (-.05, 1.38), (-.28, 1.18)], color); [disc(c, -.34 + q * .18, .97, .035, "#F6D58A") for q in (0, 1)]
def lane(m, c, zoom=1., px=0., py=0., wash=1.):
    t = m.time; c.save(); c.scale(zoom, zoom); c.translate(px, py); lay(m, c, still(m, "lane", _lane)); swallows(c, t); wash and washing(c, 3.0, t, -5.3, 5.4); cat(c, -3.05, -2.05, .62, t); c.restore()


# ---------------------------------------------------------------- the workshop
TOPB = -1.75           # the bench's edge
def _shop(c):
    fade(c, 0, 0, 17, 10, [(0, "#A8683F", 1), (.5, "#D09A66", 1), (1, "#B67C50", 1)]); r = np.random.default_rng(5)
    for _ in range(170): rect(c, r.uniform(-8, 8), r.uniform(-2, 4.5), r.uniform(.3, 1.6), r.uniform(.04, .16), "#F3C68E" if r.random() < .6 else "#8C5433", r.uniform(.05, .16))
    # the tall window, with the lane behind it
    box(c, 0, .95, 4.1, 5.6, .3, "#7A4A30"); c.save(); c.rectangle(-1.85, -1.65, 3.7, 5.2); c.clip(); c.save(); c.translate(-.6, .15); c.scale(.80, .80); _lane(c); c.restore(); rect(c, 0, 1, 4, 6, "#FFE9B8", .20); c.restore()
    for X in (-1.85, 0, 1.85): rect(c, X, .95, .14 if X else .17, 5.3, "#F1D7A8")
    for Y in (-1.6, .1, 1.8, 3.52): rect(c, 0, Y, 3.8, .12, "#F1D7A8")
    rect(c, 0, -1.72, 4.6, .22, "#8C5638")
    for s in (-1, 1):                              # the boards with the hooks
        for Y in (3.05, 1.62): box(c, s * 4.65, Y + .52, 4.4, .24, .06, "#6E4029"); rect(c, s * 4.65, Y + .60, 4.3, .04, "#B07A4C")
    glow(c, 0, 1.2, 7.5, "#FFE2A0", .42)
def key(c, x, y, k, turn, color):
    with at(c, x, y, k, turn): c.new_path(); ink(c, color); c.set_line_width(.085); c.arc(0, -.16, .14, 0, 7); c.stroke(); line(c, [(0, -.30), (0, -.82)], .085, color); line(c, [(0, -.80), (.17, -.80)], .085, color); line(c, [(0, -.64), (.13, -.64)], .075, color)
def shop(m, c, sun=0., dim=0., keys=1.):
    """The back of the workshop. sun: the light moves over the wall."""
    t = m.time; lay(m, c, still(m, "shop", _shop))
    if keys:
        for s in (-1, 1):
            for row, Y in enumerate((3.05, 1.62)):
                for i in range(11): q = U[i + 11 * row + (22 if s > 0 else 0)]; key(c, s * 4.65 - 2.0 + .40 * i, Y + .42, .85 + .35 * q[0], .10 * np.sin(1.1 * t + 6 * q[1]) + .05 * np.sin(2.3 * t + i), mix(["#E7B85C", "#B98B5A", "#F3D693", "#C6733F", "#9A8F86"][int(q[2] * 5)], "#FFF3CC", .35 * max(0, np.sin(1.1 * t + 6 * q[1])) ** 6))
    c.save(); g = cairo.LinearGradient(0, 3, -3 + 6 * sun, -3); g.add_color_stop_rgba(0, 1, .92, .68, .34); g.add_color_stop_rgba(1, 1, .85, .55, 0); c.set_source(g); q = 5.5 * (sun - .5); c.move_to(-1.8, 3.5); c.line_to(1.8, 3.5); c.line_to(3.4 + q, -4.5); c.line_to(-3.4 + q, -4.5); c.close_path(); c.fill(); c.restore()
    for i in range(26): q = U[60 + i]; a = .5 + .5 * np.sin(.7 * t + 9 * q[3]); disc(c, -3.5 + 7 * q[0] + .3 * np.sin(.3 * t + 6 * q[1]), 3.4 - ((q[2] * 6 + .12 * t) % 6), .022, "#FFF4D0", .7 * a)
    dim > .01 and rect(c, 0, 0, 16, 9.4, "#1A0E1C", dim)
def _bench(c):
    r = np.random.default_rng(9); fade(c, 0, TOPB - .16, 17, .44, [(0, "#C98A55", 1), (.25, "#A9683B", 1), (1, "#7A4629", 1)]); line(c, [(-8.5, TOPB + .06), (8.5, TOPB + .06)], .04, "#F3C68E"); fade(c, 0, -3.3, 17, 2.7, [(0, "#2F5A4C", 1), (1, "#1E3D36", 1)])
    for j in range(4):
        for i in range(24): x, y = -8.2 + .72 * i + .36 * (j % 2), -2.46 - .56 * j; k = mix("#5E947C", "#3F7462", r.random()); box(c, x, y, .67, .51, .07, k); box(c, x - .05, y + .14, .42, .10, .05, "#CFE6CF", .16)
    fade(c, 0, -2.3, 17, .5, [(0, "#102420", .6), (1, "#102420", 0)])
def bench(m, c, dim=0.): lay(m, c, still(m, "bench", _bench)); dim > .01 and rect(c, 0, -3.2, 16, 3, "#1A0E1C", dim)


# ---------------------------------------------------------------- people
APP = dict(hair="#6B3F26", skin="#F0BE94", shirt="#F6E9CF", apron="#D9A14A", glasses=1, style="mop"); APP2 = dict(hair="#2E1F22", skin="#B97F58", shirt="#F1D9C6", apron="#7FA07A", glasses=1, style="curls")
TEACHER = dict(hair="#A9927F", skin="#F2C7A2", shirt="#9A7B58", apron=None, glasses=0, style="bun"); LADY = dict(hair="#8E3B2E", skin="#EDB98F", shirt="#E07A62", apron=None, glasses=0, style="scarf"); SAILOR = dict(hair="#D9B26A", skin="#E8B088", shirt="#7E8A86", apron=None, glasses=0, style="cap"); BAKER = dict(hair="#5A3A2C", skin="#C98E68", shirt="#FBF3E2", apron="#EBDCC0", glasses=0, style="hat"); KID = [dict(hair=h, skin=s, shirt=q, apron=None, glasses=g, style=y) for h, s, q, g, y in (("#C46A32", "#F6CDA6", "#8FB08A", 0, "mop"), ("#2E1F22", "#9A6646", "#EFC978", 1, "curls"), ("#7A4A2E", "#F0BE94", "#E2907A", 0, "bun"))]
def person(c, x, y, k, w, t, hands=((-.75, -1.55), (.75, -1.55)), smile=1., coat_=0., lining=0., look=0., nod=0., a=1., legs=False):
    """Seen from the front down to the hips. (x, y) is the base of the neck. coat_: how far the black coat is on. lining: how much red shows."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y + .025 * np.sin(1.6 * t + x), k):
        shirt = rgb(w["shirt"]); shade = mix(shirt, "#5A2E2E", .25); cl = lambda q: mix(q, "#1E1722", coat_)
        if legs: [line(c, [(q * .30, -2.3), (q * .30 + .10 * np.sin(5 * t + (q > 0) * PI), -3.75)], .34, "#3A2A33") for q in (-1, 1)]; [box(c, q * .30 + .10 * np.sin(5 * t + (q > 0) * PI) + .08, -3.85, .5, .22, .1, "#241920") for q in (-1, 1)]
        flare = .32 * coat_; fillbez(c, [(-.28, .10), (-.8, .02), (-1.0, -.25), (-1.0, -.8), (-1.0, -1.4), (-.95 - flare, -2.2), (-.92 - flare, -2.9 - .5 * coat_), (-.4, -3.0 - .5 * coat_), (.4, -3.0 - .5 * coat_), (.92 + flare, -2.9 - .5 * coat_), (.95 + flare, -2.2), (1.0, -1.4), (1.0, -.8), (1.0, -.25), (.8, .02), (.28, .10), (.1, .0), (-.1, .0), (-.28, .10)], cl(shirt), 1)
        if w["apron"]: q = 1 - coat_; box(c, 0, -1.75, 1.36, 2.3, .18, w["apron"], clip(1.2 * q)); [line(c, [(s * .52, -.68), (s * .42, .02)], .12, w["apron"], q) for s in (-1, 1)]; box(c, 0, -1.55, .72, .46, .08, mix(w["apron"], "#5A2E1A", .18), q)
        elif coat_ < .5: line(c, [(0, -.2), (0, -2.6)], .03, shade); [disc(c, .10, -.5 - .5 * i, .045, "#F6E3BE") for i in range(4)]; poly(c, [(-.3, .1), (0, -.35), (-.12, -.5), (-.5, .02)], shade); poly(c, [(.3, .1), (0, -.35), (.12, -.5), (.5, .02)], shade)
        if coat_ > .01:
            o = lining; ink(c, mix("#7E1828", "#E8354A", clip(o)), coat_); c.move_to(0, -.15); c.curve_to(-.10 - .30 * o, -1.2, -.12 - .5 * o, -2.2, -.16 - .72 * o, -3.4); c.line_to(.16 + .72 * o, -3.4); c.curve_to(.12 + .5 * o, -2.2, .10 + .30 * o, -1.2, 0, -.15); c.fill()
            if o > .05: fillbez(c, [(0, -.3), (-.1 - .1 * o, -1.2), (-.1 - .2 * o, -2.2), (-.12 - .3 * o, -3.4), (0, -3.4), (0, -3.4), (.12 + .3 * o, -3.4), (.1 + .2 * o, -2.2), (.1 + .1 * o, -1.2), (0, -.3)], "#2A1420", coat_)
            for s in (-1, 1): poly(c, [(s * .22, .32), (s * .62, .18), (s * .52, -.55), (s * .02, -1.0)], "#33283B", coat_); line(c, [(s * .22, .32), (s * .62, .18), (s * .52, -.55), (s * .02, -1.0)], .025, "#7C6788", coat_)
        for s, (hx, hy) in zip((-1, 1), hands):
            sx, sy = s * .86, -.28; ex, ey = (sx + hx) / 2 + s * .24, (sy + hy) / 2 - .10; line(c, [(sx, sy), (ex, ey)], .40, cl(mix(shirt, "#5A2E2E", .10))); line(c, [(ex, ey), (hx, hy)], .27 + .10 * coat_, cl(w["skin"] if w["apron"] else mix(shirt, "#5A2E2E", .10)))
            if w["apron"] and coat_ < .5: line(c, [(ex, ey), (ex + .12 * (hx - ex), ey + .12 * (hy - ey))], .40, mix(shirt, "#FFFFFF", .3))
            disc(c, hx, hy, .17, w["skin"])
        rect(c, 0, .14, .34, .42, mix(w["skin"], "#8A4A34", .28)); hy = .80 - .05 * nod; hx = .05 * look; st = w["style"]; hair = w["hair"]
        if st == "bun": disc(c, hx + .06, hy + .66, .25, hair)
        if st in ("mop", "bun"): c.save(); c.translate(hx, hy + .10); c.scale(1.06, 1.08); disc(c, 0, 0, .56, hair); c.restore()
        if st == "curls": [disc(c, hx + .50 * np.cos(u), hy + .14 + .50 * np.sin(u), .24, hair) for u in np.linspace(-.25, PI + .25, 9)]
        if st == "scarf": c.save(); c.translate(hx, hy); c.scale(1.05, 1.15); disc(c, 0, 0, .60, "#F0C36B"); c.restore(); poly(c, [(hx - .35, hy - .5), (hx + .35, hy - .5), (hx, hy - .95)], "#F0C36B")
        for s in (-1, 1): st != "scarf" and disc(c, hx + s * .47, hy - .02, .12, mix(w["skin"], "#C06A4A", .25))
        c.save(); c.translate(hx, hy); c.scale(1, 1.16); disc(c, 0, 0, .47, w["skin"]); c.restore()
        if st in ("mop", "curls"): fillbez(c, [(hx - .50, hy + .10), (hx - .52, hy + .62), (hx - .15, hy + .72), (hx + .05, hy + .68), (hx + .42, hy + .66), (hx + .54, hy + .42), (hx + .49, hy + .10), (hx + .36, hy + .34), (hx + .20, hy + .36), (hx + .05, hy + .24), (hx - .16, hy + .36), (hx - .36, hy + .34), (hx - .50, hy + .10)], hair)
        if st == "bun" or st == "scarf": fillbez(c, [(hx - .47, hy + .06), (hx - .46, hy + .56), (hx - .1, hy + .60), (hx, hy + .58), (hx + .3, hy + .60), (hx + .47, hy + .46), (hx + .47, hy + .06), (hx + .30, hy + .34), (hx - .1, hy + .42), (hx - .47, hy + .06)], hair)
        if st == "hat": box(c, hx, hy + .52, 1.02, .24, .08, "#EFE3CB"); [disc(c, hx + q, hy + .82, .30, "#FFFAEE") for q in (-.32, 0, .32)]
        if st == "cap": box(c, hx, hy + .42, 1.04, .20, .08, "#33403C"); fillbez(c, [(hx - .54, hy + .5), (hx - .6, hy + .95), (hx + .6, hy + .95), (hx + .54, hy + .5)], "#F1E9D8")
        bl = 0. if (t * .31 + x * .7) % 1 < .035 else 1.
        for s in (-1, 1):
            ex = hx + s * .185 + .04 * look; box(c, ex, hy + .03, .085, .12 * bl + .02, .04, "#2B1A20"); line(c, [(ex - .10, hy + .21 + .03 * (smile < 0) * s * -1), (ex + .10, hy + .21 + .03 * (smile < 0) * s)], .04, mix(hair, "#2B1A20", .3)); disc(c, hx + s * .28, hy - .15, .09, "#E8745A", .28 * clip(smile))
            if w["glasses"]: c.new_path(); ink(c, "#4A2E22"); c.set_line_width(.04); c.arc(ex, hy + .03, .165, 0, 7); c.stroke(); disc(c, ex - .05, hy + .09, .04, "#FFFFFF", .5)
        w["glasses"] and line(c, [(hx - .03, hy + .04), (hx + .05, hy + .04)], .035, "#4A2E22"); line(c, [(hx + .02, hy - .05), (hx + .05, hy - .11)], .03, mix(w["skin"], "#8A4A34", .5)); ink(c, "#7A2E2A"); c.set_line_width(.05); c.move_to(hx - .14, hy - .26 + .03 * smile); c.curve_to(hx - .06, hy - .26 - .07 * smile, hx + .06, hy - .26 - .07 * smile, hx + .14, hy - .26 + .03 * smile); c.stroke()
        if coat_ > .3: [poly(c, [(s * .20, .02), (s * .60, .10), (s * .66, .55), (s * .40, .36)], "#2A2030", coat_) for s in (-1, 1)]; [line(c, [(s * .20, .02), (s * .40, .36), (s * .66, .55)], .025, "#8C7698", coat_) for s in (-1, 1)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def basket(c, x, y, k=1.):
    with at(c, x, y, k): ink(c, "#8C5A34"); c.set_line_width(.09); c.new_path(); c.arc(0, .1, .5, 0, PI); c.stroke(); [disc(c, -.35 + .23 * i, .14, .17, ("#E07A62", "#EFC978", "#8FAE74", "#E07A62")[i]) for i in range(4)]; box(c, 0, -.2, 1.3, .62, .15, "#B9804C"); [line(c, [(-.6, -.05 - .15 * j), (.6, -.05 - .15 * j)], .03, "#7A4A2A") for j in range(3)]


# ---------------------------------------------------------------- the lock and the coats
CRACK = [(.34, .42), (.10, .20), (.24, .02), (-.08, -.14), (.06, -.36), (-.20, -.52), (-.12, -.74)]
def lock(c, x, y, k=1., crack=0., face=1., turn=0., a=1., light=0., open_=0.):
    """A brass padlock about 1.5 wide and 2.2 high, its body's middle at (x, y). face: 1 is the front, -1 the back, 0 edge on. crack: how much of the red line on the back is drawn."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y, k, turn):
        c.save(); c.scale(max(.10, abs(face)), 1); c.save(); c.translate(.06, -1.0); c.scale(1, .14); disc(c, 0, 0, .95, "#2A1410", .35); c.restore()
        c.set_line_width(.24); ink(c, "#8E8A86"); c.move_to(-.44, .5); c.line_to(-.44, .95 + .3 * open_); c.curve_to(-.44, 1.62 + .3 * open_, .44, 1.62 + .3 * open_, .44, .95 + .3 * open_); c.line_to(.44, .5 if open_ < .1 else .9); c.stroke(); c.set_line_width(.07); ink(c, "#E9E4DC"); c.move_to(-.49, .5); c.line_to(-.49, .95 + .3 * open_); c.curve_to(-.48, 1.55 + .3 * open_, 0, 1.55 + .3 * open_, .1, 1.45 + .3 * open_); c.stroke()
        box(c, 0, -.12, 1.62, 1.66, .26, "#7A4E1E"); rounded(c, 0, -.09, 1.52, 1.56, .22); g = cairo.LinearGradient(-.8, .7, .8, -.9); [g.add_color_stop_rgba(q, *mix(k_, "#FFF3C4", .25 * light), 1) for q, k_ in ((0, "#F9DE96"), (.35, "#E2AE4E"), (.7, "#C08630"), (1, "#8E5C22"))]; c.set_source(g); c.fill(); box(c, 0, -.09, 1.30, 1.34, .16, None, 1, "#8E5C22", .03)
        [disc(c, sx * .60, -.09 + sy * .62, .055, "#7A4E1E") for sx in (-1, 1) for sy in (-1, 1)]
        if face > 0: disc(c, 0, .08, .20, "#3A2414"); poly(c, [(-.09, .05), (.09, .05), (.15, -.48), (-.15, -.48)], "#3A2414"); c.new_path(); ink(c, "#F9DE96"); c.set_line_width(.03); c.arc(0, .08, .23, .5, 3); c.stroke()
        elif crack > .01: n = crack * (len(CRACK) - 1); p = [CRACK[0]] + [CRACK[i] if i <= n else tuple(np.array(CRACK[i - 1]) + (np.array(CRACK[i]) - CRACK[i - 1]) * (n - i + 1)) for i in range(1, len(CRACK)) if i < n + 1]; line(c, p, .17, "#5A0F1C", .8); line(c, p, .09, RED); glow(c, .02, -.1, .8, RED, .30 * crack)
        c.restore()
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def coat(c, x, y, k, color, t, sway=0., lift=0., open_=0., villain=False, extra=None, a=1.):
    """A coat on its hook at (x, y), about 1.9 wide and 3.7 long. lift: one sleeve rises. open_: the red lining shows."""
    if a < .01: return
    if a < .99: c.push_group()
    s = sway + .025 * np.sin(1.1 * t + x)
    with at(c, x, y, k, s):
        d, hi = mix(color, "#1A0E1C", .30), mix(color, "#FFE3B0", .28 if not villain else .0); hem = lambda u: .10 * np.sin(1.4 * t + 4 * u) + .5 * s * u; L = -3.75
        for q in (-1, 1):
            r = (-.16 - .02 * np.sin(1.3 * t)) * -q if q < 0 else .16 + 1.35 * lift + .05 * lift * np.sin(3 * t)
            with at(c, q * .62, -.42, 1, r if q > 0 else -.16):
                fillbez(c, [(-.24, .12), (-.27, -.8), (-.25, -1.5), (-.22, -2.1), (-.08, -2.2), (.08, -2.2), (.22, -2.1), (.25, -1.5), (.27, -.8), (.24, .12)], d); line(c, [(-.18, -1.9), (.18, -1.9)], .05, hi if not villain else "#6E5A78"); villain and lift > .05 and rect(c, 0, -2.16, .36, .10, RED, clip(3 * lift))
        fillbez(c, [(-.20, -.05), (-.55, -.12), (-.80, -.25), (-.82, -.6), (-.72, -1.5), (-.92, -2.6), (-1.02, L + hem(-1)), (-.5, L - .12 + hem(-.5)), (.5, L + .10 + hem(.5)), (1.02, L + hem(1)), (.92, -2.6), (.72, -1.5), (.82, -.6), (.80, -.25), (.55, -.12), (.20, -.05), (.1, -.1), (-.1, -.1), (-.20, -.05)], color)
        for q in (-.55, -.2, .35, .62): ink(c, hi if not villain else "#4C3B58", .55); c.set_line_width(.035); c.move_to(q * .7, -1.3); c.curve_to(q * .9, -2, q * 1.1, -2.8, q * 1.25, L + .2 + hem(q)); c.stroke()
        if villain:
            o = open_; ink(c, mix("#8E1B2E", "#F03B50", clip(.4 + o))); c.move_to(.02, -.45); c.curve_to(-.05 - .25 * o, -1.4, -.04 - .55 * o, -2.6, -.05 - .72 * o, L + hem(-.3)); c.line_to(.08 + .72 * o, L + hem(.3)); c.curve_to(.06 + .55 * o, -2.6, .06 + .25 * o, -1.4, .02, -.45); c.fill()
            if o > .05: ink(c, "#1C0C16"); c.move_to(.02, -.8); c.curve_to(-.02 - .06 * o, -1.6, -.02 - .26 * o, -2.8, -.02 - .36 * o, L + .1); c.line_to(.05 + .36 * o, L + .1); c.curve_to(.04 + .26 * o, -2.8, .04 + .06 * o, -1.6, .02, -.8); c.fill()
            line(c, [(-.80, -.28), (-.80, -.7), (-.72, -1.5), (-.93, -2.7), (-1.0, L + .1 + hem(-1))], .03, "#8F7AA0", .8); line(c, [(.80, -.28), (.80, -.7), (.72, -1.5), (.93, -2.7), (1.0, L + .1 + hem(1))], .03, "#F0A56C", .7)
        else: line(c, [(.02, -.5), (.04, L + .1)], .035, d)
        for q in (-1, 1): poly(c, [(q * .10, -.02), (q * .42, -.08), (q * .50, -.70), (q * .04, -1.15)], hi if not villain else "#3A2D46"); villain and line(c, [(q * .42, -.08), (q * .50, -.70), (q * .04, -1.15)], .025, "#8F7AA0")
        [disc(c, .14, -1.45 - .42 * i, .055, "#C98A55" if villain else hi) for i in range(3)]
        if extra == "apron": rect(c, 0, -2.0, 1.1, .05, d)
        if extra == "check": [line(c, [(-.8, -.9 - .35 * i), (.8, -.9 - .35 * i)], .02, hi, .5) for i in range(8)]
        if extra == "stripe": [line(c, [(-.8, -1.8 - .3 * i), (.8, -1.8 - .3 * i)], .06, "#F1E9D8", .5) for i in range(3)]
        c.new_path(); ink(c, "#5A3A2A"); c.set_line_width(.05); c.arc(0, .02, .10, 0, PI); c.stroke()
    disc(c, x, y + .10 * k, .10 * k, "#5A3424"); disc(c, x - .03 * k, y + .13 * k, .04 * k, "#E0A972")
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def _pegs(c):
    fade(c, 0, 0, 17, 10, [(0, "#8C5236", 1), (.45, "#D59A68", 1), (1, "#9A5E3E", 1)]); r = np.random.default_rng(12)
    for i in range(15): x = -8.2 + 1.18 * i; fade(c, x, -.5, 1.12, 7.4, [(0, mix("#C98A5E", "#E0AC78", r.random()), .85), (1, mix("#8E5539", "#A5683F", r.random()), .9)]); line(c, [(x + .58, 3.2), (x + .58, -4.4)], .05, "#5E3424", .7); line(c, [(x - .54, 3.2), (x - .54, -4.4)], .02, "#F6CF96", .4)
    for _ in range(120): x, y = r.uniform(-8, 8), r.uniform(-4, 3); line(c, [(x, y), (x + r.uniform(-.03, .03), y - r.uniform(.3, 1.2))], .015, "#6E3E28", .35)
    box(c, 0, 2.95, 17, .52, .05, "#6E4029"); rect(c, 0, 3.14, 17, .06, "#C08A58"); fade(c, 0, -4.0, 17, .9, [(0, "#4A2A22", 1), (1, "#2E1A18", 1)]); rect(c, 0, -3.56, 17, .08, "#8C5A3C"); glow(c, -5, 3.0, 8, "#FFE7AE", .5); fade(c, 0, 0, 17, 10, [(0, "#2A1420", .12), (.4, "#2A1420", 0), (1, "#2A1420", .30)])
ROW = [("#FBF3E2", None, "baker"), ("#A58258", "check", "teacher"), ("#7E8A86", "stripe", "sailor"), ("#D9A14A", "apron", "locksmith")]; PX = [-5.35, -2.85, -.35, 2.15, 4.85]
def pegs(m, c, dim=0.): lay(m, c, still(m, "pegs", _pegs)); q = m.time; glow(c, -4 + .3 * np.sin(.4 * q), 2.5, 6, "#FFE7AE", .22); dim > .01 and rect(c, 0, 0, 16, 9.4, "#1A0E1C", dim)


# ---------------------------------------------------------------- paper, plates and dials
def page(c, x, y, k=1., turn=0., seed=0, crack=0., a=1., tone=CREAM, lines=9, w=2.6, h=3.4):
    """A program, as rows of plain bars. Nothing on it can be read."""
    if a < .01: return
    with at(c, x, y, k, turn):
        rect(c, .08, -.10, w, h, "#2A1410", .35 * a); rect(c, 0, 0, w, h, tone, a); r = np.random.default_rng(seed + 3); ind = 0
        for i in range(lines):
            ind = int(np.clip(ind + r.integers(-1, 2), 0, 3)); W = r.uniform(.7, 1.6) * w / 2.6; Y = h / 2 - .38 - i * (h - .6) / lines; box(c, -w / 2 + .28 + .20 * ind + W / 2, Y, W, .13, .06, ("#8E7F6C", "#C2884A", "#7FA07A")[r.integers(3)], .9 * a); r.random() < .5 and W < 1.2 and box(c, -w / 2 + .28 + .20 * ind + W + .28, Y, .38, .13, .06, "#B9A78E", .9 * a)
        if crack > .01:
            p = [(w * .30, h * .42), (w * .05, h * .20), (w * .20, h * .02), (-w * .10, -h * .14), (w * .04, -h * .28), (-w * .16, -h * .44)]; n = crack * 5; q = [p[0]] + [p[i] if i <= n else tuple(np.array(p[i - 1]) + (np.array(p[i]) - p[i - 1]) * (n - i + 1)) for i in range(1, 6) if i < n + 1]; line(c, q, .10, "#5A0F1C", .5 * a); line(c, q, .06, RED, a)
def storm(c, t, n=34, k=1., crack=0., a=1.):
    """Pages in the wind."""
    for i in range(n):
        q = U[100 + i]; z = .35 + .65 * q[2]; X = -9.5 + ((q[0] * 19 + t * (2.6 + 3 * z)) % 19); Y = -3.6 + 7.2 * q[1] + .6 * np.sin(1.1 * t + 9 * q[3]); f = np.cos(1.6 * t * (.5 + q[4]) + 6 * q[5]); c.save(); c.translate(X, Y); c.rotate(.5 * np.sin(.9 * t + 7 * q[3])); c.scale(max(.18, abs(f)), 1); page(c, 0, 0, .62 * z * k, 0, i, crack, a, mix(CREAM, "#D9B48A", .4 * (f < 0))); c.restore()
def _cloth(c):
    fade(c, 0, 0, 17, 10, [(0, "#F0D2A4", 1), (1, "#D9A878", 1)])
    for i in range(24): rect(c, -8.3 + .72 * i, 0, .34, 10, "#E2907A", .16)
    for i in range(15): rect(c, 0, -4.8 + .72 * i, 17, .34, "#E2907A", .16)
    r = np.random.default_rng(2)
    for _ in range(26): x, y = r.uniform(-8, 8), r.uniform(-4.4, 4.4); [disc(c, x + r.uniform(-.7, .7), y + r.uniform(-.5, .5), r.uniform(.15, .5), "#8C5A3C", .05) for _ in range(6)]
    glow(c, -4, 3, 8, "#FFF6D8", .6)
def plates(m, c, up, red, t, x=0., y=0., k=1., gone=0.):
    """A hundred answers as plates, seen from above. up: how many are laid. red: {number: share}. The vine's shadow moves over the cloth."""
    for i in range(14): q = U[330 + i]; leaf(c, -8 + 17 * q[0] + .5 * np.sin(.6 * t + 6 * q[1]), 4.2 - 8.4 * q[2] ** 1.3 + .25 * np.sin(.8 * t + 5 * q[3]), 1.5 + 1.2 * q[4], 6 * q[5] + .25 * np.sin(.7 * t + i), "#7A4A3A", .20)
    glow(c, 6 * np.sin(.5 * t - 1), 1.2, 5, "#FFF0C0", .65); poly(c, [(q_ := -9 + (1.1 * t) % 6, 5), (q_ + 1.5, 5), (q_ + 4.5, -5), (q_ + 2.5, -5)], "#FFE3A0", .20); poly(c, [(q_ + 6, 5), (q_ + 8, 5), (q_ + 11, -5), (q_ + 8.5, -5)], "#FFE3A0", .20)
    for i in range(100):
        f = clip(up - i)
        if f < .01: continue
        X, Y = x + k * .97 * (i % 10 - 4.5), y + k * .74 * (4.5 - i // 10)
        r = red.get(i, 0.); s = k * .33 * (1 + .5 * (1 - f)) * (1 + .25 * np.sin(PI * clip(r))); c.save(); c.translate(X, Y); disc(c, .04, -.06, s * 1.06, "#5A2E1E", .30 * f); disc(c, 0, 0, s, mix("#FFFDF4", RED, r), f); disc(c, 0, 0, s * .66, mix("#EFE3CB", "#FFD0CC", r), f); disc(c, 0, 0, s * .58, "#FFFDF4", f); r > .3 and glow(c, 0, 0, s * 2.2, RED, .35 * r); c.restore()
def pick(n, seed): return list(np.random.default_rng(seed).permutation(100)[:n])
def dial(c, x, y, r, v, t=0., a=1., lab=None, hot=0.):
    """A brass dial. v: 0 lowest, 1 highest. hot: the pointer's trail turns red."""
    if a < .01: return
    c.save(); c.translate(x, y); a < .99 and c.push_group(); disc(c, .06 * r, -.09 * r, 1.05 * r, "#1A0C10", .4); disc(c, 0, 0, r, "#8A5A24"); disc(c, 0, 0, .95 * r, "#E2B45E"); disc(c, 0, 0, .86 * r, "#A8752F"); disc(c, 0, 0, .81 * r, "#FBF1DA")
    if v > .03: c.new_path(); ink(c, mix("#CDB48E", RED, hot)); c.set_line_width(.13 * r); c.arc_negative(0, 0, .66 * r, PI * 1.2, PI * (1.2 - 1.4 * clip(v))); c.stroke()
    for j in range(11): u = PI * (1.2 - 1.4 * j / 10); line(c, [(.74 * r * np.cos(u), .74 * r * np.sin(u)), (.60 * r * np.cos(u), .60 * r * np.sin(u))], .026 * r, "#5B4632")
    u = PI * (1.2 - 1.4 * clip(v + .010 * np.sin(17 * t + x), 0, 1.02)); line(c, [(-.14 * r * np.cos(u), -.14 * r * np.sin(u)), (.60 * r * np.cos(u), .60 * r * np.sin(u))], .06 * r, "#3A2030"); disc(c, 0, 0, .09 * r, "#5B3338"); lab and lab.draw(c, 0, -.46 * r, room=1.1 * r)
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
    c.restore()
def bar(c, x, y, w, h, a=1.):
    """A white bar standing at y: a share of answers."""
    if a > .01 and h > .001: rect(c, x + .07, y + h / 2 - .03, w, h, "#2A1410", .45 * a); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgba(q, *rgb(k), a) for q, k in ((0, "#FFFFFF"), (.6, "#FBF6EC"), (1, "#DCD2C4"))]; c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def panel(c, x, y, w, h, a=1., color=NIGHT, solid=.88): box(c, x, y, w, h, .25, color, solid * a)


# ---------------------------------------------------------------- the table under the vine
def leaf(c, x, y, s, turn, color, a=1.):
    with at(c, x, y, s, turn): fillbez(c, [(0, .5), (-.45, .35), (-.55, -.1), (0, -.55), (.55, -.1), (.45, .35), (0, .5)], color, a); line(c, [(0, .4), (0, -.5)], .04, mix(color, "#F6E3A8", .35), a)
def _dinner(c):
    fade(c, 0, 1.2, 17, 8, [(0, "#3E2A56", 1), (.35, "#8E4E6E", 1), (.7, "#E8896A", 1), (1, "#FBC98A", 1)]); r = np.random.default_rng(8); [disc(c, r.uniform(-8, 8), r.uniform(2, 4.6), r.uniform(.01, .025), "#FFF3DC", r.uniform(.3, .8)) for _ in range(40)]; glow(c, 2.5, -.3, 6, "#FFD9A0", .9)
    for x, w, h, i in ((-6.9, 2.4, 3.6, 0), (-4.7, 2.0, 3.0, 1), (5.0, 2.2, 3.1, 4), (7.0, 2.2, 3.7, 2)): facade(c, x, w, h, i, r, -1.6, .8, False)
    rect(c, 0, 1, 17, 8, "#4A2444", .20); fade(c, 0, -2.6, 17, 3.2, [(0, "#A86B5A", 1), (1, "#4A2C38", 1)])
    for X in (-7.0, 7.0): rect(c, X, 0, .30, 9, "#5E3A2C"); rect(c, X - .08, 0, .05, 9, "#A8724A")
    rect(c, 0, 3.72, 17, .22, "#5E3A2C")
def _vine(c):
    r = np.random.default_rng(21)
    for i in range(330): x = r.uniform(-8.2, 8.2); y = 4.35 - r.random() ** 1.5 * (.75 + 1.6 * (abs(x) / 8) ** 3); leaf(c, x, y, r.uniform(.28, .58), r.uniform(-1.2, 1.2), mix(("#5F7F4A", "#86A05A", "#3F5E40")[r.integers(3)], "#F2B66A", r.uniform(0, .35)))
    for x in (-5.6, -2.2, 1.7, 5.2): [disc(c, x + .13 * (j % 3 - 1) + .05 * (j // 3 % 2), 2.95 - .17 * (j // 3) - .02 * j, .115 - .006 * j, mix("#7A3B62", "#B0608A", r.random())) for j in range(10)]
def candle(c, x, y, k, t, low=0.):
    f = (1 - .75 * low) * (1 + .10 * np.sin(9 * t + 5 * x) + .06 * np.sin(23 * t + x)); glow(c, x, y + 1.05 * k, 1.9 * k, "#FFDF9A", .75 * f); box(c, x, y + .42 * k, .20 * k, .85 * k, .05, "#FFF6E0"); disc(c, x, y, .22 * k, "#C98A3C"); s = .05 * np.sin(7 * t + x); fillbez(c, [(x, y + .85 * k), (x - .13 * k, y + 1.0 * k), (x - .05 * k, y + 1.15 * k), (x + s * k, y + (.95 + .42 * f) * k), (x + .06 * k, y + 1.15 * k), (x + .13 * k, y + 1.0 * k), (x, y + .85 * k)], "#FFE9A8")
SCRAWL = [[(-1.0 + .11 * i, .22 * np.sin(2.1 * i + s) * (1 if i % 3 else .4)) for i in range(20)] for s in (0, 1.7, 3.1)]
def card(c, x, y, k=1., cover=1., write=1., i=0, turn=0., a=1.):
    """A place card. The name is only a scrawl, and a black bar slides over it."""
    with at(c, x, y, k, turn): poly(c, [(-1.5, -.7), (1.5, -.7), (1.62, -.95), (-1.38, -.95)], "#3A1E22", .4 * a); box(c, 0, 0, 3.0, 1.45, .06, "#FFF8E6", a, "#D9B071", .05); n = max(2, int(20 * write)); line(c, SCRAWL[i][:n], .06, "#4A2E3A", a * (write > .02)); w = 2.6 * cover; rect(c, -1.3 + w / 2, 0, w, .78, "#0F0B12", a)
def dinner(m, c, low=0., guests=0., cover=1., cards=1., write=1., zoom=1., px=0., py=0., warm=0., who=(LADY, BAKER, SAILOR), seat=None):
    """The long table. low: the candles gutter. guests: three ordinary people sit down."""
    t = m.time; c.save(); c.scale(zoom, zoom); c.translate(px, py); lay(m, c, still(m, "dinner", _dinner)); X3 = (-4.2, 0., 4.2)
    for i, X in enumerate(X3): box(c, X, -.75, 1.9, 2.6, .35, "#6E4029"); box(c, X, -.65, 1.5, 2.1, .25, "#8C5638"); [rect(c, X + q, -.8, .12, 2.0, "#6E4029") for q in (-.4, 0, .4)]
    for i, X in enumerate(X3): g = clip(guests * 1.8 - .4 * i); g > .01 and person(c, X, -.55 - .4 * (1 - g), 1.12, who[i], t + i, ((-.8, -1.0), (.8, -1.0)), a=g)
    if seat: seat(c, t)
    fade(c, 0, -2.75, 17, 2.7, [(0, "#FFF3DC", 1), (.28, "#F1D8B6", 1), (.30, "#D9B896", 1), (1, "#A67A6A", 1)])
    for i in range(12): q = -7.6 + 1.4 * i; line(c, [(q, -2.2), (q + .12 * np.sin(i), -4.2)], .05, "#B08A78", .5)
    for X in X3: c.save(); c.translate(X, -1.72); c.scale(1, .26); disc(c, 0, 0, .95, "#C9A183", .6); disc(c, 0, .15, .86, "#FFFDF4"); disc(c, 0, .15, .60, "#EFE3CB"); c.restore()
    for X in (-6.2, -2.1, 2.1, 6.2): candle(c, X, -1.72, .95, t, low)
    for i, X in enumerate(X3): cards > .01 and card(c, X, -2.60, .93, clip(cover * 3 - i), clip(write * 3 - i), i, .015 * (i - 1), cards)
    lay(m, c, still(m, "vine", _vine)); [glow(c, x, 3.0 + .05 * np.sin(t + x), 1.0, LAMP, .55) or disc(c, x, 3.0 + .05 * np.sin(t + x), .11, "#FFF0C0") for x in (-6.4, -3.9, -.3, 3.4, 6.5)]
    low > .01 and rect(c, 0, 0, 17, 10, "#160A1A", .42 * low); warm > .01 and rect(c, 0, 0, 17, 10, "#FFD79A", .16 * warm); c.restore()


# ---------------------------------------------------------------- the lane at dusk, the lagoon
HX = [(-5.6 + 2.24 * (i % 6), 1.05 if i < 6 else -2.05) for i in range(12)]
def _dusk(c):
    fade(c, 0, 0, 17, 10, [(0, "#2A1E46", 1), (.4, "#6E3F66", 1), (.62, "#C96F62", 1), (1, "#4A2C3C", 1)]); r = np.random.default_rng(4); [disc(c, r.uniform(-8, 8), r.uniform(2.6, 4.6), r.uniform(.01, .03), "#FFF3DC", r.uniform(.3, .9)) for _ in range(60)]
    for q in (6, 0):
        y0 = HX[q][1] - 1.15; q == 0 and rect(c, 0, y0 - .02, 17, .4, "#6B4248")
    for i, (x, y) in enumerate(HX[:6] + HX[6:]):
        w = 2.1; h = 2.25; wall = mix(WALLS[i % 7], "#3A2248", .42); rect(c, x, y, w, h, wall); poly(c, [(x - w / 2 - .1, y + h / 2), (x + w / 2 + .1, y + h / 2), (x + w / 2 - .25, y + h / 2 + .5), (x - w / 2 + .25, y + h / 2 + .5)], mix(ROOFS[i % 4], "#2A1838", .35)); rect(c, x, y - 1.18, w + .14, .14, "#3E2630")
        box(c, x - .62, y - .48, .56, 1.28, .06, mix(DOORS[i % 7], "#2A1838", .25))
    fade(c, 0, -3.85, 17, .8, [(0, "#5E3A44", 1), (1, "#33202C", 1)])
def dusk(m, c, on=12., red={}):
    """Twelve workshops at dusk. red: {house: how much of its window glows red}."""
    lay(m, c, still(m, "dusk", _dusk)); t = m.time
    for i, (x, y) in enumerate(HX):
        o = clip(on - i); r = red.get(i, 0.); k = mix(mix("#2E1F38", "#FFD78E", o), RED, r); glow(c, x + .36, y + .05, 1.5, mix(LAMP, RED, r), .45 * o + .5 * r); box(c, x + .36, y + .02, 1.02, 1.35, .08, k, 1, "#F3DDB4", .07); line(c, [(x + .36, y - .62), (x + .36, y + .66)], .05, "#F3DDB4"); lock(c, x + .36, y - .16, .26, 1., -1 if r > .3 else 1, .04 * np.sin(t + i), o)
def _lagoon(c):
    fade(c, 0, 2.6, 17, 4, [(0, "#F0A06E", 1), (1, "#FFE0AC", 1)]); r = np.random.default_rng(6); glow(c, -2, 1.4, 6, "#FFF6D8", .9)
    for x, w, h, i in ((-6.4, 2.2, 2.0, 1), (-4.4, 1.8, 1.6, 2), (4.0, 2.0, 1.7, 5), (6.2, 2.3, 2.2, 0)): facade(c, x, w, h, i, r, .9, 0, True)
    fade(c, 0, -1.7, 17, 5.4, [(0, "#CFC79A", 1), (.25, "#8FB59A", 1), (1, "#2F6A62", 1)]); [line(c, [(x := r.uniform(-8, 8), y := .9 - 4.8 * r.random() ** 1.3), (x + r.uniform(.2, 1.2), y)], .03, "#FFF3D0" if r.random() < .5 else "#2F6A62", r.uniform(.1, .4)) for _ in range(240)]
def lagoon(m, c, coins=0.):
    lay(m, c, still(m, "lagoon", _lagoon)); t = m.time; R = lambda u: (3.6 * np.cos(u) + .3, -1.15 + 1.35 * np.sin(u)); u0 = 1.15 * t
    c.set_dash([.22, .16]); line(c, [R(q) for q in np.linspace(0, 6.3, 80)], .05, "#FFFBEA", .55); c.set_dash([])
    for j in range(26): q = u0 - .09 * j; X, Y = R(q); c.save(); c.translate(X, Y - .1); c.scale(1, .35); c.new_path(); ink(c, "#FFFFFF", .5 * (1 - j / 26)); c.set_line_width(.05); c.arc(0, 0, .2 + .05 * j, 0, 7); c.stroke(); c.restore()
    for i in range(8): q = PI * i / 4; X, Y = R(q); d = (u0 - q) % (2 * PI); up = clip(d / 1.1); coin(c, X, Y + .35 + 1.6 * up, .24, 1 - up if d < 1.1 else clip((d - 4) / 1)); 
    X, Y = R(u0); s = 1 if -np.sin(u0) > 0 else -1; c.save(); c.translate(X, Y + .05 * np.sin(5 * t)); c.scale(s * 1.35, 1.35); poly(c, [(-.85, .12), (.95, .22), (.62, -.32), (-.65, -.32)], "#C9543F"); poly(c, [(-.85, .12), (.95, .22), (.9, .10), (-.82, .0)], "#F8EDD6"); line(c, [(.0, .1), (.0, 1.35)], .07, "#6E4029"); fillbez(c, [(.05, 1.3), (.75, 1.0), (.75, .5), (.05, .3)], "#FBF3E2"); poly(c, [(-.05, 1.2), (-.6, .32), (-.05, .32)], "#EFC978"); c.restore()
def coin(c, x, y, r, a=1., flip=1.):
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(max(.12, abs(flip)), 1); disc(c, .04, -.05, r * 1.03, "#2A1410", .3 * a); disc(c, 0, 0, r, "#B9803A", a); disc(c, 0, 0, .86 * r, "#E8BD6A", a); disc(c, 0, 0, .60 * r, "#D9A448", a); disc(c, -.3 * r, .35 * r, .2 * r, "#FFF3CC", .7 * a); c.restore()


# ---------------------------------------------------------------- the drawer, and the shadow on the wall
def _drawerwall(c):
    fade(c, 0, 0, 17, 10, [(0, "#3E2436", 1), (.6, "#8C5648", 1), (1, "#4A2A28", 1)]); r = np.random.default_rng(15); [rect(c, r.uniform(-8, 8), r.uniform(-1.5, 4.5), r.uniform(.4, 1.8), r.uniform(.05, .2), "#C98A68" if r.random() < .5 else "#3A2028", r.uniform(.05, .14)) for _ in range(130)]
SPOTS = [(-5.6 + 1.6 * i + (.4 if j % 2 else 0), -1.30 - .92 * j) for j in range(3) for i in range(8)][:23]
def shadow(c, x, y, k, kind, t, a=1.):
    """A shadow on the wall: "coat" is tall, in a long coat and a hat; "helper" has an apron, a bow and an open hand."""
    if a < .01: return
    c.push_group(); q = "#1C0F1C"
    with at(c, x + .05 * np.sin(.8 * t), y, k, .012 * np.sin(.6 * t)):
        if kind == "coat":
            fillbez(c, [(-.25, 2.35), (-.9, 2.2), (-1.15, 1.6), (-1.2, .6), (-1.3, -.8), (-1.6, -2), (-1.75, -3.2), (-.5, -3.3), (.5, -3.3), (1.75, -3.2), (1.6, -2), (1.3, -.8), (1.2, .6), (1.15, 1.6), (.9, 2.2), (.25, 2.35), (.1, 2.3), (-.1, 2.3), (-.25, 2.35)], q); poly(c, [(-.7, 2.1), (-.62, 3.0), (-.15, 2.5)], q); poly(c, [(.7, 2.1), (.62, 3.0), (.15, 2.5)], q); c.save(); c.translate(0, 3.05); c.scale(1, 1.15); disc(c, 0, 0, .52, q); c.restore(); c.save(); c.translate(0, 3.38); c.scale(1, .16); disc(c, 0, 0, 1.15, q); c.restore(); box(c, 0, 3.78, 1.15, .85, .12, q)
        else:
            fillbez(c, [(-.25, 1.55), (-.8, 1.45), (-.95, 1.1), (-.95, .5), (-.95, -.5), (-.95, -2), (-.95, -3.2), (-.3, -3.2), (.3, -3.2), (.95, -3.2), (.95, -2), (.95, -.5), (.95, .5), (.95, 1.1), (.8, 1.45), (.25, 1.55), (.1, 1.5), (-.1, 1.5), (-.25, 1.55)], q); [disc(c, .50 * np.cos(u), 2.32 + .48 * np.sin(u), .25, q) for u in np.linspace(0, 6.3, 12)]; disc(c, 0, 2.25, .5, q); line(c, [(.8, 1.1), (1.45, 1.5), (1.65 + .10 * np.sin(4 * t), 2.35)], .36, q); [line(c, [(1.62 + .1 * np.sin(4 * t), 2.35), (1.42 + .16 * j + .1 * np.sin(4 * t), 2.75)], .10, q) for j in range(4)]
    c.pop_group_to_source(); c.paint_with_alpha(clip(.80 * a))
def drawer(m, c, out=1., coat_=0., helper=0., one=0., note=0., swing=1., zoom=1., NOTE=None):
    """A drawer of locks at dusk. one: only a single lock stays lit."""
    t = m.time; c.save(); c.scale(zoom, zoom); lay(m, c, still(m, "drawerwall", _drawerwall)); s = swing * .9 * np.sin(1.2 * t); glow(c, .6 + s, 1.6, 6.8, "#FFD79A", .66); shadow(c, 0, .36, .75, "coat", t, coat_); shadow(c, 0, .36, .75, "helper", t, helper)
    with at(c, 4.6, 4.4, 1.3, .16 * s): line(c, [(0, 0), (0, -.72)], .05, "#1C0F1C"); poly(c, [(-.55, -1.05), (.55, -1.05), (.2, -.68), (-.2, -.68)], "#7FA07A"); disc(c, 0, -1.08, .20, "#FFF6D8"); glow(c, 0, -1.1, 1.6, "#FFF0C0", .9)
    c.save(); c.translate(0, -3.4 * (1 - out)); box(c, 0, -2.45, 13.9, 3.4, .15, "#6E4029"); box(c, 0, -2.25, 13.3, 2.75, .1, "#2E1A18"); fade(c, 0, -2.25, 13.3, 2.75, [(0, "#1A0E10", .6), (1, "#5A3424", .5)])
    for i, (x, y) in enumerate(SPOTS): b = 1. if i == 11 else 1 - one; lock(c, x, y, .50, 1., -1, .5 * (U[i, 0] - .5) + .02 * np.sin(t + i)); b < .99 and disc(c, x, y + .1, .62, "#1C1014", .82 * (1 - b))
    box(c, 0, -3.92, 13.9, .75, .12, "#8C5638"); rect(c, 0, -3.60, 13.8, .05, "#D9A06C"); box(c, 0, -3.88, 1.7, .22, .1, "#E2B45E"); c.restore()
    if note > .01 and NOTE:
        with at(c, 0, -2.0 + 3 * (1 - note), 1.0, -.04): rect(c, .1, -.12, NOTE.w + 1.0, 1.35, "#1A0C10", .45); rect(c, 0, 0, NOTE.w + 1.0, 1.35, "#FFF3D0"); NOTE.draw(c, 0, 0)
    c.restore()


# ---------------------------------------------------------------- the drum with two pens
def drum(m, c, x=0., y=0., k=1.):
    """The paper drum on its brass frame. Its paper spans x -4.9..4.9 and y -2.4..2.6 round (x, y)."""
    with at(c, x, y, k):
        box(c, 0, .1, 11.0, 5.9, .35, "#3A1E18", .55); [box(c, s * 5.25, .1, .62, 5.9, .2, "#A8702E") or box(c, s * 5.25 - .1, .1, .12, 5.6, .06, "#F6D58A") or disc(c, s * 5.25, 3.05, .30, "#E2B45E") for s in (-1, 1)]
        g = cairo.LinearGradient(-4.9, 0, 4.9, 0); [g.add_color_stop_rgba(q, *rgb(k_), 1) for q, k_ in ((0, "#D9C49C"), (.12, "#FBF1DA"), (.8, "#FFF9EA"), (1, "#D6BE94"))]; c.set_source(g); c.rectangle(-4.95, -2.5, 9.9, 5.2); c.fill()
        for i in range(1, 12): line(c, [(-4.9 + .82 * i, -2.45), (-4.9 + .82 * i, 2.65)], .015, "#C9A878", .5)
        for i in range(1, 7): line(c, [(-4.9, -2.5 + .74 * i), (4.9, -2.5 + .74 * i)], .015, "#C9A878", .5)
def nib(c, x, y, color, k=1., side=1):
    line(c, [(x + .12 * k, y + .12 * k), (x + 1.0 * k, y + .95 * k)], .15 * k, color); poly(c, [(x, y), (x + .22 * k, y + .08 * k), (x + .08 * k, y + .22 * k)], "#2B1A20"); disc(c, x, y, .06 * k, color)
_r = np.random.default_rng(4); _s = np.linspace(0, 1, 90); CLIMB = np.maximum.accumulate(.02 + .96 / (1 + np.exp(-7.5 * (_s - .50))) + .014 * np.sin(23 * _s) * _s * (1 - _s) * 4); CLIMB = (CLIMB - CLIMB[0]) / (CLIMB[-1] - CLIMB[0]); FLAT = .012 * np.sin(31 * _s) + .010 * np.sin(13 * _s + 1)          # our own drawing


# ---------------------------------------------------------------- numbers, notes and small machines
FIG = [Word(str(i), 90, CREAM) for i in range(10)]; COMMA = Word(",", 90, CREAM)
def number(c, n, x, y, k=1., a=1., color=None):
    """A whole number that may change from frame to frame."""
    q = f"{int(n):,}"; W = .60 * k; ws = [.30 * k if ch == "," else W for ch in q]; X = x - sum(ws) / 2
    for ch, w in zip(q, ws): (COMMA.draw(c, X + w / 2, y, k, a, color) if ch == "," else FIG[int(ch)].draw(c, X + w / 2, y, k, a, color)); X += w
def tick(c, x, y, k, f, color="#4F8A5E", w=.16):
    if f < .01: return
    p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = f * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else [])
    with at(c, x, y, k): line(c, q, w, color)
def note_(c, w, x, y, k=1., a=1., turn=0., tone="#FFF3D0"):
    """Words on a paper label with a string hole."""
    if a < .01: return
    with at(c, x, y, k, turn): W = w.w + .9; H = w.cap + .62; rect(c, .07, -.09, W, H, "#1A0C10", .4 * a); box(c, 0, 0, W, H, .08, tone, a); w.draw(c, 0, 0, a=a)
def alarm(c, x, y, k, t, loose=0., a=1.):
    """A burglar alarm: a bell on a board, with two wires. loose: one of them comes off."""
    with at(c, x, y, k):
        box(c, .05, -.07, 2.0, 2.5, .15, "#2A1410", .4 * a); box(c, 0, 0, 2.0, 2.5, .15, "#8C5638", a); box(c, 0, 0, 1.8, 2.3, .1, "#A86C46", a); disc(c, 0, .42, .62, "#8A5A24", a); disc(c, 0, .44, .57, "#E8BD6A", a); disc(c, -.18, .62, .16, "#FFF3CC", .7 * a); disc(c, 0, .42, .10, "#7A4E1E", a); [box(c, s * .5, -.85, .34, .26, .05, "#E2B45E", a) for s in (-1, 1)]
        ink(c, "#4F7A5E", a); c.set_line_width(.09); c.move_to(-.5, -.75); c.curve_to(-.6, -.4, -.4, -.3, -.3, -.05); c.stroke(); ink(c, mix("#4F7A5E", RED, loose), a); c.move_to(.30, -.05); c.curve_to(.4, -.3, .6 + .3 * loose, -.35, lerp(.5, 1.05, loose), lerp(-.75, -.52 + .06 * np.sin(3 * t), loose)); c.stroke()
def machine(c, x, y, k, t, out=1., crack=0.):
    """The other language model that wrote the programs: a printing press, which nobody operates."""
    with at(c, x, y, k):
        for i in range(3): f = (out * 3 - i); q = clip(f); q > .01 and page(c, -.35 + .35 * i, 1.35 + 1.15 * q + .05 * np.sin(t + i), .62, .10 * (1 - i), 20 + i, crack * q, 1)
        box(c, .08, -.45, 4.6, 2.7, .3, "#2A1410", .4); box(c, 0, -.35, 4.6, 2.7, .3, "#5E3A44"); box(c, 0, -.35, 4.3, 2.4, .22, "#7A4A52"); box(c, 0, .88, 3.4, .28, .1, "#2E1A20"); box(c, 0, -.35, 3.2, 1.35, .15, "#2E1A28")
        for r_ in range(3):
            for j in range(9): FIG[int(U[r_ * 9 + j, 0] * 10 + t * (2 + 3 * U[j + r_, 1])) % 10].draw(c, -1.36 + .34 * j, .08 - .42 * r_, .30, .45 + .5 * abs(np.sin(2 * t + 9 * U[r_ * 9 + j, 2])), "#FFD9A0")
        [disc(c, s * 1.9, -.35, .16, "#E2B45E") for s in (-1, 1)]; [box(c, s * 1.6, -1.85, .5, .4, .1, "#3A2430") for s in (-1, 1)]
def musicbox(c, x, y, k, t, a=1.):
    with at(c, x, y, k): box(c, .06, -.08, 2.4, 1.3, .1, "#2A1410", .4 * a); box(c, 0, 0, 2.4, 1.3, .1, "#8C3F3A", a); box(c, 0, 0, 2.1, 1.0, .08, "#A8544A", a); poly(c, [(-1.2, .62), (1.2, .62), (1.45, 1.55), (-.95, 1.55)], "#7A3430", a); poly(c, [(-1.0, .72), (1.05, .72), (1.25, 1.42), (-.80, 1.42)], "#F0C9A0", a); disc(c, 0, 0, .28, "#E2B45E", a); u = 2.4 * t; line(c, [(1.2, 0), (1.45, 0), (1.45 + .12 * np.cos(u), .42 * np.sin(u))], .09, "#E2B45E", a); disc(c, 1.45 + .12 * np.cos(u), .42 * np.sin(u), .12, "#F6D58A", a)
def lens(self, *ms, t=.25): self.play(*[FadeIn(m) for m in ms], run_time=t)
S.show = lens
