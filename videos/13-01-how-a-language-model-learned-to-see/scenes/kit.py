"""Pieces shared by the scenes of 13.1. `Painted`, `Word` and the strokes come from 11.6's kit.

    Film       a scene is a list of shots. Each shot is a function of the clock that paints the whole frame: shot(m, c, t). `self.k(t, "a1", "dog")` runs from 0 to 1 when that word is spoken
    painting   one of the nine paintings in its frame: 0 dog and chair, 1 cat and chair, 2 dog in snow, 3 fox in snow, 4 boat, 5 lighthouse, 6 oranges, 7 umbrella, 8 two lines. 9, 10: the snow animals without the snow
    hall       the gallery: green wall, wooden floor, window with rain
    panes      the wall of 64 lamps, lit from data/labels.json
    column, strip tiles, river, thread, attendant
Blue is only the river. Gold is the diagonal and the crossings. White bars are chances and shares.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); LAB = json.loads((DATA / "labels.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, LAMP, CREAM, NIGHT, BRASS, RIVER = "#CFC3BC", "#FFC977", "#F4E8CF", "#1B1420", "#C79A4B", "#3B82F6"
_C = {}
def rgb(c):
    if isinstance(c, np.ndarray): return c
    if c not in _C: _C[c] = np.array(ManimColor(c).to_rgb())
    return _C[c]
clip = lambda x, a=0., b=1.: float(min(max(x, a), b)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(clip((t - a) / (b - a))); mix = lambda a, b, t: rgb(a) * (1 - t) + rgb(b) * t; lerp = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); U = np.random.default_rng(13).random((600, 6)); sin = np.sin


class Film(TimedScene):
    T, sid, END = {}, "", 0.
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def k(self, now, line, word=None, nth=1, d=-.15, s=.5): a = self.t(line, word, nth, d); return ease(a, a + s, now)
    def shots(self): return []          # [(start, how it comes in: "cut", "fade", "left", "up", its picture), ...]
    def paint(self, m, c, _=None):
        t = m.time; i = max(j for j, s in enumerate(self._s) if s[0] <= t or j == 0); t0, how, fn = self._s[i]; L = .55 if how in ("left", "up") else .4; u = clip((t - t0) / L)
        if i == 0 or how == "cut" or u >= 1: fn(m, c, t); return
        old = self._s[i - 1][2]
        if how == "fade": old(m, c, t); c.push_group(); fn(m, c, t); c.pop_group_to_source(); c.paint_with_alpha(ease(0, 1, u)); return
        e = ease(0, 1, u); dx, dy = (14.3, 0) if how == "left" else (0, -8.05)
        for f, k in ((old, -e), (fn, 1 - e)): c.save(); c.translate(dx * k, dy * k); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.clip(); f(m, c, t); c.restore()
    def construct(self): self._s = self.shots(); P = Painted(self.paint); self.add(P); self.wait(self.END); print("animations:", self.renderer.num_plays)


class Painted(ImageMobject):
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 1., "sx": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = 0.
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, **k): return [self.to(a, b) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; al = clip(self["a"]); self.set_x(self["sx"])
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


_W = {}
def wd(s, size=48, color=PENCIL, weight="BOLD"): return _W.setdefault((s, size, color, weight), Word(s, size, color, weight)) if (s, size, color, weight) not in _W else _W[(s, size, color, weight)]
def plate(c, w, x, y, a=1., k=1., back=NIGHT, solid=.90, pop=True):
    """A word on a dark plate. It grows a little as it comes in."""
    if a < .01: return
    k *= .8 + .2 * a if pop else 1; h = w.cap * k * 1.0; box(c, x, y, w.w * k + .55 * k ** .5, h + .42 * k ** .5, .14, back, solid * a); w.draw(c, x, y, k, a)
def note(c, w, side=1, a=1.):
    """tag at the lower left (side -1), source at the lower right (side 1)"""
    if a < .01: return
    x = side * (6.80 - w.w / 2 - .13); rect(c, x, -3.68, w.w + .26, .40, NIGHT, .84 * a); w.draw(c, x, -3.68, 1, a)
small = lambda s: Word(s, 27, SOFT, "SEMIBOLD"); ILL = small("illustration")
def brass(c, w, x, y, k=1., a=1., turn=0., wide=None, lit=0.):
    """An engraved brass label."""
    if a < .01: return
    W = (wide or w.w + .5); H = w.cap + .42
    with at(c, x, y, k, turn): box(c, .04, -.06, W, H, .07, "#000000", .35 * a); box(c, 0, 0, W, H, .07, mix(BRASS, GOLD, .7 * lit), a, "#7C5A24", .03); rect(c, 0, H / 2 - .08, W - .16, .03, "#FFF1C4", .5 * a); [disc(c, s * (W / 2 - .13), 0, .045, "#6E4E1E", a) for s in (-1, 1)]; w.draw(c, 0, 0, min(1, (W - .42) / w.w), a, "#2A1C10")


# ---------------------------------------------------------------- the paintings, each in a square from -5 to 5
def ell(c, x, y, a, b, color, al=1., turn=0.): c.save(); c.translate(x, y); c.rotate(turn); c.scale(a, b); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); ink(c, color, al); c.fill()
def curve(c, pts, color=None, w=None, al=1., close=False):
    """A smooth line through the points; filled if no width is given."""
    p = np.array(pts, float); n = len(p); g = lambda i: p[i % n] if close else p[min(max(i, 0), n - 1)]; c.new_path(); c.move_to(*p[0])
    for i in range(n if close else n - 1): q0, q1, q2, q3 = g(i - 1), g(i), g(i + 1), g(i + 2); c.curve_to(*(q1 + (q2 - q0) / 6), *(q2 - (q3 - q1) / 6), *q2)
    if color is None: return
    ink(c, color, al)
    if w: c.set_line_width(w); c.stroke()
    else: c.fill()
def chair(c):
    RED, DK, HI = "#A8412F", "#7A2A22", "#C8614A"
    for x in (-3.2, 2.6): box(c, x, -4.3, .5, 1.2, .1, "#4A2C1C")
    box(c, -.3, .1, 6.6, 5.6, 1.5, RED); box(c, -.3, .25, 5.4, 4.6, 1.1, mix(RED, HI, .35)); [curve(c, [(-.3 + s, 2.2), (-.3 + s * 1.05, .4), (-.3 + s, -1.4)], DK, .09, .5) for s in (-1.5, 0, 1.5)]; [disc(c, -.3 + s, 1.0, .13, DK) for s in (-1.5, 0, 1.5)]
    box(c, -.3, -2.9, 7.4, 2.3, .5, DK); box(c, -.3, -1.95, 5.9, 1.2, .45, HI)
    for x in (-3.65, 3.05): box(c, x, -1.75, 1.45, 3.9, .7, RED); ell(c, x, -.25, .62, .55, HI)
FUR, FURD, FURL = "#8A5630", "#5E3719", "#B98252"
def sleeper(c, late=False):
    if not late:
        ell(c, .35, -.95, 2.65, 1.45, FUR); ell(c, 1.35, -.70, 1.65, 1.35, FURD, .45); ell(c, -.1, -.35, 1.8, .75, FURL, .55); curve(c, [(2.7, -1.0), (2.5, -2.0), (1.2, -2.25), (.1, -2.05)], FURD, .55); ell(c, -.9, -2.0, .95, .33, FURL); ell(c, -1.1, -1.75, .9, .32, FUR)
        ell(c, -2.15, -.75, 1.25, 1.05, FUR, 1, .15); ell(c, -3.0, -1.10, .85, .55, FURL, 1, .12); curve(c, [(-1.9, .2), (-1.05, .1), (-.75, -.9), (-1.15, -1.75), (-1.65, -1.35), (-1.75, -.5)], FURD, close=True)
    else: ell(c, -3.68, -.93, .27, .21, "#20120C"); ell(c, -3.74, -.86, .08, .05, "#C9B0A0"); curve(c, [(-2.85, -.55), (-2.6, -.72), (-2.3, -.62)], "#20120C", .13); curve(c, [(-3.6, -1.18), (-3.2, -1.38), (-2.7, -1.35)], "#4A2A16", .08); curve(c, [(-1.9, .2), (-1.05, .1), (-.75, -.9), (-1.15, -1.75), (-1.65, -1.35), (-1.75, -.5), (-1.9, .2)], "#43260F", .07, .8)
def p_dog(c, late=False):
    if late: sleeper(c, True); return
    fade(c, 0, 0, 10.4, 10.4, [(0, "#B9A36B", 1), (1, "#8D7646", 1)]); rect(c, 0, -4.6, 10.4, 1.4, "#6A4A32")
    fade(c, 2.6, 3.0, 4.4, 3.3, [(0, "#8F8AA0", 1), (.6, "#B5A8AE", 1), (1, "#C7B29F", 1)]); r = np.random.default_rng(2)
    for _ in range(70): x, y = r.uniform(.5, 4.7), r.uniform(1.6, 4.6); line(c, [(x, y), (x - .10, y - .42)], .05, "#E9E2E4", r.uniform(.3, .8))
    for x in (.45, 2.6, 4.75): rect(c, x, 3.0, .24, 3.5, "#F0E2C4")
    rect(c, 2.6, 4.7, 4.6, .26, "#F0E2C4"); rect(c, 2.6, 1.32, 5.0, .36, "#F7EBCF"); rect(c, 2.6, 1.08, 5.0, .12, "#7E6A45")
    chair(c)
    ell(c, 3.95, 2.1, .48, .58, "#F2C230"); rect(c, 3.95, 2.72, .5, .5, "#F2C230"); ell(c, 3.95, 2.98, .33, .10, "#8A6410"); curve(c, [(4.3, 2.75), (4.78, 2.6), (4.35, 1.95)], "#F2C230", .14); ell(c, 3.78, 2.2, .12, .3, "#FFF0A8", .9)
    sleeper(c)
def p_cat(c, late=False):
    G, D, L = "#4B4550", "#2C2833", "#8E8590"
    if late:
        for s in (-1, 1): ell(c, -.3 + .52 * s, 1.62, .27, .24, "#D9D36A"); ell(c, -.3 + .52 * s, 1.62, .07, .21, "#16121A"); [line(c, [(-.3 + .5 * s, 1.08 + .1 * j), (-.3 + 1.9 * s, .95 + .28 * j)], .045, "#EDE4E0", .9) for j in range(3)]
        poly(c, [(-.47, 1.27), (-.13, 1.27), (-.3, 1.08)], "#D98C8C"); return
    fade(c, 0, 0, 10.4, 10.4, [(0, "#7E9A86", 1), (1, "#557261", 1)]); rect(c, 0, -4.6, 10.4, 1.4, "#5A3E2E"); poly(c, [(2.9, 4.9), (4.9, 4.9), (5.4, 2.9), (2.4, 2.9)], "#F1D49A"); rect(c, 3.9, .4, .16, 5.2, "#6B5230"); glow(c, 3.9, 2.8, 4.0, LAMP, .55); chair(c)
    curve(c, [(1.1, -1.7), (2.6, -1.5), (2.9, -.4), (2.3, .3)], D, .5); curve(c, [(-1.5, -1.9), (-1.35, .2), (-.95, 1.0), (.35, 1.0), (.75, .2), (1.15, -1.9)], G, close=True); ell(c, -.3, -.7, .62, 1.0, L, .5); [ell(c, -.3 + .45 * s, -1.85, .42, .28, L) for s in (-1, 1)]
    ell(c, -.3, 1.5, 1.22, 1.02, G); [poly(c, [(-.3 + s * 1.17, 1.6), (-.3 + s * 1.12, 3.05), (-.3 + s * .25, 2.35)], G) for s in (-1, 1)]; [poly(c, [(-.3 + s * .98, 1.95), (-.3 + s * .98, 2.7), (-.3 + s * .5, 2.3)], "#C08A8C") for s in (-1, 1)]; ell(c, -.3, 1.15, .52, .38, L, .8)
def snow(c, seed=0):
    fade(c, 0, 0, 10.4, 10.4, [(0, "#8E86A6", 1), (.45, "#D8C2C6", 1), (.6, "#F3E3DA", 1), (1, "#F6F0EE", 1)]); r = np.random.default_rng(5 + seed); curve(c, [(-5.5, -.2), (-3, .9), (0, .1), (3, 1.0), (5.5, .2), (5.5, -5.5), (-5.5, -5.5)], "#E9DFE6", close=True)
    for x, h in ((-4.2, 3.0), (-3.0, 2.2), (4.2, 3.2), (3.1, 2.0)) if not seed else ((-3.9, 2.4), (4.4, 2.6), (2.9, 3.3)): rect(c, x, .5, .22, .9, "#4A3830"); [poly(c, [(x - .95 + .2 * j, .8 + .6 * j * h / 3), (x + .95 - .2 * j, .8 + .6 * j * h / 3), (x, 2.0 + .6 * j * h / 3)], mix("#3F5A4C", "#E9E4E8", .15 * j)) for j in range(3)]
    curve(c, [(-5.5, -2.2), (-2, -1.7), (2, -2.3), (5.5, -1.6), (5.5, -5.5), (-5.5, -5.5)], "#FBF7F4", close=True)
def flakes(c, seed): r = np.random.default_rng(seed); [disc(c, r.uniform(-5, 5), r.uniform(-4.8, 4.9), r.uniform(.07, .15), "#FFFFFF", .95) for _ in range(46)]
def beast(c, kind, late=False):
    """A dog or a fox standing, seen from the side, looking left."""
    fox = kind == "fox"; B, D, L = ("#D9702A", "#9C4616", "#F6E6D4") if fox else (FUR, FURD, FURL)
    if late:
        ell(c, -2.62, 1.12, .15, .17, "#1C120C"); ell(c, -2.66, 1.18, .05, .05, "#FFFFFF"); ell(c, -4.06 if fox else -3.98, .50, .24, .19, "#1C120C")
        if not fox: curve(c, [(-3.7, .1), (-3.2, -.02), (-2.7, .12)], "#3A2212", .09); curve(c, [(-1.95, 1.55), (-1.35, 1.2), (-1.3, .1), (-1.75, -.25), (-2.1, .35), (-1.95, 1.55)], "#43260F", .08, .9)
        return
    ell(c, .3, -2.95, 3.4, .32, "#B9AEC2", .7)
    for x, k in ((-1.15, 1), (1.75, 1), (-1.75, 0), (1.2, 0)): rect(c, x + (.0 if k else .1), -1.9, .55, 2.2, (D if fox else D) if k else B); ell(c, x + (-.12 if k else -.02), -2.92, .42, .2, "#2B1A12" if fox else D if k else L)
    if fox: curve(c, [(2.0, .1), (3.4, .7), (4.6, .1), (4.75, -1.3), (3.9, -1.9), (3.0, -1.2), (2.3, -.7)], B, close=True); curve(c, [(4.35, -.6), (4.85, -1.0), (4.5, -1.95), (3.75, -2.05), (3.75, -1.35)], L, close=True)
    else: curve(c, [(2.2, .2), (3.1, .9), (3.6, 1.9), (3.4, 2.5)], D, .5)
    ell(c, .4, -.35, 2.35, 1.05, B); ell(c, .6, .1, 1.7, .5, mix(B, "#FFFFFF", .16)); ell(c, .4, -1.0, 1.7, .42, L if fox else D, .8); curve(c, [(-1.4, -.7), (-2.4, .5), (-1.9, 1.4), (-.8, .4)], B, close=True)
    if fox:
        ell(c, -2.4, .95, 1.0, .85, B); poly(c, [(-2.9, 1.5), (-4.2, .55), (-2.7, .2), (-2.0, .3)], B); poly(c, [(-4.1, .5), (-2.6, .0), (-1.7, .3), (-2.5, .62)], L); [poly(c, [(x - .42, 1.45), (x - .12, 2.75), (x + .42, 1.5)], q) for x, q in ((-2.65, D), (-1.95, B))]; poly(c, [(-2.12, 1.65), (-2.06, 2.3), (-1.78, 1.65)], "#2B1A12"); ell(c, -1.5, -.4, .6, .7, L)
    else: ell(c, -2.4, .95, 1.08, .95, B); ell(c, -3.3, .45, .85, .52, L); curve(c, [(-1.95, 1.55), (-1.35, 1.2), (-1.3, .1), (-1.75, -.25), (-2.1, .35)], D, close=True); curve(c, [(-1.55, -.35), (-1.2, -.75), (-.75, -.9)], "#C24B3A", .24)
def p_dogsnow(c, late=False): (beast(c, "dog", True), flakes(c, 3)) if late else (snow(c), beast(c, "dog"))
def p_foxsnow(c, late=False): (beast(c, "fox", True), flakes(c, 4)) if late else (snow(c, 1), beast(c, "fox"))
def linen(c): fade(c, 0, 0, 10.4, 10.4, [(0, "#EFE2C6", 1), (1, "#E2D0AC", 1)])
def p_dogonly(c, late=False): beast(c, "dog", True) if late else (linen(c), beast(c, "dog"))
def p_foxonly(c, late=False): beast(c, "fox", True) if late else (linen(c), beast(c, "fox"))
def p_boat(c, late=False):
    if late: line(c, [(.1, -1.6), (.1, 4.2)], .14, "#4A2E1E"); poly(c, [(.1, 4.2), (.1, 3.6), (-.8, 3.9)], "#C24B3A"); return
    fade(c, 0, 1.8, 10.4, 7, [(0, "#E9B77C", 1), (1, "#F6DFB0", 1)]); disc(c, -3.1, 2.9, .75, "#FFF2C8")
    for i in range(6): x = -4.7 + 1.85 * i; h = 1.5 + .7 * ((i * 3) % 4) / 2; rect(c, x, .1 + h / 2, 1.8, h, ("#C98B6B", "#E5D3B0", "#A86A5E", "#D9B07A", "#8E7466", "#E0C6A0")[i]); poly(c, [(x - 1.0, .1 + h), (x + 1.0, .1 + h), (x, .9 + h)], "#8C4638"); [rect(c, x + s, .6 + h / 3, .3, .45, "#5A4038") for s in (-.4, .4)]
    fade(c, 0, -2.6, 10.4, 5.4, [(0, "#8FAE9A", 1), (1, "#2F5A52", 1)]); r = np.random.default_rng(1); [line(c, [(x, y), (x + r.uniform(.5, 1.4), y)], .09, "#DCE8CF", .5) for x, y in zip(r.uniform(-5, 4.5, 40), r.uniform(-4.8, -.2, 40))]
    poly(c, [(.3, 3.9), (.3, -1.1), (3.3, -1.1)], "#F4E4C2"); poly(c, [(-.1, 3.4), (-.1, -1.1), (-2.2, -1.1)], "#E08A3C"); poly(c, [(-3.3, -1.5), (3.7, -1.5), (2.7, -3.1), (-2.4, -3.1)], "#6E3A2C"); poly(c, [(-3.3, -1.5), (3.7, -1.5), (3.55, -1.95), (-3.05, -1.95)], "#F0DDB6")
def p_light(c, late=False):
    if late: glow(c, .3, 2.75, 1.6, "#FFF2B8", 1); disc(c, .3, 2.75, .3, "#FFFBE6"); return
    fade(c, 0, 0, 10.4, 10.4, [(0, "#1E1736", 1), (.6, "#4A3560", 1), (1, "#6E4A66", 1)]); r = np.random.default_rng(6); [disc(c, r.uniform(-5, 5), r.uniform(0, 5), r.uniform(.04, .1), "#FFF3DC", .9) for _ in range(50)]
    poly(c, [(.3, 2.9), (-5.4, 4.6), (-5.4, 1.6)], "#FFE9A0", .75); poly(c, [(.3, 2.9), (5.4, 3.9), (5.4, 1.9)], "#FFE9A0", .55); fade(c, 0, -3.9, 10.4, 2.8, [(0, "#4E6A66", 1), (1, "#1E3634", 1)])
    curve(c, [(-2.8, -5.2), (-2.0, -2.9), (.2, -2.2), (2.4, -2.7), (3.6, -5.2)], "#2E2430", close=True); poly(c, [(-.95, -2.4), (1.55, -2.4), (1.0, 2.1), (-.4, 2.1)], "#F2E6D2"); [poly(c, [(-.95 + .11 * a, -2.4 + .9 * a), (1.55 - .11 * a, -2.4 + .9 * a), (1.55 - .11 * (a + 1), -2.4 + .9 * (a + 1)), (-.95 + .11 * (a + 1), -2.4 + .9 * (a + 1))], "#B5402F") for a in (0, 2, 4)]
    rect(c, .3, 2.2, 1.9, .25, "#2E2430"); rect(c, .3, 2.75, 1.15, .95, "#F7D774"); poly(c, [(-.5, 3.2), (1.1, 3.2), (.3, 4.1)], "#8E3024")
def p_orange(c, late=False):
    if late: [ell(c, x - .25, y + .35, .22, .14, "#FFE6B0", .9, .5) for x, y in ((-1.7, .3), (.2, .55), (1.9, .25), (-.7, 1.7), (1.15, 1.75))]; return
    fade(c, 0, 1.6, 10.4, 7.2, [(0, "#4F6B5A", 1), (1, "#7C9276", 1)]); fade(c, 0, -3.4, 10.4, 3.6, [(0, "#E8D3B0", 1), (1, "#B99468", 1)]); ell(c, .2, -3.3, 3.6, .5, "#7A5C3E", .6);
    for x, y in ((-1.7, .3), (1.9, .25), (.2, .55), (-.7, 1.7), (1.15, 1.75)): disc(c, x, y, 1.18, "#E8842A"); ell(c, x + .25, y - .35, .85, .7, "#C4601A", .5)
    disc(c, .3, 2.75, .12, "#4A6B3A"); ell(c, .85, 2.95, .65, .25, "#5E8A4A", 1, .3); c.new_path(); c.arc_negative(.1, .1, 3.3, 0, PI); c.close_path(); ink(c, "#7E5B8C"); c.fill(); ell(c, .1, .1, 3.3, .22, "#A884B4"); box(c, .1, -3.2, 2.0, .4, .1, "#5E4268"); curve(c, [(-2.6, -1.0), (-1.2, -1.7), (.1, -1.0), (1.4, -1.7), (2.7, -1.0)], "#E9D27A", .16)
def p_umb(c, late=False):
    if late:
        r = np.random.default_rng(8); [line(c, [(x, y), (x - .14, y - .55)], .055, "#F3EDE6", .8) for x, y in zip(r.uniform(-5, 5.2, 80), r.uniform(-4.4, 5, 80)) if not (abs(x) < 2.6 and y < 1.6)]; return
    fade(c, 0, 0, 10.4, 10.4, [(0, "#6C6880", 1), (.55, "#A8969A", 1), (.56, "#6A5C66", 1), (1, "#453A48", 1)])
    for x, h in ((-4.2, 3.6), (-2.6, 2.8), (3.0, 3.1), (4.5, 3.9)): rect(c, x, -.6 + h / 2, 1.5, h, "#584E60"); [rect(c, x + s, .4 + 1.0 * j, .32, .5, "#FFD98A", .95) for s in (-.35, .35) for j in range(2)]
    r = np.random.default_rng(9); [line(c, [(x, y), (x + r.uniform(.3, 1.0), y)], .08, "#F4C98A", .45) for x, y in zip(r.uniform(-5, 4, 40), r.uniform(-4.9, -1.1, 40))]
    curve(c, [(-1.5, -4.0), (-1.2, -1.2), (-.5, .2), (.5, .2), (1.2, -1.2), (1.5, -4.0)], "#3A5A4C", close=True); [rect(c, x, -4.3, .5, .9, "#2A1E26") for x in (-.5, .5)]; disc(c, 0, .6, .62, "#5A3A28"); line(c, [(.75, -.9), (.75, 2.2)], .13, "#2A1E26")
    c.new_path(); c.arc(.3, 1.3, 3.5, 0, PI); c.close_path(); ink(c, "#E2A02C"); c.fill(); [(c.new_path(), c.arc(.3 + x, 1.3, .72, 0, PI), ink(c, "#A8969A"), c.fill()) for x in (-2.75, -1.38, 0, 1.38, 2.75)]; [curve(c, [(.3, 4.8), (.3 + x * .72, 3.4), (.3 + x, 2.0)], "#A86C14", .09) for x in (-2.07, -.69, .69, 2.07)]; line(c, [(.3, 4.7), (.3, 5.0)], .14, "#2A1E26")
OCH, GRN = "#C98A22", "#2F6B57"; LA = [(-4.0, 2.3), (.3, -2.4), (4.0, 1.5)]; LB = [(-4.0, -1.5), (-.2, 1.9), (4.0, -2.4)]
def crossing(a, b, p, q): a, b, p, q = map(np.array, (a, b, p, q)); s = np.linalg.solve(np.array([b - a, p - q], float).T, p - a); return a + s[0] * (b - a) if 0 <= s[0] <= 1 and 0 <= s[1] <= 1 else None
XS = [tuple(x) for i in (0, 1) for j in (0, 1) if (x := crossing(LA[i], LA[i + 1], LB[j], LB[j + 1])) is not None]
def p_blank(c, late=False): late or linen(c)
def p_lines(c, late=False):
    if not late: linen(c); line(c, LA, .42, OCH); line(c, LB, .42, GRN)
def part(p, u):
    """The first share u of a bent line."""
    p = [np.array(q, float) for q in p]; L = [np.linalg.norm(b - a) for a, b in zip(p, p[1:])]; left = u * sum(L); out = [p[0]]
    for a, b, l in zip(p, p[1:], L):
        if left <= 0: break
        out.append(a + (b - a) * min(1, left / l)); left -= l
    return out
PAINT = [p_dog, p_cat, p_dogsnow, p_foxsnow, p_boat, p_light, p_orange, p_umb, p_lines, p_dogonly, p_foxonly, p_blank]; NAMES = ["a dog on a red chair", "a cat on a red chair", "a dog in the snow", "a fox in the snow", "a boat in a harbour", "a lighthouse at night", "oranges in a bowl", "an umbrella in the rain"]
SHORT = ["dog, chair", "cat, chair", "dog, snow", "fox, snow", "boat", "lighthouse", "oranges", "umbrella"]; NAME = [Word(s, 50, "#2A1C10") for s in SHORT]; N_ = 840; _K = {}
def canvas(i):
    """The painting as an image of 840 x 840 dots: flat shapes first, then thousands of brush strokes that take their colour from them, and the fine details last."""
    if i in _K: return _K[i]
    def fresh(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, N_, N_); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(N_ / 2, N_ / 2); c.scale(N_ / 10, -N_ / 10); return s, c
    s, c = fresh(); PAINT[i](c); s.flush(); a = np.ndarray((N_, N_, 4), np.uint8, s.get_data())[..., 2::-1].astype(float) / 255; g = gaussian_filter(a.mean(2), 5); gy, gx = np.gradient(g); edge = np.hypot(gx, gy); edge /= np.quantile(edge, .97) + 1e-6; r = np.random.default_rng(40 + i); field = gaussian_filter(r.normal(size=(N_, N_)), 60); field /= field.std()
    for n, L, w, far in ((3800, .62, .20, 9.), (9000, .27, .085, 9.)):
        for x, y in r.integers(4, N_ - 4, (n, 2)):
            e = edge[y, x]
            if n == 3800 and e > .25: continue
            an = np.arctan2(gx[y, x], gy[y, x]) if e > .12 else field[y, x] * .9; k = np.clip(a[y, x] + r.normal(0, .035) + r.normal(0, .015, 3), 0, 1); l = L * (1 - .55 * min(e, 1)) * r.uniform(.6, 1.2) / 2; X, Y = (x - N_ / 2) * 10 / N_, -(y - N_ / 2) * 10 / N_; c.set_source_rgba(*k, .85); c.set_line_width(w * r.uniform(.7, 1.2) * (1 - .4 * min(e, 1))); dx, dy = l * np.cos(an), l * np.sin(an); c.move_to(X - dx, Y - dy); c.line_to(X + dx, Y + dy); c.stroke()
    PAINT[i](c, True); s.flush(); _K[i] = s; return s
def pixels(i=0, n=224):
    """The painting shrunk to n x n dots, colours from 0 to 1."""
    if ("px", i, n) not in _K: a = np.ndarray((N_, N_, 4), np.uint8, canvas(i).get_data())[..., 2::-1].astype(float) / 255; e = np.linspace(0, N_, n + 1).astype(int); _K["px", i, n] = np.add.reduceat(np.add.reduceat(a, e[:-1], 0), e[:-1], 1) / (np.diff(e)[:, None, None] * np.diff(e)[None, :, None])
    return _K["px", i, n]
def small_canvas(i):
    if ("s", i) not in _K:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 210, 210); c = cairo.Context(s); c.scale(.25, .25); c.set_source_surface(canvas(i), 0, 0); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); s.flush(); _K["s", i] = s
    return _K["s", i]
def image(c, i, x, y, s, a=1., sub=None, big_=None):
    """The bare canvas i, s wide, round (x, y). sub = (row, column) of 14 x 14 paints one tile, and then s is the width of that tile."""
    if a < .004: return
    q = canvas(i) if (big_ if big_ is not None else s * (14 if sub else 1) > 2.2) else small_canvas(i); n = q.get_width(); c.save(); c.translate(x - s / 2, y + s / 2); c.rectangle(0, 0, s, -s); c.clip(); k = s / n * (14 if sub else 1); c.scale(k, -k)
    if sub: c.translate(-sub[1] * n / 14, -sub[0] * n / 14)
    c.set_source_surface(q, 0, 0); c.paint_with_alpha(clip(a)); c.restore()
def breath(c, x, y, s, t):
    """The sleeping dog's side goes up and down."""
    k = 1 + .016 * (.5 + .5 * sin(1.9 * t)); q = canvas(0); c.save(); c.translate(x, y); c.scale(s / 10, s / 10); c.rectangle(-5, -5, 10, 10); c.clip(); m = cairo.RadialGradient(.9, -.6, .4, .9, -.6, 2.0); m.add_color_stop_rgba(0, 0, 0, 0, 1); m.add_color_stop_rgba(.55, 0, 0, 0, 1); m.add_color_stop_rgba(1, 0, 0, 0, 0); p = cairo.SurfacePattern(q); p.set_matrix(cairo.Matrix(N_ / 10, 0, 0, -N_ / 10 / k, N_ / 2, N_ / 2 + 2 * N_ / 10 * (1 - 1 / k) * -1 + 0)); p.set_extend(cairo.EXTEND_PAD); c.set_source(p); c.mask(m); c.restore()
