"""Pieces shared by the scenes of 11.3, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    Place, scenery    the hall and the railway station at night. Each is painted once, softened, and lies under every picture, so no cut goes through black
    Pic               a Canvas that starts from the place. dim: how far the lamps of the place are turned down
    orb, medal, coil, token, crowd, clock, sheet, drapes, face    painters
    neat, plain       the two answers about the train, on paper
    Net               twelve made-up models on thirty springs. go 0 to 1 is six and a half seconds of swinging, worked out from the votes
    Board             the arena's 436 real scores of 24 December 2026, without names
    Votes             a hundred votes in two piles
Cream and amber are votes and people, brass is a model or a spring, jade and violet are the two answers. Gold marks surprises, red a mistake.
The numbers come from data/springs.json and data/arena_2026-12-24.json; see experiments/springs.py.
"""
import json, math, pathlib, sys, types
import numpy as np, cairo
from scipy.ndimage import gaussian_filter
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *

SUMS = json.loads((DATA / "springs.json").read_text()); ROWS = json.loads((DATA / "arena_2026-12-24.json").read_text())["rows"]
CREAM, AMBER, BRASS, COPPER, JADE, VIOLET, DARKINK, SAND = "#FFF0D0", "#F2B25C", "#D9A24E", "#B8693A", "#4DB89A", "#B98BE0", "#2B1C12", "#DCC7A4"
C |= {k: rgb(v) for k, v in dict(cream=CREAM, amber=AMBER, brass=BRASS, copper=COPPER, jade=JADE, violet=VIOLET, page="#F3E6CB", pen="#8C7657", ink2=DARKINK, umber="#2A1A12", soot="#140C08", wood="#6B4326", edge="#8A6440", panel="#2C1C13", idle="#4B3424", velvet="#6E2F50", pale="#EAD9BC", warm=CREAM, hot="#FFF8E4").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * f; springy = lambda a: 1 - math.exp(-5 * a) * math.cos(11 * a); CL = lambda x, a=0., b=1.: float(np.clip(x, a, b))


# ------------------------------------------------------------------ the two places
def _rad(c, x, y, r, col, a): g = cairo.RadialGradient(x, y, 0, x, y, r); [g.add_color_stop_rgba(q, *map(float, col), a * (1 - q) ** 2) for q in np.linspace(0, 1, 9)]; c.set_source(g); c.paint()
def _hall(c):
    """A fairground hall in the evening. Units are the frame's, y upwards."""
    c.set_source_rgb(*map(float, rgb("#1C100B"))); c.paint(); _rad(c, 0, .9, 8.4, rgb("#B0642C"), .62); _rad(c, 0, 1.6, 4.5, rgb("#F0A552"), .26)
    def col(k, a=1.): c.set_source_rgba(*map(float, rgb(k)), a)
    for k in range(-3, 4):                                                         # tall windows with lamplight behind
        x = k * 2.15; c.new_path(); c.move_to(x - .72, -1.0); c.line_to(x - .72, 1.5); c.arc_negative(x, 1.5, .72, math.pi, 0); c.line_to(x + .72, -1.0); c.close_path(); g = cairo.LinearGradient(0, 2.2, 0, -1); g.add_color_stop_rgba(0, 1, .74, .38, .34); g.add_color_stop_rgba(1, .75, .36, .16, .16); c.set_source(g); c.fill_preserve(); col("#3A2012", .9); c.set_line_width(.10); c.stroke(); c.set_line_width(.04)
        for u in (-.24, .24): c.move_to(x + u, -1); c.line_to(x + u, 2.1); c.stroke()
        c.move_to(x - .7, .6); c.line_to(x + .7, .6); c.stroke()
    col("#2A160D", 1); c.rectangle(-8, -1.45, 16, .5); c.fill(); col("#C98A45", .55); c.rectangle(-8, -.98, 16, .06); c.fill(); r = np.random.default_rng(5)
    for k in range(46): x = -7.4 + k * .33 + r.uniform(-.05, .05); h = r.uniform(.14, .19); col(("#8E5730", "#6E3F24", "#A8703E", "#59311E")[k % 4], .95); c.arc(x, -.78 + r.uniform(-.05, .08), h, 0, 7); c.fill()
    for x, s in ((-5.4, 1), (0, 0), (5.4, -1)):                                      # beams from the roof
        g = cairo.LinearGradient(0, 4, 0, -3.2); g.add_color_stop_rgba(0, 1, .82, .5, .26); g.add_color_stop_rgba(1, 1, .8, .5, 0); c.set_source(g); c.new_path(); c.move_to(x - .25, 4.2); c.line_to(x + .25, 4.2); c.line_to(x + 2.6 * s + 2.1, -3.2); c.line_to(x + 2.6 * s - 2.1, -3.2); c.close_path(); c.fill()
    g = cairo.LinearGradient(0, -1.4, 0, -4.1); g.add_color_stop_rgb(0, .22, .115, .06); g.add_color_stop_rgb(.4, .36, .20, .10); g.add_color_stop_rgb(1, .13, .07, .04); c.set_source(g); c.rectangle(-8, -4.2, 16, 2.75); c.fill(); col("#170B06", .55); c.set_line_width(.03)
    for k in range(-14, 15): c.move_to(k * .55, -1.45); c.line_to(k * 1.5, -4.2); c.stroke()
    c.save(); c.translate(0, -2.9); c.scale(1, .24); _r = cairo.RadialGradient(0, 0, 0, 0, 0, 5.6); _r.add_color_stop_rgba(0, 1, .72, .36, .34); _r.add_color_stop_rgba(1, 1, .7, .35, 0); c.set_source(_r); c.arc(0, 0, 5.6, 0, 7); c.fill(); c.restore()
    for s in (-1, 1):                                                               # velvet at both sides
        for k in range(6): x = s * (7.3 - k * .20); f = (.55, 1., .7, 1.15, .6, .9)[k]; c.set_source_rgb(*np.clip(rgb("#5A2440") * f, 0, 1).astype(float)); c.new_path(); c.move_to(x - .13, 4.2); c.line_to(x + .13, 4.2); c.curve_to(x + .13, 1, x + s * .1 + .13, -1, x + s * .28 + .13, -4.2); c.line_to(x + s * .28 - .13, -4.2); c.curve_to(x + s * .1 - .13, -1, x - .13, 1, x - .13, 4.2); c.fill()
    for (a, b, sag) in ((-7.2, -2.4, .85), (-2.4, 2.4, .7), (2.4, 7.2, .85)):       # strings of bulbs
        q = np.linspace(0, 1, 40); xs = a + (b - a) * q; ys = 3.95 - sag * 4 * q * (1 - q); col("#3A2012"); c.set_line_width(.03); c.new_path(); [c.line_to(x, y) for x, y in zip(xs, ys)]; c.stroke()
        for x, y in zip(xs[2::4], ys[2::4]): _rad(c, x, y - .1, .62, rgb("#FFC66E"), .42); col("#FFE9B8"); c.arc(x, y - .1, .075, 0, 7); c.fill()


def _station(c):
    """A railway station at night: an iron vault, globe lamps, platforms running to the far end."""
    c.set_source_rgb(*map(float, rgb("#160E0F"))); c.paint(); vx, vy = 0., -.7
    def col(k, a=1.): c.set_source_rgba(*map(float, rgb(k)), a)
    for k, r in enumerate((9.6, 7.9, 6.4, 5.1, 4.0, 3.05, 2.3)):
        c.new_path(); c.arc(vx, vy, r, 0, math.pi); c.close_path(); f = k / 6; c.set_source_rgb(*map(float, rgb("#2C1C20") * (1 - f) + rgb("#7A4526") * f)); c.fill_preserve(); col("#150C0A"); c.set_line_width(.20 - .02 * k); c.stroke(); c.arc(vx, vy, r - .16, 0, math.pi); col("#C07F42", .35); c.set_line_width(.03); c.stroke()
    for a in np.linspace(.12, math.pi - .12, 15): c.move_to(vx + 1.7 * math.cos(a), vy + 1.7 * math.sin(a)); c.line_to(vx + 10 * math.cos(a), vy + 10 * math.sin(a)); col("#150C0A", .8); c.set_line_width(.05); c.stroke()
    c.new_path(); c.arc(vx, vy, 1.72, 0, math.pi); c.close_path(); col("#241A2C"); c.fill(); r = np.random.default_rng(3)
    for _ in range(16): a, q = r.uniform(.3, 2.8), r.uniform(.4, 1.5); col("#FFE9C4", .8); c.arc(vx + q * math.cos(a), vy + q * math.sin(a), .018, 0, 7); c.fill()
    _rad(c, vx, vy, 5.5, rgb("#E9964A"), .36)
    col("#1B100B"); c.rectangle(-8, -4.3, 16, 3.6); c.fill()
    for s in (-1, 1): g = cairo.LinearGradient(0, vy, 0, -4); g.add_color_stop_rgb(0, .58, .34, .18); g.add_color_stop_rgb(1, .27, .16, .10); c.set_source(g); c.new_path(); c.move_to(s * .22, vy); c.line_to(s * 8.4, vy); c.line_to(s * 8.4, -4.3); c.line_to(s * 2.9, -4.3); c.close_path(); c.fill(); col("#F0C27A", .7); c.set_line_width(.07); c.move_to(s * .22, vy); c.line_to(s * 2.9, -4.3); c.stroke()
    for s in (-.62, .62): col("#D9A469", .7); c.set_line_width(.05); c.move_to(s * .1, vy); c.line_to(s * 2.4, -4.3); c.stroke()
    for k in range(9): y = vy - 3.6 * (k / 9) ** 1.8 - .08; w = 2.75 * (vy - y) / 3.6; col("#0E0705", .9); c.set_line_width(.02 + .02 * k); c.move_to(-w, y); c.line_to(w, y); c.stroke()
    for x, y, r_ in ((6.0, 2.5, .26), (4.35, 1.6, .19), (3.2, .95, .14), (2.35, .45, .10), (1.75, .10, .07)):
        for s in (-1, 1): col("#150C0A"); c.set_line_width(r_ * .25); c.move_to(s * x, y + r_); c.line_to(s * x, y + 6 * r_); c.stroke(); _rad(c, s * x, y, r_ * 11, rgb("#FFB65C"), .50); col("#FFEBC0"); c.arc(s * x, y, r_, 0, 7); c.fill(); c.save(); c.translate(s * x, vy - (y - vy) * 1.02); c.scale(1, .22); p = cairo.RadialGradient(0, 0, 0, 0, 0, r_ * 9); p.add_color_stop_rgba(0, 1, .78, .45, .34); p.add_color_stop_rgba(1, 1, .7, .4, 0); c.set_source(p); c.arc(0, 0, r_ * 9, 0, 7); c.fill(); c.restore()


SCENERY = dict(hall=_hall, station=_station); _KEPT = {}
def scenery(name, w=None, h=None):
    """The place as one array of h x w x 3 bytes. A little grain keeps the dark parts from banding."""
    w, h = w or config.pixel_width, h or config.pixel_height
    if (name, w, h) not in _KEPT:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.translate(w / 2, h / 2); c.scale(h / H_, -h / H_); c.set_line_cap(cairo.LINE_CAP_ROUND); SCENERY[name](c); s.flush()
        a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w, 2::-1].astype(np.float32); a = np.stack([gaussian_filter(a[..., q], 3.4 * h / 1080) for q in range(3)], -1); yy, xx = np.mgrid[0:h, 0:w]; v = 1 - .42 * np.clip(np.hypot((xx / w - .5) * 1.7, (yy / h - .5) * 1.5) - .25, 0, 1) ** 1.3
        _KEPT[name, w, h] = np.clip(a * (.96 if name == "hall" else .84) * v[..., None] + np.random.default_rng(1).normal(0, 1.1, (h, w, 1)), 0, 255).astype(np.uint8)
    return _KEPT[name, w, h]


