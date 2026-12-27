"""Pieces shared by the scenes of 11.6. The clock, `Painted` and `Word` come from 9.6's kit.

    sea, door, wood, table     the painted places: the house at dusk, its front door at night, the wall in the hall, the hall table
    Letter     a guest's question and the assistant's answer on paper, line by line
    wall       fifty letters on strings, from data/answers.json, with their slips
    stacks     slips from above, or from the side, where they're bars. Heights are numbers of slips
    sheet_, book, slip, gauge, coin        the instructions, the house book, a note, a brass gauge, a tossed coin
Coral R makes up a rule, plum M misses the problem, ochre F gives away a full room, sage B buries the answer, brown G leaves a gap. Red is only for a wrong line. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); ROWS = json.loads((DATA / "answers.json").read_text())["answers"]; TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT = "#CFC3BC", "#171019", "#FFC977", "#F4E8CF", "#1B1426"
COL = dict(R="#F0826C", M="#B77BC4", F="#E2AC4B", B="#9CBF8E", G="#B39F8C"); KINDS = "RMFBG"
V1, V2, V3 = ([r[k] for r in ROWS] for k in ("v1", "v2", "v3")); count = lambda v: [v.count(k) for k in KINDS]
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
def tag(s="our own example"): return _under(words(s, 26, SOFT).move_to([-6.72, -3.66, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 26, SOFT).move_to([6.72, -3.66, 0], aligned_edge=RIGHT))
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


# ---------------------------------------------------------------- the places
def _sea(c):
    fade(c, 0, 2.2, 17, 5.2, [(0, "#2B1E48", 1), (.45, "#5E3F7C", 1), (.78, "#B06E86", 1), (1, "#F0A986", 1)]); r = np.random.default_rng(4)
    for _ in range(60): disc(c, r.uniform(-8, 8), r.uniform(2.2, 4.5), r.uniform(.008, .025), "#FFF3DC", r.uniform(.25, .8))
    for i in range(16):
        x, y, w = r.uniform(-8, 6), r.uniform(.3, 2.9), r.uniform(1.6, 4.5)
        for j in range(5): c.save(); c.translate(x + r.uniform(-w, w) * .3, y + r.uniform(-.06, .06)); c.scale(w * r.uniform(.5, 1), r.uniform(.05, .12)); disc(c, 0, 0, 1, "#E79A93" if y < 1.6 else "#7E5A95", .16); c.restore()
    glow(c, -4.2, -.25, 4.6, "#FFC79A", .75); fade(c, 0, -2.4, 17, 4.6, [(0, "#8C8078", 1), (.10, "#5E8176", 1), (.45, "#33594F", 1), (1, "#1B3632", 1)])
    for _ in range(260): y = -.2 - 4 * r.random() ** 1.6; w = .12 + .30 * (-y); x = r.uniform(-8, 8); line(c, [(x, y), (x + w, y + r.uniform(-.01, .01))], .010 + .014 * -y, "#F2B695" if abs(x + 4.2) < 1.9 + -y * .5 else "#7FA898", r.uniform(.08, .40))
    # the headland
    ink(c, "#24352D"); c.move_to(8.6, -5); c.line_to(8.6, -.9); c.curve_to(5.5, -1.05, 2.5, -1.45, -.4, -1.75); c.curve_to(-3.4, -2.15, -4.6, -2.95, -8.6, -3.35); c.line_to(-8.6, -5); c.close_path(); c.fill()
    for _ in range(900):
        x = r.uniform(-8, 8.2); top = np.interp(x, [-8.6, -4.6, -.4, 4, 8.6], [-3.35, -2.8, -1.78, -1.25, -.9]); y = top - r.random() ** 1.4 * 3; h = r.uniform(.08, .26); line(c, [(x, y), (x + r.uniform(-.07, .10), y + h)], .018, ["#3E5A45", "#55704F", "#2E463A", "#6F7A55"][r.integers(4)], .8)
def house(c, x=0., y=0., k=1., lit=1., t=0.):
    """The guest house at dusk, its doorstep at (x, y)."""
    with at(c, x, y, k):
        glow(c, .3, 1.2, 5.6, LAMP, .30 * lit); poly(c, [(-3.1, 0), (3.1, 0), (3.1, 2.75), (-3.1, 2.75)], "#CDAE98"); poly(c, [(1.6, 0), (3.1, 0), (3.1, 2.75), (1.6, 2.75)], "#B08F86", .6); poly(c, [(-3.5, 2.65), (-2.3, 4.35), (2.4, 4.35), (3.5, 2.65)], "#7C3D45")
        for i in range(6): line(c, [(-3.35 + .2 * i, 2.85 + .28 * i), (3.35 - .19 * i, 2.85 + .28 * i)], .025, "#612E3A", .8)
        poly(c, [(1.5, 4.1), (2.05, 4.1), (2.05, 5.0), (1.5, 5.0)], "#8E5A54"); rect(c, 1.78, 5.02, .72, .12, "#5B3338")
        for i in range(4): u = (t * .16 + i / 4) % 1; disc(c, 1.8 + .5 * u + .08 * np.sin(5 * u + i), 5.1 + 1.0 * u, .10 + .18 * u, "#D9C7D6", .20 * (1 - u))
        for i, (X, Y) in enumerate([(-2.15, 1.95), (-.72, 1.95), (.72, 1.95), (2.15, 1.95), (-2.15, .72), (2.15, .72)]):
            o = lit * (1 if i != 3 else .15); glow(c, X, Y, 1.1, LAMP, .40 * o); box(c, X, Y, .86, .92, .06, mix("#3A2C40", "#FFD78E", o), 1, "#F3E3CF", .07); line(c, [(X, Y - .43), (X, Y + .43)], .04, "#F3E3CF"); line(c, [(X - .4, Y), (X + .4, Y)], .04, "#F3E3CF"); rect(c, X, Y - .53, 1.0, .08, "#8C6A62")
        for X in (-2.15, 2.15): rect(c, X, .10, .95, .16, "#7A4A3B"); [disc(c, X - .36 + .12 * j, .24 + .05 * (j % 2), .085, ("#F0826C", "#F4D9A0", "#B77BC4")[j % 3]) for j in range(7)]
        box(c, 0, .82, 1.06, 1.68, .08, "#F3E3CF"); box(c, 0, .80, .86, 1.60, .05, "#4F7F69"); box(c, 0, 1.18, .56, .52, .05, mix("#33504A", "#FFD78E", lit)); disc(c, .30, .72, .05, "#F2D28B"); rect(c, 0, -.04, 1.4, .10, "#8D7F79"); disc(c, 0, 1.93, .10, mix("#574854", "#FFF0C4", lit)); glow(c, 0, 1.90, 1.5, LAMP, .65 * lit)
def sea(m, c, lit=1., zoom=1., x=2.55, y=-1.55, k=.98):
    t = m.time
    with at(c, 0, 0, zoom):
        lay(m, c, still(m, "sea", _sea))
        for i in range(34):
            q = U[i]; Y = -.35 - 2.3 * q[1] ** 1.5; X = -7.4 + ((q[0] * 15 + .10 * t * (1 + -Y)) % 15); o = .5 + .5 * np.sin(1.3 * t + 9 * q[2]); w = .2 - .26 * Y
            if Y > np.interp(X, [-8.6, -4.6, -.4, 4, 8.6], [-3.35, -2.8, -1.78, -1.25, -.9]) + .1: line(c, [(X, Y), (X + w, Y)], .016 - .012 * Y, "#FFD9B8", .45 * o)
        house(c, x, y, k, lit, t)
        for i in range(3): X = -3.4 + 1.1 * i + .25 * t; Y = 2.0 + .35 * np.sin(i * 2) + .08 * np.sin(t + i); f = .10 * np.sin(4 * t + 2 * i); line(c, [(X - .24, Y + f), (X, Y), (X + .24, Y + f)], .035, "#2C2140", .8)


def _wood(c, dark=0.):
    r = np.random.default_rng(8); hs = [1.06] * 10
    for i in range(10):
        y = 4.75 - i * 1.06; base = mix("#7B4F35", "#6A4230", r.random()); rect(c, 0, y - .53, 17, 1.06, base)
        for _ in range(26):
            yy = y - r.uniform(.05, 1.0); x0 = r.uniform(-8.5, 7); w = r.uniform(1.5, 7); b = r.uniform(-.05, .05); ink(c, mix(base, "#3E2418" if r.random() < .6 else "#B07A50", .55), r.uniform(.15, .45)); c.set_line_width(r.uniform(.008, .03)); c.move_to(x0, yy); c.curve_to(x0 + w * .3, yy + b, x0 + w * .6, yy - b, x0 + w, yy); c.stroke()
        if i % 3 == 1: kx = r.uniform(-7, 7); [(c.save(), c.translate(kx, y - .5), c.scale(1.7, 1), c.arc(0, 0, .05 + .05 * j, 0, 7), ink(c, "#3E2418", .4), c.restore(), c.set_line_width(.015), c.stroke()) for j in range(4)]
        line(c, [(-8.5, y), (8.5, y)], .05, "#2E1A14", .85); line(c, [(-8.5, y - .035), (8.5, y - .035)], .015, "#C08A5C", .35)
    g = cairo.RadialGradient(0, 1.2, 1, 0, .6, 9.2); g.add_color_stop_rgba(0, 1., .82, .52, .34); g.add_color_stop_rgba(.35, .9, .55, .3, .06); g.add_color_stop_rgba(.7, .10, .04, .10, .42); g.add_color_stop_rgba(1, .06, .02, .09, .80); c.set_source(g); c.paint()
def wood(m, c, dim=0.):
    lay(m, c, still(m, "wood", _wood)); f = .02 * np.sin(2.3 * m.time) + .012 * np.sin(5.9 * m.time); glow(c, 0, 2.6, 7.5, LAMP, .10 + f); dim > .01 and rect(c, 0, 0, 16, 9.4, "#150C16", dim)


def _door(c):
    fade(c, 0, 0, 17, 10, [(0, "#2A1F3C", 1), (1, "#3B2A3F", 1)]); r = np.random.default_rng(6)
    for i in range(16):
        for j in range(15): x, y = -8.6 + 1.24 * j + .62 * (i % 2), 4.9 - .64 * i; box(c, x, y, 1.18, .58, .06, mix(mix("#5A4553", "#4A3A4C", r.random()), "#7A5F66", .3 * r.random()))
    x = 2.75; box(c, x, .05, 4.0, 7.3, .12, "#CDB9A8"); box(c, x, -.05, 3.3, 6.9, .08, "#3F6B5A")
    for X in (-.78, .78): box(c, x + X, -1.95, 1.15, 2.0, .06, "#37604F", 1, "#2A4B40", .06); box(c, x + X, .0, 1.15, 1.35, .06, "#37604F", 1, "#2A4B40", .06)
    rect(c, 0, -3.75, 17, .9, "#4B4048"); rect(c, x, -3.45, 5.0, .45, "#7B6B6C"); rect(c, x, -3.24, 5.0, .06, "#A8938C")
def back(c, x, y, k, coat, hair, t, phone=0., pack="#7A5A3C", side=1, lit=0.):
    """A traveller from behind."""
    with at(c, x, y + .02 * np.sin(1.5 * t + x), k, .012 * np.sin(1.1 * t + 2 * x)):
        warm = lambda q: mix(q, "#FFD9A0", .28 * lit)
        ink(c, warm(coat)); c.move_to(-1.05, -3.4); c.curve_to(-1.15, -1.2, -1.05, -.1, -.35, .12); c.line_to(.35, .12); c.curve_to(1.05, -.1, 1.15, -1.2, 1.05, -3.4); c.close_path(); c.fill()
        box(c, 0, -1.25, 1.35, 1.75, .3, warm(pack)); box(c, 0, -1.65, 1.0, .72, .15, mix(pack, "#000000", .22)); line(c, [(-.55, -.45), (-.45, .02)], .13, mix(pack, "#000000", .3)); line(c, [(.55, -.45), (.45, .02)], .13, mix(pack, "#000000", .3))
        box(c, 0, .22, .40, .4, .1, warm("#C99A7E")); ink(c, warm(hair)); c.save(); c.translate(0, .72); c.scale(1, 1.12); c.arc(0, 0, .50, 0, 7); c.fill(); c.restore(); box(c, 0, .18, .95, .26, .12, mix(coat, "#FFFFFF", .12))
        if phone > .01: line(c, [(side * .95, -.9), (side * 1.45, -.35)], .30, mix(coat, "#000000", .12)); box(c, side * 1.5, .02, .40, .66, .07, "#F7E8C9", phone); glow(c, side * 1.5, .02, 1.5, "#FFE9BE", .6 * phone)
def door(m, c, lamp=0., phone=0., rain=1., two=1., box_=0., zoom=1., opened=0., x2=0.):
    """The front door at night. lamp: over the door. box_: the little key box is lit. opened: light falls out."""
    t = m.time
    with at(c, 0, 0, zoom):
        lay(m, c, still(m, "door", _door)); x = 2.75
        if opened > .01: w = 3.3 * opened; fade(c, x - 1.65 + w / 2, -.05, w, 6.9, [(0, "#FFE2A6", 1), (1, "#E9A45E", 1)]); glow(c, x - .4, -.4, 6.5, LAMP, .8 * opened)
        disc(c, x + 1.28, -.75, .12, mix("#8C7A55", "#FFE3A0", lamp)); line(c, [(x, 4.6), (x, 3.75)], .08, "#221A26"); poly(c, [(x - .42, 3.45), (x + .42, 3.45), (x + .2, 3.85), (x - .2, 3.85)], "#221A26"); disc(c, x, 3.40, .20, mix("#4C4350", "#FFF6D8", lamp))
        box(c, x + 2.75, -.15, .92, 1.15, .1, mix("#5B4B45", GOLD, .85 * box_), 1, mix("#2E2529", "#FFF6CF", box_), .06); [disc(c, x + 2.53 + .22 * (j % 3), .10 - .22 * (j // 3), .06, mix("#2E2529", "#6B5517", box_)) for j in range(9)]; glow(c, x + 2.75, -.15, 2.0, GOLD, .75 * box_)
        rect(c, 0, 0, 17, 10, "#0E0818", .46 * (1 - lamp)); glow(c, x, 3.2, 7.5, LAMP, .85 * lamp); glow(c, x, 3.38, 1.1, "#FFF3D0", lamp)
        if two > .01:
            c.push_group(); back(c, -2.9 + x2, -.55, 1.35, "#A6574F", "#3A2622", t, 0., "#7A5A3C", lit=lamp); back(c, -.55 + x2, -.95, 1.25, "#5E7A66", "#6B4A33", t + 2, phone, "#8A6A8E", 1, lit=lamp); c.pop_group_to_source(); c.paint_with_alpha(clip(two))
        if rain > .01:
            ink(c, "#D9D2EA", .34 * rain); c.set_line_width(.022)
            for i in range(170): q = U[i % 400]; X = -8 + 16.5 * q[0]; Y = 4.6 - ((q[1] * 9.4 + t * (9 + 5 * q[2])) % 9.4); c.move_to(X, Y); c.line_to(X - .07, Y - .42)
            c.stroke()


# ---------------------------------------------------------------- paper
def icon(c, kind, x, y, s, a=1., color="#3A2430"):
    """A small drawing for each failure, about s high."""
    with at(c, x, y, s):
        if kind == "R": box(c, -.04, 0, .66, .88, .05, None, a, color, .09); [line(c, [(-.20, y_), (.06, y_)], .06, color, a) for y_ in (-.05, -.22)]; poly(c, [(.24 + (.36 if j % 2 == 0 else .10) * np.cos(PI / 2 + j * PI / 4), .26 + (.36 if j % 2 == 0 else .10) * np.sin(PI / 2 + j * PI / 4)) for j in range(8)], color, a)
        elif kind == "M": box(c, 0, 0, .56, .92, .05, None, a, color, .10); disc(c, .14, -.02, .07, color, a)
        elif kind == "F": line(c, [(-.5, .34), (-.5, -.36)], .10, color, a); line(c, [(-.5, -.12), (.5, -.12), (.5, -.36)], .10, color, a); box(c, .08, .06, .72, .24, .1, color, a); disc(c, -.33, .10, .12, color, a)
        elif kind == "B": ink(c, color, a); c.move_to(-.52, -.38); c.curve_to(-.45, .55, .45, .55, .52, -.38); c.close_path(); c.fill(); [line(c, [(-.3 + .2 * j, -.25), (-.22 + .15 * j, .20)], .04, COL["B"], a) for j in range(4)]
        else: [line(c, [(q * .22, .42), (q * .42, .42), (q * .42, -.42), (q * .22, -.42)], .11, color, a) for q in (-1, 1)]
def peg(c, x, y, k=1., a=1.): box(c, x, y, .11 * k, .30 * k, .03 * k, "#E3B57C", a, "#7A4E2C", .018 * k); rect(c, x, y + .03 * k, .11 * k, .03 * k, "#7A4E2C", a)
def slip(c, kind, x, y, w=3.6, h=1.6, ws=(), k=1., a=1., turn=-.03, pop=1.):
    """A note on coloured paper. ws: its lines."""
    if a < .01: return
    with at(c, x, y, k * pop, turn):
        rect(c, .07, -.09, w, h, "#1A0C10", .40 * a); rect(c, 0, 0, w, h, COL[kind], a); fade(c, 0, h * .40, w, h * .2, [(0, "#FFFFFF", .22 * a), (1, "#FFFFFF", 0)]); poly(c, [(w / 2 - .34, -h / 2), (w / 2, -h / 2 + .34), (w / 2 - .34, -h / 2 + .34)], mix(COL[kind], "#000000", .22), a)
        z = min([1] + [(w - .5) / q.w for q in ws] + [(h - .3) / (len(ws) * q.size * .0150) for q in ws])
        for i, q in enumerate(ws): q.draw(c, 0, ((len(ws) - 1) / 2 - i) * q.size * .0150 * z, z, a)
hand_ = lambda s, size=44: Word(s, size, "#2B1A24", "SEMIBOLD", slant=ITALIC)


class Letter:
    """A guest's question, a line, and the answer. show counts the lines that can be read; the one being written fades in."""
    def __init__(self, q, a, size=46, w=11.2, gap=.72, h=None, grey=(), foot=None):
        self.q, self.ans = [Word(x, size, "#6B3E63") for x in q], [Word(x, size, PENCIL, "SEMIBOLD") for x in a]; self.gap, self.w = gap, w; self.h = h or gap * (len(q) + len(a)) + 1.35; self.grey = grey
        self.k = min(1., (w - 1.0) / max(x.w for x in self.q + self.ans))
    def spots(self):
        y = self.h / 2 - .72; out = []
        for x in self.q: out.append((x, y)); y -= self.gap
        self.rule = y + .18; y -= .32
        for x in self.ans: out.append((x, y)); y -= self.gap
        return out
    def draw(self, c, x, y, k=1., a=1., turn=0., show=99., hot={}, bad=0., tone=CREAM, dim=0.):
        """hot: {line: share} marks a line in yellow, or red with bad."""
        if a < .01: return
        with at(c, x, y, k, turn):
            rect(c, .12, -.14, self.w, self.h, "#1A0C10", .45 * a); rect(c, 0, 0, self.w, self.h, tone, a); fade(c, 0, 0, self.w, self.h, [(0, "#FFFFFF", .16 * a), (1, "#B98F5C", .14 * a)]); sp = self.spots(); rect(c, 0, self.rule, self.w - 1.0, .03, "#B8A68A", a)
            for i, (q, Y) in enumerate(sp):
                f = clip(show - i); g = hot.get(i, 0.)
                if g > .01: box(c, -self.w / 2 + .5 + q.w * self.k * g / 2, Y, q.w * self.k * g + .24, self.gap * .86, .08, mix("#F6CE6A", "#FF9C98", bad), a)
                q.draw(c, -self.w / 2 + .5, Y, self.k, f * a * (1 - dim * (1 - g)), left=True, color=mix(q.color, "#B3182C", bad * g) if bad else None)


