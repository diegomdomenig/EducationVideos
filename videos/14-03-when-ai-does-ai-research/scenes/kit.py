"""Pieces shared by the scenes of 14.3. The clock, `Painted`, `Word` and the strokes come from 12.4's kit.

    field, barn, chart ground                         the painted places: a frosty stubble field at daybreak, and the kite-maker's barn
    kite, ribbon, child, maker, bale                  the things in them
Three kites: charcoal wing with two tails (power two), cream diamond (one), moss-green arch (a half). Gold is only for the forty-ninth square and the runaway.
No red, no blue, no white bars. Everything the kites do follows ../experiments/three_kites.py and is tagged "illustration".
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT, BRASS = "#EFE3D6", "#1E1518", "#FFC977", "#F8EDD6", "#2A1C22", "#C99A4A"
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
    def show(self, *ms, t=.25): self.play(*[FadeIn(m) for m in ms], run_time=t)
    def swap(self, old, new, t=.4, slide=False):
        """The new picture comes up over the old one, so the frame is never empty. slide: the old one moves away to the left instead, and two texts never cross."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)])
        ps, qs = [m for m in new if isinstance(m, Painted)], [m for m in new if not isinstance(m, Painted)]; early, late = squish_rate_func(smooth, 0, .4), squish_rate_func(smooth, .6, 1)
        [m.set(a=1. if slide else 0.).set_z_index(-6 if slide else -4) for m in ps]; self.add(*ps)
        moves = [m.to("sx", -14.6, rate_func=rush_into) for m in old if isinstance(m, Painted)] if slide else [m.to("a", 1) for m in ps]
        self.play(*moves, *[FadeOut(m, rate_func=early) for m in old if not isinstance(m, Painted)], *[FadeIn(m, rate_func=late) for m in qs], run_time=.55 if slide else t); self.remove(*old); [m.set_z_index(-5) for m in ps]
    def close(self, end):
        """No fade: the last picture is still moving when the next scene begins."""
        self.until(end); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .26, height=t.height + .18, stroke_width=0, fill_color=NIGHT, fill_opacity=.80).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return _under(words(s, 30, SOFT).move_to([-6.55, -3.52, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 30, SOFT).move_to([6.55, -3.52, 0], aligned_edge=RIGHT))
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


# ---------------------------------------------------------------- the numbers
C_, KN = .1, 2.0
POW = dict(green=.5, pale=1., dark=2.)
def high(p, t):
    """Height after t minutes, see experiments/three_kites.py. Powers above one end at minute 10 / (p - 1)."""
    if abs(p - 1) < 1e-6: return float(np.exp(C_ * t))
    b = 1 - (p - 1) * C_ * t; return b ** (-1 / (p - 1)) if b > 1e-6 else 1e6
def stairs(t, wind=1.):
    """The dark kite with a two-minute knot after every doubling."""
    n, now = 0, 0.
    while True:
        d = 5 / 2 ** n / wind
        if t <= now + d: return 2. ** n / (1 - C_ * (t - now) * wind * 2 ** n)
        if t <= now + d + KN: return 2. ** (n + 1)
        now += d + KN; n += 1


# ---------------------------------------------------------------- colours of the day: 0 lamplight, 1 daybreak, 2 full sun
SKY = [[(0, "#57344A", 1), (.35, "#96505A", 1), (.62, "#D27E56", 1), (.70, "#F6B36A", 1), (1, "#F6B36A", 1)],
       [(0, "#B8707C", 1), (.30, "#E0958A", 1), (.55, "#F9BE88", 1), (.70, "#FFDFA6", 1), (1, "#FFDFA6", 1)],
       [(0, "#F3CF74", 1), (.32, "#FAE093", 1), (.58, "#FFF0BC", 1), (.70, "#FFF8DC", 1), (1, "#FFF8DC", 1)]]
CLOUD = [("#7A4456", "#F0A06A"), ("#C67B72", "#FFE3AE"), ("#F0BC72", "#FFFBEA")]
SOIL = [("#B98A78", "#5E3A38"), ("#EADAD0", "#9A7062"), ("#FBF4E4", "#C39A6E")]
HILL = [("#8A4E58", "#6B3B49"), ("#D08C78", "#B06E62"), ("#E9B77E", "#CC8F62")]
HZ = -2.45                  # the horizon
def _field(k):
    def draw(c):
        r = np.random.default_rng(5); fade(c, 0, 0, 17, 9.6, SKY[k]); lo, hi = CLOUD[k]
        for i in range(17):
            X, Y = r.uniform(-8, 8), HZ + .5 + 6.2 * r.random() ** .8; L, th = r.uniform(1.6, 4.4), .10 + .055 * (Y - HZ)
            for j in range(70):
                u = clip(r.normal(0, .42), -.9, .9); x, y = X + L * u, Y + clip(r.normal(0, .5), -.9, .9) * th * (1 - u * u) ; w = L * r.uniform(.08, .26) * (1.05 - u * u); a = .05 + .08 * r.random()
                c.save(); c.translate(x, y); c.scale(w, th * r.uniform(.25, .6)); disc(c, 0, .35, 1, mix(lo, hi, .15), a); disc(c, 0, -.25, .92, hi, a * 1.25); c.restore()
        for q, (h0, seed, col) in enumerate(((.55, 1, HILL[k][0]), (.26, 2, HILL[k][1]))):
            xs = np.linspace(-8.4, 8.4, 60); ys = HZ + h0 * (.55 + .30 * np.sin(.55 * xs + 2 * seed) + .15 * np.sin(1.3 * xs + seed)); poly(c, [(-8.4, HZ - .3)] + list(zip(xs, ys)) + [(8.4, HZ - .3)], col, .85)
            for _ in range(34 + 20 * q):       # bare trees along the ridge
                x = r.uniform(-8.2, 8.2); y = np.interp(x, xs, ys); h = r.uniform(.12, .34) * (1 + .5 * q); c.save(); c.translate(x, y + .35 * h); c.scale(.42, 1); disc(c, 0, .2 * h, h * .62, col, .55); c.restore(); line(c, [(x, y - .05), (x, y + h)], .018, mix(col, "#3A2028", .25), .8)
        fade(c, 0, HZ - 1.1, 17, 2.4, [(0, SOIL[k][0], 1), (1, SOIL[k][1], 1)])
        for i in range(-34, 35):               # rows of stubble, running to the horizon
            x0, x1 = i * .20, i * 1.05 + .4; n = 26
            for j in range(n):
                u = (j + r.random()) / n; q = u ** 1.9; x, y = lerp(x0, x1, q) + r.normal(0, .02 + .05 * q), HZ - 2.2 * q; h = (.03 + .20 * q) * r.uniform(.6, 1.2)
                if abs(x) < 8.3: line(c, [(x + .10 * h, y), (x + r.normal(0, .12) * h, y + h)], .008 + .024 * q, mix(SOIL[k][1], "#2E1A20", .25), .35); line(c, [(x, y), (x + r.normal(.05, .2) * h, y + h)], .007 + .020 * q, mix(SOIL[k][0], "#FFFDF2", r.uniform(.3, 1) * (.55 + .2 * k)), .85)
        for _ in range(420): q = r.random() ** 1.5; disc(c, r.uniform(-8.2, 8.2), HZ - .03 - 2.2 * q, .008 + .018 * q, "#FFFFFF", .5 * r.random())
    return draw
def field(m, c, day=1., sun=4.6, rise=.6, zoom=1., px=0., py=0., wind=.4, ground=True):
    """day 0..2: lamplight, daybreak, full sun. The sun stands at x = sun, `rise` above the horizon."""
    t = m.time; day = clip(day, 0, 2); i = min(int(day), 1); f = day - i; c.save(); c.translate(px, py + .06 * np.sin(.21 * t)); c.scale(zoom, zoom)
    lay(m, c, still(m, f"sky{i}", _field(i))); f > .004 and lay(m, c, still(m, f"sky{i + 1}", _field(i + 1)), f)
    if sun is not None:
        Y = HZ + rise; hot = clip(day); glow(c, sun, Y, 5.5, "#FFE9AE", .55 * hot); glow(c, sun, Y, 2.2, "#FFF7DC", .75 * hot)
        if rise > -.6 and hot > .02: c.save(); c.rectangle(-9, HZ + .10, 18, 12); c.clip(); disc(c, sun, Y, .52, "#FFFBE6", hot); c.restore()
    for j in range(26):                        # ground mist and thistledown, faster the higher up
        u = U[j]; h = u[0] ** .8; sp = wind * (.12 + 1.1 * h * h) * 2.2; x = (u[1] * 18 + sp * t) % 18 - 9; y = HZ + .25 + 6 * h + .10 * np.sin(1.1 * t + 9 * u[2]); L = .18 + 1.5 * h * wind
        line(c, [(x - L * .5, y), (x, y + .03 * np.sin(t + j)), (x + L * .5, y + .01)], .022, "#FFF8E6", .34 + .25 * h)
    for j in range(5): x = (U[j][3] * 20 + .13 * t * (1 + j % 2)) % 20 - 10; c.save(); c.translate(x, HZ + .02 - .10 * j); c.scale(3.2, .16); glow(c, 0, 0, 1, "#FFF6E4", .42); c.restore()
    for j in range(24): q = U[j][4] ** 1.4; b = max(0, np.sin(2.1 * t + 40 * U[j][5])) ** 6; b > .1 and sparkle(c, U[j][2] * 15 - 7.5, HZ - .1 - 1.4 * q, .05 + .10 * q, b)
    c.restore()
def sparkle(c, x, y, r, a=1., color="#FFFFFF"): [line(c, [(x - r * dx, y - r * dy), (x + r * dx, y + r * dy)], .16 * r + .006, color, a) for dx, dy in ((1, 0), (0, 1))]
def shade(c, a, color="#4A2430"): a > .004 and rect(c, 0, 0, 18, 10, color, a)


# ---------------------------------------------------------------- kites
KC = dict(green=("#5F8B4C", "#8DB56C", "#2F4A2B"), pale=("#FBF1DA", "#FFFFFF", "#8A5A3C"), dark=("#37313A", "#5A505C", "#171217"), grey=("#CDB3A0", "#DCC6B4", "#7E6256"), gold=("#F2B632", "#FFE08A", "#8A5A12"))
def _outline(c, kind):
    c.new_path()
    if kind == "dark": c.move_to(0, .95); c.curve_to(.45, .55, 1.15, .10, 1.55, -.45); c.curve_to(1.0, -.28, .5, -.35, 0, -.72); c.curve_to(-.5, -.35, -1.0, -.28, -1.55, -.45); c.curve_to(-1.15, .10, -.45, .55, 0, .95)
    elif kind == "green": c.arc(0, .18, .80, 0, PI); c.line_to(-.58, -.85); c.curve_to(-.2, -.98, .2, -.98, .58, -.85)
    else: c.move_to(0, 1.05); c.line_to(.78, .22); c.line_to(0, -1.10); c.line_to(-.78, .22)
    c.close_path()
def kite(c, x, y, k, kind, t, turn=0., a=1., square=1., skin=None, tail=1.):
    """(x, y) is the middle. The gold square sits there."""
    if a < .01 or k < .02: return
    body, hi, edge = KC[skin or kind]; c.push_group()
    with at(c, x, y, k, turn + .07 * np.sin(1.7 * t + x)):
        for s, x0, y0 in ([(-1, -.75, -.40), (1, .75, -.40)] if kind == "dark" else [(1, 0, -.95 if kind == "green" else -1.05)]):
            n = 22; pts = [(x0 - .10 * i * .4 + (.03 + .010 * i) * np.sin(.55 * i - 4.2 * t + s), y0 - .115 * i * tail) for i in range(n)]; line(c, pts, .07, edge, .9)
            for i in range(3, n, 5):
                X, Y = pts[i]
                if kind == "pale": [poly(c, [(X, Y), (X + q * .24, Y + .12), (X + q * .24, Y - .12)], body) or line(c, [(X, Y), (X + q * .24, Y + .12), (X + q * .24, Y - .12), (X, Y)], .03, edge) for q in (-1, 1)]
                elif kind == "green": c.set_line_width(.055); ink(c, body); c.new_path(); c.arc(X, Y, .13, 0, 7); c.stroke()
                else: line(c, [(X, Y), (X + .30, Y - .20)], .09, body)
        _outline(c, kind); g = cairo.LinearGradient(-.8, .9, .7, -1.); g.add_color_stop_rgb(0, *rgb(hi)); g.add_color_stop_rgb(.55, *rgb(body)); g.add_color_stop_rgb(1, *mix(body, edge, .35)); c.set_source(g); c.fill_preserve(); ink(c, edge); c.set_line_width(.075); c.stroke()
        line(c, [(0, .85), (0, -.7)], .035, edge, .6); line(c, [(-.7, .2), (.7, .2)] if kind != "dark" else [(-1.3, -.33), (0, .35), (1.3, -.33)], .035, edge, .6)
        if square > .01: gold(c, 0, .12, .40, PI / 4 * (kind != "green"), square)
    c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def gold(c, x, y, w, turn=0., a=1.):
    if a < .01: return
    with at(c, x, y, w, turn): glow(c, 0, 0, 1.3, "#FFE08A", .55 * a); box(c, .04, -.05, 1, 1, .06, "#7A4A10", .5 * a); box(c, 0, 0, 1, 1, .06, "#F2B632", a, "#A86E14", .07); poly(c, [(-.44, .44), (.44, .44), (-.44, -.44)], "#FFDF82", .65 * a)
def string(c, x0, y0, x1, y1, a=.75, sag=.12): n = 14; line(c, [(lerp(x0, x1, u), lerp(y0, y1, u) - sag * 4 * u * (1 - u) * abs(x1 - x0 + .5)) for u in np.linspace(0, 1, n)], .022, "#5A3A34", a)
def ribbon(c, pts, kind, w=.15, a=1.):
    """The path a kite has flown."""
    pts = [(x, min(y, 5.2)) for x, y in pts]; b, hi, e = KC[kind]; line(c, pts, w + .07, e, a * .75); line(c, pts, w, b, a); line(c, [(x - .012, y + .22 * w) for x, y in pts], w * .28, hi, .8 * a)
class View:
    """Minute and height to a place in the frame."""
    def __init__(self, x0=-5.4, dx=1.12, y0=-2.75, s=1.): self.x0, self.dx, self.y0, self.s = x0, dx, y0, s
    def x(self, t): return self.x0 + self.dx * t
    def y(self, h): return self.y0 + self.s * h
    def path(self, f, t, n=150, t0=0.):
        out = []
        for u in np.linspace(t0, max(t, t0 + .001), n):
            h = f(u); out.append((self.x(u), self.y(min(h, 60))))
            if self.y(h) > 5: break
        return out
def flown(c, V, name, t, clock, k=.55, w=.15, a=1., skin=None, ghost=1.):
    """The ribbon and its kite at minute t."""
    p = POW[name]; pts = V.path(lambda u: high(p, u), t); ribbon(c, pts, skin or name, w, a * ghost); x, y = pts[-1]; y < 5 and kite(c, x, y, k, name, clock, -.12, a, skin=None if skin in (None, "gold") else skin, tail=.7); return x, y


# ---------------------------------------------------------------- people, seen small, in the field
KIDS = [dict(coat="#C9713F", hat="#F0D9A8", scarf="#5F7F55", skin="#F2C49C", trousers="#5A3B34"), dict(coat="#7E9468", hat="#C9713F", scarf="#F3E3BE", skin="#9A6646", trousers="#4A3230"), dict(coat="#8A5566", hat="#E9B45C", scarf="#F3E3BE", skin="#EDBB92", trousers="#4A3437")]
MAKER = dict(coat="#6E7F5E", hat="#C99A6A", scarf="#D98B5F", skin="#EBC0A0", trousers="#6A4A40", old=1)
def child(c, x, y, k, t, who, hand=(.55, 1.35), walk=0., look=1, breath=1., a=1., other=(.32, .62)):
    """Standing on (x, y), 1.75 high at k = 1. hand: where the raised hand is, measured from the feet."""
    if a < .01: return
    w = who; old = w.get("old"); s = look; c.push_group()
    c.save(); c.translate(x - 1.3 * k, y - .05); c.scale(1.9 * k, .13 * k); glow(c, 0, 0, 1.2, "#5A2F34", .75); c.restore()
    with at(c, x, y, k):
        for q in (-1, 1): f = walk * np.sin(6 * t + (q > 0) * PI); line(c, [(q * .10, .55), (q * .11 + .22 * f, .10)], .17, w["trousers"]); box(c, q * .11 + .22 * f + .05 * s, .06, .27, .14, .06, "#3A2422")
        dark_ = mix(w["coat"], "#3A1E24", .28); line(c, [(-.18 * s, 1.0), (-.25 * s, .8), (other[0] * s, other[1])], .15, dark_)
        c.new_path(); c.move_to(-.17, 1.13); c.curve_to(-.27, .95, -.30, .7, -.34, .40 - .12 * bool(old)); c.line_to(.34, .40 - .12 * bool(old)); c.curve_to(.30, .7, .27, .95, .17, 1.13); c.close_path(); ink(c, w["coat"]); c.fill(); line(c, [(.02, 1.05), (.02, .42)], .02, dark_)
        [disc(c, .07, .55 + .16 * i, .022, "#F6E3BE") for i in range(3)]
        ex, ey = (.16 * s + hand[0]) / 2 + .06, (1.03 + hand[1]) / 2 - .09; line(c, [(.16 * s, 1.02), (ex, ey), hand], .15, mix(w["coat"], "#FFFFFF", .08)); disc(c, *hand, .075, w["skin"])
        hx, hy = .02 * s, 1.40; disc(c, hx, hy, .235, w["skin"]); disc(c, hx + .13 * s, hy - .06, .05, "#E8745A", .4)
        if old: disc(c, hx - .16 * s, hy + .06, .14, "#E9DED0"); disc(c, hx - .24 * s, hy + .16, .10, "#E9DED0")
        c.new_path(); c.arc(hx, hy + .06, .25, -.08, PI + .08); c.close_path(); ink(c, w["hat"]); c.fill(); box(c, hx, hy + .08, .54, .10, .05, mix(w["hat"], "#FFFFFF", .25)); disc(c, hx, hy + .33, .07, mix(w["hat"], "#FFFFFF", .35))
        bl = (t * .29 + x) % 1 > .04; [disc(c, hx + (.03 + q) * s, hy - .01, .026 if bl else .008, "#2B1A20") for q in (.02, .14)]; line(c, [(hx + .06 * s, hy - .115), (hx + .11 * s, hy - .13), (hx + .16 * s, hy - .11)], .02, "#8A3E30")
        box(c, 0, 1.15, .40, .13, .06, w["scarf"]); fl = [(-.16 * s - .10 * i, 1.13 - .03 * i + .05 * np.sin(5 * t - i)) for i in range(5)]; line(c, fl, .10, w["scarf"])
        for i in range(3):
            u = (t * .42 + i * .33 + .13 * x) % 1; breath and disc(c, hx + s * (.26 + .55 * u), hy - .08 + .20 * u, .05 + .13 * u, "#FFFFFF", .42 * (1 - u) * breath * ease(0, .1, u))
    c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def bale(c, x, y, k, w=None, a=1., hot=0.):
    """A round frosted bale, end on, with the minute on it."""
    if a < .01: return
    c.save(); c.translate(x - .5 * k, y - .30 * k); c.scale(1.2 * k, .12 * k); glow(c, 0, 0, 1, "#5A2F34", .8 * a); c.restore(); disc(c, x, y, .34 * k, mix("#B9854A", LAMP, hot), a); disc(c, x, y, .29 * k, mix("#E2B674", "#FFE3A0", hot), a)
    for r in (.10, .17, .24): c.new_path(); c.arc(x, y, r * k, .3 * r * 9, .3 * r * 9 + 5.2); ink(c, "#B07C42", .55 * a); c.set_line_width(.02 * k); c.stroke()
    c.new_path(); c.arc(x, y, .315 * k, .35, PI - .35); ink(c, "#FFFFFF", .85 * a); c.set_line_width(.06 * k); c.stroke()
    if w: disc(c, x, y, .265 * k, "#F8E4B8", .95 * a); w.draw(c, x, y, .92 * k, a, room=.50 * k)
NUM = [Word(str(i), 46, "#4A2A22") for i in range(0, 31)]
def bales(c, V, n=10, k=.8, a=1., y=-3.05, step=1, hot=None): [bale(c, V.x(i), y, k, NUM[i], a, 0 if hot is None else clip(1 - abs(hot - i) * 1.5)) for i in range(step, n + 1, step)]


# ---------------------------------------------------------------- the barn
WOOD = ["#7A4A34", "#8A563A", "#6E4230", "#95613F", "#81503A"]
def _wood(c, x0, x1, y0, y1, seed, tone=0., wide=.95):
    r = np.random.default_rng(seed); x = x0
    while x < x1:
        w = wide * r.uniform(.8, 1.25); k = mix(WOOD[r.integers(5)], "#3A1E22", tone); rect(c, x + w / 2, (y0 + y1) / 2, w, y1 - y0, k)
        for _ in range(16): q = x + w * r.random(); y = r.uniform(y0, y1); L = r.uniform(.4, 2.2); line(c, [(q, y), (q + r.normal(0, .03), min(y1, y + L / 2)), (q, min(y1, y + L))], r.uniform(.008, .022), mix(k, ("#2E161A", "#E9AE72")[r.integers(2)], .35), .5)
        r.random() < .5 and [disc(c, x + w * r.uniform(.3, .7), r.uniform(y0, y1), .07, mix(k, "#2E161A", .45))]; line(c, [(x, y0), (x, y1)], .045, "#2E161A", .8); line(c, [(x + .04, y0), (x + .04, y1)], .015, "#E9AE72", .3); [disc(c, x + .14, y, .03, "#3A2226") for y in (y0 + .4, y1 - .4)]; x += w
def _barn(k, window=True):
    def draw(c):
        _wood(c, -8.4, 8.4, -4.8, 4.8, 3)
        if window:
            c.save(); c.rectangle(3.2, -.9, 3.6, 3.9); c.clip(); c.translate(4.6, 2.1); c.scale(.62, .62); _field(k)(c); c.restore()
            [line(c, p, .26, "#4E2C26") for p in ([(3.2, -.9), (6.8, -.9), (6.8, 3), (3.2, 3), (3.2, -.9)], )]; line(c, [(5, -.9), (5, 3)], .12, "#4E2C26"); line(c, [(3.2, 1.05), (6.8, 1.05)], .12, "#4E2C26")
            r = np.random.default_rng(8)
            for _ in range(90): s = r.integers(4); X, Y = (3.35, 4.93, 5.07, 6.65)[s], (r.uniform(-.75, .0) if r.random() < .6 else r.uniform(1.15, 1.6)); disc(c, X + r.normal(0, .12), Y, r.uniform(.02, .10), "#FFFFFF", .35)
            box(c, 5, -1.08, 4.2, .20, .05, "#6E4230"); rect(c, 5, -.96, 4.1, .05, "#FFFFFF", .5)
        rect(c, 0, 3.72, 17, .75, "#4A2A26"); rect(c, 0, 3.38, 17, .05, "#C98A54", .5)
        for x in (-6.9, 2.3): rect(c, x, 0, .55, 9.6, "#54302A"); rect(c, x - .26, 0, .04, 9.6, "#C98A54", .5)
    return draw
def _bench(c):
    r = np.random.default_rng(4); rect(c, 0, -3.35, 17, 1.9, "#A86E42"); rect(c, 0, -2.42, 17, .10, "#E3AE72")
    for _ in range(110): x, y = r.uniform(-8.4, 8), r.uniform(-4.2, -2.55); line(c, [(x, y), (x + r.uniform(.4, 2.4), y + r.normal(0, .02))], r.uniform(.01, .03), ("#7A4A2E", "#D79C62")[r.integers(2)], .45)
BENCH = _bench
def lamp(c, x, y, t, k=1., on=1.):
    f = on * (1 + .05 * np.sin(9 * t) + .03 * np.sin(23 * t)); glow(c, x, y, 6.5 * k, "#FFB45A", .42 * f); glow(c, x, y, 2.2 * k, "#FFE3A0", .75 * f); line(c, [(x, y + .75 * k), (x, 5)], .035, "#2E1A1C"); box(c, x, y + .58 * k, .5 * k, .22 * k, .06, "#5A3A2E"); box(c, x, y, .62 * k, 1.0 * k, .2 * k, "#FFE9B0", .55, "#5A3A2E", .06 * k); box(c, x, y - .56 * k, .72 * k, .22 * k, .06, "#5A3A2E")
    c.save(); c.translate(x, y - .1 * k); c.scale(.13 * k, (.30 + .03 * np.sin(11 * t)) * k); disc(c, 0, 0, 1, "#FFF6D6", on); c.restore()
def barn(m, c, day=0., table=True, window=True, zoom=1., px=0., py=0., lit=1., at_=(-5.6, 2.35), dim=0.):
    """Inside the barn. day 0..2 is what the window shows, lit is the lamp."""
    t = m.time; day = clip(day, 0, 2); i = min(int(day), 1); f = day - i; c.save(); c.translate(px, py); c.scale(zoom, zoom); n = "w" * window; lay(m, c, still(m, f"barn{n}{i}", _barn(i, window))); f > .004 and window and lay(m, c, still(m, f"barn{n}{i + 1}", _barn(i + 1, window)), f)
    table and lay(m, c, still(m, "bench", _bench))
    if window: poly(c, [(3.2, 3), (6.8, 3), (2.6 - day, -4.7), (-3.2 - day, -4.7)], "#FFE3A0", .07 + .10 * day)
    for j in range(20): u = U[j]; disc(c, (u[0] * 15 + .08 * t * (1 + u[2])) % 15 - 7.5, (u[1] * 7 + .12 * t * u[3]) % 7 - 3.2, .018 + .02 * u[4], "#FFE9B8", .45 * (.5 + .5 * np.sin(t + 9 * u[5])))
    shade(c, dim); at_ and lamp(c, *at_, t, 1, lit); c.restore()


# ---------------------------------------------------------------- paper
def sheet(c, x, y, w, h, turn=0., a=1., tone="#FBEFD6", pin=True, seed=0):
    """A sheet of paper with a shadow. Use `with at(...)` for what's on it."""
    if a < .01: return
    with at(c, x, y, 1, turn): box(c, .10, -.13, w, h, .06, "#2A1218", .38 * a); box(c, 0, 0, w, h, .05, tone, a); fade(c, 0, 0, w - .06, h - .06, [(0, "#FFFFFF", .25 * a), (.6, tone, 0), (1, "#C98A54", .16 * a)]); pin and disc(c, 0, h / 2 - .16, .085, BRASS, a)
def note(c, w, x, y, k=1., a=1., turn=0., tone="#FBEFD6", pad=.75, pin=False, high_=None):
    """One or more lines on a slip that fits them."""
    ws = w if isinstance(w, (list, tuple)) else [w]; W, g = max(q.w for q in ws) + pad, 1.62 * max(q.cap for q in ws); Hh = g * len(ws) + .30
    if a < .01: return
    with at(c, x, y, k, turn): sheet(c, 0, 0, W, Hh, 0, a, tone, pin); [q.draw(c, 0, ((len(ws) - 1) / 2 - i) * g, 1, a) for i, q in enumerate(ws)]
def hand(c, x, y, k=1., turn=0., skin="#EBC0A0", sleeve="#6E7F5E", tool=None, a=1.):
    """A hand that comes in from below right, (x, y) is the fingertip or the point of the pencil."""
    if a < .01: return
    with at(c, x, y, k, turn):
        if tool == "pencil": line(c, [(.10, .10), (.95, .95)], .13, "#D98B3F", a); line(c, [(0, 0), (.10, .10)], .06, "#3A2422", a); line(c, [(.95, .95), (1.02, 1.02)], .13, "#C98A7E", a)
        ox, oy = (.42, .30) if tool == "pencil" else (.08, -.06); line(c, [(ox + 1.05, oy - .75), (ox + 2.9, oy - 2.4)], .78, sleeve, a); line(c, [(ox + .72, oy - .48), (ox + 1.05, oy - .75)], .56, skin, a); disc(c, ox + .62, oy - .38, .37, skin, a)
        for i, (dx, dy) in enumerate(((.0, .0), (.12, -.16), (.24, -.31))): line(c, [(ox + .55 + .05 * i, oy - .28 - .08 * i), (ox + dx + .05, oy + dy - .04)], .17, mix(skin, "#C98A6A", .10 * i), a)
        line(c, [(ox + .50, oy - .55), (ox + .12, oy - .22)], .18, mix(skin, "#FFFFFF", .12), a)
def bellows(c, x, y, k, t, puff=1., speed=3.):
    """A smith's bellows, blowing to the right from (x, y)."""
    q = .5 + .5 * np.sin(speed * t); o = .25 + .75 * q
    with at(c, x, y, k):
        poly(c, [(0, .12), (-2.6, .25 + .85 * o), (-2.6, -.75), (0, -.12)], "#6A3A2C")
        for i in range(1, 6): u = i / 6; line(c, [(-2.6 * u, .12 + (.13 + .85 * o) * u - .10), (-2.6 * u - .10, -.2 * u), (-2.6 * u, -.12 - .63 * u + .08)], .05, "#C98A54" if i % 2 else "#4A2622")
        line(c, [(0, .12), (-3.4, .25 + 1.10 * o)], .20, "#B87A48"); line(c, [(0, -.12), (-3.4, -.90)], .20, "#A0683E"); poly(c, [(-.3, .20), (.75, .07), (.75, -.07), (-.3, -.20)], BRASS)
    for i in range(7):
        u = (t * .8 + i / 7) % 1; b = puff * (1 - q) * np.sin(PI * u); line(c, [(x + k * (.8 + 3.2 * u), y + k * (i - 3) * .16 * (.4 + u)), (x + k * (1.4 + 3.4 * u), y + k * (i - 3) * .19 * (.4 + u))], .035, "#FFF6E0", .7 * b)
def gauge(c, x, y, r, v, a=1.):
    """A brass dial, v from 0 to 1. Bare pointer, no scale numbers."""
    if a < .01: return
    disc(c, x + .06, y - .09, r * 1.05, "#2A1218", .4 * a); disc(c, x, y, r * 1.05, "#A8742E", a); disc(c, x, y, r * .95, "#FBF1DA", a)
    for i in range(11): u = PI * (1.2 - 1.4 * i / 10); line(c, [(x + r * .74 * np.cos(u), y + r * .74 * np.sin(u)), (x + r * .86 * np.cos(u), y + r * .86 * np.sin(u))], .035, "#6A4A3A", a)
    u = PI * (1.2 - 1.4 * clip(v)); line(c, [(x, y), (x + r * .68 * np.cos(u), y + r * .68 * np.sin(u))], .07 * r + .02, "#4A2A22", a); disc(c, x, y, .10 * r, "#8A5A24", a)
def program(c, x, y, k=1., v=0, hot=0., a=1., turn=0.):
    """A pattern sheet whose lines are a program; v changes two of the lines."""
    with at(c, x, y, k, turn):
        sheet(c, 0, 0, 4.2, 3.7, 0, a); r = np.random.default_rng(3)
        for i in range(8):
            n, ind = r.integers(2, 5), (0, .4, .8, .8, .4, .8, .4, 0)[i]; Y = 1.32 - .38 * i; X = -1.75 + ind; ch = i in (2, 5); g = np.random.default_rng(int(v) * 10 + i) if ch else r; hot > .01 and ch and box(c, .1, Y, 3.7, .32, .08, LAMP, .75 * hot * a)
            for j in range(n):
                L = g.uniform(.25, .85)
                if X + L < 1.8: line(c, [(X + .07, Y), (X + L, Y)], .13, ("#5F7F55", "#8A5566", "#B06A3A", "#7A5A4A")[(i + j) % 4], a); X += L + .20
TITLE = [Word("When AI Does", 124, "#4A242C"), Word("AI Research", 124, "#4A242C")]; NXT = [Word("Next", 56, "#8A4A2E"), Word("Proofs, Molecules, Robots", 92, "#4A242C")]
LAB = lambda s, z=46, col=CREAM: Word(s, z, col)
QUOTE = [Word(q, 60, "#F6E7CC") for q in ("“Now only bottlenecked", "on ideas & compute,", "no longer bottlenecked", "on code.”")]
GUST_NOTE = "METR, 5 November 2026"



# ---------------------------------------------------------------- the patchwork, the slates, the wide view
PCOL = ["#C9713F", "#7E9468", "#E3B071", "#8A5566", "#EBD5AE", "#A8562F", "#5F7F55", "#D9A08A"]
CHALK = [Word(str(i), 44, "#F3E6D2") for i in range(10)]
def patchwork(c, x, y, s, t, lit=-1., off=0., last=0., gap=True, a=1.):
    """8 x 8 paper squares, s wide each. off: the 15 squares outside 7 x 7 fly away. last: the forty-ninth turns gold (0 to 1) and leaves its gap (above 1)."""
    box(c, x + .1, y - .14, 8 * s + .5, 8 * s + .5, .1, "#2A1218", .4 * a); box(c, x, y, 8 * s + .5, 8 * s + .5, .1, "#4E2C26", a, "#B87A48", .06)
    for i in range(64):
        q, p = divmod(i, 8); out = q == 7 or p == 7; X, Y = x + (p - 3.5) * s, y - (q - 3.5) * s; u = U[i]; tone = mix(PCOL[int(u[0] * 8)], "#FFF6E0", .12 * u[1])
        if i == 54 and last > .01:
            last <= 1 and gold(c, X, Y, s * .94, .10 * np.sin(9 * t) * last, a); box(c, X, Y, s * .92, s * .92, .04, None, a, "#F2B632", .03); continue
        f = clip(off * 1.6 - .6 * u[2]) if out else 0.; g = f * f
        if f >= 1: continue
        with at(c, X - 9 * g * (.6 + u[3]) + .3 * f * np.sin(8 * f + i), Y + 3.4 * g * (u[4] - .2), 1, 5 * g * (u[5] - .5) + .03 * np.sin(1.8 * t + i)):
            h = clip(1 - abs(lit - i) / 3.) if lit >= 0 else 0; box(c, .03, -.04, s * .92, s * .92, .04, "#2A1218", .35 * a); box(c, 0, 0, s * .92, s * .92, .04, mix(tone, "#FFEFB8", .75 * h), a); line(c, [(-.38 * s, .38 * s), (.38 * s, .38 * s)], .02, "#FFFFFF", .35 * a); line(c, [(-.40 * s, -.36 * s), (.40 * s, -.36 * s)], .014, "#4A2422", .3 * a)
def slate(c, x, y, s, t, seed=0, hot=-1, a=1.):
    """A slate with 4 x 4 chalk numbers."""
    r = np.random.default_rng(seed); box(c, x + .08, y - .12, 4 * s + .55, 4 * s + .55, .12, "#2A1218", .4 * a); box(c, x, y, 4 * s + .5, 4 * s + .5, .12, "#A06A40", a); box(c, x, y, 4 * s + .16, 4 * s + .16, .05, "#43393A", a)
    for i in range(16): q, p = divmod(i, 4); X, Y = x + (p - 1.5) * s, y - (q - 1.5) * s; hot == i and box(c, X, Y, s * .92, s * .92, .06, LAMP, .85 * a); CHALK[r.integers(1, 10)].draw(c, X, Y, s * 1.35, a, "#4A2A22" if hot == i else None)
def three(c, V, t, clock, k=.6, w=.16, a=1., runaway=0., **q):
    """All three ribbons up to minute t."""
    for n in ("green", "pale", "dark"): flown(c, V, n, min(t, 9.985) if n == "dark" else t, clock, k, w, a, skin="gold" if n == "dark" and runaway > .5 else None)
def climb(V, t, wind=1.):
    """The knotted kite on the ladder: V.y is given doublings, not heights."""
    return [(V.x(u), V.y(np.log2(stairs(u, wind)))) for u in np.linspace(0, max(t, .01), 420)]
def signpost(c, w, x, y0, y, a=1., k=1., turn=0.):
    """Words on a wooden board, on a post that stands at y0."""
    if a < .01: return
    line(c, [(x, y0), (x, y)], .16, "#6E4230", a); line(c, [(x - .05, y0), (x - .05, y)], .03, "#C98A54", a)
    with at(c, x, y, k, turn): box(c, .05, -.08, w.w + .8, w.cap + .72, .10, "#3A1E22", .4 * a); box(c, 0, 0, w.w + .8, w.cap + .72, .10, "#9A6440", a, "#5E3828", .05); line(c, [(-w.w / 2 - .3, w.cap / 2 + .26), (w.w / 2 + .3, w.cap / 2 + .26)], .035, "#FFFFFF", .75 * a); w.draw(c, 0, 0, 1, a, CREAM)
def arrow(c, x0, y0, x1, y1, w, color, a=1.):
    if a < .01: return
    d = np.hypot(x1 - x0, y1 - y0) + 1e-6; ux, uy = (x1 - x0) / d, (y1 - y0) / d; h = min(2.6 * w, .6 * d); line(c, [(x0, y0), (x1 - ux * h, y1 - uy * h)], w, color, a); poly(c, [(x1, y1), (x1 - ux * h - uy * h * .75, y1 - uy * h + ux * h * .75), (x1 - ux * h + uy * h * .75, y1 - uy * h - ux * h * .75)], color, a)
def tick(c, x, y, k, f, color="#5F8B4C", w=.20):
    if f > .01: P = [(-.45, 0), (-.12, -.36), (.55, .45)]; n = f * 2; line(c, [(x + k * a, y + k * b) for a, b in ([P[0], (lerp(P[0][0], P[1][0], min(n, 1)), lerp(P[0][1], P[1][1], min(n, 1)))] + ([(lerp(P[1][0], P[2][0], n - 1), lerp(P[1][1], P[2][1], n - 1))] if n > 1 else []))], w * k, color)
def gust(t, i): return .62 * np.sin(1.9 * t + 2.1 * i) + .38 * np.sin(3.3 * t + 4.7 * i + 1)
