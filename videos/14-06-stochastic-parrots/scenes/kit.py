"""Pieces shared by the scenes of 14.6. The strokes, `Painted`, `Film` and `Word` come from 14.4's kit.

A scene here is one painted film: `film(c, s)` paints the moment s (seconds on the narration's clock) from nothing but s, so any moment can be looked at alone.
    house, front, drips, evening        the palm house; `front` is the layer of big leaves that reaches into the frame, `evening` its light (0 copper, 1 lamps on)
    swing, tilt, restless               how a perch moves: `swing` sums up landings, each of which tips it and dies away; `restless` never settles
    perch, pair, on_bar, pillars        the scorecard. Angles are positive when the left side, "for", hangs lower
    grey                                the parrot with the two words. face: 1 looks right, -1 left, 0 at us
    bird, tiny                          the messengers. WHO: moss (sturdy, exact, spectacles), coral (thin, in a hurry), cream (vain, with a crest), plum (small, shy, big eyes)
    card, bubble, grape, banana, hand   what they carry and ask for
Works without data/word_times.json, for stills. Gold only for the parrot's perch in section 8 and for the disc and Texas on their cards, red only for the wrong number. No blue.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
_read = lambda n: json.loads((DATA / n).read_text()) if (DATA / n).exists() else {}; HEARD = _read("word_times.json"); GUESS = _read("estimated_times.json")          # GUESS: lines that aren't recorded yet, see experiments/clock.py
TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT, RED, BRASS, GOLDEN = "#E2D6CB", "#171019", "#FFC977", "#F8EDD6", "#1F1A1C", "#FF4D5E", "#D9A448", "#FFE680"
_C = {}
def rgb(c):
    if isinstance(c, np.ndarray): return c
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / max(b - a, 1e-6))); mix = lambda a, b, t: rgb(a) * (1 - t) + rgb(b) * t; lerp = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(11).random((900, 6)); sin, cos = np.sin, np.cos
SHARED = {"ill": ("illustration", 30, SOFT), "ours": ("our judgement", 34, "#5A2E1E"), "for": ("for", 60, "#F1DDB0"), "against": ("against", 60, "#F1DDB0"),
          "p1": ("cost", 60, "#4A2A1E"), "p2": ("records", 60, "#4A2A1E"), "p3": ("bias", 60, "#4A2A1E"), "p4": ("fluent text", 60, "#4A2A1E"), "p4a": ("what we do", 60, "#4A2A1E"), "p4b": ("what it does", 60, "#4A2A1E")}


class Film(TimedScene):
    """TEXTS: name -> (words, size, colour). self.t("c1", "outside") is the moment that word of line c1 is spoken."""
    T, END, sid, TEXTS = {}, 1., "", {}
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        said = HEARD.get(self.sid, {}).get(line) or GUESS[self.sid][line]["words"]; hits = [s for w, s in said if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in said]}")
        return self.T[line] + hits[nth - 1] + d
    def ready(self): self.w = {k: Word(*v) for k, v in (SHARED | self.TEXTS).items()}; self.cues(); return self
    def cues(self): pass
    def construct(self):
        self.ready(); self.p = Painted(lambda m, c, v: (setattr(self, "m", m), self.film(c, m.time))); self.add(self.p); n = int(self.END // 4)
        for k in range(1, n): self.until(4. * k)
        self.until(self.END); print("animations:", self.renderer.num_plays)
    def plate(self, c, k, x, y, a=1., z=1., side=0, solid=.86):
        """Words on a dark plate. side -1: x is the left edge, 1: the right edge."""
        if a < .01: return
        w = self.w[k]; z = min(z, 13.0 / w.w); W, H = w.w * z + .42 * max(z, .7), w.cap * z * 1.25 + .36 * max(z, .7); X = x - side * W / 2; box(c, X, y - .06 * w.cap * z, W, H, .14, NIGHT, solid * a); w.draw(c, X, y, z, a)
    def tag(self, c, k="ill", a=1., side=-1): self.plate(c, k, 6.80 * side, -3.66, a, .8, side)
    def src(self, c, k, a=1.): self.plate(c, k, 6.80, -3.62, a, 1, 1)
    def during(self, s, a, b, i=.3, o=.25): return ease(a, a + i, s) * (1 - ease(b - o, b, s))
    def over(self, c, a, fn):
        """Paint fn over what is there, at strength a. Used for every change of picture."""
        if a < .01: return
        if a > .99: fn(); return
        c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(a)


    def cuts(self, c, s, *shots):
        """Pictures one after another: (moment, fn). A big leaf sweeps across at each change, so that no two pictures ever lie on top of each other."""
        i = max(k for k, (t0, _) in enumerate(shots) if s >= t0 or k == 0); shots[i][1](c, s)
        for k, (t0, _) in enumerate(shots[1:]):
            u = (s - t0) / .42
            if abs(u) < 1: d = 1 if k % 2 == 0 else -1; c.save(); c.scale(d, 1); c.translate(u * 23, 1.2 * u); c.rotate(.10 + .12 * u); leaf(c, -15.5, 0, 31, 0, ("#3D6B3C", "#355F3A", "#46733C")[k % 3], .42, 1., lit=.45, drops=30, seed=9 * k); c.restore()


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
def bez(c, pts):
    """A closed outline: a start and then triples of control points."""
    c.new_path(); c.move_to(*pts[0]); [c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2]) for i in range(1, len(pts) - 2, 3)]; c.close_path()
def fillbez(c, pts, color, a=1.): ink(c, color, a); bez(c, pts); c.fill()
GREEN = dict(col="#37513E", edge="#C9974E")          # the dark board, on which white bars stand out
def cloud(c, x, y, r, t, col, a=1.):
    """A puff of exhaust with the area of a disc of radius r (about)."""
    for q, dy in ((mix(col, "#2A1812", .30), -.05), (col, 0)): [disc(c, x + r * X + .03 * r * sin(t + i), y + r * (Y + dy), r * R, q, a) for i, (X, Y, R) in enumerate(((-.62, -.15, .46), (-.18, .22, .60), (.38, .16, .54), (.74, -.20, .40), (.10, -.28, .50), (-.30, -.30, .46), (.45, -.32, .42)))]
    disc(c, x - .30 * r, y + .42 * r, .24 * r, mix(col, "#FFFFFF", .25), .5 * a)
def tick(c, x, y, k, f, color="#4F8A5E", w=.16):
    if f < .01: return
    p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = f * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else [])
    with at(c, x, y, k): line(c, q, w, color)


# ---------------------------------------------------------------- the palm house
IRON, F = "#2C4336", 6.
CAMS = {"nave": (2., -.75), "high": (6.4, .75), "low": (.7, -2.35)}          # height of the eye, and of the horizon: on the path, on the gallery of the stair, on the floor
COPPER = dict(sky=("#8E4B38", "#D07F4C", "#F6BE7C", "#FFD9A0", "#C58A56"), haze="#F2B173", pane=("#7C4436", "#FFCB88"), light="#FFC27A", beam="#FFB766", trees="#B5774A", glow="#FFE6B4", top="#2A1712", green=0.)
MORNING = dict(sky=("#D9C88C", "#EEDFA4", "#FBF0C4", "#FFF8DC", "#D8CE90"), haze="#EFE6B6", pane=("#B9B77E", "#FFF6CF"), light="#FFF3B4", beam="#FFF2C0", trees="#A9B070", glow="#FFFDEE", top="#4A4526", green=.30)
V = dict(eye=2., hy=-.75, pal=COPPER)          # what the still that is being painted looks like
HAZE = "#F2B173"
def P(X, Y, Z): return X / Z * F, (Y - V["eye"]) / Z * F + V["hy"]
def _arch(Z, n=18):
    """One iron arch: two columns and a round roof, seen from inside."""
    return [P(-6, 0, Z)] + [P(-6 * cos(a), 5 + 6 * sin(a), Z) for a in np.linspace(0, PI, n + 1)] + [P(6, 0, Z)]
def frond(c, x, y, L, ang, droop, col, a=1., n=24, lw=.30, seed=0, light=None, lit=.3):
    """A feathered palm leaf: a bent rib with leaflets on both sides."""
    light = light or V["pal"]["light"]; pts = []; X, Y, u = x, y, ang
    for i in range(n + 1): pts.append((X, Y, u)); X += L / n * cos(u); Y += L / n * sin(u); u -= droop / n * (1 if cos(ang) >= 0 else -1) * (.5 + i / n)
    for i in range(2, n + 1):
        X, Y, u = pts[i]; f = i / n; l = L * lw * (sin(PI * min(1, f * .86 + .12))) ** .8; w = L * .028 * (1 - .4 * f)
        for s in (-1, 1):
            v = u + s * (1.12 - .55 * f) + .10 * (U[(i * 5 + seed) % 900, 1] - .5); tx, ty = X + l * cos(v), Y + l * sin(v) - .16 * l; nx, ny = -sin(v) * w, cos(v) * w; q = lit * (.35 + .65 * (s > 0) * (sin(v) > -.3)) * (.5 + .5 * U[(i + seed) % 900, 2])
            ink(c, mix(col, light, q), a); c.move_to(X - nx, Y - ny); c.curve_to(X + .4 * l * cos(v) - nx, Y + .4 * l * sin(v) - ny, tx, ty, tx, ty); c.curve_to(tx, ty, X + .4 * l * cos(v) + nx, Y + .4 * l * sin(v) + ny, X + nx, Y + ny); c.close_path(); c.fill()
    for i in range(n): line(c, [pts[i], pts[i + 1]], L * .022 * (1.2 - i / n), mix(col, light, .35 * lit + .12), a)
def palm(c, x, y, h, k, col, seed=0, lean=0., lit=.3, n=11):
    """A trunk with rings, and a crown."""
    top = (x + lean, y + h); w = .16 * k; tr = mix("#5B3A2A", col, .30)
    X = lambda q: x + lean * q * q; W = lambda q: w * (1.25 - .4 * q); L, R = [(X(q) - W(q), y + h * q) for q in np.linspace(0, 1, 12)], [(X(q) + W(q), y + h * q) for q in np.linspace(1, 0, 12)]; poly(c, L + R, mix(tr, "#E8A86A", .10 + .15 * lit)); c.save(); c.move_to(*L[0]); [c.line_to(*q) for q in L[1:] + R]; c.close_path(); c.clip()
    for i in range(int(h / (.17 * k))): q = (i + .5) * .17 * k / h; ink(c, mix(tr, "#1E1410", .45), .55); c.set_line_width(.035 * k); c.move_to(X(q) - w * 1.4, y + h * q + .05 * k); c.curve_to(X(q) - .5 * w, y + h * q - .03 * k, X(q) + .5 * w, y + h * q - .03 * k, X(q) + w * 1.4, y + h * q + .05 * k); c.stroke()
    line(c, [(X(q) + (.72 * W(q) if x < 0 else -.72 * W(q)), y + h * q) for q in np.linspace(0, 1, 12)], .30 * w, "#F2B173", .22); c.restore()
    for i in range(n): q = U[(seed * 17 + i) % 900]; a = lerp(-.25, PI + .25, (i + .5 * q[0]) / (n - .5)); frond(c, *top, k * (1.5 + .5 * q[1]), a, 1.5 + .7 * q[2], mix(col, "#1B2A1E", .25 * q[3]), n=18, seed=i * 7 + seed, lit=lit)
def leaf(c, x, y, L, turn, col="#3D6B3C", wide=.30, a=1., light="#FFC57E", lit=.4, drops=0, seed=0):
    """A leaf as big as a door, from its stalk at (x, y): pale rib, veins, a warm rim, splits at the edge."""
    with at(c, x, y, L, turn):
        out = [(0, 0), (.10, wide * .75), (.32, wide * 1.12), (.55, wide * .98), (.80, wide * .80), (.94, .10), (1, 0), (.94, -.10), (.80, -wide * .80), (.55, -wide * .98), (.32, -wide * 1.12), (.10, -wide * .75), (0, 0)]
        c.save(); g = cairo.LinearGradient(0, wide, 0, -wide); [g.add_color_stop_rgba(p, *mix(col, k, q), a) for p, k, q in ((0, light, lit * .9), (.35, light, lit * .35), (.5, "#152018", .30), (.56, col, .1), (1, "#152018", .42))]; bez(c, out); c.set_source(g); c.fill_preserve(); c.clip()
        for i in range(1, 15):
            f = i / 15
            for s in (-1, 1): ink(c, mix(col, light, .45 * lit + .18), .55 * a); c.set_line_width(.0055); c.move_to(f * .95, 0); c.curve_to(f * .95 + .05, s * wide * .45, f * .95 + .12, s * wide * .8, f * .95 + .20, s * wide * 1.2); c.stroke(); ink(c, "#152018", .20 * a); c.set_line_width(.018); c.move_to(f * .95 + .014, 0); c.curve_to(f * .95 + .064, s * wide * .45, f * .95 + .134, s * wide * .8, f * .95 + .214, s * wide * 1.2); c.stroke()
        c.restore(); ink(c, mix(col, light, .75), .55 * a * (lit + .2)); c.set_line_width(.007); c.new_path(); c.move_to(*out[0]); c.curve_to(*out[1], *out[2], *out[3]); c.curve_to(*out[4], *out[5], *out[6]); c.stroke(); line(c, [(-.12, 0), (.5, .004), (.97, 0)], .017, mix(col, "#F3D79A", .55), a)
        for i in range(drops): q = U[(seed + 31 * i) % 900]; X, Y = .15 + .7 * q[0], (q[1] - .5) * wide * 1.3; r = .008 + .010 * q[2]; disc(c, X, Y - .003, r, "#152018", .45 * a); disc(c, X, Y, r, mix(col, "#FFE3B0", .5), .85 * a); disc(c, X - .3 * r, Y + .35 * r, .35 * r, "#FFFBEA", a)
def _stairs(c, X0=3.5, Z0=10., R=1.25, H=8.2, turns=2.3, n=46):
    """The spiral staircase in dark green iron."""
    pt = lambda r, a, y: P(X0 + r * cos(a), y, Z0 + r * sin(a)); al = lambda i: .6 + 2 * PI * turns * i / n; Y = lambda i: H * i / n; col = mix(IRON, HAZE, .10)
    back = lambda i: sin(al(i)) > 0
    for side in (True, False):
        if not side: line(c, [P(X0, 0, Z0), P(X0, H + 1.2, Z0)], .13, mix(IRON, "#0F1A14", .3)); line(c, [P(X0 - .03, 0, Z0), P(X0 - .03, H + 1.2, Z0)], .035, mix(IRON, HAZE, .6))
        for i in range(n):
            if back(i) != side: continue
            u, v = al(i), al(i + 1.1); tone = mix(col, HAZE, .28 if side else 0); poly(c, [pt(.08, u, Y(i)), pt(R, u, Y(i)), pt(R, v, Y(i)), pt(.08, v, Y(i))], mix(tone, "#E8A86A", .25)); line(c, [pt(R, u, Y(i)), pt(R, v, Y(i))], .045, tone); line(c, [pt(R, u, Y(i)), pt(R, u, Y(i) + 1.05)], .022, tone); line(c, [pt(R, u, Y(i) + 1.05), pt(R, al(i + 1), Y(i + 1) + 1.05)], .05, mix(tone, HAZE, .22))
def _clump(c, x, y, k, col, seed, lit=.3, n=9):
    for i in range(n): q = U[(seed * 23 + i) % 900]; frond(c, x + .25 * k * (q[3] - .5), y, k * (.9 + .5 * q[1]), lerp(.15, PI - .15, (i + q[0] * .6) / n), 1.5, mix(col, "#1B2A1E", .35 * q[2]), n=13, lw=.24, seed=seed + 5 * i, lit=lit)
def pot(c, x, y, k, a=1.):
    c.save(); c.translate(x, y); c.scale(k, k); g = cairo.LinearGradient(-.6, 0, .6, 0); [g.add_color_stop_rgba(p, *rgb(q), a) for p, q in ((0, "#D98A58"), (.4, "#B9603C"), (1, "#6A3226"))]; c.set_source(g); poly_ = [(-.55, .9), (.55, .9), (.40, 0), (-.40, 0)]; c.move_to(*poly_[0]); [c.line_to(*p) for p in poly_[1:]]; c.close_path(); c.fill(); c.set_source(g); rounded(c, 0, .95, 1.3, .26, .06); c.fill(); rect(c, 0, .80, 1.08, .05, "#4A2018", .35 * a); c.restore()
def _house(c, cam="nave", pal=COPPER):
    V.update(eye=CAMS[cam][0], hy=CAMS[cam][1], pal=pal); HAZE = pal["haze"]; dy = CAMS[cam][1] + .75
    fade(c, 0, 0, 20, 12, [(p, k, 1) for p, k in zip((0, .35, .55, .7, 1), pal["sky"])]); sx, sy = -.25, .25 + dy; glow(c, sx, sy, 7., pal["glow"], .95)
    c.push_group(); [disc(c, -8 + 16 * U[600 + i, 0], dy - .75 - (.9 if cam == "high" else 0) + .5 * U[600 + i, 1] ** 2, .25 + .55 * U[600 + i, 2], pal["trees"]) for i in range(44)]; c.pop_group_to_source(); c.paint_with_alpha(.38)     # trees outside, lost in the haze
    Zs = [4.2, 5.4, 6.9, 8.7, 10.8, 13.2, 16, 19.5]; r = np.random.default_rng(5)
    for i in range(len(Zs) - 1, 0, -1):                       # panes from far to near
        A, B = _arch(Zs[i]), _arch(Zs[i - 1])
        for j in range(len(A) - 1):
            v = r.random(); mid = (A[j][1] + B[j][1]) / 2; low = clip(1 - abs(mid) / 6); poly(c, [A[j], A[j + 1], B[j + 1], B[j]], mix(mix(*pal["pane"], low), "#FFF0C8", .45 * v ** 3), .20 + .28 * v)
            if v > .80: poly(c, [(lerp(A[j][0], B[j][0], .2), lerp(A[j][1], B[j][1], .2)), (lerp(A[j + 1][0], B[j + 1][0], .2), lerp(A[j + 1][1], B[j + 1][1], .2)), (lerp(A[j + 1][0], B[j + 1][0], .5), lerp(A[j + 1][1], B[j + 1][1], .5)), (lerp(A[j][0], B[j][0], .5), lerp(A[j][1], B[j][1], .5))], "#FFF6DC", .22)
        for j in range(1, len(A) - 1): line(c, [A[j], B[j]], .20 / Zs[i] * 1.2, mix(IRON, HAZE, .15 + .028 * Zs[i]), .85)
        for q in (.33, .66): line(c, [(lerp(A[j][0], B[j][0], q), lerp(A[j][1], B[j][1], q)) for j in range(len(A))], .07 / Zs[i] * 2, mix(IRON, HAZE, .25 + .025 * Zs[i]), .55)
        line(c, A, .75 / Zs[i], mix(IRON, HAZE, .05 + .03 * Zs[i])); line(c, [(x * .995, y - .012) for x, y in A], .16 / Zs[i], mix(IRON, "#FFD49A", .6), .7)
    glow(c, sx, sy, 4.6, "#FFE9BC", .75); disc(c, sx, sy, .34, "#FFF8E4", .95); glow(c, sx, sy, 1.7, "#FFF6DC", .9)
    E = _arch(19.5)                                            # the round end window
    for j in range(2, len(E) - 2, 2): line(c, [P(0, 5, 19.5), E[j]], .028, mix(IRON, HAZE, .45))
    line(c, [P(-6, 5, 19.5), P(6, 5, 19.5)], .05, mix(IRON, HAZE, .4)); [line(c, [P(X, 0, 19.5), P(X, 5, 19.5)], .03, mix(IRON, HAZE, .45)) for X in (-4, -2, 0, 2, 4)]
    line(c, _arch(4.2), .19, mix(IRON, "#1A2A20", .3))
    poly(c, [P(-6.4, 0, 20), P(6.4, 0, 20), P(9, 0, 2.6), P(-9, 0, 2.6)], "#4A4A2C"); Z = 20.
    k = 0
    while Z > 2.4:                                             # the tiled path, wet
        z2 = Z / 1.09
        for j in range(6):
            X = -1.8 + .6 * j; wet = clip(1.15 - abs(P(X + .3, 0, Z)[0] - sx) / (1.1 + 9 / Z)); poly(c, [P(X, 0, Z), P(X + .6, 0, Z), P(X + .6, 0, z2), P(X, 0, z2)], mix(mix("#8F4E34" if (j + k) % 2 else "#D8AE7C", "#3A241C", .25 + .25 * (Z < 6)), "#FFE8B8", .62 * wet * (.6 + .4 * U[k * 7 + j, 0])))
        line(c, [P(-1.8, 0, Z), P(1.8, 0, Z)], .10 / Z, "#4A2C20", .5); Z = z2; k += 1
    [line(c, [P(X, 0, 20), P(X, 0, 2.4)], .06, "#6E5236") for X in (-1.85, 1.85)]
    V["g"] = 0; G = ("#6E8348", "#5E7A42", "#4C6C3C", "#3F6238", "#355632")
    for i, (z, sd) in enumerate(((17, 1), (14, 2), (11.4, 3), (9.2, 4), (7.4, 5))):
        col = mix(mix(G[i], "#9AB860", pal["green"]), HAZE, .42 - .09 * i); lit = .42 - .03 * i; k = 11 / z
        for s in (-1, 1):
            if s > 0 and i == 3 and cam != "high": _stairs(c)
            for q in range(3): x, y = P(s * (2.4 + 1.25 * q + .4 * U[sd * 9 + q, 1]), 0, z - .4 * q); _clump(c, x, y - .05, k * (.75 + .25 * U[sd * 5 + q, 0]), mix(col, "#C98A4C", .15 * (q == 1)), sd * 10 + q + (s > 0) * 40, lit)
            if not (s > 0 and i in (2, 3) and cam != "high"): x, y = P(s * (4.3 + .5 * U[sd, 2]), 0, z); palm(c, x, y, k * (3.0 + 1.3 * U[sd + 20 * (s > 0), 3]), k * 1.15, col, sd + 11 * (s > 0), -s * .35 * k, lit)
    for x, z, kk in ((-2.35, 8.4, 1.), (2.3, 7.2, 1.), (-2.6, 5.7, 1.1), (2.65, 5.3, 1.)): X, Y = P(x, 0, z); q = 6.2 / z * kk; _clump(c, X, Y + .9 * q, q * 1.15, "#5C7D40", int(z * 7), .45, 11); pot(c, X, Y, q)
    for q in range(9): s = -1 if q % 2 else 1; x, y = P(s * (4.6 + .62 * q), 0, 6.6 - .22 * q); _clump(c, x, y - .25, 1.9 + .35 * U[90 + q, 0], mix(("#48683A", "#5A7A40", "#3C5F38")[q % 3], "#9AB860", pal["green"]), 60 + q, .32, 12)
    c.set_operator(cairo.OPERATOR_SCREEN)                      # light that falls in low, through the end window and the roof
    for i in range(7):
        q = U[820 + i]; u = -2.7 + .62 * i + .2 * q[0]
        for z in range(6): w = (.10 + .10 * q[1]) * (z + 1) / 6; g = cairo.RadialGradient(sx, sy, .5, sx, sy, 11); [g.add_color_stop_rgba(p, *rgb(pal["beam"]), v / 5) for p, v in ((0, 0), (.12, .20), (.5, .12), (1, 0))]; c.set_source(g); c.move_to(sx, sy); c.line_to(sx + 12 * cos(u - w), sy + 12 * sin(u - w)); c.line_to(sx + 12 * cos(u + w), sy + 12 * sin(u + w)); c.close_path(); c.fill()
    c.set_operator(cairo.OPERATOR_OVER); fade(c, 0, -4.2, 20, 4, [(0, "#1E1410", 0), (1, "#1E1410", .55 - pal["green"])]); fade(c, 0, 5, 20, 3.4, [(0, pal["top"], .55), (1, pal["top"], 0)])
def _above(c, pal=COPPER):
    """Lying on the path and looking up: trunks run together towards the round glass roof."""
    V.update(pal=pal); ox, oy = 0., .5; hz = pal["haze"]; fade(c, 0, 0, 20, 12, [(0, pal["sky"][1], 1), (1, pal["sky"][2], 1)]); glow(c, ox - 1.5, oy + .8, 8, pal["glow"], .95); R = [.55, 1.25, 2.1, 3.2, 4.7, 6.8, 9.6]; n = 24; pt = lambda r_, u: (ox + 1.12 * r_ * cos(u), oy + r_ * sin(u)); r = np.random.default_rng(8)
    for a_, b_ in zip(R, R[1:]):
        for j in range(n): u, v = 2 * PI * j / n, 2 * PI * (j + 1) / n; g = r.random(); poly(c, [pt(a_, u), pt(a_, v), pt(b_, v), pt(b_, u)], mix(mix(*pal["pane"], .8), "#FFFBE4", .5 * g ** 2), .10 + .30 * g)
    for j in range(n): u = 2 * PI * j / n; line(c, [pt(.55, u), pt(9.6, u)], .05 if j % 2 else .10, mix(IRON, hz, .28), .9)
    for i, q_ in enumerate(R): line(c, [pt(q_, u) for u in np.linspace(0, 2 * PI, 60)], .05 + .025 * i, mix(IRON, hz, .30 - .04 * i)); line(c, [pt(q_ * .99, u) for u in np.linspace(0, 2 * PI, 60)], .015 + .006 * i, "#FFE9BE", .6)
    for i, (u, L, far) in enumerate(((.35, 7.6, 1), (2.75, 7.8, 1), (1.25, 5.2, 1), (1.95, 5.4, 1), (3.62, 8.6, 0), (5.75, 8.6, 0), (4.35, 6.4, 0), (5.1, 6.3, 0))):
        x0, y0 = ox + 1.3 * L * cos(u), oy + L * sin(u); f = .50 if far else .60; x1, y1 = lerp(x0, ox, f), lerp(y0, oy, f); nx, ny = -sin(u), cos(u); w0, w1 = (.42, .15) if far else (.62, .20); tr = mix("#5B3A2A", hz, .25 * far)
        poly(c, [(x0 + nx * w0, y0 + ny * w0), (x0 - nx * w0, y0 - ny * w0), (x1 - nx * w1, y1 - ny * w1), (x1 + nx * w1, y1 + ny * w1)], tr)
        for k in range(18): g = (k + .5) / 18; g = 1 - (1 - g) ** 1.6; X, Y, W = lerp(x0, x1, g), lerp(y0, y1, g), lerp(w0, w1, g); line(c, [(X + nx * W, Y + ny * W), (X - nx * W, Y - ny * W)], .05 * (1.3 - g), mix(tr, "#1E1410", .45), .55)
        col = mix(mix("#4C6C3C", "#9AB860", pal["green"]), hz, .22 * far)
        for k in range(13): v = 2 * PI * k / 13 + .3 * U[i * 13 + k, 0]; frond(c, x1, y1, (1.9 if far else 2.5) * (.85 + .3 * U[i * 13 + k, 1]), v, .5, mix(col, "#1B2A1E", .35 * U[i * 13 + k, 2]), n=18, seed=i * 9 + k, lit=.45)
        disc(c, x1, y1, .20, mix(col, "#5B3A2A", .5))
def _place(m, cam, day):
    pal = MORNING if day == 0 else COPPER; return still(m, f"{cam}{day}", (lambda q: _above(q, pal)) if cam == "up" else (lambda q: _house(q, cam, pal)), 1.25)
def house(m, c, t, zoom=1., px=0., py=0., dim=0., day=1., cam="nave"):
    """The place. px, py: where the middle of the frame looks. dim: how far it steps back behind what is in front of it. day: 0 morning, 1 copper evening. cam: nave, high (from the gallery), low (from the floor), up (flat on the back)."""
    zoom = max(zoom, 1.); lim = 8.89 - 7.111 / zoom, 5. - 4. / zoom; c.save(); c.scale(zoom, zoom); c.translate(-clip(px, -lim[0], lim[0]), -clip(py, -lim[1], lim[1])); day < .995 and lay(m, c, _place(m, cam, 0)); day > .005 and lay(m, c, _place(m, cam, 1), day if day < .995 else 1.); c.restore()
    for i in range(34): q = U[440 + i]; x = -7 + ((14 * q[0] + (.05 + .10 * q[1]) * t) % 14); y = -3.6 + 6.8 * q[2] + .25 * sin(.4 * t + 9 * q[3]); disc(c, x, y, .012 + .016 * q[4], "#FFE9BE", (.25 + .35 * sin(.9 * t + 9 * q[5]) ** 2))
    dim > .01 and rect(c, 0, 0, 20, 12, "#2A1812", .62 * dim)
def evening(c, f):
    """From copper (0) to the blue-free dark of a warm night (1). Call it after `front`, and paint the lamps on top of it."""
    if f > .01: c.set_operator(cairo.OPERATOR_MULTIPLY); rect(c, 0, 0, 20, 12, mix("#FFFFFF", "#7A4A52", clip(f))); c.set_operator(cairo.OPERATOR_OVER)
FRONT = ((-8.2, -4.6, 4.7, .95, "#2F5836", .26, .30), (-8.4, 1.6, 3.9, .28, "#3E6B3A", .24, .5), (8.3, -4.7, 4.6, 2.32, "#31593A", .26, .22), (8.5, 2.4, 3.7, 3.02, "#3A6438", .25, .34), (-3.9, -5.6, 3.0, 1.95, "#294C30", .30, .2), (4.8, -5.7, 3.0, 1.15, "#294C30", .30, .2), (-7.6, 5.0, 3.1, -.85, "#33583A", .27, .28), (7.8, 5.1, 3.2, -2.25, "#33583A", .27, .22))
def front(m, c, t, push=0., a=1., which=range(8), k=1.):
    """The big wet leaves at the edges of the frame. push: 0 they reach in, 1 they are out of the way."""
    for i in which:
        x, y, L, u, col, wide, lit = FRONT[i]; s = still(m, f"leaf{i}", lambda q: leaf(q, -3.2, 0, 6., 0, col, wide, 1., lit=lit, drops=26, seed=40 * i), .9); d = push * 3.2; z = L / 6. * k
        c.save(); c.translate(x - d * cos(u), y - d * sin(u)); c.rotate(u + .022 * sin(.55 * t + 1.7 * i)); c.scale(z, z); c.translate(3.2, 0); lay(m, c, s, a); c.restore()
def drips(c, t, a=1., n=7):
    """Water from the panes, each drop with a small splash."""
    for i in range(n):
        q = U[120 + i]; T = 2.4 + 2.5 * q[0]; f = (t + 9 * q[1]) % T; j = int((t + 9 * q[1]) // T); x = -6.2 + 12.4 * U[(130 + 11 * i + j) % 900, 0]; y0, y1 = 4.3, -2.6 - 1.1 * q[2]
        if f < .7: y = lerp(y0, y1, (f / .7) ** 2); line(c, [(x, y), (x, y + .20)], .030, "#FFF0CC", .8 * a)
        elif f < 1.2: g = (f - .7) / .5; [disc(c, x + s * .26 * g, y1 + (1.5 - abs(s)) * g * (1 - g), .024, "#FFF0CC", (1 - g) * a) for s in (-1, -.4, .3, .9)]; c.save(); c.translate(x, y1); c.scale(1, .3); c.new_path(); ink(c, "#FFF0CC", .6 * (1 - g) * a); c.set_line_width(.03); c.arc(0, 0, .30 * g + .02, 0, 7); c.stroke(); c.restore()


# ---------------------------------------------------------------- how a perch moves
tilt = lambda load: .17 * np.tanh(load / 1.8)                       # load: weight on the left minus weight on the right, a messenger weighs 1
def swing(s, landings, start=0., period=1.9, damp=.17):
    """The angle at moment s. landings: (moment, change of the resting angle). Each tips the bar past its new rest, and that dies away in about four swings."""
    w = 2 * PI / period; wd = w * np.sqrt(1 - damp ** 2); out = start
    for t0, d in landings:
        if s > t0: u = s - t0; out += d * (1 - np.exp(-damp * w * u) * (cos(wd * u) + damp * w / wd * sin(wd * u)))
    return float(out)
def nudge(s, t0, k=.05, period=1.9, damp=.17):
    """A push that leaves no change of its rest: somebody takes off, or the wind."""
    u = s - t0; w = 2 * PI / period; return 0. if u < 0 else float(k * np.exp(-damp * w * u) * sin(w * u))
restless = lambda s, k=.13, period=3.6: float(k * sin(2 * PI * s / period) * (.86 + .14 * sin(.37 * s)))     # the half that doesn't settle
def on_bar(x, y, ang, d): return x + d * cos(ang), y + d * sin(ang)
def _brass(c, w, h, gold=0., a=1.):
    g = cairo.LinearGradient(0, h / 2, 0, -h / 2); [g.add_color_stop_rgba(p, *mix(k, q, gold), a) for p, k, q in ((0, "#C08B45", "#FFE27A"), (.28, "#E9C485", "#FFF6C8"), (.55, "#9C6A35", "#F0B83A"), (1, "#4F2F1C", "#A8701E"))]; c.set_source(g); rounded(c, 0, 0, w, h, h / 2); c.fill()
def chain(c, x, y0, y1, k=1., gold=0., a=1.):
    n = max(1, int(abs(y1 - y0) / (.17 * k))); d = (y1 - y0) / n
    for i in range(n):
        y = y0 + (i + .5) * d; col = mix("#A87A42", "#FFD95A", gold)
        if i % 2: line(c, [(x, y - .60 * d), (x, y + .60 * d)], .045 * k, mix(col, "#FFF0CC", .25), a)
        else: c.save(); c.translate(x, y); c.scale(.62, 1); c.new_path(); ink(c, "#3A2418", a); c.set_line_width(.065 * k); c.arc(0, 0, .085 * k, 0, 7); c.stroke_preserve(); ink(c, col, a); c.set_line_width(.040 * k); c.stroke(); c.restore()
def enamel(c, w, x, y, k=1., a=1., turn=0., gold=0.):
    """A cream enamel plate with a green rim and two screws."""
    if a < .01: return
    W, H = w.w * k + .62 * k, w.cap * k + .42 * k
    with at(c, x, y, 1, turn): box(c, .04, -.06, W, H, .12 * k, "#1A100C", .5 * a); box(c, 0, 0, W, H, .12 * k, "#F6E9CC", a, mix("#3F5B43", "#E8B83A", gold), .055 * k); box(c, 0, H * .20, W * .93, H * .42, .1 * k, "#FFFDF2", .55 * a); w.draw(c, 0, 0, k, a); [disc(c, s * (W / 2 - .15 * k), 0, .042 * k, "#8C6A3E", a) for s in (-1, 1)]
def perch(c, x, y, w, ang=0., top=4.6, word=None, k=1., gold=0., a=1., sway=0., plate=1., drop=.62):
    """A brass bar on one chain. (x, y) is the middle of the bar, top is where the chain comes from. Birds stand at on_bar(x, y, ang, d)."""
    if a < .01: return
    a < .99 and c.push_group(); A = 1. if a < .99 else a
    gold > .02 and glow(c, x, y, w * .62, "#FFDC70", .55 * gold); chain(c, x, top, y + .20 * k, k, gold, A)
    word is not None and hang(c, x, y, word, ang, k, gold, plate * A, drop)
    with at(c, x, y, 1, ang):
        c.save(); c.translate(.03, -.07 * k); rounded(c, 0, 0, w, .13 * k, .065 * k); ink(c, "#1A100C", .45 * A); c.fill(); c.restore(); _brass(c, w, .15 * k, gold, A)
        for s in (-1, 1): X = s * w / 2; disc(c, X, 0, .135 * k, "#4F2F1C", A); disc(c, X, 0, .118 * k, mix("#C08B45", "#FFD24A", gold), A); disc(c, X - .035 * k, .045 * k, .042 * k, "#FFF3CF", A)
    c.new_path(); ink(c, "#4F2F1C", A); c.set_line_width(.095 * k); c.arc(x, y + .13 * k, .13 * k, 0, 7); c.stroke_preserve(); ink(c, mix("#C9964E", "#FFDC62", gold), A); c.set_line_width(.055 * k); c.stroke(); disc(c, x, y, .11 * k, "#6A4426", A); disc(c, x - .02 * k, y + .02 * k, .07 * k, mix("#D9AC68", "#FFE98A", gold), A)
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
def hang(c, x, y, word, ang=0., k=1., gold=0., a=1., drop=.62):
    """The plate under a bar. Birds have long tails: where one would cover the word, call perch with word=None and this after the birds."""
    if a > .01: line(c, [(x, y - .1 * k), (x, y - (drop - .2) * k)], .03 * k, "#5A3A22", a); enamel(c, word, x, y - drop * k, .58 * k, a, ang * .35, gold)
def pair(c, x, y, gap, w, angL, angR, top, wl, wr, k=1., gold=0., split=1., a=1., high=1.45, plate=1.):
    """The fourth perch after the claim has come apart: a yoke, and two short bars that tip for themselves. Returns the middles of the bars."""
    g = gap * split / 2; Y = y + high * k; chain(c, x, top, Y + .1 * k, k, 0, a); c.save(); c.translate(x, Y); _brass(c, 2 * g + .3 * k, .11 * k, 0, a); c.restore(); disc(c, x, Y, .10 * k, "#C9964E", a)
    perch(c, x - g, y, w, angL, Y - .04 * k, wl, k, 0, a, plate=plate); perch(c, x + g, y, w, angR, Y - .04 * k, wr, k, gold, a, plate=plate); return (x - g, y), (x + g, y)
def pillar(c, x, w=.80, word=None, a=1., y=-.2, k=.78):
    """An iron pillar in the foreground, with a word painted down on a cream band."""
    g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgba(p, *rgb(q), a) for p, q in ((0, "#1B2A21"), (.25, "#5C7A5A"), (.42, "#3C5743"), (1, "#121C16"))]; c.set_source(g); c.rectangle(x - w / 2, -5, w, 10); c.fill()
    for Y in (3.35, 3.1, -3.0, -3.25): c.set_source(g); rounded(c, x, Y, w * 1.35, .14, .06); c.fill(); line(c, [(x - .5 * w, Y + .05), (x, Y + .055)], .02, "#D9A66A", .6 * a)
    if word is not None: c.save(); c.translate(x, y); c.rotate(PI / 2); word.draw(c, 0, 0, k, a); c.restore()


# ---------------------------------------------------------------- the birds
def _scallops(c, x0, x1, y0, y1, size, edge, a=.5, w=.03, seed=0, lean=0.):
    """Rows of rounded feathers, painted inside the current clip."""
    n = int((y1 - y0) / (size * .62)) + 1
    for j in range(n):
        y = y1 - j * size * .62; f = j / max(1, n - 1)
        for i in range(int((x1 - x0) / size) + 2): x = x0 + (i + .5 * (j % 2)) * size + lean * f; q = U[(seed + 13 * j + i) % 900, 0]; ink(c, edge, a * (.55 + .45 * q)); c.set_line_width(w); c.new_path(); c.arc(x, y, size * .52, PI + .25, 2 * PI - .25); c.stroke()
def eye(c, x, y, r, iris, t, look=(0, 0), wide=0., lid=0., seed=0., skin="#D8D4CC"):
    blink = 1. if (t * .23 + seed) % 1 < .028 else 0.; disc(c, x, y, r * 1.16, "#2A2220"); disc(c, x, y, r, iris); disc(c, x, y - .25 * r, r * .74, mix(iris, "#FFFFFF", .35), .5); disc(c, x + look[0] * r * .34, y + look[1] * r * .34, r * (.50 + .14 * wide), "#14100F"); disc(c, x + look[0] * r * .34 - .20 * r, y + look[1] * r * .34 + .24 * r, r * .19, "#FFFFFF"); L = max(blink, lid)
    if L > .02: c.save(); c.new_path(); c.arc(x, y, r * 1.2, 0, 7); c.clip(); rect(c, x, y + r * 1.25 - 1.25 * r * L, 2.6 * r, 2.5 * r * L, skin); line(c, [(x - 1.2 * r, y + 1.25 * r - 2.5 * r * L), (x + 1.2 * r, y + 1.25 * r - 2.5 * r * L)], .16 * r, "#3A302C"); c.restore()
def _beak(c, x, y, k, open_, col="#2B2627", shine="#8A7F7C", turn=0.):
    """A hooked beak in profile, looking right; (x, y) is where it leaves the face."""
    with at(c, x, y, k, turn):
        with at(c, 0, -.16, 1, -.55 * open_): fillbez(c, [(-.08, .10), (.12, .10), (.30, .04), (.36, -.06), (.28, -.26), (.06, -.30), (-.10, -.22), (-.14, -.10), (-.12, .02), (-.08, .10)], mix(col, "#000000", .25)); 
        open_ > .1 and fillbez(c, [(-.05, -.05), (.10, -.02), (.22, -.10), (.28, -.18 - .1 * open_), (.18, -.22 - .15 * open_), (.05, -.2 - .1 * open_), (-.05, -.05)], "#8E4B4B")
        with at(c, 0, 0, 1, .12 * open_): fillbez(c, [(-.12, .26), (.14, .36), (.42, .26), (.53, -.02), (.58, -.20), (.54, -.36), (.46, -.46), (.42, -.28), (.34, -.14), (.20, -.10), (.08, -.10), (-.04, -.12), (-.12, -.10), (-.18, .02), (-.18, .16), (-.12, .26)], col); ink(c, shine, .7); c.set_line_width(.035); c.move_to(.02, .24); c.curve_to(.22, .27, .38, .14, .44, -.06); c.stroke(); disc(c, -.02, .14, .03, "#0E0B0B")
def _feet(c, xs, col, k=1.):
    for x in xs:
        line(c, [(x, .16), (x + .01, .02)], .13 * k, col)
        for d in (-.10, .02, .13): line(c, [(x + d * .5, .07), (x + d, .0), (x + d * 1.05, -.12)], .075 * k, mix(col, "#FFFFFF", .10)); disc(c, x + d * 1.05, -.15, .028 * k, "#1E1816")
def grey(c, x, y, k, t, face=1., beak=0., look=(.0, .0), nod=0., wing=0., crouch=0., puff=0., wide=0., lid=0., turn=0., a=1., lift=0., back=False):
    """The grey parrot, its feet at (x, y). face: 1 right, -1 left, near 0 straight at us. nod: head turned (rad). wing: 0 folded, 1 spread. lift: 0 standing, 1 in the air."""
    if a < .01: return
    a < .99 and c.push_group(); d = 1. if face >= 0 else -1.; br = .018 * sin(1.9 * t); G, GD, GL = rgb("#8D8A8A"), rgb("#55504F"), rgb("#D9D3CB"); COR, CD = rgb("#E2583F"), rgb("#97301F")
    with at(c, x, y, k, turn):
        c.save(); c.scale(d, 1)
        for i, (u, L) in enumerate(((-.34, 1.62), (-.20, 1.72), (-.06, 1.75), (.08, 1.62))):                                   # tail
            with at(c, -.42, .18, 1, -PI / 2 - .32 + u * (.55 + .8 * wing)): fillbez(c, [(0, .13), (.5, .17), (L - .25, .20), (L, .0), (L - .22, -.17), (.5, -.15), (0, -.13), (0, -.05), (0, .05), (0, .13)], mix(COR, CD, .55 - .17 * i)); line(c, [(.15, 0), (L - .15, .0)], .022, mix(COR, "#FFC09A", .45), .8)
        if wing > .02: _wing(c, -.05, 1.52, wing, t, mix(G, GD, .75), mix(GD, "#1E1A1A", .35), mix(GD, GL, .25), far=True)
        lift < .5 and _feet(c, (-.14, .20), mix("#6E6462", "#2A2322", .2))
        body = [(.42, 1.86), (.72, 1.55), (.86 + br + .10 * puff, 1.05), (.70 + br + .08 * puff, .55), (.56, .12), (.22, -.02), (-.10, -.06), (-.34, -.10), (-.62, .02), (-.72, .30), (-.88 - .06 * puff, .85), (-.78 - .06 * puff, 1.45), (-.44, 1.82), (-.25, 2.02), (.22, 2.04), (.42, 1.86)]
        g = cairo.LinearGradient(-.85, .7, .9, 1.1); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(GD, G, .3)), (.45, G), (.8, mix(G, GL, .55)), (1, mix(GL, "#FFD9A6", .55)))]; bez(c, body); c.set_source(g); c.fill(); c.save(); bez(c, body); c.clip(); _scallops(c, -.9, 1.0, .0, 1.95, .20, mix(GL, "#FFF6E8", .4), .60, .022, 3); fade(c, 0, .15, 3, .7, [(0, "#3A302E", 0), (1, "#3A302E", .45)]); c.restore()
        if wing < .02 or wing > .02:
            if wing <= .02:                                                                                                    # folded wing
                W = [(.06, 1.66), (-.02, 1.30), (-.14, .70), (-.62, -.10), (-.74, -.34), (-.92, -.52), (-1.02, -.62), (-1.06, -.35), (-1.06, .15), (-1.00, .75), (-.95, 1.35), (-.62, 1.72), (-.42, 1.88), (-.10, 1.86), (.06, 1.66)]
                g = cairo.LinearGradient(-.4, 1.8, -.8, -.5); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(G, GL, .18)), (.5, mix(G, GD, .45)), (1, mix(GD, "#1E1A1A", .35)))]; c.save(); c.translate(-.02, -.04); bez(c, W); ink(c, "#2A2220", .40); c.fill(); c.restore(); bez(c, W); c.set_source(g); c.fill(); c.save(); bez(c, W); c.clip(); _scallops(c, -1.1, .2, .62, 1.9, .185, mix(GL, "#FFF6E8", .2), .72, .024, 60, -.05)
                for i in range(6): line(c, [(-.18 - .13 * i, .72 + .03 * i), (-.42 - .10 * i, .20 + .04 * i), (-.98 + .012 * i, -.58 + .12 * i)], .022, mix(GD, GL, .45), .75)
                c.restore()
            else: _wing(c, -.12, 1.60, wing, t, mix(G, GD, .30), mix(GD, "#1E1A1A", .2), mix(G, GL, .6))
        c.restore(); _greyhead(c, face, d, t, beak, look, nod, wide, lid, G, GD, GL, puff)
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
def _wing(c, x, y, f, t, cov, prim, edge, far=False, k=1.):
    """An open wing, raised by f. The long feathers fan out behind."""
    up = lerp(-1.9, .95, f) + (.16 if far else 0); c.save(); c.translate(x, y); c.scale(k, k)
    for i in range(9): u = PI - up - .16 * i + (.35 if far else 0); L = 2.05 - .10 * abs(i - 2) - .05 * i; u = PI - up + .19 * i * (.45 + .55 * f); 
    for i in range(9, -1, -1):
        u = PI - up + .19 * i * (.45 + .55 * f); L = (2.15 - .11 * i) * (.78 + .22 * f)
        with at(c, 0, 0, 1, u): fillbez(c, [(.2, .10), (.8, .15), (L - .3, .16), (L, .02), (L - .2, -.13), (.8, -.13), (.2, -.10), (.2, -.03), (.2, .03), (.2, .10)], mix(prim, cov, .08 * i)); line(c, [(.4, 0), (L - .12, .01)], .018, edge, .55)
    for i in range(7, -1, -1):
        u = PI - up + .21 * i * (.45 + .55 * f)
        with at(c, 0, 0, 1, u): fillbez(c, [(.0, .13), (.4, .17), (1.0, .17), (1.15, .0), (1.0, -.15), (.4, -.15), (0, -.13), (0, -.05), (0, .05), (0, .13)], mix(cov, edge, .10 + .05 * (i % 2))); line(c, [(1.10, .08), (1.14, 0), (1.10, -.08)], .025, edge, .7)
    disc(c, 0, 0, .24, cov); c.restore()
def _greyhead(c, face, d, t, beak, look, nod, wide, lid, G, GD, GL, puff):
    f = abs(face); FACE, IR = rgb("#F4EFE4"), rgb("#F4E6A2")
    with at(c, .10 * d * min(1, f), 2.02, 1, nod):
        if f > .5:
            c.scale(d, 1); H = [(-.50, -.30), (-.62, .05), (-.50, .52), (-.02, .62), (.34, .66), (.58, .42), (.58, .12), (.58, -.18), (.42, -.42), (.12, -.46), (-.10, -.50), (-.38, -.50), (-.50, -.30)]
            _beak(c, .47, .02, 1.0, beak); g = cairo.LinearGradient(-.5, 0, .6, .3); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(G, GD, .25)), (.55, mix(G, GL, .35)), (1, mix(GL, "#FFDDB0", .4)))]; bez(c, H); c.set_source(g); c.fill(); c.save(); bez(c, H); c.clip(); _scallops(c, -.7, .7, -.55, .62, .115, mix(GL, "#FFFFFF", .4), .55, .016, 200); c.restore()
            fillbez(c, [(-.12, .12), (-.08, .36), (.22, .42), (.42, .32), (.60, .24), (.58, -.04), (.50, -.12), (.36, -.24), (.02, -.18), (-.12, .12)], FACE); [line(c, [(.0 + .1 * i, -.10 - .012 * i), (.06 + .1 * i, -.12 - .01 * i)], .012, "#B8AEA4", .7) for i in range(4)]; eye(c, .20, .14, .135, IR, t, (look[0] * d, look[1]), wide, lid, .1, "#E3DCD0")
            ink(c, mix(GD, G, .3), .8); c.set_line_width(.030); c.move_to(.02, .30 + .05 * wide); c.curve_to(.14, .37 + .06 * wide, .28, .37 + .05 * wide, .38, .29 + .02 * wide); c.stroke()
        else:
            s = face * 2; H = [(-.56, -.25), (-.68, .15), (-.52, .60), (0, .62), (.52, .60), (.68, .15), (.56, -.25), (.42, -.52), (-.42, -.52), (-.56, -.25)]; g = cairo.LinearGradient(-.6, .3, .6, .1); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(GL, "#FFDDB0", .35)), (.4, mix(G, GL, .35)), (1, mix(G, GD, .3)))]; bez(c, H); c.set_source(g); c.fill(); c.save(); bez(c, H); c.clip(); _scallops(c, -.7, .7, -.55, .62, .115, mix(GL, "#FFFFFF", .4), .55, .016, 200); c.restore()
            for z in (-1, 1): fillbez(c, [(z * .10 + .1 * s, .26), (z * .22 + .1 * s, .40), (z * .50 + .06 * s, .36), (z * .56 + .05 * s, .14), (z * .56 + .05 * s, -.10), (z * .30 + .1 * s, -.28), (z * .10 + .1 * s, -.16), (z * .05 + .1 * s, 0), (z * .05 + .1 * s, .15), (z * .10 + .1 * s, .26)], FACE); eye(c, z * .335 + .07 * s, .13, .128, IR, t, look, wide, lid, .1, "#E3DCD0"); line(c, [(z * .20 + .07 * s, .29 + .05 * wide), (z * .34 + .07 * s, .33 + .06 * wide), (z * .47 + .07 * s, .27 + .03 * wide)], .03, mix(GD, G, .3), .8)
            with at(c, .12 * s, -.02 , 1, 0):
                beak > .05 and fillbez(c, [(-.15, -.28), (-.17, -.42 - .2 * beak), (-.10, -.52 - .25 * beak), (0, -.53 - .25 * beak), (.10, -.52 - .25 * beak), (.17, -.42 - .2 * beak), (.15, -.28), (.05, -.25), (-.05, -.25), (-.15, -.28)], "#4A2A2C")
                fillbez(c, [(-.15, .16), (-.24, .02), (-.23, -.20), (-.10, -.34), (-.05, -.42), (-.02, -.50), (0, -.52), (.02, -.50), (.05, -.42), (.10, -.34), (.23, -.20), (.24, .02), (.15, .16), (.08, .24), (-.08, .24), (-.15, .16)], "#2B2627"); ink(c, "#8A7F7C", .7); c.set_line_width(.035); c.move_to(-.09, .12); c.curve_to(-.12, -.02, -.10, -.18, -.04, -.30); c.stroke(); [disc(c, z * .075, .13, .025, "#0E0B0B") for z in (-1, 1)]
WHO = {"moss": dict(col="#7C9A4A", dark="#4C6A34", belly="#C9CF86", beak="#5A4A3A", iris="#F2D58A", wide=1.12, tall=.94, eye=.145, crest=0, tail=.85), "coral": dict(col="#E57F5E", dark="#A8483A", belly="#F8C9A2", beak="#E9CFA4", iris="#F6E3B0", wide=.86, tall=1.08, eye=.15, crest=1, tail=1.35),
       "cream": dict(col="#F0E2C2", dark="#C2A67C", belly="#FFF8E6", beak="#4A4240", iris="#D9A070", wide=1.02, tall=1.05, eye=.13, crest=2, tail=.95), "plum": dict(col="#9A5470", dark="#613048", belly="#DFA0A6", beak="#E3C79A", iris="#F6E3B0", wide=1.05, tall=.84, eye=.19, crest=0, tail=.7)}
def bird(c, x, y, k, who, t, face=1., wing=0., beak=0., look=(.3, 0.), nod=0., crest=.35, lid=None, turn=0., a=1., lift=0., hold=None, v=0):
    """A messenger, its feet at (x, y). face: 1 or -1. v: another bird of the same kind, a little different in size and shade. crest: how far the feathers on its head stand up. hold: fn(c) painted at its beak, in the bird's units."""
    if a < .01: return
    w = WHO[who]; col, dk, be = rgb(w["col"]), rgb(w["dark"]), rgb(w["belly"]); d = 1. if face >= 0 else -1.; v and (q := U[(37 * v) % 900]) is not None and (col := mix(col, ("#F2C67A", "#6A3A2E", "#FFF3DC")[v % 3], .10 + .16 * q[0])) is not None; k *= 1 + (.16 * (U[(37 * v) % 900, 1] - .5) if v else 0); s0 = {"moss": .2, "coral": .45, "cream": .7, "plum": .9}[who]; br = .02 * sin(2.6 * t + 9 * s0); lid = (.34 if who == "cream" else .12 if who == "moss" else 0.) if lid is None else lid
    if who == "coral": nod += .05 * sin(5.2 * t) * (sin(.8 * t) > 0)                 # it can't keep still
    if who == "plum": nod -= .06 + .03 * sin(.9 * t); look = (look[0], look[1] + .25)
    a < .99 and c.push_group()
    with at(c, x, y, k, turn):
        c.scale(d * w["wide"], w["tall"])
        for u, z in ((-.18, .6), (0, .35), (.16, .1)):
            with at(c, -.30, .14, 1, -PI / 2 - .38 + u * (.7 + wing)): L = 1.05 * w["tail"]; fillbez(c, [(0, .11), (.4, .15), (L - .2, .15), (L, 0), (L - .2, -.14), (.4, -.13), (0, -.11), (0, -.04), (0, .04), (0, .11)], mix(col, dk, z + .3)); line(c, [(.1, 0), (L - .1, 0)], .018, mix(col, be, .5), .6)
        wing > .02 and _wing(c, -.05, 1.10, wing, t, mix(col, dk, .6), mix(dk, "#1E1410", .25), mix(col, be, .3), True, .66); lift < .5 and _feet(c, (-.10, .17), mix(dk, "#6E5A50", .5), .9)
        body = [(.36, 1.30), (.60, 1.05), (.66 + br, .72), (.52 + br, .36), (.42, .06), (.16, -.03), (-.08, -.05), (-.32, -.06), (-.50, .10), (-.58, .34), (-.66, .75), (-.58, 1.10), (-.36, 1.32), (-.15, 1.48), (.18, 1.46), (.36, 1.30)]
        g = cairo.LinearGradient(-.6, .5, .7, .9); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(col, dk, .55)), (.42, col), (.72, mix(col, be, .75)), (1, mix(be, "#FFE9C4", .5)))]; bez(c, body); c.set_source(g); c.fill(); c.save(); bez(c, body); c.clip(); _scallops(c, -.7, .8, .0, 1.4, .17, mix(be, "#FFFFFF", .3), .40, .018, int(90 * s0)); c.restore()
        if wing <= .02: W = [(.02, 1.18), (-.06, .85), (-.14, .45), (-.48, -.02), (-.60, -.18), (-.72, -.28), (-.80, -.32), (-.82, -.05), (-.80, .35), (-.74, .72), (-.68, 1.05), (-.42, 1.26), (-.26, 1.36), (-.06, 1.32), (.02, 1.18)]; bez(c, W); g = cairo.LinearGradient(-.3, 1.3, -.7, -.3); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(col, dk, .15)), (.55, mix(col, dk, .6)), (1, mix(dk, "#1E1410", .3)))]; c.set_source(g); c.fill(); c.save(); bez(c, W); c.clip(); _scallops(c, -.9, .2, .45, 1.35, .16, mix(col, be, .6), .60, .02, int(50 * s0)); [line(c, [(-.18 - .1 * i, .48), (-.76, -.28 + .13 * i)], .018, mix(col, be, .4), .7) for i in range(5)]; c.restore()
        else: _wing(c, -.10, 1.14, wing, t, mix(col, dk, .15), mix(dk, "#1E1410", .1), mix(col, be, .55), False, .70)
        with at(c, .10, 1.42, 1, nod):
            if w["crest"] == 1:
                for i in range(5): u = 1.75 + (.16 + .16 * crest) * i; L = .66 - .05 * i; bx = .02 - .07 * i; c.save(); c.translate(bx, .34 - .02 * i); c.rotate(u); fillbez(c, [(0, .05), (.3 * L, .09), (.7 * L, .08), (L, -.06), (.75 * L, -.02), (.3 * L, -.05), (0, -.05), (0, -.02), (0, .02), (0, .05)], mix(col, dk, .13 * i)); c.restore()
            if w["crest"] == 2:
                for i in range(6): u = 1.35 + .30 * i * (.35 + crest); L = .74 - .05 * i; [fillbez(c, [(.05, .22), (.05 + .5 * L * cos(u) - .07, .24 + .5 * L * sin(u)), (.05 + L * cos(u), .24 + L * sin(u)), (.05 + L * cos(u) + .1 * cos(u - 1), .24 + L * sin(u) + .07), (.05 + L * cos(u) + .02, .24 + L * sin(u) - .02), (.05 + .5 * L * cos(u) + .09, .24 + .5 * L * sin(u)), (.12, .20), (.1, .2), (.07, .2), (.05, .22)], mix("#F3C77A", "#D98A4A", .12 * i))]
            _beak(c, .36, -.02, .66, beak, w["beak"], mix(w["beak"], "#FFFFFF", .5)); H = [(-.38, -.22), (-.46, .06), (-.36, .40), (0, .46), (.26, .48), (.44, .30), (.44, .08), (.44, -.14), (.30, -.32), (.08, -.35), (-.08, -.37), (-.28, -.36), (-.38, -.22)]; g = cairo.LinearGradient(-.4, 0, .5, .25); [g.add_color_stop_rgba(p, *q, 1) for p, q in ((0, mix(col, dk, .35)), (.5, col), (1, mix(col, be, .55)))]; bez(c, H); c.set_source(g); c.fill(); c.save(); bez(c, H); c.clip(); _scallops(c, -.5, .5, -.4, .45, .11, mix(be, "#FFFFFF", .2), .32, .014, 20); c.restore()
            r = w["eye"]; disc(c, .15, .08, r * 1.5, mix(be, "#FFFFFF", .45), .9); eye(c, .15, .08, r, w["iris"], t, (look[0], look[1]), .5 * (who == "plum"), lid, s0, mix(col, dk, .15)); disc(c, .02, -.16, .09, mix(col, "#E2583F", .5), .35)
            if who == "moss": c.new_path(); ink(c, "#F3D79A"); c.set_line_width(.035); c.arc(.17, .07, .235, 0, 7); c.stroke(); line(c, [(-.06, .10), (-.36, .16)], .03, "#F3D79A"); line(c, [(.08, .17), (.15, .23)], .025, "#FFFFFF", .7)
            if hold is not None: c.save(); c.translate(.62, -.20); c.scale(d / w["wide"], 1 / w["tall"]); hold(c); c.restore()
        if who == "coral": q = .12 * sin(3 * t); fillbez(c, [(-.30, 1.12), (0, 1.00), (.25, 1.00), (.44, 1.10), (.48, 1.18), (.46, 1.24), (.42, 1.28), (.2, 1.16), (-.05, 1.18), (-.32, 1.28), (-.34, 1.22), (-.34, 1.18), (-.30, 1.12)], "#F6E3BE"); poly(c, [(-.24, 1.20), (-.95, 1.14 + q), (-1.0, .90 + q), (-.26, 1.04)], "#F6E3BE"); line(c, [(-.90, 1.12 + q), (-.94, .92 + q)], .04, "#C96A4E")
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(a)
def tiny(c, x, y, k, i, t, wing=0., lamp=1.):
    """One of a flock, with its small lamp."""
    d = 1 if U[i % 900, 0] > .3 else -1; X = x + d * .30 * k; lamp > .02 and glow(c, X, y + .1 * k, 1.5 * k, "#FFD58A", .5 * lamp); bird(c, x, y, k * .5, ("moss", "coral", "cream", "plum")[i % 4], t + i, d, wing, lift=float(wing > .02)); lamp > .02 and disc(c, X, y + .22 * k, .075 * k, "#FFF3CC", lamp)
