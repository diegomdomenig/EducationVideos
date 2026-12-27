"""Pieces shared by the scenes of 7.9. Everything is painted with cairo on the Painted picture of 5.4; only words are Manim text.

    drive       the night drive from the back seat: moon, stars, layers of trees that rush past, the child     Drive is the ready-made picture
    fog         drifting banks of fog, one image                 road     the road from the calculator to the poem
    tower, beam a chat model as judge, and the light it reads with       votejudge   the judge of 6.1, trained on votes
    page, tickbox, calculator, train
White: scores and answers. Gold: ticks and what matters. Red: what's wrong and what flips. Blue only inside the towers.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
BAD, BLUE, LEAF = "#FF6B78", "#3B82F6", "#1A2B2C"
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
        self.play(*[FadeOut(m) for m in old], run_time=min(.2, t * .5)); self.remove(*old); self.add(*new); self.play(*[FadeIn(m) for m in (*new, *words)], run_time=t * .55)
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


# ---------------------------------------------------------------- small painted things
def rounded(c, x, y, w, h, r): c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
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
def tickbox(c, x, y, s, on=0., a=1., dash=False, color=GOLD, back="#1A2030"):
    """A square box, s wide. on: how far the tick is drawn."""
    if a < .01: return
    box(c, x, y, s, s, .16 * s, back, a); frame_(c, x, y, s, s, .16 * s, GOLD if on > .5 or dash else SOFT, a, .07 * s, dash)
    if on > .01:
        glow(c, x, y, 1.3 * s, color, .35 * on * a); P = [np.array(p) for p in ((x - .30 * s, y + .02 * s), (x - .08 * s, y - .24 * s), (x + .36 * s, y + .34 * s))]
        u = min(1, on * 1.02); stroke(c, [P[0], mixed(P[0], P[1], min(1, u / .35))] + ([mixed(P[1], P[2], (u - .35) / .65)] if u > .35 else []), .13 * s, color, a)
def page(c, x, y, w, h, n=6, a=1., seed=0, lit=0., tone=PAPER, bars="#8F897A", first=0.):
    """A lit sheet with n bars for text. first: how much of the top stays free."""
    if a < .01: return
    lit > .01 and glow(c, x, y, .85 * max(w, h), GOLD, .55 * lit * a); rect(c, x - w / 2 + .05, y - h / 2 - .06, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, tone, a); r = np.random.default_rng(seed + 3); top = h * (.42 - first)
    for k in range(n): L = w * .78 * (r.uniform(.72, 1) if k < n - 1 else .5); yy = y + top - (top + .40 * h) * k / max(1, n - 1); stroke(c, [(x - .39 * w, yy), (x - .39 * w + L, yy)], min(.055 * h, .11), bars, a)
def calculator(c, x, y, h, lamp, a=1.):
    """The checker of 5.4, with a golden lamp (0 to 1)."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .018 * h); box(c, x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a)
    for i in range(4):
        for j in range(4): box(c, x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a)
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    if lamp > .01: glow(c, lx, ly, .42 * h, GOLD, .95 * lamp * a); disc(c, lx, ly, .105 * h, GOLD, lamp * a)
_net = [(3, 0), (4, 1), (3, 2), (1, 3)]
def votejudge(c, x, y, h, t=0., act=0., a=1.):
    """The judge of 6.1 and 6.2, which learned from votes: a display on top, a small network behind glass."""
    if a < .01: return
    w = h * .80; glow(c, x, y, h * .95, GOLD, (.06 + .20 * act) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .014 * h + .015); box(c, x, y + .29 * h, w * .84, .29 * h, .03 * h, "#0B0D13", a); box(c, x, y - .17 * h, w * .84, .50 * h, .03 * h, "#161A25", a, EDGE, .02)
    P_ = [[(x + (l - 1.5) * w * .24, y - .17 * h + (i - (n - 1) / 2) * .098 * h) for i in range(n)] for n, l in _net]
    for l in range(3):
        for i, p in enumerate(P_[l]):
            for j, q in enumerate(P_[l + 1]):
                stroke(c, [p, q], .006 * h, SOFT, .35 * a); f = (t * 1.1 + .37 * i + .21 * j - .3 * l) % 1
                if act > .01 and (i + j) % 3 == 0: disc(c, *mixed(p, q, f), .012 * h, GOLD, act * a)
    for l in range(4):
        for i, p in enumerate(P_[l]): b = .5 + .5 * np.sin(2.4 * t - 1.2 * l + 1.7 * i); disc(c, *p, .026 * h, INK, a); disc(c, *p, .026 * h, GOLD, act * b * a)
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
def beam(c, p, q, spread, a=1., color=GOLD):
    """The judge's reading light, from p to a spot around q."""
    if a < .01: return
    p, q = np.array(p, float), np.array(q, float); d = q - p; n = np.hypot(*d); d /= max(n, 1e-6); s = np.array([-d[1], d[0]]); g = cairo.LinearGradient(*p, *q); k = rgb(color); g.add_color_stop_rgba(0, *k, .55 * a); g.add_color_stop_rgba(1, *k, .10 * a); c.set_source(g); c.move_to(*(p + s * .06)); c.line_to(*(q + s * spread)); c.line_to(*(q - s * spread)); c.line_to(*(p - s * .06)); c.close_path(); c.fill(); glow(c, *q, 1.5 * spread, color, .38 * a)


