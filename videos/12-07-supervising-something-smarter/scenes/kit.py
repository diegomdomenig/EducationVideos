"""Pieces shared by the scenes of 12.7. The clock, `Painted`, `Word`, the strokes and the heron come from 12.6's kit.

    valley, view        the valley with its bridge, morning, noon or evening; and from under an arch, the scaffolding, the water, the market
    plan, pbar, note    the builders' plan, the one ground for all bars and curves; its white bars and dark lettering
    rock, hundred       one stone; a close wall of exactly a hundred
    heron, full, pupil, tortoise, back, hammer      the people of the yard. The first heron wears mustard, the second plum, the pupil nothing
    chart               bad stones found against stones tapped, whole or walked in to the first tenth
    form                the paper that waits for a signature
White bars are shares. Red is only for bad stones and their marks. No blue: the river is green tea."""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE)]
from style import *
HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, DARK, LAMP, CREAM, NIGHT = "#E9DDD0", "#2A1C22", "#FFD36B", "#FBF1DC", "#33222C"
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
def tag(s="illustration"): return _under(words(s, 26, SOFT).move_to([-6.72, -3.66, 0], aligned_edge=LEFT))
def src(s, size=26): return _under(words(s, size, SOFT).move_to([6.72, -3.66 + .004 * (size - 26), 0], aligned_edge=RIGHT))
def big(s, x, y, size=64, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def plate(s, x, y, size=40, color=INK):
    h = size * .0215 + .30; y = clip(y, h / 2 - 3.86, 3.86 - h / 2)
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

STONE, OAK, ROSE, LEAF, APRI, MUST, SHADE, INKY = "#EBCF9E", "#8A5733", "#D9788A", "#7FA36B", "#F2A56B", "#D9A03A", "#4B3B58", "#3A2430"
def oval(c, x, y, rx, ry, color, a=1., turn=0.):
    if a > .004: c.save(); c.translate(x, y); c.rotate(turn); c.scale(rx, ry); disc(c, 0, 0, 1, color, a); c.restore()
def curve(c, p, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.new_path(); c.move_to(*p[0]); c.curve_to(*p[1], *p[2], *p[3]); c.stroke()
def arch(c, x, y, w, h):
    """The outline of a doorway standing at (x, y): straight sides and a round top."""
    r = w / 2; c.new_path(); c.move_to(x - r, y); c.line_to(x - r, y + h - r); c.arc_negative(x, y + h - r, r, PI, 0); c.line_to(x + r, y); c.close_path()
def fillarch(c, x, y, w, h, color, a=1.): arch(c, x, y, w, h); ink(c, color, a); c.fill()


# ---------------------------------------------------------------- the people of the valley
def heron(c, x, y, k=1., t=0., face=1, dip=0., hold=None, up=0., coat=MUST, shut=0., look=0., lit=0., say=0.):
    """The clerk from the waist up, standing at (x, y), about 3.3 high. dip: bent over its desk. up: its wing is raised. look: head turned up (1) or down (-1)."""
    q = lambda col: mix(col, "#FFD98A", .22 * lit)
    with at(c, x, y, k):
        c.save(); c.scale(face, 1); b = .025 * np.sin(1.7 * t); W_, G_, D_ = q("#EFE8DC"), q("#C9C2C0"), q("#4A4152")
        poly(c, [(-.95, 0), (-1.45, .35), (-1.0, .75)], D_); c.save(); c.rectangle(-3, 0, 6, 5); c.clip(); oval(c, -.05, .72 + b, .98, 1.06, G_); coat and oval(c, .12, .62 + b, .86, .98, q(coat)); poly(c, [(.30, 1.72 + b), (.88, 1.30 + b), (.52, .55 + b)], W_); c.restore()
        coat and [disc(c, .50 - .02 * i, .42 - .26 * i + b, .055, q("#6B4A1E")) for i in range(2)]; oval(c, -.45, .68 + b, .52, .82, q("#A9A2A8"), 1, .16)
        hx, hy = lerp(.42, 1.02, dip), lerp(3.02, 1.92, dip) + b; curve(c, [(.22, 1.35 + b), (lerp(1.05, 1.0, dip), 1.9 + b), (lerp(-.55, .15, dip), 2.35 + b), (hx, hy)], .40, W_); curve(c, [(.40, 1.35 + b), (lerp(1.12, 1.06, dip), 1.85 + b), (lerp(-.38, .3, dip), 2.3 + b), (hx + .06, hy - .1)], .05, D_, .5)
        with at(c, hx, hy, 1, .22 * look - .62 * dip):
            poly(c, [(.18, .16), (.18, -.10), (1.42, -.06 + .02 * say)], q("#E9A13B")); say > .02 and poly(c, [(.18, -.08), (.2, -.17), (1.2, -.12 - .22 * say)], q("#C27F27")); oval(c, 0, .02, .36, .27, W_); poly(c, [(.26, .20), (-.12, .31), (-1.02, .20), (-.28, .06)], D_)
            blink = shut if shut else (1. if (t * .23 + .3) % 1 < .025 else 0.); disc(c, .15, .06, .065, "#241820", 1 - blink); disc(c, .172, .082, .022, "#FFFFFF", 1 - blink); blink > .5 and line(c, [(.07, .05), (.22, .05)], .035, "#241820")
        if hold or up > .01:
            ex, ey = lerp(1.35, 1.25, up), lerp(.30, 1.72, up) + b; curve(c, [(-.25, 1.15 + b), (.05, .45 + b), (.7, .2 + b + .5 * up), (ex, ey)], .34, q("#A9A2A8"))
            if hold == "quill": tw = .06 * np.sin(9 * t); poly(c, [(ex - .02, ey - .30), (ex + .12 + tw, ey + .30), (ex + .72 + tw, ey + 1.05), (ex + .30 + tw, ey + .88)], q("#FFFDF5")); line(c, [(ex - .02, ey - .30), (ex + .55 + tw, ey + .92)], .03, D_)
            if hold == "stamp": box(c, ex + .10, ey + .22, .20, .42, .08, q("#7A3E3A")); disc(c, ex + .10, ey + .46, .15, q("#7A3E3A")); box(c, ex + .10, ey - .04, .62, .18, .05, q("#4B2A2C"))
        c.restore()
def back(c, x, y, k, coat, hair, t, side=1, reach=0., hat=None, tilt=0., lit=0.):
    """A visitor from behind, middle of the shoulders at (x, y). reach: an arm goes out to that side."""
    q = lambda col: mix(col, "#FFD98A", .25 * lit)
    with at(c, x, y + .02 * np.sin(1.5 * t + x), k, .010 * np.sin(1.1 * t + 2 * x)):
        if reach > .01: line(c, [(side * .55, -.55), (side * lerp(.7, 1.25, reach), lerp(-1.2, -.55, reach)), (side * lerp(.7, 2.0, reach), lerp(-1.6, -.10, reach))], .42, q(mix(coat, "#000000", .12))); disc(c, side * lerp(.7, 2.2, reach), lerp(-1.6, .0, reach), .19, q("#D9A98A"))
        ink(c, q(coat)); c.move_to(-1.15, -3.8); c.curve_to(-1.15, -1.2, -1.0, -.1, -.35, .10); c.line_to(.35, .10); c.curve_to(1.0, -.1, 1.15, -1.2, 1.15, -3.8); c.close_path(); c.fill(); line(c, [(0, -.1), (0, -3.6)], .03, mix(coat, "#000000", .25)); box(c, 0, -1.75, 1.55, .2, .08, mix(coat, "#000000", .22))
        with at(c, 0, .1, 1, tilt): box(c, 0, .12, .40, .4, .1, q("#D9A98A")); oval(c, 0, .68, .48, .54, q(hair)); hat and (oval(c, 0, .82, .86, .15, q(hat)), box(c, 0, 1.06, .92, .46, .2, q(hat)))
        box(c, 0, .08, .98, .26, .12, q(mix(coat, "#FFFFFF", .15)))
def bar(c, x, y, h, w=1.5, a=1., edge=None, glow_=.35):
    """A white bar standing at y. Its height is worked out by whoever calls."""
    if a < .01: return
    h = max(h, .035); glow(c, x, y + h / 2, .9 + h * .6, "#FFFFFF", glow_ * a); rect(c, x + .07, y + h / 2 - .02, w, h, "#2A1820", .28 * a); rect(c, x, y + h / 2, w, h, "#FFFFFF", a); c.set_source_rgba(0, 0, 0, 0); edge and (ink(c, edge, a), c.set_line_width(.09), c.rectangle(x - w / 2, y, w, h), c.stroke())
def sign(c, w, x, y, a=1., k=1., color=None, solid=.92, room=99.):
    """Large words on a dark plate that fits them."""
    if a > .01: k = min(k, room / w.w); box(c, x, y, w.w * k + .55 * k + .12, w.cap * k + .52 * k + .1, .16, NIGHT, solid * a); w.draw(c, x, y, k, a, color)
def paper(c, x, y, w, h, k=1., a=1., turn=0., tone=CREAM):
    if a > .01:
        with at(c, x, y, k, turn): rect(c, .12, -.14, w, h, "#1A0C10", .35 * a); rect(c, 0, 0, w, h, tone, a); fade(c, 0, 0, w, h, [(0, "#FFFFFF", .16 * a), (1, "#B98F5C", .14 * a)])
def squiggle(c, x, y, w, seed=0, a=1., color="#8B7A72", grow=1., lw=.05):
    """A line of the clerk's handwriting that nobody has to read."""
    xs = np.linspace(0, w * grow, max(4, int(46 * w / 4 * max(grow, .05)))); line(c, [(x + u, y + .07 * np.sin(9.5 * u + seed) * (.6 + .4 * np.sin(3.1 * u + 2 * seed))) for u in xs], lw, color, a)
class Cam:
    """with Cam(c, x, y, z): the view moves so that (x, y) is in the middle, z times as large."""
    def __init__(self, c, x=0., y=0., z=1.): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def rise(v, full, i=0): return full * ease(0, 1, v - i)
def plate2(a, b, x, y, size=38, color=INK):
    """Two short lines on one plate."""
    h = size * .0415 + .34; y = clip(y, h / 2 - 3.86, 3.86 - h / 2)
    g = VGroup(label(a, x, y + .010 * size - .0036 * size, size, color, "BOLD"), label(b, x, y - .010 * size - .0036 * size, size, color, "BOLD")); return VGroup(RoundedRectangle(width=g.width + .6, height=size * .0415 + .34, corner_radius=.16, stroke_width=0, fill_color=NIGHT, fill_opacity=.90).move_to([x, y, 0]), g).set_z_index(22)
def title(self, a, b=None, size=100):
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); return g
PLUM = "#8E5A8C"
def full(c, x, y, k=1., t=0., face=1, step=0., **pose):
    """A heron from head to foot, its feet at (x, y). About 4.7 high at k = 1."""
    with at(c, x, y, k):
        for i in (0, 1):
            sw = .28 * np.sin(step + PI * i) * (step != 0); fx = face * (-.12 + .34 * i); line(c, [(fx, 1.5), (fx + face * (.10 + sw * .5), .75), (fx + face * sw, .04)], .085, "#C98A3E"); line(c, [(fx + face * sw - .18, .02), (fx + face * (sw + .02) + .22, .02)], .07, "#C98A3E")
        co = pose.get("coat", MUST); oval(c, -.05 * face, 1.45, .92, .42, "#C9C2C0"); co and oval(c, .12 * face, 1.42, .84, .36, co); heron(c, 0, 1.42, 1, t, face, **pose)
def pupil(c, x, y, k=.62, t=0., face=1, **pose):
    """The young heron: no waistcoat, a tuft of down and a satchel."""
    full(c, x, y, k, t, face, coat=None, **pose)
    with at(c, x, y, k): line(c, [(-.5 * face, 2.75), (.55 * face, 1.75)], .09, "#7A4A2A"); box(c, .62 * face, 1.52, .72, .56, .10, "#A9663A", 1, "#7A4A2A", .05); line(c, [(.32 * face, 1.62), (.92 * face, 1.62)], .05, "#7A4A2A")
def tortoise(c, x, y, k=1., t=0., face=1, walk=0., chalk=1., look=0.):
    """The older, simpler model, its feet at (x, y): about 3.4 wide and 1.9 high. walk: how far it has walked, which moves its legs."""
    with at(c, x, y, k):
        c.save(); c.scale(face, 1); b = .02 * np.sin(1.6 * t) + .03 * abs(np.sin(walk * 3)); sk, dk = "#A9B46E", "#7E8A4C"
        for i, px in enumerate((-.85, -.35, .45, .92)): sw = .20 * np.sin(walk * 3 + (0, PI, PI * .5, PI * 1.5)[i]) * (walk != 0); line(c, [(px, .55), (px + sw, .16)], .36, dk if i in (1, 2) else sk); oval(c, px + sw + .05, .10, .24, .12, dk if i in (1, 2) else sk)
        poly(c, [(-1.35, .55), (-1.85, .38), (-1.3, .38)], sk); hy = 1.18 + b + .10 * look; line(c, [(1.05, .72 + b), (1.45, 1.0 + b), (1.62, hy)], .36, sk); oval(c, 1.78, hy + .08, .42, .32, sk)
        c.save(); c.rectangle(-3, .42 + b, 6, 4); c.clip(); oval(c, 0, .55 + b, 1.42, 1.32, "#8A5F38"); oval(c, 0, .60 + b, 1.30, 1.18, "#B98446")
        for ax, ay, r in ((0, 1.22, .42), (-.72, .92, .34), (.72, .92, .34), (-.36, .60, .30), (.36, .60, .30), (-1.08, .52, .24), (1.08, .52, .24)): poly(c, [(ax + r * np.cos(u), ay + b + r * .86 * np.sin(u)) for u in np.arange(6) * PI / 3], "#D9A85E"); poly(c, [(ax + r * .72 * np.cos(u), ay + .02 + b + r * .62 * np.sin(u)) for u in np.arange(6) * PI / 3], "#C4904C")
        c.restore(); box(c, 0, .46 + b, 2.78, .17, .08, "#7A5230")
        blink = (t * .19 + .4) % 1 < .025; disc(c, 1.90, hy + .16, .06, "#241820", 1 - blink); c.new_path(); c.arc(1.92, hy + .08, .16, PI, 2 * PI); c.close_path(); ink(c, "#FFFFFF", .55); c.fill_preserve(); ink(c, "#6B4A1E"); c.set_line_width(.04); c.stroke(); line(c, [(1.76, hy + .10), (1.45, hy + .22)], .035, "#6B4A1E"); curve(c, [(1.98, hy - .10), (2.06, hy - .13), (2.12, hy - .10), (2.18, hy - .06)], .04, "#5E6A38")
        chalk > .01 and line(c, [(2.08, hy - .10), (2.42, hy + .06)], .11, "#FFFDF5", chalk); c.restore()
def person(c, x, y, k=1., t=0., i=0, nod=0., face=1, low=-1.2):
    """One of the villagers, from the chest up, seen from the side they look to."""
    sk = ["#E3B490", "#C98F68", "#F0C8A6", "#A86F4C"][i % 4]; co = [ROSE, LEAF, APRI, "#8A6AA0", MUST, "#5E9080", "#B5524A"][(3 * i) % 7]; ha = ["#5A3A2C", "#2F2024", "#C98A2E", "#8B8480", "#7A3E2A"][(2 * i) % 5]
    with at(c, x, y + .02 * np.sin(1.6 * t + i), k):
        c.save(); c.scale(face, 1); c.new_path(); c.move_to(-.85, low); c.curve_to(-.85, .1, -.55, .45, 0, .48); c.curve_to(.55, .45, .85, .1, .85, low); c.close_path(); ink(c, co); c.fill()
        with at(c, .02, .62, 1, -.24 * nod): box(c, 0, -.05, .26, .35, .1, sk); oval(c, .04, .42, .38, .44, sk); c.save(); c.new_path(); c.arc(-.02, .50, .46, .55 + (i % 3) * .1, PI + .35); c.close_path(); ink(c, ha); c.fill(); c.restore(); disc(c, .26, .44, .04, "#241820"); curve(c, [(.18, .20), (.25, .15), (.31, .16), (.35, .22)], .035, "#7A3E3A"); i % 4 == 1 and (oval(c, 0, .74, .60, .10, "#8A5733"), box(c, 0, .88, .60, .32, .14, "#8A5733"))
        c.restore()
def hand(c, x, y, k=1., turn=0., skin="#D9A98A", sleeve="#5E7F62"):
    """Your own hand and sleeve, coming up from below."""
    with at(c, x, y, k, turn): box(c, 0, -2.5, 1.05, 3.6, .25, sleeve); box(c, 0, -.80, 1.18, .32, .14, mix(sleeve, "#FFFFFF", .25)); box(c, 0, -.10, .92, 1.15, .36, skin); [line(c, [(-.30 + .20 * i, .25), (-.32 + .21 * i, .62 + .10 * (i in (1, 2)))], .19, mix(skin, "#7A4A3A", .05 * i)) for i in range(4)]; line(c, [(.40, -.20), (.62, .22)], .22, skin)
def hammer(c, x, y, k=1., turn=0., sleeve="#5E7F62"):
    """The small hammer in your hand. (x, y) is where its face meets the stone; it comes in from the lower right."""
    with at(c, x, y, k, turn): line(c, [(.30, 0), (1.75, -1.25)], .16, "#8A5733"); line(c, [(.34, .02), (1.72, -1.18)], .04, "#C48A55"); c.save(); c.translate(.30, .02); c.rotate(-.70); box(c, 0, 0, .40, .95, .07, "#6E6470"); box(c, -.02, .36, .46, .20, .05, "#8E8490"); c.restore(); line(c, [(1.8, -1.3), (8.0, -6.7)], .95, sleeve); disc(c, 1.75, -1.22, .40, "#D9A98A"); [line(c, [(1.45 + .16 * i, -1.32 + .14 * i), (1.70 + .16 * i, -1.02 + .10 * i)], .17, "#E3B898") for i in range(3)]
def ring(c, x, y, g, r=1.6, color="#FFFFFF"):
    """What a tap sounds like. g runs from 0 to 1."""
    if 0 < g < 1: [(ink(c, color, .85 * (1 - g) ** 1.3), c.set_line_width(.10 * (1 - g) + .02), c.new_path(), c.arc(x, y, max(.01, r * (g - .16 * i)), 0, 7), c.stroke()) for i in range(3) if g > .16 * i]


# ---------------------------------------------------------------- stones
R_ = np.random.default_rng(27).random((900, 8))
def rock(c, x, y, w, h, i=0, red=False, vein=0., a=1., lit=0., turn=0., ghost=0.):
    """One dressed stone round (x, y). vein: how clearly its dark vein shows."""
    if a < .01: return
    u = R_[i % 900]; base = mix("#C46A55", "#D9836A", u[0]) if red else mix("#E3C08A", "#F3DDB0", u[0]); base = mix(base, "#FFFFFF", .35 * lit)
    with at(c, x, y, 1, turn): r = .13 * min(w, h); box(c, .03, -.045, w, h, r, "#5E3820", .55 * a); box(c, 0, 0, w, h, r, base, a); rect(c, 0, h * .40, w * .88, h * .07, "#FFFFFF", .30 * a); rect(c, 0, -h * .42, w * .90, h * .08, "#7A4A2A", .22 * a); [disc(c, (u[2 + j] - .5) * w * .7, (u[4 + j] - .5) * h * .55, .035 * min(w, h), "#7A4A2A", .30 * a) for j in range(2)]; vein > .01 and line(c, crack(i, w, h), .085 * min(w, h), "#3A1C24", vein * a)
def crack(i, w, h): u = R_[(i + 311) % 900]; return [((-.42 + .84 * s) * w, ((-1) ** int(u[7] * 2) * (-.34 + .68 * s) + .16 * (u[j] - .5) * (0 < j < 5)) * h) for j, s in enumerate(np.linspace(0, 1, 6))]
def wrong(c, x, y, r, a=1., fill="#E23F50", cross="#FFFFFF"):
    """The mark of a mistake."""
    a > .01 and (disc(c, x, y, r, cross, a), disc(c, x, y, r * .84, fill, a), [line(c, [(x - s * r * .36, y - r * .36), (x + s * r * .36, y + r * .36)], r * .24, cross, a) for s in (-1, 1)])
def chalk(c, x, y, r, a=1., g=1.):
    """A ring of chalk round a stone."""
    a > .01 and line(c, [(x + r * 1.25 * np.cos(u) * (1 + .03 * np.sin(5 * u)), y + r * .72 * np.sin(u)) for u in np.linspace(.6, .6 + 6.6 * max(g, .02), 40)], .075, "#FFFFFF", a)
HW, HH = 1.46, .64
def hplace(i): r, k = divmod(i, 10); return (k - 4.5) * HW + (.30 if r % 2 else -.30), 3.42 - r * HH
def _hundred(c):
    rect(c, 0, 0, 17, 10, "#A9794A")
    for r in range(11):
        for k in range(-1, 11): i = 10 * r + k; x, y = (k - 4.5) * HW + (.30 if r % 2 else -.30), 3.42 - r * HH; r < 10 and rock(c, x, y, HW - .05, HH - .05, i + 60)
def plank(c, y=-3.15):
    """The scaffolding that one walks on in front of the wall."""
    rect(c, 0, y - .16, 17, .32, "#8A5733"); rect(c, 0, y - .02, 17, .06, "#D9A566"); [line(c, [(x, y - .1), (x, -5)], .16, "#7A4A2A") for x in (-6, -2, 2, 6)]; [line(c, [(x, y - .3), (x + 4, -4.4)], .07, "#9A6640") for x in (-6, -2, 2)]
def hundred(m, c, bad=(), show=0., marks={}, tint=0.):
    """A hundred stones, close. bad: which are bad; show: how clearly we are told. marks: {stone: how far its chalk ring is drawn}."""
    lay(m, c, still(m, "hundred", _hundred, 1.12))
    for i in bad: x, y = hplace(i); show > .01 and rock(c, x, y, HW - .05, HH - .05, i + 60, True, 1, show)
    for i, g in marks.items(): x, y = hplace(i); g > .01 and chalk(c, x, y, .50, 1, g)
    tint > .01 and rect(c, 0, 0, 17, 10, "#3A2438", tint)


# ---------------------------------------------------------------- the valley
ARCH = ((-4.95, 1.98), (0., 2.12), (4.95, 1.98)); DECK, SPRING, FOOT = .62, -1.95, -2.75
SKY = [("#F6C9A0", "#FFF0CC", "#FFE9B0"), ("#BFDCC0", "#F8F0CE", "#FFFBE6"), ("#A9668A", "#FBC078", "#FFDF9A")]
def _span(c, pad=0.):
    """The outline of the bridge without its arches."""
    c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-9, FOOT, 18, DECK - FOOT)
    for x, r in ARCH: r -= pad; c.new_sub_path(); c.move_to(x - r, FOOT); c.line_to(x - r, SPRING); c.arc_negative(x, SPRING, r, PI, 0); c.line_to(x + r, FOOT); c.close_path()