def paper(c, x, y, w, h, title, ws, k=1., a=1., turn=0., show=99., hot={}, bad=0., gap=.80, tone=CREAM, size_room=.9):
    """A sheet with a heading and lines."""
    if a < .01: return
    with at(c, x, y, k, turn):
        rect(c, .12, -.14, w, h, "#1A0C10", .45 * a); rect(c, 0, 0, w, h, tone, a); fade(c, 0, 0, w, h, [(0, "#FFFFFF", .16 * a), (1, "#B98F5C", .14 * a)]); title.draw(c, -w / 2 + .5, h / 2 - .62, a=a, left=True, room=w - 1); rect(c, 0, h / 2 - 1.05, w - 1.0, .035, "#B8A68A", a)
        z = min(1, (w - size_room - .1) / max(q.w for q in ws))
        for i, q in enumerate(ws):
            Y = h / 2 - 1.62 - gap * i; f = clip(show - i); g = hot.get(i, 0.)
            if g > .01: box(c, -w / 2 + .5 + q.w * z * g / 2, Y, q.w * z * g + .22, gap * .84, .08, mix("#F6CE6A", "#FF9C98", bad), a)
            q.draw(c, -w / 2 + .5, Y, z, f * a, left=True)


# ---------------------------------------------------------------- the wall
PER = [9, 11, 10, 11, 9]; _p = []
for _i, _n in enumerate(PER):
    for _j in range(_n):
        q = U[len(_p) + 50]; X = (_j - (_n - 1) / 2) * (13.3 / _n) + .22 * (q[0] - .5) if _i < 4 else -3.85 + 1.28 * _j + .16 * (q[0] - .5); top = 3.62 - 1.52 * _i - .30 * (1 - (X / 7) ** 2) + .05 * np.sin(3 * X + _i); _p.append((X, top, .98 + .16 * q[1], 1.02 + .20 * q[2], .10 * (q[3] - .5), _i))
