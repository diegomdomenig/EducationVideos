"""Pieces shared by the scenes of 14.5. The clock, `Painted`, `Word`, the strokes and `person` come from 12.4's kit.

    cellar, table, linen, vault, passage      the painted places: the lit cellar, its table, the curtain with the shadows, the second vault behind the arch
    wheel, die, ribbon, lamp, cart, jury      what's in them. A wheel turned over shows its underside, with what became of the idea
Gold is only for the sixes, moss green and plum are the two juries' ribbons, white bars are shares. No red, no blue.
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
    def lens(self, *ms, t=.25): self.play(*[FadeIn(m) for m in ms], run_time=t)
    def close(self, end):
        """The last picture stays up to the cut, so there's no dark frame between two scenes."""
        self.until(end - .04); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .26, height=t.height + .18, stroke_width=0, fill_color=NIGHT, fill_opacity=.80).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return _under(words(s, 30, SOFT).move_to([-6.72, -3.66, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 30, SOFT).move_to([6.72, -3.66, 0], aligned_edge=RIGHT))
def big(s, x, y, size=64, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=40, color=INK):
    """Words on a dark plate, kept inside the frame."""
    t = label(s, x, y - .0036 * size, size, color, "BOLD"); g = VGroup(RoundedRectangle(width=t.width + .7, height=size * .0215 + .30, corner_radius=.16, stroke_width=0, fill_color=NIGHT, fill_opacity=.90).move_to([x, y, 0]), t).set_z_index(22)
    g.width > 13.4 and g.scale(13.4 / g.width); return g.shift(RIGHT * (max(0, -6.75 - g.get_left()[0]) - max(0, g.get_right()[0] - 6.75)))


class Painted(ImageMobject):
    skip = False        # peek.py sets this while it jumps from moment to moment
    def __init__(self, fn, layer=-5, **v):
        v = {"a": 1., "sx": 0.} | v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.light = NOW[0]; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = 0.
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(layer); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def many(self, **k): return [self.to(a, b) for a, b in k.items()]
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; al = clip(self["a"]); self.set_x(self["sx"])
        if Painted.skip: return self
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()}); tint = LIGHTS[self.light][2]; tint and (c.set_operator(cairo.OPERATOR_MULTIPLY), rect(c, 0, 0, 16, 9.4, tint))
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
# The light of the day: a cool window in the first scenes, lamps in the middle, late amber at the end. sat, tint of the painted places, tint of the whole frame, how far the lamps are lit
LIGHTS = dict(day=(.64, (.95, 1.02, 1.05), "#FAFAFB", 0.), noon=(.74, (.98, 1.00, .98), "#FAFAF4", .15), lamp=(1., (1., 1., 1.), None, 1.), amber=(1.05, (1.00, .84, .62), "#FFF3E0", .85)); NOW = ["lamp"]
def light(name): NOW[0] = name
def toned(m, name, fn, over=1.2, blur=0., _kept={}):
    """A still picture in the light of the scene; blur in units puts it out of focus."""
    key = (name, NOW[0], m.W, blur)
    if key not in _kept:
        from PIL import Image, ImageFilter
        s = still(m, name, fn, over); w, h = s.get_width(), s.get_height(); a = np.ndarray((h, w, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).copy(); sat, mul, _, _ = LIGHTS[NOW[0]]; q = a[..., 2::-1].astype(np.float32); g = q @ np.float32([.30, .59, .11]); q = np.clip((g[..., None] + sat * (q - g[..., None])) * np.float32(mul), 0, 255).astype(np.uint8); q = np.dstack([np.minimum(q, a[..., 3:]), a[..., 3]])
        if blur: k = 4; im = Image.fromarray(q).resize((w // k, h // k), Image.BOX).filter(ImageFilter.GaussianBlur(blur * m.px / k)).resize((w, h), Image.BICUBIC); q = np.asarray(im)
        o = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); b = np.ndarray((h, w, 4), np.uint8, o.get_data(), strides=(o.get_stride(), 4, 1)); b[..., :3] = q[..., 2::-1]; b[..., 3] = q[..., 3]; o.mark_dirty(); _kept[key] = o
    return _kept[key]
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
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); g.width > 12.2 and g.scale(12.2 / g.width); return g
def next_card(a, b, size=88): return VGroup(big("Next", 0, 2.0, 44, LAMP), big(a, 0, .45, size), big(b, 0, -1.05, size))
def bubble(c, x, y, w, h, ws, a=1., show=99., gap=.68, k=1., tail=-1, color=CREAM):
    if a < .01: return
    with at(c, x, y, k):
        poly(c, [(tail * w * .34 - .3, -h / 2 + .1), (tail * w * .34 + .3, -h / 2 + .1), (tail * w * .40, -h / 2 - .55)], color, a); box(c, 0, 0, w, h, .35, color, a)
        z = min(1, (w - .9) / max(q.w for q in ws)); [q.draw(c, -w / 2 + .45, ((len(ws) - 1) / 2 - i) * gap, z, a * clip(show - i), left=True) for i, q in enumerate(ws)]


def bez(c, pts):
    """A closed outline: a start and then triples of control points."""
    c.new_path(); c.move_to(*pts[0]); [c.curve_to(*pts[i], *pts[i + 1], *pts[i + 2]) for i in range(1, len(pts) - 2, 3)]; c.close_path()
def fillbez(c, pts, color, a=1.): ink(c, color, a); bez(c, pts); c.fill()
WALLS = ["#D98C62", "#F0D3A6", "#C9785A", "#EBC08E", "#E3A57C", "#F2DDB8", "#CF8463"]; DOORS = ["#C98F2E", "#7FA07A", "#E07A62", "#5F8A78", "#D9A14A", "#B5604C", "#8FB08A"]; ROOFS = ["#9A4A3A", "#B25A41", "#8A4238", "#A85340"]


# ---------------------------------------------------------------- people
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
        if st == "scarf": c.save(); c.translate(hx, hy); c.scale(1.05, 1.15); disc(c, 0, 0, .60, w.get("hat", "#F0C36B")); c.restore(); poly(c, [(hx - .35, hy - .5), (hx + .35, hy - .5), (hx, hy - .95)], w.get("hat", "#F0C36B"))
        for s in (-1, 1): st != "scarf" and disc(c, hx + s * .47, hy - .02, .12, mix(w["skin"], "#C06A4A", .25))
        c.save(); c.translate(hx, hy); c.scale(1, 1.16); disc(c, 0, 0, .47, w["skin"]); c.restore()
        if st in ("mop", "curls"): fillbez(c, [(hx - .50, hy + .10), (hx - .52, hy + .62), (hx - .15, hy + .72), (hx + .05, hy + .68), (hx + .42, hy + .66), (hx + .54, hy + .42), (hx + .49, hy + .10), (hx + .36, hy + .34), (hx + .20, hy + .36), (hx + .05, hy + .24), (hx - .16, hy + .36), (hx - .36, hy + .34), (hx - .50, hy + .10)], hair)
        if st == "bun" or st == "scarf": fillbez(c, [(hx - .47, hy + .06), (hx - .46, hy + .56), (hx - .1, hy + .60), (hx, hy + .58), (hx + .3, hy + .60), (hx + .47, hy + .46), (hx + .47, hy + .06), (hx + .30, hy + .34), (hx - .1, hy + .42), (hx - .47, hy + .06)], hair)
        if st == "hat": box(c, hx, hy + .52, 1.02, .24, .08, "#EFE3CB"); [disc(c, hx + q, hy + .82, .30, "#FFFAEE") for q in (-.32, 0, .32)]
        if w.get("beard"): fillbez(c, [(hx - .47, hy + .02), (hx - .50, hy - .55), (hx - .2, hy - .92), (hx, hy - .92), (hx + .2, hy - .92), (hx + .50, hy - .55), (hx + .47, hy + .02), (hx + .30, hy - .22), (hx - .30, hy - .22), (hx - .47, hy + .02)], hair)
        if st == "flat": fillbez(c, [(hx - .56, hy + .30), (hx - .60, hy + .75), (hx + .30, hy + .85), (hx + .56, hy + .42), (hx + .72, hy + .36), (hx + .74, hy + .26), (hx + .50, hy + .27), (hx + .2, hy + .30), (hx - .2, hy + .30), (hx - .56, hy + .30)], w.get("hat", "#7C5A44"))
        if st == "bald": [disc(c, hx + s * .47, hy + .16, .15, hair) for s in (-1, 1)]
        if st == "cap": box(c, hx, hy + .42, 1.04, .20, .08, "#33403C"); fillbez(c, [(hx - .54, hy + .5), (hx - .6, hy + .95), (hx + .6, hy + .95), (hx + .54, hy + .5)], "#F1E9D8")
        bl = 0. if (t * .31 + x * .7) % 1 < .035 else 1.
        for s in (-1, 1):
            ex = hx + s * .185 + .04 * look; box(c, ex, hy + .03, .085, .12 * bl + .02, .04, "#2B1A20"); line(c, [(ex - .10, hy + .21 + .03 * (smile < 0) * s * -1), (ex + .10, hy + .21 + .03 * (smile < 0) * s)], .04, mix(hair, "#2B1A20", .3)); disc(c, hx + s * .28, hy - .15, .09, "#E8745A", .28 * clip(smile))
            if w["glasses"]: c.new_path(); ink(c, "#4A2E22"); c.set_line_width(.04); c.arc(ex, hy + .03, .165, 0, 7); c.stroke(); disc(c, ex - .05, hy + .09, .04, "#FFFFFF", .5)
        w["glasses"] and line(c, [(hx - .03, hy + .04), (hx + .05, hy + .04)], .035, "#4A2E22"); line(c, [(hx + .02, hy - .05), (hx + .05, hy - .11)], .03, mix(w["skin"], "#8A4A34", .5)); ink(c, "#7A2E2A"); c.set_line_width(.05); c.move_to(hx - .14, hy - .26 + .03 * smile); c.curve_to(hx - .06, hy - .26 - .07 * smile, hx + .06, hy - .26 - .07 * smile, hx + .14, hy - .26 + .03 * smile); c.stroke()
        if w.get("tash"): [fillbez(c, [(hx, hy - .13), (hx + s * .12, hy - .10), (hx + s * .26, hy - .16), (hx + s * .36, hy - .30), (hx + s * .24, hy - .28), (hx + s * .10, hy - .28), (hx, hy - .20), (hx, hy - .18), (hx, hy - .15), (hx, hy - .13)], hair) for s in (-1, 1)]
        if coat_ > .3: [poly(c, [(s * .20, .02), (s * .60, .10), (s * .66, .55), (s * .40, .36)], "#2A2030", coat_) for s in (-1, 1)]; [line(c, [(s * .20, .02), (s * .40, .36), (s * .66, .55)], .025, "#8C7698", coat_) for s in (-1, 1)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))


