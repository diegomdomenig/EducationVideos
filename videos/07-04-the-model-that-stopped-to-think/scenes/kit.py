"""Pieces shared by the scenes of 7.4. Painted pictures come from 5.4 (05-04-sample-check-keep); only words are Manim text.

    Chart       OpenAI's dots over a scale that counts doublings, or, with u = 1, over an ordinary one. Gold rulers and risers are laid on it
    tape        the ribbon of thought: a strip of token tiles, true to scale wherever it appears
    gold_ruler  a bar exactly one doubling long
    pinned      a word that travels with a painted thing: at() gives (x, y, scale, opacity)
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = json.loads((HERE.parent / "data/charts.json").read_text())
TAPE, TILE, TILE2, SLATE = "#D8D1C0", "#8F8872", "#6F6857", "#5D6B8F"
clip01 = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, t: a + (b - a) * t; lg = lambda x: float(np.log2(x)); sm = lambda a, b, t: float(ease(a, b, t))


# ---- FadeIn and FadeOut for painted pictures, as in 4.2
def _show(self):
    if self.k > .999: self.pixel_array = self.base; return self
    self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
_fresh = Painted.fresh
def _again(self, dt=0.):
    before = self.last; _fresh(self, dt)
    if self.live or before is None or self.last != before: self.base = self.pixel_array; _show(self)
    return self
def _op(self, alpha, family=True): self.k = float(alpha); return _show(self)
def _mix(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return _show(self)
Painted.k, Painted.fresh, Painted.show, Painted.set_opacity, Painted.fade, Painted.interpolate_color = 1., _again, _show, _op, (lambda self, darkness=.5, family=True: _op(self, 1 - darkness)), _mix


class VoiceScene(TimedScene):
    """self.on("c1", 3.2) waits until 3.2 seconds into line c1."""
    T = {}
    def on(self, line, s=0., d=-.12): self.until(self.T[line] + s + d)
    def left(self, line, s=0., d=-.12, least=.25): return max(least, self.T[line] + s + d - self.renderer.time)
    def go(self, *a, t=.35, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def swap(self, old, new, t=.45): self.play(*[FadeOut(m) for m in old], *[FadeIn(m) for m in new], run_time=t); self.remove(*old)
    def finish(self, end, t=.35): self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def big(s, x, y, size=80, color=INK):
    """A bold line, made smaller if it would come closer than half a unit to the edge."""
    room = 2 * (6.6 - abs(x)); m = label(s, x, y - .0052 * size, size, color, "BOLD"); return (m if m.width <= room else label(s, x, y - .0052 * size * room / m.width, size * room / m.width, color, "BOLD")).set_z_index(8)
def plate(s, x, y, size=44, color=INK, edge=EDGE, fill=PANEL, left=None):
    """A word on a dark card, never closer than .6 to the frame's side. left: where its left edge stands, instead of x"""
    room = (6.5 - left if left is not None else 2 * (6.5 - abs(x))) - .6; w = label(s, 0, 0, size, color, "BOLD").width; size = min(size, size * room / w); x = x if left is None else left + min(w, room) / 2 + .3
    t = label(s, x, y - .0050 * size, size, color, "BOLD"); return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0165 + .28, corner_radius=.13, stroke_color=edge, stroke_width=3, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).set_z_index(12)
def lead(s, y=2.68, size=44, color=INK, edge=EDGE): return plate(s, 0, y, size, color, edge, left=-5.45)          # the card in a chart's empty upper left corner
def pinned(s, at, size=40, color=INK, weight="BOLD", z=9):
    p = np.concatenate([g.points for g in label(s, 0, 0, size, color, weight).family_members_with_points()]); p = p - [(p[:, 0].min() + p[:, 0].max()) / 2, .0052 * size, 0]; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        x, y, k, a = at(); now = (s, x, y, k, a)
        if now != q.now: q.points = p * max(k, .001) + np.array([x, y, 0]); q.set_fill(opacity=clip01(a)); q.now = now
    step(m); m.add_updater(step); return m.set_z_index(z)


# ---------------------------------------------------------------- painted pieces
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01 or min(w, h) < .005: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def bar(c, x, y, w, h, color=INK, a=1.):
    if a < .01: return
    h = max(h, .03); glow(c, x, y + h, w * .95, color, .16 * a); g = cairo.LinearGradient(0, y, 0, y + h); k = rgb(color); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def dot(c, x, y, r, a=1., color=INK, lit=0.):
    if a > .01: glow(c, x, y, r * (3.2 + 1.6 * lit), color, (.38 + .3 * lit) * a); disc(c, x, y, r, color, a)
def night(c, a=1.): glow(c, 0, .2, 8.5, SLATE, .17 * a)