def fly(s, t0, t1, a, b, high=1.):
    """Where a bird is between two moments, and how its wings stand: (x, y, wing, lift, turn)."""
    f = clip((s - t0) / (t1 - t0)); g = 1 - (1 - f) ** 2; x, y = lerp(a[0], b[0], g), lerp(a[1], b[1], g) + high * sin(PI * g) * (1 - .4 * g); on = f < 1
    return x, y, (.5 + .45 * sin(17 * s)) * (1 - ease(.93, 1, f)) if on else 0., 1. if on and f < .92 else 0., .25 * (1 - g) * (1 if b[0] > a[0] else -1)


# ---------------------------------------------------------------- what they carry and ask for
def card(c, x, y, w, h, fn=None, turn=0., a=1., k=1., clipx=True, back=False):
    """A stiff card on a brass clip; (x, y) is the clip. fn(c) paints its picture round the middle."""
    if a < .01: return
    with at(c, x, y, k, turn): box(c, .05, -h / 2 - .16, w, h, .08, "#1A100C", .45 * a); box(c, 0, -h / 2 - .09, w, h, .08, "#FBF1DA", a, "#C9A778", .03); box(c, 0, -h / 2 - .09, w - .16, h - .16, .05, "#B9855A" if back else "#F3E2BE", a); fn is not None and not back and (c.save(), rounded(c, 0, -h / 2 - .09, w - .10, h - .10, .05), c.clip(), c.translate(0, -h / 2 - .09), fn(c), c.restore()); clipx and box(c, 0, -.05, .24, .17, .04, "#C9964E", a, "#5A3A22", .02)