# ---------------------------------------------------------------- bars, numbers, labels
def bar(c, x, y, w, h, a=1.):
    """A white bar standing at y: a share of answers."""
    if a > .01 and h > .001: rect(c, x + .07, y + h / 2 - .03, w, h, "#2A1410", .45 * a); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); [g.add_color_stop_rgba(q, *rgb(k), a) for q, k in ((0, "#FFFFFF"), (.6, "#FBF6EC"), (1, "#DCD2C4"))]; c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def panel(c, x, y, w, h, a=1., color=NIGHT, solid=.88): box(c, x, y, w, h, .25, color, solid * a)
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


# ---------------------------------------------------------------- the people of the cellar
JL = [dict(hair="#8A6A50", skin="#F0BE94", shirt="#F6E9CF", apron="#8FA25E", glasses=0, style="bald", tash=1), dict(hair="#C9B8A6", skin="#EDB98F", shirt="#E58E6E", apron="#F3E4C4", glasses=0, style="scarf", hat="#E9A63F"), dict(hair="#E6DCCB", skin="#C98E68", shirt="#B7C08A", apron="#D97B5B", glasses=1, style="mop")]
JR = [dict(hair="#E9E0D2", skin="#F2C7A2", shirt="#D9A0A8", apron="#7A4A66", glasses=0, style="bald", beard=1), dict(hair="#B9A08C", skin="#B97F58", shirt="#F1D9B0", apron="#A8648C", glasses=0, style="bun"), dict(hair="#6A4A3A", skin="#EDB98F", shirt="#EFC978", apron="#8C5A7C", glasses=0, style="flat", hat="#8E5A46")]
GIRL = dict(hair="#A9502E", skin="#F6CDA6", shirt="#F2E3C2", apron="#C86B4C", glasses=0, style="bun")
JX, JS, JY = (-2.05, 0., 2.0), (1.12, 1.0, .92), (.55, .12, -.15)
def hammer(c, x, y, k, turn, a=1.):
    with at(c, x, y, k, turn): line(c, [(0, 0), (0, .75)], .10, "#7A4A2C", a); box(c, 0, .82, .58, .26, .07, "#B9A48E", a); rect(c, 0, .89, .5, .05, "#F1E6D6", .7 * a)
