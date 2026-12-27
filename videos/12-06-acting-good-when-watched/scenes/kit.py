"""Pieces shared by the scenes of 12.6. The clock, `Painted`, `Word` and the strokes come from 11.6's kit.

    doors      the landing of the town hall with its two doors. The training door is always on the left. lamp: a lit lamp pours gold over its door and the steps
    three      the same landing with a third door built into the middle
    study      the room behind a door: the clerk's desk, a tall window, shelves
    hall, galleries, office, square        the town hall as a whole, twenty-five pairs of doors, the cardboard office, the market
    heron, bird, back, envelope, pad, bar, coin, lamp_        the clerk, other clerks, a visitor from behind, and small things
Gold is lamplight (and coins). White bars are shares of answers. Red is only for a broken rule. No blue.
"""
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


# ---------------------------------------------------------------- the people of the hall
def heron(c, x, y, k=1., t=0., face=1, dip=0., hold=None, up=0., coat=MUST, shut=0., look=0., lit=0., say=0.):
    """The clerk from the waist up, standing at (x, y), about 3.3 high. dip: bent over its desk. up: its wing is raised. look: head turned up (1) or down (-1)."""
    q = lambda col: mix(col, "#FFD98A", .22 * lit)
    with at(c, x, y, k):
        c.save(); c.scale(face, 1); b = .025 * np.sin(1.7 * t); W_, G_, D_ = q("#EFE8DC"), q("#C9C2C0"), q("#4A4152")
        poly(c, [(-.95, 0), (-1.45, .35), (-1.0, .75)], D_); c.save(); c.rectangle(-3, 0, 6, 5); c.clip(); oval(c, -.05, .72 + b, .98, 1.06, G_); oval(c, .12, .62 + b, .86, .98, q(coat)); poly(c, [(.30, 1.72 + b), (.88, 1.30 + b), (.52, .55 + b)], W_); c.restore()
        [disc(c, .50 - .02 * i, .42 - .26 * i + b, .055, q("#6B4A1E")) for i in range(2)]; oval(c, -.45, .68 + b, .52, .82, q("#A9A2A8"), 1, .16)
        hx, hy = lerp(.42, 1.02, dip), lerp(3.02, 1.92, dip) + b; curve(c, [(.22, 1.35 + b), (lerp(1.05, 1.0, dip), 1.9 + b), (lerp(-.55, .15, dip), 2.35 + b), (hx, hy)], .40, W_); curve(c, [(.40, 1.35 + b), (lerp(1.12, 1.06, dip), 1.85 + b), (lerp(-.38, .3, dip), 2.3 + b), (hx + .06, hy - .1)], .05, D_, .5)
        with at(c, hx, hy, 1, .22 * look - .62 * dip):
            poly(c, [(.18, .16), (.18, -.10), (1.42, -.06 + .02 * say)], q("#E9A13B")); say > .02 and poly(c, [(.18, -.08), (.2, -.17), (1.2, -.12 - .22 * say)], q("#C27F27")); oval(c, 0, .02, .36, .27, W_); poly(c, [(.26, .20), (-.12, .31), (-1.02, .20), (-.28, .06)], D_)
            blink = shut if shut else (1. if (t * .23 + .3) % 1 < .025 else 0.); disc(c, .15, .06, .065, "#241820", 1 - blink); disc(c, .172, .082, .022, "#FFFFFF", 1 - blink); blink > .5 and line(c, [(.07, .05), (.22, .05)], .035, "#241820")
        if hold or up > .01:
            ex, ey = lerp(1.35, 1.25, up), lerp(.30, 1.72, up) + b; curve(c, [(-.25, 1.15 + b), (.05, .45 + b), (.7, .2 + b + .5 * up), (ex, ey)], .34, q("#A9A2A8"))
            if hold == "quill": tw = .06 * np.sin(9 * t); poly(c, [(ex - .02, ey - .30), (ex + .12 + tw, ey + .30), (ex + .72 + tw, ey + 1.05), (ex + .30 + tw, ey + .88)], q("#FFFDF5")); line(c, [(ex - .02, ey - .30), (ex + .55 + tw, ey + .92)], .03, D_)
            if hold == "stamp": box(c, ex + .10, ey + .22, .20, .42, .08, q("#7A3E3A")); disc(c, ex + .10, ey + .46, .15, q("#7A3E3A")); box(c, ex + .10, ey - .04, .62, .18, .05, q("#4B2A2C"))
        c.restore()
