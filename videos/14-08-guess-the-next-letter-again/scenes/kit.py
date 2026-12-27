"""Pieces shared by the scenes of 14.8. The clock, `Painted` and `Word` come from 11.6's kit.

One world, drawn from the outside in. Every level is one function, so the scene that ends on a picture and the scene that starts with it draw the same one:
    square     the round square in the middle of the city, from above
    room       the upstairs room: father, daughter, dog, stove, table and the tablet
    dusk       the strip with the ring over it
    ball       the glass ball at the top of the ring
    tower      75 rivers and twelve floors, one tile unit = 1.3 wide everywhere
    city, page the city of rings under snow, and the last page of the book
Tiles, beams, bars, fog and signs are drawn by functions with those names. Blue is only the rivers. Gold: the lozenge, NOT and its beam.
"""
import json, pathlib, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); STRIP = json.loads((DATA / "strip.json").read_text()); COVER = json.loads((DATA / "cover.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT = "#CFC3BC", "#171019", "#FFC977", "#F4E8CF", "#1B1426"
WATER, FOAM, BRICK, MOSS, PLUM, HONEY = "#3B82F6", "#CFE2FF", "#A84F42", "#6F8055", "#5B3558", "#D9A05B"
_C = {}
def rgb(c):
    if isinstance(c, np.ndarray): return c
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / (b - a))); mix = lambda a, b, t: rgb(a) * (1 - t) + rgb(b) * t; lerp = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(148).random((600, 6))


class S(TimedScene):
    """self.on("c1", "outside") waits until that word of line c1 is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def setup(self):          # one clock for the whole film, so nothing that moves by itself jumps where two scenes meet
        Painted.scene, Painted.start = self, sum(float(re.search(r"^END = ([\d.]+)", f.read_text(), re.M)[1]) for f in sorted(HERE.glob("s[01][0-9]_*.py")) if f.stem < self.sid)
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
def big(s, x, y, size=64, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=40, color=INK):
    t = label(s, x, y - .0036 * size, size, color, "BOLD"); return VGroup(RoundedRectangle(width=t.width + .7, height=size * .0215 + .30, corner_radius=.16, stroke_width=0, fill_color=NIGHT, fill_opacity=.90).move_to([x, y, 0]), t).set_z_index(22)


class Painted(ImageMobject):
    scene, start = None, 0.
    skip = False        # peek.py sets this while it jumps from moment to moment
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 1., "sx": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = Painted.start + (Painted.scene.renderer.time if Painted.scene else 0.)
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


# ---------------------------------------------------------------- tiles and signs
TOKENS = [s.strip() for s in STRIP["strip"]]; ANSWER = "No . The but ler did not take it . I won 't say who did , since you 've only got a few chapters to go , and here they are .".split()
NAMES = {s: Word(s, 60, "#3A2632") for s in dict.fromkeys([s for s in TOKENS if s] + ANSWER + ["loop", "notes", "river", "head"])}; OURS = 75; MINE = dict(father=range(19, 27), note=range(33, 46), ask=range(48, 56), last=range(58, 67), answer=range(69, 75))
def lozenge(c, x, y, r, a=1., g=0.): glow(c, x, y, r * 4, "#FFD65A", (.35 + .5 * g) * a); poly(c, [(x, y + r), (x + .72 * r, y), (x, y - r), (x - .72 * r, y)], "#DDA02C", a); poly(c, [(x, y + r), (x + .72 * r, y), (x, y)], "#FFE08A", a)
def tile(c, x, y, w, h, word=None, up=1., gold=0., a=1., turn=0., g=0., dim=0., lift=0., back=None):
    """A cream tile. up: 0 closed, 1 open, between them it turns over. gold: the colour of the tile NOT. g: how much the lozenge glimmers."""
    if a < .01: return
    k = max(abs(np.cos(PI * clip(up))), .04); face = up > .5; up_ = np.sin(PI * clip(up)) * .10 * h + lift; col = mix(CREAM, "#FFCF4D", gold) if face else rgb("#E7D3AC"); col = col * (1 - dim) + rgb("#4A3140") * dim
    with at(c, x, y, 1, turn):
        if w > .35: box(c, .05 * h, -.09 * h - up_ * .8, w * (.5 + .5 * k), h, .16 * h, "#120A12", .32 * a)
        with at(c, 0, up_):
            c.scale(k, 1); box(c, 0, -.075 * h, w, h, .15 * h, col * .66, a); box(c, 0, 0, w, h, .15 * h, col, a)
            if w > .3: box(c, 0, .012 * h, w - .07 * h, h - .09 * h, .12 * h, np.minimum(col * 1.05, 1), a)
            if not face:
                if w > .3: box(c, 0, 0, w - .24 * h, h - .26 * h, .09 * h, None, .55 * a, col * .78, .018 * h)
                back.draw(c, 0, 0, .46 * h / back.cap, a) if back else lozenge(c, 0, 0, .17 * h, a * (1 - .8 * dim), g)
            elif word in NAMES: q = NAMES[word]; q.draw(c, 0, 0, min(.36 * h / q.cap, .82 * w / q.w), a, mix("#3A2632", "#6E4A00", gold))
def bubble(c, x, y, w, h, ws, a=1., tail=-1, color=CREAM, gap=.62, k=1.):
    if a < .01: return
    box(c, x + .06, y - .08, w, h, .28, "#120A12", .35 * a); box(c, x, y, w, h, .28, color, a); poly(c, [(x + tail * (w / 2 - .9), y - h / 2 + .02), (x + tail * (w / 2 - .35), y - h / 2 + .02), (x + tail * (w / 2 - .25), y - h / 2 - .42)], color, a); [q.draw(c, x, y + ((len(ws) - 1) / 2 - i) * gap, k, a) for i, q in enumerate(ws)]
def sign(s): return _under(label(s, 0, 0, 25, SOFT, "SEMIBOLD")).to_corner(DL, buff=.24)
SIGN = "question and answer written by us", "from here on: GPT-2 small, its own numbers", "question, notes and answer written by us"
def flakes(m, c, a=1., n=170, size=.045, color="#FFF6EC", wide=16., high=9.4, slow=1.):
    if a < .01: return
    for i in range(n): p = U[i % 600]; f = .5 + p[2]; y = (p[1] * high - m.time * f * .75 * slow) % high - high / 2; x = (p[0] * wide + .35 * np.sin(m.time * .7 + 9 * p[3])) % wide - wide / 2; disc(c, x, y, size * f, color, a * (.35 + .6 * p[4]))
def fog(m, c, x, y, w, h, a=1., seed=0, color="#D8CBD6"):
    """A wisp of the city's fog, lying where nobody knows."""
    if a < .01: return
    for i in range(13):
        p = U[(seed * 13 + i) % 600]; s = np.sin(.35 * m.time * (.5 + p[2]) + 6 * p[3]); px, py = x + (p[0] - .5 + .07 * s) * w, y + (p[1] - .5) * h * .55
        with at(c, px, py): c.scale(w * (.17 + .12 * p[4]), h * (.24 + .16 * p[5])); glow(c, 0, 0, 1.7, color, .62 * a)
def motes(m, c, n=60, color="#FFD9A0", a=.5):
    for i in range(n): p = U[(i + 90) % 600]; disc(c, (p[0] * 15 + .12 * m.time * (p[2] - .3)) % 15 - 7.5, (p[1] * 9 + .10 * m.time * p[3]) % 9 - 4.5, .012 + .022 * p[4], color, a * (.4 + .6 * np.sin(m.time * (.4 + p[5]) + 7 * p[0]) ** 2))


# ---------------------------------------------------------------- the square, from above
def _roofs(c, night, r0, r1, rng, step=1.0):
    r = r0
    while r < r1:
        t = rng.uniform(0, 1); ws = rng.uniform(.95, 1.55, int(2 * PI * r / 1.25)); ws *= 2 * PI / ws.sum()
        for w in ws:
            q = .05 / r; P = lambda rr, a: np.array([rr * np.cos(a), rr * np.sin(a)]); a, b = t + q, t + w - q; o = r + step * rng.uniform(.86, .95); m0, m1 = P((r + o) / 2, a), P((r + o) / 2, b); tone = rng.uniform(.82, 1.06)
            base = [("#A65B44", "#8C4C3C"), ("#94614A", "#79503F"), ("#7F6A5C", "#6A574C")][rng.integers(3)] if not night else [("#E4D6E0", "#A08DAA"), ("#DCCBDA", "#95819F"), ("#EADFE4", "#AA96AE")][rng.integers(3)]
            for f in ([P(r, a), P(r, b), m1, m0], [P(o, a), P(o, b), m1, m0]):
                n = sum(f) / 4 - (m0 + m1) / 2; s = (n @ np.array([-.55, .83])) / max(np.hypot(*n), 1e-6); poly(c, f, np.clip(mix(base[1], base[0], .5 + .5 * s) * tone, 0, 1))
            line(c, [m0, m1], .035, "#FFF7F0" if night else "#C58B6B", .7); line(c, [P(r, a), P(r, b)], .05, "#4B2F3C" if night else "#5A3A30", .9)
            x = P(r + .28 * step, (a + b) / 2)
            if night:
                for d in np.linspace(a, b, 4)[1:3]: y = P(r - .02, d); glow(c, *y, .55, LAMP, .55); disc(c, *y, .055, "#FFE9B5")
                if rng.random() < .5: y = P((r + o) / 2 + .2, a + .3 * (b - a)); box(c, *y, .2, .2, .03, "#6B4650"); box(c, y[0], y[1] + .03, .2, .14, .03, "#F7EEF0")
            elif rng.random() < .6: y = P((r + o) / 2 + .2, a + .3 * (b - a)); box(c, *y, .2, .2, .03, "#5A372E")
            t += w
        r += step + (.16 if r < r0 + .1 else .1)
def square_still(m, night):
    def fn(c):
        rng = np.random.default_rng(5); rect(c, 0, 0, 24, 14, "#4A3444" if night else "#A08A70")
        for k in range(1, 11):
            r = .36 * k; n = max(6, int(2 * PI * r / .42)); off = rng.uniform(0, 1)
            for i in range(n):
                a, b = (i + off) / n * 2 * PI + .04 / r, (i + 1 + off) / n * 2 * PI - .04 / r; tone = rng.uniform(.86, 1.08); col = np.clip((mix("#8C6F7C", "#A98A8E", rng.random()) if night else mix("#CDB48E", "#DDC6A0", rng.random())) * tone, 0, 1); ink(c, col); c.new_path(); c.arc(0, 0, r + .15, a, b); c.arc_negative(0, 0, r - .15, b, a); c.close_path(); c.fill()
        disc(c, 0, 0, .19, "#A98A8E" if night else "#D6BE97"); _roofs(c, night, 4.0, 12.5, np.random.default_rng(9), 1.15)
        if night:
            for i in range(14): a = (i + .5) / 14 * 2 * PI; x, y = 3.72 * np.cos(a), 3.72 * np.sin(a); glow(c, x, y, 1.5, LAMP, .55); disc(c, x, y, .09, "#FFF0C4")
            for i in range(240): p = U[i]; a, r = p[0] * 7, 3.9 * p[1] ** .3; disc(c, r * np.cos(a), r * np.sin(a), .03 + .13 * p[2], "#F4E9EE", .22)
        else:
            c.set_source(_lin(-7, 5, 7, -5, "#FFE3AA", .30, "#5A3050", .22)); c.paint()
    return still(m, f"square{night}", fn, 1.62)
def _lin(x0, y0, x1, y1, k0, a0, k1, a1): g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *rgb(k0), a0); g.add_color_stop_rgba(1, *rgb(k1), a1); return g
def square(m, c, z=1., night=1., a=1.):
    with at(c, 0, 0, z):
        if night < 1: lay(m, c, square_still(m, False), a)
        if night > 0: lay(m, c, square_still(m, True), a * night)
def five(c, x0, y, gap, w, h, up, g=.0, rock=0., gold=0., words_=("The", "but", "ler", "did", "not")):
    for i, s in enumerate(words_): tile(c, x0 + gap * i, y, w, h, s, up[i], gold if i == 4 else 0., 1., rock if i == 4 else 0., g if i == 4 else 0.)