def framed(c, i, x, y, s, a=1., lit=1., t=None, turn=0., lamp=True, dark=0.):
    """A painting in its gilt frame. s is the width of the canvas."""
    if a < .01: return
    if a < 1: c.push_group()
    e = .055 * s + .05
    with at(c, x, y, 1, turn):
        rect(c, .10, -.14, s + 2 * e, s + 2 * e, "#000000", .35); rect(c, 0, 0, s + 2 * e, s + 2 * e, "#8A6426"); rect(c, 0, 0, s + 1.6 * e, s + 1.6 * e, "#C99F4E"); rect(c, 0, 0, s + 1.0 * e, s + 1.0 * e, "#A47A34"); rect(c, 0, 0, s + .45 * e, s + .45 * e, "#E8C77C"); rect(c, 0, 0, s + .12, s + .12, "#3A2812"); image(c, i, 0, 0, s)
        if t is not None and i == 0: breath(c, 0, 0, s, t)
        if dark > 0: rect(c, 0, 0, s, s, "#120C14", dark)
        if lamp: h = s / 2 + e; line(c, [(0, h + .02), (0, h + .26)], .05, "#7C5A24"); box(c, 0, h + .30, .42 * s, .15, .07, BRASS, 1, "#6E4E1E", .02); lit > 0 and glow(c, 0, h + .1, .75 * s, "#FFE2A8", .42 * lit)
    if a < 1: c.pop_group_to_source(); c.paint_with_alpha(clip(a))