def tap(t, i): return max(0, np.sin(2.6 * t + 2.1 * i)) ** 3 * (np.sin(.5 * t + 1.7 * i) > -.4)
def jury(c, x, y, k, who, t, tools=1., smile=.45, look=0., talk=None):
    """Three judges side by side behind the table: one taps, one listens or chews, one looks into the distance."""
    for i, w in enumerate(who):
        q = tap(t, i); hx = -.85 if i != 1 else .8
        with at(c, x + JX[i] * k, y + JY[i] * k, k * JS[i]):
            person(c, 0, 0, 1, w, t + 2 * i, ((-.80 if i != 1 else -.5, -1.25 + .35 * q * tools), (.75, -1.35)) if i != 1 else ((-.7, -1.4), (.72, -1.15 + .30 * q * tools)), smile, look=look + .8 * np.sin(.45 * t + 2 * i) * (i == 2), nod=q * .8)
            tools > .5 and hammer(c, (-.80 if i != 1 else .72), -1.20 + .33 * q * tools, .85, (.5 - .9 * q) * (1 if i != 1 else -1))
def shades(c, fn, color="#6E3F2C", a=.62):
    """Whatever fn draws, as shadows in one colour."""
    c.push_group(); fn(); p = c.pop_group(); ink(c, color, a); c.mask(p)


# ---------------------------------------------------------------- cheeses, dice, ribbons, lamps
RIND = ["#F1DDA6", "#E8836A", "#93A768", "#A86A8E", "#C96F3B", "#EFA25A", "#B8AB9A", "#D99A6A", "#F3E8D0", "#B65647"]
def pour(c, x, y, r, stops, dx=-.35, dy=.4):
    g = cairo.RadialGradient(x + dx * r, y + dy * r, r * .05, x, y, r * 1.02); [g.add_color_stop_rgba(q, *rgb(k), 1) for q, k in stops]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def wheel(c, x, y, r, col="#E6AE45", face=1., turn=0., under=None, a=1., shine=0., rough=True, seed=0):
    """A round cheese standing upright. face: 1 its top, 0 edge on, -1 its underside, where under(c, r) draws the brand."""
    if a < .01 or r < .02: return
    if a < .99: c.push_group()
    with at(c, x, y):
        c.save(); c.translate(.10 * r, -.10 * r); disc(c, 0, 0, r * 1.0, "#3A1A12", .38 if r > .3 else .3); c.restore(); f = max(.05, abs(face)); s = 1 if face > 0 else -1; th = .20 * r * (1 - f) + .05 * r
        c.save(); c.translate(-th * s, 0); c.scale(f, 1); disc(c, 0, 0, r, mix(col, "#4A2216", .42)); c.restore(); rect(c, -th * s / 2, 0, th, 2 * r * .99, mix(col, "#4A2216", .30)) if f < .7 else None
        c.save(); c.scale(f, 1); c.rotate(turn); base = rgb(col) if face > 0 else mix("#F6DDA4", col, .16); pour(c, 0, 0, r, [(0, mix(base, "#FFFBEA", .50)), (.45, base), (.86, mix(base, "#8A4A28", .12)), (1, mix(base, "#5A2A18", .42))])
        if r > .3:
            c.new_path(); ink(c, mix(base, "#5A2A18", .35), .55); c.set_line_width(.025 * r); c.arc(0, 0, .86 * r, 0, 7); c.stroke(); c.new_path(); ink(c, "#FFF8E2", .45); c.set_line_width(.03 * r); c.arc(0, 0, .93 * r, 1.7, 2.9); c.stroke()
            if rough:
                for i in range(int(16 + 10 * r)): q = U[(seed * 31 + i) % 400]; d = .80 * r * q[0] ** .5; u = 6.283 * q[1]; disc(c, d * np.cos(u), d * np.sin(u), r * (.012 + .022 * q[2]), "#FFF3CC" if q[3] > .5 else "#6A3420", .22)
        if face < 0 and under: c.scale(-1 if False else 1, 1); under(c, r)
        c.restore(); shine > .01 and glow(c, 0, 0, 1.7 * r, GOLD, .5 * shine)
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
def die(c, x, y, s, n, turn=0., tone="#FBF1DC", pip="#4A2A22", a=1., gold=0.):
    """A die of width s."""
    if a < .01: return
    gold > .01 and glow(c, x, y, 1.9 * s, GOLD, .85 * gold * a)
    with at(c, x, y, s, turn): box(c, .05, -.06, 1, 1, .2, "#3A1A12", .35 * a); box(c, 0, 0, 1, 1, .2, mix(tone, GOLD, .85 * gold), a); box(c, -.02, .03, .86, .86, .16, mix(mix(tone, GOLD, .85 * gold), "#FFFFFF", .35), a); [disc(c, .26 * px, .26 * py, .095, pip, a) for px, py in PIPS[n]]
def opened(c, x, y, r, col, n, open_=1., a=1., gold=0.):
    """A cheese with its top sliced away, so that the die baked into it shows."""
    wheel(c, x, y, r, col, a=a); o = ease(0, 1, open_)
    if o > .01: gold > .01 and glow(c, x, y, 1.8 * r, GOLD, .75 * gold * o * a); disc(c, x, y, .80 * r * o, "#E8B65E", a); pour(c, x, y, .76 * r * o, [(0, "#FFF8DC"), (.7, "#FCE7AE"), (1, "#F2CE82")]) if a > .9 else disc(c, x, y, .76 * r * o, "#FCE7AE", a); [disc(c, x + .62 * r * o * np.cos(u), y + .60 * r * o * np.sin(u), .045 * r, "#DDA95A", .7 * a) for u in (.7, 2.4, 3.6, 5.3)] if r > .3 else None; die(c, x, y, .72 * r * o, n, .12, a=a * clip(2 * o - .6), gold=gold)
MOSS, PLUM = "#6E8B4A", "#8E4478"
def ribbon(c, x, y, k, color, a=1., turn=0.):
    if a < .01: return
    with at(c, x, y, k, turn): poly(c, [(-.05, 0), (-.42, -1.05), (-.17, -.90), (-.04, -1.12), (.12, 0)], mix(color, "#2A1420", .30), a); poly(c, [(.05, 0), (.42, -1.05), (.17, -.90), (.04, -1.12), (-.12, 0)], mix(color, "#2A1420", .12), a); [disc(c, .34 * np.cos(u), .34 * np.sin(u), .17, color, a) for u in np.linspace(0, 6.283, 11)[:-1]]; disc(c, 0, 0, .36, mix(color, "#FFFFFF", .16), a); disc(c, 0, 0, .23, "#FBF1DC", a)
def lamp(c, x, y, k, swing=0., on=1., chain=1.6):
    """A brass lamp hanging from (x, y)."""
    on = on * LIGHTS[NOW[0]][3]
    with at(c, x, y, k, swing): line(c, [(0, 0), (0, -chain)], .05, "#6A3E22"); Y = -chain; poly(c, [(-.62, Y - .42), (.62, Y - .42), (.24, Y), (-.24, Y)], "#C98A34"); poly(c, [(-.62, Y - .42), (-.1, Y - .42), (-.05, Y), (-.24, Y)], "#F0C366", .8); disc(c, 0, Y - .50, .27, mix("#6A4A34", "#FFF6D8", on)); glow(c, 0, Y - .5, 3.4, "#FFE2A0", .75 * on); glow(c, 0, Y - .5, 1.0, "#FFF8DC", .9 * on)
