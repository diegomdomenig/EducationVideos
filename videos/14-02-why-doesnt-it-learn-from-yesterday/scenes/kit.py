"""Pieces shared by the scenes of 14.2. The clock, `Painted`, `Word`, the strokes and the people come from 12.4's kit.

    ground      the heath in flower, from the ground: windmill, birches, broom, cloud shadows. dusk: 0 is noon, 1 the last light
    themap      the same heath from the mill's gallery, flat as a page. Two paths, the donkey's walk (data/two_paths.json), the cloud bank that hides the crossing
    wall, loft  the foot of the mill with its green door, and the room with the cogwheel
    donkey      where it stands is the model
Gold is only the crossing and the one open bud, red is only an error, white bars are shares. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import cairo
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
# ---------------------------------------------------------------- the clock: a scene is one picture that knows the time
LAB = [1.]          # how visible the labels of the shot being painted are, so that two texts never cross
class Film(S):
    """SHOTS = [(second, paint)], where paint(m, c, t) draws a whole frame at second t of the scene. Each shot comes up over the one before it."""
    SHOTS, END, FADE = [], 1., .5
    def construct(self):
        P = Painted(lambda m, c, v: film(m, c, m.time, self.SHOTS, self.FADE)); P.time = 0.; self.add(P); self.until(self.END); print("animations:", self.renderer.num_plays)
def film(m, c, t, shots, f=.5):
    n = max([i for i, s in enumerate(shots) if t >= s[0]] or [0]); a = (t - shots[n][0]) / f if n else 1.
    if a >= 1: LAB[0] = 1.; shots[n][1](m, c, t); return
    LAB[0] = clip(1 - a / .4); shots[n - 1][1](m, c, t); LAB[0] = clip((a - .6) / .4); c.push_group(); shots[n][1](m, c, t); c.pop_group_to_source(); c.paint_with_alpha(a * a * (3 - 2 * a)); LAB[0] = 1.
def clock(sid, T):
    """when("b1", "clay", d=.2): the second at which that word is spoken."""
    q = S.__new__(S); q.T, q.sid = T, sid; return lambda line, word=None, nth=1, d=0.: S.t(q, line, word, nth, d)
def cam(c, x=0., y=0., z=1.): c.scale(z, z); c.translate(-x, -y)
def foot(c, w, right=False, a=1., y=-3.62):
    """A tag (left) or a source (right) in the corner."""
    a *= LAB[0]
    if a < .01: return
    W_, x = w.w + .34, 6.72 * (1 if right else -1); x -= (1 if right else -1) * W_ / 2; box(c, x, y, W_, .50, .08, NIGHT, .82 * a); w.draw(c, x, y, a=a)
def lab(c, w, x, y, a=1., k=1., color=None): sign(c, w, x, y, a * LAB[0], k, color)
_small = {}
def T_(s, size=30, color=SOFT, weight="MEDIUM"): return Word(s, size, color, weight)
ILL = T_("illustration")


# ---------------------------------------------------------------- the heath in flower
HEATHER = ["#D9869A", "#C4688A", "#A9527C", "#7E3F66", "#B8603F", "#CF8456", "#8C8A48", "#66713F", "#E7A7AE", "#DDBE82"]
_G = np.random.default_rng(5).random((24, 40))
def patch(x, y):
    """Slowly changing noise, 0 to 1, so that the flowers grow in drifts."""
    i, j = int(np.floor(x)) % 39, int(np.floor(y)) % 23; u, v = x - np.floor(x), y - np.floor(y); u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v); return (_G[j, i] * (1 - u) + _G[j, i + 1] * u) * (1 - v) + (_G[j + 1, i] * (1 - u) + _G[j + 1, i + 1] * u) * v
def bloom(c, x, y, r, col, rng):
    """One tuft: a dark foot, the flowers, and light on top."""
    k = rgb(col); disc(c, x + .2 * r, y - .45 * r, r, k * .62, .8); [disc(c, x + r * dx, y + r * dy, r * q, k * b) for dx, dy, q, b in ((-.5, -.1, .62, .9), (.5, -.05, .6, .95), (0, .25, .66, 1.))]; disc(c, x - .15 * r, y + .5 * r, r * .30, np.clip(k * 1.25 + .06, 0, 1), .9)
def drift(x, y, rng):
    p = patch(x, y); return HEATHER[int(clip(np.floor(p * 10 + rng.normal(0, 1.1)), 0, 9))]
def heather(c, seed, x0, x1, top, y1, r0, r1, rows, dens=1., haze=0., fog="#F3D3BE"):
    """Rows of tufts from the ridge top(x) down to y1, small and pale far away, large near by."""
    rng = np.random.default_rng(seed)
    for i in range(rows):
        f = i / max(rows - 1, 1); r = lerp(r0, r1, f ** 1.5); n = int((x1 - x0) / r * .72 * dens)
        for x in np.sort(rng.uniform(x0, x1, n)):
            y = lerp(top(x), y1, f ** 1.35) + rng.normal(0, .35 * r); z = lerp(2.4, .7, f); bloom(c, x, y, r * rng.uniform(.75, 1.2), mix(drift(x * z * .35 + 7 * seed, f * 5 + seed, rng), fog, haze * (1 - f)), rng)
RIDGE = lambda x: .55 + .22 * np.sin(.45 * x + 1) + .10 * np.sin(1.1 * x)
FAR = lambda x: 1.15 + .30 * np.sin(.33 * x + 2.2) + .10 * np.sin(.9 * x)
def _sky(c, dusk):
    fade(c, 0, 0, 17, 10, [(0, "#F4B98C", 1), (.35, "#FBD9AE", 1), (.62, "#FFF0D2", 1), (1, "#FFE9C8", 1)] if not dusk else [(0, "#6E3A63", 1), (.28, "#B9576C", 1), (.50, "#F09468", 1), (.62, "#FFCB8C", 1), (1, "#FFD9A0", 1)])
def _far(c):
    for k, (q, col) in enumerate(((.55, "#E9B7A2"), (.25, "#D99BA0"))): ink(c, col); c.move_to(-9, -5); [c.line_to(x, FAR(x + 5 * k) + q) for x in np.linspace(-9, 9, 90)]; c.line_to(9, -5); c.fill()
    ink(c, "#C98494"); c.move_to(-9, -5); [c.line_to(x, FAR(x)) for x in np.linspace(-9, 9, 90)]; c.line_to(9, -5); c.fill(); heather(c, 3, -8.6, 8.6, FAR, .2, .035, .09, 12, .8, .55)
def _near(c):
    ink(c, "#8A4560"); c.move_to(-9, -5); [c.line_to(x, RIDGE(x)) for x in np.linspace(-9, 9, 90)]; c.line_to(9, -5); c.fill(); heather(c, 8, -8.6, 8.6, RIDGE, -4.7, .06, .26, 26, 1.05, .30)
def _track(c):
    """A patch of short grass where the donkey stands."""
    for i, (w, h, col) in enumerate(((7.6, 1.30, "#7D8146"), (7.2, 1.12, "#A5A35A"), (6.6, .86, "#C4B86E"))): c.save(); c.translate(0, -2.35); c.scale(w, h); disc(c, 0, 0, 1, col); c.restore()
    rng = np.random.default_rng(4); [line(c, [(x, y), (x + rng.normal(0, .04), y + rng.uniform(.08, .2))], .025, ("#7D8146", "#E0D58C", "#8F9550")[rng.integers(3)], .8) for x, y in ((6.4 * np.sqrt(rng.random()) * np.cos(u), -2.4 + .85 * np.sqrt(rng.random()) * np.sin(u)) for u in rng.uniform(0, TAU, 900))]
    heather(c, 21, -8.6, 8.6, lambda x: -3.55 - .15 * np.cos(.45 * x), -4.6, .20, .30, 4, 1.)
def _cloud(c, seed, w=3.2, h=.8, n=26, tone="#FFFBF0", under="#F2C6A4"):
    rng = np.random.default_rng(seed); P = [(w * (rng.random() ** .8) * rng.choice((-1, 1)) * .8, h * rng.random(), h * rng.uniform(.45, .95)) for _ in range(n)]
    P = [(x, y * (1 - abs(x) / w), r * (1.1 - .6 * abs(x) / w)) for x, y, r in P]; [disc(c, x + .06, y - .16, r, under) for x, y, r in P]; [disc(c, x, y, r, mix(tone, under, .10 * rng.random())) for x, y, r in P]
def clouds(m, c, t, a=1., y=2.6):
    for i, (x, dy, k, v) in enumerate(((-4.5, .35, .62, .10), (2.2, .75, .48, .07), (7.5, .1, .72, .13))): X = (x + v * t + 11) % 22 - 11; c.save(); c.translate(X, y + dy); c.scale(k, k * .8); lay(m, c, still(m, f"cl{i}", lambda c, i=i: _cloud(c, 30 + i), 1.), .85 * a); c.restore()
def birch(c, x, y, k, t, seed=0, tone=("#C9B24E", "#A8A24A", "#E3CC74")):
    rng = np.random.default_rng(seed); sw = .025 * np.sin(.9 * t + seed)
    with at(c, x, y, k, sw * .4):
        poly(c, [(-.13, 0), (.13, 0), (.05, 3.4), (-.05, 3.4)], "#F7EFE4"); poly(c, [(.03, 0), (.13, 0), (.05, 3.4), (.0, 3.4)], "#D8C6B6"); [line(c, [(-.09 + .05 * rng.random(), h), (.02 + .05 * rng.random(), h + .03)], .045, "#4A3238") for h in np.linspace(.3, 3., 9)]
        for i in range(8): h = 1.5 + .28 * i; s = (-1) ** i; line(c, [(0, h), (s * (.95 - .08 * i), h + .55)], .04, "#CDB8A8")
        for i in range(46): u, r = rng.uniform(0, TAU), rng.random() ** .5; X, Y = 1.05 * r * np.cos(u) * (1.1 - .1 * i / 46), 2.95 + 1.35 * r * np.sin(u); X += (sw + .02 * np.sin(1.7 * t + i)) * (Y - 1); disc(c, X, Y, .17 + .13 * rng.random(), tone[(i // 16) % 3 if i < 40 else 2], .92)
def broom(c, x, y, k, t, seed=0):
    rng = np.random.default_rng(seed + 50)
    with at(c, x, y, k, .02 * np.sin(1.1 * t + seed)):
        for i in range(17): u = lerp(-1.0, 1.0, i / 16); L = rng.uniform(1., 1.6); p = [(0, 0), (.5 * L * np.sin(u), .6 * L * np.cos(u)), (L * np.sin(u) * 1.05, L * np.cos(u) * .92)]; line(c, p, .05, "#6F7D3E"); [disc(c, lerp(p[1][0], p[2][0], q), lerp(p[1][1], p[2][1], q), .085, ("#F3E9A0", "#E9DA7C")[j % 2]) for j, q in enumerate((-.2, .15, .45, .75, 1.))]
def sails(c, x, y, k, t, turn=.42, a=1., tone="#FBF2E0"):
    for i in range(4):
        with at(c, x, y, k, -turn * t + i * PI / 2):
            line(c, [(0, 0), (0, 3.1)], .10, "#5B3A30", a); box(c, .30, 1.85, .52, 2.35, .03, tone, .92 * a); [line(c, [(.03, h), (.56, h)], .03, "#9A6E52", a) for h in np.linspace(.72, 2.98, 8)]; line(c, [(.30, .70), (.30, 3.02)], .03, "#9A6E52", a); line(c, [(.56, .70), (.56, 3.02)], .04, "#7A4E3C", a)
    disc(c, x, y, .17 * k, "#5B3A30", a); disc(c, x - .03 * k, y + .03 * k, .08 * k, BRASS, a)
def mill(c, x, y, k, t, lamp=0., turn=.42):
    """The old windmill, its foot at (x, y), 5 high, with a gallery half way up."""
    with at(c, x, y, k):
        for q, col in ((0, "#F6E8D2"), (1, "#E3C8AC")): poly(c, [(-1.15 + 1.35 * q, 0), (1.15, 0), (.68, 4.0), (-.68 + 1.0 * q, 4.0)], col)
        rng = np.random.default_rng(2); [line(c, [(X, Y), (X + .22, Y)], .035, "#D2AF92", .8) for X, Y in zip(rng.uniform(-.85, .65, 46), rng.uniform(.1, 3.8, 46))]
        fillbez(c, [(-.82, 3.95), (-.8, 4.9), (-.3, 5.25), (.05, 5.25), (.5, 5.25), (.85, 4.8), (.82, 3.95), (.4, 3.85), (-.4, 3.85), (-.82, 3.95)], "#A5533F"); fillbez(c, [(.1, 3.9), (.35, 4.6), (.3, 5.1), (.05, 5.25), (.5, 5.25), (.85, 4.8), (.82, 3.95), (.6, 3.9), (.4, 3.9), (.1, 3.9)], "#85402F")
        for X, Y in ((-.28, 2.95), (.25, 1.15)): box(c, X, Y, .34, .48, .05, mix("#6B4A44", "#FFD98C", lamp), edge="#FFF7E6", ew=.05); lamp > .02 and glow(c, X, Y, 1.0, LAMP, .5 * lamp)
        box(c, -.35, .48, .56, .96, .06, "#4F8466", edge="#FFF7E6", ew=.05); disc(c, -.18, .48, .035, "#F3E3C0")
        [line(c, [(X, 2.0), (X * .82, 1.55)], .06, "#6A4334") for X in (-1.35, -.7, 0, .7, 1.35)]; box(c, 0, 2.02, 3.0, .10, .03, "#7A4E3C"); [line(c, [(X, 2.05), (X, 2.42)], .035, "#7A4E3C") for X in np.linspace(-1.45, 1.45, 13)]; line(c, [(-1.47, 2.42), (1.47, 2.42)], .05, "#8E6048")
        sails(c, -.05, 4.35, .92, t, turn)
def shade(m, c, t, a=.20, dx=0., v=.45):
    """Soft shadows of clouds, wandering over the ground."""
    for i, (x, y, r) in enumerate(((-5, -1.6, 2.6), (1.5, -2.6, 3.0), (7, -.6, 2.4))): X = (x + v * t + 12 + dx) % 24 - 12; c.save(); c.translate(X, y); c.scale(1, .34); glow(c, 0, 0, r * 1.5, "#4A1F45", a * 2.0); c.restore()
def birds(c, t, n=5, x=-3., y=3., col="#7A4A55"):
    for i in range(n): X, Y = (x + .5 * t + .55 * i + 9) % 18 - 9, y + .28 * np.sin(.5 * t + i) - .16 * (i % 3); f = .13 * np.sin(6 * t + i); line(c, [(X - .16, Y + f), (X, Y), (X + .16, Y + f)], .045, col)
def bees(c, t, n=7, y=-2.6, s=0):
    for i in range(n): X, Y = 6.6 * np.sin(.13 * t * (1 + .2 * (i % 3)) + 2.1 * i + s), y + .6 * np.sin(.9 * t + 1.7 * i); disc(c, X, Y, .055, "#4A2E22"); disc(c, X + .03, Y + .01, .035, "#F1CE72"); disc(c, X - .01, Y + .075 + .02 * np.sin(30 * t), .045, "#FFFFFF", .7)
def tint(c, col, a):
    """Lays a colour over everything as light does, by multiplying."""
    if a > .005: c.save(); c.set_operator(cairo.OPERATOR_MULTIPLY); c.set_source_rgba(*mix("#FFFFFF", col, a), 1); c.paint(); c.restore()
def ground(m, c, t, dusk=0., where=4.7, k=.62, x=0., trees=True, track=True, turn=.42):
    """The heath seen from the ground. x moves the view sideways: near things move faster than far ones."""
    lay(m, c, still(m, "sky0", lambda c: _sky(c, 0))); dusk > .01 and lay(m, c, still(m, "sky1", lambda c: _sky(c, 1)), dusk); glow(c, -3.4, 1.9 - .5 * dusk, 4.2, "#FFF6DA", .75); disc(c, -3.4, 1.9 - .5 * dusk, .42, "#FFFBEA", .9); clouds(m, c, t, 1 - .45 * dusk); birds(c, t)
    with at(c, -.05 * x): lay(m, c, still(m, "far", _far))
    if k > 0:
        with at(c, -.10 * x): mill(c, where, .30, k, t, clip(1.4 * dusk - .3), turn)
    if trees:
        with at(c, -.12 * x): birch(c, -6.1, .25, .72, t, 1); birch(c, -5.2, .15, .55, t, 2); birch(c, 1.5, .25, .42, t, 3)
    with at(c, -.18 * x): lay(m, c, still(m, "near", _near)); [broom(c, X, Y, K, t, i) for i, (X, Y, K) in enumerate(((-6.3, -1.4, .75), (6.2, -1.1, .62), (2.9, -.35, .36)))]
    shade(m, c, t); track and lay(m, c, still(m, "track", _track)); tint(c, "#C98AA0", .55 * dusk); bees(c, t)


# ---------------------------------------------------------------- the donkey
FUR, FUR_D, FUR_L, MUZ = "#A08C80", "#75615A", "#C6B4A4", "#F3E6D2"
def donkey(c, x, y, k, t, step=0., gait=0., face=1, ear=0., head=0., hat=True, cloth=None, num=None, talk=0., mood=1., look=0., a=1., wag=1., shadow=True):
    """Seen from the side, its hooves on y, 3.9 high with its ears. step: how far the legs have got. gait: 0 stands, 1 walks. ear: 1 pricked, -1 hanging. head: lowered (1) or raised (-1)."""
    if a < .01: return
    if a < .99: c.push_group()
    c.save(); c.translate(x, y); c.scale(k * face, k)
    if shadow: c.save(); c.translate(0, -.02); c.scale(1.9, .20); glow(c, 0, 0, 1.25, "#3A1838", .75); c.restore()
    bob = .05 * gait * abs(np.sin(step)); br = .015 * np.sin(1.7 * t)
    def leg(X, ph, col, far):
        s = .42 * gait * np.sin(step + ph); up = .24 * gait * max(0, np.cos(step + ph)); kx, ky = X + .55 * s + .05, .85 + .3 * up; fx, fy = X + 1.05 * s, .14 + up
        line(c, [(X, 1.75 + bob), (kx, ky)], .46 if not far else .40, col); line(c, [(kx, ky), (fx, fy + .12)], .27, col); poly(c, [(fx - .15, fy + .14), (fx + .16, fy + .14), (fx + .22, fy - .14), (fx - .17, fy - .14)], "#3E2C30"); line(c, [(fx - .14, fy + .17), (fx + .14, fy + .17)], .09, MUZ if not far else "#CBB9A6")
    leg(-1.02, PI, FUR_D, 1); leg(.92, 0, FUR_D, 1); w = .30 * np.sin(2.1 * t) * wag
    line(c, [(-1.52, 2.25 + bob), (-1.86 - .1 * w, 1.75), (-1.80 + .3 * w, 1.15)], .10, FUR); fillbez(c, [(-1.76 + .28 * w, 1.28), (-2.0 + .3 * w, 1.0), (-1.95 + .4 * w, .75), (-1.80 + .42 * w, .60), (-1.65 + .4 * w, .8), (-1.64 + .3 * w, 1.05), (-1.76 + .28 * w, 1.28)], "#4B3A3C")
    b = bob + br; fillbez(c, [(-1.60, 2.1 + b), (-1.66, 2.62 + b), (-1.35, 2.92 + b), (-.75, 2.84 + b), (-.1, 2.72 + b), (.5, 2.72 + b), (1.0, 2.86 + b), (1.5, 2.95 + b), (1.62, 2.2 + b), (1.35, 1.65 + b), (1.0, 1.15 + b), (.4, 1.22), (-.2, 1.16), (-.9, 1.05), (-1.52, 1.30), (-1.60, 2.1 + b)], FUR)
    fillbez(c, [(-.80, 1.17), (-.4, 1.10), (.3, 1.10), (.80, 1.25), (.4, 1.52), (-.4, 1.52), (-.80, 1.17)], FUR_L, .75); leg(-.98, 0, FUR, 0); leg(.86, PI, FUR, 0); disc(c, -1.0, 1.95 + b, .52, FUR); disc(c, .86, 1.95 + b, .45, FUR)
    if cloth is None: line(c, [(.72, 2.80 + b), (.66, 2.2 + b), (.70, 1.75 + b)], .11, FUR_D, .85)
    else: fillbez(c, [(-.95, 2.86 + b), (-.4, 2.78 + b), (.2, 2.76 + b), (.62, 2.80 + b), (.70, 2.3 + b), (.70, 1.9 + b), (.62, 1.5 + b), (.2, 1.42 + b), (-.4, 1.42 + b), (-.92, 1.48 + b), (-1.02, 1.9 + b), (-1.02, 2.4 + b), (-.95, 2.86 + b)], cloth); line(c, [(-.90, 1.60 + b), (.60, 1.62 + b)], .06, CREAM); line(c, [(-.92, 1.74 + b), (.62, 1.76 + b)], .03, CREAM)
    if num is not None:
        c.save(); c.translate(-.16, 2.26 + b); c.scale(face, 1); num.draw(c, 0, 0); c.restore()
    c.translate(1.15, 2.55 + b); h = .55 * head + .03 * np.sin(1.3 * t) * wag; c.rotate(-h)
    fillbez(c, [(-.45, .18), (-.15, .7), (.15, 1.1), (.42, 1.45), (.75, 1.7), (1.2, 1.4), (1.05, .9), (.85, .45), (.72, .1), (.42, -.55), (.1, -.6), (-.35, -.3), (-.45, .18)], FUR)
    line(c, [(-.35, .38), (.02, .95), (.34, 1.42)], .17, "#4B3A3C"); [line(c, [(lerp(-.3, .34, q), lerp(.45, 1.42, q)), (lerp(-.3, .34, q) - .13, lerp(.45, 1.42, q) + .13)], .06, "#4B3A3C") for q in np.linspace(0, 1, 9)]
    c.translate(.70, 1.22); c.rotate(h * .75 - .06 * look); c.scale(1.18, 1.18)
    def ear_(X, Y, an, far):
        c.save(); c.translate(X, Y); c.rotate(an); fillbez(c, [(-.13, 0), (-.27, .45), (-.24, .95), (0, 1.32), (.22, .95), (.24, .45), (.13, 0), (.05, -.05), (-.05, -.05), (-.13, 0)], FUR if not far else FUR_D); fillbez(c, [(-.05, .12), (-.14, .45), (-.12, .85), (0, 1.12), (.11, .85), (.12, .45), (.05, .12), (.0, .1), (0, .1), (-.05, .12)], "#EBC3B2" if not far else "#C99C90"); c.restore()
    tw = .10 * (np.sin(2.3 * t) > .93) * np.sin(24 * t); ear_(.20, .28, -.10 - .06 * ear + tw, 1)
    fillbez(c, [(-.38, .05), (-.36, .45), (.02, .56), (.32, .42), (.65, .25), (.92, .02), (1.18, -.20), (1.42, -.42), (1.36, -.82), (1.02, -.86), (.62, -.86), (.42, -.62), (.15, -.45), (-.15, -.38), (-.36, -.25), (-.38, .05)], FUR)
    fillbez(c, [(.86, .0), (1.10, -.12), (1.46, -.38), (1.40, -.72), (1.34, -.95), (.95, -.95), (.72, -.80), (.60, -.62), (.66, -.2), (.86, .0)], MUZ); talk > .01 and fillbez(c, [(.85, -.70), (1.0, -.76), (1.15, -.74), (1.30, -.68), (1.2, -.74 - .28 * talk), (1.0, -.78 - .28 * talk), (.85, -.70), (.85, -.7), (.85, -.7), (.85, -.7)], "#7A3E44")
    c.save(); c.translate(1.20, -.36); c.scale(.6, 1); disc(c, 0, 0, .075, "#6A4A48"); c.restore(); ink(c, "#6A4A48"); c.set_line_width(.045); c.move_to(.84, -.66 + .03 * mood); c.curve_to(.95, -.74 - .04 * mood, 1.12, -.76 - .02 * mood, 1.30, -.66); c.stroke()
    c.save(); c.translate(.36, .02); c.scale(.92, 1); disc(c, 0, 0, .24, MUZ); c.restore(); bl = 1. if (t * .27 + x * .13) % 1 > .035 else .12; c.save(); c.translate(.40 + .03 * look, .02); c.scale(1, bl); disc(c, 0, 0, .125, "#2B1A20"); disc(c, .04, .05, .042, "#FFFFFF"); c.restore(); line(c, [(.20, .27 + .02 * mood), (.36, .33), (.54, .26)], .05, FUR_D)
    disc(c, .55, -.32, .13, "#E58E78", .35); fillbez(c, [(.05, .50), (.22, .62), (.35, .50), (.30, .26), (.18, .34), (.1, .36), (.05, .50)], "#4B3A3C")
    if hat: c.save(); c.translate(.02, .42); c.rotate(.12); c.scale(1, .26); disc(c, 0, 0, .74, "#C79A54"); disc(c, 0, .12, .72, "#EFCF8C"); c.restore(); c.save(); c.translate(.02, .42); c.rotate(.12); fillbez(c, [(-.40, .02), (-.38, .42), (-.2, .52), (.02, .52), (.24, .52), (.38, .40), (.40, .02), (.2, -.08), (-.2, -.08), (-.40, .02)], "#F1D597"); line(c, [(-.39, .08), (0, .01), (.39, .08)], .10, "#5C8A66"); [line(c, [(u, .16), (u * .8, .44)], .02, "#D3AC64") for u in np.linspace(-.3, .3, 6)]; c.restore()
    ear_(-.20, .30, .42 - .32 * ear + tw + (1.0 * clip(-ear)), 0)
    c.restore()
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))


# ---------------------------------------------------------------- the heath from the gallery, flat as a page
U_, CX, CY = .30, 10.5, 9.6
mp = lambda x, y: ((x - CX) * U_, (y - CY) * U_); WALK = json.loads((DATA / "two_paths.json").read_text()); P1 = lambda x: (x, (50 - x) / 3); P2 = lambda y: ((70 - y) / 3, y)
W1, W2 = [np.array(WALK["one_after_the_other"][k]) for k in ("first", "second")]; TURNS = [np.array(q["way"]) for q in WALK["taking_turns"]]
SAND, CLAY, GOLDEN = "#FBECC2", "#A23A24", "#FFD34D"
def _map(c):
    rng = np.random.default_rng(9); rect(c, 0, 0, 24, 14, "#A5607A")
    for _ in range(17000): x, y = rng.uniform(-10.6, 10.6), rng.uniform(-6.1, 6.1); bloom(c, x, y, rng.uniform(.035, .085), drift(x * .55 + 12, y * .55 + 8, rng), rng)
    for x, y, r in ((-5.6, -1.2, .55), (-6.4, .4, .4), (5.9, -2.9, .6), (-1.2, -3.4, .38), (.6, -2.9, .30), (6.3, 3.2, .5), (-3.2, 3.6, .35)):
        for _ in range(int(120 * r)): u, q = rng.uniform(0, TAU), rng.random() ** .5 * r; disc(c, x + q * np.cos(u), y + q * np.sin(u), .05, ("#EFE39A", "#DCCB6C", "#7F8A45")[rng.integers(3)])
def _trees(c):
    rng = np.random.default_rng(12)
    for x, y, r in ((-6.4, 2.6, .62), (-5.6, 3.3, .5), (-2.6, -2.2, .42), (.9, -1.6, .5), (1.7, -2.2, .4), (-6.0, -2.6, .55), (6.1, -.6, .55), (6.5, 1.0, .4), (5.0, 3.3, .5), (-.2, 3.5, .3)):
        disc(c, x + .16, y - .18, r * 1.02, "#4A1F45", .45)
        for i in range(46): u, q = rng.uniform(0, TAU), rng.random() ** .5 * r * .85; disc(c, x + q * np.cos(u), y + q * np.sin(u), r * .24, ("#7E8A44", "#A3A24B", "#C9B955")[min(2, i // 18)])
        disc(c, x - .2 * r, y + .25 * r, r * .10, "#FFF7E6")
def way(c, p, q, f, col, w=.36, rim="#7F8A4C", seed=0):
    """A trodden path from map point p to q, drawn as far as f. Its middle is straight, its edge is not."""
    if f < .004: return
    a, b = np.array(mp(*p)), np.array(mp(*q)); d = (b - a) / np.linalg.norm(b - a); n = np.array([-d[1], d[0]]); L = np.linalg.norm(b - a) * f; s = np.arange(0, L + .05, .10); e = lambda k: .026 * np.sin(2.3 * s + k + seed) + .013 * np.sin(7.3 * s + 2 * k)
    for wd, cl in ((w + .16, rim), (w, col)): l = [a + d * u + n * (wd / 2 + v) for u, v in zip(s, e(1))]; r = [a + d * u - n * (wd / 2 + v) for u, v in zip(s, e(4))]; len(s) > 1 and poly(c, [tuple(z) for z in l + r[::-1]], cl)
    rng = np.random.default_rng(seed + 1); K = rgb(col); [disc(c, *(a + d * u * np.linalg.norm(b - a) + n * v * w * .42), .022, np.clip(K * z, 0, 1), .8) for u, v, z in zip(rng.random(240), rng.uniform(-1, 1, 240), rng.choice((.80, 1.14), 240)) if u < f]
def prints(c, W_, f, a=.8, col="#FFF1DC", every=.22):
    """Hoofprints along the walk, up to the part f of its length."""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(W_, axis=0).T))] * U_; n = int(s[-1] * f / every + .001)
    for i in range(1, n + 1): u = i * every; x, y = np.interp(u, s, W_[:, 0]), np.interp(u, s, W_[:, 1]); x2, y2 = np.interp(u + .05, s, W_[:, 0]), np.interp(u + .05, s, W_[:, 1]); d = np.array([x2 - x, y2 - y]) + 1e-9; d /= np.linalg.norm(d); X, Y = mp(x, y); o = .055 * (-1) ** i; disc(c, X - d[1] * o, Y + d[0] * o, .050, "#4A2338", .7 * a); disc(c, X - d[1] * o - .012, Y + d[0] * o + .016, .044, col, a)
def along(W_, f):
    """Where on the walk the donkey is when it has done the part f of its length, and how far it has come."""
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(W_, axis=0).T))]; u = s[-1] * f; return np.interp(u, s, W_[:, 0]), np.interp(u, s, W_[:, 1]), u
def _bank(c):
    rng = np.random.default_rng(31); P = sorted([(rng.uniform(-3.0, 4.4), rng.uniform(-2.6, 2.6), rng.uniform(.55, .95)) for _ in range(150)], key=lambda p: -p[1]); P = [p for p in P if ((min(p[0], 1.2) - 1.2) / 4.2) ** 2 + (p[1] / 2.75) ** 2 < 1]
    [glow(c, x + .25, y - .35, r * 1.5, "#5A2A4A", .20) for x, y, r in P[::2]]
    for x, y, r in P: disc(c, x + .02, y - .12, r, "#EBC9B4"); disc(c, x, y, r, mix("#FFF8EA", "#F6DFCB", rng.random() * .7)); glow(c, x - .2 * r, y + .25 * r, r * .9, "#FFFFFF", .5)
def bank(m, c, t, up=0.):
    """A low cloud, resting on one part of the heath. up: it lifts and drifts off to the right."""
    if up < .995:
        for i in (0, 1): c.save(); c.translate(4.5 + .10 * np.sin(.35 * t + 2 * i) + 9.5 * up + (.2 * i), -.80 + .07 * np.sin(.5 * t + i) + 2.6 * up); c.scale(1 + .5 * up + (-.10 if i else 0), 1 + .5 * up - (.12 if i else 0)); lay(m, c, still(m, "bank", _bank), (1 - up ** 3) * (1. if i == 0 else .55)); c.restore()
ICON = {}
def ingot(c, x, y, k, melt=0., t=0.):
    """A bar of made-up metal that melts in the cold."""
    with at(c, x, y, k):
        q = melt; fillbez(c, [(-.9 - .5 * q, -.42), (-1.0 - .7 * q, -.30), (-.6, -.26 - .1 * q), (0, -.28), (.6, -.26 - .1 * q), (1.0 + .7 * q, -.30), (.95 + .5 * q, -.42), (.6, -.56), (-.6, -.56), (-.9 - .5 * q, -.42)], "#6E7F7A", clip(3 * q)); h = 1 - .62 * q
        poly(c, [(-.95, -.42), (.75, -.42), (.55, -.42 + .62 * h), (-.72, -.42 + .62 * h)], "#A9A3A6"); poly(c, [(.75, -.42), (1.0, -.22), (.80, -.42 + .80 * h), (.55, -.42 + .62 * h)], "#6B6470"); poly(c, [(-.72, -.42 + .62 * h), (.55, -.42 + .62 * h), (.80, -.42 + .80 * h), (-.45, -.42 + .80 * h)], "#F3EDE8"); [disc(c, X, -.42 - .12 * ((t * .8 + i * .3) % 1) * 2, .07, "#6E7F7A", clip(2 * q)) for i, X in enumerate((-.6, .1, .6))]
def flakes(c, x, y, k, t, a=1.):
    for i in range(7):
        X, Y = 1.5 * np.sin(2.4 * i + .3 * np.sin(t + i)), 1.6 - ((.35 * t + .29 * i) % 1) * 1.9
        with at(c, x + k * X, y + k * Y, k * .17, .4 * t + i): [line(c, [(-np.cos(u), -np.sin(u)), (np.cos(u), np.sin(u))], .17, "#FFFFFF", a) for u in (0, PI / 3, 2 * PI / 3)]
def dial(c, x, y, r, hour=8., a=1., rim="#6A4334"):
    disc(c, x + .05 * r, y - .08 * r, r * 1.08, "#3A1838", .35 * a); disc(c, x, y, r * 1.08, rim, a); disc(c, x, y, r * .95, CREAM, a); [line(c, [(x + .72 * r * np.cos(u), y + .72 * r * np.sin(u)), (x + .85 * r * np.cos(u), y + .85 * r * np.sin(u))], .06 * r, "#6A4334", a) for u in np.arange(12) * PI / 6]
    u = PI / 2 - hour * PI / 6; line(c, [(x, y), (x + .46 * r * np.cos(u), y + .46 * r * np.sin(u))], .13 * r, "#4A2A2E", a); u = PI / 2 - (hour % 1) * TAU; line(c, [(x, y), (x + .68 * r * np.cos(u), y + .68 * r * np.sin(u))], .08 * r, "#4A2A2E", a); disc(c, x, y, .08 * r, "#4A2A2E", a)
def post(c, x, y, kind, t, a=1., k=1., ok=0., bad=0.):
    """A signpost with the lesson's picture: a melting bar, or a clock at eight. ok, bad: a tick or a red cross on it."""
    if a < .01: return
    with at(c, x, y, k * (.6 + .4 * a)):
        c.save(); c.scale(1, .35); glow(c, 0, 0, .7, "#3A1838", .7 * a); c.restore(); line(c, [(0, 0), (0, .8)], .11, "#6A4334", a); col = SAND if kind == 1 else CLAY; box(c, .05, 1.18, 1.62, 1.06, .16, "#3A1838", .4 * a); box(c, 0, 1.24, 1.62, 1.06, .16, col, a, edge="#FFF9EC", ew=.07)
        if kind == 1: ingot(c, -.05, 1.36, .62, .45, t)
        else: dial(c, 0, 1.24, .42)
        tick(c, .82, 1.72, .42, ok, "#3F7A50", .34); bad > .01 and [line(c, [(.60, 1.94 * 1 - .42 * (s > 0)), (.60 + .44 * bad, 1.94 - .42 * (s < 0))], .13, RED) for s in (-1, 1)]