def _bridge(c, hour=0):
    tone = lambda k: mix(k, ("#FFE6BE", "#FFFFFF", "#F09A6A")[hour], (.10, .10, .24)[hour]); r = np.random.default_rng(12)
    c.save(); c.translate(.10, -.02); _span(c, .22); ink(c, "#8C5E3C"); c.fill(); c.restore()        # the shaded inside of the arches
    c.save(); _span(c); c.clip(); rect(c, 0, -1, 18, 4, tone("#A9794A"))
    for i in range(13):
        for j in range(28): box(c, -8.8 + .66 * j + .33 * (i % 2), DECK - .14 - .275 * i, .63, .25, .04, tone(mix("#DDB679", "#F5E0B4", r.random())))
    c.restore()
    for x, R in ARCH:
        n = 21
        for i in range(n): a0, a1 = PI * (i + .06) / n, PI * (i + .94) / n; poly(c, [(x + q * np.cos(u), SPRING + q * np.sin(u)) for q, u in ((R, a0), (R + .34, a0), (R + .34, a1), (R, a1))], tone(mix("#F7E6C0", "#D9A96C", .7 * r.random())))
    rect(c, 0, DECK + .06, 18, .20, tone("#F7E6C0")); rect(c, 0, DECK - .07, 18, .06, "#7A4A2A", .5)
    for j in range(37): box(c, -9 + .5 * j, DECK + .32, .30, .34, .04, tone(mix("#DDB679", "#F0D6A2", r.random())))
    rect(c, 0, DECK + .52, 18, .14, tone("#F7E6C0"))
    for x in (-2.42, 2.42): poly(c, [(x - .62, FOOT - .28), (x + .62, FOOT - .28), (x + .44, FOOT + .72), (x - .44, FOOT + .72)], tone("#D2A468")); rect(c, x, FOOT + .74, 1.0, .12, tone("#F7E6C0"))