SPOT = np.array([(x, y - .10 - h / 2) for x, y, w, h, r, i in _p])          # the middle of every letter
def strings(c, a=1., grow=1.):
    for i in range(5): xs = np.linspace(-8.4, -8.4 + 16.8 * grow, 44); line(c, [(x, 3.62 - 1.52 * i - .30 * (1 - (x / 7) ** 2) + .05 * np.sin(3 * x + i)) for x in xs], .035, "#E8D3AE", .8 * a)
def mini(c, i, t, hung=1., kind=".", s=1., bright=1., fly=0.):
    """Letter i on its string. s: how far its slip is on. bright: the others step back."""
    x, y, w, h, r, _ = _p[i]; 
    if hung < .01: return
    sway = .035 * np.sin(1.2 * t + 5 * U[i, 4]) + .25 * (1 - hung) * np.sin(9 * hung); f = 1 - (1 - hung) ** 3; long = {8: .34, 30: .42}.get(i, 0.)
    with at(c, x, y + (1 - f) * 3, 1., r + sway):
        H = h + long; rect(c, .05, -.16 - H / 2, w, H, "#1A0C10", .45); rect(c, 0, -.10 - H / 2, w, H, mix("#6F5648", CREAM, bright)); q = U[i]
        rect(c, -w * .06, -.30, w * .66, .085, mix("#4A3540", "#7B4E72", bright)); n = int((H - .5) / .135)
        for j in range(n): W = w * (.80 if j < n - 1 else .3 + .4 * q[1]) * (.86 + .14 * U[i + j, 2]); rect(c, -w * .40 + W / 2, -.48 - .135 * j, W, .045, "#8F8371", .55 + .4 * bright)
        peg(c, 0, -.03)
        if kind != "." and s > .01: z = 1 + .8 * (1 - s); 
        if kind != "." and s > .01:
            with at(c, .12 * w, -.12 - h * .66, z, -.16 + .3 * q[5]): rect(c, .03, -.04, .62, .52, "#1A0C10", .4 * s); rect(c, 0, 0, .62, .52, mix("#3E2A2A", COL[kind], .25 + .75 * bright), s); icon(c, kind, 0, 0, .36, s)
