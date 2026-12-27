"""Pieces shared by the scenes of 2.8: the headline, clock faces, the field of clocks, and the spiral of GPT-2's places.

Arrows, cells, beams and the single river are those of 2.2, and the machine is 2.1's. Orange asks, teal is found, violet is handed over, blue is only the river.
Angles of hands are in turns, clockwise from twelve o'clock.
"""
import json, pathlib, sys, types
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
import machine as M


def _borrow():
    """2.2's kit without its example numbers, which live in a data folder that doesn't travel with us."""
    f = HERE.parents[1] / "02-02-queries-keys-values" / "scenes" / "kit.py"; m = types.ModuleType("kit22"); m.__file__ = str(f); src = "\n".join("TOY, CELLS = {}, []" if l.startswith("TOY = ") else "CUP = BOT = None" if l.startswith("CUP, BOT") else l for l in f.read_text().splitlines())
    exec(compile(src, str(f), "exec"), m.__dict__); return m


K22 = _borrow(); query, key, pair, cell, block, beam, posts, pop, redraw, everything_out, River = (getattr(K22, n) for n in "query key pair cell block beam posts pop redraw everything_out River".split())
ORANGE, TEAL, VIOLET, BLUE, SOFT, PANEL, TEALTEXT, WARM, EDGE = "#FF9F43", "#1FA59A", "#C39BFF", "#3B82F6", "#B9C0D0", "#1B1F2B", "#3CC9BD", "#FFF6DA", "#4A5268"
TEALHAND = "#2CC4B6"
A = lambda x, y: np.array([x, y, 0.]); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
hand = lambda turns, r=1.: r * np.array([np.sin(2 * np.pi * turns), np.cos(2 * np.pi * turns)])
softmax = lambda z: (lambda e: e / e.sum())(np.exp(np.asarray(z, float)))
def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(9)
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; same = dict(zip("one two three four five six seven eight nine ten eleven twelve fifteen fifth".split(), "1 2 3 4 5 6 7 8 9 10 11 12 15 5th".split())); norm = lambda s: (lambda t: same.get(t, t))("".join(c for c in s.lower() if c.isalnum()))
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


# ---------------------------------------------------------------- the headline
def tile(s, x, y, color=INK, size=60, h=1.3, w=2.3, fill=PANEL, width=4):
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.15 * h, stroke_color=color, stroke_width=width, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), label(s, x, y - size * .0034, size, color) if s else VGroup())


class Headline:
    """dog · bites · man · . · Poor · and an empty tile. k is the scale; at(j) is the middle of place j (0 to 5)."""
    WIDE = (2.3, 2.3, 2.3, .8, 2.3, 2.3)
    def __init__(self, y=0., k=1., x=0., order=("dog", "man"), last=True, width=4):
        self.k, self.y, n = k, y, 6 if last else 5; total = sum(self.WIDE[:n]) + .22 * (n - 1); cx = -total / 2; self.xs = []
        for q in self.WIDE[:n]: self.xs.append(x + k * (cx + q / 2)); cx += q + .22
        self.names = [order[0], "bites", order[1], ".", "Poor"]; self.tiles = [tile(s, self.xs[j], y, INK, 60 * k, 1.3 * k, self.WIDE[j] * k, width=max(2, width * k ** .6)) for j, s in enumerate(self.names)]
        if last: self.tiles.append(tile("", self.xs[5], y, DIM, 60 * k, 1.3 * k, 2.3 * k, width=max(2, width * k ** .6)))
        self.nouns = {order[0]: self.tiles[0], order[1]: self.tiles[2]}; self.all = VGroup(*self.tiles)
    def at(self, j, dy=0.): return A(self.xs[j], self.y + dy)
    def swap(self, extra=(), arc=.62):
        """Animations with which the two nouns, and whatever belongs to them, change places. extra: (things of the left noun, things of the right noun)."""
        a, b = (n for n in sorted(self.nouns.values(), key=lambda t: t.get_x())); d = self.xs[2] - self.xs[0]; l, r = (extra or ([], [])); self.names[0], self.names[2] = self.names[2], self.names[0]; self.tiles[0], self.tiles[2] = b, a
        return [m.animate(path_arc=-PI * (arc if m in (a, b) else .16)).shift(D * d) for D, G in ((RIGHT, (a, *l)), (LEFT, (b, *r))) for m in G]
    def answer(self, s, color=GOLD): k = self.k; return tile(s, self.xs[5], self.y, color, 60 * k, 1.3 * k, 2.3 * k, width=max(2, 4 * k ** .6))


def fade(m, f):
    """Dims m to a share f of its own light. set_opacity would also fill lines and light up halos."""
    for q in m.get_family():
        if not hasattr(q, "own"): q.own = (np.array(q.fill_rgbas).copy(), np.array(q.stroke_rgbas).copy())
    t = m.copy()
    for q, o in zip(t.get_family(), m.get_family()):
        for k, n in ((0, "fill_rgbas"), (1, "stroke_rgbas")):
            z = o.own[k].copy(); now = np.array(getattr(o, n)); z[..., :3] = now[..., :3] if now.shape == z.shape else z[..., :3]; z[..., 3] *= f; setattr(q, n, z)
    return Transform(m, t)