def bubble(c, x, y, w, h, tail, f=1., a=1.):
    """A speech bubble, cream, with its tail at `tail`. f: how far it has popped up."""
    if f < .02 or a < .01: return
    z = f * (1 + .18 * sin(PI * clip(f))) if f < 1 else 1.
    with at(c, tail[0], tail[1], z):
        X, Y = x - tail[0], y - tail[1]
        for dx, dy, col, q in ((.06, -.10, "#1A100C", .35 * a), (0, 0, "#FFF8E8", a)):
            b = .45 * min(w, h); vx, vy = X, Y; n = np.hypot(vx, vy) + 1e-6; px, py = -vy / n * .30, vx / n * .30; ink(c, col, q); c.new_path(); c.move_to(X * .62 + px + dx, Y * .62 + py + dy); c.curve_to(X * .35 + px * .5 + dx, Y * .35 + dy, dx, dy, dx, dy); c.curve_to(dx, dy, X * .35 - px * .2 + dx, Y * .35 + dy - .1, X * .62 - px + dx, Y * .62 - py + dy); c.close_path(); rounded(c, X + dx, Y + dy, w, h, b); c.set_fill_rule(cairo.FILL_RULE_WINDING); c.fill()
def grape(c, x, y, k, a=1.):
    """A bunch of grapes, plum red with the light in them."""
    with at(c, x, y, k):
        line(c, [(0, .75), (.04, 1.05), (.22, 1.22)], .10, "#7A5232", a); leaf(c, .04, .95, 1.0, 2.75, "#7C9A4A", .36, a, lit=.35); r = .235
        for j, n in enumerate((4, 5, 4, 3, 2, 1)):
            for i in range(n): q = U[70 + 6 * j + i]; X, Y = (i - (n - 1) / 2) * .40 + .05 * (q[0] - .5), .55 - .325 * j + .05 * q[1]; disc(c, X + .02, Y - .03, r * 1.05, "#3A1428", a); disc(c, X, Y, r, mix("#7E2F52", "#A24A5E", q[2]), a); disc(c, X + .05, Y - .06, r * .62, "#C96A6E", .45 * a); disc(c, X - .08, Y + .09, r * .24, "#FFE9DC", .9 * a)