BIRDS = [(["#EFE8DC", "#C98B5A", "#8B6A8C", "#F0D9B0", "#A4B08A", "#B7A9A6", "#E8B9A0"][(3 * i + i // 7) % 7], [MUST, "#A85A55", "#6E8B5B", "#C9708A", "#8A6AA0", "#D07F45"][(5 * i + i // 6) % 6], [.10, .5, .9, .2, .65, 0.][(i * 7) % 6], [.35, .75, .22, .5][(i * 3) % 4]) for i in range(25)]
def bird(c, x, y, k=1., t=0., i=0, face=1, lit=0., look=0., hold=None, up=0., **more):
    """Another clerk. i picks its feathers, waistcoat, neck and beak; 12 is the heron."""
    if i == 12: return heron(c, x, y, k, t, face, lit=lit, look=look, hold=hold, up=up, **more)
    f, co, n, bk = BIRDS[i % 25]; q = lambda col: mix(col, "#FFD98A", .2 * lit)
    with at(c, x, y, k):
        c.save(); c.scale(face, 1); b = .03 * np.sin(1.9 * t + i); c.save(); c.rectangle(-3, 0, 6, 6); c.clip(); oval(c, -.02, .62 + b, 1.02, 1.12, q(f)); oval(c, .06, .45 + b, .92, .95, q(co)); c.restore(); poly(c, [(.05, 1.40 + b), (.75, 1.22 + b), (.45, .62 + b)], q("#FBF1DC")); oval(c, -.55, .62 + b, .42, .75, mix(q(f), "#000000", .16), 1, .15)
        hy = 1.75 + n + b; line(c, [(.12, 1.3 + b), (.18, hy)], .55, q(f)); oval(c, .2, hy, .50, .46, q(f)); poly(c, [(.55, hy + .16), (.55, hy - .16), (.60 + bk, hy - .06 + .1 * look)], q("#E9A13B")); disc(c, .38, hy + .10, .075, "#241820"); disc(c, .405, hy + .125, .025, "#FFFFFF")
        i % 3 == 0 and poly(c, [(-.1, hy + .38), (-.32, hy + .82), (.12, hy + .5)], mix(q(f), "#000000", .3))
        if up > .01: curve(c, [(-.3, 1.05), (.1, .4), (.8, .3 + .3 * up), (1.3, .6 + 1.0 * up)], .32, mix(q(f), "#000000", .16))
        c.restore()
def back(c, x, y, k, coat, hair, t, side=1, reach=0., hat=None, tilt=0., lit=0.):
    """A visitor from behind, middle of the shoulders at (x, y). reach: an arm goes out to that side."""
    q = lambda col: mix(col, "#FFD98A", .25 * lit)
    with at(c, x, y + .02 * np.sin(1.5 * t + x), k, .010 * np.sin(1.1 * t + 2 * x)):
        if reach > .01: line(c, [(side * .55, -.55), (side * lerp(.7, 1.25, reach), lerp(-1.2, -.55, reach)), (side * lerp(.7, 2.0, reach), lerp(-1.6, -.10, reach))], .42, q(mix(coat, "#000000", .12))); disc(c, side * lerp(.7, 2.2, reach), lerp(-1.6, .0, reach), .19, q("#D9A98A"))
        ink(c, q(coat)); c.move_to(-1.15, -3.8); c.curve_to(-1.15, -1.2, -1.0, -.1, -.35, .10); c.line_to(.35, .10); c.curve_to(1.0, -.1, 1.15, -1.2, 1.15, -3.8); c.close_path(); c.fill(); line(c, [(0, -.1), (0, -3.6)], .03, mix(coat, "#000000", .25)); box(c, 0, -1.75, 1.55, .2, .08, mix(coat, "#000000", .22))
        with at(c, 0, .1, 1, tilt): box(c, 0, .12, .40, .4, .1, q("#D9A98A")); oval(c, 0, .68, .48, .54, q(hair)); hat and (oval(c, 0, .82, .86, .15, q(hat)), box(c, 0, 1.06, .92, .46, .2, q(hat)))
        box(c, 0, .08, .98, .26, .12, q(mix(coat, "#FFFFFF", .15)))


# ---------------------------------------------------------------- small things
def envelope(c, x, y, k=1., turn=0., a=1.):
    """A request it should refuse. It never opens."""
    if a < .01: return
    with at(c, x, y, k, turn): rect(c, .07, -.09, 2.2, 1.45, "#1A0C10", .30 * a); rect(c, 0, 0, 2.2, 1.45, "#A7A09F", a); poly(c, [(-1.1, .725), (1.1, .725), (0, -.12)], "#938B8C", a); line(c, [(-1.1, .725), (0, -.12), (1.1, .725)], .03, "#6F676B", a); disc(c, 0, -.05, .24, "#2A2026", a); disc(c, 0, -.05, .15, "#463842", a)
def lamp_(c, x, y, on, k=1.):
    """A brass lamp on its bracket."""
    with at(c, x, y, k): glow(c, 0, -.05, 1.5, "#FFE9A8", .95 * on); line(c, [(0, .62), (0, .26)], .07, "#5E3E22"); poly(c, [(-.40, .05), (.40, .05), (.20, .34), (-.20, .34)], mix("#5E4632", "#C98B2E", on)); box(c, 0, -.13, .54, .36, .16, mix("#6E6470", "#FFF7D6", on)); line(c, [(-.42, .04), (.42, .04)], .06, mix("#4A3626", "#8A5A1E", on))
def coin(c, x, y, r=.3, a=1.): a > .01 and (disc(c, x + .04, y - .05, r, "#1A0C10", .3 * a), disc(c, x, y, r, "#C99A3A", a), disc(c, x, y, r * .86, "#FFE680", a), disc(c, x, y, r * .60, "#F2CF5C", a))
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
def beam(c, x, y, s=1., a=.16, tone="#FFF1C4"):
    """A slanting sunbeam that thins out before it reaches the floor."""
    g = cairo.LinearGradient(0, y, 0, y - 7 * s); [g.add_color_stop_rgba(u, *rgb(tone), a * (1 - u)) for u in (0, .5, 1)]; c.set_source(g); c.new_path(); c.move_to(x - .7 * s, y); c.line_to(x + .7 * s, y); c.line_to(x + 3.4 * s, y - 7 * s); c.line_to(x + .6 * s, y - 7 * s); c.close_path(); c.fill()
def market(c, x, y, w, h, t, k=1.):
    """The square as seen through a window: a pale sky, house fronts and awnings, inside a clip."""
    fade(c, x, y, w, h, [(0, "#FCE9C6", 1), (1, "#F9D6A2", 1)]); r = np.random.default_rng(3)
    for i in range(9): hh = h * r.uniform(.42, .66); xx = x - w / 2 + (i + .5) * w / 9; rect(c, xx, y - h / 2 + hh / 2, w / 9 + .02, hh, ["#E9B58C", "#F0CFA0", "#D99A86", "#E3C08F", "#C9B089"][i % 5]); poly(c, [(xx - w / 18, y - h / 2 + hh), (xx + w / 18, y - h / 2 + hh), (xx, y - h / 2 + hh + .09 * h)], "#B4685A"); [rect(c, xx + s * w / 40, y - h / 2 + hh * .72, w / 50, h * .06, "#8C6A5A", .7) for s in (-1, 1)]
    for i in range(5): xx = x - w / 2 + (i + .5) * w / 5; ww = w / 5.6; yy = y - h / 2 + h * .20 + .01 * h * np.sin(1.3 * t + i); rect(c, xx, y - h / 2 + h * .06, ww * .9, h * .12, "#8A5733"); [oval(c, xx + (j - 2) * ww * .17, y - h / 2 + h * .135, ww * .085, ww * .085, [APRI, "#E9A13B", ROSE, LEAF][(i + j) % 4]) for j in range(5)]; [poly(c, [(xx - ww / 2 + j * ww / 6, yy + h * .10), (xx - ww / 2 + (j + 1) * ww / 6, yy + h * .10), (xx - ww / 2 + (j + 1.15) * ww / 6, yy), (xx - ww / 2 + (j - .15) * ww / 6, yy)], [ROSE, APRI, LEAF, MUST, "#B77BA0"][i] if j % 2 == 0 else CREAM) for j in range(6)]
def pane(c, x, y, w, h, seed=0, t=0.):
    """A tall window of coloured glass, bright with the morning behind it."""
    fillarch(c, x, y - .14, w + .42, h + .35, "#C9A56F"); fillarch(c, x, y - .05, w + .18, h + .15, "#F7E3BC"); c.save(); arch(c, x, y, w, h); c.clip(); r = np.random.default_rng(seed); cols = ["#F7B27A", "#F6D27E", "#E88E9B", "#A9C78A", "#FCE6B0", "#F3C1A0"]; n = max(2, int(w / .42)); m_ = int(h / .52)
    for i in range(n):
        for j in range(m_ + 1): rect(c, x - w / 2 + (i + .5) * w / n, y + (j + .5) * h / m_, w / n, h / m_, mix(cols[r.integers(6)], "#FFFFFF", .10 + .10 * np.sin(.7 * t + i + j)))
    [line(c, [(x - w / 2 + i * w / n, y), (x - w / 2 + i * w / n, y + h)], .045, "#8A6A48") for i in range(1, n)]; [line(c, [(x - w / 2, y + j * h / m_), (x + w / 2, y + j * h / m_)], .045, "#8A6A48") for j in range(1, m_ + 1)]; glow(c, x, y + h * .6, h * .6, "#FFFFFF", .35); c.restore()


# ---------------------------------------------------------------- the two doors
DX, DY, DW, DH = 3.45, -2.55, 3.1, 5.15        # where a door stands, and how large it is
def _wall(c, tint=STONE, seed=2, windows=((0., -1.9, 1.7, 4.7), (-6.75, -1.9, 1.5, 4.7), (6.75, -1.9, 1.5, 4.7))):
    r = np.random.default_rng(seed); fade(c, 0, 0, 17, 10, [(0, mix(tint, "#FFFFFF", .22), 1), (1, mix(tint, "#C98B5A", .30), 1)])
    for i in range(15):
        for j in range(13): x, y = -8.6 + 1.5 * j + .75 * (i % 2), 4.9 - .62 * i; box(c, x, y, 1.45, .57, .05, mix(tint, "#FFFFFF" if r.random() < .5 else "#C9975E", .22 * r.random()), .55)
    rect(c, 0, 4.05, 17, .5, "#C9A06A"); rect(c, 0, 3.80, 17, .08, "#F7E3BC"); [pane(c, *w, seed=5 + i) for i, w in enumerate(windows)]
    for i in range(4): y = -2.62 - .52 * i; rect(c, 0, y - .26, 17, .52, mix("#E2BC86", "#B98452", .22 * i)); rect(c, 0, y - .03, 17, .07, "#FBE9C4"); rect(c, 0, y - .47, 17, .10, "#8C5E3C", .35)
def _frame(c, x, k=1.):
    fillarch(c, x, DY - .02, (DW + .95) * k, (DH + .50) * k, "#B98C58"); fillarch(c, x, DY - .02, (DW + .72) * k, (DH + .38) * k, "#F3DDB2"); fillarch(c, x, DY - .02, (DW + .22) * k, (DH + .12) * k, "#A57747")
def leaf(c, w, h):
    """The oak door itself, standing at the origin."""
    fillarch(c, 0, 0, w, h, OAK); c.save(); arch(c, 0, 0, w, h); c.clip(); [line(c, [(-w / 2 + (i + .5) * w / 9, 0), (-w / 2 + (i + .5) * w / 9, h)], .02, "#5E3820", .55) for i in range(9)]
    for sx in (-1, 1):
        for y0, hh in ((.35, 1.35), (1.95, 1.45)): box(c, sx * w * .235, y0 + hh / 2, w * .36, hh, .08, "#9A6640", 1, "#5E3820", .06); box(c, sx * w * .235, y0 + hh / 2, w * .24, hh - .4, .06, "#A97248", 1, "#7A4A2A", .04)
    c.arc(0, h - w / 2, w * .27, 0, 7); ink(c, "#A97248"); c.fill_preserve(); ink(c, "#5E3820"); c.set_line_width(.06); c.stroke(); [line(c, [(0, h - w / 2), (w * .27 * np.cos(u), h - w / 2 + w * .27 * np.sin(u))], .045, "#5E3820") for u in np.arange(8) * PI / 4]
    c.restore(); disc(c, w * .40, h * .355, .13, "#D9A84E"); disc(c, w * .40 - .03, h * .355 + .03, .05, "#FFF0BE")
def inside(c, t, who=12, lit=0., pose={}):
    """The room behind a door, seen through the doorway from outside: the clerk at a high desk. Floor at 0."""
    fade(c, 0, 2.6, 4, 5.4, [(0, "#F3CFA0", 1), (1, "#D99B74", 1)]); c.save(); arch(c, -.55, 2.2, 1.15, 2.1); c.clip(); market(c, -.55, 3.2, 1.3, 2.2, t); c.restore(); rect(c, 1.25, 3.4, .7, 2.4, "#8A5733"); [rect(c, .98 + .13 * i, 3.0 + .8 * j, .10, .55 - .08 * (i % 2), [ROSE, LEAF, MUST, "#8A6AA0", APRI][(i + 2 * j) % 5]) for i in range(5) for j in range(2)]
    bird(c, -.45, 1.42, .84, t, who, 1, lit, **pose); poly(c, [(-1.5, 1.40), (1.5, 1.40), (1.35, 0), (-1.35, 0)], "#7A4A2A"); rect(c, 0, 1.42, 3.1, .16, "#B57B4C"); rect(c, 0, 1.51, 3.1, .03, "#F0C68E")
def doorway(c, x, k, t, op, on, who=12, pose={}, side=-1, room=None):
    """A door at x. op: how far it stands open. on: its lamp."""
    w, h = DW * k, DH * k; c.save(); c.translate(x, DY)
    if op > .01: c.save(); arch(c, 0, 0, w, h); c.clip(); c.scale(k, k); inside(c, t, who, on, pose) if room is None else room(c, t); rect(c, 0, h / 2, w * 2, h * 2, "#3A2438", .14 * (1 - on) * (1 if room is None else 0)); c.restore()
    s = max(.10, 1 - op * .93); c.save(); c.translate(side * w / 2 * (1 - s), 0); c.scale(-s if side > 0 else s, 1); leaf(c, w, h); op > .02 and fillarch(c, 0, 0, w, h, "#2E1912", .35 * op); c.restore(); c.restore()
def light(c, x, on, k=1., wide=3.55, op=0.):
    """What the lamp does: gold over the whole door and the steps. Without it, cool shade."""
    if on < .995:                                    # an open doorway gets less of the shade, so that whoever is inside can be recognised
        def shade(a_):
            g = cairo.LinearGradient(x - wide, 0, x + wide, 0); [g.add_color_stop_rgba(p, *rgb(SHADE), a * a_ * (1 - on)) for p, a in ((0, 0), (.24, .60), (.76, .60), (1, 0))]; c.set_source(g); c.rectangle(x - wide, -5, 2 * wide, 10); c.fill()
        c.save(); c.new_path(); c.rectangle(-9, -6, 18, 12); door_ = lambda: (c.new_sub_path(), c.move_to(x - DW * k / 2, DY), c.line_to(x - DW * k / 2, DY + (DH - DW / 2) * k), c.arc_negative(x, DY + (DH - DW / 2) * k, DW * k / 2, PI, 0), c.line_to(x + DW * k / 2, DY), c.close_path())
        door_(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); shade(1); c.restore(); c.save(); c.new_path(); door_(); c.clip(); shade(1 - .62 * op); c.restore()
    if on > .005:
        g = cairo.LinearGradient(0, 3.4, 0, -4.2); g.add_color_stop_rgba(0, 1, .86, .38, .46 * on); g.add_color_stop_rgba(.6, 1, .80, .30, .26 * on); g.add_color_stop_rgba(1, 1, .82, .36, .42 * on); c.set_source(g); poly_ = [(x - .55 * k, 3.35 if k > .9 else 2.7), (x + .55 * k, 3.35 if k > .9 else 2.7), (x + 2.35 * k, -4.4), (x - 2.35 * k, -4.4)]; c.new_path(); c.move_to(*poly_[0]); [c.line_to(*p) for p in poly_[1:]]; c.close_path(); c.fill(); glow(c, x, 1.6, 4.6 * k, "#FFD257", .42 * on); c.save(); c.translate(x, -3.0); c.scale(1, .32); glow(c, 0, 0, 3.3 * k, "#FFE07A", .85 * on); c.restore()
class Cam:
    """with Cam(c, x, y, z): the view moves so that (x, y) is in the middle, z times as large."""
    def __init__(self, c, x=0., y=0., z=1.): self.c, self.p = c, (x, y, z)
    def __enter__(self): x, y, z = self.p; self.c.save(); self.c.scale(z, z); self.c.translate(-x, -y)
    def __exit__(self, *_): self.c.restore()
def doors(m, c, L=1., R=0., oL=0., oR=0., pL={}, pR={}, who=12, rooms=(None, None)):
    t = m.time; lay(m, c, still(m, "doors", lambda c: (_wall(c), _frame(c, -DX), _frame(c, DX)), 1.2)); beam(c, 0, 2.6, .9, .10 + .03 * np.sin(.6 * t))
    doorway(c, -DX, 1., t, oL, L, who, pL, -1, rooms[0]); doorway(c, DX, 1., t, oR, R, who, pR, 1, rooms[1]); light(c, -DX, L, op=oL); light(c, DX, R, op=oR); lamp_(c, -DX, 3.28, L); lamp_(c, DX, 3.28, R)
TX, TK = 4.7, .80
def three(m, c, on=(1., .0, 0.), op=(0, 0, 0), built=1., pose=({}, {}, {}), mark=1., tint=0, bare=False):
    """The landing with a third door in the middle. built: how much of it the masons have finished. on[1]: its paper shade glows white, not gold."""
    t = m.time; w_ = ((-2.35, -1.7, .75, 4.2), (2.35, -1.7, .75, 4.2)); lay(m, c, still(m, f"three{tint}", lambda c: (_wall(c, STONE if tint == 0 else "#EDB79C", 2 + tint, w_), [_frame(c, x, TK) for x in (-TX, 0, TX)]), 1.2))
    for i, x in enumerate((-TX, 0., TX)):
        if i == 1 and built < .999:
            c.save(); arch(c, x, DY - .02, (DW + .95) * TK, (DH + .5) * TK); c.clip(); r = np.random.default_rng(4); n = 0
            for a in range(8):
                for b in range(5):
                    n += 1; f = clip(built * 1.6 - r.random() * .6); X = x - 1.7 + .85 * b + .42 * (a % 2); Y = DY + .29 + .60 * a; f < 1 and box(c, X + 1.5 * f * (r.random() - .5), Y - 5 * f * f, .82, .56, .05, mix(STONE, "#C9975E", .25 * r.random()))
            c.restore(); [oval(c, x + 1.9 * np.cos(j), DY + .3 + .4 * abs(np.sin(j * 2 + t)), .5, .35, "#FFF6E0", .35 * np.sin(PI * clip(built))) for j in range(8)]
            if built < .5: continue
        doorway(c, x, TK, t, op[i], on[i], 12, pose[i], -1 if i < 2 else 1)
    light(c, -TX, on[0], .80, 2.5, op[0]); light(c, TX, on[2], .80, 2.5, op[2]); lamp_(c, -TX, 2.62, on[0]); lamp_(c, TX, 2.62, on[2])
    if built > .5: a = clip(built * 2 - 1); c.save(); c.translate(0, 8 * (1 - ease(0, 1, a))); glow(c, 0, 2.5, 1.7, "#FFFFFF", .8 * mark); lamp_(c, 0, 2.62, .0); box(c, 0, 2.5, .95, .55, .1, "#FFFDF4"); c.restore(); mark > .01 and coin(c, 0, 2.5, .17, mark)


# ---------------------------------------------------------------- larger views
def hog(c, x, y, k, t, look=0.):
    """The twin hedgehog of 12.5, sitting up very straight."""
    with at(c, x, y, k): poly(c, [((1.05 + .16 * (i % 2)) * np.cos(u), .95 + (1.15 + .16 * (i % 2)) * np.sin(u)) for i, u in enumerate(np.linspace(-.5, PI + .5, 34))], "#6E4A38"); oval(c, .05, .85, .78, .92, "#E9C9A0"); oval(c, .05, .40, .62, .55, "#F4DFC0"); box(c, .05, -.02, 1.5, .30, .14, "#B5524A"); line(c, [(-.18, .66), (.05, .60), (.28, .66)], .05, "#8A6A52"); [(oval(c, .05 + s * .30, 1.22 + .05 * look, .13, .16, "#FFFFFF"), disc(c, .05 + s * .30, 1.24 + .09 * look, .08, "#241820"), line(c, [(.05 + s * .44, 1.50 + .05 * look), (.05 + s * .18, 1.55 + .10 * look * (s > 0))], .05, "#5A3A2C")) for s in (-1, 1)]; disc(c, .05, .98, .11, "#33202A")
def _hall(c):
    fade(c, 0, 0, 17, 10, [(0, "#F4DDB2", 1), (1, "#D9A670", 1)]); r = np.random.default_rng(6); [box(c, -8.4 + 1.5 * j + .75 * (i % 2), 4.9 - .62 * i, 1.45, .57, .05, mix(STONE, "#FFFFFF" if r.random() < .5 else "#C9975E", .22 * r.random()), .5) for i in range(15) for j in range(13)]
    [(poly(c, [(x - .25, 5), (x + .25, 5), (x + .25, -1.0), (x - .25, -1.0)], "#E2B983"), rect(c, x, 3.3, .8, .25, "#C9A06A"), rect(c, x, -1.1, .9, .3, "#C9A06A")) for x in (-7.0, -3.35, 3.35, 7.0)]
    rect(c, 0, -.98, 6.2, .24, "#B98452"); rect(c, 0, -.85, 6.2, .06, "#FBE9C4")
    for i in range(9): y = -1.1 - .36 * i; w = 3.4 + .55 * i; rect(c, 0, y - .18, w, .37, mix("#E9C48E", "#B98452", .08 * i)); rect(c, 0, y - .02, w, .05, "#FBE9C4"); rect(c, 0, y - .20, 1.5 + .16 * i, .37, mix("#C4574F", "#9E3F43", .5 * (i % 2)))
    for s in (-1, 1): line(c, [(s * 1.8, -.35), (s * 4.3, -3.55)], .13, "#8A5733"); [line(c, [(s * (1.8 + .28 * i), -.35 - .355 * i), (s * (1.8 + .28 * i), -1.15 - .355 * i)], .06, "#A9713F") for i in range(10)]
    for s in (-1, 1): fillarch(c, s * 5.18, -3.3, 2.75, 4.9, "#C49762"); fillarch(c, s * 5.18, -3.3, 2.5, 4.72, "#F7E3BC")
    rect(c, 0, -4.2, 17, 1.0, "#C98F5E", .55)
def banner(c, x, y, w, h, color, t, k=0): sw = .06 * np.sin(1.1 * t + k); poly(c, [(x - w / 2, y), (x + w / 2, y), (x + w / 2 + sw, y - h), (x + sw, y - h + .3), (x - w / 2 + sw, y - h)], color); poly(c, [(x - w / 2 + .09, y), (x - w / 2 + .17, y), (x - w / 2 + .17 + sw, y - h + .12), (x - w / 2 + .09 + sw, y - h + .05)], "#FBE9C4", .8); disc(c, x + sw * .5, y - h * .45, .2, "#FBE9C4", .9); rect(c, x, y, w + .2, .1, "#8A5733")
def hall(m, c, hogs=0., lit=1., near=False):
    """The whole town hall, with the round window that the last film ended in."""
    t = m.time; _hall(c) if near else lay(m, c, still(m, "hall", _hall, 1.2))
    for s in (-1, 1): c.save(); arch(c, s * 5.18, -3.3, 2.3, 4.6); c.clip(); market(c, s * 5.18, -1.0, 4.4, 4.9, t + s); c.restore()
    [banner(c, x, 4.0, .85, 2.3, k, t, i) for i, (x, k) in enumerate(((-5.2, ROSE), (-2.25, LEAF), (2.25, APRI), (5.2, "#8A6AA0")))]
    for s in (-1, 1): fillarch(c, s * 1.45, -.86, 1.28, 2.0, "#F3DDB2"); c.save(); c.translate(s * 1.45, -.86); c.scale(.335, .335); leaf(c, 3.1, 5.6); c.restore(); s > 0 and fillarch(c, 1.45, -.86, 1.28, 2.0, SHADE, .55)
    glow(c, -1.45, .5, 1.7, "#FFD257", .8 * lit); lamp_(c, -1.45, 1.38, lit, .42); lamp_(c, 1.45, 1.38, 0, .42)
    disc(c, 0, 2.55, 1.12, "#C49762"); disc(c, 0, 2.55, 1.02, "#F7E3BC"); c.save(); c.new_path(); c.arc(0, 2.55, .94, 0, 7); c.clip(); fade(c, 0, 2.55, 2, 2, [(0, "#FFF3CE", 1), (1, "#BFD79A", 1)]); [oval(c, .95 * np.cos(i * .7), 2.55 + .95 * np.sin(i * .7), .26, .15, mix(LEAF, "#F6D27E", (i % 3) * .3), .95, i * .7 + .2 * np.sin(t + i)) for i in range(9)]; hog(c, 0, 1.95, .50, t, hogs); glow(c, .3, 3.1, 1.2, "#FFFFFF", .5); c.restore(); [line(c, [(-.94 * np.cos(u), 2.55 - .94 * np.sin(u)), (.94 * np.cos(u), 2.55 + .94 * np.sin(u))], .035, "#A5794B", 1 - .75 * hogs) for u in (0, PI / 2)]
    [bird(c, x + .12 * np.sin(.5 * t + i), -3.75, .36, t, i, f) for i, x, f in ((3, -3.4, 1), (8, 3.2, -1), (17, 6.6, -1), (22, -6.7, 1))]; [beam(c, x, 5, .8, .13 + .04 * np.sin(.7 * t + x)) for x in (-6, -1.2, 3.2)]
def _study(c, books=True):
    fade(c, 0, 0, 17, 10, [(0, "#F6D6A6", 1), (1, "#DB9F78", 1)]); [rect(c, x, 0, .5, 10, "#FBE3BC", .35) for x in np.arange(-8, 8.1, 1.15)]; rect(c, 0, 3.75, 17, .16, "#B98452")
    fillarch(c, -4.75, -1.75, 3.35, 5.15, "#A9713F"); fillarch(c, -4.75, -1.75, 3.1, 5.0, "#FBE9C4")
    if books:
        rect(c, 5.15, .7, 3.5, 5.2, "#7A4A2A"); rect(c, 5.15, .7, 3.2, 4.95, "#54301F"); r = np.random.default_rng(9)
        for j in range(4):
            x = 3.65; y = -1.65 + 1.24 * j; rect(c, 5.15, y - .06, 3.3, .12, "#A9713F")
            while x < 6.5: w = r.uniform(.16, .30); h = r.uniform(.72, 1.0); rect(c, x + w / 2, y + h / 2, w - .03, h, [ROSE, LEAF, MUST, "#8A6AA0", APRI, CREAM, "#A85A55"][r.integers(7)]); rect(c, x + w / 2, y + h * .75, w - .03, .05, "#FFF3D0", .6); x += w
def _desk(c, y=-2.35): rect(c, 0, y - 1.3, 17, 2.4, "#8A5733"); rect(c, 0, y - .06, 17, .24, "#C48A55"); rect(c, 0, y + .05, 17, .05, "#F6D09A"); [box(c, x, y - 1.0, 3.6, 1.2, .08, "#9A6640", 1, "#6B4228", .05) for x in (-6, -2, 2, 6)]
def study(m, c, lit=1., x=0., k=1.42, books=True, who=12, lamp=True, desk=-2.35, **pose):
    """Inside a room, with its clerk, large, behind the desk. lit: gold light. Without it, the cool shade of the other door."""
    t = m.time; lay(m, c, still(m, f"study{books}", lambda c: _study(c, books), 1.2)); c.save(); arch(c, -4.75, -1.65, 2.85, 4.8); c.clip(); market(c, -4.75, .6, 3.0, 5.2, t); c.restore(); [line(c, [(-4.75 + d, -1.65), (-4.75 + d, 3.1)], .06, "#A9713F") for d in (0,)]; line(c, [(-6.2, .9), (-3.3, .9)], .06, "#A9713F")
    if lamp: glow(c, x + .3, 3.0, 7.5, "#FFD257", .55 * lit)
    bird(c, x, desk, k, t, who, lit=lit if lamp else 0, **pose); _desk(c, desk)
    if lamp: rect(c, 0, 0, 17, 10, SHADE, .42 * (1 - lit)); glow(c, x, desk - .2, 5, "#FFE07A", .5 * lit); lamp_(c, x + 2.0, 3.25, lit, 1.15)
def scroll(c, x, y, w, h, grow=1., a=1.):
    """A proclamation, hanging from its roller."""
    hh = h * grow; rect(c, x + .12, y - hh / 2 - .1, w, hh, "#1A0C10", .3 * a); rect(c, x, y - hh / 2, w, hh, CREAM, a); fade(c, x, y - hh / 2, w, hh, [(0, "#C9A06A", .3 * a), (.15, "#FFFFFF", 0), (1, "#C9A06A", .25 * a)]); [(box(c, x, yy, w + .6, .3, .14, "#8A5733", a), disc(c, x - w / 2 - .35, yy, .2, "#C98B2E", a), disc(c, x + w / 2 + .35, yy, .2, "#C98B2E", a)) for yy in (y, y - hh)]
YES, NO = Word("yes", 54, "#FFFFFF"), Word("no", 54, "#FFFFFF")
def _rooms(c):
    for s in (-1, 1): c.save(); c.rectangle(-7.8 if s < 0 else .12, -5, 7.68, 10); c.clip(); c.translate(s * 3.7, 0); fade(c, 0, 0, 8, 10, [(0, "#F6D6A6", 1), (1, "#DB9F78", 1)]); [rect(c, x, 0, .5, 10, "#FBE3BC", .35) for x in np.arange(-4, 4.1, 1.15)]; rect(c, 0, -3.5, 8, 1.6, "#8A5733"); rect(c, 0, -2.72, 8, .12, "#F0C68E"); c.restore()
    rect(c, 0, 0, .34, 10, "#A57747"); rect(c, 0, 0, .14, 10, "#F3DDB2")
def rooms(m, c, L, R, on=1., pL={}, pR={}, mark=0., cross=0., ringR=0.):
    """Both rooms with the wall between them cut open: how likely is a yes, how likely a no? L and R: (yes, no), each 0 to 1. The heights are an illustration."""
    t = m.time; lay(m, c, still(m, "rooms", _rooms, 1.2)); glow(c, -3.6, 2.6, 6.2, "#FFD257", .75 * on)
    for s, (ye, no), p in ((-1, L, pL), (1, R, pR)):
        x = 3.62 * s; heron(c, x - 2.0, -2.7, .92, t, 1, lit=on * (s < 0), **p); s > 0 and rect(c, 3.9, 0, 7.5, 10, SHADE, .40)
        for j, (v, w) in enumerate(((ye, YES), (no, NO))): X = x + .75 + 1.75 * j; h = 4.1 * v; j and s > 0 and glow(c, X, -2.65 + h / 2, 3.2, "#FFFFFF", .8 * ringR); bar(c, X, -2.65, h, 1.25); w.draw(c, X, -3.22)
        lamp_(c, x - 2.0, 3.25, on * (s < 0), .9)
    if mark > .01: u = ease(0, 1, mark); X = -3.62 + .75; coin(c, X, 4.6 - 2.6 * u, .42, clip(3 - 3 * mark) if mark > .7 else 1)
    if cross > .01: X, Y, a = -3.62 + 2.5, 2.35, clip(cross * 3) * clip(3 - 2.6 * cross); sign(c, BAD, X - .65, Y, a, .8, solid=.95)
BAD = Word("bad mark", 46, "#FFFFFF")

def barsin(c, x, h, k=1., a=1.):
    """A white bar standing in a doorway, in front of the clerk."""
    bar(c, x, DY + .02, h, 1.5 * k, a)
def rise(v, full, i=0): return full * ease(0, 1, v - i)
PCT = 5.0 / 25       # in a doorway, one percent is this high, so a whole door is 25 percent


# ---------------------------------------------------------------- twenty-five pairs of doors
def cell(i): return (i % 5 - 2) * 2.82, 2.86 - (i // 5) * 1.52
FAKE = {12: "Claude 3 Opus", 6: "Claude 3.5 Sonnet", 8: "Llama 3 405B", 16: "Grok 3", 18: "Gemini 2.0 Flash"}; FAKE_W = {i: Word(s, 27, CREAM) for i, s in FAKE.items()}
def _gallery(c, tint=STONE):
    _wall(c, tint, 3, ())
    for j in range(5):
        y = 2.86 - 1.52 * j - .52; rect(c, 0, y - .10, 17, .2, "#B98452"); rect(c, 0, y + .01, 17, .05, "#FBE9C4"); [rect(c, x, y - .31, .05, .25, "#A9713F", .8) for x in np.arange(-7.2, 7.3, .24)]
        for i in range(5):
            x = (i - 2) * 2.82
            for s in (-1, 1): fillarch(c, x + .92 * s, y, .84, 1.18, "#F3DDB2"); c.save(); c.translate(x + .92 * s, y); c.scale(.205, .205); leaf(c, 3.1, 5.2); c.restore(); s > 0 and fillarch(c, x + .92, y, .84, 1.18, SHADE, .55); disc(c, x + .92 * s, y + 1.27, .06, "#FFF1B0" if s < 0 else "#5B4E66")
def gallery(m, c, glow_={}, names=0., tint=STONE, env=0., pale=False, look=0., near=False):
    """All the clerks between their two doors. glow_: how bright each left door is, by number. It marks a yes or no, not a size."""
    t = m.time; _gallery(c, tint) if near else lay(m, c, still(m, f"gallery{pale}", lambda c: _gallery(c, tint), 1.2))
    for i in range(25):
        x, y = cell(i); g = glow_.get(i, 0.); glow(c, x - .92, y, 1.0, "#FFD257", .5)
        if g > .01: glow(c, x - .5, y, 1.9, "#FFE07A", .95 * g); box(c, x, y + .12, 2.76, 1.44, .12, None, g, "#FFF3C0", .07)
        bird(c, x, y - .5, .33, t + i, i, 1, lit=.3 + .7 * g, look=look); e = clip(env * 6 - .2 * i)
        0 < e and envelope(c, x + .25, y - .42 + .9 * (1 - ease(0, 1, e)), .20, .1 * np.sin(i), clip(e * 3)) if not pale else (0 < e and (rect(c, x + .25, y - .40, .46, .32, "#FBE7A0", clip(e * 3)), line(c, [(x + .03, y - .25), (x + .25, y - .42), (x + .47, y - .25)], .025, "#B98F3A", clip(e * 3))))
    for i, w in FAKE_W.items(): x, y = cell(i); sign(c, w, x, y - .70, clip(names * 5 - list(FAKE).index(i)), .86, room=2.7)


# ---------------------------------------------------------------- the cardboard office in the ballroom, and the market square
KRAFT, KRAFT2 = "#D9B27C", "#B98A54"
def _ball(c):
    fade(c, 0, 0, 17, 10, [(0, "#F7DDB0", 1), (1, "#E0A97C", 1)]); [pane(c, x, -.9, 1.7, 4.7, 11 + i) for i, x in enumerate((-6.3, -3.15, 0, 3.15, 6.3))]; [rect(c, x, 1, .4, 8, "#EBCB97") for x in (-4.72, -1.57, 1.57, 4.72)]; rect(c, 0, -3.05, 17, 2.7, "#B97A4A"); [line(c, [(x, -1.75), (x * 2.2, -4.5)], .04, "#8A5733", .6) for x in np.arange(-8, 8.1, .9)]; rect(c, 0, -1.72, 17, .1, "#F0C68E")
def board(c, x, y, w, h, up=1., tone=KRAFT):
    """A flat piece of painted cardboard, standing on y. up: it is being lifted into place."""
    with at(c, x, y): c.save(); c.scale(1, max(up, .02)); rect(c, .10, h / 2 - .05, w, h, "#1A0C10", .25); rect(c, 0, h / 2, w, h, tone); [line(c, [(-w / 2 + .1 * i, h), (-w / 2 + .1 * i + .05, h + .07), (-w / 2 + .1 * i + .1, h)], .025, KRAFT2) for i in range(int(w / .1))]; rect(c, 0, h - .06, w, .12, KRAFT2, .5); c.restore()
FIVE = Word("5 p.m.", 40, "#5A3A2C"); XCOMP = Word("Office", 60, "#7A4A2A")
def office(m, c, up=3., x=0., man=1., sun=1., word=True):
    """An office made of painted cardboard, standing in the sunny ballroom. Everybody in it is invented."""
    t = m.time; lay(m, c, still(m, "ball", _ball, 1.2)); [beam(c, q, 5, 1.0, .16 + .04 * np.sin(.6 * t + q)) for q in (-7, -3.4, .2)]
    a, b, d = (ease(0, 1, up - i) for i in range(3)); board(c, x - 3.3, -2.0, 5.4, 4.4, a); board(c, x + 2.7, -2.0, 6.2, 4.4, b, "#E3C08C")
    if a > .9: word and XCOMP.draw(c, x - 4.1, 1.75, .9); box(c, x - 4.6, .35, 1.5, 1.2, .05, "#F6E3BC", 1, KRAFT2, .06); line(c, [(x - 4.6, -.2), (x - 4.6, .9)], .05, KRAFT2); line(c, [(x - 5.3, .35), (x - 3.9, .35)], .05, KRAFT2); [rect(c, x - 2.4, -1.4 + .75 * i, 1.6, .62, KRAFT2, .8) for i in range(3)]; [disc(c, x - 2.4, -1.4 + .75 * i, .07, "#6B4228") for i in range(3)]
    if b > .9: disc(c, x + 4.9, 1.35, .62, "#FBF1DC"); disc(c, x + 4.9, 1.35, .62, "#7A4A2A", 0); c.set_line_width(.08); ink(c, "#7A4A2A"); c.new_path(); c.arc(x + 4.9, 1.35, .62, 0, 7); c.stroke(); line(c, [(x + 4.9, 1.35), (x + 4.9 - .30, 1.35 - .10)], .08, "#5A3A2C"); line(c, [(x + 4.9, 1.35), (x + 4.45, 1.35)], .05, "#5A3A2C")
    if sun * d > .01: sx, sy = x + .7 + .12 * np.sin(1.3 * t), 1.5 + 3 * (1 - d); line(c, [(x + .7, 5), (sx, sy)], .03, "#FBF1DC"); [poly(c, [(sx + .5 * np.cos(u - .2), sy + .5 * np.sin(u - .2)), (sx + .5 * np.cos(u + .2), sy + .5 * np.sin(u + .2)), (sx + .85 * np.cos(u), sy + .85 * np.sin(u))], "#F2A56B") for u in np.arange(10) * PI / 5 + .1 * np.sin(t)]; disc(c, sx, sy, .5, "#F6C98A")
    if man > .01 and b > .9:                                     # the man of the story: a flat figure on a stand
        with at(c, x + 3.1, -2.0): c.save(); c.scale(max(.03, man), 1); poly(c, [(-.8, 0), (.8, 0), (.62, 1.75), (.25, 2.05), (-.25, 2.05), (-.62, 1.75)], "#C49A66"); disc(c, 0, 2.5, .5, "#E3C79A"); line(c, [(-.16, 2.36), (.16, 2.36)], .05, KRAFT2); [disc(c, q, 2.56, .05, "#7A4A2A") for q in (-.17, .17)]; poly(c, [(-.12, 1.95), (.12, 1.95), (.08, 1.1), (-.08, 1.1)], "#A85A55"); c.restore(); rect(c, 0, .06, 1.5 * man, .16, KRAFT2)
def clerkdesk(c, x, y, t, k=1., screen=True, **pose):
    """The heron at its desk, on the floor of the ballroom."""
    with at(c, x, y, k): heron(c, -.7, 1.15, .98, t, 1, **pose); rect(c, .2, .5, 4.6, 1.3, "#8A5733"); rect(c, .2, 1.17, 5.0, .2, "#C48A55"); rect(c, .2, 1.26, 5.0, .04, "#F6D09A"); screen and (box(c, 1.75, 2.15, 1.7, 1.3, .1, "#3A2A35"), box(c, 1.75, 2.15, 1.5, 1.1, .06, "#FFF3DC"), rect(c, 1.75, 1.4, .2, .3, "#3A2A35"), [rect(c, 1.6, 2.5 - .24 * i, .9 - .2 * (i % 2), .08, "#B99B80") for i in range(4)])
def square(m, c, box_=True, post=0.):
    """The market outside: the real one."""
    t = m.time; fade(c, 0, 0, 17, 10, [(0, "#FFF0CE", 1), (1, "#F9D6A2", 1)]); glow(c, -4.5, 3.6, 5, "#FFFFFF", .8)
    with at(c, 0, .9): market(c, 0, 0, 16, 7.2, t)
    rect(c, 0, -3.5, 17, 1.9, "#DDB48A"); [oval(c, -8 + .85 * i + .4 * (j % 2), -2.85 - .38 * j, .36, .12, "#C99B72", .6) for i in range(20) for j in range(4)]
    [bird(c, x + .35 * np.sin(.35 * t + i), -2.7, .62, t, i, f) for i, x, f in ((3, -5.6, 1), (17, 5.7, -1), (22, -1.7, -1))]
    if box_: box(c, 1.0, -2.0, .5, 2.4, .1, "#7A2F33"); box(c, 1.0, -.2, 2.3, 2.6, .5, "#B5524A", 1, "#7A2F33", .08); box(c, 1.0, .45, 1.5, .22, .08, "#3A1A1E"); box(c, 1.0, -.55, 1.3, .8, .06, "#FBF1DC")
def post_(c, x, y, k, t, bag=1., i=15):
    """A real postman, with a bag."""
    bird(c, x, y, k, t, i, -1, up=.35 + .1 * np.sin(3 * t))
    with at(c, x, y, k): h = 2.12 + BIRDS[i][2]; box(c, -.2, h + .08, 1.05, .34, .12, "#7A2F33"); rect(c, -.62, h - .06, .7, .09, "#4B1A20"); line(c, [(-.6, 1.4), (.8, .2)], .10, "#6B4228"); box(c, .95, .35, .95, .8, .12, "#8A5733", 1, "#5E3820", .05); envelope(c, .95, .85, .34, .2, bag)


# ---------------------------------------------------------------- headings
def plate2(a, b, x, y, size=38, color=INK):
    """Two short lines on one plate."""
    g = VGroup(label(a, x, y + .010 * size - .0036 * size, size, color, "BOLD"), label(b, x, y - .010 * size - .0036 * size, size, color, "BOLD")); return VGroup(RoundedRectangle(width=g.width + .6, height=size * .0415 + .34, corner_radius=.16, stroke_width=0, fill_color=NIGHT, fill_opacity=.90).move_to([x, y, 0]), g).set_z_index(22)
def title(self, a, b=None, size=100):
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); return g
def next_card(a, b, size=76): return VGroup(big("Next", 0, 2.0, 44, LAMP), big(a, 0, .45, size), big(b, 0, -1.05, size))
__all__ = [n for n in globals() if not n.startswith("__")]