def cart(c, x, y, k, t, load=(), roll=0., gold=()):
    """The girl's hand cart, its load a list of rinds. (x, y) is the ground under the wheels."""
    with at(c, x, y, k):
        line(c, [(-1.9, 1.35), (-1.15, .75)], .11, "#7A4A2C"); n = len(load); cols = 7
        for i, col in enumerate(load): row = 0; j = i; w = cols; (lambda: None)()
        i = 0; row = 0
        while i < n:
            m_ = max(1, cols - row)
            for j in range(m_):
                if i >= n: break
                X = -1.05 + (j + .5 * row) * .37; Y = 1.12 + .32 * row; wheel(c, X, Y, .20, load[i]); i in gold and glow(c, X, Y, .55, GOLD, .95); i in gold and disc(c, X, Y, .10, GOLD); i += 1
            row += 1
        box(c, 0, .72, 2.9, .34, .08, "#A8683B"); rect(c, 0, .84, 2.8, .05, "#E0A66C")
        for X in (-.85, .85): disc(c, X, .32, .32, "#5E3420"); disc(c, X, .32, .22, "#B9804C"); [line(c, [(X, .32), (X + .24 * np.cos(roll + q), .32 + .24 * np.sin(roll + q))], .05, "#5E3420") for q in np.linspace(0, 6.283, 7)[:-1]]
def girl(c, x, y, k, t, walk=0., hands=((.75, -1.15), (.85, -1.2)), smile=.6): person(c, x, y, k, GIRL, t * (1 if walk < .5 else 1.3), hands, smile, legs=True, look=.8)
def puff(c, x, y, u, k=1.):
    """Flour going up where something heavy landed. u runs from 0 to 1."""
    if 0 < u < 1:
        for i in range(12): q = U[300 + i]; s = -1 if i % 2 else 1; disc(c, x + s * k * (.5 + 1.6 * q[0]) * u ** .5, y + k * (.1 + .7 * q[1]) * u ** .6, k * (.10 + .22 * q[2]) * (.5 + u), "#FFF3DC", .42 * (1 - u))


# ---------------------------------------------------------------- the cellar
TOPB = -1.75
def stones(c, x0, x1, y0, y1, r, light="#F6CD8A", dark="#B0703C", a=.30, h=.52):
    y, j = y0, 0
    while y < y1:
        x = x0 - r.uniform(0, 1)
        while x < x1: w = r.uniform(.8, 1.5); box(c, x + w / 2, y + h / 2, w - .06, h - .06, .10, mix(dark, light, r.random()), a * r.uniform(.5, 1.2)); x += w
        y += h; j += 1
def arch(c, x, w, spring, base, seed, inner=("#5A2E22", "#A05C34")):
    """An opening in the wall with a rim of cut stones. w is half its width."""
    r = np.random.default_rng(seed); path = lambda q: (c.new_path(), c.move_to(x - w - q, base), c.line_to(x - w - q, spring), c.arc_negative(x, spring, w + q, PI, 0), c.line_to(x + w + q, base), c.close_path())
    path(.42); ink(c, "#8A5230"); c.fill()
    for u in np.linspace(0, PI, 12)[:-1] + PI / 22: c.save(); c.translate(x + (w + .2) * np.cos(u), spring + (w + .2) * np.sin(u)); c.rotate(u); box(c, 0, 0, .40, (w + .2) * PI / 11 - .05, .06, mix("#E8B670", "#FBE0A6", r.random())); c.restore()
    for s in (-1, 1):
        for i in range(int((spring - base) / .55) + 1): box(c, x + s * (w + .2), spring - .30 - .55 * i, .40, .50, .06, mix("#E0AA62", "#F8D898", r.random()))
    path(0); g = cairo.LinearGradient(0, spring + w, 0, base); g.add_color_stop_rgb(0, *rgb(inner[0])); g.add_color_stop_rgb(1, *rgb(inner[1])); c.set_source(g); c.fill()
def boards(c, x, w, ys, r, size=.36, thick=.13):
    for Y in ys:
        q = x - w + size
        while q < x + w - size * .55: s = size * r.uniform(.84, 1.08); wheel(c, q, Y + s + .02, s, RIND[r.integers(len(RIND))], turn=r.uniform(0, 6), seed=int(r.integers(12))); q += s * 2 + r.uniform(-.02, .06)
        box(c, x, Y - thick / 2, 2 * w, thick, .03, "#8A5230"); rect(c, x, Y - .02, 2 * w, .035, "#E6B070")
def _cellar(c):
    fade(c, 0, 0, 19, 11, [(0, "#B06C34", 1), (.45, "#EDB866", 1), (1, "#C4803F", 1)]); r = np.random.default_rng(21); stones(c, -9.5, 9.5, -5.2, 5.2, r, a=.42)
    for x, sd in ((-5.0, 3), (5.0, 4)): arch(c, x, 1.95, 1.45, -4.6, sd); boards(c, x, 1.93, (2.15,), r, .33) if False else None; boards(c, x, 1.90, (1.35, .15, -1.05, -2.35, -3.6), r, .43)
    arch(c, 0, 1.65, 1.15, -4.6, 5, ("#3A1D1C", "#7A4228"))
    for s in (.78, .56, .36): c.new_path(); c.move_to(-1.65 * s, -4.6); c.line_to(-1.65 * s, .9); c.arc_negative(0, .9, 1.65 * s, PI, 0); c.line_to(1.65 * s, -4.6); c.close_path(); ink(c, "#1E0F14", .30); c.fill()
    for x in (-2.55, 2.55): fade(c, x, -.2, .34, 9, [(0, "#8A5230", .0), (1, "#8A5230", .25)])
    poly(c, [(-1.65, -4.6), (1.65, -4.6), (.62, -1.9), (-.62, -1.9)], "#8A5434"); [line(c, [(-lerp(1.65, .62, u), lerp(-4.6, -1.9, u)), (lerp(1.65, .62, u), lerp(-4.6, -1.9, u))], .03, "#5A3020", .6) for u in (.25, .5, .7, .86)]; glow(c, 0, -1.2, 1.3, "#FFD08A", .5)
    glow(c, 0, .8, 8.5, "#FFE09A", .45)
