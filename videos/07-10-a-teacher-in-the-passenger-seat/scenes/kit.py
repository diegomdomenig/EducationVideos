"""Pieces shared by the scenes of 7.10. Everything is painted with cairo on the Painted picture of 5.4; only words are Manim text.

    CX, CY, chase, above     the race track in space: its middle line, the view from behind the kart, the view from above
    kart, kart_top, person_laps
    cabin, Cabin             the car at night from the back seat, with two seats, the student and the teacher
    bar, outline, bricks, hollow, cord, post     as in 6.2: solid is the student, dashed the teacher; a brick is one bit
    digit                    a handwritten digit from a few strokes of our own
White: chances and scores. Gold: surprise, marks and light. Red: where the teacher disagrees. Orange: the kart. Blue only inside the towers.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
BLUE, ROPE, ORANGE = "#3B82F6", "#D9B676", "#E8913C"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; clip01 = lambda x: float(np.clip(x, 0, 1)); sm = lambda a, b, t: float(ease(a, b, t))

# ---- FadeIn and FadeOut for painted pictures, as in 4.2: a repainted picture would forget a fade written into its pixels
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
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def swap(self, old, new, t=.45, words=()):
        """Leave one picture for the next. The old one is gone before the new one is up."""
        self.play(*[FadeOut(m) for m in old], run_time=t * .5); self.remove(*old); self.add(*new); self.play(*[FadeIn(m) for m in (*new, *words)], run_time=t * .6)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 20, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.38, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=None, fill=PANEL):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge or (color if color != INK else EDGE), stroke_width=1.6, fill_color=fill, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def left(lines, x, y, size=36, gap=.62, color=INK, weight="SEMIBOLD", z=20): return typed(lines, x, y, size, gap, color, weight).set_z_index(z)
def big(s, x, y, size=80, color=INK): return label(s, x, y, size, color, "BOLD").set_z_index(22)
def lines_in(ms, lag=.3, shift=.15): return LaggedStart(*[FadeIn(m, shift=UP * shift) for m in ms], lag_ratio=lag)

def _points(s, x, y, size, color, weight, left=False): p = np.concatenate([g.points for g in label(s, x, y, size, color, weight).family_members_with_points()]); return p - [p[:, 0].min(), 0, 0] if left else p
def live(fn, x, y, size=30, color=INK, weight="SEMIBOLD", all=(), left=False):
    """A label with a baseline at y whose text is fn(); x and y may be functions too. All its letters are one shape. `all`: every text it may show, prepared beforehand, so that no machine meets one it doesn't know."""
    at = lambda q: q() if callable(q) else q; store = {s: _points(s, 0, 0, size, color, weight, left) for s in dict.fromkeys([*all, fn()])}; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        new = (fn(), at(x), at(y))
        if new == q.now: return
        if new[0] not in store: store[new[0]] = _points(new[0], 0, 0, size, color, weight, left)
        q.points = store[new[0]] + np.array([new[1], new[2], 0]); q.now = new
    step(m); m.add_updater(step); return m
def inside(s, at, scale, size=60, color=PENCIL, weight="BOLD"):
    """A word in the middle of something that grows and shrinks: at() is its centre, scale() its size."""
    base = _points(s, 0, 0, size, color, weight); base = base - [0, (base[:, 1].min() + base[:, 1].max()) / 2, 0]; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1)
    def step(q): x, y = at(); q.points = base * max(scale(), .001) + np.array([x, y, 0])
    step(m); m.add_updater(step); return m


# ---------------------------------------------------------------- small painted things
def rounded(c, x, y, w, h, r): c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge is not None: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def frame_(c, x, y, w, h, r, color, a=1., lw=.05, dash=False):
    if a < .01: return
    dash and c.set_dash([.22, .16]); rounded(c, x, y, w, h, r); ink(c, color, a); c.set_line_width(lw); c.stroke(); c.set_dash([])
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def coin(c, x, y, r, a=1.):
    if a < .01: return
    glow(c, x, y, 2.3 * r, GOLD, .45 * a); disc(c, x, y, r, "#C39A3E", a); disc(c, x, y, .87 * r, "#FFE27A", a); ink(c, "#B98F38", a); c.set_line_width(.07 * r); c.new_sub_path(); c.arc(x, y, .64 * r, 0, 7); c.stroke()
def page(c, x, y, w, h, n=6, a=1., seed=0, lit=0., tone=PAPER, bars="#8F897A", first=0.):
    """A lit sheet with n bars for text. first: how much of the top stays free."""
    if a < .01: return
    lit > .01 and glow(c, x, y, .85 * max(w, h), GOLD, .55 * lit * a); rect(c, x - w / 2 + .05, y - h / 2 - .06, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, tone, a); r = np.random.default_rng(seed + 3); top = h * (.42 - first)
    for k in range(n): L = w * .78 * (r.uniform(.72, 1) if k < n - 1 else .5); yy = y + top - (top + .40 * h) * k / max(1, n - 1); stroke(c, [(x - .39 * w, yy), (x - .39 * w + L, yy)], min(.055 * h, .11), bars, a)
