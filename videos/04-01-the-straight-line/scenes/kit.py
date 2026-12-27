"""Pieces shared by the scenes of 4.1.

    weave(c, x, y, w, h, read, a)   the sheet: columns are parameters, rows are tokens, the area is the budget. x, y is its top left corner.
                                    read (0 to 1) is how far the bright line has got. crossings=False gives only its outline
    gem(c, x, y, r)                 the gold dot: the best model for one budget, at the height of its surprise
    Row                             nine valleys in space, one for each budget; m.at(n, k, h) says where a point lands on screen. Turn it with yaw and tip
    stone, layer                    the floor (grey), and what could still be avoided (red, hatched): kind 0 "model too small", kind 1 "read too little"
    Painted                         a full-frame cairo picture repainted from its numbers; m.time is its own clock
    VoiceScene                      self.on("c1", "minus") waits for a spoken word
Gold is surprise, red is avoidable surprise, no blue.
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

HEARD = json.loads((DATA / "word_times.json").read_text()); RUNS = json.loads((DATA / "valleys.json").read_text()); TEAM = ThreadPoolExecutor(3)
SOFT, NODE, EDGE, SLATE, PANEL, PLAIN = "#B9C0D0", "#1B1F2B", "#59617A", "#5A6273", "#0E1017", "#99A2B6"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def dip(self, gone, come, t=.6):
        """Through black from one full picture to the next."""
        d = veil(1., 14); pics = [m for m in gone if isinstance(m, ImageMobject)]; self.play(FadeIn(d), *[FadeOut(m) for m in gone if m not in pics], run_time=t / 2); self.remove(*pics); self.add(*come); self.bring_to_front(d); self.play(FadeOut(d), run_time=t / 2)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    """A label with a dark plate behind it, for busy pictures."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def tile(s, x=0., y=0., color=INK, size=30, h=None):
    t = label(s, x, y - .0034 * size, size, color); h = h or size * .0265
    return VGroup(RoundedRectangle(width=t.width + .44 * size / 30, height=h, corner_radius=min(.18 * h, .16), stroke_color=color, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), t)
def title(*lines, y=.55, size=78): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)