def _valley(c, hour=0, bridge=True):
    a, b, sun = SKY[hour]; fade(c, 0, 1.5, 17, 7, [(0, a, 1), (1, b, 1)]); sx, sy = ((-4.6, 2.9), (3.6, 3.7), (4.9, 1.75))[hour]; glow(c, sx, sy, 5.2, sun, .95); disc(c, sx, sy, .52, "#FFFDF0", .95); r = np.random.default_rng(8)
    cols = (("#DDBE9A", "#B9C08C", "#94AE72"), ("#BCD2A8", "#9CC084", "#7FAF68"), ("#B87A84", "#A8806A", "#8A8A58"))[hour]
    for j, (y0, am) in enumerate(((1.75, .75), (1.05, .60), (.35, .42))):
        xs = np.linspace(-9, 9, 120); ys = y0 + am * (.6 * np.sin(.55 * xs + 2.1 * j) + .4 * np.sin(1.25 * xs + 1.3 * j)); poly(c, [*zip(xs, ys), (9, -4.6), (-9, -4.6)], cols[j]); line(c, list(zip(xs, ys)), .05, mix(cols[j], "#FFFFFF", .35), .6)
        if j:
            for _ in range(26): x = r.uniform(-8, 8); y = np.interp(x, xs, ys) - r.uniform(.05, .5); s = r.uniform(.10, .19) * (1 + .5 * j); oval(c, x, y + s, s * .8, s * 1.25, mix(cols[j], "#3E5A34", .35 + .2 * r.random())); oval(c, x - s * .2, y + s * 1.3, s * .4, s * .7, mix(cols[j], "#FFF3C0", .25))
    for x, y in ((-6.3, 1.18), (-5.8, 1.10), (6.0, 1.15), (6.55, 1.22), (1.1, .98)): rect(c, x, y, .42, .34, "#F7E3BC"); poly(c, [(x - .28, y + .16), (x + .28, y + .16), (x, y + .44)], "#C4685A"); rect(c, x, y - .06, .09, .16, "#7A4A2A")
    w = (("#A8BE8E", "#6F9270"), ("#A9C99A", "#6FA07A"), ("#C99A72", "#6E7A62"))[hour]; fade(c, 0, -3.35, 17, 2.3, [(0, w[0], 1), (1, w[1], 1)])
    if bridge: _bridge(c, hour); c.save(); c.rectangle(-9, -5, 18, 5 + FOOT - .20); c.clip(); c.save(); c.translate(0, 2 * FOOT - .4); c.scale(1, -1); _span(c); ink(c, "#8C6A44", .30); c.fill(); c.restore(); c.restore()