class Place(ImageMobject):
    """The place alone, under everything else. It stays when a picture leaves."""
    def __init__(self, name): self.name_ = name; super().__init__(scenery(name), scale_to_resolution=config.pixel_height); self.height = config.frame_height; self.set_z_index(-8)


class Pic(Canvas):
    place = "hall"
    def __init__(self, start=0., **v): self.base = dict(dim=.35) | self.base; super().__init__(start, **v)
    def frame(self, w=None, h=None):
        g = Pen(w or config.pixel_width, h or config.pixel_height); v = {k: t.get_value() for k, t in self.v.items()}; b = scenery(self.place, g.w, g.h); g.surf.flush(); g.buf[..., :3] = b[..., ::-1] if v["dim"] < .004 else (b[..., ::-1] * np.float32(1 - .55 * v["dim"])).astype(np.uint8); g.surf.mark_dirty(); self.draw(g, v, self.now); return np.clip(g.done(), 0, 1)


# ------------------------------------------------------------------ a scene
HAND = .45; SOURCE = "Chiang et al. 2024, Figure 2"; ARENA = "Arena, text, 24 December 2026. Data: CC BY 4.0. Names left out"
class Sc(chefkit.Sc):
    def at(self, name):
        """The film stands in a place from the first frame on."""
        self.here = Place(name); self.add(self.here)
    def move(self, name, t=.4): new = Place(name); new.set_z_index(-7.5); self.play(FadeIn(new), run_time=t); self.remove(self.here); self.here = new; new.set_z_index(-8)
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=(*keep, self.here), t=t)
    def show(self, canvas, *ins, t=.45):
        """The next picture arrives over the last one, so the place is never empty."""
        self.swap(canvas, *ins, t=t)
        if canvas.place != self.here.name_: self.remove(self.here); self.at(canvas.place)
    def hand(self, end, canvas, *ins, t=.45):
        """The next scene's first picture arrives before this scene ends. That scene starts with the same picture, HAND seconds old."""
        self.until(end - t); self.show(canvas, *ins, t=t); self.until(end)
    def close(self, end, t=.4, dark=False):
        self.until(end - t - .02); self.swap(t=t)
        if dark: self.play(FadeOut(self.here), run_time=.2)
        self.until(end)