def person(c, x, y, h, color="#8792AB", a=1.):
    if a < .01: return
    r = h * .21; ink(c, color, a); c.arc(x, y + h * .74, r, 0, 7); c.fill(); c.move_to(x - h * .33, y); c.curve_to(x - h * .33, y + h * .52, x + h * .33, y + h * .52, x + h * .33, y); c.close_path(); c.fill()
_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]; _shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, t, a=1., floors=4, fh=.30, warm=0.):
    """A language model, as in 6.1: floors of numbers with rivers rising through them. warm: gold light while it judges."""
    if a < .01: return
    f_ = w * fh; H = f_ * floors * 1.12; glow(c, x, y, max(H, w) * .85, BLUE, .20 * a); warm > .01 and glow(c, x, y, max(H, w) * .95, GOLD, .4 * warm * a)
    for f in range(floors):
        y0 = y - H / 2 + f * f_ * 1.12; box(c, x, y0 + f_ / 2, w, f_, min(.05 * w, .3 * f_), "#1C2130", a, SOFT, .012 * w + .01); nx, ny = 20, 5; gx, gy = w * .92 / nx, f_ * .74 / ny; q = np.clip(_shape[f % 6] + .10 * np.sin(2.2 * t + 9 * _cell[f % 6]), 0, 1)
        for i in range(ny):
            for j in range(nx): c.set_source_rgba(*rgb_ink, float(q[i, j] ** 1.6) * a); c.rectangle(x - w * .46 + j * gx, y0 + f_ * .13 + i * gy, gx * .8, gy * .76); c.fill()
    for k in range(5):
        rx = x + (k - 2) * w * .19; pts = [(rx + .012 * w * np.sin(6 * s + 3 * t + k), y - H / 2 - .06 * w + s * (H + .12 * w)) for s in np.linspace(0, 1, 16)]; stroke(c, pts, .040 * w, BLUE, .38 * a); stroke(c, pts, .016 * w, "#7FB0FF", .95 * a)
        for q in range(3): f = (t * .5 + q / 3 + .17 * k) % 1; disc(c, rx, y - H / 2 + f * H, .016 * w, "#DCEAFF", a)
rgb_ink = rgb(INK)
def Swell(m, k=1.15): return m.animate(rate_func=there_and_back).scale(k)
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def bar(c, x, y, w, h, color=INK, a=1.):
    """A solid bar with a soft light at its top."""
    h = max(h, .03); glow(c, x, y + h, w * .95, color, .16 * a); g = cairo.LinearGradient(0, y, 0, y + h); k = rgb(color); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def outline(c, x, y, w, h, a=1.): dashed(c, [(x - w / 2 - .10, y), (x - w / 2 - .10, y + h), (x + w / 2 + .10, y + h), (x + w / 2 + .10, y)], .05, INK, .95 * a, (.17, .14))
def bricks(c, x, y, n, w=.9, h=.3, a=1.):
    """Surprise: a pile of gold bricks, one per bit. The last one may be cut."""
    k = 0
    while n > .01:
        f = min(1., n); hh = max(f * h - .045, .02); rounded(c, x, y + k * h + hh / 2, w, hh, .05); g = cairo.LinearGradient(0, y + k * h, 0, y + k * h + hh); g.add_color_stop_rgba(0, *rgb("#D9B457"), a); g.add_color_stop_rgba(1, *rgb(GOLD), a); c.set_source(g); c.fill(); n -= 1; k += 1
def cord(c, p, q, slack=.3, a=1., w=.11, t=0., shake=0.):
    """The leash. slack is how far it hangs through; 0 is taut."""
    if a < .01: return
    s = np.linspace(0, 1, 44); p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9); X = p + np.outer(s, d); X[:, 1] -= slack * 4 * s * (1 - s); X += np.outer(shake * np.sin(np.pi * s) * np.sin(38 * t), n)
    stroke(c, X, w * 2.4, ROPE, .16 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .70, ROPE, a); L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]
    for z in np.arange(.12, L[-1], .19):
        x, y = np.interp(z, L, X[:, 0]), np.interp(z, L, X[:, 1]); i = min(int(np.searchsorted(L, z)), 43); u = X[i] - X[i - 1]; u /= np.hypot(*u) + 1e-9; v = np.array([-u[1], u[0]]) * w * .36; stroke(c, [(x - u[0] * .05 - v[0], y - u[1] * .05 - v[1]), (x + u[0] * .05 + v[0], y + u[1] * .05 + v[1])], .025, "#8D6E3A", a)
def post(c, x, y, h=1.6, a=1., color="#8A90A0"):
    box(c, x, y + h / 2, .30, h, .06, "#4B5162", a, color, .035); disc(c, x, y + h, .20, color, a); stroke(c, [(x - .55, y), (x + .55, y)], .07, color, a)