def ribbon(c, p, q, f, w=.13, col=RED):
    if f > .01: A, B = np.array(mp(*p)), np.array(mp(*q)); B = A + (B - A) * f; line(c, [A, B], w + .10, CREAM, .9); line(c, [A, B], w, col)
def star(c, x, y, f, t, r=1.):
    """The place where the paths cross, in gold."""
    if f < .01: return
    glow(c, x, y, 2.3 * r * f, GOLDEN, .75 * f); glow(c, x, y, 1.0 * r * f, "#FFF3BE", .9 * f)
    for i in range(3): q = (t * .35 + i / 3) % 1; c.new_path(); ink(c, GOLDEN, f * (1 - q) * .9); c.set_line_width(.06 * r); c.arc(x, y, r * (.25 + 1.0 * q), 0, 7); c.stroke()
    disc(c, x, y, .20 * r * f, "#FFF6D0"); disc(c, x, y, .15 * r * f, GOLDEN)
def themap(m, c, t, view=(0., .5, 1.), one=1., two=1., up=0., walk=None, over=None, evening=0., dk=.36, posts=(1., 1.), ok=(0., 0.), bad=(0., 0.), hide=False, talk=0., march=0.):
    """view: middle and zoom. one, two: how much of each path is drawn. up: the cloud bank has lifted. walk: [(way, part done, strength of the prints)], the donkey stands at the end of the last. over(c): painted just under the donkey."""
    c.save(); cam(c, *view); lay(m, c, still(m, "map", _map, 1.5)); way(c, P1(-16), P1(38), one, SAND, .40, seed=1); way(c, P2(28), P2(-9), two, CLAY, .40, seed=2); lay(m, c, still(m, "maptrees", _trees, 1.5))
    x = y = done = 0.
    for W_, f, s in walk or []: prints(c, W_, f, s); x, y, d_ = along(W_, f); done += d_
    f = walk[-1][1] if walk else 0.; before = along(walk[-1][0], max(0, f - .02)) if walk else (0, 0); moving = 1. if walk and 0 < f < 1 else 0.; face = -1 if walk and x < before[0] - 1e-6 else 1
    over and over(c); X, Y = mp(x, y); 
    for i, (sx, sy, r) in enumerate(((-6, 2, 2.4), (3, -3, 2.0), (9, 3, 2.6), (-1, -1, 1.9))): Q = (sx + .33 * t + 11) % 22 - 11; c.save(); c.translate(Q, sy + .3 * np.sin(.1 * t + i)); c.scale(1.4, .8); glow(c, 0, 0, r * 1.2, "#4A1F45", .40); c.restore()
    sails(c, -7.6, -4.2, 1.35, t, .42, .16, "#3A1838"); bank(m, c, t, up); post(c, *mp(-4.5, 11.2), 1, t, posts[0], 1.1, ok[0], bad[0]); post(c, *mp(23.6, 15.6), 2, t, posts[1], 1.1, ok[1], bad[1]); hide or donkey(c, X - .02, Y - .06, dk, t, done * 4.4 if moving else 9 * t, max(moving, .7 * march), face, talk=talk * abs(np.sin(9 * t)))
    [line(c, [(X - .15, Y + f_), (X, Y), (X + .15, Y + f_)], .05, "#FFFDF4") for X, Y, f_ in (((.5 * t * v + s + 10) % 20 - 10, h + .3 * np.sin(.4 * t + s), .09 * np.sin(6 * t + s)) for v, s, h in ((1, 0, 1.5), (1.05, .6, 1.2), (.97, 1.1, 1.75)))]
    c.restore(); tint(c, "#FFBE8E", .70 * evening)