def dust(c, t, n=34, a=1.):
    for i in range(n): q = U[60 + i]; b = .5 + .5 * np.sin(.7 * t + 9 * q[3]); disc(c, -7 + 14 * q[0] + .35 * np.sin(.3 * t + 6 * q[1]), 4 - ((q[2] * 8 + .14 * t) % 8), .020 + .012 * q[4], "#FFF6D6", .75 * b * a)
def window(c, x, y, t, k=1., beam=1.):
    """A small barred cellar window, with daylight falling in from it."""
    pale = "#F3F8F6" if NOW[0] == "day" else "#FFF3D8"
    for i, (a, b) in enumerate(((1.2, 5.2), (3.0, 8.4))): g = cairo.LinearGradient(x, y, x + 5, y - 7); g.add_color_stop_rgba(0, *rgb(pale), .34 * beam); g.add_color_stop_rgba(1, *rgb(pale), 0); c.set_source(g); s = .15 * np.sin(.3 * t + i); c.new_path(); c.move_to(x - .3, y + .5); c.line_to(x + .35, y + .4); c.line_to(x + b + s, y - 8); c.line_to(x + a + s, y - 8); c.close_path(); c.fill()
    with at(c, x, y, k):
        for w, col in ((.62, "#A9967C"), (.46, pale)): c.new_path(); c.move_to(-w, -.62 - (w > .5) * .14); c.line_to(-w, .15); c.arc_negative(0, .15, w, PI, 0); c.line_to(w, -.62 - (w > .5) * .14); c.close_path(); ink(c, col); c.fill()
        [line(c, [(q, -.62), (q, .15 + np.sqrt(.21 - q * q))], .055, "#5E5248") for q in (-.16, .16)]; line(c, [(-.46, -.1), (.46, -.1)], .055, "#5E5248"); glow(c, 0, 0, 2.2, pale, .45)
def soft(m, c, dim=0., px=0., py=0., zoom=1.12, top=None, veil=.22):
    """The cellar behind something close up: arches, wheels and a lamp, out of focus. top: height of a table edge in front."""
    t = m.time; px, py = clip(px + .10 * np.sin(.17 * t), -1.2, 1.2), clip(py, -.45, .45); c.save(); c.scale(zoom, zoom); c.translate(px, py); lay(m, c, toned(m, "cellar", _cellar, blur=.13)); on = LIGHTS[NOW[0]][3]
    for x in (-2.62, 2.62):
        X = x + .06 * np.sin(1.1 * t + x); line(c, [(x, 5), (X, 3.7)], .10, "#6A3E22", .45); disc(c, X, 3.35, .42, mix("#A88A5C", "#FFF0C4", on), .55); disc(c, X, 3.35, .30, mix("#C9B48A", "#FFF8E0", on), .55); glow(c, X, 3.3, 2.8, "#FFE2A0", .75 * on)
    if on < .5: pale = "#F3F8F6" if NOW[0] == "day" else "#FFF3D8"; glow(c, -7.5, 4.6, 9.5, pale, .75); [poly(c, [(-8, 5), (-6.6, 5), (a + .2 * np.sin(.3 * t), -5), (a - 2.6, -5)], pale, .10) for a in (1.5, 5.5)]
    c.restore(); rect(c, 0, 0, 16, 9.4, {"day": "#DCE0D6", "noon": "#F0E2C4", "lamp": "#F0C888", "amber": "#C87A3C"}[NOW[0]], veil)
    if top is not None: c.save(); c.translate(0, top - TOPB); lay(m, c, toned(m, "table", _table, blur=.05)); c.restore()
    dust(c, t, 24); dim > .01 and rect(c, 0, 0, 16, 9.4, "#3A1A14", dim)
def cellar(m, c, dim=0., zoom=1., px=0., py=0., lamps=1., girl_=None):
    """The vaulted cellar in lamplight. girl_: how far the girl has pushed her cart through the middle arch, 0 to 1."""
    t = m.time; c.save(); c.scale(zoom, zoom); c.translate(px, py); lay(m, c, toned(m, "cellar", _cellar))
    if girl_ is not None and 0 < girl_ < 1: c.save(); c.rectangle(-1.6, -3.2, 3.2, 6); c.clip(); X = lerp(-2.6, 2.6, girl_); cart(c, X + .55, -1.75, .42, t, RIND[:9], -5 * X); girl(c, X - .55, -.55, .36, t); c.restore()
    if lamps: NOW[0] in ("day", "noon") and window(c, -2.6, 3.05, t); [lamp(c, x, 4.6, .72, .05 * np.sin(1.1 * t + x), 1, .9) for x in (-2.62, 2.62) if x > 0 or NOW[0] in ("lamp", "amber")]
    dust(c, t); c.restore(); dim > .01 and rect(c, 0, 0, 16, 9.4, "#3A1A14", dim)
def _table(c):
    r = np.random.default_rng(9); fade(c, 0, TOPB - .20, 19, .5, [(0, "#F2C47E", 1), (.3, "#D99A56", 1), (1, "#A8683B", 1)]); line(c, [(-9.5, TOPB + .04), (9.5, TOPB + .04)], .04, "#FFE6B0"); fade(c, 0, -3.6, 19, 3.2, [(0, "#B06E3E", 1), (1, "#84492B", 1)])
    for i in range(6): Y = -2.28 - .52 * i; line(c, [(-9.5, Y), (9.5, Y)], .035, "#6E3A22", .6)
    for _ in range(120): x, y, w = r.uniform(-9, 9), r.uniform(-4.9, -2.1), r.uniform(.4, 2.2); line(c, [(x, y), (x + w, y + r.uniform(-.02, .02))], .022, "#EDB676" if r.random() < .5 else "#6E3A22", .28)
    fade(c, 0, -2.2, 19, .45, [(0, "#4A2216", .55), (1, "#4A2216", 0)])
def table(m, c, dy=0.): c.save(); c.translate(0, dy); lay(m, c, toned(m, "table", _table)); c.restore()
def _plank(c):
    """The table seen from above: broad honey-coloured boards."""
    r = np.random.default_rng(12); fade(c, 0, 0, 19, 11, [(0, "#D39452", 1), (.5, "#E8B26C", 1), (1, "#C07F44", 1)])
    for i in range(8): Y = 4.6 - 1.3 * i; rect(c, 0, Y - .65, 19, 1.3, "#FFE2A6" if i % 2 else "#8A4E2C", .10); line(c, [(-9.5, Y), (9.5, Y)], .05, "#7A4426", .75)
    for _ in range(240): x, y, w = r.uniform(-9.5, 9), r.uniform(-5, 5), r.uniform(.5, 2.8); q = r.uniform(-.03, .03); line(c, [(x, y), (x + w / 2, y + q), (x + w, y)], .022, "#FBD79A" if r.random() < .5 else "#8A4E2C", .30)
    glow(c, -1, 1.5, 8, "#FFF0C0", .45)
