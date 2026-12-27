"""Pieces shared by the scenes of 14.1. The clock, `Painted`, `Word`, the strokes and the person come from 12.4's kit.

    wall        the brick wall, which is the map: along it OpenAI's surprise, up it Epoch's index. z=0 is close, z=1 the whole wall
    shelf       the jars: how sure we are that each suspect helps, and behind them "how much?"
    gardener, tortoise, apple, plum, crate, jar and the five tools
Gold only for what surprises. Red only for a wrong prediction. No blue.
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
    def close(self, end):
        """No fade to black: the next scene opens on the same garden."""
        self.until(end); print("animations:", self.renderer.num_plays)
    def show(self, *ms, t=.25): self.play(*[FadeIn(m) for m in ms], run_time=t)
    def cue(self, m, line, word=None, nth=1, d=-.15, t=.5, **k): self.on(line, word, nth, d); self.play(*m.many(**k), run_time=t)


def _under(t): return VGroup(Rectangle(width=t.width + .26, height=t.height + .18, stroke_width=0, fill_color=NIGHT, fill_opacity=.80).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return _under(words(s, 35, SOFT).move_to([-6.62, -3.50, 0], aligned_edge=LEFT))
def src(s): return _under(words(s, 35, SOFT).move_to([6.62, -3.50, 0], aligned_edge=RIGHT))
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
EDGE = "#3A2118"
def line(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    if isinstance(color, str) and color in (GOLDEN, CREAM) and w > .07: line(c, pts, w + .09, EDGE, .85 * a)      # arrows and pegs stay visible on pale brick
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def poly(c, pts, color, a=1.):
    if isinstance(color, str) and color in (GOLDEN, CREAM) and a > .01: ink(c, EDGE, .85 * a); c.set_line_width(.09); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.stroke()
    ink(c, color, a); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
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
    """Large words on a dark plate that fits them, kept inside the frame."""
    k = min(k, 12.5 / w.w); half = (w.w * k + .8 * pad) / 2; x = clip(x, half - 6.72, 6.72 - half)
    if a > .01: box(c, x, y, w.w * k + .8 * pad, w.cap * k + .85 * pad, .28 * pad, NIGHT, solid * a); w.draw(c, x, y, k, a, color)
def title(self, a, b=None, size=112):
    g = VGroup(big(a, 0, .75 if b else 0, size)); b and g.add(big(b, 0, -.85, size * .52, LAMP)); return g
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


# ---------------------------------------------------------------- the wall, which is the map
LEAF, LEAF2, WOOD, PLUM, RUSSET, GOLDEN, CARE, ADDER = "#6F9A4C", "#A9BF62", "#6B4630", "#7B3B63", "#C8553A", "#FFD75E", "#7FA05A", "#E0A04A"
WALL = json.loads((DATA / "wall.json").read_text()); M = {q["name"]: q for q in WALL["models"]}; PATH = WALL["openai_chart"]
def wx(s, z=0.): return lerp(-2.6 + (.904 - s) * 250, (.86 - s) * 49.2, z)
def wy(v, z=0.): return lerp((v - 128.56) * .225 - 1.50, (v - 105) / 70 * 5.7 - 2.25, z)
GROUND = -2.75
SUN = {     # sky above, sky at the horizon, a wash over everything, its strength, the bright side, how strong
    "morning": ("#B9D8CF", "#F6EAD3", "#A9CFC6", .13, "#FFF6DA", .34), "noon": ("#A9D8CB", "#F1F3DC", "#FFFBE8", .10, "#FFFFFF", .26), "honey": ("#F2B56B", "#FBE3AC", "#FF9A34", .20, "#FFD98A", .46), "dusk": ("#57406E", "#EE9A78", "#33204E", .50, "#FFB07A", .22)}
DAY = {"now": "noon"}
GREENS = ("#5F8F57", "#7FAE6A", "#A8C98A", "#4C7A4E")
def lavender(c, x, y, k, r):
    for i in range(16): u = (i - 7.5) / 7.5; h = k * (1 - .35 * u * u) * r.uniform(.8, 1.1); X = x + u * .75 * k; line(c, [(x + .35 * u * k, y), (X, y + h)], .035 * k, "#7E9A6A"); [disc(c, lerp(x + .35 * u * k, X, q), y + h * q, .065 * k, ("#9A80BC", "#B49AD0", "#83699F")[(i + j) % 3]) for j, q in enumerate(np.linspace(.58, 1.02, 6))]
def cabbage(c, x, y, k, r=None):
    with at(c, x, y, k):
        c.save(); c.scale(1, .3); disc(c, .08, -1.4, 1.0, "#1E120E", .35); c.restore()
        for n, R, q in ((9, .80, "#5F9070"), (8, .60, "#7FAE86"), (6, .40, "#A6CB9C")):
            for i in range(n): u = TAU * i / n + R; X, Y = .62 * R * np.cos(u), .44 * R * np.sin(u) + .1; disc(c, X, Y, .50 * R, mix(q, "#2E5140", .28)); disc(c, X, Y + .03, .44 * R, q); line(c, [(0, .1), (1.5 * X, 1.5 * (Y - .1) + .1)], .03, "#DDEBC8", .6)
        disc(c, 0, .14, .24, "#C9E0B0"); disc(c, -.04, .18, .15, "#DDEDC6")
def _brick(c, x0, x1, y0, y1, seed=8):
    r = np.random.default_rng(seed); rect(c, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, "#E2CDB0"); h, w = .36, .92; tones = ("#C98468", "#D9A184", "#B77560", "#E3BC9C", "#A98678", "#D8B08A", "#C2795C", "#CDA091", "#9E7468"); c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    for j in range(int((y1 - y0) / h) + 2):
        for i in range(int((x1 - x0) / w) + 3): x = x0 + w * i - (w / 2) * (j % 2); y = y0 + h * (j + .5); k = tones[r.integers(9)]; box(c, x, y, w - .07, h - .07, .04, mix(k, "#E9CDAE", r.uniform(.05, .45)), 1); r.random() < .4 and box(c, x - .1, y + .09, w * .5, .045, .02, "#FFF0DA", .35)
    for _ in range(9): x, y = r.uniform(x0, x1), r.uniform(y0, y1); [glow(c, x + r.uniform(-.9, .9), y + r.uniform(-.4, .4), r.uniform(.6, 1.3), "#F7E9D2", .34) for _ in range(4)]      # old limewash
    for _ in range(150): x = r.uniform(x0, x1); q = r.random() ** 2; y = lerp(y1, y1 - 1.0, q) if r.random() < .55 else lerp(y0, y0 + .8, q); glow(c, x, y, r.uniform(.10, .30), ("#7E9A50", "#96AE62", "#5F7F46")[r.integers(3)], .50 * (1 - .6 * q))
    c.restore()
def _tint(c, sun):
    _, _, q, a, w, b = SUN[sun]; rect(c, 0, 0, 24, 14, q, a); g = cairo.LinearGradient(-9 if sun != "honey" else 9, 6, 7 if sun != "honey" else -7, -5); g.add_color_stop_rgba(0, *rgb(w), b); g.add_color_stop_rgba(.55, *rgb(w), 0); g.add_color_stop_rgba(1, *rgb("#2C1834"), .16 if sun == "noon" else .26); c.set_source(g); c.rectangle(-12, -7, 24, 14); c.fill()
def _sky(c, sun, y0):
    a, b = SUN[sun][:2]; r = np.random.default_rng(5); fade(c, 0, (y0 + 7) / 2, 24, 7 - y0, [(0, a, 1), (1, b, 1)]); disc(c, {"morning": -7.6, "noon": 2., "honey": 7.4, "dusk": 8.}[sun], y0 + {"morning": 1.6, "noon": 3.4, "honey": 1.1, "dusk": .5}[sun], .55, "#FFF6D6", .9)
    for i in range(5): x = -8.5 + 4.2 * i; y = y0 + 1.25 + .5 * (i % 2); c.push_group(); [disc(c, x + .42 * q, y + .16 * (q % 2), .30 + .08 * (q % 3), mix("#FFFFFF", b, .25)) for q in range(-2, 3)]; box(c, x, y - .16, 2.2, .34, .17, mix("#FFFFFF", b, .25)); c.pop_group_to_source(); c.paint_with_alpha(.6)
def _garden(c, sun, side=True):
    """The whole garden, a good deal larger than the frame: sky, wall with its coping, bed, path and the beds in front."""
    r = np.random.default_rng(4); _sky(c, sun, WALLTOP)
    for i in range(34): x = -11.5 + .7 * i; k = r.uniform(.5, 1.05); [disc(c, x + .4 * q, WALLTOP + .12 + .28 * k * (q % 2), .55 * k, mix("#6E9A6A", SUN[sun][1], .35 + .15 * (i % 3)), 1) for q in range(3)]
    _brick(c, -12, 12, GROUND - .3, WALLTOP)
    for i in range(20): x = -11.4 + 1.2 * i; box(c, x, WALLTOP + .05, 1.16, .26, .06, mix("#CDBBA2", "#A89A86", r.random()), 1, "#8C7C6A", .02); [disc(c, x + r.uniform(-.5, .5), WALLTOP + .17, r.uniform(.05, .12), "#89A35A", .9) for _ in range(3)]
    fade(c, 0, WALLTOP - .22, 24, .3, [(0, "#3A2028", .30), (1, "#3A2028", 0)])
    if side:        # a gate on the left, a greenhouse on the right
        x = -9.0; box(c, x, -.9, 2.5, 4.2, .1, "#D9C6A6"); c.new_path(); c.arc(x, 1.2, 1.25, 0, PI); ink(c, "#D9C6A6"); c.fill(); box(c, x, -1.0, 2.0, 3.9, .05, "#6F9484"); c.new_path(); c.arc(x, .95, 1.0, 0, PI); ink(c, "#6F9484"); c.fill(); [line(c, [(x + q, -2.9), (x + q, 1.6)], .035, "#4E7264") for q in (-.6, -.2, .2, .6)]; [line(c, [(x - 1, y), (x + 1, y)], .10, "#5C8272") for y in (-1.9, .6)]; disc(c, x + .75, -.8, .09, "#D9A448")
        x = 9.1; poly(c, [(x - 1.9, GROUND), (x - 1.9, 1.4), (x, 2.9), (x + 1.9, 1.4), (x + 1.9, GROUND)], mix("#DDEFE0", SUN[sun][1], .4)); [disc(c, x - 1.5 + .5 * i, -2.1 + .5 * (i % 3), .5, ("#7FAE6A", "#5F8F57", "#98BE74")[i % 3], .55) for i in range(7)]; [line(c, [(x + q, GROUND), (x + q, 2.9 - abs(q) * .79)], .07, "#FFFDF2") for q in (-1.9, -1.2, -.6, 0, .6, 1.2, 1.9)]; line(c, [(x - 1.9, 1.4), (x, 2.9), (x + 1.9, 1.4)], .11, "#FFFDF2"); [line(c, [(x - 1.9, y), (x + 1.9, y)], .06, "#FFFDF2") for y in (1.4, 0, -1.3)]
    g = cairo.LinearGradient(-9, 0, 9, 0); [g.add_color_stop_rgba(u, *rgb(k), 1) for u, k in ((0, "#C6A27C"), (.4, "#9A7050"), (.7, "#67452F"), (1, "#3E2A1E"))]
    c.set_source(g); c.move_to(-12, -4.05); c.line_to(-12, GROUND); [c.line_to(x, GROUND + .06 * np.sin(2.1 * x) + .03 * np.sin(5.3 * x)) for x in np.linspace(-12, 12, 150)]; c.line_to(12, -4.05); c.close_path(); c.fill()
    for _ in range(520): x, y = r.uniform(-11, 11), r.uniform(-4.0, GROUND - .06); u = (x + 9) / 18; c.save(); c.translate(x, y); c.scale(1, .5); disc(c, 0, 0, r.uniform(.03, .13), mix(mix("#E3BC8C", "#5E3826", clip(u + .1)), "#1E110E" if r.random() < .5 else "#D9A878", .30), .75); c.restore()
    for i, x in enumerate((-6.75, -5.0, -1.1, 1.6, 3.5, 6.75)): (lavender(c, x, -3.95, .62, r) if i % 5 == 0 else cabbage(c, x, -3.72, .44))
    rect(c, 0, -4.12, 24, .22, "#8A6A48"); line(c, [(-12, -4.03), (12, -4.03)], .04, "#C9A878"); fade(c, 0, -4.8, 24, 1.2, [(0, "#E6D6B4", 1), (1, "#D2BD94", 1)]); [disc(c, r.uniform(-11, 11), r.uniform(-5.3, -4.3), r.uniform(.02, .05), "#A8926C", .7) for _ in range(260)]
    rect(c, 0, -6.2, 24, 1.7, "#7A5638"); [cabbage(c, -10.2 + 1.5 * i, -5.75, .72) for i in range(14) if i % 4 != 3]; [lavender(c, -10.2 + 1.5 * i, -6.1, 1.0, r) for i in range(14) if i % 4 == 3]
    _tint(c, sun); sun == 'dusk' and (glow(c, 9.1, -.3, 4.2, '#FFCB73', .75), glow(c, 9.1, -.8, 1.9, '#FFE9A8', .6))
def _shed(c, sun):
    """The potting shed: painted boards, and a window that shows the time of day."""
    for i in range(24): x = -11.5 + i; box(c, x, 0, .97, 14, .03, mix("#A9B89A", "#8DA088", (i * 7 % 5) / 5)); line(c, [(x - .49, -7), (x - .49, 7)], .035, "#66785F", .8); [line(c, [(x + .2 * np.sin(i + q), 1.6 * q - 5), (x + .2 * np.sin(i + q), 1.6 * q - 4.4)], .025, "#7C8E74", .5) for q in range(8)]
    a, b = SUN[sun][:2]; fade(c, 0, 1.5, 5.2, 4.4, [(0, a, 1), (1, b, 1)]); [disc(c, -2.3 + .75 * i, -.62, .5, mix("#6E9A6A", b, .3), 1) for i in range(7)]; [line(c, q, .15, "#F3EBD6") for q in (((-2.6, -.7), (-2.6, 3.7)), ((2.6, -.7), (2.6, 3.7)), ((-2.6, 3.7), (2.6, 3.7)), ((-2.75, -.7), (2.75, -.7)), ((0, -.7), (0, 3.7)), ((-2.6, 1.5), (2.6, 1.5)))]
    for x in (-5.0, 5.0): line(c, [(x - 1.4, 3.62), (x + 1.4, 3.62)], .10, "#6E5138"); [line(c, [(x - 1 + .5 * i, 3.6), (x - 1 + .5 * i, 3.2)], .03, "#8A6A48") for i in range(5)]
    _tint(c, sun)
def _grass(c, sun):
    r = np.random.default_rng(21); rect(c, 0, 0, 24, 14, "#8DB06A"); [glow(c, r.uniform(-10, 10), r.uniform(-6, 6), r.uniform(1, 2.6), ("#A9C97E", "#74994F")[i % 2], .55) for i in range(50)]
    for _ in range(1500): x, y, q = r.uniform(-11, 11), r.uniform(-6, 6), r.uniform(-.12, .12); line(c, [(x, y), (x + q, y + r.uniform(.16, .38))], .035, ("#6E9450", "#A8C878", "#5C8244")[r.integers(3)], .75)
    for _ in range(60): x, y = r.uniform(-10, 10), r.uniform(-5.5, 5.5); [disc(c, x + .10 * np.cos(u), y + .10 * np.sin(u), .055, "#FFFDF4") for u in np.linspace(0, TAU, 7)[:-1]]; disc(c, x, y, .055, "#F2C64E")
    _tint(c, sun)
def _glass(c, sun):
    """Inside the greenhouse: panes with sky and leaves behind them."""
    a, b = SUN[sun][:2]; r = np.random.default_rng(9); fade(c, 0, 0, 24, 14, [(0, a, 1), (.75, b, 1), (1, "#C9DDB0", 1)]); [glow(c, r.uniform(-10, 10), r.uniform(-6, -1.2), r.uniform(.8, 1.9), ("#7FAE6A", "#A9C97E", "#5F8F57")[i % 3], .55) for i in range(46)]
    [line(c, [(x, -7), (x, 7)], .13, "#FFFDF2", .95) for x in np.arange(-10.5, 11, 3.0)]; [line(c, [(-12, y), (12, y)], .10, "#FFFDF2", .95) for y in (-4.4, -.9, 2.6)]; [poly(c, [(x, 7), (x + .9, 7), (x - 2.6, -7), (x - 3.5, -7)], "#FFFFFF", .13) for x in (-6, 0, 6)]; _tint(c, sun)
PLACES = {"garden": _garden, "shed": _shed, "grass": _grass, "glass": _glass}
WALLTOP = 3.42
def place(m, c, what="garden", sun=None, live=True):
    """One function for every background. what: garden, shed, grass or glass. sun: morning, noon, honey or dusk; without it, the time in DAY."""
    sun = sun or DAY["now"]; lay(m, c, still(m, (what, sun), lambda q: PLACES[what](q, sun), 1.58)); t = m.time
    if live and what in ("garden", "grass"):     # two butterflies, so that the place is never quite still
        for i in range(2): x = 7.5 * np.sin(.13 * t + 2.4 * i); y = 2.2 + 1.1 * np.sin(.5 * t + 3 * i) - 1.6 * i; w = .20 * abs(np.sin(9 * t + i)) + .05; [(disc(c, x + q * w, y + .05, .10, ("#F6E27A", "#FFFFFF")[i]), disc(c, x + q * w * .8, y - .07, .07, ("#F6E27A", "#FFFFFF")[i])) for q in (-1, 1)]; line(c, [(x, y - .1), (x, y + .13)], .035, "#4A3228")
def dusk(c, d):
    """The light of the day going: 0 honey, 1 lamplight."""
    d > .01 and rect(c, 0, 0, 17, 10, "#3A1636", .52 * d)
def leaf(c, x, y, k, turn, color):
    with at(c, x, y, k, turn): fillbez(c, [(0, 0), (.10, .20), (.36, .22), (.60, 0), (.36, -.22), (.10, -.20), (0, 0)], mix(color, "#24401F", .30)); fillbez(c, [(.03, .01), (.12, .17), (.35, .19), (.56, .01), (.36, -.13), (.12, -.13), (.03, .01)], color); line(c, [(.03, 0), (.48, 0)], .024, mix(color, "#F3F0B8", .5), .85)
def blossom(c, x, y, k, t=0.):
    with at(c, x, y, k, .1 * np.sin(t)): [disc(c, .13 * np.cos(u), .13 * np.sin(u), .105, "#F6C6CF") for u in np.linspace(.3, .3 + TAU, 6)[:-1]]; [disc(c, .12 * np.cos(u), .12 * np.sin(u), .080, "#FFF6F4") for u in np.linspace(.3, .3 + TAU, 6)[:-1]]; disc(c, 0, 0, .055, "#EFC24A")
SKIN = [(0, .56), (.16, .80), (.50, .92), (.76, .74), (1.10, .50), (1.08, -.16), (.84, -.58), (.58, -.84), (.26, -.88), (0, -.74), (-.26, -.88), (-.58, -.84), (-.84, -.58), (-1.08, -.16), (-1.10, .50), (-.76, .74), (-.50, .92), (-.16, .80), (0, .56)]
def apple(c, x, y, r=.46, a=1., color=RUSSET, gold=0.):
    """An apple: broad shoulders, a hollow with a short stem, one leaf, a yellow-green cheek."""
    if a < .01 or r < .02: return
    if gold > .01: glow(c, x, y, 3.2 * r, GOLDEN, .75 * gold)
    if a < .99: c.push_group()
    with at(c, x, y, r):
        fillbez(c, SKIN, "#8E1F22"); c.save(); c.scale(.955, .955); bez(c, SKIN); c.clip(); g = cairo.RadialGradient(-.35, .35, .1, 0, 0, 1.25); [g.add_color_stop_rgba(u, *rgb(k), 1) for u, k in ((0, "#EE4B3A"), (.55, "#D22F2C"), (1, "#A32026"))]; c.set_source(g); c.rectangle(-1.3, -1.3, 2.6, 2.6); c.fill()
        c.save(); c.translate(.62, -.02); c.scale(.62, 1); glow(c, 0, 0, 1.05, "#E9E06A", 1); glow(c, .05, 0, .8, "#CFE068", 1); c.restore()
        for i in range(9): u = -.8 + .2 * i; line(c, [(.35 * u, .62), (.95 * u, .1), (.75 * u, -.62)], .035, "#F39A5A" if i > 4 else "#F07A55", .40)
        c.save(); c.translate(0, .66); c.scale(1, .42); glow(c, 0, 0, .62, "#5E2A16", 1); disc(c, 0, .02, .24, "#6B3A1C", .8); c.restore(); c.save(); c.translate(0, -.90); c.scale(1, .5); glow(c, 0, 0, .28, "#4A1A14", .8); c.restore(); c.restore()
        c.save(); c.translate(-.52, .30); c.rotate(.45); c.scale(1, 1.75); disc(c, 0, 0, .15, "#FFF3E2", .85); c.restore(); disc(c, -.66, -.06, .05, "#FFF3E2", .7)
        line(c, [(0, .58), (.03, .84), (.12, 1.10)], .15, "#4A2E1C"); line(c, [(0, .62), (.03, .84), (.11, 1.07)], .07, "#8A6240"); leaf(c, .07, .90, 1.35, .42, "#6FA04A")
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def plum(c, x, y, r=.18, color=PLUM):
    c.save(); c.translate(x, y); c.scale(.88, 1); disc(c, 0, 0, r, color); disc(c, -.32 * r, .34 * r, .30 * r, "#F3C6DC", .55); c.restore(); line(c, [(0 + x, y + r), (x + .25 * r, y + 1.45 * r)], .22 * r, WOOD)
def along(pts, f):
    d = [0.]; [d.append(d[-1] + float(np.hypot(b[0] - a[0], b[1] - a[1]))) for a, b in zip(pts, pts[1:])]; e = d[-1] * clip(f); out = [pts[0]]
    for i in range(1, len(pts)):
        if d[i] <= e: out.append(pts[i]); continue
        q = (e - d[i - 1]) / max(d[i] - d[i - 1], 1e-6); out.append((lerp(pts[i - 1][0], pts[i][0], q), lerp(pts[i - 1][1], pts[i][1], q))); break
    return out
def arm(c, x0, y0, x1, y1, g, t, w=.17, k=1.):
    """One trained branch, woody and tied flat to the wall, from its foot to the place of its apple. g: how far it has grown."""
    if g < .01: return (x0, y0)
    b = min(.75 * k, .5 * (y1 - y0)); P = [(x0, y0), (x0, y0 + .35 * b)] + [(lerp(x0, x1, q * q * (3 - 2 * q)), y0 + .35 * b + .65 * b * q) for q in np.linspace(.1, 1, 9)] + [(x1 + .035 * k * np.sin(3.1 * yy + x0), yy) for yy in np.linspace(y0 + b, y1, 22)[1:]]; Q = along(P, g); n = len(Q); spur = .66 * k; acc = .30 * k; j = 0
    for (a, b_), (d, e), i in zip(Q, Q[1:], range(n)): line(c, [(a, b_), (d, e)], 1.75 * w * lerp(1.25, .72, i / len(P)), "#3E2618")
    for (a, b_), (d, e), i in zip(Q, Q[1:], range(n)): line(c, [(a, b_), (d, e)], 1.25 * w * lerp(1.25, .72, i / len(P)), "#7A5236"); line(c, [(a - .28 * w, b_), (d - .28 * w, e)], .30 * w, "#B08A62", .9)
    for (a, b_), (d, e) in zip(Q, Q[1:]):
        acc += np.hypot(d - a, e - b_)
        if acc > spur:
            acc -= spur; j += 1; q = 1 if j % 2 else -1; h = U[j % 400]; sw = .10 * np.sin(1.4 * t + j * 1.7 + x0); X, Y = d + q * (.30 + .10 * h[0]) * k, e + .20 * k; line(c, [(d, e), (X, Y)], .55 * w, "#3E2618"); line(c, [(d, e), (X, Y)], .34 * w, "#8A6040")
            for i, u in enumerate((.15, 1.15, -.75)): leaf(c, X, Y, (1.02 - .12 * i + .15 * h[1]) * k, (u if q > 0 else PI - u) + sw, (LEAF, LEAF2, "#557E3E")[(i + j) % 3])
            j % 3 == 1 and blossom(c, X + q * .10 * k, Y + .12 * k, 1.05 * k, t + j)
            j % 2 == 0 and (line(c, [(d - .95 * w, e - .20 * k), (d + .95 * w, e - .12 * k)], .055 * k, "#F0DFB4"), line(c, [(d - .95 * w, e - .26 * k), (d + .95 * w, e - .18 * k)], .045 * k, "#D9C08A"))
    return Q[-1]
def tree(c, name, z, t, g=1., ap=1., r=None, splay=0., gold=0.):
    """A model on the wall: its foot stands at its surprise, its apple hangs at its height."""
    q = M[name]; x, y = wx(q["surprise"], z), wy(q["epoch"], z); k = lerp(1, .62, z); X = x + splay * lerp(1, .32, z); r = lerp(.50, .30, z) if r is None else r
    if x < -8 or x > 8: return X, y
    arm(c, x, GROUND + .02, X, y + .55 * r, g, t, .20 * k, k); apple(c, X, y + .03 * np.sin(1.2 * t + x), r * ap, 1, gold=gold); return X, y
SPLAY = {"GPT-4o": -1.1, "o1": .0, "o3": 1.0}
def wires(c, z, a=.8):
    for v in range(110, 181, 10):
        y = wy(v, z)
        if GROUND + .2 < y < WALLTOP - .12: line(c, [(-7.6, y), (7.2, y)], .028, "#5E3A30", a); [disc(c, x, y, .055, "#4A2C24", a) for x in np.arange(-7.4, 7.2, 2.1)]
def wall(m, c, z=0., sun=None): place(m, c, "garden", sun); wires(c, z)
NAME = {n: Word(n, 58, "#4A2A26") for n in ("GPT-4", "GPT-4o", "o1", "o3", "GPT-4.5", "GPT-5", "GPT-6.2 Astra", "GPT-3.5")}
def lab(c, n, x, y, k=1., a=1., turn=0.): note_(c, NAME[n], x, y, k, a, turn)
def rails(c, u, h, v=0.):
    """The two directions of the map: along the bed and up the wall."""
    if u > .01: x = lerp(-5.6, 6.5, u); line(c, [(-5.6, -3.02), (x, -3.02)], .11, CREAM); poly(c, [(x + .30, -3.02), (x - .06, -2.82), (x - .06, -3.22)], CREAM); sign(c, W_SOIL, -2.1, -3.02, clip(3 * u - 2), .92, pad=.55)
    if h > .01: y = lerp(-.85, 3.50, h); line(c, [(-6.65, -.85), (-6.65, y)], .11, CREAM); poly(c, [(-6.65, y + .30), (-6.85, y - .06), (-6.45, y - .06)], CREAM); a = clip(3 * h - 2); sign(c, W_TEST, -4.60, 3.35, a, .92, pad=.55)
LP = {"GPT-4o": (-5.42, -1.50), "o1": (-4.15, 1.30), "o3": (1.05, 2.45), "GPT-4.5": (4.75, 1.62)}
def names4(c, t, l, only=("GPT-4o", "o1", "o3", "GPT-4.5")):
    """The labels of the close view. l: one after the other."""
    for i, n in enumerate(only): x, y = LP[n]; lab(c, n, x, y, .76, clip(3 * l - .6 * i), .025 * np.sin(1.1 * t + i))
W_SOIL, W_TEST = Word("less surprise", 46, CREAM), Word("better tests", 46, CREAM)
PX = [wx(q[1], 1) for q in PATH]
def stand(p): i = min(int(p), len(PX) - 2); return lerp(PX[i], PX[i + 1], ease(0, 1, p - i)) if p < len(PX) - 1 else PX[-1]
def pegs(c, p, color=CREAM, a=1.):
    """OpenAI's chart as pegs in the bed: one at every place its models have stood, up to number p."""
    for i, x in enumerate(PX): u = clip(p - i + .3, 0, .3) / .3; u > 0 and (line(c, [(x, GROUND - .25), (x, GROUND + .42 * u)], .075, color, a), disc(c, x, GROUND + .42 * u, .115, color, a))