# ---------------------------------------------------------------- the gallery
def _hall(c):
    fade(c, 0, 1.5, 24, 12, [(0, "#1F4038", 1), (.5, "#2F5D4F", 1), (1, "#274E43", 1)]); r = np.random.default_rng(3)
    for _ in range(2600): x, y, l = r.uniform(-12, 12), r.uniform(-2.4, 6.6), r.uniform(.2, .8); line(c, [(x, y), (x + r.uniform(-.06, .06), y - l)], r.uniform(.03, .09), "#5E8F79" if r.random() < .5 else "#17332C", r.uniform(.04, .14))
    rect(c, 0, -2.42, 24, .20, "#7C5533"); rect(c, 0, -2.33, 24, .05, "#C99866"); fade(c, 0, -2.86, 24, .72, [(0, "#5E3E28", 1), (1, "#4A2F20", 1)]); [line(c, [(x, -2.55), (x, -3.2)], .03, "#2E1C14", .7) for x in np.arange(-12, 12, .8)]
    rect(c, 0, -4.6, 24, 2.8, "#7E5434")
    for j in range(7):
        y0, h = -3.2 - .30 * j - .035 * j * j, .30 + .07 * j; w = 1.1 + .22 * j
        for i in range(-12, 13): x = i * w + (.5 * w if j % 2 else 0); s = 1 if (i + j) % 2 else -1; poly(c, [(x - w / 2, y0), (x + w / 2, y0), (x + w / 2 + s * .25, y0 - h), (x - w / 2 + s * .25, y0 - h)], mix("#8E6240", "#643E26", r.random())); line(c, [(x + w / 2, y0), (x + w / 2 + s * .25, y0 - h)], .02, "#3A2216", .8)
        line(c, [(-12, y0), (12, y0)], .02, "#3A2216", .8)
    g = cairo.RadialGradient(0, .8, 2, 0, .4, 11); g.add_color_stop_rgba(0, 1, .85, .55, .16); g.add_color_stop_rgba(.5, .4, .3, .2, .05); g.add_color_stop_rgba(1, .03, .02, .06, .72); c.set_source(g); c.paint()