def plank(m, c, dim=0., zoom=1.):
    c.save(); c.scale(zoom, zoom); lay(m, c, toned(m, "plank", _plank)); c.restore(); t = m.time; glow(c, 5 * np.sin(.25 * t), 2.5, 6, "#FFF3CC", .22); dim > .01 and rect(c, 0, 0, 16, 9.4, "#3A1A14", dim); dust(c, t, 20)
def linen(c, x0, x1, t, y0=-4.4, y1=4.6, warm=1., a=1.):
    """The curtain from x0 to x1, lit from behind, in soft folds. Its foot is at y0."""
    w = x1 - x0
    if w < .02 or a < .01: return
    c.save(); c.rectangle(x0, y0, w, y1 - y0); c.clip(); fade(c, (x0 + x1) / 2, (y0 + y1) / 2, w, y1 - y0, [(0, "#EFD3A0", a), (.5, "#FFF0CC", a), (1, "#E8C490", a)]); glow(c, (x0 + x1) / 2, .6, 5.2, "#FFFBE6", .7 * a)
    for i in range(int(w / .55) + 2): X = x0 + .55 * i + .07 * np.sin(1.1 * t + .8 * i); g = cairo.LinearGradient(X - .2, 0, X + .2, 0); [g.add_color_stop_rgba(q, *rgb("#B9834E"), k * a) for q, k in ((0, 0), (.5, .30), (1, 0))]; c.set_source(g); c.rectangle(X - .2, y0, .4, y1 - y0); c.fill()
    c.restore(); rect(c, (x0 + x1) / 2, y0 + .10, w, .07, "#C9955C", a)
def rod(c, x0, x1, y=4.05): line(c, [(x0, y), (x1, y)], .13, "#8A5230"); line(c, [(x0, y + .03), (x1, y + .03)], .035, "#F0C366")


# ---------------------------------------------------------------- the second vault
_r = np.random.default_rng(1405); VAULT = []
for j in range(26):
    d = j / 25; k = lerp(.62, .115, d ** .75)                       # from the front to the far wall, floor to roof on both sides
    for s in (-1, 1):
        X = s * lerp(8.6, 1.25, d ** .62)
        for i in range(int(lerp(9, 30, d))): VAULT.append((X + _r.uniform(-.10, .10) * k, lerp(-4.4, -1.15, d ** .62) + i * k * 1.62, k * .78 * _r.uniform(.9, 1.06), int(_r.integers(10)), d, s))
VAULT = [v for v in VAULT if v[1] < lerp(4.9, 2.6, v[4]) and abs(v[0]) < 8.9]; BACK = [(-1.05 + .15 * i, -1.15 + .155 * j) for j in range(23) for i in range(15)]; BACK = [(x, y) for x, y in BACK if y < 1.35 + np.sqrt(max(0, 1.2 - x * x))]
_n = len(VAULT) + len(BACK); LIT = sorted(_r.permutation(_n)[:round(_n / 13)], key=lambda i: _r.random()); VALUE = _r.choice([1, 2, 3, 4, 5], _n, p=[6 / 24, 6 / 24, 5 / 24, 4 / 24, 3 / 24])   # what a turned-away cheese is worth when it isn't a six: 6, 6, 5, 4, 3 of 24
def spot(i): return VAULT[i][:3] if i < len(VAULT) else (*BACK[i - len(VAULT)], .072)
def _vault(c):
    fade(c, 0, 0, 19, 11, [(0, "#2E1720", 1), (.55, "#7A4430", 1), (1, "#4A2620", 1)]); r = np.random.default_rng(31); stones(c, -9.5, 9.5, -5, 5.2, r, "#C98A56", "#5A3026", .25)
    for q in np.linspace(1, .14, 9): ink(c, mix("#8A5236", "#D99A58", 1 - q), .55); c.set_line_width(.34 * q + .03); c.new_path(); c.arc(0, lerp(1.3, .2, q) - .1, 8.2 * q, 0, PI); c.stroke()
    poly(c, [(-9.5, -5), (9.5, -5), (1.2, -1.2), (-1.2, -1.2)], "#9A5E3A"); [line(c, [(-9.5 + 3.2 * i, -5), (-1.2 + .4 * i, -1.2)], .03, "#6A3A28", .6) for i in range(7)]; [line(c, [(-lerp(9.5, 1.2, u), lerp(-5, -1.2, u)), (lerp(9.5, 1.2, u), lerp(-5, -1.2, u))], .03, "#6A3A28", .5) for u in (.2, .42, .6, .74, .85, .93)]
    glow(c, 0, .4, 5.5, "#FFD58A", .55); [wheel(c, x, y, .072, RIND[int(r.integers(10))], rough=False) for x, y in BACK]
    for x, y, k, col, d, s in sorted(VAULT, key=lambda v: -v[4]): line(c, [(x - k * 1.15, y - k * 1.04), (x + k * 1.15, y - k * 1.04)], .16 * k, "#5E3420"); wheel(c, x, y, k, mix(RIND[col], "#6A3426", .18 * (1 - d)), seed=col)
FACE = [i for i in range(len(VAULT)) if VAULT[i][2] > .30 and i % 4 == 0]
def vault(m, c, light=1., lit=0., zoom=1., px=0., py=0., gone=()):
    """The second vault. light: how far the lamp has swung up. lit: how many of the sixes have begun to glow, 0 to 1."""
    t = m.time; c.save(); c.scale(zoom, zoom); c.translate(px, py); lay(m, c, still(m, "vault", _vault, 1.2))
    if lit > .01:
        rect(c, 0, 0, 20, 12, "#2A121C", .40 * clip(2 * lit))
        S_ = set(LIT)
        for i in FACE:
            if i not in S_: x, y, k = spot(i); q = clip(4 * lit - 2 * U[i % 400, 0]); disc(c, x, y, .62 * k * q, "#FCE7AE", q); die(c, x, y, .62 * k, int(VALUE[i]), .1, a=q)
        n = lit * len(LIT)
        for j, i in enumerate(LIT):
            q = clip(n - j) if i not in gone else 0
            if q > .01: x, y, k = spot(i); z = .85 + .15 * np.sin(2 * t + j); glow(c, x, y, max(4.2 * k, .34), GOLD, .85 * q * z); disc(c, x, y, max(.5 * k, .045), GOLD, q)
    if light < .999:                                # the dark, with a hole in it round the lamp on the floor
        R = lerp(1.7, 16, light ** 1.6); g = cairo.RadialGradient(0, -2.6, R * .35, 0, -2.6, R); g.add_color_stop_rgba(0, *rgb("#1E0D14"), 0); g.add_color_stop_rgba(1, *rgb("#1E0D14"), .90 * (1 - light ** 3)); c.set_source(g); c.rectangle(-10, -6, 20, 12); c.fill()
    dust(c, t, 40, .8); c.restore()