def cloud(c, x, y, k, a=.8): [oval(c, x + k * u, y + k * v, k * p, k * q, "#FFFDF4", a) for u, v, p, q in ((0, 0, 1.0, .28), (-.35, .18, .42, .30), (.25, .24, .50, .36), (.62, .08, .4, .22))]
def scaffold(c, x0, x1, y0=FOOT, y1=1.9, a=1.):
    xs = np.arange(x0, x1 + .01, (x1 - x0) / max(1, round((x1 - x0) / 1.1))); [line(c, [(x, y0), (x, y1)], .08, "#8A5733", a) for x in xs]; [(rect(c, (x0 + x1) / 2, y, x1 - x0 + .4, .10, "#B57B4C", a), rect(c, (x0 + x1) / 2, y + .05, x1 - x0 + .4, .03, "#F0C68E", a)) for y in np.arange(y0 + .9, y1 + .1, 1.15)]; [line(c, [(xs[i], y0 + .2), (xs[i + 1], y0 + 1.9)], .045, "#8A5733", .7 * a) for i in range(len(xs) - 1)]
def awning(c, x, y, w, t, color=ROSE): n = 8; sw = .03 * np.sin(1.4 * t + x); [line(c, [(x + s * w * .46, y - 1.1), (x + s * w * .46, y)], .06, "#8A5733") for s in (-1, 1)]; [poly(c, [(x - w / 2 + j * w / n, y + .28), (x - w / 2 + (j + 1) * w / n, y + .28), (x - w / 2 + (j + 1.2) * w / n - .1 * w / n, y - .10 + sw), (x - w / 2 + (j - .2) * w / n + .1 * w / n, y - .10 + sw)], color if j % 2 == 0 else CREAM) for j in range(n)]
def valley(m, c, hour=0, bridge=True, busy=1.):
    """The valley: hills, river, and the bridge that somebody else designed."""
    t = m.time; lay(m, c, still(m, f"valley{hour}{bridge}", lambda c: _valley(c, hour, bridge), 1.2)); [cloud(c, (x + .10 * t + 9) % 18 - 9, y, k, .55) for x, y, k in ((-6, 3.15, .9), (1.5, 3.5, 1.15), (6.2, 2.65, .7))]
    for i in range(34): u = R_[i]; x = (u[0] * 17 + .22 * t * (.5 + u[1])) % 17 - 8.5; y = -2.98 - 1.3 * u[2]; line(c, [(x, y), (x + .35 + .6 * u[3], y)], .035, "#FFFBE0", .50 * (.5 + .5 * np.sin(1.6 * t + 9 * u[4])))
    if bridge and busy > .01:
        scaffold(c, 2.95, 6.9, FOOT, 1.75, busy); awning(c, -5.9, 1.95, 1.7, t, ROSE); awning(c, -3.9, 1.95, 1.6, t, LEAF)
        for i, (x, s) in enumerate(((-5.4, .25), (-1.6, .35), (1.3, -.3), (4.1, .2))): xx = x + 1.1 * np.sin(s * t + i); person(c, xx, 1.28, .30, t, i, 0, 1 if np.cos(s * t + i) * s > 0 else -1)
        yy = 1.9 + .5 * np.sin(.5 * t); line(c, [(5.0, 3.4), (5.0, yy)], .04, "#5E3820"); line(c, [(3.6, 1.7), (3.6, 3.4), (5.3, 3.4)], .10, "#8A5733"); rock(c, 5.0, yy - .2, .62, .36, 7)
    [line(c, [(x - .16, y + .06 * np.sin(6 * t + i)), (x, y - .03), (x + .16, y + .06 * np.sin(6 * t + i))], .04, "#5A3A3A", .8) for i in range(3) for x, y in (((1.1 * t + 3 * i) % 18 - 9, 2.6 + .25 * i),)]