def goldup(c, x, a, b, u, s=1.):
    """A gold arrow that grows from height a to height b."""
    if u > .01: z = lerp(a, b, u); line(c, [(x, a), (x, z - .2 * s)], .13 * s, GOLDEN); poly(c, [(x, z + .16 * s), (x - .3 * s, z - .26 * s), (x + .3 * s, z - .26 * s)], GOLDEN)


# ---------------------------------------------------------------- who works here
GARD = dict(hair="#8A5A3A", skin="#E8B088", shirt="#F3E2C2", apron="#6E9455", glasses=0, style="bun")
def gardener(c, x, y, k, t, hands=((-.75, -1.55), (.75, -1.55)), smile=1., look=0., legs=False, a=1., nod=0.):
    if a < .01: return
    person(c, x, y, k, GARD, t, hands, smile, look=look, legs=legs, a=a, nod=nod); bob = .025 * np.sin(1.6 * t + x)
    with at(c, x + .05 * look * k, y + bob + (1.18 - .05 * nod) * k, k, -.05 * look): c.save(); c.scale(1, .30); disc(c, 0, 0, .98, "#C99A4E", a); disc(c, 0, .12, .95, "#EBC67A", a); c.restore(); fillbez(c, [(-.52, .05), (-.52, .55), (-.30, .62), (0, .60), (.30, .62), (.52, .55), (.52, .05), (.3, -.03), (-.3, -.03), (-.52, .05)], "#F2D28A", a); line(c, [(-.52, .12), (-.2, .05), (.2, .05), (.52, .12)], .12, "#B5604C", a)