# ---------------------------------------------------------------- fog and the road
def _noise(seed, h=135, w=480):
    from scipy.ndimage import gaussian_filter
    r = np.random.default_rng(seed); z = sum(gaussian_filter(r.normal(size=(h, w)), s, mode="wrap") * s * k for s, k in ((34, 1.), (17, .8), (8, .5), (4, .25))); z = (z - z.min()) / (z.max() - z.min()); return z.astype(np.float32)
FOG = [_noise(s) for s in (4, 9)]
def fog(c, t, x0, x1, a=1., tone="#AEB9CC", low=0.):
    """Banks of fog that drift. Clear left of x0, dense right of x1. low: clear below this height up to one unit above it, if not 0."""
    if a < .01: return
    H, W_ = FOG[0].shape; X = np.linspace(-7.12, 7.12, 240); sh = lambda k, v: (np.arange(240) * (W_ / 480) + t * v) ; A_ = np.zeros((H, 240), np.float32)
    for k, v in enumerate((5., -3.)):
        u = sh(k, v) % W_; i = u.astype(int); f = (u - i).astype(np.float32); i %= W_; A_ += .5 * (FOG[k][:, i] * (1 - f) + FOG[k][:, (i + 1) % W_] * f)
    m = np.clip((X - x0) / max(x1 - x0, 1e-3), 0, 1); m = m * m * (3 - 2 * m); al = np.clip(m[None] * (.28 + 1.15 * A_), 0, .97) * a
    k = rgb(tone)[::-1]; out = np.zeros((H, 240, 4), np.uint8); out[..., :3] = (al[..., None] * k * (.62 + .5 * A_[..., None]).clip(0, 1) * 255).astype(np.uint8); out[..., 3] = (al * 255).astype(np.uint8); out = np.ascontiguousarray(out)
    s = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, 240, H, 960); c.save(); c.translate(-7.14, 4.02); c.scale(14.28 / 240, -8.04 / H); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()

STOPS = [(-5.65, -.20, 3.3), (-2.66, .15, 2.9), (.2, .38, 2.55), (3.05, .60, 2.25), (5.5, .78, 2.05)]        # x, y, height of the five milestones
def screen(c, x, y, h, t, a=1.):
    if a < .01: return
    w = 1.02 * h; box(c, x, y, w, h * .80, .06 * h, "#10141F", a, SOFT, .02 * h)
    for k, (i, q, col) in enumerate(((0, .5, GOLD), (.12, .46, "#7FD6C2"), (.12, .30, INK), (0, .40, "#FFB347"))): stroke(c, [((-.40 + i) * w + x, y + (.25 - .15 * k) * h), ((-.40 + i + q) * w + x, y + (.25 - .15 * k) * h)], .06 * h, col, a)
    for k in range(4): q = clip01(np.sin(1.3 * t - .8 * k) * 3 + 2); tick(c, x + .34 * w, y + (.25 - .15 * k) * h, .05 * h, a * q, .025 * h)