# ---------------------------------------------------------------- the glass of the tablet
GAP, WIDE, HIGH = 2.1, 1.9, 1.45        # the answer's own tiles when the glass fills the frame
Q = [Word("He says the butler did it.", 50, "#3A2632", "SEMIBOLD"), Word("Is he right?", 50, "#3A2632", "SEMIBOLD")]; TITLE = ("GUESS", "THE NEXT", "LETTER,", "AGAIN"); CAPS = {s: Word(s, 60, "#8A4A2E") for s in dict.fromkeys("".join(TITLE)) if s != " "}
def glass(c, a=1.): c.set_source(_lin(-5, 4, 5, -4, "#7A4A5E", a, "#3E2538", a)); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill(); glow(c, -3, 3, 7, "#FFC98A", .22 * a)
ROWS = [ANSWER[:10], ANSWER[10:20], ANSWER[20:29], ANSWER[29:]]; ROOMY = {"chapters": 2.36}          # the one word that needs a wider tile
def answer(m, c, op, a=1., q=1., y0=.55, g=0., rest=1., gold=0., rock=0.):
    """The question on top, and the answer in rows of small tiles. op(i): how far tile i is open."""
    w = clip(q * 1.6); bubble(c, -1.0, 2.72, 9.4, 1.95, Q, w, gap=.78, k=1.); i = 0
    for r, row in enumerate(ROWS):
        left = -6.5
        for s in row:
            wide = ROOMY.get(s, 1.16); x, y = left + .07 + wide / 2, y0 - 1.05 * r; left += wide + .14; tile(c, x, y, wide, .92, s, op(i), gold if i == 6 else 0., a if i in (2, 3, 4, 5, 6) else rest, rock if i == 6 else 0., g if i == 6 else 0.); i += 1
def titlecard(m, c, u):
    """The title on the backs of tiles. u: 0 to 1, how much of it is there."""
    n = 0
    for r, l in enumerate(TITLE):
        for k, s in enumerate(l):
            q = ease(0, 1, u * 2.4 - .055 * n); n += 1; s != " " and q > .01 and tile(c, (k - (len(l) - 1) / 2) * 1.56, 2.62 - 1.75 * r - .8 * (1 - q), 1.44, 1.50, None, 0., 0., clip(2 * q), .02 * np.sin(m.time + n), 0., back=CAPS[s])
def tablet(c, x, y, k, draw):
    """The tablet, with its glass k frames wide."""
    with at(c, x, y, k):
        box(c, .15, -.35, 15.6, 9.4, .7, "#150C12", .4); box(c, 0, 0, 15.4, 9.2, .65, "#2A1E26"); box(c, 0, 0, 15.2, 9.0, .6, "#4A3843"); c.save(); c.rectangle(-7.12, -4.02, 14.24, 8.04); c.clip(); draw(c); c.restore()


# ---------------------------------------------------------------- the room
TAB = (-.55, -.92, .338)          # where the tablet stands, and the width of its glass as a share of the frame
SKIN, SKIN2 = "#E9B793", "#D39A78"
def stroke(c, pts, w, color, a=1.):
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0])
    if len(pts) == 3: (x0, y0), (x1, y1), (x2, y2) = pts; c.curve_to(x0 + .67 * (x1 - x0), y0 + .67 * (y1 - y0), x2 + .67 * (x1 - x2), y2 + .67 * (y1 - y2), x2, y2)
    else: [c.line_to(*p) for p in pts[1:]]
    c.stroke()
def oval(c, x, y, rx, ry, color, a=1., turn=0.):
    with at(c, x, y, 1, turn): c.scale(rx, ry); disc(c, 0, 0, 1, color, a)
def steam(m, c, x, y, a=1., k=1., seed=0):
    for i in range(3):
        u = (m.time * .22 + i / 3 + seed * .21) % 1; glow(c, x + .16 * k * np.sin(5 * u + i + m.time * .5), y + 1.0 * k * u, (.30 + .45 * u) * k, "#FFF1E0", .75 * a * np.sin(PI * u))
def window(m, c, x, y, w, h, spring=0., snow=1.):
    box(c, x, y, w + .42, h + .42, .06, "#6B4632"); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); fade(c, x, y, w, h, [(0, mix("#3A2440", "#C98C8E", spring), 1), (1, mix("#8A5568", "#F3C9A0", spring), 1)])
    for i, (dx, hh) in enumerate(((-.42, .8), (-.12, 1.05), (.22, .7), (.46, .95))): X = x + dx * w; rect(c, X, y - h / 2 + hh / 2, w * .3, hh, mix("#4B2E42", "#A8705F", spring)); poly(c, [(X - w * .17, y - h / 2 + hh), (X + w * .17, y - h / 2 + hh), (X, y - h / 2 + hh + .38)], mix("#D9C9D6", "#8C5548", spring)); rect(c, X - .1, y - h / 2 + hh * .55, .13, .2, "#FFD583", 1 - .5 * spring)
    if snow > .01:
        with at(c, x, y): flakes(m, c, snow, 46, .035, wide=w, high=h)
        for sx in (-1, 1): glow(c, x + sx * w / 2, y - h / 2, 1.1, "#F6EAF0", .75 * snow); glow(c, x + sx * w / 2, y + h / 2, .7, "#F6EAF0", .45 * snow)
    c.restore(); rect(c, x, y, .09, h, "#6B4632"); rect(c, x, y + .12 * h, w, .09, "#6B4632"); box(c, x, y - h / 2 - .26, w + .7, .2, .05, "#7E543B")
def dog(m, c, x, y, k=1., yawn=0., look=0.):
    b, d, e = "#6A3A24", "#4E2A1C", "#B07448"; br = .02 * np.sin(1.6 * m.time)
    with at(c, x, y, k):
        stroke(c, [(1.55, .05), (1.95, .25 + .1 * np.sin(m.time * 1.3)), (2.15, .02)], .13, d); box(c, .1, .02 + br, 3.0, .66 + br, .33, b); oval(c, 1.2, .08 + br, .52, .40, b); [box(c, q, -.30, .52, .2, .1, d) for q in (-1.05, .95)]
        with at(c, -1.52, .22 + .05 * look, 1, .10 * yawn - .05 * look):
            oval(c, 0, .05, .40, .34, b); w = .24 * yawn; oval(c, -.42, -.09 - w, .30, .10, e); w > .02 and oval(c, -.42, -.06 - w / 2, .24, .5 * w + .03, "#8C3B3A"); oval(c, -.44, .0 + .06 * yawn, .34, .145, e); disc(c, -.76, .06 + .08 * yawn, .075, "#2A1712"); stroke(c, [(.1, .28), (.42, .1), (.26, -.32)], .24, d)
            if yawn > .3 or (m.time % 5.3) < .16: stroke(c, [(-.2, .15), (-.13, .11), (-.05, .15)], .035, "#2A1712")
            else: disc(c, -.13, .14, .055, "#2A1712"); disc(c, -.145, .16, .018, "#FFFFFF")
def book(c, x, y, k=1., mended=0., turn=0.):
    """The fat red Moonstone from its open side: at first, its spine gapes where the last chapters have come out."""
    with at(c, x, y, k, turn):
        box(c, .05, -.33, 2.7, .2, .06, "#120A12", .35); box(c, 0, -.24, 2.6, .13, .05, "#A82C30"); rect(c, .05, .02, 2.4, .40, "#EFE0BE"); [line(c, [(-1.12, y_), (1.22, y_)], .012, "#BFA57C", .8) for y_ in np.linspace(-.13, .18, 7)]
        if mended > 0: rect(c, .05, -.11, 2.44, .13, "#FFFBF2", mended); [rect(c, q, .02, .05, .62, "#C98A3E", mended) for q in (-.5, .7)]; disc(c, .7, .32, .08, "#C98A3E", mended)
        box(c, 0, .28 - .0 * mended, 2.6, .13, .05, "#C23A38"); box(c, -1.27, .02, .13, .60, .06, "#A82C30") if mended > .5 else (poly(c, [(-1.32, .33), (-1.18, .33), (-1.26, .08), (-1.42, .12)], "#8E2428"), poly(c, [(-1.32, -.28), (-1.18, -.28), (-1.2, -.12), (-1.36, -.1)], "#8E2428"), rect(c, -.95, -.12, .55, .10, "#3A1E22"))
def father(m, c, v):
    t = m.time; f, w, tap, look = v.get("fin", 0), v.get("wave", 0), v.get("tap", 0), v.get("look", 0); nod = .02 * np.sin(1.1 * t); lean = v.get("lean", 0)
    # wing chair
    box(c, 4.75, -.55, 4.0, 5.9, .9, "#4C5A3C"); box(c, 4.75, -.2, 3.2, 5.4, .8, MOSS); [box(c, 4.75 + s * 1.75, .95, .75, 2.4, .37, "#5E6E48") for s in (-1, 1)]; [disc(c, 4.75 + dx, 1.7 - dy, .05, "#4C5A3C") for dx in (-.9, 0, .9) for dy in (0, .9)]
    with at(c, 4.75 - .35 * lean, -.05 * lean, 1, .10 * lean):
        # body
        poly(c, [(-1.15, -2.3), (1.15, -2.3), (1.2, -.35), (.75, .12), (-.75, .12), (-1.2, -.35)], "#C98F42"); poly(c, [(-.33, .14), (.33, .14), (0, -.75)], "#F1E3CB"); line(c, [(0, -.75), (0, -2.2)], .035, "#8C5A2E"); [disc(c, .08, q, .055, "#6E4424") for q in (-1.05, -1.5)]
        # head
        with at(c, .02 - .10 * look, .82 + nod, 1, .05 * np.sin(.6 * t) + .06 * look):
            box(c, 0, -.72, .5, .5, .15, SKIN2); [oval(c, s * .62, -.02, .13, .19, SKIN2) for s in (-1, 1)]; [oval(c, s * .52, .16, .22, .34, "#F3ECE4") for s in (-1, 1)]; oval(c, 0, 0, .60, .70, SKIN); oval(c, 0, .47, .50, .26, SKIN)
            b = .07 * f + .05 * v.get("brow", 0); [stroke(c, [(s * .40, .22 + b), (s * .25, .32 + b), (s * .09, .24 + b)], .085, "#F3ECE4") for s in (-1, 1)]; blink = (t % 4.1) < .13; lx, ly = -.075 * look, -.05 * look - .02 * tap
            for s in (-1, 1):
                disc(c, s * .25, .04, .20, "#FFF9EE", .9)
                if blink: line(c, [(s * .25 - .1, .04), (s * .25 + .1, .04)], .035, "#5A3A2A")
                else: disc(c, s * .25 + lx, .04 + ly, .065, "#3A2632")
                ink(c, "#7A5A34"); c.set_line_width(.045); c.new_path(); c.arc(s * .25, .04, .205, 0, 7); c.stroke()
            [stroke(c, [(s * .25 - .16, .13), (s * .25, .19), (s * .25 + .16, .13)], .07, SKIN2) for s in (-1, 1)]; line(c, [(-.05, .05), (.05, .05)], .04, "#7A5A34"); oval(c, 0, -.14, .115, .15, "#E0A17F"); talk = v.get("talk", 0) * max(0, np.sin(11 * t)) * .07; oval(c, 0, -.42, .13, .05 + talk, "#8C3B3A")
            for s in (-1, 1): stroke(c, [(0, -.27), (s * .22, -.24), (s * .42, -.42)], .16, "#F3ECE4")
    # blanket over his knees, dog, feet in the basin or slippers
    poly(c, [(3.05, -1.05), (6.45, -1.05), (6.65, -2.95), (2.85, -2.95)], "#7C3A48"); c.save(); c.move_to(3.05, -1.05); [c.line_to(*p) for p in ((6.45, -1.05), (6.65, -2.95), (2.85, -2.95))]; c.close_path(); c.clip(); [rect(c, q, -2, .16, 2, "#D9A05B", .45) for q in np.arange(3, 6.8, .62)]; [rect(c, 4.75, q, 4, .13, "#F4E8CF", .32) for q in (-1.35, -1.9, -2.45)]; c.restore()
    if v.get("slip", 0) > .5: [(box(c, 4.75 + s * .62, -3.45, .95, .55, .26, "#8A4A5E"), oval(c, 4.75 + s * .62, -3.30, .28, .13, "#F4E8CF")) for s in (-1, 1)]
    else: [box(c, 4.75 + s * .5, -3.05, .36, .8, .16, SKIN2) for s in (-1, 1)]; oval(c, 4.75, -3.32, 1.45, .28, "#CFC1AE"); oval(c, 4.75, -3.30, 1.25, .20, "#A9896F"); poly(c, [(3.3, -3.32), (6.2, -3.32), (5.85, -4.1), (3.65, -4.1)], "#EFE6D6"); stroke(c, [(3.3, -3.32), (4.75, -3.72), (6.2, -3.32)], .09, "#A84F42"); steam(m, c, 4.0, -3.2, .8, .7, 1); steam(m, c, 5.6, -3.2, .8, .7, 2)
    dog(m, c, 4.65, -1.02, .84, v.get("yawn", 0), v.get("dlook", 0))
    # arms: his left one (right in the picture) points or waves, the other one taps on the book
    sh = (5.75, -.35); wx = .25 * np.sin(8 * t) * w; rest, high, away = np.array([5.55, -.72]), np.array([6.12, 1.05 + .06 * np.sin(5 * t)]), np.array([6.55, .55 + wx]); h = rest + (high - rest) * f + (away - rest) * w; el = np.array([6.35, -.95]) + np.array([.15, .15]) * (f + w)
    stroke(c, [sh, tuple(el), tuple(h - [0, .22 * f])], .46, "#B57C36"); disc(c, *h, .22, SKIN); f > .3 and stroke(c, [tuple(h), (h[0] - .02, h[1] + .52 * f)], .13, SKIN); f > .3 and [disc(c, h[0] - .12 + .09 * i, h[1] - .05, .085, SKIN2) for i in range(3)]
    w > .2 and [stroke(c, [tuple(h), (h[0] + .34 * np.cos(q + wx), h[1] + .34 * np.sin(q + wx))], .10, SKIN) for q in (.3, .75, 1.2, 1.65)]
    tap < .02 and taparm(m, c, tap)