def _plain(c, wood=False):
    rng = np.random.default_rng(6)
    if wood:
        for i in range(19): x = -8.6 + .95 * i; rect(c, x, 0, .95, 10, mix("#DDAA7C", "#C68E62", rng.random())); [line(c, [(x + u, -5), (x + u + .05, 5)], .02, "#A8714C", .40) for u in rng.uniform(-.4, .4, 5)]; line(c, [(x + .47, -5), (x + .47, 5)], .035, "#9A6544")
    else:
        fade(c, 0, 0, 17, 10, [(0, "#FFF3DE", 1), (.6, "#FBE6CC", 1), (1, "#EFCDAE", 1)])
        for _ in range(420): x, y = rng.uniform(-8.4, 8.4), rng.uniform(-3, 4.7); box(c, x, y, rng.uniform(.2, .55), rng.uniform(.05, .13), .04, ("#F3D9BC", "#FFFAEE", "#EBCBAA")[rng.integers(3)], .55)
def rose(c, x, y, r, col="#D9607A"): disc(c, x + .03, y - .04, r, "#7E2F4A", .5); disc(c, x, y, r, col); disc(c, x - .1 * r, y + .12 * r, r * .62, mix(col, "#FFD9D0", .45)); disc(c, x, y + .05 * r, r * .26, col)
def _wall(c):
    _plain(c); rng = np.random.default_rng(17); ink(c, "#8A4560"); c.rectangle(-9, -5, 18, 1.75); c.fill(); fade(c, 0, -3.18, 18, .5, [(0, "#C9A57E", 1), (1, "#A9805E", 1)]); heather(c, 41, -8.6, 8.6, lambda x: -3.35, -4.7, .16, .30, 6, 1.)
    box(c, -5.0, -.92, 2.75, 4.75, .12, "#FFF9EC"); box(c, -5.0, -.98, 2.35, 4.45, .08, "#4F8466"); [box(c, X, -.98, .50, 4.25, .04, "#5E9675") for X in (-5.8, -5.27, -4.73, -4.2)]; [box(c, -5.0, Y, 2.2, .20, .05, "#3E6E55") for Y in (.75, -2.5)]; disc(c, -4.02, -1.1, .10, "#F3E3C0"); box(c, -5.0, -3.22, 2.9, .22, .05, "#D8C0A2")
    for i in range(130):            # a climbing rose round the door
        u = rng.random(); x, y = (-6.65 + .3 * np.sin(9 * u), lerp(-3, 2.3, u)) if i % 5 < 2 else (lerp(-6.6, -2.9, u), 2.05 + .35 * np.sin(5 * u)) if i % 5 < 4 else (-3.3 + .2 * np.sin(8 * u), lerp(.2, 2.2, u)); x += rng.normal(0, .16); y += rng.normal(0, .16); disc(c, x, y, rng.uniform(.10, .19), ("#6E8A4A", "#8AA05A", "#56703E")[i % 3]); i % 3 == 0 and rose(c, x + .1, y + .05, rng.uniform(.11, .18), ("#D9607A", "#EE9A98", "#F6D3C4")[i % 3 - (i % 2)])