_w = np.random.default_rng(74).uniform(.55, 1.6, 4000); _e = np.r_[0, _w.cumsum()] / _w.mean()          # ends of the token tiles, one tile long on average
def tape(c, x0, x1, y, h=.42, a=1., t=0., unit=.30, off=0., color=TAPE, head=1., soft=False):
    """A strip from x0 to x1. unit: length of an average token tile. off: how far the strip has already run through x0. head: light at its growing end."""
    if x1 - x0 < .004 or a < .01: return
    l, r = max(x0, -7.4), min(x1, 7.4)
    if r <= l: return
    if h > .12: ink(c, "#FFFBEA", .05 * a); c.rectangle(l - .10, y - h / 2 - .10, r - l + .2, h + .2); c.fill()
    rect(c, l, y - h / 2, r - l, h, color, a)
    if h > .10:
        lo = (l - x0 + off) / unit; hi = (r - x0 + off) / unit; i, j = np.searchsorted(_e, [lo, hi]); i = max(i - 1, 0); ink(c, TILE, .85 * a); g = min(.05, .16 * unit)
        for q in range(i, min(j, 4000)):
            p, s = x0 - off + _e[q] * unit + g, x0 - off + _e[q + 1] * unit - g; p, s = max(p, l), min(s, r)
            if s - p > .01: c.rectangle(p, y - h * .24, s - p, h * .48)
        c.fill()
    if soft: g = cairo.LinearGradient(r - 1.2, 0, r, 0); g.add_color_stop_rgba(0, *rgb(BG), 0); g.add_color_stop_rgba(1, *rgb(BG), a); c.set_source(g); c.rectangle(r - 1.2, y - h, 1.25, 2 * h); c.fill()
    if head > .01 and x1 < 7.4: glow(c, x1, y, max(.35, 1.5 * h), "#FFFBEA", .55 * head * a * (.85 + .15 * np.sin(9 * t)))


def spool(c, x, y, r, t=0., a=1.):
    """A rolled-up ribbon that keeps its length to itself."""
    if a < .01: return
    glow(c, x, y, 2 * r, "#FFFBEA", .16 * a); disc(c, x, y, r, TAPE, a); q = np.linspace(0, 6 * np.pi, 70); stroke(c, [(x + r * (.18 + .74 * k / q[-1]) * np.cos(k + t), y + r * (.18 + .74 * k / q[-1]) * np.sin(k + t)) for k in q], .07 * r, TILE2, a); disc(c, x, y, .14 * r, "#4A4638", a)


def gold_ruler(c, x, y, w, a=1., h=.34, lit=0.):
    """One doubling long, from x to x + w."""
    if a < .01 or w < .02: return
    ink(c, GOLD, .07 * a * (1 + lit)); c.rectangle(x - .1, y - h / 2 - .12, w + .2, h + .24); c.fill(); g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgba(0, *(rgb(GOLD) * .70), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); c.set_source(g); c.rectangle(x + .02, y - h / 2, w - .04, h); c.fill()
    for k in range(1, 8):
        if w > 1.2: stroke(c, [(x + w * k / 8, y + h / 2), (x + w * k / 8, y + h / 2 - h * (.55 if k == 4 else .32))], .03, "#7A6223", a)