def tortoise(c, x, y, k, t, walk=1., face=1):
    with at(c, x, y, k):
        c.scale(face, 1); s = walk
        for i, X in enumerate((-.52, .48)): q = .16 * s * np.sin(7 * t + i * PI); line(c, [(X, .22), (X + q, .0)], .24, "#8C8A52"); line(c, [(X + .2, .22), (X + .2 - q, .0)], .24, "#A5A264")
        hx, hy = 1.02 + .04 * np.sin(3 * t), .48 + .05 * np.sin(2.1 * t); line(c, [(.6, .3), (hx, hy)], .22, "#A5A264"); disc(c, hx + .10, hy + .04, .20, "#B4B071"); disc(c, hx + .17, hy + .10, .04, "#2B1A20"); line(c, [(hx + .16, hy - .06), (hx + .27, hy - .04)], .03, "#5E5A34"); poly(c, [(-.8, .28), (-1.05, .16), (-.75, .16)], "#A5A264")
        fillbez(c, [(-.92, .2), (-.86, .78), (-.42, 1.06), (0, 1.06), (.42, 1.06), (.80, .78), (.86, .2), (.5, .10), (-.5, .10), (-.92, .2)], "#7A5230")
        for X, Y, r in ((-.42, .52, .23), (.02, .66, .27), (.44, .50, .22), (-.2, .93, .10), (.24, .92, .10)): poly(c, [(X + r * np.cos(u), Y + r * np.sin(u)) for u in np.linspace(.3, .3 + TAU, 7)[:-1]], "#C79A55"); poly(c, [(X + .6 * r * np.cos(u), Y + .6 * r * np.sin(u)) for u in np.linspace(.3, .3 + TAU, 7)[:-1]], "#E0BB74")