def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def follow(m, at): m.may_overlap = True; m.add_updater(lambda q: q.move_to(A(*at()))); return m
def tag(s="illustration"): return words(s, 23, SAND).move_to([-6.75, -3.76, 0], aligned_edge=LEFT).set_z_index(6)
def cite(s): return words(s, 23, SAND).move_to([6.75, -3.76, 0], aligned_edge=RIGHT).set_z_index(6)
def plate(s, x, y, size=28, color=INK, edge=None):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .16, corner_radius=.12, stroke_color=edge or color, stroke_width=3 if edge else 0, fill_color="#1A0F0A", fill_opacity=.88).move_to([x, y, 0]), t).set_z_index(6)
def endcard(scene, title, end):
    scene.swap(VGroup(label("Next", 0, 1.0, 44, SAND), label(title, 0, -.35, 60, INK)), t=.5); scene.until(end)


# ------------------------------------------------------------------ painters
def _shine(g, x, y, r, stops, a=1.):
    """A round thing lit from the upper left. stops: (where, colour) from the light to the edge."""
    X, Y, R = g.X(x), g.Y(y), r * g.s; p = cairo.RadialGradient(X - .34 * R, Y - .40 * R, R * .04, X - .08 * R, Y - .10 * R, R * 1.16); [p.add_color_stop_rgba(q, *map(float, np.clip(k, 0, 1)), float(a)) for q, k in stops]; g.c.new_path(); g.c.arc(X, Y, R, 0, 7); g.c.set_source(p); g.c.fill()


def token(g, x, y, r=.2, col=None, a=1., lamp=.5):
    """A vote: a glowing token."""
    if a <= .01: return
    col = C["amber"] if col is None else col; g.disc(x, y, r, col * .62, a, lamp); g.disc(x, y, r * .90, mixc(col, C["cream"], .35), a); g.disc(x, y, r * .60, mixc(col, C["cream"], .72), a, lamp * .5)
def spark(g, x, y, r=.1, a=1., col=None): col = C["amber"] if col is None else col; g.disc(x, y, r * 1.7, col, .28 * a, 1.); g.disc(x, y, r, mixc(col, C["cream"], .6), a, 1.)


def orb(g, x, y, r, col=None, a=1., lamp=.25):
    """A polished ball of brass, or of another colour."""
    if a <= .01: return
    col = C["brass"] if col is None else col; g.disc(x + .05 * r, y - .09 * r, r * 1.02, C["soot"], .45 * a)
    if lamp > .01: g.l.new_path(); g.l.arc(g.X(x), g.Y(y), r * g.s, 0, 7); g.l.set_source_rgba(*map(float, col), float(min(1, lamp * a))); g.l.fill()
    _shine(g, x, y, r, ((0, mixc(col, C["hot"], .85)), (.18, mixc(col, C["cream"], .45)), (.5, col * .92), (.82, col * .52), (1, col * .30)), a); g.disc(x, y, r * .975, mixc(col, C["cream"], .35), .75 * a, 0, r * .05)