def _window(c):
    """A small window with shutters and a flower box, and ivy down the right corner."""
    rng = np.random.default_rng(33); x, y = 5.0, -1.2; box(c, x, y, 1.75, 1.75, .08, "#FFF9EC"); box(c, x, y, 1.45, 1.45, .05, "#8A6A62"); poly(c, [(x - .72, y + .1), (x - .72, y + .72), (x + .3, y + .72)], "#C9A79A", .7); line(c, [(x, y - .72), (x, y + .72)], .08, "#FFF9EC"); line(c, [(x - .72, y), (x + .72, y)], .08, "#FFF9EC")
    for s in (-1, 1): box(c, x + s * 1.28, y, .66, 1.75, .05, "#4F8466"); [line(c, [(x + s * 1.28 - .24, y + h), (x + s * 1.28 + .24, y + h)], .05, "#3E6E55") for h in np.linspace(-.65, .65, 7)]
    box(c, x, y - 1.08, 2.1, .40, .06, "#8A5A3C")
    for i in range(34): u, v = rng.uniform(-.98, .98), rng.uniform(-.92, -.55); disc(c, x + u, y + v, rng.uniform(.09, .15), ("#6E8A4A", "#8AA05A", "#D9607A", "#EE9A98", "#FFF3DC")[i % 5])
    for i in range(260):
        k = rng.random(); a_ = i % 3; X, Y = (6.9 - .9 * rng.random() ** 2, lerp(-3.1, 4.3, k)) if a_ else (lerp(2.6, 7.2, k ** .6), 4.35 - .55 * rng.random() * (.3 + k)); X += .15 * np.sin(4 * Y); s = rng.uniform(.10, .19); disc(c, X + .03, Y - .05, s, "#4A5A36", .5); disc(c, X, Y, s, ("#6E8A4A", "#8AA05A", "#56703E", "#A3B26A")[int(rng.integers(4))])