# ---------------------------------------------------------------- the five tools, each about 2 high, middle at (x, y)
def trowel(c, x, y, k=1., turn=.35):
    with at(c, x, y, k, turn): line(c, [(0, .95), (0, .45)], .22, "#A8542F"); line(c, [(0, .45), (0, .1)], .09, "#8A8580"); fillbez(c, [(-.28, .15), (-.34, -.3), (-.25, -.7), (0, -.98), (.25, -.7), (.34, -.3), (.28, .15), (.1, .2), (-.1, .2), (-.28, .15)], "#B9B2A8"); fillbez(c, [(-.24, -.2), (-.26, -.5), (-.15, -.75), (0, -.92), (.15, -.75), (.26, -.5), (.24, -.2), (.1, -.05), (-.1, -.12), (-.24, -.2)], "#4A2A1C")
def lattice(c, x, y, k=1., f=1., color="#E9CFA0"):
    with at(c, x, y, k):
        for i in range(5): u = clip(f * 5 - i); u > 0 and line(c, [(-.8 + .4 * i, -1.0), (-.8 + .4 * i, -.96 + 1.96 * u)], .14, EDGE, .6); u > 0 and line(c, [(-.8 + .4 * i, -.98), (-.8 + .4 * i, -.98 + 1.96 * u)], .10, color)
        for i in range(4): u = clip(f * 5 - i - 1); u > 0 and line(c, [(-.94, -.72 + .48 * i), (-.90 + 1.84 * u, -.72 + .48 * i)], .13, EDGE, .6); u > 0 and line(c, [(-.92, -.72 + .48 * i), (-.92 + 1.84 * u, -.72 + .48 * i)], .09, mix(color, "#A87848", .25))