def taparm(m, c, tap):
    """His other arm. When he taps on the book, it lies in front of the table."""
    t = m.time
    r2 = np.array([3.95, -.72]); g = np.array([1.72, -2.64 + .13 * abs(np.sin(9 * t))]); h = r2 + (g - r2) * tap; stroke(c, [(3.75, -.35), (3.05, -1.0 - .1 * tap), tuple(h)], .46, "#B57C36"); disc(c, *h, .22, SKIN); tap > .3 and stroke(c, [tuple(h), (h[0] - .32, h[1] - .16)], .12, SKIN)
def daughter(m, c, v):
    t = m.time; lg = v.get("laugh", 0) * .035 * np.sin(17 * t); y = -.15 + .015 * np.sin(1.2 * t) + lg
    poly(c, [(-7.6, -4.3), (-3.05, -4.3), (-3.35, -2.35), (-4.15, -1.45 + lg), (-6.3, -1.45 + lg), (-7.4, -2.2)], "#5B3558"); [line(c, [(q, -4.3), (-5.2 + (q + 5.2) * .62, -1.5)], .022, "#44263F", .6) for q in np.arange(-7.4, -3, .42)]; stroke(c, [(-6.0, -1.42 + lg), (-5.2, -1.66 + lg), (-4.45, -1.42 + lg)], .16, "#6E4469")
    box(c, -5.2, -1.15 + lg, .55, .75, .2, SKIN2)
    with at(c, -5.2, y, 1, -.10 + .04 * np.sin(.5 * t) - .10 * v.get("turn", 0)):
        oval(c, .70, -.12, .12, .17, SKIN); oval(c, 0, .05, .74, .82, "#6E4636"); [stroke(c, [(q, -.62), (q * .85, .1), (q * .2, .75)], .035, "#8A5C46", .8) for q in np.arange(-.6, .65, .15)]; oval(c, .02, .86, .36, .31, "#7E5240"); stroke(c, [(-.25, .75), (.0, .67), (.28, .75)], .07, "#D9A05B"); [stroke(c, [(-.22, .82 + q), (.02, .95 + q), (.27, .82 + q)], .025, "#A98672") for q in (0, .1)]; [stroke(c, [(s * .66, .1), (s * .63, .45), (s * .4, .75)], .05, "#B9A79A", .9) for s in (-1, 1)]
def room(m, c, v, draw=None):
    """v: fin, wave, tap, look, lean, brow, talk (the father), laugh, turn (the daughter), yawn, dlook (the dog), slip, mended, spring, pour. draw(c) paints the tablet's glass; without it there's no tablet."""
    t = m.time; sp = v.get("spring", 0); fade(c, 0, 1.6, 15, 6, [(0, "#7E3A36", 1), (1, "#A3543F", 1)])
    for i in range(23):
        for j in range(8): x, y = -7.1 + .66 * i + .33 * (j % 2), 3.85 - .60 * j; poly(c, [(x, y + .13), (x + .08, y), (x, y - .13), (x - .08, y)], "#C98058", .42)
    rect(c, 0, -2.3, 15, 3.8, "#6A4231"); [rect(c, q, -1.6, .035, 2.4, "#4E2E24") for q in np.arange(-7, 7.2, .72)]; rect(c, 0, -.45, 15, .16, "#8A5A40"); rect(c, 0, -3.5, 15, 1.4, "#54342B"); [line(c, [(q, -2.85), (q * 1.4, -4.1)], .025, "#3D241F") for q in np.arange(-7, 7.2, .9)]
    # window, curtains, shelf, stove
    window(m, c, -4.75, 1.75, 2.7, 2.9, sp, 1 - sp)
    for s in (-1, 1): poly(c, [(-4.75 + s * 1.15, 3.5), (-4.75 + s * 2.05, 3.5), (-4.75 + s * 1.95, -.1), (-4.75 + s * 1.5, -.1), (-4.75 + s * 1.45, 1.4)], "#D09A50"); [stroke(c, [(-4.75 + s * q, 3.45), (-4.75 + s * (q + .03), 1.6), (-4.75 + s * (q + .1), -.05)], .035, "#A8733A", .7) for q in (1.5, 1.72, 1.88)]
    rect(c, -4.75, 3.52, 4.5, .11, "#5A3726")
    if sp > .5:
        box(c, -3.85, .43, .42, .52, .08, "#E8DCC8", .85)
        for i in range(5): d = (i - 2) * .13; stroke(c, [(-3.85 + d * .4, .5), (-3.85 + d, 1.0), (-3.82 + 1.5 * d, 1.22)], .045, "#7E9A58"); oval(c, -3.80 + 1.5 * d, 1.14, .075, .13, "#FFFFFF")
    box(c, -1.15, 2.05, 2.6, .13, .04, "#5A3726"); x = -2.35
    for i in range(12): p = U[i + 40]; w = .13 + .10 * p[0]; h = .55 + .35 * p[1]; x + w < .1 and box(c, x + w / 2, 2.12 + h / 2, w, h, .03, ["#A84F42", "#6F8055", "#D9A05B", "#5B3558", "#E3CFA6"][i % 5]); x += w + .025
    box(c, -1.35, 1.35, 1.0, .0001, .02, "#5A3726"); rect(c, 1.65, 3.1, .34, 2.4, "#33282B"); [rect(c, 1.65, q, .44, .09, "#463839") for q in (2.45, 3.3)]
    box(c, 1.65, -.35, 1.75, 3.3, .3, "#3A2D30"); box(c, 1.65, 1.32, 1.95, .17, .08, "#4E3E40"); box(c, 1.65, -.2, 1.3, 1.2, .15, "#2A2023"); fl = .75 + .15 * np.sin(7 * t) + .1 * np.sin(11.3 * t); glow(c, 1.65, .25, 2.4, "#FF9A3C", .55 * fl); box(c, 1.65, .55, .95, .62, .1, "#FF9A3C"); box(c, 1.65, .50, .75, .40, .1, "#FFD37A", fl); [rect(c, 1.65 + q, .55, .05, .62, "#2A2023") for q in (-.24, 0, .24)]
    oval(c, 1.65, 1.62, .46, .30, "#B9793C"); box(c, 1.65, 1.90, .36, .1, .05, "#8E5A2A"); disc(c, 1.65, 1.98, .06, "#5A3726"); stroke(c, [(1.28, 1.78), (1.65, 2.42), (2.02, 1.78)], .06, "#5A3726"); stroke(c, [(1.25, 1.62), (1.05, 1.70), (.98, 1.90)], .11, "#B9793C"); steam(m, c, .92, 1.95, 1., .9)
    # lamp
    rect(c, -1.75, 3.9, .04, .6, "#3A2632"); poly(c, [(-2.0, 3.68), (-1.5, 3.68), (-.95, 3.08), (-2.55, 3.08)], "#E0A24C"); glow(c, -1.75, 2.9, 5.2, LAMP, .42 + .02 * np.sin(3 * t)); oval(c, -1.75, 3.08, .8, .08, "#FFF0C2")
    father(m, c, v)
    # table
    c.save(); c.new_path(); c.move_to(-8, -2.05); c.curve_to(-4, -1.98, 1.2, -1.98, 2.45, -2.3); c.curve_to(2.85, -2.55, 2.6, -3.2, 2.4, -4.3); c.line_to(-8, -4.3); c.close_path(); ink(c, "#A8343A"); c.fill_preserve(); c.clip(); [stroke(c, [(q, -2.0), (q * 1.12, -3.1), (q * 1.22, -4.3)], .05, "#8A262F", .55) for q in np.arange(-7, 2.4, .8)]; glow(c, -1.75, -2.4, 4.5, "#FFC06A", .38); c.restore(); stroke(c, [(-8, -2.05), (-2.0, -1.93), (2.45, -2.3)], .05, "#D8665A", .7)
    # teapot under its cosy
    k = "#D9A05B"; stroke(c, [(-2.5, -1.1), (-3.0, -.85), (-3.12, -.25)], .22, "#EFE3CF") if draw is None else None
    c.save(); c.new_path(); c.move_to(-2.55, -2.0); c.curve_to(-2.9, .9, -2.2, 1.35, -1.55, 1.38); c.curve_to(-.8, 1.35, -.2, .9, -.55, -2.0); c.close_path(); ink(c, k); c.fill_preserve(); c.clip(); [rect(c, -1.55, q, 3, .17, ["#A84F42", "#F4E8CF", "#6F8055"][i % 3]) for i, q in enumerate(np.arange(-1.9, 1.3, .52))]
    for i in range(16):
        for j in range(20): line(c, [(-2.85 + .17 * i, -1.95 + .17 * j), (-2.77 + .17 * i, -2.02 + .17 * j), (-2.69 + .17 * i, -1.95 + .17 * j)], .022, "#7A4A2A", .35)
    c.restore(); disc(c, -1.55, 1.48, .2, "#A84F42"); [line(c, [(-1.55, 1.48), (-1.55 + .24 * np.cos(q), 1.48 + .24 * np.sin(q))], .04, "#C96F5C") for q in np.arange(0, 6.2, .5)]
    if draw is not None: tablet(c, *TAB, draw)
    # cups, peel, book
    for x, y in ((-2.75, -3.05),): oval(c, x, y - .22, .55, .13, "#E8DCC8"); poly(c, [(x - .34, y + .2), (x + .34, y + .2), (x + .24, y - .2), (x - .24, y - .2)], "#F6EDDD"); oval(c, x, y + .2, .34, .09, "#A9643A"); stroke(c, [(x + .32, y + .12), (x + .58, y + .02), (x + .27, y - .1)], .06, "#F6EDDD"); steam(m, c, x, y + .25, .9, .7, 3)
    oval(c, -1.35, -3.32, .62, .17, "#E8DCC8"); [oval(c, -1.35 + dx, -3.24 + dy, .17, .08, "#E88A2E", 1, r) for dx, dy, r in ((-.2, .02, .5), (.1, .05, -.4), (.26, -.03, .9))]
    book(c, 1.02, -2.98, .92, v.get("mended", 0), -.03 + .01 * v.get("tap", 0) * np.sin(18 * t)); v.get("tap", 0) >= .02 and taparm(m, c, v["tap"]); daughter(m, c, v); glow(c, -1.75, .5, 7.5, "#FFB65C", .10)
def over(c, a, fn):
    """fn(c) painted as one sheet, a strong."""
    if a > .995: fn(c)
    elif a > .004: c.push_group(); fn(c); c.pop_group_to_source(); c.paint_with_alpha(a)
class view:
    """with view(c, x, y, z): the point (x, y) of a picture is in the middle of the frame, z times as large."""
    def __init__(self, c, x, y, z): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def dive(c, u, x, y, k):
    """The camera between the whole picture (u=0) and a part of it, k frames wide with its middle at (x, y) (u=1), at a steady rate."""
    z = (1 / k) ** u; f = (z - 1) / (1 / k - 1); f = f / z / k if u < 1 else 1.; return view(c, x * f, y * f, z)


