"""Pieces shared by the scenes of 4.2.

    Painted         a full-frame cairo picture repainted from its numbers; m.time is its own clock
    slab            a budget as a sheet of woven light: height is the model, width the text, area the bill
    Map             budget across, best model size up, both by powers of ten; its window can move (x0, x1, y0, y1)
    DOTS, dots      the best sizes per budget of Porian et al. 2024, Figure 1, moving from one set of choices to the next
    suspect         the four suspects: cooling, table, warm, text
    Clocked         self.at("c1", 2.4) waits until 2.4 s into line c1
Gold is the line under test. OpenAI is copper, DeepMind silver. Red is for a slip. No blue.
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

TEAM = ThreadPoolExecutor(3)
SOFT, NODE, EDGE, SLATE, PANEL, OA, DM = "#B9C0D0", "#1B1F2B", "#59617A", "#5A6273", "#0E1017", "#E59A6B", "#D5DCEA"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: a + (b - a) * t


class Clocked(TimedScene):
    T = {}
    def at(self, line, s=0.): self.until(self.T[line] + s)
    def left(self, line, s=0., least=.3): return max(least, self.T[line] + s - self.renderer.time)
    def go(self, *a, t=.5, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def title(*lines, y=.55, size=78): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)
def veil(o=.93, z=-4): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


# ---------------------------------------------------------------- painting with cairo
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1., dash=None):
    if a < .004: return
    ink(c, color, a); c.set_line_width(w); c.set_dash(dash or []); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke(); c.set_dash([])
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.arc(x, y, r, 0, 7); c.fill()
def ring(c, x, y, r, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke()
def arrow(c, p, q, w, color, a=1., head=None):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < 1e-3 or a < .01: return
    d /= n; h = min(head or 4.2 * w, .6 * n); s = np.array([-d[1], d[0]]) * h * .55; stroke(c, [p, q - d * h * .8], min(w, h * .5), color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def glow(c, x, y, r, color, a=1.):
    if a < .004: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
def gdot(c, x, y, r=.1, color=GOLD, a=1.): glow(c, x, y, r * 3.4, color, .5 * a); disc(c, x, y, r, color, a)
def beam(c, p, q, color=GOLD, a=1., w=.055, dash=None):
    """A glowing straight line."""
    if a < .004: return
    for k, o in ((5.5, .05), (3.2, .10), (1.9, .18)) if not dash else (): stroke(c, [p, q], w * k, color, o * a)
    stroke(c, [p, q], w, color, a, dash)


class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). fn(m, c, v) paints on a cairo context whose y runs upwards."""
    def __init__(self, fn, live=True, start=0., z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = start, None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; v = {k: t.get_value() for k, t in self.v.items()}; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, v); s.flush()
        a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(TEAM.map(part, range(0, self.H, 40))); self.base = out; return self.show()
    # FadeIn and FadeOut work through k, because a repainted picture would forget a fade written into its pixels
    k = 1.
    def show(self):
        if self.k > .999: self.pixel_array = self.base; return self
        self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
    def set_opacity(self, alpha, family=True): self.k = float(alpha); return self.show()
    def fade(self, darkness=.5, family=True): return self.set_opacity(1 - darkness)
    def interpolate_color(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return self.show()


# ---------------------------------------------------------------- the slab
def slab(c, x, y, w, h, t=0., color=DM, a=1., run=1.):
    """A budget: lower left corner, width (text), height (model). Threads of light, and a bright one that runs along the text."""
    if a < .004 or w <= 0 or h <= 0: return
    k = rgb(color)
    for g, o in ((.26, .035), (.14, .06), (.06, .10)): ink(c, k, o * a); c.rectangle(x - g, y - g, w + 2 * g, h + 2 * g); c.fill()
    rect(c, x, y, w, h, rgb(PANEL), a); g = cairo.LinearGradient(x, y, x + w * .3, y + h); g.add_color_stop_rgba(0, *k, .30 * a); g.add_color_stop_rgba(.55, *k, .50 * a); g.add_color_stop_rgba(1, *k, .74 * a); c.set_source(g); c.rectangle(x, y, w, h); c.fill()
    ink(c, k, .30 * a); c.set_line_width(.012); n, m = int(w / .13), int(h / .13)
    for i in range(1, n + 1): q = x + w * i / (n + 1); c.move_to(q, y); c.line_to(q, y + h)
    for j in range(1, m + 1): q = y + h * j / (m + 1); c.move_to(x, q); c.line_to(x + w, q)
    c.stroke(); q = x + w * ((t * .22) % 1.); L = min(.7, .3 * w)
    if run > 0:
        g = cairo.LinearGradient(q - L, 0, q, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, .5 * a * run); c.save(); c.rectangle(x, y, w, h); c.clip(); c.set_source(g); c.rectangle(q - L, y, L, h); c.fill(); c.restore()
    ink(c, np.clip(k * 1.15, 0, 1), a); c.set_line_width(.04); c.rectangle(x, y, w, h); c.stroke()


# ---------------------------------------------------------------- the chart
P = json.loads((DATA / "porian_fig1.json").read_text())["panels"]; TARGET = np.log10(5.88e23)
BUD = np.log10(P["c"]["budget"]); FAR = dict(a=2974e9, b=787e9, c=292e9, d=183e9, e=77e9); SLOPE = {k: P[k]["paper_slope"] for k in P}
line_at = lambda k, l: np.log10(FAR[k]) + SLOPE[k] * (l - TARGET)
DOTS, SEEN = {}, {}
for _k in P:
    q = [int(np.argmin(abs(BUD - b))) for b in np.log10(P[_k]["budget"])]; DOTS[_k] = np.array([line_at(_k, l) for l in BUD]); DOTS[_k][q] = np.log10(P[_k]["best_size"]); SEEN[_k] = np.isin(np.arange(12), q).astype(float)
KAPLAN = lambda l, s=.73, k=1.3e9: np.log10(k) + s * (l - np.log10(8.64e19)); CHIN = lambda l: np.log10(67e9) + .5 * (l - np.log10(5.76e23))
VIEW = dict(x0=15.85, x1=19.75, y0=5.75, y1=9.15); BOX = (-5.1, -2.85, 6.3, 3.0)


class Map:
    """Budget across, best size up, by powers of ten. v holds the window x0, x1, y0, y1."""
    def __init__(self, box=BOX): self.box = box
    def X(self, l, v): b = self.box; return b[0] + (l - v["x0"]) / (v["x1"] - v["x0"]) * (b[2] - b[0])
    def Y(self, n, v): b = self.box; return b[1] + (n - v["y0"]) / (v["y1"] - v["y0"]) * (b[3] - b[1])
    def at(self, l, n, v): return self.X(l, v), self.Y(n, v)
    def grid(self, c, v, a=1.):
        b = self.box
        for l in range(int(np.ceil(v["x0"])), int(v["x1"]) + 1): stroke(c, [(self.X(l, v), b[1]), (self.X(l, v), b[3])], .018, "#394052", .9 * a)
        for n in range(int(np.ceil(v["y0"])), int(v["y1"]) + 1): stroke(c, [(b[0], self.Y(n, v)), (b[2], self.Y(n, v))], .018, "#394052", .9 * a)
        stroke(c, [(b[0], b[3]), (b[0], b[1]), (b[2], b[1])], .035, EDGE, a)
    def rule(self, c, v, f, l0, l1, color, a=1., w=.05, dash=None):
        b = self.box; c.save(); c.rectangle(b[0], b[1] - .02, b[2] - b[0] + .5, b[3] - b[1] + .3); c.clip(); beam(c, self.at(l0, f(l0), v), self.at(l1, f(l1), v), color, a, w, dash); c.restore()
    def names(self, P_, lo=6, hi=9, size=23):
        """Labels for the sizes at the left edge, which follow the window of the picture P_."""
        g = VGroup(); say = {6: "1 million", 7: "10 million", 8: "100 million", 9: "1 billion", 10: "10 billion", 11: "100 billion", 12: "1 trillion", 13: "10 trillion"}
        for n in range(lo, hi + 1):
            t = typed([say[n]], 0, 0, size, color=SOFT)[0]; t.n = n
            def put(m):
                y = self.Y(m.n, {k: P_[k] for k in ("x0", "x1", "y0", "y1")}); m.move_to([self.box[0] - .16, y, 0], aligned_edge=RIGHT); s = self.box[1] - .05 < y < self.box[3] + .05; s == getattr(m, "seen", True) or m.set_opacity(float(s)); m.seen = s        # touched only when it enters or leaves, so that fades survive
            t.add_updater(put); put(t); g.add(t)
        return g
    def frame(self): b = self.box; return VGroup(label("budget: every gridline is ten times more", (b[0] + b[2]) / 2, b[1] - .42, 24, SOFT), typed(["best model size"], b[0], b[3] + .22, 24, color=SOFT)[0])


ORDER = "abcd"
def state(s, e):
    """Dots, how visible they are, slope and far end for a place s on the way a-b-c-d, mixed with e."""
    i = int(np.clip(np.floor(s), 0, 2)); f = float(np.clip(s - i, 0, 1)); p, q = ORDER[i], ORDER[i + 1]; o = lambda D: mix(mix(D[p], D[q], f), D["e"], e)
    return o(DOTS), o(SEEN), o(SLOPE), o({k: np.log10(x) for k, x in FAR.items()})
def dots(c, M, v, s=0., e=0., a=1., n=12., color=GOLD, r=.105, line=1., l1=None, l0=15.95, shake=0.):
    D, S, k, far = state(s, e); f = lambda l: far + (k + shake) * (l - TARGET) + shake * (TARGET - 18.2)
    if line > 0: l1 = l1 if l1 is not None else 19.6; M.rule(c, v, f, l0, mix(l0, l1, line), color, a, .05)
    for i in range(12): gdot(c, *M.at(BUD[i], D[i], v), r, color, a * S[i] * float(np.clip(n - i, 0, 1)))


# ---------------------------------------------------------------- the suspects, each about 2.4 high around (x, y)
def suspect(c, kind, x, y, s=1., lit=1., t=0., turn=0.):
    """kind: cool (the dial that turns down), count (the word table), warm (the ramp), text (the pile of pages). turn moves the dial."""
    c.save(); c.translate(x, y); c.scale(s, s); L = lambda col, a=1.: (rgb(col) * (.22 + .78 * lit), a)
    if lit > .02: glow(c, 0, 0, 2.0, INK, .13 * lit)
    if kind == "cool":
        disc(c, 0, 0, 1.12, *L(NODE)); ring(c, 0, 0, 1.12, .07, *L(INK))
        for i in range(11): b = np.radians(225 - 27 * i); stroke(c, [(.86 * np.cos(b), .86 * np.sin(b)), (1.0 * np.cos(b), 1.0 * np.sin(b))], .045, *L(SOFT))
        b = np.radians(-25 + 225 * turn); stroke(c, [(0, 0), (.74 * np.cos(b), .74 * np.sin(b))], .11, *L(GOLD)); disc(c, 0, 0, .15, *L(INK))
    if kind == "count":
        rect(c, -.86, -1.12, 1.72, 2.24, *L(NODE)); r = np.random.default_rng(3)
        for i in range(11):
            for j in range(7): rect(c, -.45 + .18 * j, -1.05 + .195 * i, .15, .155, *L(SLATE, .35 + .65 * r.random()))
            rect(c, -.79, -1.03 + .195 * i, .26 * (.5 + .5 * r.random()), .10, *L(INK, .85))
        ink(c, *L(INK)); c.set_line_width(.055); c.rectangle(-.86, -1.12, 1.72, 2.24); c.stroke()
    if kind == "warm":
        ink(c, *L("#4A5164")); c.move_to(-1.3, -.95); c.line_to(1.3, -.95); c.line_to(1.3, .75); c.close_path(); c.fill(); stroke(c, [(-1.3, -.95), (1.3, .75)], .08, *L(INK)); stroke(c, [(-1.3, -.95), (1.3, -.95), (1.3, .75)], .05, *L(SOFT)); f = (.35 * t) % 1.15; f = min(f, 1.)
        px, py = -1.3 + 2.6 * f, -.95 + 1.7 * f; gdot(c, px - .1, py + .17, .16, GOLD, .25 + .75 * lit)
    if kind == "text":
        for i in range(13):
            y0 = -1.05 + .155 * i; q = .10 * np.sin(2.1 * i); ink(c, *(rgb(PAPER) * (.22 + .78 * lit) * (.72 + .28 * (i % 2)), 1.)); c.move_to(-.95 + q, y0); c.line_to(.75 + q, y0); c.line_to(1.0 + q, y0 + .26); c.line_to(-.7 + q, y0 + .26); c.close_path(); c.fill_preserve(); ink(c, *L("#3A3D48")); c.set_line_width(.018); c.stroke()
        q = .10 * np.sin(2.1 * 12); [stroke(c, [(-.68 + q + .06 * j, 1.05 - .06 * (3 - j) - .13), (.62 + q + .06 * j, 1.05 - .06 * (3 - j) - .13)], .02, *L("#77705F")) for j in range(1, 4)]
    c.restore()
def cone(c, x, y0, y1, w, a):
    """Light from a lamp above."""
    g = cairo.LinearGradient(0, y1, 0, y0); g.add_color_stop_rgba(0, 1, .97, .86, .20 * a); g.add_color_stop_rgba(1, 1, .97, .86, .015 * a); c.set_source(g); c.move_to(x - .18, y1); c.line_to(x + .18, y1); c.line_to(x + w, y0); c.line_to(x - w, y0); c.close_path(); c.fill(); glow(c, x, y1, .35, GOLD, .9 * a); disc(c, x, y1, .08, INK, a)


# ---------------------------------------------------------------- what the word table hides: Porian et al., Table 2, millions of parameters with and without the output table
FULL = np.log10([5.173, 7.504, 9.810, 15.60, 22.49, 28.67, 37.06, 57.38, 84.79, 108.5, 149.0, 220.9, 347.1, 455.3, 612.0, 901.7]) + 6; PART = np.log10([.331, 1.049, 1.741, 4.301, 7.963, 12.53, 17.69, 33.18, 55.74, 76.19, 113.5, 178.9, 295.4, 398.8, 545.8, 825.9]) + 6
hidden = lambda n: np.interp(n, PART, FULL) - n         # powers of ten that are missing from a size written down as 10^n; the same are missing from its bill
def reading(s, x=-3.0, y=2.2, color=GOLD, size=58): return VGroup(label("slope", x - 1.3, y, 30, SOFT), label(s, x + .35, y, size, color, "BOLD"))
