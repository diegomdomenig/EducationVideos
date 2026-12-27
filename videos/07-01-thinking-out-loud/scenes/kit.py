"""Pieces shared by the scenes of 7.1. Painted pictures come from 5.4 (05-04-sample-check-keep); only words are Manim text.

    N, OPS        our calculation: the eight results and the eight steps
    lamp, tower   one step, and the machine of 2.1 as a small building with its blue river
    Climbs        the hero: the chain of eight lamps comes apart into three pieces, and each gets a tower of its own
    pinned        a word that travels with a painted thing: at() gives (x, y, scale, opacity)
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; HEARD = json.loads((HERE.parent / "data/word_times.json").read_text())
SLATE, LAMP, RIVER, DARK, KEY = "#5A6273", "#FFF0C9", "#3B82F6", "#2D354A", "#1FA59A"
N = [12, 7, 14, 6, 18, 8, 32, 13]; OPS = ["3 × 4", "− 5", "× 2", "− 8", "× 3", "− 10", "× 4", "− 19"]; SLIP = [12, 8, 16, 8, 24, 14, 56, 37]; PIECE = [0, 0, 0, 1, 1, 1, 2, 2]; INNER = [0, 1, 2, 0, 1, 2, 0, 1]
def _run(x, first=None):
    out = [x]
    for k, f in enumerate((lambda q: q - 5, lambda q: q * 2, lambda q: q - 8, lambda q: q * 3, lambda q: q - 10, lambda q: q * 4, lambda q: q - 19)): out.append(first if k == 0 and first else f(out[-1]))
    return out
assert _run(12) == N and _run(12, 8) == SLIP and (((3 * 4 - 5) * 2 - 8) * 3 - 10) * 4 - 19 == 13 == 12 * 24 - 120 - 96 - 40 - 19
clip01 = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, t: a + (b - a) * t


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
    def finish(self, end, t=.35): self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def tag_right(s="illustration"): return small(s, 6.75, -3.74)          # where the chain's lowest label needs the left corner
def source(s): return small(s, 6.75, -3.74)
def big(s, x, y, size=80, color=INK):
    """A bold line, made smaller if it would come closer than half a unit to the edge."""
    room = 2 * (6.6 - abs(x)); m = label(s, x, y - .0052 * size, size, color, "BOLD"); return (m if m.width <= room else label(s, x, y - .0052 * size * room / m.width, size * room / m.width, color, "BOLD")).set_z_index(8)
def plate(s, x, y, size=44, color=INK, edge=EDGE, fill=PANEL, ink_=None):
    t = label(s, x, y - .0050 * size, size, ink_ or color, "BOLD"); room = 2 * (6.6 - abs(x)) - .6
    if t.width > room: size *= room / t.width; t = label(s, x, y - .0050 * size, size, ink_ or color, "BOLD")
    return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0165 + .28, corner_radius=.13, stroke_color=edge, stroke_width=3, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).set_z_index(12)
def note(s, x, y, size=44): return plate(s, x, y, size, PENCIL, "#FFFBEA", PAPER)          # something written on paper
def pinned(s, at, size=40, color=PENCIL, weight="BOLD", z=9, edge=0):          # edge: 1 at() gives the right end, -1 the left end
    p = np.concatenate([g.points for g in label(s, 0, 0, size, color, weight).family_members_with_points()]); p = p - [p[:, 0].max() if edge > 0 else p[:, 0].min() if edge < 0 else (p[:, 0].min() + p[:, 0].max()) / 2, (p[:, 1].min() + p[:, 1].max()) / 2, 0]; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        x, y, k, a = at(); now = (s, x, y, k, a)
        if now != q.now: q.points = p * max(k, .001) + np.array([x, y, 0]); q.set_fill(opacity=clip01(a)); q.now = now
    step(m); m.add_updater(step); return m.set_z_index(z)
def next_card(s, size=82): return VGroup(label("Next", 0, .95, 36, SOFT), label(s, 0, -.35, size, INK, "BOLD")).set_z_index(20)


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


def lamp(c, x, y, r, on=0., a=1., red=0., t=0.):
    """One step of a calculation: dark glass, or lit from within."""
    if a < .01 or r < .01: return
    k = rgb(LAMP) + (rgb(WRONG) - rgb(LAMP)) * red; on = clip01(on); warm = "#%02x%02x%02x" % tuple((255 * k).astype(int))
    if on > .01: glow(c, x, y, r * (2.5 + .12 * np.sin(2.1 * t + 3 * y)), warm, .55 * on * a)
    disc(c, x, y, r, "#4A5268", a); disc(c, x, y, r * .90, "#1A1F2C", a)
    if on > .01: g = cairo.RadialGradient(x - .2 * r, y + .25 * r, 0, x, y, r); g.add_color_stop_rgba(0, *np.minimum(1, k * .6 + .42), on * a); g.add_color_stop_rgba(1, *(k * .90), on * a); c.set_source(g); c.arc(x, y, r * .93, 0, 7); c.fill()
    else: ink(c, "#8A93A8", .35 * a); c.set_line_width(.05 * r); c.new_sub_path(); c.arc(x, y, r * .72, 1.9, 2.8); c.stroke()


_cell = np.random.default_rng(21).uniform(0, 1, (130, 5, 26)); _dots = np.random.default_rng(4).uniform(0, 1, (46, 3))
def tower(c, x, y0, w, h, floors=6, a=1., t=0., water=0., gold=0., busy=1., dead=0.):
    """The machine: `floors` blocks standing on y0, and a river that has climbed to the share `water` of its height."""
    if a < .01 or h < .02: return
    f = h / floors; g = min(.16 * f, .09); edge = GOLD if gold > .5 else SOFT; glow(c, x, y0 + h / 2, max(w, h) * .75, edge, .07 * a); rw = min(.26 * w, 1.55); head = y0 + h * water; many = floors > 24
    for k in range(floors):
        yy = y0 + k * f; lit = clip01((head - yy) / f) * (1 - dead); box(c, x, yy + f / 2, w, f - g, min(.10, .2 * f), DARK, a, edge if not many else None, min(.035, .12 * f))
        ny, nx = (1, 26) if many else (min(5, max(2, int((f - g) / .13))), 26); q = np.clip(_cell[k % 130, :ny] * (.75 + .25 * np.sin(2.4 * t * busy + 9 * _cell[k % 130, :ny])), 0, 1); cw, ch = w * .94 / nx, (f - g) * .80 / ny
        for i in range(ny):
            for j in range(nx):
                xx = x - w * .47 + j * cw
                if abs(xx + cw / 2 - x) < rw / 2 + .02: continue
                c.set_source_rgba(*(rgb(edge)), float(q[i, j] ** 1.6) * (.40 + .52 * lit) * a); c.rectangle(xx, yy + g / 2 + (f - g) * .10 + i * ch, cw * .8, ch * .76); c.fill()
    rect(c, x - rw / 2, y0, rw, h, "#10141F", .9 * a)
    if water > .003:
        for k, o in ((1.9, .10), (1.4, .16)): rect(c, x - rw * k / 2, y0, rw * k, h * water, RIVER, o * a)
        L = cairo.LinearGradient(x - rw / 2, 0, x + rw / 2, 0); b = rgb(RIVER); [L.add_color_stop_rgba(p, *(b * m), a) for p, m in ((0, .55), (.5, 1.05 if b.max() * 1.05 <= 1 else 1.), (1, .55))]; c.set_source(L); c.rectangle(x - rw / 2, y0, rw, h * water); c.fill()
        for u, s, l in _dots:
            yy = y0 + ((s + t * (.12 + .10 * l)) % 1) * h
            if yy + .12 < head: stroke(c, [(x + (u - .5) * rw * .8, yy), (x + (u - .5) * rw * .8, min(head, yy + .10 + .22 * l))], .022, "#B9D7FF", .55 * a)
        glow(c, x, head, rw * 1.5, "#7FB2FF", .8 * a); disc(c, x, head, rw * .34, "#DCEBFF", .9 * a)


def paper(c, x, y, w, h, a=1., lines=0., gap=.34, seed=3, shift=0., dark=0.):
    """A lit sheet; `lines` of writing on it, counted from the top."""
    if a < .01: return
    glow(c, x, y, max(w, h) * .62, "#FFFBEA", .14 * a * (1 - dark)); rect(c, x - w / 2 + .07, y - h / 2 - .08, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a); r = np.random.default_rng(seed).uniform(.45, .95, 400); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    for k in range(int(np.ceil(lines))):
        yy = y + h / 2 - .35 - k * gap + shift
        if yy < y - h / 2 or yy > y + h / 2: continue
        rect(c, x - w * .42, yy - .05, w * .84 * r[k % 400] * clip01(lines - k), .10, "#6F6857", a)
    c.restore()
    if dark > .01: rect(c, x - w / 2, y - h / 2, w, h, "#12141C", .62 * dark * a)


# ---------------------------------------------------------------- the chain and its three climbs
CY, CS, CR, FOOT = -3.27, .93, .44, -3.85          # the chain in one piece: lowest lamp, spacing, radius, and the height that stays put when the picture is enlarged
IN0, INS, INR, TW, TH = .80, 1.42, .58, 3.5, 4.45          # inside a tower of size 1: first lamp, spacing, radius, width and height of the tower
class Climbs(Painted):
    """lit   how many lamps are on (0 to 8)      cx  where the whole chain stands      gap  the pieces move apart
    p0..p2  piece k has moved from the chain into its tower      v0..v2  that tower's light      w0..w2  its river
    x0.. y0.. s0..  foot and size of each tower      red  the slip, from the second lamp up      bare  the first three steps lose their labels      rim  a pale outline round the pieces while they move      zm  the chain enlarged from its foot      a"""
    def __init__(self, z=-3, **v):
        super().__init__(Climbs.paint, z=z, **(dict(a=1., lit=0., cx=0., gap=0., grow=8., red=0., bare=0., rim=0., zm=1.) | {f"p{k}": 0. for k in range(3)} | {f"v{k}": 0. for k in range(3)} | {f"w{k}": 0. for k in range(3)} | {f"x{k}": 4.55 * (k - 1) for k in range(3)} | {f"y{k}": -2.35 for k in range(3)} | {f"s{k}": 1. for k in range(3)} | v))
    def where(self, i):
        k, j = PIECE[i], INNER[i]; p = self[f"p{k}"]; s = self[f"s{k}"]; g = self["gap"]
        x, y, r = mix(self["cx"] + g * (k - 1) * .75, self[f"x{k}"], p), mix(CY + CS * i, self[f"y{k}"] + s * (IN0 + INS * j), p) + .9 * np.sin(np.pi * p) * (k == 0), mix(CR, INR * s, p); z = self["zm"]; return self["cx"] + z * (x - self["cx"]), FOOT + z * (y - FOOT), z * r
    def on(self, i): return clip01(self["lit"] - i)
    def there(self, i): return clip01(self["grow"] - i)
    def paint(self, c, v):
        a = v["a"]
        for k in range(3): tower(c, v[f"x{k}"], v[f"y{k}"], TW * v[f"s{k}"], TH * v[f"s{k}"], 6, a * v[f"v{k}"], self.time + k, v[f"w{k}"])
        P = [self.where(i) for i in range(8)]
        for i in range(7):
            same = PIECE[i] == PIECE[i + 1]; o = a * self.there(i + 1) * (1 if same else clip01(1 - 3 * max(v["gap"], v["p0"], v["p1"], v["p2"])))
            if o > .01: on = min(self.on(i), 1.); stroke(c, [P[i][:2], P[i + 1][:2]], .10, "#4A5268", o); stroke(c, [P[i][:2], P[i + 1][:2]], .06, LAMP, .8 * on * o)
        if v["rim"] > .01:
            for i in range(7): PIECE[i] == PIECE[i + 1] and stroke(c, [P[i][:2], P[i + 1][:2]], .14, LAMP, .9 * a * v["rim"])
            for x, y, r in P: glow(c, x, y, 2.4 * r, LAMP, .45 * a * v["rim"]); disc(c, x, y, r + .06, LAMP, a * v["rim"])
        for i in range(8): x, y, r = P[i]; lamp(c, x, y, r * (.4 + .6 * self.there(i)), self.on(i), a * self.there(i), v["red"] * (i > 0) * clip01(self.on(i) * 2), self.time)
    def numbers(self, vals=N): return VGroup(*[pinned(str(n), (lambda i=i: (*self.where(i)[:2], self.where(i)[2] / .41, self["a"] * ease(.45, 1, self.on(i)))), 40) for i, n in enumerate(vals)])
    def steps(self): return VGroup(*[pinned(s, (lambda i=i: (self.where(i)[0] - self.where(i)[2] * 1.45, self.where(i)[1], self.where(i)[2] / .41, self["a"] * self.there(i) * (1 - clip01(3 * self[f"p{PIECE[i]}"])) * (1 - self["bare"] * (i < 3)))), 56, SOFT, "SEMIBOLD", edge=1) for i, s in enumerate(OPS)])
    def sums(self, vals=N, color=lambda i: LAMP):
        """The step just done, beside its lamp ("12 − 5 = 7"). The earlier ones stay, but fainter."""
        text = [f"{OPS[0]} = {vals[0]}"] + [f"{vals[i - 1]} {OPS[i]} = {vals[i]}" for i in range(1, 8)]
        return VGroup(*[pinned(s, (lambda i=i: (self.where(i)[0] + self.where(i)[2] * 1.5, self.where(i)[1], self.where(i)[2] / .41, self["a"] * ease(.45, 1, self.on(i)) * mix(1, .38, self.on(i + 1)))), 54, color(i), edge=-1) for i, s in enumerate(text)])


def tries(D, n=3, up=1.1, stay=.4):
    """A river that climbs, stops under the roof, sinks back and tries again: a rate_func for D seconds that ends at the top, after n sinkings."""
    P = (D - up - stay) / n
    def f(u): t = u * D; k = min(n, int(t / P)); t -= k * P; return float(ease(0, up, t) * (1 - (ease(up + stay, P, t) if k < n else 0)))
    return f
def when(D, t0, d=.35): return lambda u: float(ease(t0, t0 + d, u * D))          # one short move inside a play of D seconds
def enlarged(z, cx, x, y): return cx + z * (x - cx), FOOT + z * (y - FOOT)


def drop(p, q, lane, top):
    """The way of a written result: out over the roof, down between two towers, on to the paper."""
    P = np.array([p, (p[0], top), (lane, top), (lane, q[1] + .5), q], float); d = np.r_[0, np.hypot(*np.diff(P, axis=0).T).cumsum()]; d /= d[-1]
    return lambda u: (float(np.interp(u, d, P[:, 0])), float(np.interp(u, d, P[:, 1])))
class Slip(VGroup):
    """A written result on a scrap of paper, moved by the ValueTracker .u along `path`."""
    def __init__(self, s, path, size=46, w=1.0, u=0.):
        self.u = ValueTracker(u); x, y = path(u); super().__init__(RoundedRectangle(width=w, height=.72, corner_radius=.08, stroke_color="#FFFBEA", stroke_width=2, fill_color=PAPER, fill_opacity=1), label(s, 0, -.0052 * size, size, PENCIL, "BOLD")); self.move_to([x, y, 0]); self.set_z_index(14); self.add_updater(lambda m: m.move_to([*path(m.u.get_value()), 0]))