# ---------------------------------------------------------------- the strip, and the dusk with the ring
STEP = 1.3
def _slots():
    """Every tile is as wide as its word needs. The last seven are all 1.3, and the strip is as long as 76 tiles of 1.3."""
    w = np.full(76, STEP); q = np.array([max(.62, NAMES[s].w * .3312 / NAMES[s].cap / .82) if s else .8 for s in TOKENS[:69]]) + .14; q += (69 * STEP - q.sum()) / 69; w[:69] = q; return np.r_[0, np.cumsum(w)[:-1]] + w / 2 - STEP / 2, w
XT, SLOT = _slots()          # the middle of every tile, and the room it has
def xt(j): return float(np.interp(j, range(76), XT))
def hue(c, x, y, w, h, a): box(c, x, y, w, h, .12 * h, "#FFB347", a)
def strip(m, c, cx, y, z, up=1., gold=0., hot=None, pale=0., a=1., g=0., cover=None, dim=0., n=76, lo=0):
    """The 75 tiles, and the hidden one at the right end. hot: {tile: how bright}. pale: how much the request looks left out. cover: {tile: share of the cloth}."""
    hot = hot or {}; h = .92 * z; big_ = 1.16 * z * m.px > 16
    rect(c, 0, y - .62 * z, 15, .22 * z, "#3E2530", a)
    for j in range(max(lo, int(np.searchsorted(XT, cx - 7.3 / z)) - 2), min(n, int(np.searchsorted(XT, cx + 7.3 / z)) + 2)):
        x, w = (XT[j] - cx) * z, (SLOT[j] - .14) * z; b = hot.get(j, 0.); b > .01 and glow(c, x, y, 1.5 * max(z, .35), "#FFD98A", .8 * b * a); d = dim * (1 - b); s = TOKENS[j] if j < OURS else "not"
        if big_: tile(c, x, y, w, h, s, up if j == OURS else 1., gold if j == OURS else 0., a, 0., g if j == OURS else 0., d)
        else: box(c, x, y - .05 * z, w, h, .12 * z, mix("#E3D2B0", "#7A6458", d), a); box(c, x, y, w, h, .12 * z, mix(mix(CREAM, "#FFE08A", b), "#8C7464", d), a); big_ or j == OURS and (lozenge(c, x, y, .3 * z, a, .5) if up < .5 else box(c, x, y, w, h, .12 * z, "#FFCF4D", a * gold))
    for j, u in (cover or {}).items(): cloth(m, c, (XT[j] - cx) * z, y, (SLOT[j] - .14) * z, h, u)
def cloth(m, c, x, y, w, h, u):
    if u < .01: return
    y = y + (1 - ease(0, 1, u)) * 2.6 * h; W, H = w * 1.22, h * 1.28; a = clip(4 * u)
    with at(c, x, y, 1, .04 + .5 * (1 - u)):
        box(c, .05 * h, -.1 * h, W, H, .08 * h, "#120A12", .35 * a); c.save(); rounded(c, 0, 0, W, H, .08 * h); c.clip(); rect(c, 0, 0, W, H, "#F2E4CC", a); n = 6
        for i in range(n): i % 2 or (rect(c, -W / 2 + (i + .5) * W / n, 0, W / n, H, "#A8453F", .55 * a), rect(c, 0, -H / 2 + (i + .5) * H / n, W, H / n, "#A8453F", .55 * a))
        c.restore(); stroke(c, [(-W / 2, -H * .2), (0, -H * .28), (W / 2, -H * .16)], .02 * h, "#7E302E", .5 * a)
ROOMW, _SHOP = 24., {}; HANG = (2.6, 8.9, 14.6, 20.7)          # the workshop repeats after 24 units; where its lamps hang
def _shop(c):
    """The workshop behind the strip: shelves with books, jars and pigeonholes, tools on the wall, a bench."""
    fade(c, 12, 0, 26, 9, [(0, "#54303A", 1), (.45, "#8A5140", 1), (.8, "#A8694A", 1), (1, "#5E3634", 1)])
    for i in range(33): rect(c, .73 * i, 0, .035, 9, "#4E2C30", .45)
    B = ["#A84F42", "#6F8055", "#D9A05B", "#5B3558", "#E3CFA6", "#8C6B4F", "#C27A4A"]
    def books(x, y, w, seed):
        e = x + w; i = 0
        while x < e - .16: p = U[(seed * 29 + i) % 600]; b, h = .13 + .13 * p[0], .55 + .38 * p[1]; i += 1; p[2] > .08 and box(c, x + b / 2, y + h / 2, b, h, .03, B[int(p[3] * 7)]) ; p[2] > .08 and rect(c, x + b / 2, y + h * .72, b, .05, "#F4E8CF", .5); x += b + .02
    def shelf(x, y, w): rect(c, x + w / 2, y - .07, w + .2, .15, "#6E4030"); rect(c, x + w / 2, y - .17, w + .2, .06, "#3E2228")
    for x, w in ((.4, 4.4), (11.4, 5.2)):
        box(c, x + w / 2, 1.1, w + .5, 5.0, .08, "#5A3230"); box(c, x + w / 2, 1.1, w + .2, 4.7, .05, "#432530")
        for r in range(4): shelf(x, -1.05 + 1.22 * r, w); books(x + .1, -1.0 + 1.22 * r, w * (.55 if r % 2 else .95), int(x) + 5 * r); r % 2 and [(oval(c, x + w * (.68 + .15 * q), -.66 + 1.22 * r, .22, .33, ["#D9A05B", "#8FA878"][q], .95), box(c, x + w * (.68 + .15 * q), -.33 + 1.22 * r, .2, .12, .03, "#6E4030")) for q in range(2)]
    X = 5.9; box(c, X + 2.1, 1.45, 4.6, 3.6, .08, "#6E4030")          # pigeonholes with letters
    for i in range(6):
        for j in range(5): x, y = X + .27 + .73 * i, .05 + .70 * j; p = U[(i * 5 + j + 60) % 600]; box(c, x, y, .62, .58, .03, "#3E2228"); p[0] > .35 and poly(c, [(x - .24, y - .26), (x + .2, y - .26), (x + .24, y + .1 + .1 * p[1]), (x - .18, y + .06 + .12 * p[2])], B[4] if p[3] > .3 else B[2])
    X = 17.6; box(c, X + 2.7, 1.5, 5.4, 3.3, .1, "#7E4B3A"); box(c, X + 2.7, 1.5, 5.1, 3.0, .08, "#94594A")          # tools on their board
    for i, x in enumerate(np.linspace(X + .6, X + 4.9, 7)):
        y = 2.6; disc(c, x, y + .1, .05, "#3A2230")
        if i % 3 == 0: box(c, x, y - .75, .13, 1.5, .05, "#D9A05B"); box(c, x, y - .05, .62, .27, .06, "#5E4A50")
        elif i % 3 == 1: stroke(c, [(x - .3, y - 1.6), (x, y - .1)], .09, "#C9BDB4"); stroke(c, [(x + .3, y - 1.6), (x, y - .1)], .09, "#C9BDB4"); disc(c, x, y - .12, .1, "#E0A24C")
        else: box(c, x, y - .35, .20, .6, .08, "#A84F42"); box(c, x, y - 1.05, .08, .9, .03, "#C9BDB4")
    rect(c, 12, -1.45, 25, .3, "#C08A5A"); rect(c, 12, -1.66, 25, .16, "#6E4030"); rect(c, 12, -2.9, 25, 2.4, "#5A3230"); [rect(c, 1.0 + 2.2 * i, -2.7, 1.9, 1.5, "#6E4038") for i in range(11)]; [disc(c, 1.0 + 2.2 * i, -2.3, .09, "#D9A05B") for i in range(11)]
    for x, k in ((5.3, 0), (10.6, 1), (17.1, 2), (23.3, 0)):          # on the bench
        if k == 0: box(c, x, -1.02, .5, .6, .08, "#8C6B4F"); [stroke(c, [(x + .05 * q, -.75), (x + .16 * q, -.1)], .06, B[q % 5]) for q in (-2, -1, 1, 2)]
        elif k == 1: [box(c, x, -1.22 + .17 * q, .9 - .08 * q, .15, .03, B[q + 1]) for q in range(4)]
        else: poly(c, [(x - .45, -1.3), (x + .45, -1.3), (x + .32, -.75), (x - .32, -.75)], "#A84F42"); [stroke(c, [(x, -.75), (x + .25 * q, -.2), (x + .5 * q, .1 - .1 * abs(q))], .07, "#8FA878") for q in (-1.2, -.5, .3, 1)]
def dusk(m, c, dx=0.):
    """What stands behind the strip: the workshop, a little out of focus, in the light of its lamps. It passes more slowly than the tiles."""
    if m.px not in _SHOP:
        w, h = int(ROOMW * m.px), int(9 * m.px); s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); d = cairo.Context(s); d.set_line_cap(1); d.set_line_join(1); d.translate(0, h / 2); d.scale(w / ROOMW, -h / 9); _shop(d)
        for x in HANG: glow(d, x, 1.9, 5.2, "#FFB95E", .50); glow(d, x, .8, 2.2, "#FFE0A0", .35)
        s.flush(); q = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w].astype(np.float32); q = gaussian_filter(q, (.030 * m.px, .030 * m.px, 0), mode=("nearest", "wrap", "nearest")); q[..., :3] = q[..., :3] * .74 + np.array([44, 30, 52]) * .26; q[..., 3] = 255; q = q.astype(np.uint8).copy(); _SHOP[m.px] = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, w, h), q
    s = _SHOP[m.px][0]; w, h = s.get_width(), s.get_height(); o = (.34 * dx + .03 * m.time) % ROOMW
    c.save(); c.translate(-7.4 - o, 4.5); c.scale(ROOMW / w, -9 / h); c.set_source_surface(s, 0, 0); c.get_source().set_extend(cairo.EXTEND_REPEAT); c.rectangle(0, 0, 2 * w, h); c.fill(); c.restore()
    for i, x in enumerate(HANG):
        X = (x - o + 1.5) % ROOMW - 1.5 - 7.4; g = .92 + .08 * np.sin(1.7 * m.time + 2 * i)
        if X < 9: line(c, [(X, 4.2), (X, 3.55)], .05, "#33202A"); poly(c, [(X - .55, 3.12), (X + .55, 3.12), (X + .2, 3.58), (X - .2, 3.58)], "#C98A3E"); glow(c, X, 2.95, 2.6, "#FFD08A", .8 * g); oval(c, X, 3.10, .42, .08, "#FFF4D0")
    motes(m, c, 70); fade(c, 0, -3.3, 15, 1.8, [(0, "#2B1A24", 0.), (1, "#2B1A24", .7)])
def ring(m, c, x, y, r, a=1., spark=-1., w=.20, spin=1.):
    """The loop of 9.2: a ring of light that turns. spark: where the spark is, 0 to 1."""
    if a < .01: return
    ink(c, "#FFC77A", .16 * a); c.set_line_width(w * 5); c.new_path(); c.arc(x, y, r, 0, 7); c.stroke(); ink(c, "#8A5434", a); c.set_line_width(w * 1.7); c.new_path(); c.arc(x, y, r, 0, 7); c.stroke(); n = 48
    for i in range(n):
        q = i / n * 2 * PI - .35 * m.time * spin; b = .45 + .55 * (np.sin(3 * q + 0) * .5 + .5); ink(c, mix("#D98E4A", "#FFE9B8", b), a); c.set_line_width(w); c.new_path(); c.arc(x, y, r, q, q + 2 * PI / n * .72); c.stroke()
    if 0 <= spark <= 1:
        for k in range(12): q = PI / 2 - 2 * PI * (spark - .012 * k); X, Y = x + r * np.cos(q), y + r * np.sin(q); glow(c, X, Y, (.9 - .06 * k), "#FFF3CF", (1 - k / 12) * a); k == 0 and disc(c, X, Y, .16, "#FFFFFF", a)