def shears(c, x, y, k=1., open_=.3, turn=0.):
    with at(c, x, y, k, turn):
        for s in (-1, 1):
            c.save(); c.rotate(s * open_ * .55); fillbez(c, [(0, .02), (s * .26, .3), (s * .26, .75), (s * .02, 1.05), (-s * .06, .7), (-s * .08, .35), (0, .02)], "#C9C4BC" if s > 0 else "#A9A49C"); ink(c, "#B5503A"); c.set_line_width(.17); c.move_to(0, 0); c.curve_to(-s * .42, -.25, -s * .42, -.7, -s * .18, -1.0); c.stroke(); c.restore()
        disc(c, 0, .02, .11, "#6A635C")
def pot(c, x, y, k=1., t=0., fruit=0., g=1.):
    with at(c, x, y, k):
        if g > .02:
            line(c, [(0, -.25), (.03, -.25 + .95 * g)], .08, WOOD)
            for i in range(5): u = clip(g * 5 - i); u > .05 and leaf(c, .01, -.05 + .19 * i, .85 * u, (.5 if i % 2 else PI - .5) + .1 * np.sin(1.5 * t + i), (LEAF, LEAF2)[i % 2])
            apple(c, .04, -.18 + .98 * g, .24 * fruit)
        poly(c, [(-.52, -.25), (.52, -.25), (.36, -1.0), (-.36, -1.0)], "#C4693F"); box(c, 0, -.28, 1.18, .26, .05, "#D98456"); poly(c, [(-.40, -.45), (-.28, -.45), (-.20, -.95), (-.30, -.95)], "#EBA878", .6)
