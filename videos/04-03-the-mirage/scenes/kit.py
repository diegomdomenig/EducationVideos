"""Pieces shared by the scenes of 4.3.

    VoiceScene      self.on("c1", "gentler") waits for a spoken word, self.off(...) fades things out, self.finish(END) ends the scene
    Painted         a full-frame cairo picture repainted from its numbers: m["a"], m.to("a", 1), m.set(a=1). m.time is its own clock
    gem, brick      the gold dot of 4.1, the gold brick of 1.1
    road            4.1's line, drawn as a sinking beam over gridlines
    PARAMS, WHOLE, DIGIT, EX, BAD, fifty(...)     our twelve networks and the number they read
Gold is the harsh ruler and surprise, white the gentle ruler and a chance, red a mistake. No blue.
"""
import collections, json, pathlib, sys
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *
from scipy.interpolate import PchipInterpolator

HEARD = json.loads((DATA / "word_times.json").read_text()); FIG = json.loads((DATA / "paper_figures.json").read_text())
SOFT, EDGE, PANEL = "#B9C0D0", "#59617A", "#0E1017"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class VoiceScene(TimedScene):
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def off(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def swap(self, *ins, keep=(), t=.5):
        """Everything else leaves while the next picture arrives, so that the screen is never empty."""
        ms = [m for m in self.mobjects if m not in keep and m not in ins and not isinstance(m, ValueTracker)]
        for m in ms:
            if not isinstance(m, Painted): m.clear_updaters()
        # a painted picture covers the frame, so it comes in before the old one has gone and there's no dark moment
        over = any(isinstance(m, Painted) for m in ins); out, come = (lambda a: smooth(float(np.clip(1.8 * a - .8, 0, 1))), lambda a: smooth(min(1., 1.6 * a))) if over else (lambda a: smooth(min(1., 1.4 * a)), lambda a: smooth(max(0., 1.5 * a - .5)))
        # ... and then labels take turns, so that two of them never cross
        off, on = (lambda a: smooth(min(1., 2 * a)), lambda a: smooth(max(0., 2 * a - 1))) if over else (out, come)
        self.play(*[FadeOut(m, rate_func=out if isinstance(m, Painted) else off) for m in ms], *[FadeIn(m, rate_func=come if isinstance(m, Painted) else on) for m in ins], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- painting with cairo
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.):
    if a > .004 and len(pts) > 1: ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.):
    if a > .004: ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.):
    if a > .004: ink(c, color, a); c.arc(x, y, r, 0, 7); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def gem(c, x, y, r=.12, a=1., color=GOLD):
    if a < .004: return
    glow(c, x, y, r * 3.2, color, .34 * a); k = rgb(color); g = cairo.RadialGradient(x - .3 * r, y + .35 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(.45, *k, a); g.add_color_stop_rgba(1, *(k * .72), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def brick(c, x, y, w, h, a=1.):
    """A gold brick with its lower left corner at (x, y)."""
    if a < .004 or w < .004: return
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgb("#C9A24A"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); c.set_source(g); c.rectangle(x, y, w, h); c.fill()
def curve_under(c, pts, y0, color, a=.12):
    g = cairo.LinearGradient(0, max(p[1] for p in pts), 0, y0); g.add_color_stop_rgba(0, *rgb(color), a); g.add_color_stop_rgba(1, *rgb(color), 0); c.move_to(pts[0][0], y0); [c.line_to(*p[:2]) for p in pts]; c.line_to(pts[-1][0], y0); c.close_path(); c.set_source(g); c.fill()


class Painted(ImageMobject):
    """fn(m, c, v) paints on a cairo context whose y runs upwards. Texts never go in here: they are Manim labels on top."""
    def __init__(self, fn, start=0., z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn = fn; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time = start
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px)
        self.fn(self, c, {k: t.get_value() for k, t in self.v.items()}); s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty((self.H, self.W, 4), np.uint8)
        for i in range(0, self.H, 40): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        self.base = out; return self.show()
    # FadeIn and FadeOut work through k, because a repainted picture would forget a fade written into its pixels
    k = 1.
    def show(self):
        if self.k > .999: self.pixel_array = self.base; return self
        self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
    def set_opacity(self, alpha, family=True): self.k = float(alpha); return self.show()
    def fade(self, darkness=.5, family=True): return self.set_opacity(1 - darkness)
    def interpolate_color(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return self.show()


_ruler = ruler
def ruler(color, label, x, y0, y1, width=1.0, marks=("0", "20", "40", "60", "80", "100"), size=36, num=25):
    """style.py's ruler with labels that can be read on a phone."""
    yv = lambda v: y0 + v * (y1 - y0); n = 10 * (len(marks) - 1)
    g = VGroup(RoundedRectangle(width=width, height=y1 - y0 + .42, corner_radius=.09, stroke_color=color, stroke_width=2.2, fill_color=interpolate_color(ManimColor(BG), ManimColor(color), .10), fill_opacity=1).move_to([x - width / 2, (y0 + y1) / 2, 0]))
    for k in range(n + 1): g.add(Line([x - (.24 if k % 10 == 0 else .15 if k % 5 == 0 else .08), yv(k / n), 0], [x, yv(k / n), 0], stroke_width=2.2 if k % 10 == 0 else 1.2, color=color))
    for k, w in enumerate(marks): g.add(words(w, num, color, "SEMIBOLD").move_to([x - .60, yv(10 * k / n), 0]))
    t = words(label, size, color, "SEMIBOLD"); return g.add(t.move_to([x - width + t.width / 2, y1 + .60, 0]))
def cite(s): return words(s, 21, SOFT).move_to([6.75, -3.74, 0], aligned_edge=RIGHT)
def tag(s="illustration"): return words(s, 21, SOFT).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    """A label with a dark plate behind it, for busy pictures."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)


# ---------------------------------------------------------------- 4.1's line
RX = np.linspace(-5.4, 5.6, 9); RY = lambda x: 2.35 - .40 * (x + 5.4)
def road(m, c, v):
    """n gold dots on a sinking beam, a dashed ring for the next one, which lands when land goes to 1. steps: the line made of small jumps."""
    a = v.get("a", 1.); n = v["n"]
    for x in RX: stroke(c, [(x, -3.0), (x, 3.0)], .018, "#394052", a)
    for y in np.arange(-3.0, 3.1, 1.): stroke(c, [(-5.95, y), (6.15, y)], .014, FAINT, a)
    end = np.interp(n, np.arange(10), [RX[0] - .4, *RX])
    if v.get("steps", 0) > .004:
        s = v["steps"]; r = np.random.default_rng(5); k = 90; w = r.uniform(.3, 1.7, k); xs = -5.8 + 11.6 * np.cumsum(w) / w.sum(); ys = RY(np.r_[-5.8, xs]); p = [(-5.8, ys[0])]
        for i in range(k): p += [(xs[i], ys[i]), (xs[i], ys[i + 1])]
        stroke(c, p, .05, GOLD, a * s); [disc(c, xs[i], ys[i + 1], .045 * (1 + .8 * np.sin(5 * m.time + 2.4 * i)), "#FFFFFF", a * s) for i in range(k)]
    keep = 1 - .8 * v.get("steps", 0); stroke(c, [(-5.8, RY(-5.8)), (end, RY(end))], .16, INK, .10 * a * keep); stroke(c, [(-5.8, RY(-5.8)), (end, RY(end))], .055, INK, a * keep)
    for i in range(8): gem(c, RX[i], RY(RX[i]) + 1.2 * (1 - ease(i, i + 1, n)), .19, a * keep * float(np.clip(n - i, 0, 1)))
    q = v.get("ring", 0)
    if q > .004:
        x, y = RX[8], RY(RX[8]); stroke(c, [(RX[7], RY(RX[7])), (x, y)], .03, GOLD, .5 * a * q)
        for j in range(10): ink(c, GOLD, a * q); c.set_line_width(.055); c.new_path(); c.arc(x, y, .36 * (1 + .06 * np.sin(4 * m.time)), j * np.pi / 5 + .5 * m.time, j * np.pi / 5 + .38 + .5 * m.time); c.stroke()
        gem(c, x, y + 3.5 * (1 - v.get("land", 0)), .22, a * float(np.clip(5 * v.get("land", 0), 0, 1)))


# ---------------------------------------------------------------- the twelve networks of the opening, and the number they read
_by = collections.defaultdict(list)
for _r in json.loads((DATA / "read_digits.json").read_text())["models"]: _by[_r["params"]].append(_r)
PARAMS = sorted(_by); WHOLE = np.array([np.mean([r["exact"]["50"] for r in _by[p]]) for p in PARAMS]); DIGIT = np.array([np.mean([r["digit"] for r in _by[p]]) for p in PARAMS])
EX = json.loads((DATA / "example_number.json").read_text()); BAD = np.array(EX["wrong"], bool); LX = np.log(PARAMS)


IMG = np.load(DATA / "scene_images.npz")
def fifty(height=.5, across=25, dx=.47, dy=.56, y=-2.62):
    """The fifty digits of the example, in rows."""
    return VGroup(*[ink_shape(im, height).move_to([(k % across - (across - 1) / 2) * dx, y - dy * (k // across), 0]) for k, im in enumerate(IMG["example"])])
def wide_ruler():
    """The harsh ruler, lying across the whole frame."""
    b = _ruler(GOLD, "", 0, -3.0, 3.0, width=.95)[:-1].rotate(-PI / 2).move_to([0, 0, 0]).scale(1.95); b[0].set_fill(opacity=1).stretch(1.035, 0)
    for o in b[52:]: o.rotate(PI / 2).scale(.82).shift(UP * .12)
    return b
