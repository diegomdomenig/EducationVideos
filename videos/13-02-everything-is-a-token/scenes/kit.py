"""Pieces shared by the scenes of 13.2. The clock, `Painted`, `Word`, the strokes and the people come from 11.6's and 12.4's kits.

    pane, room, board, booths        the painted places: the big window with snow, the telephone exchange, its walnut close up, the three booths
    voice, band                      the real waves of data/exhibit.npz: 36 milliseconds as cords, and the whole sentence as a small band
    strip, tile, codes, card, cat    a list with sockets, a token, a strip of codes, a piece of sound on paper, the cat
Copper, sage, violet and ivory are the four layers. Red is only what's left over or lost. Gold is the chosen entry and the code. No blue.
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
        """The picture stays until the next scene cuts in."""
        self.until(end); print("animations:", self.renderer.num_plays)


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


# ---------------------------------------------------------------- people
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
def back(c, x, y, k, coat, hair, t, phone=0., pack="#7A5A3C", side=1, lit=0.):
    """A traveller from behind."""
    with at(c, x, y + .02 * np.sin(1.5 * t + x), k, .012 * np.sin(1.1 * t + 2 * x)):
        warm = lambda q: mix(q, "#FFD9A0", .28 * lit)
        ink(c, warm(coat)); c.move_to(-1.05, -3.4); c.curve_to(-1.15, -1.2, -1.05, -.1, -.35, .12); c.line_to(.35, .12); c.curve_to(1.05, -.1, 1.15, -1.2, 1.05, -3.4); c.close_path(); c.fill()
        box(c, 0, -1.25, 1.35, 1.75, .3, warm(pack)); box(c, 0, -1.65, 1.0, .72, .15, mix(pack, "#000000", .22)); line(c, [(-.55, -.45), (-.45, .02)], .13, mix(pack, "#000000", .3)); line(c, [(.55, -.45), (.45, .02)], .13, mix(pack, "#000000", .3))
        box(c, 0, .22, .40, .4, .1, warm("#C99A7E")); ink(c, warm(hair)); c.save(); c.translate(0, .72); c.scale(1, 1.12); c.arc(0, 0, .50, 0, 7); c.fill(); c.restore(); box(c, 0, .18, .95, .26, .12, mix(coat, "#FFFFFF", .12))
        if phone > .01: line(c, [(side * .95, -.9), (side * 1.45, -.35)], .30, mix(coat, "#000000", .12)); box(c, side * 1.5, .02, .40, .66, .07, "#F7E8C9", phone); glow(c, side * 1.5, .02, 1.5, "#FFE9BE", .6 * phone)
CALLER = dict(shirt="#B7566A", apron=None, skin="#E8B08E", hair="#4A2A2A", style="bun", glasses=False)
SCRIBE = dict(shirt="#6F8F6A", apron=None, skin="#C98F6B", hair="#2E2226", style="mop", glasses=True); THINKER = dict(shirt="#C98A3E", apron=None, skin="#F0C3A0", hair="#A9A0A6", style="curls", glasses=False); READER = dict(shirt="#8B62A8", apron=None, skin="#8C5A44", hair="#241A20", style="bun", glasses=False)


# ---------------------------------------------------------------- the sound, as it is heard
CORDS = ["#A8623A", "#86AD78", "#8F5FC0", "#F6E6C2"]; NAVY = "#20142A"
SR, WIN = 24000, 864                                           # 36 milliseconds across the frame
_z = np.load(DATA / "exhibit.npz")["waves"] / 32767.; LONG = _z.shape[1] / SR
from scipy.signal import butter, sosfiltfilt
from scipy.ndimage import maximum_filter, gaussian_filter
SMOOTH = sosfiltfilt(butter(4, 2600, fs=SR, output="sos"), _z, axis=1)          # only for the picture: the finest wiggles are left out, so that a cord stays a cord
_pad = np.pad(SMOOTH, ((0, 0), (WIN, WIN)))
_loud = gaussian_filter(maximum_filter(abs(_pad[4]), WIN), 200); GAIN = .97 / (_loud + .006) * ((_loud + .006) / _loud.max()) ** .15          # quiet moments are drawn much larger than they are
def _trigger():
    """Like an oscilloscope: every picture starts where the wave looks most like the one before, so it stands still while it changes."""
    out, last = [], None
    for i in range(int(LONG * 30) + 2):
        mid = int(i / 30 * SR) + WIN; s = mid - WIN // 2
        if last is not None:
            best = max(range(-130, 131, 2), key=lambda d: float(np.dot(_pad[4, s + d:s + d + WIN], last)) if 0 <= s + d < _pad.shape[1] - WIN else -9e9); s += best
        s = int(np.clip(s, 0, _pad.shape[1] - WIN)); last = _pad[4, s:s + WIN]; out.append(s)
    return out
START = _trigger(); REST = 29100 + WIN         # in the "i" of "switchboard"
def look(play=None, drift=0.):
    """Five windows of the wave (one to four layers, and the original), as heights from -1 to 1. play: seconds into the recording; otherwise a slow glide along one vowel."""
    s = START[int(np.clip(play * 30, 0, len(START) - 1))] if play is not None else REST + int(drift % 1500 if drift % 3000 < 1500 else 3000 - drift % 3000)
    return _pad[:, s:s + WIN:4] * GAIN[s + WIN // 2]
XS = np.linspace(-7.6, 7.6, WIN // 4)
def rope(c, xs, ys, w, color, a=1.):
    """A plaited cord: dark edge, matt body, one light strand."""
    if a < .01 or len(xs) < 2: return
    p = list(zip(xs, ys)); line(c, [(x + .03, y - .07) for x, y in p], w * 1.25, NAVY, .35 * a); line(c, p, w * 1.30, NAVY, .85 * a); line(c, p, w, color, a); line(c, [(x, y + w * .20) for x, y in p], w * .22, mix(color, "#FFFFFF", .42), .8 * a)
def voice(c, n, play=None, drift=0., y=.55, h=1.9, red=1., a=1., upto=1., w=.21, true=1.):
    """The original as a thin light line, the sound rebuilt from n lists as a cord, and what is still missing as red threads. n may lie between two numbers."""
    q = look(play, drift); m = max(2, int(len(XS) * upto)); xs = XS[:m]; k = int(np.clip(np.floor(n), 1, 4)); f = clip(n - k); now = (q[k - 1] * (1 - f) + q[min(k, 3)] * f)[:m] * h + y; org = q[4][:m] * h + y
    if k > 1 or f > .01: j = k - 2 + (f > .01); rope(c, xs, q[max(j, 0)][:m] * h + y, w * .7, CORDS[max(j, 0)], a * .85)
    if red > .01:
        for i in range(0, m, 2):
            d = abs(org[i] - now[i])
            if d > .05: line(c, [(xs[i], now[i]), (xs[i], org[i])], .10, WRONG, .28 * red * a * clip(d * 5)); line(c, [(xs[i], now[i]), (xs[i], org[i])], .045, "#FF5A68", red * a * clip(d * 5))
    true > .01 and line(c, list(zip(xs, org)), .06, "#FFFFFF", .9 * true * a)
    rope(c, xs, now, w, mix(CORDS[k - 1], CORDS[min(k, 3)], f), a)
COLS = 150; _e = np.array([[abs(w[int(i * len(w) / COLS):int((i + 1) * len(w) / COLS)]).max() for i in range(COLS)] for w in _z]); _e = (_e / _e[4].max()) ** .7
def band(c, n, play=None, x=0., y=-2.62, w=9.6, h=.44, a=1.):
    """The whole sentence, small, with a light where the sound is now."""
    if a < .01: return
    box(c, x, y, w + .7, 2 * h + .34, .25, NIGHT, .82 * a); k = int(np.clip(round(n), 1, 4)); d = w / COLS
    for i in range(COLS): X = x - w / 2 + d * (i + .5); on = play is not None and (i + .5) / COLS <= play / LONG; H = max(.03, h * _e[k - 1, i]); rect(c, X, y, d * .62, 2 * H, mix(CORDS[k - 1], "#FFFFFF", .55 if on else .06), a)
    if play is not None: X = x - w / 2 + w * clip(play / LONG); line(c, [(X, y - h - .1), (X, y + h + .1)], .06, "#FFFFFF", a); glow(c, X, y, .9, "#FFF3D8", .7 * a)


# ---------------------------------------------------------------- the places
def pine(c, x, y, s, r, col="#3E3A50"):
    for i in range(4): w = s * (.62 - .13 * i); Y = y + s * .42 * i; poly(c, [(x - w, Y), (x + w, Y), (x, Y + s * .72)], mix(col, "#1E1A2C", .15 * (i % 2))); poly(c, [(x - w * .55, Y + s * .30), (x + w * .25, Y + s * .42), (x, Y + s * .72)], "#E9E2F2", .75)
def cottage(c, x, y, k, wall, lit=1.):
    with at(c, x, y, k):
        rect(c, 0, .55, 2.0, 1.1, wall); poly(c, [(-1.25, 1.02), (1.25, 1.02), (.85, 1.95), (-.85, 1.95)], "#F3EDF8"); poly(c, [(-1.25, 1.02), (1.25, 1.02), (1.2, 1.14), (-1.2, 1.14)], "#B9AACB"); rect(c, .5, 2.05, .26, .55, "#7A5560"); rect(c, .5, 2.34, .34, .10, "#F3EDF8")
        for X in (-.55, .55): box(c, X, .56, .46, .50, .04, "#FFD58A", lit); line(c, [(X, .32), (X, .80)], .035, wall); glow(c, X, .56, .9, LAMP, .5 * lit)
        box(c, 0, .36, .34, .70, .04, "#6A3F48")
def _outside(c):
    fade(c, 0, 1.6, 17, 7.6, [(0, "#75689A", 1), (.45, "#A48FBB", 1), (.8, "#D9B2C2", 1), (1, "#F0C9BE", 1)]); r = np.random.default_rng(5)
    for i in range(12): x, y, w = r.uniform(-8, 8), r.uniform(1.0, 4.2), r.uniform(1.5, 4); [(c.save(), c.translate(x + r.uniform(-1, 1), y + r.uniform(-.1, .1)), c.scale(w * r.uniform(.5, 1), r.uniform(.08, .2)), disc(c, 0, 0, 1, "#EBD2DE", .13), c.restore()) for _ in range(4)]
    fillbez(c, [(-9, -5), (-9, -.2), (-6, .9), (-3.5, .1), (-1, -.5), (1.5, .8), (4.5, .3), (6.5, .0), (8, .6), (9, .4), (9, -2), (9, -4), (9, -5)], "#BFAECB")
    fillbez(c, [(-9, -5), (-9, -1.3), (-5, -.5), (-2, -1.1), (1, -1.7), (4, -.7), (9, -1.1), (9, -2), (9, -4), (9, -5)], "#DCD0E4")
    for x, y, s in ((-6.6, -.95, .62), (-5.7, -.85, .8), (5.3, -.95, .8), (6.3, -.95, .66), (-1.6, -1.15, .5), (2.2, -1.3, .5)): pine(c, x, y, s, r)
    for x, y, k, col in ((-3.7, -1.35, .78, "#A65F62"), (-.2, -1.75, .92, "#C08A5E"), (3.6, -1.45, .8, "#8E6A8C")): cottage(c, x, y, k, col)
    fillbez(c, [(-9, -5), (-9, -2.0), (-5, -1.6), (-2, -2.0), (1, -2.3), (4, -1.7), (9, -2.0), (9, -3), (9, -4), (9, -5)], "#F0EAF5")
def _pane(c):
    _outside(c); r = np.random.default_rng(7); W = "#6E4434"
    for s in (-1, 1):                                      # frame and curtains
        rect(c, s * 7.25, 0, .55, 9.6, W); rect(c, s * 6.98, 0, .06, 9.6, "#B07C58"); fillbez(c, [(s * 8.7, 5), (s * 6.0, 5), (s * 6.7, 2.4), (s * 6.4, .4), (s * 6.9, -1.0), (s * 6.8, -2.2), (s * 7.1, -2.6), (s * 7.6, -2.8), (s * 8.7, -2.8), (s * 8.7, -2.8)], "#8E3F5C")
        for i in range(6): x = s * (6.55 + .30 * i); line(c, [(x - s * .25, 5), (x + s * .05, 2), (x, -.5), (x + s * .15, -2.6)], .05, "#6B2A46" if i % 2 else "#B0607C", .7)
    rect(c, 0, 4.1, 17, .55, W); rect(c, 0, 3.80, 17, .06, "#B07C58"); fade(c, 0, -3.62, 17, 2.1, [(0, "#A06A4A", 1), (.14, "#7C4C38", 1), (1, "#4E2C2A", 1)]); rect(c, 0, -2.58, 17, .10, "#D9A878")
    for _ in range(50): x, y, w = r.uniform(-8.5, 7), r.uniform(-4.5, -2.75), r.uniform(1, 5); line(c, [(x, y), (x + w, y + r.uniform(-.02, .02))], r.uniform(.01, .025), "#3E2220" if r.random() < .6 else "#C08A62", r.uniform(.15, .4))
def flakes(c, t, n=170, a=.85, y0=-2.5):
    ink(c, "#FFFFFF", a)
    for i in range(n): q = U[i % 400]; y = 4.4 - ((q[1] * 7 + t * (.35 + .55 * q[2])) % (4.4 - y0)); x = -8 + ((q[0] * 16 + .25 * np.sin(.8 * t + 6 * q[3]) + .12 * t) % 16); c.new_sub_path(); c.arc(x, y, .018 + .045 * q[4], 0, 7)
    c.fill()
def phone(c, x, y, k, t, talk=0.):
    """An old telephone with its earpiece."""
    with at(c, x, y, k):
        c.save(); c.scale(1, .28); disc(c, .1, -.4, 1.15, "#1A0C14", .4); c.restore(); box(c, 0, .12, 1.7, .30, .12, "#2C2026"); box(c, 0, 1.0, .30, 1.7, .1, "#D9A448"); box(c, -.05, 1.0, .07, 1.6, .03, "#FBE2A0"); disc(c, 0, 2.05, .42, "#2C2026"); disc(c, 0, 2.05, .30, "#D9A448"); disc(c, 0, 2.05, .20, "#3A2A2E")
        line(c, [(.1, 1.5), (.62, 1.5)], .10, "#D9A448"); s = .02 * np.sin(38 * t) * talk; box(c, .78 + s, 1.25, .34, 1.1, .14, "#2C2026"); box(c, .78 + s, .72, .52, .28, .1, "#D9A448"); [ (c.new_path(), ink(c, "#FFF3D8", talk * (1 - ((t * 1.2 + i / 3) % 1)) * .8), c.set_line_width(.06), c.arc(.78, .55, .25 + .8 * ((t * 1.2 + i / 3) % 1), -PI * .85, -PI * .15), c.stroke()) for i in range(3) if talk > .01]
def pane(m, c, warm=0., zoom=1., px=0., dim=0.):
    """The big window. warm: how much lamplight there is in the room."""
    t = m.time
    with at(c, px, 0, zoom):
        lay(m, c, still(m, "pane", _pane)); c.save(); c.rectangle(-6.95, -2.52, 13.9, 6.3); c.clip(); flakes(c, t); c.restore()
        for i in range(8): q = U[i + 60]; X, Y = (-3.7, 1.4) if i < 3 else (3.9, 1.35); u = (t * .12 + i / 3) % 1; disc(c, X + .45 + .5 * u + .1 * np.sin(4 * u + i), Y - .85 + 1.3 * u, .07 + .16 * u, "#F3E6EE", .35 * (1 - u))
    warm > .01 and (glow(c, -7.2, 3.6, 9.5, "#FFB45E", .42 * warm), glow(c, 7.4, -3.4, 7.0, "#FF9E5A", .30 * warm)); dim > .01 and rect(c, 0, 0, 16, 9.4, "#2A1A30", dim)


def _walnut(c, base="#7A4A34", y0=4.8, h=9.6, seed=8, n=9):
    r = np.random.default_rng(seed); s = h / n
    for i in range(n):
        y = y0 - i * s; b = mix(base, "#5E3528", r.random() * .7); rect(c, 0, y - s / 2, 17, s, b)
        for _ in range(22): yy = y - r.uniform(.04, s - .04); x0 = r.uniform(-8.5, 7); w = r.uniform(1.5, 6); d = r.uniform(-.05, .05); ink(c, mix(b, "#3A1E18" if r.random() < .6 else "#C48A5C", .5), r.uniform(.15, .45)); c.set_line_width(r.uniform(.01, .03)); c.move_to(x0, yy); c.curve_to(x0 + w * .3, yy + d, x0 + w * .6, yy - d, x0 + w, yy); c.stroke()
        line(c, [(-8.5, y), (8.5, y)], .04, "#2E1814", .8); line(c, [(-8.5, y - .035), (8.5, y - .035)], .015, "#D09A68", .4)
def hole(c, x, y, r, lit=0.): disc(c, x + .02, y - .03, r * 1.15, "#3A2018", .7); disc(c, x, y, r, mix("#C8923E", GOLD, lit)); disc(c, x - r * .15, y + r * .2, r * .72, mix("#EBC473", "#FFF6CF", lit)); disc(c, x, y, r * .55, "#1E1218"); lit > .01 and glow(c, x, y, r * 4, GOLD, .8 * lit)
def _wood(c, x, y, w, h, seed=2, base="#8A5438", n=60):
    """Walnut with its grain."""
    c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); rect(c, x, y, w, h, base); r = np.random.default_rng(seed)
    for _ in range(n): X, Y, W = x - w / 2 + r.uniform(-1, w), y - h / 2 + r.uniform(0, h), r.uniform(.6, 3); line(c, [(X, Y), (X + W, Y)], r.uniform(.01, .03), "#5E3426" if r.random() < .6 else "#C08A5E", .38)
    c.restore()
def _exchange(c, step=.62, r0=.085):
    """The switchboard filling the frame: walnut, plum panels in brass frames, rows of sockets, a row of signal lamps on top."""
    _wood(c, 0, .5, 19, 11, 2, "#85503A", 150)
    for q, X in enumerate((-9.3, -4.65, 0, 4.65, 9.3)):
        box(c, X + .05, .22, 4.42, 6.5, .12, "#3A2018", .55); box(c, X, .28, 4.38, 6.46, .12, "#C8923E"); fade(c, X, .28, 4.24, 6.32, [(0, "#8F5A42", 1), (.55, "#7C4A38", 1), (1, "#653A2E", 1)])
        for i in range(int(3.9 / step) + 1):
            for j in range(int(6.0 / step) + 1): x, y = X - 1.95 + step * i + (3.9 % step) / 2, 3.2 - step * j; disc(c, x + .02, y - .03, r0 * 1.2, "#2E1812", .55); disc(c, x, y, r0, "#C08A4C", .8); disc(c, x - .01, y + .02, r0 * .72, "#DDB070", .7); disc(c, x, y, r0 * .52, "#241210")
    _wood(c, 0, 3.95, 19, .62, 5, "#7A4632", 40); rect(c, 0, 3.63, 19, .06, "#E3B45E"); glow(c, 0, .4, 8.0, "#FFB873", .30); glow(c, -6.5, 3.0, 6.5, LAMP, .30)
def _desk(c):
    fade(c, 0, -4.0, 19, 1.7, [(0, "#C98E60", 1), (.12, "#9A6040", 1), (1, "#5E3630", 1)]); rect(c, 0, -3.17, 19, .08, "#F0C48E"); r = np.random.default_rng(4)
    for _ in range(40): x, y, w = r.uniform(-8.5, 7), r.uniform(-4.6, -3.35), r.uniform(1, 5); line(c, [(x, y), (x + w, y)], r.uniform(.01, .03), "#4A2822" if r.random() < .6 else "#D09A6C", r.uniform(.15, .4))
VIEW = [(1.0, 0., 0.), (1.55, -1.3, .5), (.86, .7, .25)]         # straight on; close, for the lists; from further back, the lamp in the picture
CORD_ = [[(-6.1, 2.9, -7.5, -.9, 0), (6.2, 2.4, 7.4, -1.4, 2), (-6.9, 1.2, -5.9, -3.1, 1)], [(-6.3, 3.1, -7.4, -1.0, 2), (6.5, 2.7, 7.5, -.6, 1)], [(-6.95, 3.3, -7.6, .9, 3), (6.0, 3.1, 7.4, .5, 0)]]
def board(m, c, dim=0., view=0, puss=0., tail=0., lamp_=False):
    """In front of the switchboard: warm light wandering over it, signal lamps that come and go, plugged cords at the edges.
    puss: the cat on the desk, half out of the picture on the right, or on the left if negative. tail: only the tip of a tail, in the same corner."""
    t = m.time; k, X, Y = VIEW[view]; s = still(m, "exchange", _exchange, 1.3)
    with at(c, X + .06 * np.sin(.21 * t), Y, k): lay(m, c, s)
    for i, (x0, y0, x1, y1, q) in enumerate(CORD_[view]): cable(c, x0, y0, x1, y1, CORDS[q], t, i + 3 * view)
    for i in range(13): on = clip(np.sin(.9 * t + 2.4 * i + view)); x, y = -6.6 + 1.1 * i, 3.86; disc(c, x, y, .10, mix("#6A3A2A", "#FFE3A0", on)); glow(c, x, y, .5, LAMP, .6 * on)
    lay(m, c, still(m, "desk", _desk)); lamp_ and lampshade(c, -6.1, -1.45, .95, 1); glow(c, 5.0 * np.sin(.25 * t), 1.6, 6.5, LAMP, .16 + .02 * np.sin(2.3 * t))
    if puss > .01: cat(c, 6.9, -3.45, .95, t, 0, .8, puss)
    if puss < -.01: c.save(); c.translate(-6.9, -3.45); c.scale(-1, 1); cat(c, 0, 0, .95, t, 0, .8, -puss); c.restore()
    if tail > .01: z = .10 * np.sin(1.3 * t); q = np.linspace(0, 1, 16); p = list(zip(7.6 - 1.5 * np.sin(1.75 * q), -3.45 + (.95 + z) * q ** 2.2)); line(c, p, .44, "#B5602A", tail); line(c, p, .35, "#E08A3C", tail); [line(c, p[j:j + 2], .35, "#B5602A", .8 * tail) for j in (6, 9)]; line(c, p[13:], .35, "#F9D9A8", tail)
    dim > .01 and rect(c, 0, 0, 16, 9.4, "#2E1626", dim)
def _room(c):
    fade(c, 0, 0, 17, 10, [(0, "#7A3E5A", 1), (1, "#5C2E4A", 1)])
    for i in range(24):
        for j in range(12): x, y = -8.4 + .75 * i + .37 * (j % 2), 4.6 - .72 * j; poly(c, [(x, y + .16), (x + .09, y), (x, y - .16), (x - .09, y)], "#9C5A74", .7); disc(c, x, y - .28, .025, "#D08A8A", .6)
    # window on the right
    c.save(); c.rectangle(4.05, -.55, 2.7, 4.0); c.clip(); c.translate(5.4, 1.0); c.scale(.62, .62); _outside(c); c.restore()
    for X in (3.98, 5.4, 6.82): rect(c, X, 1.45, .13, 4.2, "#F0DCC0")
    for Y in (-.60, 1.45, 3.52): rect(c, 5.4, Y, 2.95, .13, "#F0DCC0")
    rect(c, 5.4, -.76, 3.3, .20, "#C79A72")
    # the switchboard
    box(c, -1.9, 1.35, 10.3, 5.5, .15, "#4E2C22"); box(c, -1.9, 1.35, 9.9, 5.1, .1, "#8A5438"); r = np.random.default_rng(2)
    for _ in range(90): x, y, w = r.uniform(-6.7, 1.6), r.uniform(-1.1, 3.8), r.uniform(.6, 2.4); line(c, [(x, y), (min(x + w, 2.9), y)], r.uniform(.01, .03), "#5E3426" if r.random() < .6 else "#B87E54", .35)
    for q in range(3): box(c, -5.1 + 3.2 * q, 1.55, 2.95, 4.2, .08, "#6B3E2C", 1, "#C8923E", .05)
    for q in range(3):
        for i in range(6):
            for j in range(8): hole(c, -6.25 + 3.2 * q + .46 * i, 3.30 - .50 * j, .105)
    fade(c, 0, -2.9, 17, 3.2, [(0, "#B9794E", 1), (.10, "#9A6040", 1), (.5, "#6E4030", 1), (1, "#4A2824", 1)]); rect(c, 0, -1.30, 17, .09, "#E9B983")
    for _ in range(70): x, y, w = r.uniform(-8.5, 7), r.uniform(-4.5, -1.5), r.uniform(1, 5); line(c, [(x, y), (x + w, y)], r.uniform(.01, .03), "#4A2822" if r.random() < .6 else "#C98E62", r.uniform(.15, .4))
PLUGS = [(-5.79, 2.3, 0), (-4.41, 1.3, 1), (-2.13, 2.8, 2), (-1.21, .8, 3), (.61, 2.3, 0), (1.99, 1.3, 1), (-3.05, .3, 2)]
def lampshade(c, x, y, k, lit):
    with at(c, x, y, k): line(c, [(0, -1.8), (0, .1), (.35, .6)], .09, "#D9A448"); box(c, 0, -1.85, .9, .16, .06, "#D9A448"); lit > .01 and glow(c, .3, .15, 4.8, LAMP, .75 * lit); fillbez(c, [(-.55, .25), (-.5, .75), (-.1, .98), (.35, .98), (.8, .98), (1.2, .75), (1.25, .25), (.7, .18), (0, .18), (-.55, .25)], "#4F8A62"); line(c, [(-.5, .24), (1.2, .24)], .07, mix("#7A6A50", "#FFF2C4", lit)); line(c, [(-.25, .75), (.35, .88)], .05, "#A9D0A8", .8)
def cat(c, x, y, k, t, eye=0., tail=0., a=1.):
    """Ginger, curled up. eye: the one that opens."""
    if a < .01: return
    G, D, L = "#E08A3C", "#B5602A", "#F9D9A8"; b = 1 + .022 * np.sin(1.5 * t); a < .99 and c.push_group()
    with at(c, x, y, k):
        c.save(); c.scale(1, .16); disc(c, .1, -.4, 2.35, "#1A0C14", .45); c.restore(); c.save(); c.scale(1, b)
        fillbez(c, [(-2.05, .02), (-2.25, .75), (-1.5, 1.55), (-.3, 1.62), (1.0, 1.70), (2.1, 1.2), (2.15, .25), (2.1, -.05), (1.4, -.04), (0, -.04), (-1.4, -.04), (-1.9, -.04), (-2.05, .02)], G)
        for i, X in enumerate((-.25, .30, .85, 1.35)): c.new_path(); ink(c, D, .85); c.set_line_width(.15); c.move_to(X, 1.60 - .10 * abs(i - 1)); c.curve_to(X + .22, 1.35, X + .28, 1.15, X + .18, .92 - .05 * i); c.stroke()
        c.restore(); sw = .16 * tail * np.sin(3.2 * t); ink(c, D); c.set_line_width(.42); c.move_to(1.95, .28); c.curve_to(1.6, -.02, .6, .0 + sw * .3, -.35, .10 + sw); c.stroke(); ink(c, G); c.set_line_width(.33); c.move_to(1.95, .30); c.curve_to(1.6, .02, .6, .03 + sw * .3, -.35, .12 + sw); c.stroke(); disc(c, -.38, .12 + sw, .18, L)
        hx, hy = -1.45, .72 + .012 * np.sin(1.5 * t); [poly(c, [(hx + q * .60, hy + .30), (hx + q * .56, hy + .98), (hx + q * .10, hy + .58)], G) for q in (-1, 1)]; [poly(c, [(hx + q * .52, hy + .42), (hx + q * .50, hy + .82), (hx + q * .22, hy + .56)], "#F0A9A0") for q in (-1, 1)]
        c.save(); c.translate(hx, hy); c.scale(1.12, .92); disc(c, 0, 0, .68, G); c.restore(); [line(c, [(hx + q, hy + .60), (hx + q * .8, hy + .34)], .09, D, .9) for q in (-.2, 0, .2)]
        c.save(); c.translate(hx, hy - .24); c.scale(1.25, .85); disc(c, 0, 0, .30, L); c.restore(); poly(c, [(hx - .07, hy - .08), (hx + .07, hy - .08), (hx, hy - .17)], "#C9645A"); [line(c, [(hx + q * .22, hy - .20), (hx + q * .78, hy - .14 + .10 * j)], .016, "#FFF6E4", .9) for q in (-1, 1) for j in (-1, 0, 1)]
        for q in (-1, 1):
            X = hx + q * .30; e = eye if q == 1 else 0
            if e > .05: c.save(); c.translate(X, hy + .08); c.scale(1, clip(e)); disc(c, 0, 0, .155, GOLD); disc(c, 0, 0, .06, "#2A1420"); c.restore(); glow(c, X, hy + .08, .7, GOLD, .6 * e)
            else: c.new_path(); ink(c, "#5A2A1C"); c.set_line_width(.05); c.arc(X, hy + .13, .14, PI * 1.12, PI * 1.88); c.stroke()
    if a < .99: c.pop_group_to_source(); c.paint_with_alpha(clip(a))
def cable(c, x0, y0, x1, y1, col, t, i=0, a=1.):
    s = .06 * np.sin(.9 * t + i); X = np.linspace(0, 1, 24); rope(c, lerp(x0, x1, X), lerp(y0, y1, X) - (1.0 + s) * np.sin(PI * X) * .8, .13, col, a); box(c, x0, y0 + .02, .17, .40, .05, "#E8C27A", a); disc(c, x0, y0, .06, "#FFF0C4", a)
def room(m, c, light=1., cat_=1., eye=0., tail=0., zoom=1., px=0., py=0., cx=-1.2):
    """The exchange. light: the lamp. cat_: how far one can make out the cat."""
    t = m.time
    with at(c, 0, 0, zoom):
        c.translate(px, py); lay(m, c, still(m, "room", _room)); c.save(); c.rectangle(4.05, -.5, 2.7, 3.95); c.clip(); c.translate(5.4, 1); c.scale(.5, .8); flakes(c, t, 90, .9, -3.6); c.restore(); glow(c, 5.4, 1.2, 4.2, "#D9C6EE", .30)
        for i, (x, y, k) in enumerate(PLUGS): cable(c, x, y, -6.6 + 1.55 * i, -1.35, CORDS[k], t, i)
        lampshade(c, -6.35, -.30, .95, light); cat(c, cx, -2.35, 1.12, t, eye, tail, cat_); rect(c, 0, 0, 20, 12, "#2B1838", .55 * (1 - light))
        if eye > .05: X, Y = cx - 1.15 * 1.12, -2.35 + 1.12 * (.80 + .012 * np.sin(1.5 * t)); glow(c, X, Y, .9, GOLD, .8 * eye); c.save(); c.translate(X, Y); c.scale(1.12, 1.12 * clip(eye)); disc(c, 0, 0, .155, GOLD); disc(c, 0, 0, .06, "#2A1420"); c.restore()
    glow(c, -4.8, 1.0, 8.5, LAMP, .22 * light)


def horn(c, x, y, k, t, out=0.):
    """The machine with the big brass horn, its mouth on the left."""
    with at(c, x, y, k): fillbez(c, [(-1.9, 1.7), (-.8, 1.2), (-.2, .5), (1.0, .4), (1.0, .2), (1.0, -.2), (1.0, -.4), (-.2, -.5), (-.8, -1.2), (-1.9, -1.7), (-2.1, -.6), (-2.1, .6), (-1.9, 1.7)], "#D9A448"); fillbez(c, [(-1.9, 1.7), (-2.3, .9), (-2.3, -.9), (-1.9, -1.7), (-1.5, -.9), (-1.5, .9), (-1.9, 1.7)], "#6B3E2C"); line(c, [(-1.2, 1.15), (-.2, .36), (.9, .26)], .08, "#FFF0C4", .8); box(c, 2.0, 0, 2.3, 2.7, .2, "#5E3426", 1, "#C8923E", .08); [disc(c, 1.3 + .47 * i, .85 - .85 * j, .11, mix("#8A6A50", "#FFE3A0", .5 + .5 * np.sin(3 * t + i + 2 * j))) for i in range(4) for j in range(3)]


# ---------------------------------------------------------------- lists, tokens, paper
BIG = lambda s, size=60, color=CREAM, **k: Word(s, size, color, **k)
mins = lambda v: ("\u2212" if v < 0 else "") + str(abs(v))
LISTS = [[-100, -50, 0, 50, 100], [-20, -10, 0, 10, 20], [-4, -2, 0, 2, 4]]; STEP = [50, 10, 2]; LW = [[Word(mins(v), 58, CREAM) for v in l] for l in LISTS]; GAP = 1.24
def spot(i, v): return -.30 + v / STEP[i] * GAP
def plug(c, x, y, k, col, a=1.):
    """A plug that points to the left, its tip at (x, y)."""
    if a > .01: line(c, [(x, y), (x + .42 * k, y)], .13 * k, "#FFF0C4", a); box(c, x + .75 * k, y, .72 * k, .40 * k, .1 * k, col, a, NAVY, .04 * k); [line(c, [(x + (.6 + .12 * j) * k, y - .14 * k), (x + (.6 + .12 * j) * k, y + .14 * k)], .03 * k, mix(col, "#000000", .3), a) for j in range(3)]
def strip(c, i, x, chosen=None, lit=1., a=1., up=1.):
    """List number i, its five sockets on a brass plate, numbers to the left."""
    if a < .01: return
    y0 = -.30 + 9 * (1 - up); box(c, x + .10, y0 - .10, 1.50, 6.30, .28, "#1E1018", .5 * a); box(c, x, y0, 1.50, 6.30, .28, "#C8923E", a); box(c, x, y0, 1.32, 6.12, .22, "#E3B45E", a); box(c, x - .50, y0, .09, 5.7, .04, "#FFE9B4", .7 * a)
    for v, w in zip(LISTS[i], LW[i]):
        y = y0 + v / STEP[i] * GAP; on = lit if v == chosen else 0.; hole(c, x, y, .37, on); box(c, x - .92 - w.w / 2, y, w.w + .24, .82, .14, NIGHT, .55 * a); w.draw(c, x - .92 - w.w / 2, y, a=a, color=mix(CREAM, GOLD, on))
def tile(c, w, x, y, k=1., a=1., gold=0., wide=1.5, high=1.5, turn=0.):
    """A token, as in 2.11: a rounded tile with a light edge."""
    if a < .01: return
    with at(c, x, y, k, turn): gold > .01 and glow(c, 0, 0, max(wide, high) * 1.25, GOLD, .75 * gold * a); box(c, .05, -.09, wide, high, .22, "#160C16", .5 * a); box(c, 0, 0, wide, high, .22, "#33273B", a, mix("#F5F5F5", GOLD, gold), .07); w and w.draw(c, 0, 0, a=a, color=mix("#F5F5F5", GOLD, gold), room=wide - .3)
def paper(c, x, y, w, h, a=1., turn=0., k=1.):
    c.save(); c.translate(x, y); c.rotate(turn); c.scale(k, k); rect(c, .08, -.11, w, h, "#1A0C10", .42 * a); rect(c, 0, 0, w, h, CREAM, a); fade(c, 0, 0, w, h, [(0, "#FFFFFF", .25 * a), (1, "#B98F5C", .14 * a)]); c.restore()
def card(c, i, x, y, w=2.0, h=1.8, a=1., turn=0., color=PENCIL, k=1., n=4):
    """Piece number i of the real sound, six milliseconds of it, on paper."""
    if a < .01: return
    paper(c, x, y, w, h, a, turn, k); s = WIN + (8300, 4700, 10900, 1300, 14500, 38200, 22500, 18200, 29000)[i % 9]; q = _pad[4, s:s + 144:4] * GAIN[s]
    with at(c, x, y, k, turn): line(c, list(zip(np.linspace(-w * .44, w * .44, len(q)), np.clip(q, -.95, .95) * h * .44)), .075, color, a)
_cc = np.random.default_rng(21); CODE = _cc.integers(0, 1024, (8, 240)); SHADE = _cc.uniform(-.38, .42, (8, 240))
def codes(c, x, y, n, cell=.42, rows=8, first=0, a=1., cols=None, gap=.05, hot=None):
    """A strip of codes, one column for each sliver of sound, one row for each list. x is its left edge, y its middle. n may be a fraction: the last column is on its way."""
    for j in range(int(np.ceil(n))):
        f = clip(n - j)
        for r in range(rows):
            col = (cols or CORDS)[(r // 2) % 4]; s = SHADE[r, (j + first) % 240]; k = mix(col, "#FFFFFF" if s > 0 else "#1E1018", abs(s)); X, Y = x + (j + .5) * cell, y + ((rows - 1) / 2 - r) * cell; box(c, X, Y + (1 - f) * .8, cell - gap, cell - gap, cell * .14, k, a * f)
def bars(c, x, y, v, w=.42, h=2.0, a=1., pick=None, lit=0.):
    """White probability bars."""
    for i, p in enumerate(v): rect(c, x + i * w * 1.35, y + h * p / 2, w, h * p, mix("#F5F5F5", GOLD, lit if i == pick else 0), a); i == pick and lit > .01 and glow(c, x + i * w * 1.35, y + h * p, 1.0, GOLD, .7 * lit)
def person_wave(seed, xs, t=0.):
    """A drawn voice, not a recording: syllables of a smooth wave."""
    r = np.random.default_rng(seed); f = r.uniform(2.2, 3.4, 3); p = r.uniform(0, 6, 5); e = np.clip(.55 + .5 * np.sin(.95 * xs + p[0]) + .25 * np.sin(2.1 * xs + p[1]), .06, 1.1); return e * (np.sin(f[0] * 3 * xs + p[2]) * .6 + .4 * np.sin(f[1] * 5 * xs + p[3]))
def lift(u):
    """0 to 1 to a place on its way in from below."""
    return -7 * (1 - ease(0, 1, u))
def play(v): return None if v["p"] < 0 else v["p"]
def reel(self, P, key, n=None):
    """The recording and its picture: the cord goes quiet, then moves with the sound from its first moment to its last."""
    self.until(self.T[key] - .28); self.play(P.to("h", .04), run_time=.25); self.until(self.T[key]); P.set(p=0.); self.play(P.to("p", LONG, rate_func=linear), P.to("h", 1, rate_func=squish_rate_func(smooth, 0, .06)), run_time=LONG)
    self.play(P.to("h", .04), run_time=.15); P.set(p=-1.); self.play(P.to("h", 1), run_time=.35)


def arrow(c, x0, y0, x1, y1, w=.09, color=CREAM, a=1.):
    if a < .01: return
    d = np.hypot(x1 - x0, y1 - y0); u, v = (x1 - x0) / d, (y1 - y0) / d; line(c, [(x0, y0), (x1 - .2 * u, y1 - .2 * v)], w, color, a); poly(c, [(x1, y1), (x1 - .34 * u - .19 * v, y1 - .34 * v + .19 * u), (x1 - .34 * u + .19 * v, y1 - .34 * v - .19 * u)], color, a)
def net(c, x, y, w, h0, h1, t, a=1., layers=3):
    """A small network: a tapered brass case with dots and threads. h0, h1: its height on the left and on the right."""
    if a < .01: return
    poly(c, [(x - w / 2, y + h0 / 2), (x + w / 2, y + h1 / 2), (x + w / 2, y - h1 / 2), (x - w / 2, y - h0 / 2)], "#4B2438", a); line(c, [(x - w / 2, y + h0 / 2), (x + w / 2, y + h1 / 2), (x + w / 2, y - h1 / 2), (x - w / 2, y - h0 / 2), (x - w / 2, y + h0 / 2)], .08, "#E3B45E", a); P = []
    for j in range(layers): u = (j + .5) / layers; H = lerp(h0, h1, u) * .72; n = max(2, int(round(H / .5)) + 1); P.append([(x - w / 2 + u * w, y + H * (i / (n - 1) - .5)) for i in range(n)])
    for A, B in zip(P, P[1:]): [line(c, [p, q], .022, "#F0C48E", .5 * a) for p in A for q in B]
    for j, A in enumerate(P): [disc(c, *p, .095, mix("#9A6A50", "#FFE9B0", clip(.5 + .6 * np.sin(4 * t - 1.7 * j + i))), a) for i, p in enumerate(A)]
