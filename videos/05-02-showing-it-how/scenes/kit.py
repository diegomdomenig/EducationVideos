"""Pieces shared by the scenes of 5.2. The first part (labels, painting) and Pocket's tower come from 3.4, so that Pocket looks the same.

    Painted           a full-frame picture painted with cairo, driven by numbers
    Wall              a hundred questions as cards; some are lit
    Strip             one example as a row of tiles, with gold bricks of surprise on them
    plain             a dark plain with a light for everything a model has picked up
    voice             the voice: a bright ring, as large as the raters' approval
Gold is surprise and the thing that matters, red is for wrong answers, no blue.
"""
import json, pathlib, sys
import numpy as np, cairo
from concurrent.futures import ThreadPoolExecutor
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

HEARD = json.loads((DATA / "word_times.json").read_text()); TEAM = ThreadPoolExecutor(3)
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
def ball(c, x, y, r, adam=False, a=1., color=None):
    """Adam's ball is white and shines; the plain one is grey."""
    k = rgb(color or (INK if adam else PLAIN)); glow(c, x, y, r * (3.4 if adam else 2.2), color or INK, (.55 if adam else .22) * a)
    ink(c, BG, .8 * a); c.arc(x, y, r * 1.12, 0, 7); c.fill(); g = cairo.RadialGradient(x - .35 * r, y + .4 * r, .05 * r, x, y, r); g.add_color_stop_rgba(0, *np.clip(k * 1.25, 0, 1), a); g.add_color_stop_rgba(.55, *k, a); g.add_color_stop_rgba(1, *(k * (.72 if adam else .5)), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()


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


def veil(o=.93, z=-4): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)


def page(c, x, y, h, seed, a=1.):
    w = h * .74; rect(c, x - w / 2 + .03, y - h / 2 - .03, w, h, "#000000", .3 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a); g = np.random.default_rng(seed)
    for k in range(7): rect(c, x - w * .38, y + h * (.34 - .11 * k), w * .76 * g.uniform(.45, 1), h * .045, "#7E796C", .85 * a)


_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]
_shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, order, t, a=1., alive=1., floors=6):
    """Pocket: six floors of numbers. order 0 is static, 1 is a pattern. alive 0: the machine is off."""
    if a < .01: return
    fh = w * .30; H = fh * floors * 1.12; glow(c, x, y, H * .8, INK, .10 * a * alive)
    for f in range(floors):
        y0 = y - H / 2 + f * fh * 1.12; ink(c, "#1C2130", a); c.rectangle(x - w / 2, y0, w, fh); c.fill_preserve(); ink(c, SOFT if alive > .5 else EDGE, a); c.set_line_width(.022 * w + .01); c.stroke(); nx, ny = 24, 7; g = w * .94 / nx, fh * .84 / ny
        q = _cell[f] * (1 - order) + _shape[f] * order; q = np.clip(q + .10 * np.sin(2.2 * t + 9 * _cell[f]), 0, 1) * (.12 + .88 * alive)
        for i in range(ny):
            for j in range(nx): c.set_source_rgba(.96, .96, .96, float(q[i, j] ** 1.6) * a); c.rectangle(x - w * .47 + j * g[0], y0 + fh * .08 + i * g[1], g[0] * .8, g[1] * .78); c.fill()


def quote(lines, x, y, size=34, w=None, h=None, gap=.62):
    """A lit page with words from the logbook."""
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); return VGroup(sheet(w or t.width + 1.0, h or t.height + .8).move_to([x, y, 0]), t).set_z_index(12)


# ---------------------------------------------------------------- 5.2's own pieces
def card(c, x, y, w, h, lit, a=1., red=0., qm=False):
    """One trivia card. lit 0 to 1; red draws a red edge."""
    k = rgb("#222838") * (1 - lit) + rgb(INK) * lit
    if lit > .3 and w > .25: rect(c, x - w * .56, y - h * .60, w * 1.12, h * 1.2, INK, .10 * lit * a)
    rect(c, x - w / 2, y - h / 2, w, h, k, a); d = rgb("#59617A") * (1 - lit) + rgb("#22242C") * lit
    if w > .16:
        if lit > .5: stroke(c, [(x - .16 * w, y + .02 * h), (x - .04 * w, y - .20 * h), (x + .20 * w, y + .24 * h)], .085 * h, d, a)
        else: rect(c, x - .30 * w, y + .08 * h, .60 * w, .10 * h, d, a); rect(c, x - .30 * w, y - .16 * h, .36 * w, .10 * h, d, a)
    if red > .01: ink(c, WRONG, red * a); c.set_line_width(.07 * h); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()