def swing(scene, h, t=1.0, extra=(), more=(), arc=.62):
    """The nouns trade places along two arcs that stay visible for a moment."""
    x0, x1, up = h.xs[0], h.xs[2], .65 * h.k; arcs = VGroup(*[ArcBetweenPoints(A(p, h.y), A(q, h.y), angle=-PI * arc, stroke_color=GOLD, stroke_width=5 * h.k ** .5) for p, q in ((x0, x1), (x1, x0))]).set_z_index(-1)
    scene.play(Create(arcs, rate_func=smooth), h.tiles[1].animate(rate_func=there_and_back).scale(.68), *h.swap(extra, arc), *more, run_time=t); scene.play(FadeOut(arcs), run_time=.2)


# ---------------------------------------------------------------- pictures painted afresh for every frame
class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). It is repainted when a number changed. fn(m, c, v) paints on a cairo context whose y runs upwards."""
    def __init__(self, fn, live=False, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32); al = a[..., 3:]; out = np.empty_like(a); out[..., :3] = a[..., 2::-1] / np.maximum(al, 1) * 255; out[..., 3:] = al; self.pixel_array = np.clip(out, 0, 255).astype(np.uint8); return self


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def dot(c, x, y, r, color, a=1., halo=0.):
    for k, o in ((2.6, .10 * halo), (1.8, .18 * halo), (1, 1.)):
        if o > 0: c.new_sub_path(); c.arc(x, y, r * k, 0, 7); ink(c, color, a * o); c.fill()


def face(c, x, y, r, a=1., ticks=12, fill=.55, color=SOFT):
    """A thin pale ring with faint ticks."""
    if a < .004: return
    c.new_sub_path(); c.arc(x, y, r, 0, 7); ink(c, "#191D29", fill * a); c.fill_preserve(); ink(c, color, .62 * a); c.set_line_width(.010 + .014 * r); c.stroke()
    for k in range(ticks): p = hand(k / ticks); l = .10 if k % 3 or r < .5 else .15; stroke(c, [(x + p[0] * r * (1 - l), y + p[1] * r * (1 - l)), (x + p[0] * r * .955, y + p[1] * r * .955)], .008 + .012 * r, color, .55 * a)


def wedge(c, x, y, r, t0, t1, a=1., color=GOLD):
    """The angle from t0 to t1 (in turns, the short way), as a soft gold sector."""
    d = (t1 - t0 + .5) % 1 - .5
    if a < .004 or abs(d) < 1e-4: return
    p = [(x, y)] + [(x + r * hand(t0 + d * u)[0], y + r * hand(t0 + d * u)[1]) for u in np.linspace(0, 1, max(3, int(abs(d) * 90)))]
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); ink(c, color, .30 * a); c.fill(); stroke(c, p[1:], .012 + .022 * r, color, .95 * a)


def needle(c, x, y, r, t, color=INK, a=1., kind="place", w=None):
    """A hand from the centre. kind: place (a plain hand with a light at its tip), ask (open head), found (solid head)."""
    if a < .004 or abs(r) < .01: return
    w = w or .020 + .042 * min(r, 2.2) ** .8; u = hand(t); n = np.array([u[1], -u[0]]); at = lambda s, q=0.: (x + u[0] * r * s + n[0] * q, y + u[1] * r * s + n[1] * q); h = min(.30 * r, .11 + .13 * r)
    if kind == "place": stroke(c, [(x, y), at(1)], w, color, a); dot(c, *at(1), w * 1.05, color, a, 1.)
    elif kind == "ask": stroke(c, [(x, y), at(.985)], w, color, a); stroke(c, [at(1 - h / r, h * .70), at(1), at(1 - h / r, -h * .70)], w, color, a)
    else: stroke(c, [(x, y), at(1 - .8 * h / r)], w, color, a); c.move_to(*at(1)); c.line_to(*at(1 - h * 1.15 / r, h * .58)); c.line_to(*at(1 - h * 1.15 / r, -h * .58)); c.close_path(); ink(c, color, a); c.fill_preserve(); c.set_line_width(.012); c.stroke()
    dot(c, x, y, w * .85, color, a)


# ---------------------------------------------------------------- the field: every word with its own row of clocks, fast ones at the bottom
SPEEDS = 1 / np.array([6., 10., 17., 29., 48., 80., 135., 230.])


def field(c, places, xs, y0, dy, r, a=1., speeds=SPEEDS, rings=.5, lit=None, shine=1., rows=None):
    """places: the place of every word, which may be a fraction while the text slides. The light of a hand depends on where it points, so that waves run through the field.
    lit: {column: (color, kind, strength)}    rows: brightness of each layer"""
    warm, pale = rgb("#FFFBEF"), rgb("#7E89A6")
    for i, (p, x) in enumerate(zip(places, xs)):
        col, kind, k = (lit or {}).get(i, (None, "place", 0.))
        for j, s in enumerate(speeds):
            y = y0 + j * dy; t = p * s; g = (.5 + .5 * np.cos(2 * np.pi * (t - .08))) ** 1.6; al = a * (rows[j] if rows is not None else 1.)
            if al < .004: continue
            c.new_sub_path(); c.arc(x, y, r, 0, 7); ink(c, SOFT, al * (rings * (.20 + .22 * g) + .5 * k)); c.set_line_width(.010); c.stroke()
            color = (pale + (warm - pale) * g) if col is None else rgb(col) * k + (pale + (warm - pale) * g) * (1 - k); o = al * (.45 + .55 * max(g * shine, k)); u = hand(t, r * .90)
            if g > .5 and shine > .1: stroke(c, [(x, y), (x + u[0], y + u[1])], .075 + .05 * g, warm if col is None else color, .13 * o * (g - .5) * 2)
            stroke(c, [(x, y), (x + u[0], y + u[1])], .030 + .022 * g + .012 * k, color, o); dot(c, x + u[0], y + u[1], .034 + .016 * g, color, o)


# ---------------------------------------------------------------- waves and small things
def wave(x0, x1, y, h, period, shift=0., color=INK, width=5, n=240, square=0., **k):
    """square 1: the lamps, on for the second half of each period (the k-th binary digit). square 0: a smooth wave. x runs over places, 16 across the frame."""
    u = np.linspace(x0, x1, n); return polyline(np.column_stack([u, y + h * np.cos(2 * np.pi * (u - shift) / period)]), color, width, **k)


def sheet_note(s, x, y, size=30): return label(s, x, y, size, PENCIL)
def lamp(x, y, r=.27, on=1., color=GOLD):
    return VGroup(Circle(r * 1.55, stroke_width=0, fill_color=color, fill_opacity=.13 * on), Circle(r, stroke_color=mixc(EDGE, color, on), stroke_width=3, fill_color=mixc(PANEL, color, .06 + .90 * on), fill_opacity=1)).move_to([x, y, 0])


def cross(x, y, s=.3, w=9): return VGroup(*[Line(A(x - s, y - s * d), A(x + s, y + s * d), stroke_color=WRONG, stroke_width=w) for d in (1, -1)])
def number(v, d=1): return f"{v + 0:.{d}f}".replace("-", "−") if abs(v) >= .5 * 10 ** -d else f"{0:.{d}f}"


def counter(get, x, y, size=44, color=INK, d=1, weight="BOLD"):
    """A number that follows get()."""
    g = VGroup(); state = [None]
    def up(m):
        s = number(get(), d) if d is not None else f"{int(round(get())):,}"
        if s != state[0]: state[0] = s; m.become(VGroup(label(s, x, y, size, color, weight)))
    g.add_updater(up); return g.update()


def bricks(n, x, y, w=1.3, h=.42, gap=.06, color=GOLD):
    """Surprise in bricks, as in 1.1; the last one may be cut."""
    g = VGroup(); k = 0
    while n > .02: f = min(1, n); g.add(RoundedRectangle(width=w, height=max(.03, h * f), corner_radius=.05 * f, stroke_width=0, fill_color=color, fill_opacity=.95).move_to([x, y + k * (h + gap), 0], aligned_edge=DOWN)); k += 1; n -= 1
    return g


def bag(x, y, s=1.):
    """An open cloth bag."""
    p = [A(-1.5, 1.0), A(-1.75, -.2), A(-1.45, -1.25), A(0, -1.5), A(1.45, -1.25), A(1.75, -.2), A(1.5, 1.0)]; b = VMobject(stroke_color=SOFT, stroke_width=5, fill_color="#232838", fill_opacity=.45).set_points_smoothly(p); back = Ellipse(width=3.0, height=.62, stroke_color=SOFT, stroke_width=4, fill_color="#12151E", fill_opacity=1).shift(UP * 1.0); front = Arc(1, PI, PI, stroke_color=SOFT, stroke_width=5).stretch(1.5, 0).stretch(.31, 1).move_to(A(0, 1.0 - .155))
    return VGroup(back, b, front).scale(s, about_point=ORIGIN).shift(A(x, y))


# ---------------------------------------------------------------- GPT-2's places
SPOTS = np.array(json.loads((DATA / "places.json").read_text())["points"])[:1023]


def spiral_view(turn, tilt=20., zoom=.92, x=0., y=0.):
    """Screen positions and depth of all places. The third direction, along which the spiral climbs, stays nearly upright."""
    p = SPOTS.copy(); p[:, 2] *= 1.0; a, t = np.radians(turn), np.radians(tilt); u, v, z = p.T; X, Y = u * np.cos(a) - v * np.sin(a), u * np.sin(a) + v * np.cos(a); return np.column_stack([x + 1.62 * zoom * X, y + zoom * (z * np.cos(t) + Y * np.sin(t)), -Y * np.cos(t) + z * np.sin(t)])


def machine(**k): return M.Machine(**k)