# ---------------------------------------------------------------- the charts
LOW = lg(2 / 2) - .2326          # OpenAI's first mark, in doublings from the first dot (read_axis.py)
MARKS = np.array([*range(2, 10), *range(20, 100, 10)], float); MARK_D = np.log2(MARKS / 2) + LOW
class Chart(Painted):
    """which "test" or "train"
    n  how many dots have dropped      u  0: every doubling equally wide, 1: an ordinary scale      axis, marks, side  visibility      lit  a light that runs over the dots
    roll  the spools under the dots     r  how many rulers lie under the axis      st  how many risers have grown      link  a line through the dots
    X, Y, Z  the camera: the point (X, Y) of the chart sits in the middle, Z times as large"""
    def __init__(self, which="test", z=-5, extra=None, **v):
        d = DATA[which]; self.d = np.log2(d["times_first_dot"]); self.s = np.array(d["score"]); self.full = 5.7 if which == "test" else 6.5; self.K = 10.9 / self.full; self.which, self.extra = which, extra
        super().__init__(Chart.paint, z=z, **(dict(a=1., n=9., u=0., axis=1., marks=1., side=1., lit=-9., roll=0., r=0., st=0., link=0., X=0., Y=0., Z=1., flick=0., scan=-1., H=0.) | v))
    X0, SIDE = -5.15, .65; Y0 = property(lambda self: mix(-2.15, -3.0, self["H"])); U = property(lambda self: mix(.0535, .062, self["H"]))          # H: 1 is the tall chart, with nothing under it
    def wx(self, d, u=None):
        u = self["u"] if u is None else u; return mix(self.X0 + self.K * d, self.X0 + 10.6 * (2 ** d - 1) / (2 ** self.d[-1] - 1), u)
    def wy(self, s): return self.Y0 + self.U * s
    def scr(self, x, y): Z = self["Z"]; return (x - self["X"]) * Z, (y - self["Y"]) * Z
    def at(self, d, s): return self.scr(self.wx(d), self.wy(s))
    def level(self, d): return float(np.interp(d, self.d, self.s))
    def paint(self, c, v):
        a = v["a"]; night(c, a); c.save(); c.scale(v["Z"], v["Z"]); c.translate(-v["X"], -v["Y"]); u = v["u"]; end = self.X0 + 11.1
        if v["side"] > .01:
            for s in range(0, 101, 20): stroke(c, [(self.X0 - self.SIDE, self.wy(s)), (end, self.wy(s))], .018, SOFT, .20 * a * v["side"] * (s > 0))
            stroke(c, [(self.X0 - self.SIDE, self.Y0), (self.X0 - self.SIDE, self.wy(100))], .045, SOFT, a * v["side"])
        stroke(c, [(self.X0 - self.SIDE, self.Y0), (end, self.Y0)], .06, INK, a * v["axis"])
        if v["marks"] > .01 and self.which == "test":
            for k, d in enumerate(MARK_D):
                x = self.wx(d); f = max(v["flick"] * (.5 + .5 * np.sin(5 * self.time - .8 * k)), float(np.exp(-((v["scan"] * 11.5 - 5.8 - x) / .55) ** 2))); o = a * v["marks"] * (1 - u)
                stroke(c, [(x, self.Y0), (x, self.Y0 - .28)], .05 + .02 * f, INK, .85 * o)
                if f > .02: glow(c, x, self.Y0 - .16, .42, GOLD, .75 * f * o); stroke(c, [(x, self.Y0), (x, self.Y0 - .28)], .06, GOLD, f * o)
        if v["link"] > .01: q = np.linspace(0, self.d[-1] * v["link"], 120); stroke(c, [(self.wx(k), self.wy(self.level(k))) for k in q], .13, INK, .75 * a)
        for k in range(int(np.ceil(v["r"]))):
            f = clip01(v["r"] - k); w = min(1., self.d[-1] - k) if self.d[-1] - k > 0 else 0.; x0, x1 = self.wx(k), self.wx(k + w); drop_ = (1 - sm(0, 1, f)) * 1.3; o = a * min(1, 2.5 * f); y = self.Y0 - .56 - drop_ * .5
            if w >= .999: gold_ruler(c, x0, y, x1 - x0, o, .34, 1 - f)
            else: gold_ruler(c, x0, y, x1 - x0, .55 * o, .34)
        for k in range(int(np.ceil(v["st"]))):
            f = sm(0, 1, clip01(v["st"] - k)); w = min(1., self.d[-1] - k)
            if w <= 0: continue
            x0, x1 = self.wx(k), self.wx(k + w); s0, s1 = self.level(k), self.level(k + w); y0, y1 = self.wy(s0), mix(self.wy(s0), self.wy(s1), f); o = a * min(1, 3 * f) * (1 if w > .99 else .5)
            stroke(c, [(x0, y0), (x1, y0)], .05, GOLD, .8 * o); stroke(c, [(x1, y0), (x1, y1)], .16, GOLD, o); stroke(c, [(x1, y0), (x1, y1)], .42, GOLD, .13 * o)
        for k, (d, s) in enumerate(zip(self.d, self.s)):
            f = clip01(v["n"] - k)
            if f < .01: continue
            e = 1 - (1 - f) ** 3; x, y = self.wx(d), mix(self.wy(s) + 3, self.wy(s), e); near = float(np.exp(-((v["lit"] - k) / .5) ** 2))
            if v["roll"] > .01: o = a * clip01(v["roll"] * 3 - k * .3); stroke(c, [(x, self.Y0 + .55), (x, y)], .035, TAPE, .55 * o); spool(c, x, self.Y0 + .50, .28, self.time * (.6 + .9 * near), o)
            glow(c, x, y, 1.5, INK, .20 * a * f); dot(c, x, y, .25 + .05 * near, a * min(1, 2 * f), INK, near)
        if self.extra: self.extra(self, c, v)
        c.restore()
    def scores(self, size=38): return VGroup(*[pinned(str(s), (lambda s=s: (*self.scr(self.X0 - 1.20, self.wy(s)), self["Z"], self["a"] * self["side"] * .9)), size, SOFT, "SEMIBOLD") for s in range(0, 101, 20)])
    def times(self, names, size=48):
        """What stands at the end of each ruler."""
        return VGroup(*[pinned(s, (lambda k=k: (*self.scr(self.wx(min(k + 1, self.d[-1])), self.Y0 - 1.06), self["Z"], self["a"] * sm(.6, 1, self["r"] - k))), size, GOLD) for k, s in enumerate(names) if s])
    def gains(self, size=58, skip=()):
        out = []
        for k in range(int(self.d[-1])):
            if k in skip: continue
            g = self.level(k + 1) - self.level(k); out.append(pinned(f"+{g:.0f}", (lambda k=k, g=g: (*self.scr(self.wx(k + 1) + (.76 if g < 9.5 else .98), self.wy(self.level(k)) + (-.08 if g > 5 else -.50)), self["Z"], self["a"] * sm(.5, 1, self["st"] - k))), size, GOLD))
        return VGroup(*out)