def rainy(c, x, y, w, h, t, drops=1.):
    """The tall window with rain."""
    glow(c, x, y, h * .95, "#E9D6D2", .22); rect(c, x, y, w + .5, h + .5, "#5A3C28"); rect(c, x, y, w + .3, h + .3, "#A9805A"); fade(c, x, y, w, h, [(0, "#4B4560", 1), (.55, "#8C7D8C", 1), (1, "#C9A58E", 1)]); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    for i in range(6): glow(c, x - w / 2 + w * U[i, 0], y - h / 2 + .9 * U[i, 1] + .25, .42, "#FFD694", .5)
    for i in range(70): q = U[i]; v = 2.2 + 2.6 * q[2]; Y = y + h / 2 - ((q[1] * (h + 1) + v * t) % (h + 1)); X = x - w / 2 + w * q[0]; line(c, [(X, Y), (X - .03, Y + .28)], .02, "#F4ECEC", .42 * drops)
    for i in range(16): q = U[100 + i]; Y = y + h / 2 - ((q[1] * h * 1.3 + (.16 + .3 * q[2]) * t * (1 + .6 * sin(t + 6 * q[3]))) % (h * 1.2)); X = x - w / 2 + w * q[0] + .05 * sin(3 * Y); line(c, [(X, Y + .5), (X, Y)], .035, "#FFFFFF", .28); disc(c, X, Y, .05, "#FFFFFF", .6)
    c.restore(); rect(c, x, y, .11, h, "#C49A70"); [rect(c, x, y + s * h, w, .11, "#C49A70") for s in (-.17, .17)]; rect(c, x, y - h / 2 - .22, w + .9, .18, "#C49A70")