def ladder(c, x, y, h, k=1., turn=0., n=None):
    """Its foot is at (x, y)."""
    with at(c, x, y, k, turn): n = n or max(2, int(h / .55)); [line(c, [(s * .42, -.02), (s * .30, h + .02)], .21, EDGE, .75) for s in (-1, 1)]; [line(c, [(s * .42, 0), (s * .30, h)], .13, "#D9A860") for s in (-1, 1)]; [line(c, [(-lerp(.42, .30, (i + .7) / n), h * (i + .7) / n), (lerp(.42, .30, (i + .7) / n), h * (i + .7) / n)], .10, "#EBC98A") for i in range(n)]
def ladder_icon(c, x, y, k=1.): ladder(c, x, y - 1.0 * k, 2.0, k, .12, 5)
ICON = [lambda c, x, y, k, t: trowel(c, x, y, k), lambda c, x, y, k, t: lattice(c, x, y, k), lambda c, x, y, k, t: shears(c, x, y, k, .3 + .15 * np.sin(2 * t), .2), lambda c, x, y, k, t: pot(c, x, y, k, t), lambda c, x, y, k, t: ladder_icon(c, x, y, k)]


# ---------------------------------------------------------------- the jars
LEVEL = (.80, .50, .65, .60, .80); SUSPECT = [Word(s, 40, CREAM) for s in ("pretraining", "architecture", "practice", "distillation", "thinking")]
def jar(c, x, y, k, f, t, a=1., lit=0., cloth="#D9A14A"):
    """A preserving jar, 2 wide and 2.9 high, standing on y. f: how full of plum jam."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y, k):
        c.save(); c.scale(1, .2); disc(c, .1, 0, 1.15, "#1E0E12", .45); c.restore(); lit > .01 and glow(c, 0, 1.3, 2.6, "#FFD98E", .8 * lit); rounded(c, 0, 1.25, 2.0, 2.5, .34); ink(c, "#FFF1D6", .20 + .12 * lit); c.fill()
        if f > .005:
            c.save(); rounded(c, 0, 1.25, 1.84, 2.34, .28); c.clip(); top = .08 + 2.34 * f; fade(c, 0, top / 2, 2, top, [(0, "#A34E80", 1), (.25, "#7E3560", 1), (1, "#4F1C3E", 1)]); ink(c, "#C77AA4"); c.set_line_width(.07); c.move_to(-1, top); [c.line_to(q, top + .03 * np.sin(4 * q + 2 * t)) for q in np.linspace(-1, 1, 20)]; c.stroke()
            for i in range(9): q = U[300 + i]; Y = .3 + (top - .5) * q[1]; Y < top - .2 and disc(c, -.7 + 1.4 * q[0], Y, .10 + .08 * q[2], "#A85888", .55)
            c.restore()
        rounded(c, 0, 1.25, 2.0, 2.5, .34); ink(c, "#FFF6E0", .75); c.set_line_width(.055); c.stroke(); line(c, [(-.74, .5), (-.74, 1.95)], .12, "#FFFFFF", .45); box(c, 0, 2.62, 1.76, .32, .10, cloth); [line(c, [(-.7 + .28 * i, 2.52), (-.7 + .28 * i, 2.72)], .04, mix(cloth, "#6A3A1E", .4)) for i in range(6)]
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def _table(c):
    for y in (-2.55,): fade(c, 0, y - .22, 17, .44, [(0, "#D9A066", 1), (.3, "#B5733F", 1), (1, "#7A4629", 1)]); line(c, [(-8.5, y), (8.5, y)], .05, "#F6D49A")
    fade(c, 0, -4.0, 17, 2.5, [(0, "#6E3F2A", 1), (1, "#4A2A20", 1)]); [line(c, [(x, -2.8), (x, -5)], .04, "#3A1E18") for x in np.arange(-8, 8.5, 1.35)]
def tabletop(m, c): lay(m, c, still(m, "table", _table))
def can(c, x, y, k, turn, t, drops=1.):
    """A green watering can. Its rose points to the left."""
    if drops > .01: X, Y = x - 1.45 * k, y - (.1 + 1.5 * turn) * k; [disc(c, X - .5 * u * k + .16 * (i % 4 - 1.5) * k, Y - 2.4 * u * u * k, .05 * k, "#E8FAF2", .95 * drops) for i in range(14) for u in ((1.1 * t + i * .39) % 1,)]
    with at(c, x, y, k, turn): ink(c, "#3E6A58"); c.set_line_width(.13); c.new_path(); c.arc(.45, .25, .62, -1.2, 1.9); c.stroke(); line(c, [(-.4, -.25), (-1.3, .45)], .20, "#4E7E6A"); poly(c, [(-1.2, .30), (-1.48, .72), (-1.62, .55), (-1.38, .22)], "#6E9C86"); box(c, 0, 0, 1.15, 1.1, .12, "#5C8F78"); box(c, 0, .5, 1.2, .14, .05, "#7FB09A"); line(c, [(-.4, -.4), (-.4, .35)], .08, "#9CC8B2", .7)
def bench(m, c, sun=None): place(m, c, "shed", sun); lay(m, c, still(m, "table", _table))
W_OURS = Word("level: our judgement", 40, SOFT)
def verdict(c, i, x, y, k, f, t, a=1.):
    """One suspect's jar with its name, and the note that its level is our judgement."""
    if a > .01: jar(c, x, y, k, f, t, a); X = clip(x, -3.85, 3.85); y = max(y, -2.42); box(c, X, y - .78, 6.0, 1.30, .2, NIGHT, .9 * a); SUSPECT[i].draw(c, X, y - .52, 1, a); W_OURS.draw(c, X, y - 1.07, 1, a)