def wall(m, c, hung=50., labels=V1, slips=50., only=None, focus=0., a=1., drawn=1.):
    """hung, slips: how many letters and slips are up. only: the letters that stay bright once focus is 1."""
    strings(c, a, drawn)
    for i in [k for k in range(50) if k not in (8, 30)] + [8, 30]:
        b = 1. if only is None or i in only else 1 - .72 * focus; mini(c, i, m.time, clip(hung - i), labels[i], clip(slips - i), b)


# ---------------------------------------------------------------- the table and its stacks
SX = [-5.36, -2.68, 0., 2.68, 5.36]; TOP = -1.45
def _table(c):
    _wood(c); r = np.random.default_rng(3); fade(c, 0, TOP - 1.60, 17, 3.2, [(0, "#8C5A38", 1), (.12, "#6E4229", 1), (1, "#3C2019", 1)]); rect(c, 0, TOP - .02, 17, .07, "#E0A972")
    for _ in range(60): x, y, w = r.uniform(-8.5, 7), r.uniform(-4.5, TOP - .13), r.uniform(1, 6); line(c, [(x, y), (x + w, y + r.uniform(-.02, .02))], r.uniform(.008, .025), "#2E1712" if r.random() < .6 else "#B4794C", r.uniform(.15, .4))
def table(m, c, dim=0.): lay(m, c, still(m, "table", _table)); f = .02 * np.sin(2.3 * m.time); glow(c, 0, 2.2, 7.5, LAMP, .16 + f); dim > .01 and rect(c, 0, 0, 16, 9.4, "#150C16", dim)
def tabletop(m, c, up=1.):
    """Only the table, pushed in from below: the wall stays visible behind it."""
    c.save(); c.translate(0, -3.0 * (1 - up)); c.rectangle(-8, -5, 16, TOP + 5.02); c.clip(); lay(m, c, still(m, "table", _table)); c.restore()