def wall(m, c, t, dusk=0., opened=0.):
    """The foot of the mill: plaster, a green door under roses, and the sails' shadow passing over it."""
    lay(m, c, still(m, "wall", lambda c: (_wall(c), _window(c)))); sails(c, 3.2, 5.2, 2.0, t, .42, .20, "#8A4A56"); bees(c, t, 6, 1.6); tint(c, "#D98A86", .62 * dusk)
def _loft(c):
    _plain(c, True); g = "#85543A"
    for y in (3.55, ): rect(c, 0, y, 17, .55, "#9A6242"); rect(c, 0, y - .30, 17, .07, "#744630")
    [poly(c, [(x - .2, 3.4), (x + .2, 3.4), (x + s * 1.3 + .2, 4.8), (x + s * 1.3 - .2, 4.8)], "#9A6242") for x, s in ((-4.5, -1), (4.5, 1))]; rect(c, 0, -3.75, 17, 1.7, "#AE7852"); [line(c, [(-8.6, y), (8.6, y)], .03, g) for y in (-2.92, -3.35, -3.8)]; rng = np.random.default_rng(3); [glow(c, rng.uniform(-8, 8), rng.uniform(-4, -3), .5, "#FFF3DE", .3) for _ in range(20)]
def cog(c, x, y, r, t, v=.18, n=22, col="#A06A44"):
    with at(c, x, y, r, v * t):
        for i in range(n):
            with at(c, 0, 0, 1, i * TAU / n): box(c, 1.04, 0, .16, .13, .03, mix(col, "#3A1E18", .25))
        c.new_path(); c.arc(0, 0, .86, 0, 7); ink(c, col); c.set_line_width(.24); c.stroke(); c.new_path(); c.arc(0, 0, .86, 0, 7); ink(c, mix(col, "#FFD9A0", .25)); c.set_line_width(.05); c.stroke()
        [line(c, [(0, 0), (.80 * np.cos(u), .80 * np.sin(u))], .13, col) for u in np.arange(6) * PI / 3]; disc(c, 0, 0, .20, mix(col, "#3A1E18", .3)); disc(c, 0, 0, .09, BRASS)