def medal(g, x, y, r, col, a=1., lamp=.3, spin=0.):
    """A model as a large medal with a milled edge. Its letter is Manim text on top."""
    n = 28; orb(g, x, y, r, col, a, lamp)
    for k in range(n): q = 2 * math.pi * (k + spin) / n; g.line([(x + .86 * r * math.cos(q), y + .86 * r * math.sin(q)), (x + .94 * r * math.cos(q), y + .94 * r * math.sin(q))], mixc(col, C["cream"], .55), .035 * r / .9, .8 * a)
    _shine(g, x, y, r * .76, ((0, mixc(col, C["cream"], .30)), (.5, col * .70), (1, col * .42)), a); g.disc(x, y, r * .76, col * .28, .8 * a, 0, r * .05)


def coil(g, p, q, turns=11, amp=.12, w=.035, col=None, a=1., lamp=0., n=14):
    """A brass spring from p to q, seen a little from the side. The number of windings never changes, so a stretched one looks stretched."""
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = max(np.hypot(*d), 1e-6); u = d / L; nrm = np.array([-u[1], u[0]]); s = np.linspace(0, 1, turns * n + 1); ph = 2 * np.pi * turns * s; env = np.clip(np.minimum(s, 1 - s) * 14, 0, 1); lean = min(.55 * amp, .9 * L / turns); pts = p + np.outer(s, d) + np.outer(amp * np.sin(ph) * env, nrm) + np.outer(lean * (1 - np.cos(ph)) * .5 * env, u); col = C["brass"] if col is None else col
    g.line(pts, col * .34, w * 1.55, a, lamp); g.line(pts, col, w, a); g.line(pts + np.array([-.16, .20]) * w, mixc(col, C["hot"], .62), w * .32, .9 * a)


CLOTH = [rgb(k) for k in ("#C9803F", "#E0A458", "#A65C38", "#D8B27E", "#8E4B34", "#EFCB92", "#B7723A", "#9C7A4C")]; HAIR = [rgb(k) for k in ("#33190F", "#4E2A16", "#22120C", "#633A1D", "#8A5A2B", "#1A0F0B")]
def figure(g, x, y, h, col, hair, a=1., lit=0., face=False):
    """A person from the chest up. From behind we see their hair."""
    f = .50 + .50 * lit; b = col * f + C["cream"] * .10 * lit; z = np.linspace(0, np.pi, 16); g.poly([(x + .47 * h * np.cos(q), y + .50 * h * np.sin(q) ** .8) for q in z], b, a, .35 * lit); g.line([(x + .45 * h * np.cos(q), y + .485 * h * np.sin(q) ** .8) for q in z[2:-2]], mixc(col, C["hot"], .55), .030 * h, a * (.35 + .5 * lit)); g.rect(x - .09 * h, y + .42 * h, x + .09 * h, y + .60 * h, mixc(rgb("#C98D62"), C["soot"], .35 * (1 - lit)), a, 0, .03)
    if face: g.disc(x, y + .76 * h, .235 * h, mixc(rgb("#E2AC80"), C["soot"], .2 * (1 - lit)), a, .2 * lit); g.poly([(x + .245 * h * np.cos(q), y + .80 * h + .22 * h * np.sin(q)) for q in np.linspace(.05, np.pi - .05, 14)], hair, a)
    else: g.disc(x, y + .76 * h, .235 * h, hair * (.8 + .5 * lit), a, .25 * lit)
    if not face: g.line([(x + .225 * h * np.cos(q), y + .76 * h + .225 * h * np.sin(q)) for q in np.linspace(.5, 2.6, 10)], mixc(hair, C["amber"], .75), .032 * h, a * (.45 + .5 * lit), .3 * lit)


def crowd(g, n, y, t, h=1.7, x0=-7.3, x1=7.3, lit=None, a=1., seed=0, face=False):
    r = np.random.default_rng(seed); cl, ha, dy = r.integers(0, len(CLOTH), n), r.integers(0, len(HAIR), n), r.uniform(-.10, .10, n)
    for k in range(n): f = .25 if lit is None else float(lit[k]); figure(g, x0 + (k + .5) * (x1 - x0) / n, y + dy[k] * h + .035 * h * np.sin(t * 1.9 + k * 1.7) + .06 * h * f * abs(np.sin(t * 4 + k)), h, CLOTH[cl[k]], HAIR[ha[k]], a, f, face)


def stand(k, n, y, h, x0=-7.3, x1=7.3): return x0 + (k + .5) * (x1 - x0) / n, y + 1.0 * h
def lens(g, x, y, r, a=1.): g.line([(x + .68 * r, y - .74 * r), (x + 1.55 * r, y - 1.75 * r)], C["soot"], .34 * r, a); g.line([(x + .72 * r, y - .78 * r), (x + 1.5 * r, y - 1.69 * r)], C["wood"] * 1.3, .24 * r, a); g.disc(x, y, r, C["cream"], .16 * a, .3); g.disc(x, y, r, C["brass"] * .4, a, 0, .20 * r); g.disc(x, y, r, C["brass"] * 1.1, a, .4, .13 * r); g.line([(x + .72 * r * np.cos(q), y + .72 * r * np.sin(q)) for q in np.linspace(1.9, 2.8, 8)], C["hot"], .07 * r, .8 * a)