def hall(m, c, t, cx=0., cy=0., z=1., win=True, dim=0., wx=6.35, lx=0., warm=1.):
    """Paints the wall and leaves the camera set; use inside c.save() ... c.restore() via `cam`."""
    c.translate(-cx * 0, 0); lay(m, c, still(m, "hall", _hall, 1.75)); rainy(c, wx if win and wx < 9 else 7.25, .95, 2.1, 5.4, t)      # there's always at least the edge of a window
    if True:
        for i in range(5): X = 3.2 - 1.4 * i + .15 * sin(.3 * t + i); poly(c, [(X, -3.3), (X + .7, -3.3), (X + .1, -5), (X - .9, -5)], "#FFE6CF", .06)
    dim > .01 and rect(c, 0, 0, 26, 15, "#140D14", .55 * dim); warm > .01 and (glow(c, lx, 3.3, 9.5, "#FFC978", .50 * warm), glow(c, lx, 4.0, 4.5, "#FFE2A8", .34 * warm))
class cam:
    """with cam(c, x, y, z): everything inside is seen by a camera at (x, y), z times enlarged."""
    def __init__(self, c, x=0., y=0., z=1.): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def attendant(c, x, y, k=1., t=0., look=0., arm=0., hold=None, other=0.):
    """The attendant from behind: grey bun, mustard cardigan. y is the floor. arm 0..1 lifts her right arm; hold paints something in that hand."""
    with at(c, x, y + .01 * sin(1.4 * t), k):
        ell(c, 0, 0, 1.0, .12, "#000000", .35); [box(c, s * .27, .28, .2, .6, .05, "#5A4038") for s in (-1, 1)]; [box(c, s * .3, .07, .36, .16, .06, "#2A1A16") for s in (-1, 1)]; poly(c, [(-.62, 2.1), (.62, 2.1), (.86, .5), (-.86, .5)], "#5B3B55"); [line(c, [(s * .3, 2.0), (s * .42, .55)], .03, "#432A3F") for s in (-1, 0, 1)]
        def limb(s, u): a = lerp(-1.35, 1.05, u); e = (s * (.68 + .25 * np.cos(a)), 3.25 + .75 * sin(a)); h = (e[0] + s * .18 * (1 - u) * .3 + s * .30 * u, e[1] + lerp(-.72, .72, u)); line(c, [(s * .62, 3.3), e, h], .36, "#B98420"); disc(c, *h, .16, "#E0B190"); return h
        limb(-1, other); curve(c, [(-.72, 3.45), (-.78, 2.4), (-.70, 1.75), (.70, 1.75), (.78, 2.4), (.72, 3.45), (.3, 3.72), (-.3, 3.72)], "#D9A02E", close=True); line(c, [(0, 3.5), (0, 1.8)], .025, "#A8761A", .7); rect(c, 0, 1.84, 1.38, .13, "#B98420"); h = limb(1, arm)
        box(c, 0, 3.8, .3, .4, .1, "#D8A684"); lx = .12 * look; ell(c, lx, 4.32, .50, .56, "#A9A3A6"); ell(c, lx * .4 - .02, 4.82, .27, .23, "#C4BEC0"); [curve(c, [(lx - .4 + .2 * j, 4.1), (lx - .22 + .11 * j, 4.5), (lx * .5, 4.75)], "#8A8488", .03) for j in range(5)]; abs(look) > .15 and (ell(c, .5 * np.sign(look) + lx * .5, 4.24, .10, .15, "#E0B190"))
        if hold: c.save(); c.translate(*h); hold(c); c.restore()