# ---------------------------------------------------------------- brands for the undersides
BRAND = "#7A3A1E"; ABC = [Word(x, 54) for x in "abc"]
def _icon(c, kind, k):
    """Pictures burnt into a rind, about two units wide."""
    with at(c, 0, 0, k):
        L = lambda p, w=.09: line(c, p, w, BRAND)
        if kind == "seat":                          # 7.10's kart with somebody in the passenger seat
            box(c, 0, -.25, 1.9, .38, .15, BRAND); [disc(c, x, -.50, .24, BRAND) or disc(c, x, -.50, .10, "#F6DDA4") for x in (-.6, .6)]; [disc(c, x, .42, .19, BRAND) or box(c, x, .08, .36, .42, .12, BRAND) for x in (-.38, .28)]; L([(.62, -.05), (.80, .28)])
        if kind == "tree":
            P = [(0, .75), (-.55, .15), (.5, .15), (-.85, -.55), (-.3, -.55), (.2, -.55), (.8, -.55)]; [L([P[a], P[b]]) for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6))]; [disc(c, *p, .14, BRAND) for p in P]
        if kind == "map": [disc(c, x, y, .09, BRAND) for x, y in ((-.8, -.4), (-.5, .35), (.1, -.5), (.4, .25), (.85, .55), (-.1, .62), (.75, -.3))]; [(L([(a, b), (x, y)], .06), poly(c, [(x, y), (x - .22, y - .03), (x - .10, y - .20)], BRAND)) for a, b, x, y in ((-.8, -.4), (.1, -.5)) for a, b, x, y in [(a, b, x, y)]] if False else [(L([(a, b), (x - .06, y - .12)], .06), poly(c, [(x, y + .02), (x - .20, y - .16), (x + .03, y - .24)], BRAND)) for a, b, x, y in ((-.8, -.4, -.5, .35), (.1, -.5, .4, .25))]
        if kind == "abc": [box(c, x, y, .52, .52, .10, None, 1, BRAND, .07) for x, y in ((-.62, .15), (0, -.10), (.62, .15))]; [q.draw(c, x, y, .62, color=BRAND) for q, x, y in zip(ABC, (-.62, 0, .62), (.15, -.10, .15))]
        if kind == "net": Q = [[(-.75, y) for y in (.5, 0, -.5)], [(0, y) for y in (.7, .23, -.23, -.7)], [(.75, y) for y in (.3, -.3)]]; [L([p, q], .035) for A, B in zip(Q, Q[1:]) for p in A for q in B]; [disc(c, *p, .12, BRAND) for A in Q for p in A]
        if kind == "case": box(c, 0, -.12, 1.8, 1.15, .16, BRAND); box(c, 0, .55, .7, .34, .12, None, 1, BRAND, .11); [box(c, x, y, .24, .20, .05, "#F6DDA4" if (i * 7) % 3 else "#FFE9A8") for i, (x, y) in enumerate((x, y) for y in (.16, -.14, -.44) for x in (-.6, -.3, 0, .3, .6))]
def brand(kind, ws, size=1.):
    """under= for a wheel: a picture with words below it."""
    def f(c, r):
        c.save(); c.translate(0, (.40 if len(ws) > 1 else .36) * r); _icon(c, kind, (.40 if len(ws) > 1 else .46) * r); c.restore(); z = min([(1.62 if len(ws) == 1 else 1.66 - .30 * i) * r / w.w for i, w in enumerate(ws)] + [(.70 if len(ws) == 1 else .56) * r * size]); [w.draw(c, 0, -.22 * r - (.06 * r if len(ws) == 1 else 0) - i * z * 1.40 * ws[0].cap, z, color=BRAND) for i, w in enumerate(ws)]
    return f


# ---------------------------------------------------------------- words used in more than one scene
QUOTE = [Word(x, 46) for x in ("This work is incremental", "and unlikely to have", "much impact")]; ROLE = [Word(x, 46) for x in ("searching \u201cplays", "a crucial role\u201d")]
DISTIL, STEPS1, STEPS2, WMAP, SHAM, MAMBA = Word("distillation"), Word("a judge for"), Word("every step"), [Word("maps"), Word("of words")], Word("Shampoo"), Word("Mamba")
U_DISTIL, U_STEPS, U_MAP, U_SHAM, U_MAMBA = brand("seat", [DISTIL]), brand("tree", [STEPS1, STEPS2]), brand("map", WMAP), brand("net", [SHAM]), brand("case", [MAMBA])
U_ABC = brand("abc", [Word("no more"), Word("tokens")])
def ledge(c, Y, w=None, a=1., x=-6.35):
    """A shelf board at height Y, with its name."""
    box(c, 0, Y, 16, .62, .04, "#8A5230"); rect(c, 0, Y + .29, 16, .06, "#F2C47E"); rect(c, 0, Y - .42, 16, .22, "#3A1A12", .28); w and w.draw(c, x, Y - .02, .80, a, left=True)
def kettle(c, x, y, k, t, level="#F2C15E", stir=1.):
    """A copper kettle of melted cheese on its feet; (x, y) is the middle of its rim."""
    with at(c, x, y, k):
        [line(c, [(s * 1.5, -2.3), (s * 1.75, -3.0)], .22, "#5E3420") for s in (-1, 1)]; g = cairo.LinearGradient(-2.6, 0, 2.6, 0); [g.add_color_stop_rgb(q, *rgb(o)) for q, o in ((0, "#8A4426"), (.3, "#F0A468"), (.55, "#C46A3C"), (1, "#6E3420"))]; c.set_source(g); c.new_path(); c.move_to(-2.5, 0); c.curve_to(-2.7, -1.9, -1.6, -2.6, 0, -2.6); c.curve_to(1.6, -2.6, 2.7, -1.9, 2.5, 0); c.close_path(); c.fill()
        c.save(); c.scale(1, .24); disc(c, 0, 0, 2.62, "#F3B27A"); disc(c, 0, 0, 2.40, level); [(c.new_path(), ink(c, "#FFF0C0", .7), c.set_line_width(.10), c.arc(0, 0, r, 1.6 * t + r, 1.6 * t + r + 2.4), c.stroke()) for r in (.7, 1.3, 1.9)]; c.restore()
        if stir > .01: X = 1.4 * np.cos(1.6 * t); Y = .30 * np.sin(1.6 * t); line(c, [(X, Y), (.5 * X + .3, 2.7)], .16, "#8A5230", stir)
        for i in range(5): q = (t * .3 + i / 5) % 1; disc(c, -1.4 + .7 * i + .2 * np.sin(2 * t + i), .3 + 2.0 * q, .16 + .3 * q, "#FFF3DC", .30 * (1 - q))