def ball(m, c, x, y, r, a=1., clear=0., threads=0., foggy=0., inside=None, shimmer=0.):
    """The glass ball. inside(c): a picture in frame units, seen through the glass."""
    if a < .01: return
    glow(c, x, y, r * 1.45, "#FFC58A", .35 * a); c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); g = cairo.RadialGradient(x - .3 * r, y + .35 * r, .1 * r, x, y, r); g.add_color_stop_rgba(0, *rgb("#6E4660"), a); g.add_color_stop_rgba(1, *rgb("#2B1A2C"), a); c.set_source(g); c.paint()
    if inside is not None and clear > .01:
        with at(c, x, y, r / 4.3): c.push_group(); inside(c); c.pop_group_to_source(); c.paint_with_alpha(clear * a)
    shimmer > .01 and glow(c, x + .1 * r, y - .3 * r, .8 * r, WATER, .7 * shimmer * a)
    if threads > .01:
        for i in range(9):
            q = (i - 4) * .2; u = clip(threads * 1.7 - .08 * abs(i - 4)); top = -1 + 1.9 * u; pts = [(x + r * (q + .035 * np.sin(5 * s + 1.2 * m.time + i)), y + r * s) for s in np.linspace(-1, top, 26)]; line(c, pts, .10 * r, WATER, .22 * a); line(c, pts, .045 * r, WATER, .9 * a); line(c, pts, .014 * r, FOAM, .85 * a)
    if foggy > .01:
        for i in range(26): p = U[i + 300]; fy = -1.15 + 2.1 * p[1] * foggy; glow(c, x + r * ((p[0] - .5) * 2 + .1 * np.sin(m.time * .5 + 7 * p[2])), y + r * fy, r * .75, "#D8CBD6", .75 * a * clip(foggy * 2))
    c.restore(); g = cairo.RadialGradient(x, y, .72 * r, x, y, r); g.add_color_stop_rgba(0, 1, .85, .7, 0); g.add_color_stop_rgba(.85, 1, .85, .7, .12 * a); g.add_color_stop_rgba(1, 1, .92, .82, .75 * a); c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
    with at(c, x - .48 * r, y + .52 * r, 1, .75): c.scale(1, .5); glow(c, 0, 0, .30 * r, "#FFFFFF", .75 * a)
    stroke(c, [(x + .35 * r, y - .80 * r), (x + .66 * r, y - .62 * r), (x + .82 * r, y - .30 * r)], .035 * r, "#FFE9CF", .55 * a)
def door(c, x, y, word, up, k=1., a=1., rock=0., g=.4): tile(c, x, y, 3.3 * k, 2.1 * k, word, up, 0., a, rock, g)
def paper(c, x, y, w, h, ws, a=1., turn=0., gap=.8, color="#F3E7CE", k=1.):
    if a < .01: return
    with at(c, x, y, k, turn): box(c, .1, -.14, w, h, .08, "#120A12", .4 * a); box(c, 0, 0, w, h, .08, color, a); [q.draw(c, 0, ((len(ws) - 1) / 2 - i) * gap, 1., a, room=w - .7) for i, q in enumerate(ws)]


# ---------------------------------------------------------------- the tower: 75 rivers, twelve floors
FLOOR, FOOT = 9., 2.0; ROOF = FOOT + 12 * FLOOR; LASTX = STEP * 74; NUM = {f: Word(str(f), 90, CREAM) for f in range(1, 13)}
gal = lambda f: FOOT + (f - 1) * FLOOR + 2.5          # the height of the beams in the gallery of a floor
def _river(w, h, seed=4):
    """A piece of river that repeats: strands of light in blue water."""
    y = np.arange(h) / h; x = (np.arange(w) + .5) / w * 2 - 1; r = np.random.default_rng(seed); v = np.zeros((h, w)); warm = np.zeros((h, w))
    for i in range(13):
        q = sum(r.uniform(.05, .22) / k * np.sin(2 * PI * (k * y + r.random())) for k in (1, 2, 3)) + r.uniform(-.75, .75); b = np.clip(.45 + .75 * np.sin(2 * PI * (r.integers(1, 4) * y + r.random())), 0, 1); s = np.exp(-((x[None] - q[:, None]) / r.uniform(.035, .10)) ** 2) * b[:, None]
        if i % 5 == 4: warm += .8 * s
        else: v += s
    v = np.clip(v, 0, 1)[..., None]; warm = np.clip(warm, 0, 1)[..., None]; col = rgb("#2459BE") * (1 - v) + rgb("#A9CEFF") * v; col = col * (1 - .75 * warm) + rgb("#FFD79A") * .75 * warm; al = np.clip((1 - abs(x)) * 2.6, 0, 1)[None, :, None] * np.clip(.80 + .3 * v + .2 * warm, 0, 1); al = np.broadcast_to(al, v.shape)
    a = np.concatenate([col[..., 2::-1] * al, al], -1); return (np.clip(a, 0, 1) * 255).astype(np.uint8)