def milestones(c, t, v, a=1.):
    s = [clip01(v[f"m{i}"]) for i in range(5)]
    def base(i): x, y, h = STOPS[i]; ink(c, "#000000", .45 * a * s[i]); c.save(); c.translate(x, y - .55 * h); c.scale(1, .16); c.arc(0, 0, .55 * h, 0, 7); c.restore(); c.fill()
    [base(i) for i in range(5)]; up = lambda i: STOPS[i][1] + .25 * (1 - s[i]) * STOPS[i][2]; calculator(c, STOPS[0][0], up(0), STOPS[0][2], v["lamp"], a * s[0]); screen(c, STOPS[1][0], up(1), STOPS[1][2], t, a * s[1])
    x, y, h = STOPS[2]; page(c, x, up(2), .8 * h, h, 6, a * s[2], 2); s[2] > .01 and box(c, x + .12 * h, up(2) - .05 * h, .34 * h, .26 * h, .02 * h, "#C7BFAC", a * s[2], "#6D6759", .02 * h)
    x, y, h = STOPS[3]; q = a * s[3]; y = up(3)
    if q > .01: box(c, x, y + .06 * h, 1.15 * h, .72 * h, .16 * h, "#D8D1C0", q); ink(c, "#D8D1C0", q); c.move_to(x - .30 * h, y - .25 * h); c.line_to(x - .38 * h, y - .55 * h); c.line_to(x - .02 * h, y - .28 * h); c.close_path(); c.fill(); [stroke(c, [(x - .40 * h, y + (.24 - .18 * k) * h), (x + (.40 - .2 * (k == 2)) * h, y + (.24 - .18 * k) * h)], .055 * h, "#8F897A", q) for k in range(3)]
    x, y, h = STOPS[4]; q = a * s[4]; y = up(4); rect(c, x - .38 * h, y - .5 * h, .76 * h, h, PAPER, q); [stroke(c, [(x - w * h, y + (.34 - .11 * k) * h), (x + w * h, y + (.34 - .11 * k) * h)], .04 * h, "#77705F", q) for k, w in enumerate((.18, .26, .14, 0, .24, .2, .1)) if w]