def _weave(c):
    fade(c, 0, 0, 16.2, 9.2, [(0, "#7A5446", 1), (1, "#5E4036", 1)]); r = np.random.default_rng(12)
    for _ in range(5200): x, y, l = r.uniform(-8, 8), r.uniform(-4.5, 4.5), r.uniform(.15, .5); line(c, [(x - l, y), (x + l, y + r.uniform(-.05, .05))], r.uniform(.03, .08), "#9A6E5A" if r.random() < .5 else "#4A3029", r.uniform(.08, .28))
def sheet(m, c, x, y, w, h):
    """A large canvas in a gilt frame under a picture lamp, for charts."""
    e = .30
    for k, col in ((1, "#8A6426"), (.8, "#C99F4E"), (.5, "#A47A34"), (.22, "#E8C77C")): k == 1 and rect(c, x + .12, y - .16, w + 2 * e, h + 2 * e, "#000000", .35); rect(c, x, y, w + 2 * e * k, h + 2 * e * k, col)
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); lay(m, c, still(m, "weave", _weave, 1.15)); glow(c, x, y + h / 2, .75 * w, "#FFD9A0", .38); c.restore()
    t = y + h / 2 + e; line(c, [(x, t), (x, t + .2)], .05, "#7C5A24"); box(c, x, t + .22, 3.4, .16, .07, BRASS, 1, "#6E4E1E", .02); glow(c, x, t + .05, 3.6, "#FFE2A8", .40)