_RIV = {}
def _tex(k):
    if k not in _RIV:
        a = _river(96, 1536); f = 1 << k; a = a.reshape(1536 // f, f, 96 // f, f, 4).mean((1, 3)).astype(np.uint8).copy(); b = np.concatenate([a, a[:, ::-1]], 1).copy(); s = [cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, q.shape[1], q.shape[0]) for q in (a, a[:, ::-1].copy())]; _RIV[k] = s
    return _RIV[k]
def river(m, c, x, y0, y1, z, off, a=1., k=0, wide=.92):
    """One river, z times as large, between two heights of the frame. off: how far its water is, in world units."""
    if a < .01 or y1 <= y0: return
    lod = int(np.clip(np.floor(np.log2(96 / max(wide * z * m.px, 1))), 0, 4)); s = _tex(lod)[k % 2]; w, h = s.get_width(), s.get_height(); W, H = wide * z, 9.6 * z; q = cairo.SurfacePattern(s); q.set_extend(cairo.EXTEND_REPEAT); q.set_filter(cairo.FILTER_BILINEAR)
    M = cairo.Matrix(w / W, 0, 0, -h / H, -(x - W / 2) * w / W, (off % 9.6) * h / 9.6); q.set_matrix(M); c.save(); c.rectangle(x - W / 2, y0, W, y1 - y0); c.clip(); c.set_source(q); c.paint_with_alpha(clip(a)); c.restore()
NICHE = LASTX + 1.42          # head 12 of floor 8 has a place of its own, right of the last river
def _arch(c, x, y0, w, h, color, a=1.): ink(c, color, a); c.new_path(); c.move_to(x - w / 2, y0); c.line_to(x - w / 2, y0 + h - w / 2); c.arc_negative(x, y0 + h - w / 2, w / 2, PI, 0); c.line_to(x + w / 2, y0); c.close_path(); c.fill()
def alcoves(m, c, X, Y, b, z, on, fine):
    """The twelve places of the heads on floor 8. In the last one stands a brass lantern that looks back along the strip."""
    if fine:
        for k in range(1, 12): x = X(LASTX - 1.06 * (12 - k) + .33); abs(x) < 8 and (_arch(c, x, Y(b + .15), .86 * z, 3.7 * z, "#A8744E"), _arch(c, x, Y(b + .15), .68 * z, 3.58 * z, "#3E2430"), glow(c, x, Y(b + 2.9), .9 * z, "#FFC477", .55))
    x, y = X(NICHE), Y(b + .15)
    if x > 9 or x < -9: return
    _arch(c, x, y, 2.04 * z, 4.22 * z, "#D9A05B"); _arch(c, x, y, 1.80 * z, 4.10 * z, "#7E4B44"); _arch(c, x, y, 1.62 * z, 4.0 * z, "#4A2834")
    if not fine: glow(c, x, y + 2.4 * z, 2.2 * z, "#FFDB9A", .8); return
    for i in range(9): q = PI * (i + .5) / 9; X_, Y_ = x + .92 * z * np.cos(q), y + (3.18 + .92 * np.sin(q)) * z; line(c, [(X_, Y_), (x + .80 * z * np.cos(q), y + (3.18 + .80 * np.sin(q)) * z)], .03 * z, "#4A2834", .8)
    c.save(); c.new_path(); c.move_to(x - .81 * z, y); c.line_to(x - .81 * z, y + 3.19 * z); c.arc_negative(x, y + 3.19 * z, .81 * z, PI, 0); c.line_to(x + .81 * z, y); c.close_path(); c.clip(); glow(c, x, y + 3.2 * z, (1.7 + 1.4 * on) * z, "#FFD08A", .5 + .5 * on); [box(c, x + (.42 * (i % 2) * 2 - .42) * z, y + (.55 + .55 * (i // 2)) * z, .74 * z, .46 * z, .04 * z, "#8C5446", .16 + .2 * on) for i in range(10)]; c.restore()
    line(c, [(x, y + 4.0 * z), (x, y + 3.62 * z)], .04 * z, "#3A2230"); poly(c, [(x - .27 * z, y + 3.42 * z), (x + .27 * z, y + 3.42 * z), (x + .12 * z, y + 3.66 * z), (x - .12 * z, y + 3.66 * z)], "#E0A24C"); glow(c, x, y + 3.35 * z, (.8 + .8 * on) * z, "#FFE3A8", .7 + .3 * on); disc(c, x, y + 3.39 * z, .10 * z, "#FFF7DC")
    B1, B2, B3 = "#B87A32", "#E3AC55", "#7A4A22"          # the lantern on its stand
    poly(c, [(x - .60 * z, y), (x + .60 * z, y), (x + .42 * z, y + .22 * z), (x - .42 * z, y + .22 * z)], B3); box(c, x, y + 1.05 * z, .17 * z, 1.75 * z, .04 * z, B1); box(c, x - .03 * z, y + 1.05 * z, .05 * z, 1.70 * z, .02 * z, B2); disc(c, x, y + 1.95 * z, .17 * z, B3)
    with at(c, x + .06 * z, y + 2.50 * z, z, .05 * np.sin(.7 * m.time) * (.3 + .7 * on)):
        box(c, .02, 0, .98, .92, .16, B3); box(c, .02, .02, .92, .84, .14, B1); box(c, .02, .24, .80, .14, .06, B2, .8); poly(c, [(-.42, .30), (-.80, .46), (-.80, -.46), (-.42, -.30)], B2); line(c, [(-.80, .46), (-.80, -.46)], .07, B3); oval(c, -.80, 0, .10, .43, mix("#6E4A2E", "#FFF1C4", .25 + .75 * on)); disc(c, .10, -.04, .20, mix("#4A2834", "#FFD37A", .3 + .7 * on)); line(c, [(-.10, -.04), (.30, -.04)], .03, B3); line(c, [(.10, -.24), (.10, .16)], .03, B3)
        on > .01 and (glow(c, -.85, 0, 1.0, "#FFE9B0", .9 * on), glow(c, .1, -.04, .6, "#FFD37A", .5 * on))
def tower(m, c, cx, cy, z, up=0., gold=0., bars_=None, lit=0., keys=0., query=0., hot=None, pale=0., nums=1., cover=None, dim=0., mist=0., tiles=True, curtain=1., lamp12=0., first=0., thin=1., big=1., pulse=-1.):
    """The point (cx, cy) of the tower is in the middle of the frame, z times as large. The hidden tile is number 75."""
    t = m.time; X = lambda x: (x - cx) * z; Y = lambda y: (y - cy) * z; top, bot = cy + 4.1 / z, cy - 4.1 / z
    fade(c, 0, 0, 15, 9, [(0, "#33202F", 1), (.6, "#4A2D38", 1), (1, "#5E3A38", 1)]); xa, xb = max(-7.3, X(-4)), min(7.3, X(103))
    if Y(ROOF) < 4.1:           # above the roof: the inside of the glass, with some warm light
        y = max(Y(ROOF), -4.1); fade(c, 0, (4.1 + y) / 2, 15, 4.1 - y, [(0, "#3A2236", 1), (1, "#80503F", 1)]); glow(c, 2, y, 6.5, "#FFB468", .35)
    fine = z > .30
    for f in range(1, 13):
        b = FOOT + (f - 1) * FLOOR
        if b > top or b + FLOOR < bot: continue
        fade(c, (xa + xb) / 2, Y(b + 2.4), xb - xa, 4.8 * z, [(0, "#8A5540", 1), (.3, "#6B4038", 1), (1, "#4A2C36", 1)]); rect(c, (xa + xb) / 2, Y(b + 6.6), xb - xa, 3.6 * z, "#5B3640")
        if fine:
            j0, j1 = int((xa / z + cx) / 1.1) - 1, int((xb / z + cx) / 1.1) + 2
            for r in range(4):
                for j in range(j0, j1): p = U[(j * 7 + r * 31 + f * 13) % 600]; box(c, X(1.1 * j + .55 * (r % 2)), Y(b + 5.25 + .9 * r), 1.0 * z, .8 * z, .06 * z, mix("#7A4640", "#94594A", p[0]), .9)
        else:
            [rect(c, (xa + xb) / 2, Y(b + 5.25 + .9 * r), xb - xa, .78 * z, "#7E4B44") for r in range(4)]
        if f == 8: alcoves(m, c, X, Y, b, z, lamp12, fine)
        rect(c, (xa + xb) / 2, Y(b + 4.75), xb - xa, .3 * z, "#C08A5A"); rect(c, (xa + xb) / 2, Y(b + 8.75), xb - xa, .45 * z, "#3A2230"); rect(c, (xa + xb) / 2, Y(b + .0), xb - xa, .3 * z, "#A8744E")
    ja, jb = max(0, int(np.searchsorted(XT, cx - 7.6 / z)) - 1), min(74, int(np.searchsorted(XT, cx + 7.6 / z))); y0, y1 = max(-4.1, Y(.55)), min(4.1, Y(ROOF + 1.2)); speed = 1.6 if fine else 3.2
    if not fine:           # a second row of rivers behind, for depth
        for j in range(0, 75, 1): river(m, c, X(STEP * (j + .5)) * .97, y0, y1, z, t * 2.1 + 5 * U[j][2], .30 * curtain * (.6 + .4 * np.sin(.23 * j + .4 * t)), j)
    for j in range(ja, jb + 1): river(m, c, X(XT[j]), y0, y1, z, t * speed + 9 * U[j][0], curtain * (1 - .55 * dim) * (.84 + .16 * np.sin(.35 * j - .55 * t)), j, (min(.92, SLOT[j] - .2) if fine else 1.12) * thin)
    if pulse > 0:           # light that runs down the rivers, to the last tile
        for j in range(ja, jb + 1): x = X(XT[j]); q = pulse % 1.4 - .05 * (74 - j); y = lerp(5.2, Y(.4), q); 0 < q < 1 and [glow(c, x, y + .16 * k * z, (.72 - .08 * k) * z, "#FFF0C4", .75 * (1 - k / 6)) for k in range(6)]
    # the lamps of the galleries, and their light on the water
    for f in range(1, 13):
        b = FOOT + (f - 1) * FLOOR
        if b > top or b + FLOOR < bot: continue
        yl = Y(b + 4.1); g = cairo.LinearGradient(0, Y(b + 4.6), 0, Y(b + .2)); g.add_color_stop_rgba(0, *rgb("#FFC477"), .34); g.add_color_stop_rgba(1, *rgb("#FFC477"), .0); c.set_source(g); c.rectangle(xa, Y(b + .2), xb - xa, 4.4 * z); c.fill()
        if fine:
            for k in range(11 if f == 8 else 12, 0 if f == 8 else -90, -1):
                x = X(LASTX - 1.06 * (12 - k))
                if x < -7.6: break
                if x > 7.6: continue
                on = 0.; line(c, [(x + .33 * z, Y(b + 4.6)), (x + .33 * z, yl)], .03 * z, "#3A2230"); glow(c, x + .33 * z, yl - .1 * z, (1.0 + 1.6 * on) * z, "#FFDB9A", .75 - .35 * (lamp12 if f == 8 else 0) + on); poly(c, [(x + .20 * z, yl), (x + .46 * z, yl), (x + .39 * z, yl + .2 * z), (x + .27 * z, yl + .2 * z)], "#D9964C"); disc(c, x + .33 * z, yl - .03 * z, .085 * z, "#FFF4D0")
        else:
            for k in range(0, 100, 3): glow(c, X(k), yl, (1.3 + .8 * U[(3 * k + 17 * f) % 600][0]) * z, "#FFDB9A", .65)
    if keys > .01 or query > .01:
        y = Y(gal(8) - .82)
        for j in range(ja, 75):
            u = clip(keys * 2.2 - .10 * (74 - j)); x = X(XT[j])
            if u > .01:
                with at(c, x, y - .9 * z * (1 - u), z * .9 * big): glow(c, 0, 0, .9, "#7FE0CC", .5 * u); stroke(c, [(0, -.05), (0, -.95)], .13, "#4FC3AF", u); stroke(c, [(0, -.92), (.26, -.92)], .12, "#4FC3AF", u); stroke(c, [(0, -.66), (.2, -.66)], .12, "#4FC3AF", u); ink(c, "#4FC3AF", u); c.set_line_width(.13); c.new_path(); c.arc(0, .2, .24, 0, 7); c.stroke()
        if query > .01: x = X(NICHE) - .55 * z; l = 3.4 * z * ease(0, 1, query); y_ = Y(gal(8) + .15); glow(c, x - l, y_, 1.3 * z, "#FF9A3C", .8 * query); line(c, [(x, y_), (x - l + .3 * z, y_)], .26 * z, "#FF9A3C", query); poly(c, [(x - l - .25 * z, y_), (x - l + .42 * z, y_ + .42 * z), (x - l + .42 * z, y_ - .42 * z)], "#FF9A3C", query)
    if first > .01: x = X(LASTX); line(c, [(x + .42 * z, y0), (x + .42 * z, y1)], .05 * z, "#FFD36B", .8 * first); line(c, [(x - .42 * z, y0), (x - .42 * z, y1)], .05 * z, "#FFD36B", .8 * first)
    if mist > .01:
        for f in range(9, 13): b = FOOT + (f - 1) * FLOOR; b < top and b + FLOOR > bot and [fog(m, c, X(LASTX - 9 * q), Y(b + 4.7), 11 * z, 6.5 * z, mist, f * 3 + q) for q in range(0, 6 if z < .3 else 3)]
    if tiles and Y(0) > -5: Y(-.9) > -4.2 and fade(c, 0, (Y(-.4) - 4.2) / 2, 15, Y(-.4) + 4.2, [(0, "#6E4238", 1), (1, "#4A2C36", 1)]); Y(0) > -5 and glow(c, 0, Y(-.6), 7, "#FFB468", .35); strip(m, c, cx, Y(0), z, up, gold, hot, pale, 1., .5, cover, dim)
    if nums > .01:
        for f in range(1, 13):
            y = Y(FOOT + (f - 1) * FLOOR + (6.7 if z < .5 else 5.8)); nums_ = nums * ease(-3.0, -2.5, y)
            if y < 4.6 and nums_ > .01: box(c, -6.0, y, 1.55, 1.15, .22, NIGHT, .82 * nums_); NUM[f].draw(c, -6.0, y, .80, nums_)
PC = {s: Word(s, 64, INK) for s in ("it", "not", "30%", "40%", "3%", "45%", "18%", "33%")}
def bars(c, x, y, k, it, no, names=0., pct=None, hem=1., glow_=(0, 0), gold=0., a=1., room_=8.):
    """The two bars, on the height y. it and no: shares. pct: a pair of labels over them."""
    if a < .01: return
    for i, (s, q) in enumerate((("it", it), ("not", no))):
        X, h = x + (i - .5) * 1.25 * k, max(q * room_ * k, .05 * k); col = mix("#F7F2EC", "#FFCF4D", gold if i else 0); glow_[i] > .01 and glow(c, X, y + h * .6, max(1.6 * k, h), "#FFE3A8", .7 * glow_[i] * a); box(c, X + .05, y + h / 2 - .05, .86 * k, h, .09 * k, "#120A12", .4 * a); box(c, X, y + h / 2, .86 * k, h, .09 * k, col, a)
        names > .01 and PC[s].draw(c, X, y - .42 * k, .66 * k, a * clip(2 * names - i)); pct and pct[i] and PC[pct[i]].draw(c, X, y + h + .36 * k, .62 * k, a * clip(2 * names - i))
    if hem > .01: [box(c, x + (1.28 + .25 * i) * k, y + .5 * k * q, .19 * k, k * q, .04 * k, "#D9CCC4", .85 * a * hem) for i, q in enumerate((.22, .17, .15, .11, .09, .08))]
def beam(m, c, pts, w, color="#FFF6E6", a=1., go=1., flow=1., tip=1.):
    """A beam along a line of points. go: how far it has come."""
    if a < .01 or go < .01: return
    n = len(pts); e = max(2, int(n * clip(go))); P = pts[:e]; line(c, P, w * 5, color, .10 * a); line(c, P, w * 2.6, color, .20 * a); line(c, P, w, color, .95 * a)
    if flow:
        for q in range(4): u = (m.time * .22 + q / 4) % 1; i = int(u * n); i < e and glow(c, *pts[min(i, n - 1)], w * 6, "#FFFFFF", .8 * a)
    go < .995 and glow(c, *P[-1], w * 14, "#FFFFFF", a * tip)
def arch(x0, x1, y, h, n=70):
    u = np.linspace(0, 1, n); return np.column_stack([x0 + (x1 - x0) * (3 * u ** 2 - 2 * u ** 3), y + h * (1 - (2 * u - 1) ** 2) ** .62])


# ---------------------------------------------------------------- the house from outside
WIN = (0., .55, .165)          # the lit window: its middle, and its width as a share of the frame
def facade(m, c, glassy=0., spring=0., inside=None, see=None):
    """The narrow house on the little square. inside(c): the room, in frame units, seen through the window. see(c): what shows when the house turns to glass."""
    t = m.time; sn = 1 - spring; fade(c, 0, 0, 15, 9, [(0, mix("#3B2442", "#B9808C", spring), 1), (.7, mix("#8A5A6C", "#F2C79E", spring), 1), (1, mix("#A8788A", "#F6D8B0", spring), 1)])
    for i in range(9): x = -7.4 + 1.85 * i; h = 1.0 + 1.6 * U[i + 7][0]; box(c, x, -.2 + h / 2, 1.8, 3.4 + h, .02, mix("#5B3A50", "#B58072", spring)); poly(c, [(x - 1.05, 1.5 + h), (x + 1.05, 1.5 + h), (x, 2.35 + h)], mix("#CDBBCB", "#9A6152", spring)); [glow(c, x + dx, 1.0 + h - q * .8, .4, LAMP, .5 * sn) for dx in (-.35, .4) for q in range(2)]
    rect(c, 0, -3.65, 15, 1.4, mix("#D9C8D4", "#CDB48E", spring)); glow(c, 0, -3.0, 6, "#FFCF8E", .5)
    def house(x, w, top, wall, roof):
        rect(c, x, (top - 3.0) / 2, w, top + 3.0, wall); poly(c, [(x - w / 2 - .22, top), (x + w / 2 + .22, top), (x, top + .62 * w)], roof); poly(c, [(x - w / 2 - .30, top - .06), (x - w / 2 + .1, top - .06), (x + .06, top + .62 * w - .1), (x, top + .62 * w + .12)], mix("#F3E9F0", roof, spring)); poly(c, [(x + w / 2 + .30, top - .06), (x + w / 2 - .1, top - .06), (x - .06, top + .62 * w - .1), (x, top + .62 * w + .12)], mix("#D9C9D6", roof, spring))
    for x, w, top, wall in ((-5.4, 3.0, 1.1, "#7C5B52"), (5.4, 3.1, 1.3, "#6B6A4E")):
        house(x, w, top, wall, "#6E3F36")
        for dx in (-.7, .7):
            for y in (.35, -1.25): box(c, x + dx, y, .82, 1.05, .05, "#4A2E30"); box(c, x + dx, y, .68, .9, .03, mix("#FFCE80", "#D8B49A", spring)); glow(c, x + dx, y, 1.1, LAMP, .45 * sn); rect(c, x + dx, y, .05, .9, "#4A2E30"); rect(c, x + dx, y + .1, .68, .05, "#4A2E30")
    w, top = 3.9, 1.95; house(0, w, top, "#8E4A3E", "#7A4238")
    for r in range(20):
        for q in range(9): p = U[(r * 9 + q) % 600]; X = -1.75 + .44 * q + .22 * (r % 2); X < 1.85 and p[0] > .45 and box(c, X, top - .15 - .245 * r, .38, .17, .02, "#A65C4A", .5)
    if glassy > .01 and see is not None:
        c.save(); c.move_to(-1.95, -3.0); [c.line_to(*p) for p in ((1.95, -3.0), (1.95, 1.95), (0, 4.36), (-1.95, 1.95))]; c.close_path(); c.clip(); c.push_group(); see(c); c.pop_group_to_source(); c.paint_with_alpha(glassy); c.restore(); line(c, [(-1.95, -3.0), (-1.95, 1.95), (0, 4.36), (1.95, 1.95), (1.95, -3.0), (-1.95, -3.0)], .07, "#FFE6C4", glassy)
    g = 1 - glassy
    if g > .01:
        box(c, 0, -2.15, 1.05, 1.7, .08, "#4E5B3C", g); box(c, 0, -1.72, .6, .5, .05, "#FFD58E", g); disc(c, .36, -2.25, .06, "#E0B050", g); [(box(c, dx, -1.35, .75, .85, .04, "#4A2E30", g), box(c, dx, -1.35, .62, .72, .03, "#E9B26A", g)) for dx in (-1.3, 1.3)]
        x, y, k = WIN; W, H = 14.22 * k, 8 * k; glow(c, x, y, 2.6, LAMP, .6 * g * (1 - .5 * spring)); box(c, x, y, W + .26, H + .26, .05, "#5A3726", g)
        if inside is not None and g > .5:
            with at(c, x, y, k): c.save(); c.rectangle(-7.11, -4, 14.22, 8); c.clip(); inside(c); c.restore()
        else: box(c, x, y, W, H, .02, "#FFD48C", g)
        box(c, x, y - H / 2 - .2, W + .6, .16, .04, "#6E4632", g); box(c, x, y - H / 2 - .09, W + .55, .12, .06, "#FBF3F4", g * sn)
    disc(c, 2.55, .2, .0, "#FFFFFF"); rect(c, 2.55, -1.6, .10, 2.9, "#33222C"); glow(c, 2.55, .0, 2.4, LAMP, .8 * (1 - .6 * spring)); box(c, 2.55, .02, .36, .5, .08, "#FFE7AE")
    sn > .01 and flakes(m, c, sn, 150, .05)
def sill(c, spring=0.):
    """The frame of the window, when the camera stands right in it."""
    for x, y, w, h in ((-7.0, 0, .5, 9), (7.0, 0, .5, 9), (0, 3.95, 15, .45), (0, -3.95, 15, .5)): rect(c, x, y, w, h, "#6B4632")


# ---------------------------------------------------------------- the city under snow
CITY = {}
def _city(lit):
    """The saved map of the series, painted again: snow on the roofs, warm walls. lit: with light in the windows."""
    if lit not in CITY:
        a = np.asarray(Image.open(HERE.parents[2] / "tools" / "city.png")).astype(np.float32) / 255; k = np.asarray(Image.open(HERE.parents[2] / "tools" / "city_districts.png")); r, g, b = (a[..., i:i + 1] for i in range(3)); h, w = r.shape[:2]; y, x = np.mgrid[0:h, 0:w]; x = (x - w / 2) / 240; y = (h / 2 - y) / 240; land = rgb("#5E4559") * (1.12 - .30 * np.clip(np.hypot(x, y) / 8, 0, 1))[..., None] + rgb("#7A4A2E") * (.55 * np.exp(-((np.hypot(x, y) - 3.4) / .9) ** 2))[..., None] * (1. if lit else .3); rr = np.random.default_rng(12)
        for i in range(900):         # snowy trees on the fields
            X, Y = rr.uniform(-7.1, 7.1), rr.uniform(-4, 4)
            if np.hypot(X, Y) < 3.75 or np.hypot(X - 5.5, Y + 2.6) < 1.5 or np.sin(1.3 * X + 2 * Y) + np.sin(2.1 * Y - X) < .2: continue
            d = rr.uniform(.010, .026); i0, i1, j0, j1 = int(960 - (Y + .1) * 240), int(960 - (Y - .1) * 240), int(1707 + (X - .1) * 240), int(1707 + (X + .1) * 240); sl = np.s_[max(i0, 0):max(i1, 0), max(j0, 0):max(j1, 0)]; q = np.hypot(x[sl] - X, y[sl] - Y); b_ = np.clip((d - q) * 240, 0, 1)[..., None]; land[sl] = land[sl] * (1 - b_) + (rgb("#6A5066") * .5 + rgb("#F4E8EE") * .5 * np.clip(1 + (y[sl] - Y) / d, 0, 2)[..., None]) * b_
        z = sum(q * np.exp(-((x - X) / A) ** 2 - ((y - Y) / B) ** 2) for X, Y, A, B, q in ((-6.5, 3.4, 1.15, .9, 1.), (-5.2, 3.75, .9, .6, .62), (-6.9, 2.2, .7, .7, .55))); gy, gx = np.gradient(z); s = np.clip(.5 + 95 * (-gx * .6 - gy * .8 * -1), 0, 1)[..., None]; hill = np.clip(z * 2.2 - .15, 0, 1)[..., None]; hill = np.clip(hill * 1.5, 0, 1); land = land * (1 - hill) + (rgb("#755C78") * (1 - s) + rgb("#F0E4EA") * s) * hill
        inner = (np.hypot(x, y) < 3.5)[..., None]; land = np.where(inner, rgb("#4E3340") if lit else rgb("#44303F"), land); isl = (np.hypot((x - 5.55) / 1.2, (y + 2.55) / .9) < .78)[..., None]; land = np.where(isl, rgb("#7A5E6A"), land)
        hills = (k == 14)[..., None]; snow = np.clip(r * 1.75, 0, 1); on = np.clip(r * 9, 0, 1); col = land * (1 - on) + (rgb("#8C7391") * (1 - snow) + rgb("#FBF1F3") * snow) * on; wall = b * np.where(hills, .28, .95); col = col * (1 - wall) + (rgb("#C79A80") if lit else rgb("#8E6E72")) * wall
        if lit: col = col + g * rgb("#FFB95E") * 1.05
        else: col = col * .80
        q = (np.clip(col, 0, 1) * 255).astype(np.uint8); out = np.dstack([q[..., ::-1], np.full((h, w), 255, np.uint8)]).copy(); CITY[lit] = (cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, w, h), out)
    return CITY[lit][0]
def city(m, c, cx=0., cy=0., z=1.08, turn=0., lit=9., a=1., hillfog=1., snow=1., centre=1., hills=0.):
    """The whole city from above. lit: how far from the middle the windows are lit. hills: how much the fourteenth district shines."""
    if a < .01: return
    c.save(); c.scale(z, z); c.rotate(turn); c.translate(-cx, -cy)
    def lay_(s, a):
        c.save(); c.scale(1 / 240, -1 / 240); c.translate(-1707, -960); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD if z < 1.5 else cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.paint_with_alpha(a); c.restore()
    lit < 8.9 and lay_(_city(False), a)
    if lit > 8.9: lay_(_city(True), a)
    elif lit > .05: c.push_group(); lay_(_city(True), a); c.pop_group_to_source(); g = cairo.RadialGradient(0, 0, max(0, .72 * lit - .3), 0, 0, lit); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.mask(g)
    if centre > .01: glow(c, 0, 0, .85, "#FFC477", .5 * centre * a); s = .55 / 3.9; c.save(); c.new_path(); c.arc(0, 0, .56, 0, 7); c.clip(); c.scale(s, s); lay(m, c, square_still(m, True), a * centre); c.restore()
    if hillfog > .01:
        for i, (x, y) in enumerate(((-6.35, 3.2), (-5.4, 2.6), (-6.6, 1.9), (-4.7, 3.3), (-5.9, 1.4))): fog(m, c, x, y, 2.6, 1.0, .75 * hillfog * a, 5 + i)
        for i, (x, y) in enumerate(((-6.3, 3.15), (-5.45, 3.4), (-6.55, 2.2), (-5.75, 2.55), (-4.95, 2.9))): u = .75 + .25 * np.sin(1.3 * m.time + 2 * i); glow(c, x, y, .30, "#FFD65A", u * a * hillfog); disc(c, x, y, .04, "#FFF0B8", a * hillfog)
    if hills > .01:
        glow(c, -5.9, 2.75, 3.4, "#FFB938", .85 * hills * a); glow(c, -5.9, 2.75, 1.7, "#FFE08A", .55 * hills * a)
        for i in range(16): p = U[i + 420]; x, y = -5.85 + 2.5 * (p[0] - .5), 2.7 + 1.9 * (p[1] - .5); u = hills * a * (.7 + .3 * np.sin(2.1 * m.time + 5 * p[2])); glow(c, x, y, .42, "#FFE08A", u); disc(c, x, y, .055, "#FFF8DC", u)
    c.restore(); snow > .01 and flakes(m, c, .8 * snow * a, 190, .032)


# ---------------------------------------------------------------- the numbers of one head, and what shaped them
def _tables():
    r = np.random.default_rng(3); y, x = np.mgrid[0:26, 0:26] / 25.; P = [.5 + .5 * np.sin(9 * x + 4 * y ** 2) * np.cos(5 * y), .5 + .5 * np.sin(11 * (x + y)) * (1 - .5 * x), np.exp(-((x - y) / .13) ** 2) + .35 * np.sin(8 * x) ** 2, .5 + .5 * np.cos(14 * np.hypot(x - .3, y - .6))]; return [np.clip(p + r.normal(0, .10, p.shape), 0, 1) for p in P]
TAB4 = _tables(); NOISE = np.random.default_rng(8).random((6, 4, 26, 26))
def cells(m, c, x, y, w, i, order, a=1., shake=0., tint=None):
    """One of the four tables of a head. order: 0 static, 1 the pattern that training left. Not measured: an illustration."""
    k = int(m.time * 9); f = m.time * 9 - k; n = NOISE[k % 6][i] * (1 - f) + NOISE[(k + 1) % 6][i] * f; o = clip(order); v = TAB4[i] * o + n * (1 - o) + shake * (n - .5) * .55; col = mix("#3C2836", "#EFE3D8", 0) * (1 - np.clip(v, 0, 1)[..., None]) + rgb("#F1E6DC") * np.clip(v, 0, 1)[..., None]
    if tint is not None: col = col * (1 - .28 * tint[1]) + rgb(tint[0]) * .28 * tint[1]
    q = np.zeros((26 * 8, 26 * 8, 4), np.uint8); big_ = np.kron(col[..., ::-1], np.ones((8, 8, 1))); edge = np.ones((8, 8)); edge[0] = edge[-1] = .0; edge[:, 0] = edge[:, -1] = .0; e = np.kron(np.ones((26, 26)), edge)[..., None]; q[..., :3] = np.clip(big_ * e + rgb("#2B1C28")[::-1] * (1 - e), 0, 1) * 255; q[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, 208, 208); box(c, x + .06, y - .1, w + .3, w + .3, .1, "#120A12", .4 * a); box(c, x, y, w + .26, w + .26, .1, "#7A4A3C", a); c.save(); c.translate(x - w / 2, y + w / 2); c.scale(w / 208, -w / 208); c.set_source_surface(s, 0, 0); c.paint_with_alpha(clip(a)); c.restore()
def sheet(c, x, y, k, turn, a=1., seed=0):
    with at(c, x, y, k, turn): box(c, .05, -.07, 1.5, 2.0, .05, "#120A12", .3 * a); box(c, 0, 0, 1.5, 2.0, .05, "#F6EAD2", a); rect(c, -.2, .72, .8, .13, "#8A5A4A", a); [rect(c, -.60 + .6 * q, .42 - .19 * i, 1.2 * q, .06, "#A98F7A", .8 * a) for i, q in enumerate(.55 + .45 * U[(seed + j) % 600][1] for j in range(7))]
def rush(m, c, a=1., n=40, speed=1.):
    """Pages that fly past us, out of the middle."""
    if a < .01: return
    for i in range(n):
        p = U[(i * 5 + 11) % 600]; u = (p[0] + m.time * .33 * speed) % 1; q = 2 * PI * p[1]; d = .8 + 11 * u ** 2.2; k = .10 + 1.0 * u ** 2; X, Y = d * np.cos(q), .62 * d * np.sin(q); glow(c, X, Y, 1.5 * k, "#FFD9A0", .5 * a * clip(4 * u)); sheet(c, X, Y, k, .9 * (p[2] - .5) + .4 * u, a * clip(4 * u), i)
def person(c, x, y, k, coat, hair, skin, card=0., which=1, t=0.):
    with at(c, x, y, k):
        poly(c, [(-.75, -1.6), (.75, -1.6), (.62, -.25), (.32, .02), (-.32, .02), (-.62, -.25)], coat); box(c, 0, .08, .24, .3, .08, skin); oval(c, 0, .45, .34, .42, skin); c.save(); c.rectangle(-.6, .50, 1.2, .6); c.clip(); oval(c, 0, .50, .38, .44, hair); c.restore(); [disc(c, s * .13, .42, .04, "#2A1C24") for s in (-1, 1)]; stroke(c, [(-.1, .24), (0, .20), (.1, .24)], .03, "#7A3A34")
        s = which; h = -.35 + 1.0 * card; stroke(c, [(s * .55, -.35), (s * .85, -.55 + .4 * card), (s * .80, h)], .22, coat); disc(c, s * .80, h, .12, skin); card > .05 and (box(c, s * .80, h + .48, .72, .92, .08, "#FFF6E4", card), [rect(c, s * .80, h + .66 - .17 * i, .5, .06, "#B39A86", card) for i in range(3)], box(c, s * .80, h + .18, .5, .12, .04, MOSS if s > 0 else HONEY, card))


# ---------------------------------------------------------------- the last page
LAST = "So the years pass, and repeat each|other; so the same events revolve in|the cycles of time. What will be the|next adventures of the Moonstone?|Who can".split("|"); PRINT = [[Word(s, 55, "#3A2630", "MEDIUM") for s in l.split()] for l in LAST]
def lastpage(m, c, n, x=-6.0, y=2.35, gap=1.08, k=1., g=.4, rock=0.):
    """The last lines of the book. n: how many words have been read. Instead of the very last word there's a tile."""
    i = 0; end = None
    for r, l in enumerate(PRINT):
        X, Y = x, y - gap * r
        for w in l: b = clip(n - i); d = clip(1 - abs(n - i - 1)) if n < 27 else 0; d > .02 and box(c, X + w.w / 2, Y - .04, w.w + .22, .78, .12, "#FFD98A", .75 * d); w.draw(c, X, Y, 1., .42 + .58 * b, left=True); X += w.w + .24; i += 1; end = (X, Y)
    tile(c, end[0] + 1.0, end[1] - .06, 1.85, 1.02, None, 0., 0., 1., rock, g); return end
def sheetpage(c):
    fade(c, 0, 0, 16, 10, [(0, "#F7EBD2", 1), (1, "#E9D5B2", 1)]); c.set_source(_lin(-7.2, 0, -4.8, 0, "#8A5A3A", .55, "#8A5A3A", 0.)); c.paint(); glow(c, 3, 2.5, 8, "#FFF7E4", .55)
def blurred(m, c, fn, f=14, a=1.):
    """A picture out of focus: painted very small, and enlarged."""
    w, h = m.W // f, m.H // f; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); d = cairo.Context(s); d.set_line_cap(cairo.LINE_CAP_ROUND); d.translate(w / 2, h / 2); d.scale(h / 8, -h / 8); fn(d); s.flush(); q = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w].astype(np.float32); q = gaussian_filter(q, (1.1, 1.1, 0)).astype(np.uint8).copy(); s2 = cairo.ImageSurface.create_for_data(q, cairo.FORMAT_ARGB32, w, h)
    c.save(); c.translate(-7.111, 4); c.scale(14.222 / w, -8 / h); p = cairo.SurfacePattern(s2); p.set_filter(cairo.FILTER_BILINEAR); p.set_extend(cairo.EXTEND_PAD); c.set_source(p); c.rectangle(0, 0, w, h); c.clip(); c.paint_with_alpha(a); c.restore()
def finger(c, x, y, a=1.):
    """Her finger under the line, from below."""
    if a < .01: return
    stroke(c, [(x + 2.3, y - 9), (x + 1.6, y - 5.6), (x + 1.0, y - 2.6), (x + .35, y - 1.1)], 1.05, PLUM, a); stroke(c, [(x + .95, y - 2.1), (x + .6, y - 1.5)], .95, SKIN, a); [stroke(c, [(x + .42 + .30 * i, y - 1.35), (x + .60 + .30 * i, y - .85 + .05 * i), (x + .78 + .27 * i, y - 1.35)], .33, SKIN2, a) for i in (2, 1)]; stroke(c, [(x + .55, y - 1.4), (x + .28, y - .75), (x, y - .1)], .34, SKIN, a); oval(c, x - .01, y - .05, .09, .13, "#F6D3BA", a, .35)


# ---------------------------------------------------------------- moves shared by the scenes
def _go(self, P, t=.6, rate=smooth, **k): self.play(*[P.to(a, b, rate_func=rate) for a, b in k.items()], run_time=max(t, .1))
S.go = _go
RINGX, NOTEX = xt(51.5), xt(39)
ASK, NOTE, LASTN = Word("open: The Moonstone, last chapters", 46, "#3A2632", "SEMIBOLD"), [Word("I think I remember how it ends,", 54, "#3A2632", "SEMIBOLD"), Word("but I should check.", 54, "#3A2632", "SEMIBOLD")], [Word("So the thief was not", 54, "#3A2632", "SEMIBOLD"), Word("the butler.", 54, "#3A2632", "SEMIBOLD")]
CODE = [Word(s, 34, "#F4E8CF", "MEDIUM") for s in ("def open_page(name):", "page = shelf[name]", "return page")]; CHECKED, MADEUP = Word("checked", 40, "#3A2632"), Word("made up", 40, "#3A2632")
def folded(c, x, y, k, a=1., g=0.):
    """The page that was fetched, folded once."""
    if a < .01: return
    g > .01 and glow(c, x, y, 2.6 * k, "#FFD98A", .8 * g * a)
    with at(c, x, y, k, .04): poly(c, [(-1.5, -.85), (1.6, -.95), (1.55, .8), (-1.45, .85)], "#2A1A22", .3 * a); poly(c, [(-1.5, -.75), (0, -.9), (0, .8), (-1.5, .95)], "#F8EDD6", a); poly(c, [(0, -.9), (1.5, -.75), (1.5, .95), (0, .8)], "#E3D0AC", a); [line(c, [(s * .2, .55 - .22 * i - .02 * i), (s * 1.3, .66 - .22 * i)], .055, "#A98F7A", a) for i in range(6) for s in (-1, 1)]
def doors(m, c, v):
    """The strip in the dusk with everything that happened to the left of the answer: the ring, the request, the page, the first note."""
    t = m.time; cx = v.get("cx", 91.); px = lambda x: x - cx; dusk(m, c, cx); hot = {}
    for k, n in (("hask", "ask"), ("hnote", "note"), ("hlast", "last"), ("hq", "father")):
        if v.get(k, 0) > .01: hot.update({j: v[k] for j in MINE[n]})
    sy = v.get("sy", -2.45); X = px(RINGX); r = v.get("rr", 2.55); ry = v.get("ry", .60); abs(X) < 11 and ring(m, c, X, ry, r, v.get("ring", 0), v.get("spark", -1.)); abs(X) < 11 and v.get("ring", 0) > .01 and ball(m, c, X, ry + r + .05, .56, v["ring"])
    strip(m, c, cx, sy, 1., 0., v.get("gold", 0), hot, g=.5); folded(c, px(xt(56.5)), sy + 1.75, 1.55, v.get("page", 0), v.get("hpage", 0))
    if v.get("thread", 0) > .01: x = px(v.get("tx", 97.5)); line(c, [(max(x, -7.6), sy + .72), (px(97.5), sy + .72)], .32, "#FFD36B", .18 * v["thread"]); line(c, [(max(x, -7.6), sy + .72), (px(97.5), sy + .72)], .10, "#FFD36B", v["thread"]); glow(c, x, sy + .72, 1.1, "#FFE9A8", v["thread"])
    u = v.get("ask", 0); u > .01 and paper(c, X + 9 * v.get("askgo", 0), ry - .05 - 2. * v.get("askgo", 0), 9.3, 1.35, [ASK], clip(2 * u), .0, k=.7 + .3 * u)
    u = v.get("code", 0)
    if u > .01: box(c, X, ry + .05, 7.0, 2.9, .2, NIGHT, .95 * u, "#D98E4A", .06); [q.draw(c, X - 3.1 + (.55 if i else 0), ry + .88 - .85 * i, 1.12, u * clip(v.get("lines", 3) - i), left=True) for i, q in enumerate(CODE)]
    N = px(NOTEX); u = v.get("note", 0)
    if abs(N) < 14:
        paper(c, N, 1.15 + v.get("ny", 0), 10.4, 2.75, NOTE, clip(2 * u), -.012, 1.05, k=.8 + .2 * u); w = v.get("prac", 0)
        if w > .01:
            for i in range(4):
                q = (.12 * t + i / 4) % 1; good = i % 2 == 0; px_ = N - 7.5 + 15 * q; y = -.98 + (.28 if good else -.18) * v.get("score", 0); b = v.get("score", 0); a = w * clip(6 * q) * clip(6 * (1 - q)) * (1 if good else 1 - .5 * b); good and b > .01 and glow(c, px_, y, 1.5, "#FFD98A", .8 * b * a); box(c, px_, y, 3.0, .92, .12, "#FBF1DC" if good else "#CDBBA6", a); (CHECKED if good else MADEUP).draw(c, px_ - (.27 if good else 0), y, .92, a); good and line(c, [(px_ + .86, y + .0), (px_ + .96, y - .13), (px_ + 1.16, y + .19)], .07, "#5E7A3E", a * b)
        fg = v.get("fogn", 0); fog(m, c, N + .8, .75 + v.get("ny", 0), 9.5, 2.6, fg, 2); fog(m, c, N - 2, .35 + v.get("ny", 0), 6, 1.8, fg, 3)
    if v.get("d1", 0) > .01: door(c, X + v.get("d1x", 0), ry, "loop", v.get("u1", 0), 1.12, v["d1"], .03 * np.sin(2.4 * t))
    if v.get("d2", 0) > .01: door(c, N, .9, "notes", v.get("u2", 0), 1.25, v["d2"], .03 * np.sin(2.4 * t))
END2 = dict(cx=NOTEX, note=1., fogn=1., hnote=1., page=1.)
# cameras of the tower: at the foot, in the gallery of the eighth floor, over the whole width
FOOTCAM, EIGHTH, FAR = (97.5 - 4.2 / 1.615, 2.35 / 1.615, 1.615), (91.75, 67.7, 1.), (49.6, 11.8, .1415)
def scr(cam, x, y): return (x - cam[0]) * cam[2], (y - cam[1]) * cam[2]
def footbars(m, c, cam, it=.297, no=.403, **k): x, y = scr(cam, 97.6, .98); near = max(cam[2] - 1.615, 0); y -= .52 * near; s = min(cam[2] / 1.615, 1); -9 < x < 9 and y > -5 and bars(c, x, y, s, it, no, **k)
HIGHCAM = (56., 92., .145)
def roofbars(c, cam): cam[2] < .2 and cam[1] > 60 and bars(c, *scr(cam, 100., ROOF + 1.8), .30, .297, .403, gold=1., hem=0.)
CROWD = [(f, h) for f, h in ((6, 1), (6, 2), (6, 6), (7, 10), (8, 2), (8, 3), (8, 11), (9, 2), (10, 2), (11, 2), (11, 4), (11, 7), (11, 9), (11, 12), (12, 6))]; FEW = [(7, 2), (8, 12), (9, 3), (10, 2)]
def bundle(m, c, cam, target, heads, H, a=1., go=1., gold=0., strength=None):
    """The beams of several heads, from the last tile back to one tile. A higher floor makes a higher arch. The width is the real attention."""
    if a < .01 or go < .01: return
    L = STRIP["looks"]["father's it" if target == 25 else "note's not"]; x0, y0 = scr(cam, LASTX, .6); x1 = scr(cam, XT[target], 0)[0]
    for i, (f, h) in enumerate(heads):
        s = L[f - 1][h - 1]; b = strength[i] if strength else 1.; beam(m, c, arch(x0, x1, y0, H * cam[2] * (.55 + .45 * (f + (h - 6) / 14 - 6) / 6)), (.020 + .06 * s) * (1 + .5 * min(cam[2], 1.4)), mix("#FFF6E6", "#FFC93C", gold if (f, h) == (8, 12) else 0), a * b * (.55 + .45 * min(1, s / .3)), go, i % 4 == 0, .16 if cam[2] < .3 else .45)
def eighth(m, c, cam, a=1., go=1., gold=0., land=0., w=.10):
    """The one beam of head 12 on floor 8: left along the gallery, and at last down to its tile."""
    if a < .01: return
    y = gal(8) + .15; x0, x1 = NICHE - .8, XT[62]; R = 2.; q = np.linspace(0, PI / 2, 14); P = [(x0, y), (x0 - 5, y), (x1 + R, y)] + [(x1 + R - R * np.sin(s), y - R + R * np.cos(s)) for s in q] + [(x1, k) for k in np.linspace(y - R, .6, 40)]; P = np.array(P); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, L[-1], 260); P = np.column_stack([np.interp(u, L, P[:, i]) for i in (0, 1)]); share = lerp(go * (14 / L[-1]), 1., land); beam(m, c, np.column_stack([(P[:, 0] - cam[0]) * cam[2], (P[:, 1] - cam[1]) * cam[2]]), w * cam[2], mix("#FFF6E6", "#FFC93C", gold), a, share)