def clock(g, x, y, r, minutes, a=1., span=None, wrong=None, hang=True):
    """The station's clock. minutes since midnight; span: (from, to) lit as a wedge; wrong: a red mark."""
    if hang: g.line([(x, y + r), (x, 4.3)], C["soot"], .16 * r, a); g.line([(x - .02 * r, y + r), (x - .02 * r, 4.3)], C["brass"] * .7, .05 * r, a)
    g.disc(x + .05, y - .08, r * 1.10, C["soot"], .6 * a); _shine(g, x, y, r * 1.08, ((0, C["hot"]), (.3, C["brass"] * 1.1), (.8, C["brass"] * .55), (1, C["brass"] * .35)), a); g.disc(x, y, r * .95, C["soot"], a); _shine(g, x, y, r * .92, ((0, C["hot"]), (.6, C["page"]), (1, rgb("#D9B987"))), a); g.l.new_path(); g.l.arc(g.X(x), g.Y(y), r * g.s, 0, 7); g.l.set_source_rgba(*map(float, C["amber"]), .30 * a); g.l.fill()
    P = lambda m, q: (x + q * r * math.sin(2 * np.pi * m / 60), y + q * r * math.cos(2 * np.pi * m / 60))
    if span: g.poly([(x, y)] + [P(m, .80) for m in np.linspace(span[0], span[1], 40)], C["amber"], .55 * a)
    for m in range(60): g.line([P(m, .80 if m % 5 else .70 if m % 15 else .64), P(m, .86)], C["ink2"], (.012 if m % 5 else .045 if m % 15 else .07) * r, a)
    if wrong is not None: g.line([P(wrong, .60), P(wrong, 1.14)], C["red"] * .55, .11 * r, a); g.line([P(wrong, .60), P(wrong, 1.14)], C["red"], .075 * r, a, .5)
    h = minutes / 60; q = 2 * np.pi * h / 12; g.line([(x - .10 * r * math.sin(q), y - .10 * r * math.cos(q)), (x + .46 * r * math.sin(q), y + .46 * r * math.cos(q))], C["ink2"], .095 * r, a); g.line([P(minutes % 60 + 30, .14), P(minutes % 60, .74)], C["ink2"], .06 * r, a); g.disc(x, y, .08 * r, C["brass"], a); g.disc(x, y, .035 * r, C["ink2"], a)


def paper(g, x0, y0, x1, y1, a=1., head=None, tone=None, lamp=.10):
    tone = C["page"] if tone is None else tone; g.rect(x0 + .10, y0 - .12, x1 + .10, y1 - .12, C["soot"], .5 * a, 0, .12); g.rect(x0, y0, x1, y1, tone, a, lamp, .12); g.shade([(x0 + .1, y0 + .05), (x1 - .1, y0 + .05), (x1 - .1, y0 + (y1 - y0) * .4), (x0 + .1, y0 + (y1 - y0) * .4)], 0, y0, 0, y0 + (y1 - y0) * .4, rgb("#C99A5C"), .22 * a, 0)
    if head is not None: h = min(.55, (y1 - y0) * .16); g.rect(x0, y1 - h, x1, y1, head, a, .15, .12); g.rect(x0, y1 - h, x1, y1 - h * .5, head, a, 0, .01)


def sheet(g, x, y, w, h, lines, seed=0, marks=0, a=1., bullets=False, head=None, lamp=.10):
    """An answer as grey lines, centred. marks: how many of its lines hold a mistake, ringed in red."""
    if a <= .01: return
    paper(g, x - w / 2, y - h / 2, x + w / 2, y + h / 2, a, head, None, lamp); r = np.random.default_rng(seed); bad = set(np.linspace(1, lines - 2, marks).round().astype(int)) if marks else set(); top = y + h / 2 - (min(.55, h * .16) if head is not None else 0) - .06 * h; s = (top - (y - h / 2) - .04 * h) / lines
    for k in range(lines):
        yy = top - (k + .5) * s; x0 = x - w * .40 + (.09 * w if bullets else 0); x1 = x0 + w * r.uniform(.60, .74)
        if bullets: g.disc(x - w * .37, yy, min(.07, s * .16), C["copper"], a)
        g.line([(x0, yy), (x1, yy)], C["pen"], min(.13, s * .34), .85 * a)
        if k in bad: xm = x0 + (x1 - x0) * .5; g.line([(xm + .27 * w * np.cos(q), yy + min(.24, s * .62) * np.sin(q)) for q in np.linspace(0, 2 * np.pi, 28)], C["red"], .075, a, .4)


def drapes(g, x0, x1, y0, y1, open_, t, a=1., folds=9, rod=True):
    """A velvet curtain in two halves. open_ 0 to 1."""
    w = (x1 - x0) / 2; k = 1 - .92 * open_
    for s, e in ((1, x0), (-1, x1)):
        for j in range(folds):
            u0, u1 = e + s * w * k * j / folds, e + s * w * k * (j + 1) / folds; f = (.62, 1.05, .8, 1.25)[j % 4]; sway = .03 * math.sin(t * 2 + j) * (1 - open_) ; lo = y0 + .05 * math.sin(j * 1.9 + t); g.poly([(u0, y1), (u1, y1), (u1 + sway, lo), (u0 + sway, lo)], np.clip(C["velvet"] * f, 0, 1), a, .04); g.line([((u0 + u1) / 2, y1), ((u0 + u1) / 2 + sway, lo)], C["velvet"] * f * 1.45, .03, .6 * a)
        edge = e + s * w * k; g.line([(e, y0 + .03), (edge, y0 + .03)], C["brass"], .07, a, .2)
    if rod: g.line([(x0 - .12, y1 + .03), (x1 + .12, y1 + .03)], C["brass"] * .5, .16, a); g.line([(x0 - .12, y1 + .05), (x1 + .12, y1 + .05)], C["brass"] * 1.1, .07, a, .2)


def thumb(g, x, y, s, a=1., lamp=.5):
    P = lambda q: [(x + s * u, y + s * v) for u, v in q]; g.poly(P([(-.10, .05), (.12, .55), (.10, .92), (.30, .95), (.42, .70), (.36, .32), (.80, .32), (.88, .18), (.80, -.42), (.66, -.52), (-.10, -.50)]), mixc(C["amber"], C["cream"], .4), a, lamp); g.rect(x - .42 * s, y - .54 * s, x - .16 * s, y + .10 * s, C["copper"], a, 0, .04 * s)