NAMES = [("makes", "up a", "rule"), ("misses", "the", "problem"), ("gives", "away a", "full room"), ("buries", "the", "answer"), ("leaves", "a gap")]
def slab(c, kind, x, y, side, seed, a=1., turn=0., hi=.50):
    """One slip lying in a stack, its lower edge at y: from above a sheet, from the side the front of a bar."""
    w = lerp(1.62, 1.92, side); h = lerp(.075, hi, side); d = lerp(1.05, .0, side); q = U[seed % 400]; X = x + (q[0] - .5) * lerp(.22, .05, side)
    with at(c, X, y, 1, turn):
        if d > .02: poly(c, [(-w / 2, h), (w / 2, h), (w / 2 + .10 * (q[1] - .3), h + d), (-w / 2 + .10 * (q[2] - .3), h + d)], mix(COL[kind], "#FFFFFF", .10), a); icon(c, kind, 0, h + d / 2, .62 * (1 - side), a * (1 - side))
        g = cairo.LinearGradient(-w / 2, 0, w / 2, 0); [g.add_color_stop_rgba(t, *mix(COL[kind], k, o), a) for t, k, o in ((0, "#000000", .14), (.3, "#FFFFFF", .10), (1, "#000000", .24))]; c.set_source(g); c.rectangle(-w / 2, 0, w, h * .955); c.fill(); rect(c, 0, h * .955, w, .02, "#FFFFFF", .30 * a)