ORDER = np.random.default_rng(8).permutation(100)       # which cards light up first
def wall(c, x, y, w, h, n, a=1., was=0., gone=0.):
    """A hundred cards, n of them lit (a fraction lights the next one partly). `was`: cards that were lit before; the ones missing now get a red edge, as strong as `gone`."""
    cw, ch = w / 10, h / 10
    for k in range(100):
        q = int(ORDER[k]); card(c, x - w / 2 + cw * (q % 10 + .5), y + h / 2 - ch * (q // 10 + .5), cw * .86, ch * .80, float(np.clip(n - k, 0, 1)), a, gone if n <= k < was else 0.)


def voice(c, x, y, r, share, t, a=1.):
    """The voice: rings of sound around a bright core; the arc around it closes as far as the raters liked it."""
    if a < .01: return
    glow(c, x, y, r * 2.1, INK, .42 * a)
    for k in range(3):
        p = (t * .45 + k / 3) % 1; ink(c, INK, .32 * (1 - p) * a); c.set_line_width(.03); c.arc(x, y, r * (.62 + .85 * p), 0, 7); c.stroke()
    ink(c, "#1C2130", a); c.set_line_width(.15 * r); c.arc(x, y, r, 0, 7); c.stroke(); ink(c, GOLD, a if share > .004 else 0.); c.arc_negative(x, y, r, np.pi / 2, np.pi / 2 - 2 * np.pi * max(share, .001)); c.stroke(); disc(c, x, y, .72 * r, "#1C2130", a)
    b = [.35, .7, 1., .6, .85, .4]; [stroke(c, [(x + (i - 2.5) * .19 * r, y - .34 * r * h * (.75 + .25 * np.sin(5 * t + 2 * i))), (x + (i - 2.5) * .19 * r, y + .34 * r * h * (.75 + .25 * np.sin(5 * t + 2 * i)))], .085 * r, INK, a) for i, h in enumerate(b)]


def bricks(c, x, y, n, w=.62, h=.17, a=1.):
    """A stack of gold bricks standing on y."""
    for k in range(int(np.ceil(n))):
        f = min(1., n - k); rect(c, x - w / 2, y + k * (h + .035), w, h * f, GOLD, a)


def curve(c, p, q, bend, w, color, a, f=1.):
    """A smooth thread from p to q, drawn as far as f."""
    if a < .01 or f < .01: return
    u = np.linspace(0, f, 34); m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + bend); pts = np.column_stack([(1 - u) ** 2 * p[i] + 2 * u * (1 - u) * m[i] + u * u * q[i] for i in (0, 1)]); stroke(c, pts, w * 3, color, .16 * a); stroke(c, pts, w, color, a)


_p = np.random.default_rng(12); PN = 5200; _z = 3. * (20 / 3.) ** _p.uniform(0, 1, PN); _x = _p.uniform(-1.15, 1.15, PN) * _z; PX, PY = 6.4 * _x / _z, 2.1 - 17.0 / _z; PS = np.clip(.15 / _z, .008, .05); PH, PF = _p.uniform(0, 6.28, PN), _p.uniform(1, 4, PN); RANK = _p.uniform(0, 1, PN)
HILLS = [(-4.3, -1.7, 1.7, .75), (-.9, -.55, 1.9, .42), (.6, -2.9, 1.8, .7), (4.9, .35, 1.7, .4), (-5.4, .55, 1.4, .35), (5.6, -3.1, 1.5, .6)]
KNOWN = np.clip(sum(np.exp(-((PX - a) / b) ** 2 - ((PY - y) / d) ** 2) for a, y, b, d in HILLS), 0, 1)
def plain(c, t, a=1., wide=0., red=0., spot=None):
    """The dark plain. Lights stand where something was read; `wide` spreads them over the whole of it. `red` turns far lights red. spot = (x, y, strength): a beam that lands there."""
    k = np.clip(KNOWN + wide, 0, 1); b = np.where(RANK < k, .62 + .60 * k, .085) * (.82 + .25 * np.sin(PF * t + PH)) * a
    if spot: x, y, s = spot; b = b * (1 + 1.1 * s * np.exp(-((PX - x) / 1.2) ** 2 - ((PY - y) / .5) ** 2))
    bad = (RANK < k) & (RANK > .72) & (red > 0)
    for lo, hi in ((0, .06), (.06, .25), (.25, .5), (.5, .75), (.75, 3)):
        for mask, col in ((~bad, INK), (bad, WRONG)):
            i = np.flatnonzero((b >= lo) & (b < hi) & mask); o = min(1., (lo + min(hi, 1.)) / 2 + .03) * a
            if len(i) == 0: continue
            if col == WRONG: ink(c, rgb(INK) * (1 - red) + rgb(WRONG) * red, min(1, o * 1.4 + .35 * red))
            else: ink(c, col, o)
            for q in i: r = PS[q] * (1.2 + 1.3 * red if col == WRONG else 1.2); c.rectangle(PX[q] - r, PY[q] - r * .7, 2 * r, 1.4 * r)
            c.fill()


def beam(c, x0, y0, x, y, w, color=INK, a=1.):
    """Light falling from a point onto the plain."""
    if a < .01: return
    g = cairo.LinearGradient(x0, y0, x, y); k = rgb(color); g.add_color_stop_rgba(0, *k, .55 * a); g.add_color_stop_rgba(1, *k, .16 * a); c.set_source(g); c.move_to(x0 - .10, y0); c.line_to(x0 + .10, y0); c.line_to(x + w, y); c.line_to(x - w, y); c.close_path(); c.fill()
    c.save(); c.translate(x, y); c.scale(1, .3); ink(c, color, .20 * a); c.arc(0, 0, w, 0, 7); c.fill_preserve(); ink(c, color, .8 * a); c.set_line_width(.035); c.stroke(); c.restore()


def answer(x, y, w, h, name, n=5, seed=3):
    """An answer sheet: a name on top and lines of writing, some of them a list."""
    g = np.random.default_rng(seed); s = VGroup(sheet(w, h).move_to([x, y, 0]), label(name, x, y + h / 2 - .55, 30, PENCIL, "BOLD")); L = VGroup()
    for k in range(n): yy = y + h / 2 - 1.1 - k * (h - 1.6) / max(n - 1, 1); L.add(Line([x - w / 2 + .35, yy, 0], [x - w / 2 + .35 + (w - .7) * g.uniform(.68, 1), yy, 0], stroke_width=9, color="#8C8677"))
    return s.add(L)


def spread(xs): return LaggedStart(*xs, lag_ratio=.12)