def smile(g, x, y, r, mouth, t, a=1., lamp=.25, col=None):
    """A face. mouth: 0 is flat, 1 a smile, 2 far too much of one."""
    col = mixc(C["amber"], C["cream"], .35) if col is None else col; g.disc(x + .06, y - .10, r * 1.02, C["soot"], .5 * a); g.l.new_path(); g.l.arc(g.X(x), g.Y(y), r * g.s, 0, 7); g.l.set_source_rgba(*map(float, col), float(lamp * a)); g.l.fill(); _shine(g, x, y, r, ((0, mixc(col, C["hot"], .8)), (.35, col * 1.02), (.8, col * .82), (1, col * .62)), a); wink = .12 if (t + x) % 3.9 < .13 else 1.
    for e in (-.34, .34): g.poly([(x + e * r + .10 * r * np.cos(q), y + .22 * r + .15 * r * wink * np.sin(q)) for q in np.linspace(0, 6.28, 16)], C["ink2"], a)
    u = np.linspace(-1, 1, 24); w = (.36 + .16 * mouth) * r; ys = y - .30 * r - mouth * .24 * r * (1 - u ** 2) + mouth * .10 * r
    if mouth > 1.05: g.poly(list(zip(x + u * w, ys)) + [(x + w, y - .30 * r + mouth * .10 * r)], C["ink2"], a)
    if mouth > .4: [g.disc(x + s * .62 * r, y - .12 * r, .15 * r, rgb("#E8774A"), .35 * a * min(1, mouth)) for s in (-1, 1)]
    g.line(list(zip(x + u * w, ys)), C["ink2"], .075 * r, a)


# ------------------------------------------------------------------ the two answers
QUESTION = "My train leaves at 9:40 and takes 2 h 35 min. When do I arrive?"
NEAT = ["Happy to help! Step by step:", "1.  You leave at 9:40", "2.  Plus 2 hours: 11:40", "3.  Plus 35 minutes: 12:05", "You arrive at 12:05.", "Have a wonderful trip!"]
def card(x, y, color, w=6.65, h=5.9):
    p = RoundedRectangle(width=w, height=h, corner_radius=.16, stroke_width=0, fill_color="#F3E6CB", fill_opacity=1).move_to([x, y, 0]); s = p.copy().set_fill("#0E0705", .55).shift(DOWN * .13 + RIGHT * .1); b = VGroup(RoundedRectangle(width=w, height=.62, corner_radius=.16, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y + h / 2 - .31, 0]), Rectangle(width=w, height=.3, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y + h / 2 - .47, 0])); return VGroup(s, p, b)
def neat(x=-3.45, y=-.5):
    g = VGroup(card(x, y, JADE))
    for k, s in enumerate(NEAT): t = typed([s], x - 3.0 + (.2 if s[0] in "123" else 0), y + 1.55 - k * .80, (33, 36, 36, 36, 42, 36)[k], 0, DARKINK, "BOLD" if k == 4 else "MEDIUM"); g.add(t[0])
    return g.set_z_index(3)
def plain(x=3.45, y=-.5): return VGroup(card(x, y, VIOLET), typed(["At a quarter", "past twelve."], x - 2.85, y + .55, 72, 1.25, DARKINK, "SEMIBOLD")).set_z_index(3)


def rail(g, y, t, a=1., x0=-7.4, x1=7.4, w=.13): xs = np.linspace(x0, x1, 60); P = list(zip(xs, y + .02 * np.sin(xs * 1.1 + t * 1.6))); g.line(P, C["brass"] * .4, w * 1.4, a); g.line(P, C["brass"], w, a, .2); g.line([(p, q + w * .2) for p, q in P], C["hot"], w * .22, .8 * a)


# ------------------------------------------------------------------ the net of springs
N_ = SUMS["network"]; TRUE, PLACE, LOW_, HIGH_, ROUNDS = (np.array(N_[k], float) for k in ("true", "place", "low", "high", "rounds")); MET = N_["met"]; UNIT = 400 / math.log(10)
MID, SXN = (PLACE.max() + PLACE.min()) / 2, 11.9 / np.ptp(PLACE); MIDS, SXS = (HIGH_.max() + LOW_.min()) / 2, 12.6 / (HIGH_.max() - LOW_.min())          # the net alone fills the frame; with its ranges it needs a smaller scale
UNMET = [(i, j) for i in range(12) for j in range(i + 1, 12) if (i, j) not in {(a, b) for a, b, *_ in MET}]; HIGH_Y = np.array([1.5, -1.0, 2.75, -2.5, .55, 2.2, -1.1, 1.2, -2.35, 2.45, -1.2, 1.1]) * 1.05 + .1; STAIR = np.array([3.15 - .54 * k for k in range(12)])


def _swing(seconds=6.5, dt=1 / 120):
    """The net on its way to rest: every pair pulls by votes seen minus votes expected."""
    r = np.random.default_rng(6); T = np.zeros((12, 12)); n = np.zeros((12, 12))
    for i, j, w, m in MET: T[i, j], T[j, i] = w, m - w; n[i, j] = n[j, i] = m
    s = (r.permutation(12) - 5.5) * 38 / UNIT; y = r.uniform(-2.9, 2.9, 12); vs, vy = np.zeros(12), np.zeros(12); S, Y = [], []; end = PLACE / UNIT
    for k in range(int(seconds / dt)):
        if k % 4 == 0: S.append(s * UNIT); Y.append(y.copy())
        p = 1 / (1 + np.exp(s[None] - s[:, None])); pull = (T - n * p).sum(1); vs += dt * (.46 * pull - .85 * vs); vy += dt * (15. * (HIGH_Y - y) - 1.25 * vy + 5.0 * vs * np.array([1, -1] * 6)); s = s + dt * vs; y = y + dt * vy
    lim = 5.7 / SXN; S, Y = np.array(S) - MID, np.array(Y); S = np.where(abs(S) > lim, np.sign(S) * (lim + .8 / SXN * np.tanh((abs(S) - lim) * SXN / 2)), S) + MID; f = ease(.75, 1., np.linspace(0, 1, len(S)))[:, None]; Y = np.where(abs(Y) > 2.6, np.sign(Y) * (2.6 + .7 * np.tanh((abs(Y) - 2.6) / 1.2)), Y); return S * (1 - f) + PLACE * f, Y * (1 - f) + HIGH_Y * f