def banana(c, x, y, k, turn=0., a=1.):
    with at(c, x, y, k, turn):
        B = [(-1.02, .52), (-.80, .02), (-.30, -.36), (.25, -.36), (.72, -.34), (1.02, -.02), (1.14, .42), (1.18, .52), (1.08, .60), (.98, .50), (.74, .18), (.45, .06), (.12, .06), (-.30, .08), (-.62, .30), (-.84, .60), (-.92, .66), (-1.04, .62), (-1.02, .52)]
        c.save(); c.translate(.04, -.07); bez(c, B); ink(c, "#1A100C", .35 * a); c.fill(); c.restore(); g = cairo.LinearGradient(0, .5, 0, -.4); [g.add_color_stop_rgba(p, *rgb(q), a) for p, q in ((0, "#FBE58C"), (.55, "#F0C548"), (1, "#B98228"))]; bez(c, B); c.set_source(g); c.fill(); ink(c, "#A8752A", .7 * a); c.set_line_width(.028); c.move_to(-.88, .45); c.curve_to(-.55, .0, -.1, -.16, .25, -.15); c.curve_to(.65, -.13, .92, .12, 1.06, .46); c.stroke(); fillbez(c, [(1.04, .42), (1.12, .60), (1.12, .72), (1.16, .82), (1.22, .84), (1.28, .80), (1.28, .74), (1.24, .62), (1.20, .50), (1.18, .42), (1.12, .38), (1.08, .38), (1.04, .42)], "#8C6A30", a); disc(c, -.98, .60, .075, "#4A3018", a); [disc(c, X, Y, .025, "#8A5A20", .6 * a) for X, Y in ((-.3, -.1), (.2, -.22), (.5, -.02), (-.6, .14))]