def grass(c, y=-2.9, hour=0, t=0.):
    """The near bank, for somebody to stand on."""
    xs = np.linspace(-9, 9, 60); g = ("#8FAE62", "#7FB062", "#7E7A48")[hour]; ys = y + .10 * np.sin(1.1 * xs) + .06 * np.sin(2.7 * xs); poly(c, [*zip(xs, ys), (9, -6), (-9, -6)], g); poly(c, [*zip(xs, ys - .45), (9, -6), (-9, -6)], mix(g, "#3E5A34", .22)); [line(c, [(x, y0 - .05), (x + .06 * np.sin(1.5 * t + x), y0 + .20)], .035, mix(g, "#FFF3C0", .30)) for x, y0 in zip(xs[::1] + .1, ys)]; [disc(c, -8.5 + 17 * R_[i][0], y - .3 - .8 * R_[i][1], .06, ["#FFF3D0", ROSE, APRI][i % 3]) for i in range(30)]
def _ring(rx, ry, cy, n=60): return [(rx * np.cos(u), cy + ry * np.sin(u)) for u in np.linspace(0, PI, n)]
def _vault(c, hour):
    """From beneath an arch: the vault round the edges, the bright valley in the middle."""
    with Cam(c, 0, .75, 1.22): _valley(c, hour, False)
    r = np.random.default_rng(21); tone = lambda k: mix(k, "#F09A6A" if hour == 2 else "#FFE6BE", .22); O, I = (7.0, 5.35, -1.5), (5.75, 4.75, -1.5)
    c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-9, -6, 18, 12); q = _ring(*I); c.move_to(q[0][0], -6); [c.line_to(*k) for k in q]; c.line_to(q[-1][0], -6); c.close_path(); c.clip()
    rect(c, 0, 0, 18, 12, tone("#8C5E3C")); n = 23
    for i in range(n):
        a0, a1 = PI * (i + .05) / n, PI * (i + .95) / n
        for k0, k1 in ((0, .46), (.5, 1)): f = lambda k, u: (lerp(I[0], O[0], k) * np.cos(u), I[2] + lerp(I[1], O[1], k) * np.sin(u)); poly(c, [f(k0, a0), f(k1, a0), f(k1, a1), f(k0, a1)], tone(mix("#C9965E" if k0 == 0 else "#E4C08A", "#F2DDB0", .5 * r.random())))
    for sx in (-1, 1):
        for i in range(9): y = I[2] - .28 - .56 * i; [box(c, sx * x, y, .60, .52, .04, tone(mix(k, "#F2DDB0", .5 * r.random()))) for x, k in ((6.07, "#C9965E"), (6.70, "#E4C08A"), (7.33, "#E4C08A"))]
    c.restore(); q = _ring(*I); line(c, [(I[0], -6), *q, (-I[0], -6)], .09, "#FFF0CC", .85)
def _deck(c, hour):
    """From the scaffolding: the bridge runs off into the valley, and the river lies far below."""
    a, b, sun = SKY[hour]; fade(c, 0, 2.6, 17, 4, [(0, a, 1), (1, b, 1)]); glow(c, -4.4, 2.7, 4.2, sun, .9); disc(c, -4.4, 2.7, .45, "#FFFDF0", .95); r = np.random.default_rng(5); g = (("#C6C08A", "#9DB274", "#7F9F62"), ("#A9CC92", "#86B66E", "#6BA158"), ("#A98268", "#94804F", "#7A7A48"))[hour]
    for j, y0 in enumerate((1.45, 1.05)): xs = np.linspace(-9, 9, 100); poly(c, [*zip(xs, y0 + .35 * np.sin(.7 * xs + 2 * j) + .12 * np.sin(1.9 * xs)), (9, -5), (-9, -5)], mix(g[j], SKY[hour][1], .35 - .2 * j))
    rect(c, 0, -2.2, 18, 5.6, g[1])
    for i in range(26): x, y = r.uniform(-8, 8), r.uniform(-2.4, .45); k = lerp(.35, 1.5, (.5 - y) / 3); poly(c, [(x - 1.1 * k, y), (x + .5 * k, y + .16 * k), (x + 1.2 * k, y - .10 * k), (x - .4 * k, y - .30 * k)], mix(g[r.integers(3)], ["#F3DE9A", "#D9C06A", "#FFFFFF"][i % 3], .30))
    w = ("#B9CBA0", "#B4D3A8", "#D3A680")[hour]; u = np.linspace(0, 1, 60); cx = -1.6 + 3.2 * np.sin(4.6 * u + .5) * u ** .8; wd = .06 + 1.25 * u ** 1.6; y = .55 - 3.6 * u; poly(c, [*zip(cx - wd, y), *zip((cx + wd)[::-1], y[::-1])], w); line(c, list(zip(cx - wd, y)), .05, "#FFFBE0", .5)
    for i in range(24): x, y0 = r.uniform(-7.5, 2.5), r.uniform(-2.2, .5); k = lerp(.10, .34, (.5 - y0) / 3); oval(c, x, y0 + k, k * .8, k * 1.2, mix(g[2], "#3E5A34", .4)); oval(c, x - .2 * k, y0 + 1.3 * k, k * .35, k * .6, mix(g[2], "#FFF3C0", .3))
    for i in range(9): x, y0 = r.uniform(-7, 0), r.uniform(-1.0, .5); k = lerp(.4, 1.1, (.5 - y0) / 1.6); rect(c, x, y0, .40 * k, .30 * k, "#F7E3BC"); poly(c, [(x - .27 * k, y0 + .15 * k), (x + .27 * k, y0 + .15 * k), (x, y0 + .40 * k)], "#C4685A")
    P = lambda z, h: (.6 + 7.4 * z, lerp(1.10 - 3.9 * z, 1.10 + 1.55 * z, h)); tone = lambda k: mix(k, "#F09A6A" if hour == 2 else "#FFE6BE", .16); poly(c, [P(0, 1), P(1.05, 1), P(1.05, 0), P(0, 0)], tone("#DDB679"))
    zs = .04 * 1.16 ** np.arange(24)
    for j in range(14):
        for i in range(len(zs) - 1): h0, h1 = j / 14 + .006, (j + 1) / 14 - .006; o = .5 * (j % 2); z0, z1 = zs[i] * 1.16 ** o * 1.012, zs[i] * 1.16 ** (o + 1); poly(c, [P(z0, h1), P(z1, h1), P(z1, h0), P(z0, h0)], tone(mix("#D2A468", "#F5E0B4", r.random())))
    for z0, z1 in ((.60, .90), (.37, .54), (.225, .33), (.135, .20)):
        u = np.linspace(0, 1, 30); q = [P(lerp(z0, z1, t), .74 * np.sin(PI * t) ** .55) for t in u]; poly(c, q + [P(z1, -.02), P(z0, -.02)], tone("#8C5E3C")); q = [P(lerp(z0 + .13 * (z1 - z0), z1, t), .69 * np.sin(PI * t) ** .55) for t in u]; poly(c, q + [P(z1, -.02), P(z0 + .13 * (z1 - z0), -.02)], g[1])
    poly(c, [P(0, 1.0), P(1.05, 1.0), P(1.05, 1.05), P(0, 1.05)], tone("#F7E6C0"))
    rect(c, 0, -3.75, 18, 2.2, "#B57B4C"); [poly(c, [(x * .86, -2.68), (x * .86 + .05, -2.68), (x * 1.25 + .09, -5), (x * 1.25, -5)], "#7A4A2A", .6) for x in np.arange(-9, 9.1, 1.05)]; rect(c, 0, -2.70, 18, .14, "#F0C68E"); rect(c, 0, -2.83, 18, .10, "#7A4A2A", .5)
    for x in (-6.75, 6.75): rect(c, x, 0, .26, 9, "#8A5733"); rect(c, x - .06, 0, .05, 9, "#C48A55")
    rect(c, 0, -1.25, 13.6, .13, "#A9713F"); rect(c, 0, -1.20, 13.6, .03, "#F0C68E"); [rect(c, x, -1.95, .11, 1.5, "#A9713F") for x in (-3.4, 0, 3.4)]