def stacks(c, n, side=1., t=0., glow_=None, a=1., hi=.50):
    """n: five heights in slips, not always whole: the top slip is then on its way. side and a may differ from stack to stack."""
    sides, al = (x if isinstance(x, (list, tuple)) else [x] * 5 for x in (side, a))
    for i, k in enumerate(KINDS):
        side = sides[i]; a = al[i]; step = lerp(.075, hi, side); c.save(); c.translate(SX[i], TOP); c.scale(1, .12); disc(c, .1, 0, 1.25, "#170A0C", .45 * a); c.restore()
        if glow_ and glow_[i] > .01: glow(c, SX[i], TOP + n[i] * step / 2, 1.6 + n[i] * step * .55, COL[k], .55 * glow_[i])
        for j in range(int(np.ceil(n[i] - 1e-6))):
            f = clip(n[i] - j); g = 1 - f; slab(c, k, SX[i] + (1.6 * g * (1 if (j + i) % 2 else -1)), TOP + step * j + 2.6 * g * g + .4 * g, side, 7 * i + j, a * clip(3 * f), .8 * g * (1 if j % 2 else -1), hi)
def flying(c, u, t, labels=V1, side=0.):
    """The slips on their way from the wall (u = 0) to their stacks (u = 1)."""
    seen = dict.fromkeys(KINDS, 0); ids = [i for i in range(50) if labels[i] != "."]
    for z, i in enumerate(ids):
        k = labels[i]; j = seen[k]; seen[k] += 1; f = clip(u * 2.1 - 1.1 * z / len(ids)); e = f * f * (3 - 2 * f); x0, y0 = SPOT[i]; x1, y1 = SX[KINDS.index(k)], TOP + .075 * j
        if f >= .999: slab(c, k, x1, y1, side, 7 * KINDS.index(k) + j); continue
        X = lerp(x0, x1, e) + 1.5 * np.sin(PI * f) * np.sin(z * 2.4 + 2 * f); Y = lerp(y0 - .1, y1 + .5, e) + 1.3 * np.sin(PI * f) * (U[z, 0]); s = lerp(.62, 1.62, e); r = (1 - e) * 3.2 * np.sin(z + 5 * f) * np.sin(PI * f)
        with at(c, X, Y, 1, r): w = s * (1 - .45 * abs(np.sin(6 * f * PI / 2 + z)) * np.sin(PI * f)); rect(c, .05, -.07, w, s * .72, "#1A0C10", .35); rect(c, 0, 0, w, s * .72, COL[k]); icon(c, k, 0, 0, s * .5)


# ---------------------------------------------------------------- brass and coins
def gauge(c, x, y, r, v, t=0., a=1., lab=None):
    """A brass gauge. v: 0 lowest, 1 highest."""
    if a < .01: return
    c.save(); c.translate(x, y); c.push_group(); disc(c, .06 * r, -.09 * r, 1.05 * r, "#1A0C10", .4); disc(c, 0, 0, r, "#8A5A24"); disc(c, 0, 0, .95 * r, "#E2B45E"); disc(c, 0, 0, .86 * r, "#A8752F"); disc(c, 0, 0, .81 * r, "#FBF1DA")
    for j in range(11): u = PI * (1.2 - 1.4 * j / 10); line(c, [(.72 * r * np.cos(u), .72 * r * np.sin(u)), ((.60 if j % 5 == 0 else .65) * r * np.cos(u), (.60 if j % 5 == 0 else .65) * r * np.sin(u))], .026 * r, "#5B4632")
    ink(c, "#9CBF8E"); c.set_line_width(.07 * r); c.new_path(); c.arc(0, 0, .765 * r, PI * -.2, PI * .08); c.stroke()
    u = PI * (1.2 - 1.4 * clip(v + .012 * np.sin(17 * t + x) + .008 * np.sin(31 * t), 0, 1.02)); line(c, [(-.14 * r * np.cos(u), -.14 * r * np.sin(u)), (.62 * r * np.cos(u), .62 * r * np.sin(u))], .055 * r, "#7A2F3A"); disc(c, 0, 0, .09 * r, "#5B3338"); glow(c, -.3 * r, .35 * r, .5 * r, "#FFFFFF", .35)
    if lab: lab.draw(c, 0, -.44 * r, room=1.15 * r)
    c.pop_group_to_source(); c.paint_with_alpha(clip(a)); c.restore()
def coin(c, x, y, r, kind, flip=1., a=1., up=True):
    """flip: 1 lies flat, 0 stands on its edge. up: got better; otherwise worse."""
    if a < .01: return
    k = COL[kind]; f = max(.06, abs(flip)); c.save(); c.translate(x, y); c.scale(1, f); disc(c, .05 * r, -.12 * r, 1.03 * r, "#1A0C10", .4 * a); disc(c, 0, 0, r, mix(k, "#000000", .38), a); disc(c, 0, .03 * r, .94 * r, k, a); disc(c, 0, .03 * r, .76 * r, mix(k, "#FFFFFF", .20), a)
    s = (1 if up else -1); line(c, [(0, -.34 * r * s), (0, .36 * r * s)], .13 * r, "#2B1A24", a); line(c, [(-.28 * r, .08 * r * s), (0, .38 * r * s), (.28 * r, .08 * r * s)], .13 * r, "#2B1A24", a); c.restore()
def sign(c, w, x, y, a=1., k=1., color=None, solid=.92):
    """Large words on a dark plate that fits them."""
    if a > .01: box(c, x, y, w.w * k + .8, w.cap * k + .85, .28, NIGHT, solid * a); w.draw(c, x, y, k, a, color)