def hand(c, x, y, k, skin="#C98A62", sleeve="#7F6A3E", a=1., front_=False):
    """A hand that comes in from the right and holds something at (x, y). Call it before the thing (the palm) and again with front_=True (the fingers)."""
    s, sh, hi = rgb(skin), mix(skin, "#5A2E22", .40), mix(skin, "#FFE0B8", .35)
    with at(c, x, y, k):
        if not front_:
            for i in range(4):                                     # fingers, curled round from behind; their tips show below
                with at(c, .28 + .33 * i, -.30 + .03 * i, 1, .30): box(c, 0, -.10, .33, .78, .16, mix(sh, "#3A1E18", .20)); box(c, -.02, -.08, .28, .74, .14, mix(s, sh, .55 - .1 * i)); box(c, -.02, -.36, .17, .15, .07, mix(hi, s, .3), .8)
            fillbez(c, [(.15, .35), (.45, .72), (1.0, .82), (1.6, .72), (2.4, .62), (4.2, .75), (7, .9), (7, .2), (7, -.6), (7, -1.2), (4.2, -1.0), (2.4, -.72), (1.75, -.60), (1.45, -.45), (1.2, -.1), (.7, .0), (.3, .0), (.05, .1), (.15, .35)], s); fillbez(c, [(2.75, .80), (4, .98), (5.5, 1.1), (7, 1.2), (7, .4), (7, -.8), (7, -1.5), (5.5, -1.35), (4, -1.2), (2.75, -1.0), (2.60, -.4), (2.60, .2), (2.75, .80)], sleeve); line(c, [(2.80, .74), (2.68, .1), (2.80, -.92)], .10, mix(sleeve, "#FFE0B8", .35))
        else:                                                      # the thumb, laid along the front
            T = [(1.75, .34), (1.35, .40), (.75, .34), (.30, .20), (.12, .14), (.08, -.02), (.18, -.10), (.45, -.20), (1.0, -.16), (1.35, -.34), (1.55, -.46), (1.75, -.48), (1.95, -.45), (2.15, -.2), (2.0, .2), (1.75, .34)]; c.save(); c.translate(.0, -.06); fillbez(c, T, sh, .75); c.restore(); fillbez(c, T, mix(s, hi, .22)); fillbez(c, [(.16, .08), (.14, -.02), (.20, -.07), (.32, -.08), (.42, -.06), (.44, .08), (.38, .13), (.30, .15), (.20, .13), (.16, .08)], mix(hi, "#FFF3E4", .45)); line(c, [(.92, .20), (.96, .10)], .022, sh, .6); line(c, [(1.00, .21), (1.04, .11)], .022, sh, .6)