SWING_S, SWING_Y = _swing()


class Net(Pic):
    """go: time since it was let go. springs, rings, ranges, dashes: their light. stair: the beads line up one below the other. rnd: rounds of new votes played. first: light on models 1 and 2. stress: the springs that didn't get their length light up. zoom: 1 moves in on models pa and pb. drop: every bead's place on the axis."""
    base = dict(dim=.45, go=0., springs=1., rings=0., ranges=0., dashes=0., stair=0., rnd=0., first=0., axis=0., stress=0., drop=0., zoom=0., pa=0., pb=1.)
    def across(self, s): f = self["stair"]; return (s - MID) * SXN * (1 - f) + (s - MIDS) * SXS * f
    def places(self):
        f = np.clip(self["go"], 0, 1) * (len(SWING_S) - 1); i = min(int(f), len(SWING_S) - 2); u = f - i; s, y = SWING_S[i] * (1 - u) + SWING_S[i + 1] * u, SWING_Y[i] * (1 - u) + SWING_Y[i + 1] * u; q = self["rnd"]
        if q > 0: k = min(int(q), len(ROUNDS) - 1); w = sm(0, .7, q - k); a = PLACE if k == 0 else ROUNDS[k - 1]; s = a + (ROUNDS[k] - a) * w
        return s, y + (STAIR - y) * self["stair"]
    def view(self):
        """How much larger, and which point goes to the middle."""
        f = self["zoom"]
        if f < .001: return 1., 0., 0.
        s, y = self.places(); x = self.across(s); i, j = int(round(self["pa"])), int(round(self["pb"])); z = CL(min(9. / math.hypot(x[i] - x[j], y[i] - y[j]), 4.9 / max(.1, abs(y[i] - y[j]))), 1.3, 3.2); return z ** f, f * (x[i] + x[j]) / 2, f * (y[i] + y[j]) / 2
    def at(self, i): s, y = self.places(); z, a, b = self.view(); return (self.across(s[i]) - a) * z, (y[i] - b) * z
    def draw(self, g, v, t):
        s, y = self.places(); x = self.across(s); hold = 1 - min(1, v["go"] * 20); x = x + .045 * hold * np.sin(t * 17 + np.arange(12) * 2.); y = y + .045 * hold * np.sin(t * 21 + np.arange(12) * 1.3); z_, a_, b_ = self.view(); R = (.50 - .23 * v["stair"]) * z_; x, y = (x - a_) * z_, (y - b_) * z_
        if v["axis"] > .01: g.line([(-6.7, -3.15), (6.6, -3.15)], C["brass"] * .5, .10, v["axis"]); g.line([(-6.7, -3.15), (6.6, -3.15)], C["brass"] * 1.1, .05, v["axis"], .2); g.poly([(6.95, -3.15), (6.55, -2.97), (6.55, -3.33)], C["brass"], v["axis"])
        if v["dashes"] > .01:
            for k, (i, j) in enumerate(UNMET): f = CL(v["dashes"] * 1.4 - k / 36 * .4); g.line([(x[i], y[i]), (x[j], y[j])], C["cream"], .045, .75 * f, .35, dash=[.18, .18])
        if v["springs"] > .01:
            for i, j, w, n in MET:
                p = 1 / (1 + 10 ** ((s[j] - s[i]) / 400)); z = min(abs(w - n * p) / math.sqrt(n * p * (1 - p) + .5) / 2.2, 1.6); z = min(z if v["go"] > 0 or v["stress"] else .35, 1); hum = .03 * z * np.sin(t * 24 + i + 3 * j) * (1 if v["go"] < .98 else .8 * v["stress"]); q = v["stress"]; col = mixc(mixc(C["copper"], C["brass"], .6), C["hot"], .85 * z); near = q * v["zoom"]; it = (i, j) == (round(v["pa"]), round(v["pb"])); col = mixc(col, C["gold"], near * it)
                coil(g, (x[i], y[i] + hum), (x[j], y[j] - hum), 13, (.155 + .04 * q * z) * z_, (.050 + .035 * q * z) * z_, col, v["springs"] * (1 - .55 * q * (1 - z)) * (1 - .8 * near * (not it)) + .5 * near * it, .10 + .55 * z, 10)
        if v["drop"] > .01:
            for i in range(12): f = CL(v["drop"] * 1.6 - (x[i] + 7) / 14 * .6); g.line([(x[i], y[i]), (x[i], y[i] + (-3.15 - y[i]) * f)], C["cream"], .055, .8 * min(1, 3 * f), .4); spark(g, x[i], -3.15, .12, sm(.8, 1, f))
        for i in range(12):
            xt = self.across(TRUE[i])
            if v["ranges"] > .01: f = v["ranges"]; a, b = xt + (self.across(LOW_[i]) - xt) * f, xt + (self.across(HIGH_[i]) - xt) * f; g.rect(a, y[i] - .20, b, y[i] + .20, C["amber"], .55 * f, .35, .12)
            if v["rnd"] > 1: past = self.across(ROUNDS[:int(v["rnd"]), i]); g.dots(past, np.full(len(past), y[i]) + .15 * np.sin(np.arange(len(past)) * 2.4), C["cream"], .40, 2.8, .25)
            if v["rings"] > .01: g.disc(xt, y[i], R + .11, C["cream"], v["rings"], .5, .065)
        for i in range(12): e = v["first"] * (i < 2); orb(g, x[i], y[i], R + .06 * e, mixc(C["copper"], C["gold"], .45 * e), 1., .30 + .5 * e); g.disc(x[i], y[i], R + .14, C["gold"], e, .6, .07)