# ---------------------------------------------------------------- numbers, strip, rivers
def heat(v): return mix(mix("#4B2E4A", "#B5677A", clip(2 * v)), "#F6DDB0", clip(2 * v - 1))
_r = np.random.default_rng(21); DOGV = _r.random(24); WORDV = {w: _r.random(24) for w in ("The", "dog", "is", "asleep", "What", "on", "the", "windowsill", "a", "red", "chair")}
FT = (8, 7)          # a tile of fur: row 9, column 8 of the painting
def tile16(rc=FT, i=0): r, k = rc; return pixels(i)[r * 16: r * 16 + 16, k * 16: k * 16 + 16]
def tilev(rc=FT, i=0, n=24): v = tile16(rc, i).reshape(-1); v = v[np.linspace(0, 767, n).astype(int)]; return v
def column(c, x, y, w, h, vals, a=1., show=1., color=heat, lit=0., gap=.12):
    """A list of numbers as a stack of cells, round (x, y). show: how much of it has come, from below."""
    if a < .01: return
    n = len(vals); s = h / n; box(c, x, y, w + .14, h + .14, .08, "#1A1018", .85 * a); lit > 0 and glow(c, x, y, h * .75, LAMP, .5 * lit * a)
    for j, v in enumerate(vals[: max(0, int(np.ceil(show * n)))]): box(c, x, y - h / 2 + (j + .5) * s, w, s * (1 - gap), .03, color(v), a)
def warmdot(v): return mix("#2E1A10", "#E9B27A", clip(v * 1.15))
def tilebox(c, i, rc, x, y, s, a=1., num=None, sign=0.):
    """One tile of a painting as a small slab with a wooden edge."""
    if a < .01: return
    rect(c, x + .03 * s, y - .06 * s, s * 1.02, s * 1.04, "#6B4726", a); rect(c, x, y, s * 1.02, s * 1.02, "#D9B481", a); image(c, i, x, y, s * .94, a, rc)
    if num: disc(c, x + .42 * s, y - .42 * s, .20 * s, NIGHT, .9 * a); num.draw(c, x + .42 * s, y - .42 * s, .30 * s / num.cap * .7, a)
def wtile(c, w, x, y, wide, h=.95, a=1., lit=0.):
    """A word tile of the strip."""
    if a < .01: return
    box(c, x + .04, y - .06, wide, h, .14, "#000000", .35 * a); box(c, x, y, wide, h, .14, mix("#2A2230", "#5A4320", lit), a, "#F5F5F5", .045); w.draw(c, x, y, min(1, (wide - .3) / w.w), a, INK)
def river(c, x, y0, y1, w, t, a=1., seed=0, lit=0.):
    """The residual stream over one place on the strip."""
    if a < .01 or y1 <= y0 + .02: return
    ys = np.linspace(y0, y1, max(4, int((y1 - y0) * 5))); wob = lambda p: .05 * w * sin(2.1 * ys - 2.4 * t + p + seed); L, R = np.column_stack([x - w / 2 + wob(0), ys]), np.column_stack([x + w / 2 + wob(1), ys]); poly(c, [*L, *R[::-1]], mix(RIVER, "#0E2A66", .25), .92 * a)
    for j in range(3): X = x + w * (-.28 + .28 * j) + .07 * w * sin(2.6 * ys - 3 * t + 2 * j + seed); line(c, list(zip(X, ys)), .09 * w, "#A9CBFF", (.45 if j == 1 else .25) * a)
    line(c, L, .03, "#8DB8FF", .7 * a); line(c, R, .03, "#8DB8FF", .7 * a); lit > 0 and line(c, list(zip(x + 0 * ys, ys)), .5 * w, "#DDEBFF", .35 * lit * a)
def bez(p, q, lift, u=1., n=40):
    """An arch from p to q, the first share u of it."""
    s = np.linspace(0, max(u, .02), n); p, q = np.array(p, float), np.array(q, float); m = (p + q) / 2 + np.array(lift if np.ndim(lift) else (0, lift), float) * 2 - 0; return [tuple((1 - x) ** 2 * p + 2 * x * (1 - x) * m + x * x * q) for x in s]
def head(c, pts, size, color, a=1., open_=False):
    (x0, y0), (x1, y1) = pts[-min(4, len(pts))], pts[-1]; an = np.arctan2(y1 - y0, x1 - x0); w = [(x1 - size * np.cos(an + s), y1 - size * sin(an + s)) for s in (-.45, .45)]
    line(c, [w[0], (x1, y1), w[1]], size * .28, color, a) if open_ else poly(c, [(x1 + .15 * size * np.cos(an), y1 + .15 * size * sin(an)), *w], color, a)
def thread(c, pts, w, color, a=1., tip=0., open_=False):
    if a < .01: return
    line(c, pts, w * 2.6, color, .18 * a); line(c, pts, w, color, a); tip and head(c, pts, tip, color, a, open_)
def arrow(c, x, y, L, an, w=.13, color="#F5F5F5", a=1.): thread(c, [(x + L * s * np.cos(an), y + L * s * sin(an)) for s in np.linspace(0, 1, 8)], w, color, a, w * 3.2)


# ---------------------------------------------------------------- the wall of lamps
STEPS, LIGHT = np.array(LAB["steps"], float), np.sqrt(np.array(LAB["light"]))
def light(st, t=0.):
    i = clip(np.searchsorted(STEPS, st, "right") - 1, 0, len(STEPS) - 2); i = int(i); u = clip((st - STEPS[i]) / (STEPS[i + 1] - STEPS[i])); v = LIGHT[i] * (1 - u) + LIGHT[i + 1] * u; f = clip(1 - st / 12); n = np.array([[sin(3.1 * t + 7 * U[8 * r + k, 0] + 5 * U[8 * r + k, 1] * t) for k in range(8)] for r in range(8)]); return np.clip(v + f * .13 * n * (.4 + v) + f * .16, 0, 1)
def glass(c, x, y, w, h, v, gold=0., a=1.):
    """One pane of amber glass, lit from behind by v."""
    if a < .01: return
    k = mix(mix("#2E1C1C", "#A65A22", clip(1.7 * v)), mix("#FFB44E", GOLD, gold), clip(1.9 * v - .85)); box(c, x, y, w, h, .07, "#150C10", a); box(c, x, y, w - .09, h - .09, .05, k, a); v > .12 and glow(c, x, y, h * .72, "#FFE9B0", .55 * v * a); line(c, [(x - w * .36, y + h * .30), (x - w * .05, y + h * .30)], .035, "#FFFFFF", (.10 + .3 * v) * a)