def lamp(c, x, y, k, t, on=1.):
    """A round glass lamp on an iron arm, for the evening."""
    f = 1 + .03 * sin(9 * t + x); on > .02 and glow(c, x, y, 3.0 * k, "#FFD58A", .7 * on * f); line(c, [(x, y + .3 * k), (x, y + 1.3 * k)], .05 * k, IRON); disc(c, x, y, .30 * k, mix("#C9A884", "#FFF3CC", on)); box(c, x, y + .30 * k, .30 * k, .12 * k, .04 * k, "#C9964E")


# ---------------------------------------------------------------- cameras, paper, signs
class view:
    """with view(c, x, y, z): the frame shows the surroundings of (x, y), z times as large."""
    def __init__(self, c, x=0., y=0., z=1.): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def path(s, *keys, d=1.4):
    """A camera or a value that eases from key to key: (time, a, b, ...), each change takes d seconds."""
    now = keys[0][1:]
    for k in keys[1:]: e = ease(k[0], k[0] + d, s); now = tuple(lerp(a, b, e) for a, b in zip(now, k[1:]))
    return now
INKED, SAGE, SHADOW = "#3A2A20", "#6F8F55", "#1A100C"
pop = lambda s, t0, d=.45: (lambda f: 0. if f <= 0 else 1. if f >= 1 else f * (1 + .30 * sin(PI * f)))(clip((s - t0) / d))
def board(c, x, y, w, h, a=1., turn=0., k=1., col="#FBF1DA", edge="#C9A778"):
    """A large card for data: cream, with four brass screws. Paint on it in its own place with at(c, x, y, k, turn)."""
    if a < .01: return
    with at(c, x, y, k, turn): box(c, .09, -.13, w, h, .18, SHADOW, .5 * a); box(c, 0, 0, w, h, .18, col, a, edge, .06); [disc(c, X * (w / 2 - .22), Y * (h / 2 - .22), .07, "#B98A48", a) for X in (-1, 1) for Y in (-1, 1)]