def paperlabel(c, ws, x, y, k=1., turn=0., a=1., tone="#FFF6DE", burn=0., gap=.72, pad=.55, fit=99.):
    """A paper label with a few lines. burn: how much of it the fire has eaten, from below."""
    if a < .01 or burn > .99: return
    W, H = max(w.w for w in ws) + 2 * pad, gap * len(ws) + .55; k = min(k, fit / W)
    with at(c, x, y, k, turn):
        if burn > 0: c.rectangle(-W, -H / 2 + H * burn + .06 * np.sin(20 * burn), 2 * W, 2 * H); c.clip()
        rect(c, .08, -.10, W, H, "#3A1A12", .35 * a); box(c, 0, 0, W, H, .07, mix(tone, "#8A4A20", .5 * burn), a); [w.draw(c, 0, ((len(ws) - 1) / 2 - i) * gap, a=a) for i, w in enumerate(ws)]; burn > 0 and line(c, [(-W / 2, -H / 2 + H * burn + .05), (W / 2, -H / 2 + H * burn + .05)], .10, "#FFA94A")
FORM0, FORM1 = Word("Impact Score", 60, "#6A3420"), Word("There are two choices:", 34, "#6A4A38", "MEDIUM")
FORM2 = [Word(x, 44, "#5A3A2A", "MEDIUM") for x in ("This work is different enough from", "typical submissions to potentially", "have a major impact on a subset", "of the NIPS community.")]; FORMA = [Word(x, 42) for x in ("This work is incremental", "and unlikely to have much impact")]; FORMB = [Word(x, 44, "#5A3A2A", "MEDIUM") for x in ("even though it may be technically", "correct and well executed.")]; TWO, ONE = Word("2", 60, "#6A3420"), Word("1", 60, "#6A3420")
def pencil(c, x, y, k=1., color="#D9743F"):
    with at(c, x, y, k): poly(c, [(0, 0), (.12, .30), (.30, .12)], "#F3D9A8"); poly(c, [(0, 0), (.05, .12), (.12, .05)], "#3A2420"); poly(c, [(.12, .30), (.30, .12), (1.55, 1.37), (1.37, 1.55)], color); poly(c, [(.12, .30), (.21, .21), (1.46, 1.46), (1.37, 1.55)], "#FFFFFF", .22)
def form(c, x, y, k=1., turn=0., t2=0., t1=0., hi=0., more=1., a=1., rest=1.):
    """The review form with its two boxes, 9 wide and 6.4 high. The layout is ours, the words are real. t2, t1: ticks. hi: marker on the famous line. more: how its sentence goes on."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y, k, turn):
        rect(c, .12, -.16, 11.6, 6.4, "#3A1A12", .38); box(c, 0, 0, 11.6, 6.4, .08, "#FFF8E4"); rect(c, 0, 3.0, 11.6, .4, "#E9A63F", .55); FORM0.draw(c, -5.2, 2.25, left=True); FORM1.draw(c, .2, 2.25, left=True)
        for Y, w, q in ((.95, TWO, t2), (-1.25, ONE, t1)): box(c, -4.75, Y, .82, .82, .08, "#FFFDF4", 1, "#8A5230", .06); w.draw(c, -3.75, Y); tick(c, -4.72, Y + .02, .75, q, "#5A3424", .17)
        [w.draw(c, -3.1, 1.50 - .56 * i, a=rest, left=True, k=min(1, 8.6 / max(q.w for q in FORM2))) for i, w in enumerate(FORM2)]
        for i, w in enumerate(FORMA): q = clip(2 * hi - i); z = min(1, 8.6 / max(q_.w for q_ in FORMA)); q > .01 and rect(c, -3.1 + w.w * z * q / 2, -.98 - .62 * i, w.w * z * q + .16, .60, "#F4CE74", .9); w.draw(c, -3.1, -.98 - .62 * i, z, left=True)
        [w.draw(c, -3.1, -2.22 - .58 * i, a=more, left=True, k=min(1, 8.6 / max(q.w for q in FORMB))) for i, w in enumerate(FORMB)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
SHOW = json.loads((DATA / "two_juries.json").read_text()); JARS = SHOW["show"]; TRAY = SHOW["tray"]
def grid(n, cols, w, y=0., h=None):
    """n places in rows of cols, w apart, the last row centred too."""
    rows = -(-n // cols); out = []
    for i in range(n): j = i // cols; m = min(cols, n - j * cols); out.append(((i % cols - (m - 1) / 2) * w, y - (j - (rows - 1) / 2) * (h or w)))
    return out
def _wall(c): fade(c, 0, 0, 19, 11, [(0, "#A8622F", 1), (.5, "#E2A95C", 1), (1, "#B06E38", 1)]); stones(c, -9.5, 9.5, -5.2, 5.2, np.random.default_rng(8), a=.40); glow(c, 0, .6, 8, "#FFE6A8", .55)
def wall(m, c, dim=0.):
    """Bare golden stone, for charts and shelves."""
    lay(m, c, toned(m, "wall", _wall)); glow(c, 5 * np.sin(.23 * m.time), 2.6, 5.5, "#FFF0C0", .25); dust(c, m.time, 24); dim > .01 and rect(c, 0, 0, 16, 9.4, "#3A1A14", dim)
def cloth(c, x, y, r, t, a=1.):
    """A cheese that's being kept back, under a linen cloth."""
    if a < .01: return
    with at(c, x, y): fillbez(c, [(-1.1 * r, -r), (-1.12 * r, .2 * r), (-.8 * r, 1.06 * r), (0, 1.06 * r), (.8 * r, 1.06 * r), (1.12 * r, .2 * r), (1.1 * r, -r), (.7 * r, -.90 * r), (.5 * r, -1.02 * r), (.3 * r, -r), (0, -.9 * r), (-.2 * r, -1.02 * r), (-.4 * r, -r), (-.7 * r, -.9 * r), (-.9 * r, -1.0 * r), (-1.1 * r, -r)], "#F6E8CC", a); [line(c, [(q * r, .8 * r * (1 - .5 * abs(q))), (1.25 * q * r + .02 * np.sin(t), -.9 * r)], .05, "#D9B98A", .7 * a) for q in (-.6, -.25, .2, .55)]
def hand(c, x, y, k, turn, sleeve="#F6E9CF", skin="#F0BE94"):
    """A forearm coming in, its fingers at (x, y)."""
    with at(c, x, y, k, turn): line(c, [(0, -1.5), (0, -4.5)], .85, sleeve); line(c, [(0, -.6), (0, -1.6)], .52, skin); disc(c, 0, -.45, .40, skin); [line(c, [(q, -.35), (q * 1.25, .12)], .19, skin) for q in (-.27, -.09, .09, .27)]