def loft(m, c, t, dark=0.):
    """The room inside the mill, with its wheel turning and the sun falling in."""
    lay(m, c, still(m, "loft", _loft)); cog(c, 5.6, 2.3, 2.5, t); cog(c, 2.35, 3.75, 1.05, t, -.43, 10, "#8E5C3E")
    box(c, -5.6, 1.7, 1.9, 2.1, .1, "#5E3426"); box(c, -5.6, 1.7, 1.6, 1.8, .06, "#FFEFCB"); fillbez(c, [(-6.4, .8), (-6.4, 1.25), (-5.9, 1.45), (-5.5, 1.3), (-5.2, 1.15), (-4.9, 1.2), (-4.8, 1.3), (-4.8, 1.1), (-4.8, 1.0), (-4.8, .8), (-5.2, .8), (-6, .8), (-6.4, .8)], "#C4688A"); line(c, [(-5.6, .8), (-5.6, 2.6)], .07, "#5E3426"); line(c, [(-6.4, 1.7), (-4.8, 1.7)], .07, "#5E3426")
    poly(c, [(-6.3, 2.6), (-4.8, 2.6), (3.2, -4.4), (-3.6, -4.4)], "#FFF3D0", .34 + .04 * np.sin(.7 * t)); [disc(c, lerp(-5.5, 1, u) + .4 * np.sin(.3 * t + 9 * v), 2.2 - 6 * ((u + .01 * t * (1 + v)) % 1) + 1.2 * v, .025, "#FFF6DC", .7) for u, v in U[:50, :2]]; glow(c, -5.4, 1.9, 5.5, "#FFF2CE", .55); dark > 0 and rect(c, 0, 0, 17, 10, "#4A2A20", .35 * dark)
def sack(c, x, y, k=1., a=1., tone="#E9D3AC", open_=0.):
    if a < .01: return
    with at(c, x, y, k): c.save(); c.scale(1, .2); glow(c, 0, 0, 1.0, "#2A1410", .7 * a); c.restore(); fillbez(c, [(-.62, .0), (-.80, .5), (-.70, 1.1), (-.36, 1.36), (-.1, 1.42), (.1, 1.42), (.36, 1.36), (.70, 1.1), (.80, .5), (.62, 0), (.3, -.07), (-.3, -.07), (-.62, 0)], tone, a); fillbez(c, [(.2, -.05), (.62, .3), (.6, 1.), (.30, 1.36), (.55, 1.25), (.80, .9), (.76, .4), (.72, .1), (.5, -.05), (.2, -.05)], mix(tone, "#8A5A3C", .35), a); poly(c, [(-.40, 1.32), (.40, 1.32), (.50, 1.66), (.12, 1.56), (-.14, 1.70), (-.50, 1.60)], mix(tone, "#FFFFFF", .25), a); line(c, [(-.38, 1.34), (.38, 1.34)], .09, "#8A5A3C", a)
def paper(c, x, y, w, h, word=None, a=1., turn=0., k=1., tone="#FFF6E0", seed=None):
    """A slip of paper with one line on it, or with a few strokes that can't be read."""
    if a < .01: return
    with at(c, x, y, k, turn):
        rect(c, .06, -.08, w, h, "#2A1410", .35 * a); box(c, 0, 0, w, h, .05, tone, a); word is not None and word.draw(c, 0, 0, a=a, room=w - .4)
        if seed is not None: r = np.random.default_rng(seed); n = max(2, int(h / .22) - 1); [line(c, [(-w * .38, h / 2 - .24 - i * .22), (-w * .38 + w * r.uniform(.35, .76), h / 2 - .24 - i * .22)], .055, ("#8A6A58", "#B5654A", "#7E8A44")[int(r.integers(3))], a) for i in range(n)]
def press(c, x, y, k, t, hit=0.):
    """A stamp press: hit 1 is the stamp at the bottom."""
    with at(c, x, y, k):
        box(c, 0, .10, 3.6, .34, .06, "#4A2E38"); [box(c, s * 1.45, 1.75, .26, 3.1, .06, "#5E3A44") for s in (-1, 1)]; box(c, 0, 3.35, 3.5, .42, .1, "#7A4A52"); line(c, [(0, 3.3), (0, 1.85 - 1.0 * hit)], .22, "#B9A49C"); box(c, 0, 1.62 - 1.0 * hit, 2.1, .50, .08, "#8E5A5C"); box(c, 0, 1.34 - 1.0 * hit, 1.9, .14, .03, "#3A1E28"); line(c, [(0, 3.5), (.9, 3.9 - .5 * hit)], .13, BRASS); disc(c, .9, 3.9 - .5 * hit, .15, BRASS)