def page(c, x, y, w, h, turn=0., a=1., seed=0, col="#FFFBEE", rows=True, ink_="#C9BDA6", title=0.):
    """A printed page. Its lines are grey bars: nothing on it can be read."""
    with at(c, x, y, 1, turn):
        rect(c, .06, -.08, w, h, SHADOW, .35 * a); rect(c, 0, 0, w, h, col, a); n = int(h / .19) - 2
        if rows:
            for i in range(int(title * n), n):
                q = U[(seed * 31 + i) % 900]; l = w * .80 * (1 if q[0] > .2 else .35 + .5 * q[1]); rect(c, -w * .40 + l / 2, h / 2 - .24 - .19 * i, l, .06, ink_, .9 * a)
def bar(c, x, y, w, h, a=1., color=None):
    """A white bar standing at y: a share."""
    if a > .01 and h > .001: rect(c, x + .08, y + h / 2 - .03, w, h, SHADOW, .45 * a); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgba(q, *mix(k, color or k, .85 if color else 0), a) for q, k in ((0, "#FFFFFF"), (.6, "#FBF6EC"), (1, "#DCD2C4"))]; c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
GREEN = dict(col="#37513E", edge="#C9974E")          # the dark board, on which white bars stand out
def cloud(c, x, y, r, t, col, a=1.):
    """A puff of exhaust with the area of a disc of radius r (about)."""
    for q, dy in ((mix(col, "#2A1812", .30), -.05), (col, 0)): [disc(c, x + r * X + .03 * r * sin(t + i), y + r * (Y + dy), r * R, q, a) for i, (X, Y, R) in enumerate(((-.62, -.15, .46), (-.18, .22, .60), (.38, .16, .54), (.74, -.20, .40), (.10, -.28, .50), (-.30, -.30, .46), (.45, -.32, .42)))]
    disc(c, x - .30 * r, y + .42 * r, .24 * r, mix(col, "#FFFFFF", .25), .5 * a)
def tick(c, x, y, k, f, color="#5C7F45", w=.16):
    if f < .01: return
    p = [(-.42, -.02), (-.12, -.36), (.62, .62)]; n = f * 2; q = [p[0], (lerp(p[0][0], p[1][0], clip(n)), lerp(p[0][1], p[1][1], clip(n)))] + ([(lerp(p[1][0], p[2][0], n - 1), lerp(p[1][1], p[2][1], n - 1))] if n > 1 else [])
    with at(c, x, y, k): line(c, q, w, color)
def headline(c, w, x, y, a=1., k=1., color=None):
    """Large words straight on the picture, with a soft dark edge."""
    if a > .01: [w.draw(c, x + dx, y + dy, k, .30 * a, DARK) for dx, dy in ((.05, -.06), (-.04, -.04), (.04, .04), (0, -.10), (-.05, .03))]; w.draw(c, x, y, k, a, color)
def wash(c, a, col="#2A1812"): a > .01 and rect(c, 0, 0, 20, 12, col, a)
def sign(c, ws, x, y, k=1., a=1., s=0., x0=0.):
    """A small enamel sign with one or two lines, hung on two hooks. ws: a list of Words."""
    if a < .01: return
    W, H = max(w.w for w in ws) * k + .7 * k, .62 * k * len(ws) + .34 * k
    with at(c, x, y + .06 * (1 - a), 1, .02 * sin(1.3 * s + x)):
        [line(c, [(q * (W / 2 - .3 * k), H / 2), (q * (W / 2 - .3 * k), H / 2 + .35 * k)], .035, "#5A3A22", a) for q in (-1, 1)]; box(c, .05, -.07, W, H, .12 * k, SHADOW, .5 * a); box(c, 0, 0, W, H, .12 * k, "#F6E9CC", a, "#3F5B43", .06 * k)
        for i, w in enumerate(ws): w.draw(c, 0, ((len(ws) - 1) / 2 - i) * .62 * k, k, a)
def arrow(c, p, q, w=.10, color=INKED, a=1.):
    if a < .01: return
    d = np.array(q) - np.array(p); n = np.hypot(*d) + 1e-6; d = d / n; e = np.array([-d[1], d[0]]); b = np.array(q) - d * w * 2.6; line(c, [p, tuple(b)], w, color, a); poly(c, [tuple(q), tuple(b + e * w * 1.7), tuple(b - e * w * 1.7)], color, a)
def bench(c, y=-1.9, col="#8A5A38"):
    """A potting table right across the frame; y is its edge at the back."""
    fade(c, 0, (y - 4.4) / 2, 20, y + 4.4, [(0, mix(col, "#FFD9A0", .30), 1), (1, mix(col, "#2A1812", .35), 1)]); [line(c, [(X0, y), (X0 * 1.9, -4.5)], .035, "#3A2418", .45) for X0 in np.linspace(-7.2, 7.2, 9)]; r = np.random.default_rng(4)
    for _ in range(60): x, v = r.uniform(-9, 9), r.random(); Y = y - (y + 4.4) * v; line(c, [(x, Y), (x + r.uniform(.4, 1.6), Y)], .018, "#4A2C1C", .30)
    line(c, [(-9, y), (9, y)], .10, "#5A3820"); line(c, [(-9, y + .04), (9, y + .04)], .03, "#FFDFA8", .6)
def tablet(c, x, y, k, t, on=1., turn=0., fn=None, a=1.):
    """A tablet with a chat window. fn(c) paints on its screen, which is 4.4 wide and 3 high."""
    with at(c, x, y, k, turn):
        on > .02 and glow(c, 0, 0, 4.4, "#FFE6B0", .45 * on * a); box(c, .08, -.12, 5.0, 3.6, .28, SHADOW, .5 * a); box(c, 0, 0, 5.0, 3.6, .28, "#2C2622", a, "#6E5A48", .05); box(c, 0, 0, 4.4, 3.0, .10, mix("#4A4038", "#FFF6E0", on), a); fn is not None and on > .05 and fn(c)
def chat(c, t, n=3, a=1.):
    """Grey bars in two columns: a conversation that can't be read."""
    for i, (side, w, l) in enumerate(((-1, 2.6, 2), (1, 1.9, 1), (-1, 2.9, 2))):
        if i >= n: break
        h = .22 + .22 * l; y = 1.05 - .85 * i; box(c, side * (2.0 - w / 2), y, w, h, .14, "#EADCC0" if side < 0 else "#C9D6A8", a); [rect(c, side * (2.0 - w / 2) - .1 * j, y + (.11 if l > 1 else 0) - .22 * j, w * .8 - .4 * j, .08, "#8A7A66", .8 * a) for j in range(l)]
def railing(c, y=-2.15, a=1.):
    """The iron rail of the gallery, close in front of us."""
    for i in range(23): x = -7.7 + .7 * i; line(c, [(x, y), (x, -5)], .075, "#1C2C22", a); line(c, [(x - .02, y), (x - .02, -5)], .02, "#D9A66A", .5 * a); (i % 2 == 0) and (c.new_path(), ink(c, "#1C2C22", a), c.set_line_width(.06), c.arc(x + .35, y - .55, .24, 0, 7), c.stroke())
    box(c, 0, y, 18, .24, .11, "#24392C", a); line(c, [(-9, y + .06), (9, y + .06)], .04, "#F0C080", .75 * a); line(c, [(-9, y - .98), (9, y - .98)], .08, "#1C2C22", a)
def crate(c, x, y, k, label=0., a=1., lit=0., seed=0):
    """A wooden crate full of paper. label: 0 empty, 1 filled in."""
    if a < .01: return
    with at(c, x, y, k):
        for i in range(9): q = U[(seed * 13 + i) % 900]; page(c, -.75 + .19 * i, .82 + .16 * q[0], .5, .7, .5 * (q[1] - .5), a, i, "#FFF6DF", False)
        rect(c, .07, -.08, 2.0, 1.5, SHADOW, .45 * a); rect(c, 0, 0, 2.0, 1.5, "#7A4E2E", a)
        for j in range(3): rect(c, 0, .5 - .5 * j, 2.0, .45, mix("#B07B45", "#8A5A34", .5 * U[(seed + j) % 900, 0]), a); line(c, [(-.95, .55 - .5 * j), (.8, .53 - .5 * j)], .02, "#5A3820", .4 * a)
        for s in (-1, 1): rect(c, s * .88, 0, .2, 1.5, "#96643A", a); [disc(c, s * .88, .5 - .5 * j, .03, "#3A2418", a) for j in range(3)]
        lit > .02 and glow(c, 0, 0, 1.5, "#FFE9B0", .7 * lit * a); box(c, 0, 0, 1.25, .78, .05, "#FFF9EA", a, "#8A6A44", .04)
        if label > .01: [rect(c, -.45 + .9 * clip(3 * label - j) / 2, .20 - .20 * j, .9 * clip(3 * label - j), .08, "#6B5A48", a) for j in range(3)]
def eyes(c, spots, t, f=1.):
    """Pairs of eyes among the leaves. spots: (x, y, size, the moment they open)."""
    for i, (x, y, k, t0) in enumerate(spots):
        o = ease(t0, t0 + .25, t) * f * (0. if (t * .21 + .31 * i) % 1 < .03 else 1.)
        if o > .02: glow(c, x, y, 1.0 * k, "#1A1410", .75 * o); [(c.save(), c.translate(x + s * .24 * k, y), c.scale(1, max(.1, o)), disc(c, 0, 0, .19 * k, "#F6E3A6"), disc(c, .05 * k * sin(.7 * t + i), 0, .10 * k, "#14100F"), disc(c, -.05 * k, .07 * k, .035 * k, "#FFFFFF"), c.restore()) for s in (-1, 1)]