JX = [-5.5 + 2.75 * i for i in range(5)]; W_HELP, W_MUCH, W_OUR = Word("does it help?", 60, CREAM), Word("how much?", 72, CREAM), None
def shelf(m, c, f, icons=1., names=1., front=1., back=0., lamp=0., smear=1., drop=0., z=1.):
    """The potting bench. f: five levels. back: how far the second row has come out of the dark. drop: the front row sinks out of the way."""
    t = m.time; bench(m, c)
    if back > .01:
        rect(c, 0, 0, 17, 10, "#2A1020", .30 * (1 - lamp)); rect(c, 0, 0, 17, 10, "#D98232", .34 * lamp); glow(c, 5.9, -1.6, 9.5, "#FFD27A", .85 * lamp * (1 + .06 * np.sin(9 * t) * np.sin(5.3 * t))); y = .55 - .9 * drop; fade(c, 0, y - .14, 17, .28, [(0, "#D9A066", back), (1, "#7A4629", back)]); [jar(c, x, y, .88, (.035 * smear if i == 4 else 0.), t, back, lamp, "#9A8F7A") for i, x in enumerate(JX)]
    if front > .01:
        for i, x in enumerate(JX): Y = -2.55 - 5.5 * drop; jar(c, x, Y, 1.05, f[i], t + i, front, 0., ("#D9A14A", "#C9785A", "#8FA86A", "#D98456", "#EBC67A")[i]); icons > .01 and ICON[i](c, x, Y + 3.95 + .05 * np.sin(1.3 * t + i), .72 * icons, t + i); names > .01 and SUSPECT[i].draw(c, x, Y - .62, .80, names)