def moon(c, x, y, r, a=1., halo=.5):
    glow(c, x, y, 4.2 * r, "#FFF3CC", halo * a); g = cairo.RadialGradient(x - .3 * r, y + .3 * r, .1 * r, x, y, r); g.add_color_stop_rgba(0, 1, .985, .93, a); g.add_color_stop_rgba(1, .93, .88, .74, a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
    for dx, dy, q in ((-.34, .22, .22), (.20, .38, .13), (.30, -.18, .26), (-.18, -.42, .16), (-.58, -.16, .10)): disc(c, x + dx * r, y + dy * r, q * r, "#D9CDA6", .55 * a)
def hollow(c, x, y, n, w=.9, h=.3, a=1.):
    """Bricks taken away: hollow and red, stacked upwards from y."""
    k = 0
    while n > .01:
        f = min(1., n); hh = max(f * h - .06, .02); rounded(c, x, y + k * h + hh / 2, w, hh, .05); ink(c, WRONG, .16 * a); c.fill_preserve(); ink(c, WRONG, a); c.set_line_width(.045); c.stroke(); n -= 1; k += 1


# ---------------------------------------------------------------- the race track in space. Its shape is ours
_t = np.linspace(0, 2 * np.pi, 721); N = 720
CX = 5.55 * np.cos(_t) + .10 * np.cos(3 * _t + .5); CY = 2.72 * np.sin(_t) + .30 * np.sin(3 * _t + .3) + .16 * np.cos(2 * _t); CZ = .9 * np.sin(2 * _t + .4) + .5 * np.cos(3 * _t)
_L = np.r_[0, np.hypot(np.diff(CX), np.diff(CY)).cumsum()]; _q = np.linspace(0, _L[-1], N + 1); CX, CY, CZ = (np.interp(_q, _L, z) for z in (CX, CY, CZ)); CX[-1], CY[-1], CZ[-1] = CX[0], CY[0], CZ[0]
_dx, _dy = np.gradient(np.r_[CX[-3:-1], CX, CX[1:3]])[2:-2], np.gradient(np.r_[CY[-3:-1], CY, CY[1:3]])[2:-2]; _n = np.hypot(_dx, _dy); TX, TY = _dx / _n, _dy / _n; NX, NY = -TY, TX
HALF, WORLD = .46, 9.         # half the road from above, and how much larger the track is seen from the kart
def at(u, off=0.):
    """The point u rounds along the track, off half-widths to the left."""
    i = (u % 1) * N; g = lambda z: np.interp(i, np.arange(N + 1), z); return np.array([g(CX) + off * HALF * g(NX), g(CY) + off * HALF * g(NY)])
def way(u): i = (u % 1) * N; g = lambda z: np.interp(i, np.arange(N + 1), z); return np.arctan2(g(TY), g(TX))
_rs = np.random.default_rng(5); SKY = [(x, y, s, p) for x, y, s, p in zip(_rs.uniform(-7.2, 7.2, 190), _rs.uniform(-4.1, 4.1, 190), _rs.uniform(.008, .028, 190), _rs.uniform(0, 6, 190))]
def space(c, t, a=1., shift=0.):
    g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, *rgb("#0A0C16"), a); g.add_color_stop_rgba(.6, *rgb("#171528"), a); g.add_color_stop_rgba(1, *rgb("#0A0B13"), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()
    glow(c, -4.2 + shift * .1, 2.2, 4.6, "#6A4C86", .20 * a); glow(c, 4.6 + shift * .1, -1.4, 5.0, "#7A4A5A", .15 * a)
    for x, y, s, p in SKY: disc(c, (x + shift + 7.2) % 14.4 - 7.2, y, s, INK, a * (.5 + .35 * np.sin(1.3 * t + p)))

_o = lambda k, u: .10 * np.sin(2 * np.pi * (2 * u) + .5) + .035 * np.sin(2 * np.pi * 3 * u + 1.7 * k) + .03 * np.sin(2 * np.pi * 5 * u + 2.9 * k) + .025 * np.cos(1.3 * k)
def person_off(k, u): return _o(k, u)                               # where the person drives in lap k, in half-widths: always near the middle
LAPS = [[tuple(at(u, person_off(k, u))) for u in np.linspace(0, 1, 241)] for k in range(20)]
_edge = [[tuple(at(u, s)) for u in np.linspace(0, 1, 361)] for s in (1., -1.)]
def road_above(c, a=1., lit=0., thick=1.):
    """The track from above. lit: how strongly its edges glow red."""
    if a < .01: return
    c.save(); c.translate(0, -.13); c.move_to(*_edge[0][0]); [c.line_to(*p) for p in _edge[0][1:]]; c.close_path(); c.new_sub_path(); [c.line_to(*p) for p in _edge[1]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, "#55486B", a); c.fill(); c.restore()
    c.move_to(*_edge[0][0]); [c.line_to(*p) for p in _edge[0][1:]]; c.close_path(); c.new_sub_path(); [c.line_to(*p) for p in _edge[1]]; c.close_path(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, "#262C3D", a); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    for e in _edge:
        if lit > .01: stroke(c, e, .12 * thick, WRONG, .35 * lit * a)
        stroke(c, e, .045 * thick, mixed(rgb("#AEB6CA"), rgb(WRONG), lit), a)
def zoomed(c, x, y, z):
    """From here on, paint z times larger, with the point (x, y) in the middle of the frame."""
    c.scale(z, z); c.translate(-x, -y)
def lap(c, k, f=1., a=1., w=.03, color=INK):
    """The person's lap k, drawn up to the share f."""
    if f < .01 or a < .01: return
    pts = LAPS[k % 20]; n = max(2, int(len(pts) * min(1, f))); stroke(c, pts[:n], w * 3, color, .10 * a); stroke(c, pts[:n], w, color, .8 * a)
def kart_top(c, x, y, ang, s=1., a=1., color=ORANGE):
    """The kart from above, s long, heading ang."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); glow(c, 0, 0, 1.1, color, .35 * a)
    for u, w in ((-.30, .27), (-.30, -.27), (.28, .25), (.28, -.25)): box(c, u, w, .24, .13, .04, "#0B0D13", a, SOFT, .02)
    box(c, 0, 0, .92, .34, .12, color, a, "#FFD9A8", .03); disc(c, -.08, 0, .15, "#F5F5F5", a); disc(c, -.03, 0, .09, "#2B3142", a); c.restore()
def kart(c, x, y, s=1., tilt=0., steer=0., t=0., a=1.):
    """The kart from behind, s wide."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s); ink(c, "#000000", .35 * a); c.save(); c.scale(1, .16); c.arc(0, -.2, .62, 0, 7); c.restore(); c.fill(); hop = .008 * np.sin(31 * t)
    for u in (-.27, .27): box(c, u - .02 * steer, .20, .12, .24, .03, "#0B0D13", a, "#59617A", .015)
    for u in (-.45, .45): box(c, u, .17, .19, .34, .05, "#0E1118", a, "#7C8496", .02); [stroke(c, [(u - .07, .05 + .24 * ((k / 4 + 2.6 * t) % 1)), (u + .07, .05 + .24 * ((k / 4 + 2.6 * t) % 1))], .012, "#59617A", a) for k in range(4)]
    box(c, 0, .24 + hop, .66, .24, .07, ORANGE, a, "#FFD9A8", .018); box(c, 0, .43 + hop, .42, .30, .09, "#B9692A", a, "#FFD9A8", .014); box(c, 0, .15 + hop, .50, .07, .02, "#3A4154", a)
    for u in (-.24, .24): glow(c, u, .25 + hop, .16, "#FFB347", .8 * a); disc(c, u, .25 + hop, .035, "#FFF0C8", a)
    disc(c, .03 * steer, .68 + hop, .155, "#F5F5F5", a); stroke(c, [(.03 * steer - .15, .68 + hop), (.03 * steer + .15, .68 + hop)], .05, ORANGE, a); c.restore()

_E3 = [np.column_stack([(CX + s * HALF * NX) * WORLD, (CY + s * HALF * NY) * WORLD, CZ * 1.6]) for s in (1., -1.)]; _M3 = np.column_stack([CX * WORLD, CY * WORLD, CZ * 1.6])
def chase(c, u, off=0., t=0., a=1., fall=0., steer=0., sky=True, me=1., side=1.):
    """From behind the kart, u rounds along the track, off half-widths left of the middle. fall: 0 to 1, over the edge on that side."""
    if a < .01: return
    if sky: space(c, t, a, -9 * way(u))
    p = at(u, off * .55) * WORLD; z = float(np.interp((u % 1) * N, np.arange(N + 1), _M3[:, 2])); q = at(u + .022, 0) * WORLD; f = q - at(u - .004, 0) * WORLD; f /= np.hypot(*f); r = np.array([f[1], -f[0]]); eye = p - 5.4 * f; ez = z + 2.7
    def see(P): d = P[:, :2] - eye; F = d @ f; return 7.4 * (d @ r) / np.maximum(F, .2), 1.35 + 7.4 * (P[:, 2] - ez) / np.maximum(F, .2), F
    (lx, ly, lf), (rx, ry, rf) = see(_E3[0]), see(_E3[1]); below = [see(e - [0, 0, 1.1]) for e in _E3]
    depth = np.minimum(lf, rf); order = [i for i in np.argsort(-(depth[:-1] + depth[1:])) if min(depth[i], depth[i + 1]) > .7 and min(lx[i], rx[i]) < 9 and max(lx[i], rx[i]) > -9]
    for i in order:
        j = i + 1; far = float(np.clip(depth[i] / 75, 0, 1)); o = a * (1 - far) ** 1.2
        if o < .02: continue
        for (bx, by, _), x, y in ((below[0], lx, ly), (below[1], rx, ry)): ink(c, "#5B4A74", o); c.move_to(x[i], y[i]); c.line_to(x[j], y[j]); c.line_to(bx[j], by[j]); c.line_to(bx[i], by[i]); c.close_path(); c.fill()
        ink(c, "#343C52" if (i // 6) % 2 else "#2A3145", o); c.move_to(lx[i], ly[i]); c.line_to(lx[j], ly[j]); c.line_to(rx[j], ry[j]); c.line_to(rx[i], ry[i]); c.close_path(); c.fill_preserve(); c.set_line_width(.012); c.stroke()
        w = float(np.clip(1.0 / max(depth[i], 1), .012, .16)); col = INK if (i // 6) % 2 else WRONG
        stroke(c, [(lx[i], ly[i]), (lx[j], ly[j])], w, col, o); stroke(c, [(rx[i], ry[i]), (rx[j], ry[j])], w, col, o)
    if me > .01:
        g = fall; x = -off * .45 * HALF * WORLD * 7.4 / 5.4 - side * 2.6 * g; y = 1.35 - 7.4 * 2.7 / 5.4 - 7.5 * g * g + .9 * np.sin(np.pi * min(1, 2.2 * g)) * (g < .46); kart(c, x, y, 2.5 * (1 - .45 * g), side * 1.5 * g + .05 * steer, steer, t, a * me * (1 - sm(.9, 1., g)))
def wheel(c, x, y, r, turn, a=1., color=INK):
    """A steering wheel."""
    if a < .01: return
    glow(c, x, y, 1.7 * r, color, .14 * a); c.save(); c.translate(x, y); c.rotate(turn); ink(c, "#0B0D13", a); c.set_line_width(.24 * r); c.new_sub_path(); c.arc(0, 0, r, 0, 7); c.stroke(); ink(c, color, a); c.set_line_width(.13 * r); c.new_sub_path(); c.arc(0, 0, r, 0, 7); c.stroke()
    for z in (np.pi, 0, -np.pi / 2): stroke(c, [(0, 0), (.95 * r * np.cos(z), .95 * r * np.sin(z))], .14 * r, color, a)
    disc(c, 0, 0, .24 * r, "#2B3142", a); disc(c, 0, 0, .15 * r, GOLD, a); stroke(c, [(0, .92 * r), (0, 1.08 * r)], .13 * r, GOLD, a); c.restore()


# ---------------------------------------------------------------- the car at night, from the back seat
def seat(c, x, w, h, a, lit=0.):
    lit > .01 and glow(c, x, -1.4, 3.6, GOLD, .55 * lit * a); g = cairo.LinearGradient(0, -4, 0, -1); g.add_color_stop_rgba(0, *rgb("#0B0D13"), a); g.add_color_stop_rgba(1, *mixed(rgb("#2A3042"), rgb("#6B5B33"), lit), a)
    for (yy, ww, hh, r) in ((-.62, w * .48, .80, .22), (-2.75, w, h, .55)): c.set_source(g); rounded(c, x, yy, ww, hh, r); c.fill(); frame_(c, x, yy, ww, hh, r, mixed(rgb("#59617A"), rgb(GOLD), lit), a, .05)
    for u in (-.22, .22): stroke(c, [(x + u * w * .5, -1.05), (x + u * w * .5, -1.2)], .10, "#59617A", a)
def head(c, x, y, s, a, color="#0A0C13", rim="#C9BE98", turn=0.):
    """Head and shoulders from behind, with a lit edge. turn: the nose, to one side."""
    if a < .01: return
    for d, col, o in ((np.array([-.03, .045]), rim, .8 * a), (np.zeros(2), color, a)):
        ink(c, col, o); c.save(); c.translate(x + d[0], y + d[1]); c.scale(s, s); c.move_to(-.95, -1.5); c.curve_to(-.95, -.35, -.3, -.55, -.22, -.30); c.line_to(.22, -.30); c.curve_to(.3, -.55, .95, -.35, .95, -1.5); c.close_path(); c.fill(); c.save(); c.scale(.46, .55); c.arc(0, .35, 1, 0, 7); c.restore(); c.fill()
        if abs(turn) > .05: c.move_to(.40 * turn, .32); c.line_to(.60 * turn, .16); c.line_to(.40 * turn, .05); c.close_path(); c.fill()
        c.restore()
def nightroad(c, t, v, a):
    g = cairo.LinearGradient(0, 4, 0, -1.); g.add_color_stop_rgba(0, *rgb("#0C1022"), a); g.add_color_stop_rgba(.8, *rgb("#28344F"), a); g.add_color_stop_rgba(1, *rgb("#3B4660"), a); c.set_source(g); c.rectangle(-7.2, -1.2, 14.4, 5.4); c.fill()
    for x, y, s, p in SKY:
        if y > .6: disc(c, x, y, s, INK, a * (.5 + .3 * np.sin(1.7 * t + p)))
    v["moon"] > .01 and moon(c, 4.7, 2.75, .52, a * v["moon"], .45); yh = .62; X = np.linspace(-7.2, 7.2, 70); ink(c, "#141C2C", a); c.move_to(-7.2, -2); [c.line_to(x, yh + .16 + .20 * np.sin(.9 * x + .06 * t) + .10 * np.sin(2.3 * x + .1 * t)) for x in X]; c.line_to(7.2, -2); c.close_path(); c.fill(); rect(c, -7.2, -2.5, 14.4, 2.5 + yh, "#10161F", a)
    vx = .5 * np.sin(.35 * t) * v["curve"]; road = lambda s, z: (vx * (1 - z) + s * z * 6.6 , yh - 3.1 * z)
    ink(c, "#2A3040", a * v["road"]); c.move_to(vx - .05, yh); c.line_to(*road(-1, 1)); c.line_to(*road(1, 1)); c.line_to(vx + .05, yh); c.close_path(); c.fill(); [stroke(c, [(vx + s * .05, yh), road(s * .97, 1)], .05, SOFT, .8 * a * v["road"]) for s in (-1, 1)]
    for k in range(9):
        q = ((k + 1.1 * t * v["speed"]) / 9) % 1; z, z2 = q ** 2.4, min(1, (q + .055) ** 2.4); w = .13 * z; p, r = road(0, z), road(0, z2); ink(c, GOLD, .9 * a * v["road"]); c.move_to(p[0] - w, p[1]); c.line_to(p[0] + w, p[1]); c.line_to(r[0] + 1.2 * w, r[1]); c.line_to(r[0] - 1.2 * w, r[1]); c.close_path(); c.fill()
    for k in range(10):          # trees left and right
        q = ((k / 10 + .12 * t * v["speed"]) % 1); z = q ** 2.6; s = -1 if k % 2 else 1; x = vx * (1 - z) + s * (.35 + z * 10.5); h = .15 + 3.6 * z; y = yh - 1.3 * z; ink(c, mixed(rgb("#1A2436"), rgb("#080C14"), q), a)
        for j in range(3): b = y + (.1 + .24 * j) * h; ww = .28 * h * (1 - .24 * j); c.move_to(x - ww, b); c.line_to(x + ww, b); c.line_to(x, b + .42 * h); c.close_path(); c.fill()
CABIN = dict(a=1., speed=1., moon=1., road=1., curve=1., student=1., teacher=0., lamp=0., talk=0., dim=0., screen=0.)
def cabin(m, c, v):
    """student, teacher: who sits there (0 to 1). lamp: light on the passenger seat. talk: the teacher's words as rings. screen: how dark the windscreen turns so that words can be read on it."""
    a = v["a"]
    if a < .01: return
    t = m.time; nightroad(c, t, v, a); v["screen"] > .01 and rect(c, -7.2, -.2, 14.4, 4.4, "#0B0E16", .72 * v["screen"] * a)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, "#07090E", a); c.rectangle(-7.3, -4.2, 14.6, 8.4); c.move_to(-6.95, -.95); c.curve_to(-6.6, 2., -6.2, 3.2, -5.6, 3.72); c.line_to(5.6, 3.72); c.curve_to(6.2, 3.2, 6.6, 2., 6.95, -.95); c.curve_to(3, -.72, -3, -.72, -6.95, -.95); c.close_path(); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.move_to(-6.95, -.95); c.curve_to(-6.6, 2., -6.2, 3.2, -5.6, 3.72); c.line_to(5.6, 3.72); c.curve_to(6.2, 3.2, 6.6, 2., 6.95, -.95); ink(c, "#4A5268", a); c.set_line_width(.06); c.stroke()
    g = cairo.LinearGradient(0, -.8, 0, -2.4); g.add_color_stop_rgba(0, *rgb("#2B3245"), a); g.add_color_stop_rgba(1, *rgb("#0B0E16"), a); c.set_source(g); c.move_to(-7.2, -.95); c.curve_to(-3, -.72, 3, -.72, 7.2, -.95); c.line_to(7.2, -4.1); c.line_to(-7.2, -4.1); c.close_path(); c.fill(); [(glow(c, u, -1.45, .5, GOLD, .5 * a), disc(c, u, -1.45, .06, GOLD, a)) for u in (-.45, .05, .55)]
    wheel(c, -3.35, -1.25, 1.15, .22 * np.sin(1.3 * t), a, "#8A92A6")
    head(c, -3.35, -.05, 1.15, a * v["student"], "#0A0C13", "#C9BE98", .9 * v["talk"]); 
    if v["teacher"] > .01: glow(c, 3.35, .1, 2.3, GOLD, .35 * v["teacher"] * a); head(c, 3.35, .15 - .5 * (1 - v["teacher"]), 1.35, a * v["teacher"], "#0A0C13", GOLD, -.95)
    seat(c, -3.35, 3.3, 2.9, a); seat(c, 3.35, 3.3, 2.9, a, v["lamp"] * (1 - .6 * v["teacher"]))
    if v["talk"] > .01: [(ink(c, GOLD, v["talk"] * a * (1 - q) * .9), c.set_line_width(.06), c.new_sub_path(), c.arc(2.5, .25, .3 + 2.6 * q, np.pi - .45, np.pi + .45), c.stroke()) for q in (((k / 3 + .55 * t) % 1) for k in range(3))]
    v["dim"] > .01 and rect(c, -7.2, -4.1, 14.4, 8.2, "#0B0E16", v["dim"] * a)
class Cabin(Painted):
    def __init__(self, z=-5, **v): super().__init__(cabin, z=z, **(CABIN | v))


# ---------------------------------------------------------------- handwritten digits, from strokes of our own
_D = {0: [[(.5, 1), (.12, .75), (.1, .3), (.5, 0), (.88, .3), (.88, .75), (.5, 1)]], 1: [[(.3, .8), (.55, 1), (.52, .5), (.5, 0)]], 2: [[(.15, .75), (.45, 1), (.82, .8), (.6, .42), (.12, .03), (.5, .06), (.92, .02)]],
      3: [[(.15, .85), (.5, 1), (.82, .78), (.42, .53), (.85, .3), (.5, 0), (.1, .14)]], 4: [[(.4, 1), (.12, .4), (.9, .42)], [(.7, .75), (.64, 0)]], 5: [[(.85, .97), (.3, .95), (.22, .56), (.65, .6), (.85, .28), (.5, 0), (.12, .1)]],
      6: [[(.7, 1), (.25, .6), (.15, .22), (.5, 0), (.82, .24), (.5, .48), (.2, .25)]], 7: [[(.1, .95), (.5, .96), (.9, .97), (.6, .5), (.4, 0)]], 8: [[(.75, .85), (.45, 1), (.22, .77), (.5, .52), (.82, .24), (.5, 0), (.16, .22), (.5, .52), (.75, .85)]], 9: [[(.8, .75), (.45, 1), (.18, .72), (.5, .52), (.8, .78), (.72, .35), (.6, 0)]]}
def _smooth(p):
    from scipy.interpolate import PchipInterpolator, CubicSpline
    p = np.array(p); s = np.r_[0, np.hypot(*np.diff(p, axis=0).T).cumsum()]; return CubicSpline(s, p)(np.linspace(0, s[-1], 34))
STROKES = {k: [_smooth(p) for p in v] for k, v in _D.items()}
def digit(c, n, x, y, h, a=1., seed=0, color=INK, w=.115):
    """Digit n, h high, centred at (x, y). Each seed has its own handwriting."""
    if a < .01: return
    r = np.random.default_rng([seed, n]); M = np.array([[.72 * r.uniform(.85, 1.15), r.uniform(-.05, .22)], [r.uniform(-.06, .06), 1.]]); b, k = r.uniform(0, 6), r.uniform(.6, 1.2)
    for p in STROKES[n]: q = (p - .5) @ M.T; q = q + .022 * np.column_stack([np.sin(5 * p[:, 1] + b), np.cos(5 * p[:, 0] + b)]); stroke(c, q * h + [x, y], w * h * k, color, a)


# ---------------------------------------------------------------- the four corners: who wrote the page, against how much you hear about it
COLX, ROWY, CW, CH = (-1.45, 4.2), (1.32, -2.0), 5.4, 3.1
def word_block(c, x, y, w, h, color, a, ang=0.):
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(ang); box(c, 0, 0, w, h, .08, color, a); stroke(c, [(-w * .32, 0), (w * .32, 0)], .06, "#6D6759", .8 * a); c.restore()
_wide = (.62, .86, .54, .74, .60, .80)
def corners(m, c, v):
    """The grid through a camera: cam times larger, with the point (camx, camy) in the middle."""
    c.save(); zoomed(c, v["camx"], v["camy"], v["cam"]); boxes(m, c, v); c.restore()
def stick(mob, P):
    """Words that belong to the grid and move with its camera."""
    ms = [g for g in mob.get_family() if len(g.points)]; base = [g.points.copy() for g in ms]
    def step(q): d = [P.v[k].get_value() for k in ("cam", "camx", "camy")]; [setattr(g, "points", (b - [d[1], d[2], 0]) * [d[0], d[0], 1]) for g, b in zip(ms, base)]
    step(mob); mob.add_updater(step); return mob
def boxes(m, c, v):
    """w0..w3: how lit each corner is (0 top left, 1 top right, 2 bottom right, 3 bottom left). good, own, drift, score, push: what happens in them. pulse: the empty one."""
    a = v["a"]
    if a < .01: return
    t = m.time; L = [v[f"w{i}"] for i in range(4)]; C_ = [(COLX[0], ROWY[0]), (COLX[1], ROWY[0]), (COLX[1], ROWY[1]), (COLX[0], ROWY[1])]
    for i, (x, y) in enumerate(C_):
        l = L[i]; l > .01 and glow(c, x, y, 3.9, GOLD if i == 1 else INK, .13 * l * a); box(c, x, y, CW, CH, .18, mixed(rgb("#10131C"), rgb("#1C2232"), l), a); frame_(c, x, y, CW, CH, .18, mixed(rgb("#39415A"), rgb(SOFT), l), a * (1 if i != 1 else max(1 - v["pulse"], l)), .045)
    if v["grey"] > .01: x, y = C_[3]; c.save(); rounded(c, x, y, CW, CH, .18); c.clip(); [stroke(c, [(x - 5 + k * .5, y - 1.7), (x - 1.8 + k * .5, y + 1.7)], .03, "#39415A", .8 * v["grey"] * a) for k in range(17)]; c.restore()
    x, y = C_[0]; o = a * (.35 + .65 * L[0]) * v["good"]
    if o > .01:
        rect(c, x - 2.5, y + .16, 5.0, .82, PAPER, .22 * o); X = x - 2.35
        for k, w in enumerate(_wide):
            q = clip01(v["good"] * 7 - k); word_block(c, X + w / 2, y + .57, w, .44, PAPER, q * a * (.35 + .65 * L[0])); bricks(c, X + w / 2, y - .95, q * (1, 2, 1, 3, 1, 2)[k], .5, .3, q * a * (.35 + .65 * L[0]) * (1 - min(1, 4 * v["own"]))); X += w + .10
        if v["own"] > .01:
            c.save(); rounded(c, x, y, CW - .06, CH - .06, .18); c.clip(); X = x - 2.35; f = v["own"] * 7; px, py, ang = X, y + .02 - .2, 0.
            for k, w in enumerate(_wide):
                q = clip01(f - k); ang = -.24 * max(0, k - 1) * v["drift"]; px += w / 2 * np.cos(ang); py += w / 2 * np.sin(ang); word_block(c, px, py, w, .40, WRONG if k == 2 else INK, q * a * (1 - .13 * max(0, k - 2)), ang); px += (w / 2 + .10) * np.cos(ang); py += (w / 2 + .10) * np.sin(ang)
            c.restore()
    x, y = C_[2]; o = a * (.35 + .65 * L[2])
    if v["write"] > .01:
        X = x - 2.35
        for k, w in enumerate(_wide):
            q = clip01(v["write"] * 7 - k); lift = .16 * np.sin(np.pi * clip01(v["push"])) ; word_block(c, X + w / 2, y - .15 + lift, w, .44, WRONG if k == 3 else INK, q * o); v["push"] > .01 and arrow(c, (X + w / 2, y - 1.3), (X + w / 2, y - 1.3 + .75 * min(1, v["push"] * 1.5)), .08, GOLD, o * min(1, v["push"] * 2), .28); X += w + .10
        coin(c, x + 2.0, y + .56, .32 * v["score"], o * v["score"])
    x, y = C_[1]; p = v["pulse"]
    if p > .01: q = .65 + .35 * np.sin(3 * t); glow(c, x, y, 3.2, GOLD, .22 * p * q * a); frame_(c, x, y, CW, CH, .18, GOLD, p * a * q, .06, True)
    if v["marks"] > .01:
        X = x - 2.35
        for k, w in enumerate(_wide): q = clip01(v["marks"] * 7 - k); word_block(c, X + w / 2, y + .35, w, .44, INK, q * a); d = (1, .3, -1, .6, .3, .8)[k]; arrow(c, (X + w / 2, y - .55 - .4 * d), (X + w / 2, y - .55 + .4 * d), .09, GOLD if d > 0 else WRONG, q * a, .26); X += w + .10
CORNERS = dict(a=1., cam=1., camx=0., camy=0., w0=0., w1=0., w2=0., w3=0., good=0., own=0., drift=1., write=0., score=0., push=0., pulse=0., grey=0., marks=0.)
def corner_words():
    return VGroup(big("somebody else’s page", COLX[0], 3.22, 34), big("your own page", COLX[1], 3.22, 34)), VGroup(left(["a mark for", "every word"], -6.85, 1.45, 30, .5, INK, "BOLD"), left(["one score", "at the end"], -6.85, -1.87, 30, .5, INK, "BOLD"))


# ---------------------------------------------------------------- the teacher's chances for the next word, made up by us
NEXT = [("close", .50), ("near", .20), ("tall", .12), ("dark", .08), ("still", .05), ("quick", .03), ("purple", .0004)]
NX_, NW, NB, NH = [-5.7 + 1.9 * k for k in range(7)], 1.05, -2.05, 8.0
def skyline(c, rise=1., a=1., pick=-1, act=0.):
    """pick: the word that the student writes, lit by act."""
    if a < .01: return
    stroke(c, [(-6.7, NB), (6.7, NB)], .05, SOFT, a)
    for k, (_, p) in enumerate(NEXT):
        h = max(NH * p, .05) * ease(0, 1, clip01(rise * 1.8 - .13 * k)); on = act if k == pick else 0.
        on > .01 and glow(c, NX_[k], NB + h / 2, 1.6 + h / 3, GOLD, .5 * on * a); rect(c, NX_[k] - NW / 2, NB, NW, h, mixed(rgb("#8790A6"), rgb(GOLD), on), (.20 + .6 * on) * a); dashed(c, [(NX_[k] - NW / 2, NB), (NX_[k] - NW / 2, NB + h), (NX_[k] + NW / 2, NB + h), (NX_[k] + NW / 2, NB)], .06, mixed(rgb(INK), rgb(GOLD), on), a, (.17, .14))
def next_words(): return VGroup(*[big(w, x, NB - .62, 36) for x, (w, _) in zip(NX_, NEXT)])