# ---------------------------------------------------------------- painting with cairo
def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.arc(x, y, r, 0, 7); c.fill()
def arrow(c, p, q, w, color, a=1., head=None):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < 1e-3 or a < .01: return
    d /= n; h = min(head or 4.2 * w, .6 * n); s = np.array([-d[1], d[0]]) * h * .55; e = q - d * h * .8; stroke(c, [p, e], min(w, h * .5), color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def glow(c, x, y, r, color, a=1.):
    g = cairo.RadialGradient(x, y, 0, x, y, r); k = rgb(color); g.add_color_stop_rgba(0, *k, a); g.add_color_stop_rgba(.4, *k, .35 * a); g.add_color_stop_rgba(1, *k, 0); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()

class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). fn(m, c, v) paints on a cairo context whose y runs upwards. ground(m, v), if given, returns the BGRA array to paint on."""
    def __init__(self, fn, live=True, start=0., ground=None, z=-5, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live, self.ground = fn, live, ground; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = start, None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; v = {k: t.get_value() for k, t in self.v.items()}
        if self.ground: a = np.ascontiguousarray(self.ground(self, v)); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, self.W, self.H)
        else: s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H)
        c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, v); s.flush()
        if self.ground: del c; out = a[..., [2, 1, 0, 3]]; out[..., 3] = 255; s.finish(); self.pixel_array = out; return self
        a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al
        list(TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self



# ---------------------------------------------------------------- numbers: DeepMind's runs in bits per token, our two rulers, their formula
BITS = 1 / np.log(2); BUD = np.array([r["budget"] for r in RUNS]); REL = BUD / BUD[0]; RUN = [np.array(r["runs"]) * (1, BITS) for r in RUNS]          # millions of parameters, bits
BEST = np.array([r["best"] for r in RUNS]) * (1, BITS); LOSS = BEST[:, 1]; TOK = BUD / 6 / (BEST[:, 0] * 1e6) / 1e9; FLOOR = 1.72 * BITS
def ruler_fit(floor):
    """Straight line through the first six dots, equal factors on both axes, measured from floor (bits). Returns a function of the budget (first dot = 1)."""
    k, b = np.polyfit(np.log10(REL[:6]), np.log10(LOSS[:6] - floor), 1); return lambda r: 10 ** (b + k * np.log10(r)) + floor
E_, A_, B_, AL, BE = 1.6934 * BITS, 406.4 * BITS, 410.7 * BITS, .3392, .2849          # Hoffmann et al.'s formula with their unrounded values (Besiroglu et al. 2024, table 1)
small_, little_ = (lambda n: A_ / n ** AL), (lambda d: B_ / d ** BE)                    # the two red layers, in bits; n parameters, d tokens


# ---------------------------------------------------------------- the sheet, the gold dot, the stone, the red layers
CELL = .085; _tex = {}
def texture(c, x, y, a, seed=0):
    """Woven light, fixed to the corner x, y: one bright cell per crossing."""
    if seed not in _tex:
        n, p = 48, 12; g = np.random.default_rng(seed); q = g.uniform(.35, 1, (n, n)) ** 1.4 * g.uniform(.75, 1, (1, n)) * g.uniform(.75, 1, (n, 1)); t = np.kron(q, np.ones((p, p))); e = np.ones(p); e[0] = e[-1] = .25; e[1] = e[-2] = .7; t *= np.tile(np.outer(e, e), (n, n))
        b = np.zeros((n * p, n * p, 4), np.uint8); al = (t * 255).astype(np.uint8); k = rgb("#F1ECDD"); b[..., 3] = al
        for i in range(3): b[..., i] = al * k[2 - i]
        _tex[seed] = (b, cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, n * p, n * p), p)
    _, s, p = _tex[seed]; q = cairo.SurfacePattern(s); q.set_extend(cairo.EXTEND_REPEAT); q.set_filter(cairo.FILTER_GOOD); z = p / CELL; q.set_matrix(cairo.Matrix(z, 0, 0, -z, -x * z, y * z)); c.set_source(q); c.paint_with_alpha(float(np.clip(a, 0, 1)))


def weave(c, x, y, w, h, read=1., a=1., t=0., crossings=True, edge=1.):
    if w < .004 or h < .004 or a < .01: return
    for g in (.30, .18, .08): ink(c, INK, .028 * a); c.rectangle(x - g, y - h - g, w + 2 * g, h + 2 * g); c.fill()
    if crossings:
        c.save(); c.rectangle(x, y - h, w, h); c.clip(); ink(c, "#212225", a); c.paint(); texture(c, x, y, .24 * a); r = h * np.clip(read, 0, 1)
        if r > .001:
            c.rectangle(x, y - r, w, r); c.clip(); texture(c, x, y, .85 * a); s = (t * .16 % 1.6 - .3) * (w + h); g = cairo.LinearGradient(x + s - .9, y, x + s + .9, y - .9); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .16 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0); c.set_source(g); c.paint()
        c.restore()
        if 0 < read < 1:
            for u, o in ((.16, .10), (.08, .25), (.03, 1.)): rect(c, x, y - r - u / 2, w, u, "#FFFFFF", o * a)
    ink(c, INK, .95 * a * edge); c.set_line_width(.035); c.rectangle(x, y - h, w, h); c.stroke()


def gem(c, x, y, r=.12, a=1., color=GOLD):
    glow(c, x, y, r * 3.6, color, .42 * a); k = rgb(color); g = cairo.RadialGradient(x - .3 * r, y + .35 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(.45, *k, a); g.add_color_stop_rgba(1, *(k * .72), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


def region(c, xs, lo, hi): c.move_to(xs[0], lo[0]); [c.line_to(x, y) for x, y in zip(xs[1:], lo[1:])]; [c.line_to(x, y) for x, y in zip(xs[::-1], hi[::-1])]; c.close_path()
def stone(c, xs, lo, hi, a=1.):
    xs, lo, hi = [np.broadcast_to(np.asarray(q, float), np.shape(xs)) for q in (xs, lo, hi)]; c.save(); region(c, xs, lo, hi); c.clip(); g = cairo.LinearGradient(0, hi.max(), 0, lo.min()); g.add_color_stop_rgba(0, *rgb("#6E7584"), a); g.add_color_stop_rgba(1, *rgb("#33384A"), a); c.set_source(g); c.paint(); r = np.random.default_rng(8)
    for _ in range(160): u, v = r.uniform(-7.2, 7.2), r.uniform(-4, 4); disc(c, u, v, r.uniform(.015, .05), "#232733" if r.random() < .6 else "#9AA1B1", .5 * a)
    c.restore(); stroke(c, list(zip(xs, hi)), .045, "#A9B0C0", a)
def layer(c, xs, lo, hi, kind, a=1.):
    xs, lo, hi = [np.broadcast_to(np.asarray(q, float), np.shape(xs)) for q in (xs, lo, hi)]; c.save(); region(c, xs, lo, hi); c.clip(); ink(c, ("#7A2230", "#5A1C2B")[kind], .9 * a); c.paint(); ink(c, ("#FF6B79", "#FF4D5E")[kind], .8 * a); c.set_line_width((.035, .05)[kind])
    for q in np.arange(-13, 13, (.17, .24)[kind]):
        if kind: c.move_to(q, -4); c.line_to(q + 8, 4)
        else: c.move_to(q, 4); c.line_to(q + 8, -4)
    c.stroke(); c.restore(); stroke(c, list(zip(xs, hi)), .03, "#FF8E98", a)
def pile(c, x, w, y0, parts, a=1.):
    """Stone and red layers as one column. parts: heights of stone, "too small", "read too little"."""
    q = np.array([x - w / 2, x + w / 2]); y = y0; stone(c, q, y, y + parts[0], a); y += parts[0]
    for k in (0, 1):
        if parts[k + 1] > .004: layer(c, q, y, y + parts[k + 1], k, a); y += parts[k + 1]
    return y


def rows(c, x, y, w, n, h, gap, a=1.): [rect(c, x, y - k * gap, w, h, PAPER, a) for k in range(n)]
def pages(c, x, y, n, w=.9, a=1.):
    """A stack of n printed pages seen from the front edge; it may be a fraction."""
    for k in range(int(np.ceil(n))): b = min(1, n - k) * a; j = .05 * np.sin(k * 2.4); rect(c, x - w / 2 + j, y + .075 * k, w, .055, PAPER, b)
def tower(c, x, y, w, h, t=0., a=1.):
    """A model: a slab of small lamps, as many as its size."""
    ink(c, NODE, a); c.rectangle(x - w / 2, y, w, h); c.fill(); s = .13; nx, ny = max(1, int(w / s)), max(1, int(h / s)); px, py = w / nx, h / ny
    for i in range(nx):
        for j in range(ny): disc(c, x - w / 2 + (i + .5) * px, y + (j + .5) * py, .036, INK, a * (.35 + .5 * (.5 + .5 * np.sin(2.1 * t + 1.7 * i + 2.9 * j + i * j))))
    ink(c, EDGE, a); c.set_line_width(.04); c.rectangle(x - w / 2, y, w, h); c.stroke()


# ---------------------------------------------------------------- nine valleys in space
class Row(Painted):
    """Along x: size of the model, 40 million to 20 billion, by factors. Into the depth: the budget. Up: what's left above the floor, by factors. yaw 0 looks across the valleys, 90 looks along them; tip is how far from above (90 is straight down)."""
    LN = lambda self, n: (np.log10(n) - 2.95) * 3.6           # n in millions
    LK = lambda self, r: (np.log10(r) - np.log10(500) / 2) * 2.55      # r: budget, first = 1
    LH = lambda self, s: (np.log10(s - FLOOR) - np.log10(1.05)) * 4.6
    def tall(self, r, s): b = self.LH(LOSS[int(np.argmin(abs(np.log(REL / r))))]); return b + 2.3 * (self.LH(s) - b)          # each valley is drawn 2.3 times deeper; its bottom stays true
    def __init__(self, over=None, **v): super().__init__(Row.paint, live=True, **(dict(yaw=0., tip=16., zoom=1.12, cx=0., cy=-.1, n=1., wall=1., thread=0., gems=1., pick=0., roll=1.) | v)); self.over = over; self.last = None; self.fresh()
    def at(self, n, r, s, v=None, y=None):
        v = v or {k: t.get_value() for k, t in self.v.items()}; x, z, y = self.LN(n), self.LK(r), self.tall(r, s) if y is None else y; a, b = np.radians(v["yaw"]), np.radians(v["tip"])
        u = x * np.cos(a) + z * np.sin(a); d = -x * np.sin(a) + z * np.cos(a); sx, sy, dep = u, y * np.cos(b) + d * np.sin(b), d * np.cos(b) - y * np.sin(b); k = v["zoom"] * 13 / (13 + dep); return sx * k + v["cx"], sy * k + v["cy"], k, dep
    def paint(self, c, v):
        if not hasattr(self, "over"): return
        for i in sorted(range(9), key=lambda i: -self.at(BEST[i, 0], REL[i], LOSS[i], v)[3]):
            on = float(np.clip(v["n"] - i, 0, 1))
            if on < .01: continue
            f = lambda n: np.interp(np.log(n), np.log(RUN[i][:, 0]), RUN[i][:, 1]); ns = np.geomspace(RUN[i][0, 0], RUN[i][-1, 0], 70); lift = (1 - on) * 1.2; P = [self.at(n, REL[i], f(n), v) for n in ns]; base = [self.at(n, REL[i], None, v, self.LH(BEST[i, 1]) - .75) for n in ns]; hot = 1. if v["pick"] < .01 or i in (1, 7) else 1 - .75 * v["pick"]; al = on * v["wall"] * hot
            if al > .01:
                region(c, [p[0] for p in P], [p[1] - lift for p in base], [p[1] - lift for p in P]); g = cairo.LinearGradient(0, max(p[1] for p in P), 0, min(p[1] for p in base)); g.add_color_stop_rgba(0, *rgb("#3A4052"), .93 * al); g.add_color_stop_rgba(1, *rgb("#171A24"), .55 * al); c.set_source(g); c.fill(); stroke(c, [(p[0], p[1] - lift) for p in P], .045, INK, al)
                for n, s in RUN[i]: x, y, k, _ = self.at(n, REL[i], s, v); disc(c, x, y - lift, .042 * k, SOFT, al)
        if v["thread"] > .01:
            q = [self.at(BEST[i, 0], REL[i], LOSS[i], v)[:2] for i in range(9)]; m = v["thread"] * 8; j = int(min(m, 7.999)); q = q[:j + 1] + [tuple(np.array(q[j]) + (m - j) * (np.array(q[j + 1]) - q[j]))]; stroke(c, q, .14, GOLD, .18); stroke(c, q, .045, GOLD, .9)
        for i in range(9):
            on = float(np.clip(v["n"] - i, 0, 1)) * v["gems"]
            if on < .3: continue
            e = 1 - np.clip(v["roll"] * 1.6 - i * .07, 0, 1); u = np.log(BEST[i, 0]) + e * np.cos(9 * (1 - e)) * .8; u = np.clip(u, np.log(RUN[i][0, 0]), np.log(RUN[i][-1, 0])); s = float(np.interp(u, np.log(RUN[i][:, 0]), RUN[i][:, 1])); x, y, k, _ = self.at(np.exp(u), REL[i], s, v); gem(c, x, y + .03, .125 * k * (1.35 if v["pick"] > .5 and i in (1, 7) else 1), on)
        if self.over: self.over(self, c, v)


def veil(o=.93, z=-4): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


_txt = {}
def ready(*strings): [_outline(s) for s in strings]          # texts that a painting will need, made beforehand
def _outline(s, weight="SEMIBOLD"):
    if (s, weight) not in _txt:
        t = typed([s], 0, 0, 60, 0, INK, weight)[0]; t.shift(LEFT * t.get_center()[0]); _txt[s, weight] = [m.points[:, :2].copy() for m in t.family_members_with_points()]
    return _txt[s, weight]
def write(c, s, x, y, size=30, color=INK, a=1., weight="SEMIBOLD"):
    """Text inside a painted picture, centred at x with its baseline at y. For counters and anything that changes all the time."""
    if a < .01: return
    z = size / 60; ink(c, color, a)
    for q in _outline(s, weight):
        q = q * z + (x, y); last = None
        for i in range(0, len(q) - 3, 4):
            if last is None or np.abs(q[i] - last).max() > 1e-5: c.move_to(*q[i])
            c.curve_to(*q[i + 1], *q[i + 2], *q[i + 3]); last = q[i + 3]
    c.fill()