def road(m, c, v):
    """The road from the calculator to the poem. m0..4: how far each milestone is up. fx: where the fog begins. thick: how dense it is."""
    a = v["a"]
    if a < .01: return
    g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, *rgb("#12141C"), a); g.add_color_stop_rgba(.55, *rgb("#1B2232"), a); g.add_color_stop_rgba(1, *rgb("#0F1219"), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()
    X = np.linspace(-7.3, 7.3, 60); far = np.clip((X + 7.3) / 14.6, 0, 1); mid = -2.75 + 2.15 * far ** .9; half = .95 * (1 - .72 * far); top, bot = mid + half * .7, mid - half
    ink(c, "#2B3244", a); c.move_to(X[0], top[0]); [c.line_to(*p) for p in zip(X, top)]; [c.line_to(*p) for p in zip(X[::-1], bot[::-1])]; c.close_path(); c.fill(); stroke(c, list(zip(X, top)), .035, SOFT, .7 * a); stroke(c, list(zip(X, bot)), .05, SOFT, .7 * a)
    for k in range(16):
        f = (k / 16 + .012 * m.time) % 1; i = f * 58; p, q = [(np.interp(j, range(60), X), np.interp(j, range(60), (top + bot) / 2)) for j in (i, min(59, i + 1.6))]; stroke(c, [p, q], .10 * (1 - .7 * f), GOLD, .55 * a)
    milestones(c, m.time, v, a); fog(c, m.time, v["fx"], v["fx"] + 8.5, v["thick"] * a)
ROAD = dict(a=1., m0=1., m1=1., m2=1., m3=1., m4=1., lamp=1., fx=-2.2, thick=1.)


# ---------------------------------------------------------------- the night drive
_r = np.random.default_rng(12); STARS = [(x, y, s, p) for x, y, s, p in zip(_r.uniform(-7.1, 7.1, 150), _r.uniform(-1.2, 4, 150), _r.uniform(.008, .024, 150), _r.uniform(0, 6, 150))]
def hash_(i, k): return float(np.random.default_rng([abs(int(i)), k, int(i) < 0]).uniform())
_memo = {}
def rnd(i, k):
    if (i, k) not in _memo: _memo[i, k] = hash_(i, k)
    return _memo[i, k]
def tree(c, x, y, h, kind, color, a):
    ink(c, color, a)
    if kind < .45:
        c.rectangle(x - .03 * h, y, .06 * h, .3 * h); c.fill()
        for k in range(4): w = .30 * h * (1 - .2 * k); b = y + (.14 + .19 * k) * h; c.move_to(x - w, b); c.line_to(x + w, b); c.line_to(x, b + .34 * h); c.close_path(); c.fill()
    else:
        c.rectangle(x - .035 * h, y, .07 * h, .5 * h); c.fill()
        for dx, dy, r in ((0, .70, .24), (-.18, .56, .19), (.19, .58, .18), (-.08, .84, .15), (.12, .80, .15)): c.arc(x + dx * h, y + dy * h, r * h, 0, 7); c.fill()
def cow(c, x, y, s, a=1.):
    ink(c, "#D9D4C8", a); c.save(); c.translate(x, y); c.scale(s, s)
    for u in (-.62, -.42, .36, .56): c.rectangle(u, 0, .13, .5); c.fill()
    rounded(c, 0, .72, 1.5, .72, .24); c.fill(); rounded(c, -.98, 1.0, .56, .40, .13); c.fill(); c.move_to(-1.0, 1.18); c.line_to(-1.16, 1.36); c.line_to(-.92, 1.24); c.close_path(); c.fill()
    ink(c, "#2B2D36", a); [(c.arc(u, w, r, 0, 7), c.fill()) for u, w, r in ((-.28, .84, .19), (.32, .72, .22), (.62, .92, .10), (-1.02, 1.04, .035))]; stroke(c, [(.74, .95), (.86, .55)], .05, "#D9D4C8", a); c.restore()
LAYERS = ((.28, .55, 1.15, -1.95, "#1B2536"), (1.05, 1.15, 2.1, -2.55, "#152030"), (3.6, 2.7, 3.3, -3.35, "#0D1520"))        # speed, spacing, height, foot, colour
def moon(c, x, y, r, a=1., halo=.5):
    glow(c, x, y, 4.2 * r, "#FFF3CC", halo * a); g = cairo.RadialGradient(x - .3 * r, y + .3 * r, .1 * r, x, y, r); g.add_color_stop_rgba(0, 1, .985, .93, a); g.add_color_stop_rgba(1, .93, .88, .74, a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill()
    for dx, dy, q in ((-.34, .22, .22), (.20, .38, .13), (.30, -.18, .26), (-.18, -.42, .16), (-.58, -.16, .10)): disc(c, x + dx * r, y + dy * r, q * r, "#D9CDA6", .55 * a)
def child(c, x, y, s, asleep, arm, t, a=1.):
    """Seen from behind the glass's light: a dark shape with a lit edge. asleep: the head sinks towards the window."""
    col, rim = "#07090E", "#C9BE98"; tip = asleep * .5; hx, hy = x - .55 * asleep * s, y + (1.62 - .30 * asleep + .02 * np.sin(1.4 * t) * asleep) * s
    def shapes(k, o): 
        ink(c, k, o); c.move_to(x - 1.15 * s, y - 1.2 * s); c.curve_to(x - 1.15 * s, y + 1.25 * s, x + 1.25 * s, y + 1.25 * s, x + 1.35 * s, y - 1.2 * s); c.close_path(); c.fill(); stroke(c, [(x, y + .5 * s), (hx, hy - .5 * s)], .62 * s, k, o)
        c.save(); c.translate(hx, hy); c.rotate(tip); c.scale(.80 * s, .88 * s); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
        c.save(); c.translate(hx, hy); c.rotate(tip); [(c.arc(u * s, w * s, r * s, 0, 7), c.fill()) for u, w, r in ((.35, .85, .20), (.02, .93, .22), (-.30, .84, .18))]; c.restore()
        if arm > .02:
            p = np.array([x - .75 * s, y + .35 * s]); e = p + np.array([-.62, .50 * arm - .35 * (1 - arm)]) * s; h = e + np.array([-.25, .95]) * s * arm + np.array([.2, -.5]) * s * (1 - arm); stroke(c, [p, e, h], .34 * s, k, o); stroke(c, [h, h + np.array([-.10, .38]) * s * arm], .13 * s, k, o)
    c.save(); c.translate(-.035, .045); shapes(rim, .75 * a); c.restore(); shapes(col, a)
def drive(m, c, v):
    """a visible, dim how far the outside steps back, trees and near: brightness, mx my mr the moon, sleep and arm of the child, kid 0 without it, cows, speed."""
    a = v["a"]
    if a < .01: return
    t = m.time; g = cairo.LinearGradient(0, 4, 0, -3.4); g.add_color_stop_rgba(0, *rgb("#0D1226"), a); g.add_color_stop_rgba(.7, *rgb("#22304C"), a); g.add_color_stop_rgba(1, *rgb("#33425C"), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()
    for x, y, s, p in STARS: disc(c, x, y, s, INK, a * (.55 + .35 * np.sin(1.7 * t + p)))
    moon(c, v["mx"], v["my"], v["mr"], a, .45 + .4 * v["halo"]); far = v["trees"]
    for k, (speed, gap, h, foot, col) in enumerate(LAYERS):
        o = 1.; off = speed * t * v["speed"]; c.push_group()
        ink(c, col, o); c.move_to(-7.3, -4.1); [c.line_to(x, foot + .10 * np.sin(1.3 * (x + off) + k) + .07 * np.sin(2.9 * (x + off))) for x in np.linspace(-7.3, 7.3, 60)]; c.line_to(7.3, -4.1); c.close_path(); c.fill()
        i0 = int(np.floor((off - 9) / gap))
        for i in range(i0, i0 + int(18 / gap) + 2):
            if k == 2 and rnd(i, 7) < (.6 if v["cows"] > .5 else .26):
                x = i * gap - off + 1.2 * rnd(i, 1)
                if v["cows"] > .5 and rnd(i, 8) < .75: cow(c, x, foot - .02, 1.0, o); continue
                stroke(c, [(x, foot), (x, foot + 2.35), (x - .65, foot + 2.55)], .09, "#0B1019", o); glow(c, x - .7, foot + 2.4, .9, GOLD, .7 * o); disc(c, x - .7, foot + 2.45, .12, GOLD, o); continue
            tree(c, i * gap - off + gap * .7 * rnd(i, k + 10), foot - .05, h * (.72 + .5 * rnd(i, k + 20)), rnd(i, k + 30), col, o)
        c.pop_group_to_source(); c.paint_with_alpha(a * far)
    if v["dim"] > .01: rect(c, -7.2, -4.1, 14.4, 8.2, "#0B0E16", v["dim"] * a)
    # the car: a dark frame round the window
    if v["car"] > .01:
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, "#07090E", a * v["car"]); c.rectangle(-7.3, -4.2, 14.6, 8.4); rounded(c, 0, .15, 13.75, 7.15, .75); c.fill(); c.set_fill_rule(cairo.FILL_RULE_WINDING); frame_(c, 0, .15, 13.75, 7.15, .75, "#3A4254", a * v["car"], .05)
    if v["kid"] > .01: child(c, v["kx"], -3.1, 1.12, v["sleep"], v["arm"], t, a * v["kid"])
class Drive(Painted):
    def __init__(self, z=-5, **v): super().__init__(drive, z=z, **(dict(a=1., dim=0., trees=1., halo=0., mx=4.3, my=2.0, mr=.92, sleep=0., arm=0., kid=1., kx=5.0, cows=0., speed=1., car=1.) | v))
ANSWER = ["The moon is so far away", "that it hardly shifts in the window.", "The trees are close,", "so they rush past.", "It isn't following us,", "it only looks that way."]


# ---------------------------------------------------------------- trains
def train(c, x, y, s, cars, way=1, t=0., a=1., lit=0.):
    """A train s high, its engine at x, heading right (way 1) or left (-1). cars: a list of (colour, shape), shape 0 box, 1 open, 2 round roof."""
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(way * s, s); lit > .01 and glow(c, -.6, .5, 2.2, GOLD, .45 * lit * a); g = cairo.LinearGradient(.75, .5, 3.2, .4); g.add_color_stop_rgba(0, *rgb(GOLD), .5 * a); g.add_color_stop_rgba(1, *rgb(GOLD), 0); c.set_source(g); c.move_to(.75, .55); c.line_to(3.2, 1.0); c.line_to(3.2, 0); c.close_path(); c.fill()
    body = "#59617A"; box(c, .2, .48, 1.15, .52, .10, body, a, SOFT, .03); box(c, -.35, .70, .62, .98, .08, body, a, SOFT, .03); box(c, -.35, .88, .36, .32, .04, GOLD, .9 * a); box(c, .5, .88, .20, .34, .04, body, a, SOFT, .03); disc(c, .78, .52, .10, GOLD, a)
    def wheel(u, r): disc(c, u, r, r, "#C9CEDA", a); disc(c, u, r, .72 * r, "#2B3142", a); q = -way * t * 3; [stroke(c, [(u, r), (u + .8 * r * np.cos(q + k * np.pi / 2), r + .8 * r * np.sin(q + k * np.pi / 2))], .03, "#C9CEDA", a) for k in range(4)]
    [wheel(u, .17) for u in (-.45, .05, .5)]
    for k, (col, shape) in enumerate(cars):
        u = -1.45 - 1.42 * k; stroke(c, [(u + .62, .32), (u + .80, .32)], .06, SOFT, a); h = .74 if shape != 1 else .48; box(c, u, .24 + h / 2, 1.18, h, .06, col, a, INK, .03)
        if shape == 2: ink(c, col, a); c.save(); c.translate(u, .24 + h); c.scale(.59, .24); c.arc(0, 0, 1, 0, np.pi); c.restore(); c.fill()
        [wheel(u + d, .15) for d in (-.36, .36)]
    c.restore()
def rails(c, y, a=1., x0=-7.2, x1=7.2, t=0.):
    if a < .01: return
    [stroke(c, [(x, y - .16), (x + .12, y - .02)], .07, "#3A4154", a) for x in np.arange(x0, x1, .42)]; stroke(c, [(x0, y - .02), (x1, y - .02)], .05, SOFT, a)
RED, GREY, PALE, OCHRE, MOSS = "#E5484D", "#8C95AB", "#D8D1C0", "#C98B3C", "#5E8C6A"
ASKS = [["Says the moon", "is far away?"], ["Compares it with", "something close?"], ["Says it isn't", "following us?"]]
def asks(x, y, size=32, gap=1.7, color=PENCIL, z=8): return VGroup(*[left(q, x, y - gap * k, size, .0145 * size, color, "BOLD", z) for k, q in enumerate(ASKS)])
def stop_label(k, s): x, y, h = STOPS[k]; return big(s, x, y - .5 * h - .6, 38, INK)
def slab(x, y, w, h, z=2): return sheet(w, h).move_to([x, y, 0]).set_z_index(z)
def Swell(m, k=1.15): return m.animate(rate_func=there_and_back).scale(k)