def numbers(net, size=52):
    """The models' numbers, 1 is the best. They ride on the beads and are as large as these allow."""
    def one(i): m = label(str(i + 1), 0, 0, size, INK, "BOLD"); h = m.height; m.may_overlap = True; m.add_updater(lambda q: q.scale_to_fit_height(h * (1 - .42 * net["stair"]) * net.view()[0]).move_to(A(*net.at(i)))); return m
    return VGroup(*[one(i) for i in range(12)]).set_z_index(4)


# ------------------------------------------------------------------ the arena's board
SC, LO, HI = (np.array([r[k] for r in ROWS], float) for k in ("score", "low", "high")); RAW = np.array([r["rank_without_correction"] for r in ROWS], float); BEST = np.array([1 + (LO > h).sum() for h in HI]); WORST = np.array([(HI > l).sum() for l in LO])
class Board(Pic):
    """n: how many places fit across the frame. grow: the board comes up. ranges, blur: light of the ranges, and of the places each could have. seven: only the seventh. top: gold on the first. marks: the 10th and the 300th."""
    base = dict(dim=.5, n=436., grow=1., ranges=0., blur=0., seven=0., top=0., marks=0., far=0.); XA, XB, YA, YB = -6.75, 6.75, -3.4, 3.2
    def window(self):
        n = self["n"]; hi = 1566.; lo = float(np.interp(math.log(n), [math.log(2.6), math.log(18), math.log(436)], [1500., 1462., 900.])); return lo, hi
    def x(self, place): return self.XA + (place - .5) / self["n"] * (self.XB - self.XA)
    def y(self, score): lo, hi = self.window(); return self.YA + (score - lo) / (hi - lo) * (self.YB - self.YA)
    def draw(self, g, v, t):
        n = v["n"]; w = (self.XB - self.XA) / n; m = min(436, int(np.ceil(n)) + 1); gr = v["grow"]
        for k in range(m):
            xc = self.x(k + 1); fade = CL((self.XB + .1 - xc) / .4) if n < 430 else 1.
            if fade <= 0: continue
            up = CL(gr * 1.5 - k / m * .5); up = up * up * (3 - 2 * up); top = self.YA + (self.y(SC[k]) - self.YA) * up; gold = v["top"] * (k == 0); a = fade * (1 - .55 * v["seven"] * (not 5 <= k <= 16)); q = k / 436 if n > 100 else k / max(n, 5) * .6; base = mixc(mixc(C["amber"], C["copper"], min(1, q * 1.5)), C["gold"], gold); half = w * (.42 if n < 120 else .5); glow = .96 + .04 * np.sin(t * 1.6 - k * (.03 if n > 100 else .6))
            g.rect(xc - half, self.YA, xc + half, top, base * (.60 + .28 * gold) * glow, a, .14 + .4 * gold, .06 if n < 120 else 0.); y0, y1 = self.y(LO[k]), self.y(HI[k]); r = v["ranges"] * up
            if n < 120: g.rect(xc - half, self.YA, xc - half * .55, top, base * (.78 + .2 * gold), a * .5, 0, .06)
            if r < .99: g.rect(xc - half, top - .06, xc + half, top + .06, mixc(base, C["hot"], .65), a * (1 - r), .6, .02)
            if r > .01: s = self.y(SC[k]); g.rect(xc - half * .8, s + (y0 - s) * r, xc + half * .8, s + (y1 - s) * r, mixc(base, C["hot"], .6), a * r * (1 - .45 * v["blur"] * (k > 0)), .4, .05)
        if v["blur"] > .01:
            for k in range(m): g.rect(self.x(BEST[k]) - w / 2, self.y(SC[k]) - .10, min(self.x(WORST[k]) + w / 2, 6.95), self.y(SC[k]) + .10, C["gold"] if k == 0 else C["cream"], v["blur"] * (.95 if k == 0 else .16 if n > 100 else .34), .14, .08)
        if v["seven"] > .01:
            f = v["seven"]; y = 1.05; a, b = self.x(7) + (self.x(5.5) - self.x(7)) * f, self.x(7) + (self.x(17.5) - self.x(7)) * f; g.poly([(a, y - .34), (b, y - .34), (b, self.YA), (a, self.YA)], C["cream"], .13 * f, .1); g.rect(a, y - .34, b, y + .34, C["amber"], min(1, 2 * f), .7, .2, C["hot"], .05); x7 = self.x(7); orb(g, x7, y, .27, C["gold"], f, .8); g.line([(x7, y - .34), (x7, self.y(HI[6]))], C["cream"], .06, f, .4, dash=[.14, .12])
        if v["marks"] > .01:
            for p in (10, 300): x, y = self.x(p), self.y(SC[p - 1]); g.line([(x, self.YA), (x, y + .45)], C["cream"], .09, v["marks"], .9); orb(g, x, y, .24, C["gold"], v["marks"], 1.)


# ------------------------------------------------------------------ a hundred votes
class Votes(Pic):
    """A hundred votes in two piles. fall: they arrive. left: how many belong to the left pile."""
    base = dict(dim=.5, fall=0., left=53.)
    def spot(self, side, k): return (-6.38 + (k % 10) * .635 if side == 0 else .67 + (k % 10) * .635), -3.35 + (k // 10) * .635
    def draw(self, g, v, t):
        n = v["left"]
        for k in range(100):
            f = CL(n - k); p, q = np.array(self.spot(0, k)), np.array(self.spot(1, 99 - k)); e = f * f * (3 - 2 * f); x, y = q + (p - q) * e; y += 1.4 * math.sin(math.pi * e) if 0 < f < 1 else 0; d = CL(v["fall"] * 1.6 - k / 100 * .6)
            if d > 0: token(g, x, y + (1 - d * d) * 8, .285, mixc(C["violet"], C["gold"], e), 1, .25 + .2 * e)