def person(c, x, y, k, hair, coat, skin="#C98A62", t=0., back=True, smile=0., a=1., look=0., curls=0):
    """Somebody on a bench, seen from behind (or from the front), down to the seat. (x, y) is between the shoulders."""
    if a < .01: return
    with at(c, x, y + .02 * sin(1.6 * t + x), k):
        fillbez(c, [(-.95, -1.9), (-1.12, -.9), (-1.05, -.25), (-.45, .02), (-.2, .12), (.2, .12), (.45, .02), (1.05, -.25), (1.12, -.9), (.95, -1.9), (.4, -2.0), (-.4, -2.0), (-.95, -1.9)], coat, a); line(c, [(-.78, -.45), (-.84, -1.9)], .035, mix(coat, "#1E1410", .4), .7 * a); line(c, [(.78, -.45), (.84, -1.9)], .035, mix(coat, "#1E1410", .4), .7 * a); fillbez(c, [(-.95, -.35), (-.6, -.02), (-.3, .1), (0, .12), (-.3, -.05), (-.7, -.2), (-.95, -.35)], mix(coat, "#FFE3B0", .4), .7 * a)
        box(c, 0, .22, .36, .5, .14, mix(skin, "#5A2E22", .25), a)
        with at(c, .06 * look, .78, 1, -.05 * look):
            disc(c, 0, 0, .50, skin, a); [disc(c, s * .49, -.04, .11, mix(skin, "#5A2E22", .15), a) for s in (-1, 1)]
            if back:
                fillbez(c, [(-.52, -.12), (-.62, .35), (-.35, .64), (0, .64), (.35, .64), (.62, .35), (.52, -.12), (.40, -.38), (.2, -.46), (0, -.44), (-.2, -.46), (-.40, -.38), (-.52, -.12)], hair, a)
                if curls: [disc(c, .56 * cos(u), .14 + .50 * sin(u), .20, mix(hair, "#8A5A3A", .15 * (i % 2)), a) for i, u in enumerate(np.linspace(-.5, PI + .5, 11))]
                [line(c, [(q * .3, .45), (q * .36, .1), (q * .30, -.3)], .02, mix(hair, "#FFE3B0", .3), .5 * a) for q in (-1, -.35, .35, 1)]
            else:
                fillbez(c, [(-.54, .02), (-.60, .42), (-.35, .66), (0, .66), (.35, .66), (.60, .42), (.54, .02), (.40, .28), (.1, .30), (-.1, .30), (-.40, .26), (-.50, .10), (-.54, .02)], hair, a); [disc(c, s * .18 + .05 * look, .0, .05, "#2A1A14", a) for s in (-1, 1)]; ink(c, "#5A2A22", a); c.set_line_width(.05); c.move_to(-.17 + .05 * look, -.20); c.curve_to(-.08, -.20 - .16 * smile, .08, -.20 - .16 * smile, .17 + .05 * look, -.20); c.stroke()
def octopus(c, x, y, k, t, tap=0., puzzled=0., look=(0., .3), reach=None, a=1.):
    """The one with an arm on the cable. reach: (x, y) in its own units, the end of the arm that listens. tap: that arm beats."""
    col, dk, hi = rgb("#C9607A"), rgb("#7A2E52"), rgb("#F2A48E")
    with at(c, x, y, k):
        def arm(pts, w):
            P_ = np.array(pts, float); n = 22; q = np.linspace(0, 1, n); B = [(1 - u) ** 3 * P_[0] + 3 * u * (1 - u) ** 2 * P_[1] + 3 * u * u * (1 - u) * P_[2] + u ** 3 * P_[3] for u in q]
            [line(c, [tuple(B[i]), tuple(B[i + 1])], w * (1.12 - .85 * q[i]) + .06, dk, a) for i in range(n - 1)]; [line(c, [tuple(B[i]), tuple(B[i + 1])], w * (1.12 - .85 * q[i]), mix(col, dk, .3 * q[i]), a) for i in range(n - 1)]; [disc(c, B[i][0], B[i][1] - .16 * w, .16 * w * (1.1 - .8 * q[i]) + .015, hi, .85 * a) for i in range(3, n - 1, 2)]
        for i in range(7):
            s = -1 if i < 4 else 1; j = i if i < 4 else i - 4; w = .35 * sin(.9 * t + 1.1 * i); X = s * (.35 + .28 * j); arm([(X * .8, -.5), (X * 1.5, -1.4), (X * 2.1 + s * .4 + w, -1.5 - .25 * j), (X * 2.5 + s * .5 + 1.4 * w, -2.35 + .55 * j + .3 * sin(1.1 * t + i))], .42)
        rx, ry = reach or (1.9, 1.5); b = .16 * tap * abs(sin(11 * t)); arm([(.55, -.35), (1.5, -.9), (rx + .55, ry - 1.1), (rx, ry - .10 + b)], .40)
        br = .03 * sin(1.7 * t); fillbez(c, [(-.95, -.55), (-1.05, .0), (-1.62, .45), (-1.62, 1.15), (-1.62, 2.1 + br), (-.9, 2.72 + br), (0, 2.72 + br), (.9, 2.72 + br), (1.62, 2.1 + br), (1.62, 1.15), (1.62, .45), (1.05, .0), (.95, -.55), (.6, -.85), (-.6, -.85), (-.95, -.55)], dk, a)
        g = cairo.RadialGradient(-.4, 1.3, .1, 0, .6, 2.1); [g.add_color_stop_rgba(p, *q, a) for p, q in ((0, mix(col, hi, .75)), (.5, col), (1, mix(col, dk, .6)))]; bez(c, [(-.90, -.52), (-1.0, .03), (-1.55, .47), (-1.55, 1.15), (-1.55, 2.05 + br), (-.87, 2.65 + br), (0, 2.65 + br), (.87, 2.65 + br), (1.55, 2.05 + br), (1.55, 1.15), (1.55, .47), (1.0, .03), (.90, -.52), (.55, -.80), (-.55, -.80), (-.90, -.52)]); c.set_source(g); c.fill()
        [disc(c, -.8 + 1.6 * U[30 + i, 0], 1.1 + .95 * U[30 + i, 1], .05 + .07 * U[30 + i, 2], mix(dk, col, .3), .5 * a) for i in range(12)]
        for s in (-1, 1): X = s * .52; disc(c, X, .32, .37, mix(col, dk, .35), a); disc(c, X, .33, .31, "#F8EBC0", a); c.save(); c.translate(X + .10 * look[0], .33 + .10 * look[1]); c.scale(1.25, .62 + .25 * puzzled); disc(c, 0, 0, .15, "#1A1014", a); c.restore(); disc(c, X - .08, .46, .055, "#FFFFFF", a); line(c, [(X - .30, .78 + .10 * puzzled * (s > 0)), (X + .30, .78 + .10 * puzzled * (s < 0) + .14 * puzzled * (s > 0))], .07, dk, puzzled * a)
        ink(c, dk, a); c.set_line_width(.075); c.new_path(); c.move_to(-.26, -.22 - .05 * puzzled); c.curve_to(-.1, -.22 - .20 * (1 - 2 * puzzled), .1, -.22 - .20 * (1 - 1.2 * puzzled), .26, -.22 + .04 * puzzled); c.stroke()
def coconut(c, x, y, k, turn=0., a=1.):
    with at(c, x, y, k, turn): disc(c, .06, -.09, 1.0, SHADOW, .4 * a); disc(c, 0, 0, 1.0, "#5E3C26", a); disc(c, -.12, .14, .84, "#7E5434", a); [line(c, [(-.9 * cos(v), .9 * sin(v)), (-.55 * cos(v + .15), .55 * sin(v + .15))], .035, "#B98A58", .6 * a) for v in np.linspace(0, 6.2, 34)]; [disc(c, X, Y, .12, "#2E1A10", a) for X, Y in ((-.18, .30), (.18, .32), (.02, .02))]
def stamp(c, x, y, k, t, wings=0., a=1.):
    """A postage stamp, if need be with wings."""
    with at(c, x, y, k):
        if wings > .02:
            for s in (-1, 1): c.save(); c.scale(s, 1); _wing(c, -.75, .3, wings * (.55 + .4 * sin(9 * t)), t, "#F6E3BE", "#D9B98A", "#FFFFFF", False, .8); c.restore()
        c.save(); c.translate(.05, -.08); rect(c, 0, 0, 2.0, 2.4, SHADOW, .4 * a); c.restore(); rect(c, 0, 0, 2.0, 2.4, "#FFF9EA", a); [disc(c, -1 + .25 * i, s * 1.2, .075, "#8A6A50", .9 * a) for i in range(9) for s in (-1, 1)]; [disc(c, s, -1.2 + .24 * i, .075, "#8A6A50", .9 * a) for i in range(11) for s in (-1, 1)]; rect(c, 0, 0, 1.6, 2.0, "#D9785A", a); glow(c, 0, .1, .8, "#FFE3A0", .7 * a); frond(c, 0, -.75, 1.3, 1.9, 1.0, "#3F6238", a, n=14, light="#FFF2B0"); frond(c, 0, -.75, 1.3, 1.2, 1.0, "#4C6C3C", a, n=14, light="#FFF2B0")
def letter(c, x, y, k, turn=0., a=1., named=False, w=None):
    """An envelope. named: with a stamp and a sender; w: a Word on it."""
    with at(c, x, y, k, turn): rect(c, .06, -.09, 3.0, 1.9, SHADOW, .4 * a); rect(c, 0, 0, 3.0, 1.9, "#FFF6E0", a); line(c, [(-1.5, .95), (0, -.10), (1.5, .95)], .04, "#C9A778", a); named and (rect(c, 1.12, .55, .42, .5, "#D9785A", a), [rect(c, -.1 - .15 * j, -.35 - .22 * j, 1.5 - .3 * j, .07, "#8A7A66", a) for j in range(2)]); w is not None and w.draw(c, 0, -.42, .55, a)
def flies(c, t, a=1., n=22):
    """Fireflies among the leaves in the evening."""
    for i in range(n): q = U[420 + i]; b = max(0., sin(1.3 * t + 9 * q[2])) ** 2; x = -6.8 + 13.6 * q[0] + .5 * sin(.5 * t + 7 * q[1]); y = -3.0 + 5.4 * q[1] + .35 * sin(.7 * t + 5 * q[0]); glow(c, x, y, .32, "#FFE9A0", .8 * b * a); disc(c, x, y, .035, "#FFFBE0", b * a)
def splat(c, x, y, r, col, a, run=0.):
    """What a banana leaves on the glass: a ragged blot with three runs under it."""
    n = 40; P_ = []
    for i in range(n):
        u = 2 * PI * i / n; k = r * (1 + .16 * sin(3 * u + 1) + .13 * sin(7 * u) + .08 * sin(11 * u + 2)); px, py = 1.35 * k * cos(u), .8 * k * sin(u)
        if py < 0: py -= run * max(np.exp(-((px / r - o) / .13) ** 2) * l for o, l in ((-.7, .55), (.1, 1.), (.75, .7)))
        P_.append((x + px, y + py))
    poly(c, P_, col, a)
    for u, d, q in ((.5, 1.7, .12), (2.4, 1.75, .09), (3.6, 1.6, .13), (5.6, 1.8, .08), (1.3, 1.35, .07)): disc(c, x + 1.25 * r * d * cos(u) * .8, y + r * d * sin(u) * .8, q * r, col, a)