def _water(c, hour):
    """Low down by the river: one pier rises out of the water, and the arch goes over our heads."""
    with Cam(c, 1.5, -.55, 1.12): _valley(c, hour, False)
    w = (("#B8CC9C", "#7D9E78"), ("#B2D2A2", "#6FA07A"), ("#E0A87C", "#7B7D64"))[hour]; fade(c, 0, -2.6, 18, 3.6, [(0, w[0], 1), (1, w[1], 1)]); r = np.random.default_rng(31); tone = lambda k: mix(k, "#F09A6A" if hour == 2 else "#FFE6BE", .18)
    def shape(pad=0.):
        c.new_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.rectangle(-9, -1.35, 18, 7)
        for x, rx in ((-2.35, 6.0), (10.9, 4.2)): rx -= pad; q = [(x + rx * np.cos(u), -.9 + (rx / 6.0 * 4.35 if x < 0 else 3.6) * np.sin(u)) for u in np.linspace(0, PI, 60)]; c.new_sub_path(); c.move_to(x + rx, -1.35); [c.line_to(*k) for k in q]; c.line_to(x - rx, -1.35); c.close_path()
    shape(.42); ink(c, tone("#94643E")); c.fill(); c.save(); shape(); c.clip(); rect(c, 0, 0, 18, 12, tone("#A9794A")); [box(c, -8.8 + 1.02 * j + .5 * (i % 2), 4.2 - .50 * i, .97, .45, .05, tone(mix("#DDB679", "#F5E0B4", r.random()))) for i in range(13) for j in range(19)]; c.restore()
    for i in range(25): a0, a1 = PI * (i + .05) / 25, PI * (i + .95) / 25; poly(c, [(-2.35 + (6.0 + q) * np.cos(u), -.9 + (4.35 + q) * np.sin(u)) for q, u in ((0, a0), (.52, a0), (.52, a1), (0, a1))], tone(mix("#F7E6C0", "#D9A96C", .7 * r.random())))
    poly(c, [(3.35, -1.95), (7.0, -1.95), (6.8, -1.05), (3.55, -1.05)], tone("#D2A468")); rect(c, 5.18, -1.02, 3.5, .16, tone("#F7E6C0")); fade(c, 5.18, -2.75, 3.5, 1.6, [(0, "#8C6A44", .45), (1, "#8C6A44", 0)])
def reeds(c, t):
    for i in range(16): u = R_[i + 40]; x = -7.1 + 1.6 * u[0] if i < 9 else 6.0 + 1.1 * u[0]; h = 1.0 + 1.1 * u[1]; sw = .10 * np.sin(1.2 * t + 5 * u[2]); curve(c, [(x, -4), (x, -3.4), (x + sw, -3.4 + .6 * h), (x + 2 * sw, -3.3 + h)], .06, mix("#5E7F42", "#9DB25E", u[3])); i % 3 == 0 and oval(c, x + 2 * sw, -3.25 + h, .07, .20, "#7A4A2A")
def _market(c, hour):
    """The square at the end of the bridge, on a market day."""
    _valley(c, hour, False); c.save(); c.rectangle(-2.7, -3, 5.4, 6); c.clip(); c.save(); c.translate(0, -.25); c.scale(.62, .62); _bridge(c, hour); c.restore(); c.restore(); r = np.random.default_rng(4); q = lambda k: mix(k, "#F09A6A", .20 if hour == 2 else 0.)
    for x, w, h, k in ((-6.6, 2.0, 5.1, "#EFC79A"), (-4.75, 1.75, 4.3, "#E59A86"), (-3.2, 1.4, 5.0, "#F3DDB0"), (3.2, 1.45, 4.6, "#D9B98A"), (4.85, 1.85, 5.2, "#F0B58C"), (6.7, 1.9, 4.4, "#EBD3A0")):
        rect(c, x, -2.7 + h / 2, w, h, q(k)); poly(c, [(x - w / 2 - .12, -2.7 + h), (x + w / 2 + .12, -2.7 + h), (x + w / 2 - .35, -2.0 + h), (x - w / 2 + .35, -2.0 + h)], q("#BE5F52")); [rect(c, x, -2.7 + h - .10 * i, w + .16, .04, q("#8C4A42"), .4) for i in range(1)]
        for j in range(int((h - 1.9) / 1.0)):
            for sx in (-1, 1): X, Y = x + sx * w * .24, -2.7 + h - .75 - 1.0 * j; box(c, X, Y, .36, .56, .05, "#FFF3D6"); box(c, X, Y, .28, .48, .04, q("#8FA88A") if (j + sx) % 3 else "#FFE6A0"); [rect(c, X + s * .27, Y, .15, .56, q(["#7FA36B", "#8A6AA0", "#B5524A"][int(abs(x * 7)) % 3])) for s in (-1, 1)]; oval(c, X, Y - .34, .22, .08, q("#D9788A"))
    rect(c, 0, -3.6, 18, 1.9, q("#D9B184")); [oval(c, -8.5 + .74 * j + .37 * (i % 2), -2.85 - .30 * i, .33, .125, q(mix("#E9C99C", "#C79A6C", r.random()))) for i in range(5) for j in range(24)]