def bud(c, x, y, r, t, i, open_=0.):
    sw = .10 * np.sin(1.3 * t + .7 * (i % 10) + .4 * (i // 10))
    with at(c, x, y, r, sw):
        line(c, [(0, -.78), (0, 0)], .13, "#6F7D3E"); poly(c, [(0, -.55), (-.42, -.25), (-.1, -.7)], "#8AA05A"); poly(c, [(0, -.75), (.42, -.45), (.1, -.9)], "#7E8A44")
        if open_ < .99: fillbez(c, [(0, -.25), (-.40, -.15), (-.38, .40), (0, .72), (.38, .40), (.40, -.15), (0, -.25)], "#B45A80"); fillbez(c, [(0, -.25), (-.25, -.05), (-.22, .38), (0, .70), (.10, .35), (.08, -.05), (0, -.25)], "#D98AA4"); poly(c, [(-.30, -.12), (-.2, .16), (0, -.05), (.2, .16), (.30, -.12), (0, -.32)], "#7E8A44")
        if open_ > .01:
            glow(c, 0, .2, 2.2 * open_, GOLDEN, .8 * open_)
            for j in range(9):
                with at(c, 0, .2, open_, j * TAU / 9 + .1 * np.sin(t)): fillbez(c, [(0, 0), (-.30, .4), (-.24, .9), (0, 1.02), (.24, .9), (.30, .4), (0, 0)], ("#FFE59A", "#FFD34D")[j % 2])
            disc(c, 0, .2, .24 * open_, "#FFF8DC")
BUDS = [(-6.35 + 1.375 * (i % 10) + .34 * (i // 10 % 2), i // 10) for i in range(100)]
def _place(i):
    """Where bud i stands and how large it is: ten rows, the last one close to us."""
    x, r_ = BUDS[i]; f = r_ / 9; return (x + .10 * np.sin(5 * i)) * lerp(.80, 1.04, f), lerp(1.35, -2.75, f ** 1.25), lerp(.24, .74, f)
def _meadow(c):
    ink(c, "#A3A45A"); c.move_to(-9, -5); [c.line_to(x, 1.75 + .10 * np.sin(.5 * x)) for x in np.linspace(-9, 9, 60)]; c.line_to(9, -5); c.fill(); fade(c, 0, -1.6, 18, 6.6, [(0, "#B9B36A", .0), (.15, "#C4BC74", 1), (1, "#7F8A48", 1)]); rng = np.random.default_rng(14)
    for q in np.sort(rng.random(3200)): y = lerp(1.7, -4.7, q ** 1.2); x = rng.uniform(-8.6, 8.6); h = lerp(.06, .55, q); line(c, [(x, y), (x + rng.normal(0, .25 * h), y + h)], lerp(.015, .06, q), ("#8F9550", "#DAD596", "#7D8B48", "#A9AC62")[rng.integers(4)], .75)
def buds(m, c, t, one=0., dim=0.):
    """A hundred closed buds on a meadow that runs up to the mill. Light passes over them."""
    lay(m, c, still(m, "sky0", lambda c: _sky(c, 0))); glow(c, -4.4, 2.6, 3.8, "#FFF6DA", .75); clouds(m, c, t, 1., 2.9); birds(c, t, y=2.7)
    with at(c, 0, .75): lay(m, c, still(m, "far", _far))
    mill(c, 5.5, 1.35, .52, t); birch(c, -6.3, 1.35, .45, t, 1); lay(m, c, still(m, "meadow", _meadow)); shade(m, c, t); X = (2.6 * t) % 22 - 11
    c.save(); c.translate(X, -1.2); c.rotate(-.25); c.scale(.55, 1.5); glow(c, 0, 0, 3.2, "#FFF6C8", .75); c.restore()
    for i in range(100): x, y, r = _place(i); i != 64 and bud(c, x, y, r, t, i)
    dim > .01 and rect(c, 0, 0, 17, 10, "#5A2E4E", dim); x, y, r = _place(64); bud(c, x, y + .5 * one, r + .72 * one, t, 64, one); bees(c, t, 6, -1.)
def column(c, x, y, w, h, share, word, a=1.):
    """A tall jar of flour. share: 0 to 1 of its height, white."""
    box(c, x + .07, y + h / 2 - .06, w + .16, h + .16, .14, "#2A1410", .35 * a); box(c, x, y + h / 2, w + .16, h + .16, .14, "#5E3A34", .92 * a); hh = h * share; hh > .02 and box(c, x, y + hh / 2, w, hh, .05, "#FFFDF6", a); [line(c, [(x - w / 2, y + h * q), (x - w / 2 + .22, y + h * q)], .035, "#D9B99A", a) for q in (.25, .5, .75)]; box(c, x, y + h / 2, w + .16, h + .16, .14, None, a, edge="#D9B99A", ew=.05); word and word.draw(c, x, y + hh + .52, a=a * LAB[0], color=CREAM)
def chat(c, x, y, w, items, t, k=1.):
    """A website's chat window on a wooden board. items: (side, word, second it arrives); side -1 asks, 1 answers."""
    with at(c, x, y, k):
        h = .5 + 1.12 * len(items); box(c, .1, -.12, w + .5, h + .5, .3, "#5A2E2E", .35); box(c, 0, 0, w + .5, h + .5, .3, "#8A5A3C"); box(c, 0, 0, w + .14, h + .14, .2, "#FFFAF0")
        for i, (s, q, s0) in enumerate(items):
            a = ease(s0, s0 + .3, t)
            if a < .01: continue
            z = min(1, (w * .86 - .6) / q.w); W_ = q.w * z + .6; X = s * (w / 2 - W_ / 2 - .22); Y = h / 2 - .82 - 1.12 * i; box(c, X, Y - .12 * (1 - a), W_, .86, .3, "#F3D9BC" if s < 0 else "#4F8466", a); q.draw(c, X, Y - .12 * (1 - a), z, a * LAB[0], color="#3A2430" if s < 0 else "#FFFDF4")
def hook(c, x, y, word, t, a=1., k=1., tone="#FFF3D0", drop=0.):
    """A note hanging on its string from (x, y)."""
    if a < .01 or drop > .98: return
    with at(c, x, y - 5 * drop, k, .07 * np.sin(1.5 * t + x) + .5 * drop): line(c, [(0, 0), (-.5, -.62)], .03, "#6A4334", a); line(c, [(0, 0), (.5, -.62)], .03, "#6A4334", a); disc(c, 0, 0, .08, "#5B3A30", a); W_ = word.w + .7; box(c, .07, -1.12, W_, 1.05, .06, "#2A1410", .35 * a); box(c, 0, -1.05, W_, 1.05, .06, tone, a); word.draw(c, 0, -1.05, a=a * LAB[0])
def number_(c, val, x, y, k=1., color=CREAM, d=0):
    """A changing number, put together from ready-made digits."""
    s = f"{val:.{d}f}"; w = .52 * k; X = x - w * (len(s) - 1) / 2
    for i, ch in enumerate(s): DIGITS[ch].draw(c, X + w * i, y - (.26 * k if ch == "." else 0), k, LAB[0], color)
DIGITS = {ch: Word(ch, 70, CREAM) for ch in "0123456789."}
def crowdman(c, x, y, k, t, i=0, up=0.): person(c, x, y, k, [KID[0], KID[1], KID[2], LADY, SAILOR, BAKER, APP2, TEACHER][i % 8], t + 2 * i, ((-.75, -1.55), (.95, -1.0 + 1.0 * up)))
def enamel(c, w, x, y, k=1., a=1.):
    """The sign by the door."""
    with at(c, x, y, k): box(c, .06, -.08, w.w + 1., 1.25, .2, "#5A2E2E", .35 * a); box(c, 0, 0, w.w + 1., 1.25, .2, "#4F8466", a); box(c, 0, 0, w.w + .82, 1.07, .14, "#FFFDF4", a); w.draw(c, 0, 0, a=a)
def cross_(c, x, y, k, f):
    if f > .01: [line(c, [(x - .3 * k, y - s * .3 * k), (x - .3 * k + .6 * k * f, y - s * .3 * k + s * .6 * k * f)], .16 * k, RED) for s in (-1, 1)]
def daisy(c, x, y, r, t, grow=1.):
    if grow < .02: return
    sw = .06 * np.sin(1.4 * t + 3 * x); X, Y = x + sw, y + 3.2 * r * grow; line(c, [(x, y), (X, Y)], .05, "#6F7D3E"); [disc(c, X + .75 * r * np.cos(u), Y + .75 * r * np.sin(u), .36 * r * grow, "#FFFDF4") for u in np.arange(8) * PI / 4]; disc(c, X, Y, .42 * r * grow, "#E9C45E")
def daisies(c, x, y, t, k=1., grow=1.): [daisy(c, x + dx * k, y + dy * k, r * k, t, grow) for dx, dy, r in ((-1.45, -.12, .12), (-1.25, .02, .09), (-.72, -.16, .13), (-.45, -.05, .10), (.42, -.14, .11), (.62, .02, .09), (1.12, -.18, .13), (1.42, -.03, .10), (-1.75, -.05, .10), (.0, -.20, .11), (1.75, -.12, .12))]
def horn(c, x, y, k, t, on=1.):
    with at(c, x, y, k, .04 * np.sin(20 * t) * on):
        fillbez(c, [(-1.5, -.08), (-.6, -.12), (.2, -.2), (1.0, -.95), (1.15, -.4), (1.15, .4), (1.0, .95), (.2, .2), (-.6, .12), (-1.5, .08), (-1.55, .03), (-1.55, -.03), (-1.5, -.08)], "#C98F3E"); c.save(); c.translate(1.02, 0); c.scale(.22, 1); disc(c, 0, 0, .92, "#8A5A2E"); c.restore(); disc(c, -1.6, 0, .13, "#8A5A2E"); disc(c, -1.95, 0, .34, "#8E3B4A")
        for i in range(3): q = (t * 1.6 + i / 3) % 1; c.new_path(); ink(c, "#FFF6E0", on * (1 - q)); c.set_line_width(.10); c.arc(1.1, 0, .9 + 1.7 * q, -.55, .55); c.stroke()
def sax(c, x, y, k, t, turn=.3):
    with at(c, x, y, k, turn + .05 * np.sin(2 * t)):
        p = [(-.55, 1.5), (-.2, 1.62), (0, 1.4), (.05, .4), (.08, -.6), (.3, -1.05), (.7, -1.0), (.9, -.55), (.95, -.1)]
        for w, col in ((.34, "#8A5A2E"), (.24, "#D9A448")): line(c, p, w, col)
        poly(c, [(.70, -.25), (1.18, -.2), (1.45, .35), (.62, .28)], "#D9A448"); c.save(); c.translate(1.04, .32); c.scale(1, .3); disc(c, 0, 0, .42, "#8A5A2E"); c.restore(); [disc(c, .04, 1.0 - .36 * i, .09, "#FFF0C8") for i in range(5)]; line(c, [(-.55, 1.5), (-.85, 1.4)], .14, "#3A2430")
def quaver(c, x, y, k, a, col="#7A3A5A"):
    if a > .01: line(c, [(x + .12 * k, y), (x + .12 * k, y + .75 * k), (x + .42 * k, y + .55 * k)], .07 * k, col, a); disc(c, x, y, .15 * k, col, a)
def book(c, x, y, k, t, f=1., seed=2):
    """An open book. f: how much of it has been written."""
    with at(c, x, y, k):
        rect(c, .08, -.12, 5.0, 3.0, "#2A1410", .35); box(c, 0, 0, 5.0, 3.0, .12, "#8E3B4A"); r = np.random.default_rng(seed); n = 0
        for s in (-1, 1): fillbez(c, [(0, -1.35), (s * .6, -1.2), (s * 1.6, -1.2), (s * 2.35, -1.35), (s * 2.35, -.5), (s * 2.35, .5), (s * 2.35, 1.35), (s * 1.6, 1.5), (s * .6, 1.5), (0, 1.35), (0, .5), (0, -.5), (0, -1.35)], "#FFF6E0" if s > 0 else "#FBEBD0")
        for s in (-1, 1):
            for i in range(7): q = clip(f * 14 - n); n += 1; L = r.uniform(1.0, 1.8); q > 0 and line(c, [(s * 1.18 - .9, .98 - .33 * i), (s * 1.18 - .9 + L * q, .98 - .33 * i)], .09, ("#8A5A48", "#B5654A", "#7E8A44")[int(r.integers(3))])
        line(c, [(0, -1.35), (0, 1.35)], .05, "#C9A98A")
def fence(c, x, y, k, a=1.):
    if a > .01:
        with at(c, x, y, k): [line(c, [(-1.3, h), (1.3, h)], .17, "#E9D3AC", a) for h in (.55, 1.15)]; [poly(c, [(X - .13, 0), (X + .13, 0), (X + .13, 1.5), (X, 1.72), (X - .13, 1.5)], "#FFF6E0", a) for X in np.linspace(-1.2, 1.2, 5)]
def rake(c, x, y, k, turn):
    with at(c, x, y, k, turn): line(c, [(0, 0), (0, 3.6)], .13, "#A9764A"); line(c, [(-.62, 0), (.62, 0)], .16, "#7A4E3C"); [line(c, [(q, 0), (q, -.32)], .08, "#7A4E3C") for q in np.linspace(-.58, .58, 7)]
def lantern(c, x, y, k, t):
    with at(c, x, y, k, .10 * np.sin(1.6 * t)): glow(c, 0, -.9, 3.6, LAMP, .75); line(c, [(0, 0), (0, -.45)], .05, "#4A2E38"); box(c, 0, -.95, .62, .85, .1, "#FFE9B0", edge="#4A2E38", ew=.09); fillbez(c, [(0, -1.25), (-.2, -1.05), (-.1, -.85), (0, -.68), (.1, -.85), (.2, -1.05), (0, -1.25)], "#F09A4A"); box(c, 0, -.48, .80, .16, .05, "#4A2E38")
def thumb(c, x, y, k, a, up=True):
    if a > .01:
        with at(c, x, y, k, 0 if up else PI): disc(c, 0, 0, .62, "#FFF6E0", a); disc(c, 0, 0, .54, "#5C8A66" if up else "#C06A4A", a); box(c, .04, -.08, .50, .40, .10, "#FFF6E0", a); line(c, [(-.05, .05), (.06, .33)], .15, "#FFF6E0", a); box(c, -.28, -.09, .11, .40, .03, "#FFF6E0", a)
def fields(c):
    _map(c); rng = np.random.default_rng(23); W_ = [(rng.uniform(-9, 9), rng.uniform(-5, 5), rng.uniform(0, PI)) for _ in range(30)]
    for i, (x, y, u) in enumerate(W_):
        d = np.array([np.cos(u), np.sin(u)]); n = np.array([-d[1], d[0]])
        for wd, cl in ((.30, "#6F7A42"), (.20, (SAND, CLAY, "#D98A5A", "#F0CDB0")[i % 4])): line(c, [np.array([x, y]) + d * s + n * .05 * np.sin(1.7 * s + i) for s in np.linspace(-26, 26, 200)], wd, cl)
def crossings():
    rng = np.random.default_rng(23); [0 for _ in ()]; W_ = [(rng.uniform(-9, 9), rng.uniform(-5, 5), rng.uniform(0, PI)) for _ in range(30)]; out = []
    for i in range(30):
        for j in range(i):
            (x, y, u), (X, Y, v) = W_[i], W_[j]; D = np.sin(v - u)
            if abs(D) > .5: s = ((X - x) * np.sin(v) - (Y - y) * np.cos(v)) / D; p = (x + s * np.cos(u), y + s * np.sin(u)); abs(p[0]) < 6.6 and abs(p[1]) < 3.4 and all(np.hypot(p[0] - a, p[1] - b) > 1.7 for a, b in out) and out.append(p)
    return out
SPOTS = crossings()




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
def tick(c, x, y, k, f, color="#4F8A5E", w=.16):
    if f < .01: return
    p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = f * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else [])
    with at(c, x, y, k): line(c, q, w, color)
def note_(c, w, x, y, k=1., a=1., turn=0., tone="#FFF3D0"):
    """Words on a paper label with a string hole."""
    if a < .01: return
    with at(c, x, y, k, turn): W = w.w + .9; H = w.cap + .62; rect(c, .07, -.09, W, H, "#1A0C10", .4 * a); box(c, 0, 0, W, H, .08, tone, a); w.draw(c, 0, 0, a=a)