_NW = [[Word(s, 42, CREAM) for s in p] for p in NAMES]; _NK = 2.5 / max(w.w for p in _NW for w in p)
def names(c, i, a=1.):
    for j, w in enumerate(_NW[i]): w.draw(c, SX[i], TOP - .40 - .52 * j, _NK, a)
def title(self, a, b=None, size=112):
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); return g
def next_card(a, b, size=88): return VGroup(big("Next", 0, 2.0, 44, LAMP), big(a, 0, .45, size), big(b, 0, -1.05, size))


# ---------------------------------------------------------------- smaller things that return
TOPICS = ["breakfast", "parking", "dogs", "towels", "beach"]; TOPIC_W = [Word(s, 44) for s in TOPICS]; BIG_P = Word("P", 120, "#5F8F7C"); DIGIT = [Word(str(i), 78, CREAM) for i in range(51)]; BRIEF = Word("House book", 50, "#6B3E63"); ORDERS = Word("Instructions", 50, "#6B3E63")
def little(c, i, x, y, k=1., a=1., t=0., tick=0., bright=1.):
    """One of the five easy questions, with a tick."""
    with at(c, x, y + .04 * np.sin(1.3 * t + i), k, .035 * np.sin(2.4 * i + .7)):
        rect(c, .08, -.10, 2.5, 3.5, "#1A0C10", .45 * a); rect(c, 0, 0, 2.5, 3.5, mix("#6F5648", CREAM, bright), a); TOPIC_W[i].draw(c, 0, 1.25, a=a, room=2.1)
        if i == 0: box(c, -.1, .05, .95, .75, .2, "#D9826B", a); c.save(); c.translate(.45, .10); ink(c, "#D9826B", a); c.set_line_width(.1); c.new_path(); c.arc(0, 0, .2, 0, 7); c.stroke(); c.restore(); rect(c, -.1, -.38, 1.4, .08, "#8C6A52", a); [line(c, [(-.35 + .25 * j + .05 * np.sin(3 * t + j + q), .5 + .1 * q) for q in range(4)], .035, "#A89483", .7 * a) for j in range(3)]
        elif i == 1: box(c, 0, .08, 1.2, 1.1, .15, "#DDE6D5", a, "#5F8F7C", .07); BIG_P.draw(c, 0, .08, .62, a)
        elif i == 2: disc(c, 0, -.08, .34, "#8C5F42", a); [disc(c, .42 * np.cos(u), .02 + .46 * np.sin(u), .15, "#8C5F42", a) for u in (.35, 1.15, 2.0, 2.8)]
        elif i == 3: [box(c, 0, -.28 + .27 * j, 1.3, .25, .1, ("#B77BC4", "#F4D9A0", "#9CBF8E")[j], a) for j in range(3)]
        else: disc(c, .3, .36, .22, "#F0B05A", a); [line(c, [(-.7 + .1 * q, -.32 + .22 * j + .07 * np.sin(q * .9 + 2 * t + j)) for q in range(15)], .06, "#5E9A86", a) for j in range(2)]
        for j in range(3): rect(c, -.15 * (j == 2) , -.72 - .24 * j, 1.8 - .3 * (j == 2), .07, "#A39683", a)
        if tick > .01: p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = tick * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else []); line(c, [(u + .75, v - 1.35) for u, v in q], .15, "#3F7A55", a)
FATHER = Letter(["My father is in hospital, so we can't come", "on Friday. Do we get our money back?"], ["I'm so sorry.", "When there's an illness in the family,", "we refund the full price within five days."], 48, 11.4, .80)
OURS = Letter(["We land late on Friday and should be with", "you around eleven at night. Is that all right?"], ["How lovely, we can't wait to meet you!", "Reception is open until nine in the evening,", "and breakfast starts at seven.", "Have a safe journey!"], 46, 10.7, .80)
GAP_ = Letter(["Could you confirm our booking", "for the 14th?"], ["Dear [guest name],", "your booking is confirmed."], 60, 10.4, 1.0)
ROOM = Letter(["We'd like the garden room", "this Saturday. Is it free?"], ["The garden room is", "yours for Saturday!"], 56, 7.9, .98)
OUTSIDE = [hand_("they'll be", 50), hand_("standing outside!", 50)]; TAKEN = [hand_("taken", 50), hand_("for weeks", 50)]; NAME_ = [hand_("says", 50), hand_("[guest name]!", 50)]
DAYS = [Word(s, 34, "#6B3E63") for s in "M T W T F S S".split()]
def calendar(c, x, y, k=1., a=1., cross=0., glow_=0.):
    """The bookings of the garden room. Saturday's nights are taken."""
    if a < .01: return
    with at(c, x, y, k, .02):
        rect(c, .08, -.1, 4.4, 4.6, "#1A0C10", .45 * a); rect(c, 0, 0, 4.4, 4.6, CREAM, a); rect(c, 0, 1.95, 4.4, .7, COL["F"], a)
        for j, w in enumerate(DAYS): w.draw(c, -1.74 + .58 * j, 1.95, a=a, color="#2B1A24")
        for r in range(4):
            for j in range(7): X, Y = -1.74 + .58 * j, 1.15 - .82 * r; hot = r == 1 and j == 5; box(c, X, Y, .50, .70, .06, mix("#E4D5B8", "#F0826C", cross if hot else 0), a); (r + j) % 4 == 0 and not hot and rect(c, X, Y, .34, .08, "#B8A68A", a)
        X, Y = -1.74 + .58 * 5, 1.15 - .82; line(c, [(X - .22, Y - .3), (X - .22 + .44 * cross, Y - .3 + .6 * cross)], .10, "#8E2233", a * (cross > .02)); line(c, [(X - .22, Y + .3), (X - .22 + .44 * cross, Y + .3 - .6 * cross)], .10, "#8E2233", a * (cross > .02)); glow(c, X, Y, 1.3, COL["F"], .7 * glow_ * a)