def bunting(c, t):
    for y0, x0, x1, k in ((3.55, -7.2, .6, 0), (3.75, -.6, 7.2, 3)):
        P_ = lambda u: (lerp(x0, x1, u), y0 - 1.0 * 4 * u * (1 - u) * .8 + .04 * np.sin(1.3 * t + 6 * u)); line(c, [P_(u) for u in np.linspace(0, 1, 30)], .035, "#7A4A2A")
        for i in range(11): X, Y = P_((i + .5) / 11); sw = .05 * np.sin(2.1 * t + i); poly(c, [(X - .19, Y), (X + .19, Y), (X + sw, Y - .42)], [ROSE, "#FBF1DC", LEAF, APRI, "#8A6AA0"][(i + k) % 5])
def stall(c, x, t, color, i=0): rect(c, x, -2.2, 2.2, .85, "#9A6640"); rect(c, x, -1.76, 2.35, .12, "#C48A55"); [oval(c, x - .85 + .28 * j, -1.60, .15, .14, [APRI, ROSE, LEAF, MUST][(i + j) % 4]) for j in range(7)]; awning(c, x, -.25, 2.5, t + i, color); [line(c, [(x + s * 1.12, -1.8), (x + s * 1.12, -.3)], .07, "#8A5733") for s in (-1, 1)]
def view(m, c, kind, hour=1):
    """The other places from which the film looks at the bridge: "under" an arch, the scaffolding ("deck"), the "water", the "market". Feet stand at about y = -3.75."""
    t = m.time; fn = dict(under=_vault, deck=_deck, water=_water, market=_market)[kind]; lay(m, c, still(m, f"{kind}{hour}", lambda c: fn(c, hour), 1.1))
    if kind == "deck": [cloud(c, (x + .12 * t + 9) % 18 - 9, y, k, .6) for x, y, k in ((-5, 3.3, .8), (2, 3.0, 1.0))]; [line(c, [(x - .16, y + .06 * np.sin(6 * t + i)), (x, y - .03), (x + .16, y + .06 * np.sin(6 * t + i))], .04, "#5A3A3A", .8) for i in range(4) for x, y in (((.9 * t + 4.1 * i) % 18 - 9, 1.6 + .3 * np.sin(.6 * t + i)),)]; b = 6.0; line(c, [(-b, 4), (-b, 2.6 + .3 * np.sin(.5 * t))], .04, "#5E3820"); box(c, -b, 2.45 + .3 * np.sin(.5 * t), .5, .4, .06, "#C48A55")
    if kind in ("under", "water"):
        y1, n = (-1.75, 26) if kind == "under" else (-1.2, 44)
        for i in range(n): u = R_[i]; x = (u[0] * 17 + .25 * t * (.5 + u[1])) % 17 - 8.5; y = y1 - (1.0 if kind == "under" else 1.7) * u[2]; (kind == "water" or abs(x) < 5.4) and line(c, [(x, y), (x + .35 + .8 * u[3], y)], .04, "#FFFBE0", .55 * (.5 + .5 * np.sin(1.6 * t + 9 * u[4])))
    if kind == "under": c.save(); c.rectangle(-5.72, -6, 11.44, 12); c.clip(); grass(c, -2.65, hour, t); c.restore(); rect(c, -6.6, -3.6, 1.75, 1.6, "#B07B4C"); rect(c, 6.6, -3.6, 1.75, 1.6, "#B07B4C"); [glow(c, 5.2 * np.sin(.23 * t + 2.1 * i), 1.2 + 1.2 * np.sin(.31 * t + i), .10, "#FFFBE0", .8) for i in range(6)]
    if kind == "water": grass(c, -3.05, hour, t); reeds(c, t); [oval(c, -4 + 2.1 * i + .1 * np.sin(.5 * t + i), -2.55 - .12 * (i % 2), .28, .08, "#5E8A4C") for i in range(4)]
    if kind == "market": stall(c, -4.6, t, ROSE); stall(c, 4.7, t, LEAF, 2); [person(c, x + .5 * np.sin(.4 * t + i), -1.75, .55, t, i, 0, 1 if np.cos(.4 * t + i) > 0 else -1) for i, x in ((0, -2.2), (3, 2.0), (6, .4))]; bunting(c, t)


# ---------------------------------------------------------------- the plan: the ground for every bar and curve
B0 = -1.80        # where white bars stand, with their names below
SHEET, SEPIA = "#F0CF98", "#B8834A"
def _plan(c):
    fade(c, 0, 0, 17, 10, [(0, "#C48A55", 1), (1, "#9A6640", 1)]); [line(c, [(-9, y), (9, y + .04)], .03, "#7A4A2A", .5) for y in np.arange(-4.6, 4.7, .62)]; rect(c, .12, -.12, 13.75, 7.62, "#3A1C10", .30); rect(c, 0, 0, 13.75, 7.62, SHEET); fade(c, 0, 0, 13.75, 7.62, [(0, "#FFF6DC", .55), (.6, "#FFF6DC", .12), (1, "#D9A566", .20)])
    [line(c, [(x, -3.7), (x, 3.7)], .012, SEPIA, .28) for x in np.arange(-6.5, 6.6, .5)]; [line(c, [(-6.75, y), (6.75, y)], .012, SEPIA, .28) for y in np.arange(-3.5, 3.6, .5)]
    c.save(); c.translate(0, -.2); c.scale(.92, 1.15); _span(c); ink(c, SEPIA, .30); c.set_line_width(.045); c.stroke(); [(c.new_path(), c.arc(x, SPRING, R + .34, 0, PI), c.stroke(), line(c, [(x, SPRING), (x + R * .7, SPRING + R * .7)], .03, SEPIA, .30), disc(c, x, SPRING, .05, SEPIA, .4)) for x, R in ARCH]; c.restore()
    rect(c, 0, 0, 13.4, 7.28, SEPIA, 0); [line(c, [a, b], .03, SEPIA, .55) for a, b in (((-6.72, -3.66), (6.72, -3.66)), ((6.72, -3.66), (6.72, 3.66)), ((6.72, 3.66), (-6.72, 3.66)), ((-6.72, 3.66), (-6.72, -3.66)))]; [(disc(c, x + .03, y - .04, .13, "#3A1C10", .4), disc(c, x, y, .13, "#B5524A"), disc(c, x - .03, y + .04, .045, "#FFFFFF", .7)) for x in (-6.72, 6.72) for y in (-3.62, 3.62)]
def plan(m, c):
    """A sheet of the builders' plan on a table in the sun. Leaves move their shade over it."""
    t = m.time; lay(m, c, still(m, "plan", _plan, 1.02)); [oval(c, 5.4 - .75 * i + .22 * np.sin(.8 * t + i), 3.3 - .5 * (i % 3) + .15 * np.sin(1.1 * t + 2 * i), .62, .24, "#8A5733", .10, .6 + .5 * i + .12 * np.sin(.9 * t + i)) for i in range(9)]; glow(c, -5.5 + .3 * np.sin(.3 * t), 3.6, 5.5, "#FFFBE6", .45)