# ---------------------------------------------------------------- paper, crates, packets
def paper(c, x, y, w, h, ws, a=1., turn=0., gap=.72, tone="#FFF6DF", pin=True, top=.75, k=1., left=False):
    """A sheet pinned to the wall. ws: its lines, as Words in dark ink."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y, 1, turn):
        rect(c, .1, -.13, w, h, "#2A0E12", .40); box(c, 0, 0, w, h, .06, tone); fade(c, 0, -h * .25, w, h * .5, [(0, "#E8CFA0", 0), (1, "#E8CFA0", .45)]); z = min([k] + [(w - .7) / q.w for q in ws]); [q.draw(c, -w / 2 + .35 if left else 0, h / 2 - top - gap * i, z, left=left) for i, q in enumerate(ws)]
        if pin: disc(c, .04, h / 2 - .22, .13, "#5A1E1E", .4); disc(c, 0, h / 2 - .18, .13, "#B5503A"); disc(c, -.04, h / 2 - .14, .04, "#FFE3C0")
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def crate(c, x, y, k, t=0., n=10, gold=0., a=1., seed=0):
    """A flat wooden tray with n plums, 2.6 wide and 1.9 high."""
    if a < .01: return
    if a < .99: c.push_group()
    with at(c, x, y, k):
        gold > .01 and glow(c, 0, 0, 2.6, GOLDEN, .85 * gold); box(c, .07, -.09, 2.6, 1.9, .12, "#2A0E12", .40); box(c, 0, 0, 2.6, 1.9, .12, mix("#A8703F", "#E8B23A", gold)); box(c, 0, 0, 2.34, 1.64, .08, mix("#6B4028", "#9A6A1E", gold))
        for i in range(n): X = -.88 + .44 * (i % 5); Y = .36 - .72 * (i // 5); plum(c, X, Y + .025 * np.sin(1.7 * t + i + seed), .215, mix(PLUM, GOLDEN, .92 * gold))
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def plumtree(c, x, y, k, t, fruit=10, g=1., lush=1.):
    """A free-standing plum tree, about 5 high, its foot at (x, y)."""
    with at(c, x, y, k):
        fillbez(c, [(-.30, 0), (-.18, .8), (-.2, 1.4), (-.12, 2.2), (0, 2.3), (.05, 2.3), (.14, 2.2), (.2, 1.4), (.2, .8), (.36, 0), (.1, -.05), (-.1, -.05), (-.30, 0)], WOOD); [line(c, [(0, 1.7), (q, 2.9)], .15, WOOD) for q in (-1.0, .9)]
        for i in range(17): q = U[340 + i]; u = i * 2.4; R = 1.65 * (i / 17) ** .5 * lush; disc(c, R * 1.2 * np.cos(u) + .04 * np.sin(t + i), 3.4 + R * np.sin(u), .72 * lush, mix("#55783C", "#8FAE56", .5 + .5 * np.sin(u + .8) * .8))
        for i in range(70): q = U[(i * 3) % 400]; u = TAU * q[0]; R = 2.1 * q[1] ** .5 * lush; leaf(c, R * 1.15 * np.cos(u), 3.4 + R * np.sin(u), .55, TAU * q[2] + .15 * np.sin(1.3 * t + i), ("#A9BF62", "#6F9A4C", "#C3CF7C")[i % 3])
        for i in range(int(fruit)): u = 2.4 * i + .5; R = 1.75 * ((i + .6) / max(10, fruit)) ** .5 * lush; plum(c, R * 1.15 * np.cos(u), 3.3 + R * np.sin(u) + .02 * np.sin(2 * t + i), .20)
def lamp(c, x, y, k, t):
    with at(c, x, y, k): fl = 1 + .08 * np.sin(11 * t) * np.sin(6.1 * t); glow(c, 0, .5, 3.4 * fl, "#FFD27A", .8); box(c, 0, -.12, 1.0, .22, .06, "#6E4029"); rounded(c, 0, .55, .78, 1.15, .22); ink(c, "#FFF3CC", .55); c.fill(); fillbez(c, [(-.13, .22), (-.2, .5), (-.05, .7), (0, .95 * fl), (.05, .7), (.2, .5), (.13, .22), (.05, .15), (-.05, .15), (-.13, .22)], "#FFF6D0"); box(c, 0, 1.2, .9, .2, .06, "#6E4029"); ink(c, "#6E4029"); c.set_line_width(.07); c.new_path(); c.arc(0, 1.3, .36, 0, PI); c.stroke()