def icon(c, k, x, y, s, color="#2A1C10", a=1., under=BRASS):
    """Small engraved signs for the labels."""
    with at(c, x, y, s):
        p = lambda pts: poly(c, pts, color, a)
        if k in ("dog", "cat", "fox"):
            if k == "dog": ell(c, 0, .02, .30, .34, color, a); [ell(c, q * .36, -.02, .12, .30, color, a, q * .22) for q in (-1, 1)]; ell(c, 0, -.2, .17, .13, under, a); disc(c, 0, -.14, .06, color, a)
            if k == "cat": disc(c, 0, -.04, .33, color, a); [p([(q * .33, 0), (q * .32, .46), (q * .05, .24)]) for q in (-1, 1)]; [line(c, [(q * .16, -.14), (q * .5, -.10 - .1 * j)], .03, color, a) for q in (-1, 1) for j in range(2)]
            if k == "fox": p([(-.42, .2), (.42, .2), (0, -.46)]); [p([(q * .42, .12), (q * .38, .52), (q * .06, .2)]) for q in (-1, 1)]; [p_ for p_ in (poly(c, [(q * .40, .10), (q * .06, -.30), (q * .16, .02)], under, a) for q in (-1, 1))]; disc(c, 0, -.40, .07, color, a)
            k != "fox" and [disc(c, q * .12, .10, .045, under, a) for q in (-1, 1)]; k == "fox" and [disc(c, q * .15, .10, .045, under, a) for q in (-1, 1)]
        elif k == "chair": box(c, 0, .12, .58, .64, .16, color, a); box(c, 0, -.22, .86, .26, .08, color, a); [box(c, q * .40, -.06, .2, .44, .09, color, a) for q in (-1, 1)]; [rect(c, q * .3, -.42, .08, .16, color, a) for q in (-1, 1)]
        elif k == "snow":
            for j in range(3): an = j * PI / 3 + PI / 2; d = np.array([np.cos(an), sin(an)]); line(c, [-.44 * d, .44 * d], .06, color, a); [line(c, [q * .27 * d, q * .27 * d + .17 * np.array([np.cos(an + q * 0 + e + (PI if q < 0 else 0)), sin(an + e + (PI if q < 0 else 0))])], .05, color, a) for q in (-1, 1) for e in (-.8, .8)]
        elif k == "boat": p([(-.46, -.18), (.46, -.18), (.3, -.42), (-.3, -.42)]); p([(.03, .48), (.03, -.1), (.42, -.1)]); p([(-.05, .38), (-.05, -.1), (-.34, -.1)])
        elif k == "sea": [curve(c, [(-.46, y_), (-.3, y_ + .09), (-.12, y_), (.06, y_ + .09), (.24, y_), (.44, y_ + .08)], color, .07, a) for y_ in (-.25, 0, .25)]
        elif k == "light": p([(-.17, -.42), (.17, -.42), (.10, .2), (-.10, .2)]); box(c, 0, .28, .3, .1, .02, color, a); p([(-.12, .34), (.12, .34), (0, .5)]); [line(c, [(q * .2, .28), (q * .48, .28 + .14 * e)], .05, color, a) for q in (-1, 1) for e in (-1, 1)]
        elif k == "moon": disc(c, 0, 0, .36, color, a); disc(c, .15, .10, .31, under, a)
        elif k == "orange": disc(c, 0, -.05, .34, color, a); ell(c, .14, .38, .17, .08, color, a, .4)
        elif k == "bowl": c.new_path(); c.arc_negative(0, .12, .45, 0, PI); c.close_path(); ink(c, color, a); c.fill(); box(c, 0, -.38, .34, .09, .02, color, a)
        elif k == "umb": c.new_path(); c.arc(0, .02, .45, 0, PI); c.close_path(); ink(c, color, a); c.fill(); line(c, [(0, .02), (0, -.38), (.12, -.44)], .06, color, a)
        elif k == "rain": [line(c, [(q, .36 - .1 * j), (q - .08, .10 - .1 * j)], .07, color, a) for j, q in enumerate((-.3, .02, .34))]; [line(c, [(q, -.1 - .08 * j), (q - .08, -.34 - .08 * j)], .07, color, a) for j, q in enumerate((-.14, .2))]
SIGNS = [("dog", "chair"), ("cat", "chair"), ("dog", "snow"), ("fox", "snow"), ("boat", "sea"), ("light", "moon"), ("orange", "bowl"), ("umb", "rain")]
PX = lambda k: -3.18 + 1.34 * k; PY = lambda r: 2.55 - .78 * r; PW, PH = 1.27, .72; PIC = lambda r: -4.70 if r % 2 else -6.17
def wall64(m, c, t, st=0., come=8., rows=None, cols=None, frame=None, win=0.):
    """The shot to remember. st: the step of the race. come: how many diagonals of panes are there. rows/cols: (which, strength) of a lit band."""
    lay(m, c, still(m, "hall", _hall, 1.75)); rect(c, 0, 0, 26, 15, "#160E12", .55 - .38 * win); v = light(st, t); d = clip(st / 60); win > .01 and [rainy(c, X, 1.0, 2.0, 5.6, t) for X in (-8.75, 8.75)]; win > .01 and glow(c, 0, -4.4, 8, "#FFC060", .30 * d)
    for r in range(8):
        for k in range(8):
            u = ease(0, 1, clip(come - (r + k) * .5)); f = 1.
            if rows and rows[1] > .01: f *= 1 - .65 * rows[1] * (r != rows[0])
            if cols and cols[1] > .01: f *= 1 - .65 * cols[1] * (k != cols[0])
            glass(c, PX(k), PY(r), PW, PH, v[r, k] * f * u, d * (r == k), u)
    if d > 0: [glow(c, PX(i), PY(i), 1.7 + .1 * sin(2 * t + i), GOLD, .34 * d * v[i, i]) for i in range(8)]
    for i in range(8):
        u = ease(0, 1, clip(come - .5 * i + .5)); i % 2 == 0 and line(c, [(PIC(i) + .6, PY(i)), (-3.8, PY(i))], .035, BRASS, .8 * u)
        with at(c, PX(i), 3.42, 1): box(c, .03, -.05, 1.26, .72, .07, "#000000", .4 * u); box(c, 0, 0, 1.26, .72, .07, mix(BRASS, GOLD, .5 * d), u, "#7C5A24", .03); [icon(c, s, -.30 + .60 * j, 0, .57, a=u, under=mix(BRASS, GOLD, .5 * d)) for j, s in enumerate(SIGNS[i])]
    for i in (0, 2, 4, 6, 1, 3, 5, 7): u = ease(0, 1, clip(come - .5 * i + .5)); f = 1 if not (rows and rows[1] > .01) else 1 - .5 * rows[1] * (i != rows[0]); framed(c, i, PIC(i), PY(i), 1.12, u, lamp=False, dark=.7 * (1 - f))
    if frame and frame > .01: [(box(c, PX(i), PY(i), PW + .02, PH + .02, .08, None, 1, mix("#FFFFFF", GOLD, .5), .05 * clip(3 * frame - .22 * i)) if clip(3 * frame - .22 * i) > .05 else None) for i in range(8)]