def pbar(c, x, h, w=2.3, a=1., full=0.):
    """A white bar on the plan, with an ink outline. full: also the outline of a hundred percent, this high."""
    if a < .01: return
    if full: box(c, x, B0 + full / 2, w, full, .03, "#FFFFFF", .22 * a); [line(c, [(x + s * w / 2, B0 + y), (x + s * w / 2, B0 + y + .14)], .03, INKY, .55 * a) for s in (-1, 1) for y in np.arange(0, full - .1, .28)]; [line(c, [(x - w / 2 + u, B0 + full), (x - w / 2 + u + .14, B0 + full)], .03, INKY, .55 * a) for u in np.arange(0, w - .1, .28)]
    h = max(h, .03); rect(c, x + .10, B0 + h / 2 - .02, w, h, "#7A4A2A", .30 * a); rect(c, x, B0 + h / 2, w, h, "#FFFFFF", a); line(c, [(x - w / 2, B0), (x - w / 2, B0 + h), (x + w / 2, B0 + h), (x + w / 2, B0)], .065, INKY, a)
def ground(c, a=1.): line(c, [(-6.4, B0), (6.4, B0)], .07, INKY, a)
def note(s, x, y, size=36, color=INKY, z=22):
    """Dark lettering straight on the plan."""
    return label(s, x, y - .0036 * size, size, color, "BOLD").set_z_index(z)
def note2(a, b, x, y, size=30, color=INKY): return VGroup(note(a, x, y + .0095 * size, size, color), note(b, x, y - .0095 * size, size, color)).set_z_index(22)


# ---------------------------------------------------------------- the chart
from scipy.special import ndtr, ndtri
X0, X1, Y0, Y1 = -5.35, 5.95, -2.35, 2.62; _S = np.concatenate([[0], np.geomspace(1e-5, 1, 700)]); D_ = dict(random=0., tortoise=1.636, honest=3., liar=-3.)
def catch(d): v = ndtr(d - ndtri(1 - _S)); v[0], v[-1] = 0, 1; return v
def chart(m, c, reach=100., axes=1., curves=(), marks=()):
    """Right: stones tapped, up: bad ones found. reach: how much of the bridge fits, in percent. curves: (d, how far it is drawn, colour, strength)."""
    if axes > .01:
        rect(c, (X0 + X1) / 2, (Y0 + Y1) / 2, (X1 - X0) * axes, Y1 - Y0, "#FFF8E4", .60 * axes); [line(c, [(X0, Y0 + (Y1 - Y0) * u), (lerp(X0, X1, axes), Y0 + (Y1 - Y0) * u)], .025, SEPIA, .5) for u in (.25, .5, .75, 1)]
        for p in (10, 20, 30, 40, 50, 60, 70, 80, 90, 100) if reach > 30 else range(1, 11): x = X0 + (X1 - X0) * p / reach; x < X1 + .05 and line(c, [(x, Y0), (x, Y0 + .16)], .05, INKY, axes)
    line(c, [(X0, Y1 + .1), (X0, Y0), (lerp(X0, X1 + .15, axes), Y0)], .09, INKY, axes)
    for d, g, col, a in curves:
        if g < .005 or a < .01: continue
        x = X0 + (X1 - X0) * _S * 100 / reach; y = Y0 + (Y1 - Y0) * catch(d); k = max(2, int(np.searchsorted(x, X0 + (X1 - X0) * g))); xx, yy = list(x[:k]), list(y[:k]); e = min(X0 + (X1 - X0) * g, X1); xx.append(e); yy.append(float(np.interp(e, x, y)))
        poly(c, [(X0, Y0), *zip(xx, yy), (e, Y0)], col, .20 * a); line(c, list(zip(xx, yy)), .17, col, a)
    for s, d, col, a in marks: x = X0 + (X1 - X0) * s / reach; y = Y0 + (Y1 - Y0) * float(ndtr(d - ndtri(1 - s / 100))); line(c, [(x, Y0), (x, y)], .05, INKY, .5 * a); disc(c, x, y, .27, INKY, a); disc(c, x, y, .22, "#FFFFFF", a); disc(c, x, y, .15, col, a)
FLAT, MOSS, VIOLET, BAD = "#94602F", "#4F7F38", "#8E5A8C", "#C8202F"


# ---------------------------------------------------------------- the paper to sign, cards, small things
F1, F2, F3 = Word("This bridge will hold.", 50, INKY), Word("signed", 34, "#8B6A5A", "MEDIUM"), Word("How do you know?", 40, "#8B6A5A", "MEDIUM")
def form(c, x, y, k=1., turn=0., t=0., a=1., done=None, why=0.):
    """The paper that waits for a signature. done: the lines that end up on it, each (Word, how far it shows)."""
    with at(c, x, y, k, turn):
        paper(c, 0, 0, 8.4, 5.2, 1, a); rect(c, 0, 2.28, 8.4, .64, "#C98B5A", a); [disc(c, -3.7 + .35 * i, 2.28, .10, CREAM, a) for i in range(3)]; F1.draw(c, 0, 1.25, 1, a)
        if why > .01: F3.draw(c, -3.7, -.05, 1, a * why, left=True)
        if done:
            for j, (w, g) in enumerate(done): c.save(); c.rectangle(-4.2, -4, 8.4 * clip(g), 8); c.clip(); w.draw(c, -3.7, .10 - .72 * j, 1, a, left=True); c.restore()
        line(c, [(-3.7, -1.72), (2.6, -1.72)], .05, INKY, a); F2.draw(c, -3.7, -2.08, 1, a, left=True)
def quill(c, x, y, k=1., t=0.):
    with at(c, x, y, k, .08 * np.sin(1.3 * t)): poly(c, [(.02, .10), (.32, 1.05), (1.35, 2.75), (.88, .95)], "#FFFDF5"); poly(c, [(.02, .10), (.32, 1.05), (1.35, 2.75), (.40, .92)], "#E3D6C4"); line(c, [(0, 0), (1.15, 2.4)], .06, "#8A5733")
def bell(c, x, y, k=1., swing=0.):
    with at(c, x, y, k, .25 * swing): disc(c, 0, -.72, .15, "#8A5733"); poly(c, [(-.72, -.62), (.72, -.62), (.48, -.25), (.42, .35), (0, .62), (-.42, .35), (-.48, -.25)], "#D9A84E"); oval(c, 0, .28, .42, .36, "#D9A84E"); rect(c, 0, -.62, 1.55, .14, "#B98A34"); disc(c, 0, .70, .12, "#B98A34"); line(c, [(-.24, .30), (-.32, -.30)], .08, "#FFF0BE", .8)
def slip(c, x, y, w, h, seed=0, a=1., turn=0., tone=CREAM, code=False, k=1.):
    """A small card with writing that nobody has to read, or a few lines of code."""
    if a < .01: return
    with at(c, x, y, k, turn):
        rect(c, .06, -.07, w, h, "#1A0C10", .30 * a); rect(c, 0, 0, w, h, tone, a); n = max(2, int(h / .28)); u = R_[seed % 900]
        for j in range(n): L = w * (.45 + .35 * u[j % 8]); ox = w * (.10 + (.10 * (j % 3) if code else 0)); rect(c, -w / 2 + ox + L * .45, h / 2 - (j + .7) * h / (n + .4), L * .9, h * .30 / n, ("#8A6AA0", "#7FA36B", "#C98B5A")[j % 3] if code else "#9A8478", a)
import math
from PIL import Image
def next_card(a, b, size=76): return VGroup(big("Next", 0, 2.0, 44, LAMP), big(a, 0, .60, size), big(b, 0, -.85, size))
__all__ = [n for n in globals() if not n.startswith("__")]