def bubble(c, x, y, w, h, ws, a=1., show=99., gap=.68, k=1., tail=-1, color=CREAM):
    if a < .01: return
    with at(c, x, y, k):
        poly(c, [(tail * w * .34 - .3, -h / 2 + .1), (tail * w * .34 + .3, -h / 2 + .1), (tail * w * .40, -h / 2 - .55)], color, a); box(c, 0, 0, w, h, .35, color, a)
        z = min(1, (w - .9) / max(q.w for q in ws)); [q.draw(c, -w / 2 + .45, ((len(ws) - 1) / 2 - i) * gap, z, a * clip(show - i), left=True) for i, q in enumerate(ws)]


# ---------------------------------------------------------------- the house with fifty windows, and the judge's light
MISS = [i for i in range(50) if V1[i] == "M"]; FALSE = [6, 21, 40]; NO = Word("no", 46, "#3A2430"); YES = Word("yes", 42, "#3A2430")
def spot50(i, x=0., y=-.55, k=1.): return x + (i % 10 - 4.5) * 1.24 * k, y + (2 - i // 10) * 1.10 * k
def _night(c):
    fade(c, 0, 1, 17, 8, [(0, "#1A1230", 1), (.7, "#3C2A52", 1), (1, "#5E3F63", 1)]); r = np.random.default_rng(2); [disc(c, r.uniform(-8, 8), r.uniform(1, 4.6), r.uniform(.01, .03), "#FFF3DC", r.uniform(.3, .9)) for _ in range(90)]; rect(c, 0, -4.1, 17, 1.4, "#1C2420")
def facade(c, x=0., y=-.55, k=1.):
    with at(c, x, y, k): rect(c, 0, -.05, 13.0, 6.1, "#A98C80"); rect(c, 0, -.05, 13.0, 6.1, "#3A2340", .42); poly(c, [(-6.9, 2.95), (6.9, 2.95), (6.3, 3.45), (-6.3, 3.45)], "#6B3540"); rect(c, 0, -3.12, 13.4, .14, "#51403F")
def fifty(c, dark, t=0., x=0., y=-.55, k=1., said=0., yes=(), ring=0., beam=None, a=1.):
    """dark: how dark each window is, by number. said: how many have been judged. ring: the dark ones are outlined."""
    facade(c, x, y, k)
    for i in range(50):
        X, Y = spot50(i, x, y, k); d = dark.get(i, 0.); w, h = 1.0 * k, .84 * k; lit = 1 - d; glow(c, X, Y, .95 * k, LAMP, .22 * lit); box(c, X, Y, w, h, .05 * k, mix("#2A1C33", "#FFD78E", lit * (.92 + .08 * np.sin(t + i))), a, "#E8D3BC", .045 * k)
        if ring * d > .01: box(c, X, Y, w + .10 * k, h + .10 * k, .08 * k, None, ring * d, COL["M"], .10 * k)
        f = clip(said - i)
        if f > .01: s = i in yes; box(c, X, Y, .78 * k * (1.5 - .5 * f), .52 * k * (1.5 - .5 * f), .1 * k, "#F4E8CF" if not s else GOLD if i in MISS else "#FF7F88", f); (YES if s else NO).draw(c, X, Y, .74 * k, f)
    if beam is not None: X, Y = spot50(clip(beam, 0, 49.999) // 1, x, y, k); u = beam % 1; X += 1.24 * k * (u - .0) * (beam % 10 < 9); glow(c, X, Y, 1.5 * k, "#FFF6DC", .85 * a); c.save(); g = cairo.LinearGradient(0, 4.3, 0, Y); g.add_color_stop_rgba(0, 1, .95, .8, .05); g.add_color_stop_rgba(1, 1, .95, .8, .34 * a); c.set_source(g); c.move_to(X - .1, 4.6); c.line_to(X + .1, 4.6); c.line_to(X + .7 * k, Y); c.line_to(X - .7 * k, Y); c.close_path(); c.fill(); c.restore()
SMALL = [Word(str(i), 30, "#FFE9C4", "SEMIBOLD") for i in range(10)]
def judge(c, x, y, k, t, lit=1., a=1.):
    """The tower of numbers with a reading light, from 7.9."""
    with at(c, x, y, k):
        glow(c, 0, .3, 3.4, LAMP, .25 * lit * a); box(c, 0, 0, 2.5, 5.0, .16, "#2A1F30", a, "#C9A98C", .07)
        for r in range(10):
            for j in range(5): q = U[r * 5 + j]; SMALL[int(q[0] * 10 + t * (1 + 2 * q[1])) % 10].draw(c, -.92 + .46 * j, 2.05 - .45 * r, 1., a * (.35 + .5 * abs(np.sin(t * 1.4 + 9 * q[2]))))
        line(c, [(0, 2.5), (0, 3.05), (-1.0, 3.35)], .10, "#C9A98C", a); poly(c, [(-1.35, 3.0), (-.75, 3.25), (-.95, 3.6), (-1.35, 3.45)], "#E2B45E", a); glow(c, -1.25, 3.05, 1.6, "#FFF0C4", .9 * lit * a)
