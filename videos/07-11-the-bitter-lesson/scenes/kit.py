"""Pieces shared by the scenes of 7.11. Painted with cairo on the Painted picture of 5.4; only words are Manim text. The helpers up to `Story` are those of 7.5.

    Race       the two learning curves of AlphaGo Zero's Figure 3a (data/go_curves.csv) as two hills: the human one is woven out of fingerprints, the gold one is smooth
    whorls     fills the current path with fingerprints: whatever people have put in by hand
    goban      a Go board in perspective, with stones; `GAME` is a tidy game, `CLUMSY` a beginner's (both ours)
    hundred    many tiny boards, each in its colour
    essay      Sutton's page as a lit sheet
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
SLATE, ROPE, RED_INK = "#5A6273", "#D9B676", "#C4202F"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
sm = lambda t: (lambda x: x * x * (3 - 2 * x))(float(np.clip(t, 0, 1)))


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
    def out(self, *ms, t=.4): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0158 + .20, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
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
PCT = [f"{n}%" for n in range(101)]
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge is not None: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def coin(c, x, y, r=.34, a=1., bad=0.):
    if a < .01: return
    glow(c, x, y, r * 2.3, WRONG if bad > .5 else GOLD, .32 * a); disc(c, x, y, r, "#B98F38", a); disc(c, x, y + r * .06, r * .93, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y + r * .06, r * .68, 0, 7); c.stroke()
    if bad > .01: ink(c, WRONG, bad * a); c.set_line_width(r * .20); c.new_sub_path(); c.arc(x, y, r * 1.02, 0, 7); c.stroke()
def cord(c, p, q, slack=.3, a=1., w=.11, t=0., shake=0.):
    """The leash. slack is how far it hangs through; 0 is taut."""
    if a < .01: return
    s = np.linspace(0, 1, 44); p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.array([-d[1], d[0]]) / (np.hypot(*d) + 1e-9); X = p + np.outer(s, d); X[:, 1] -= slack * 4 * s * (1 - s); X += np.outer(shake * np.sin(np.pi * s) * np.sin(38 * t), n)
    stroke(c, X, w * 2.4, ROPE, .16 * a); stroke(c, X, w, "#8D6E3A", a); stroke(c, X, w * .70, ROPE, a); L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]
    for z in np.arange(.12, L[-1], .19):
        x, y = np.interp(z, L, X[:, 0]), np.interp(z, L, X[:, 1]); i = min(int(np.searchsorted(L, z)), 43); u = X[i] - X[i - 1]; u /= np.hypot(*u) + 1e-9; v = np.array([-u[1], u[0]]) * w * .36; stroke(c, [(x - u[0] * .05 - v[0], y - u[1] * .05 - v[1]), (x + u[0] * .05 + v[0], y + u[1] * .05 + v[1])], .025, "#8D6E3A", a)
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
class View:
    """turn 0: at EYE, looking at `aim`. turn 1: at the side, from +x, `far` units away, looking at `aim2`. A point nearer to the first eye is further left from the side."""
    def __init__(self, turn=0., aim=(0, 0, 0), eye=(0, 8, 8), aim2=(0, 1.5, 4.7), far=15.5, side=88., rise=9., f=15.5, at=(0, 0), zoom=1.):
        aim, eye, aim2 = (np.array(q, float) for q in (aim, eye, aim2)); d = eye - aim; D = np.linalg.norm(d); el0 = np.arcsin(d[1] / D); th0 = np.arctan2(d[0], d[2]); s = turn; th = th0 + (np.radians(side) - th0) * s; el = el0 + (np.radians(rise) - el0) * s; D = D + (far - D) * s; self.aim = aim + (aim2 - aim) * s
        self.eye = self.aim + D * np.array([np.sin(th) * np.cos(el), np.sin(el), np.cos(th) * np.cos(el)]); w = self.aim - self.eye; self.w = w / np.linalg.norm(w); u = np.cross(self.w, [0, 1, 0]); self.u = u / np.linalg.norm(u); self.v = np.cross(self.u, self.w); self.f, self.at, self.zoom = f * zoom, np.array(at, float), zoom
    def __call__(self, p):
        """Screen x, y, and the size of one unit there."""
        q = np.array(p, float) - self.eye; z = max(q @ self.w, .3); k = self.f / z; return self.at[0] + k * (q @ self.u), self.at[1] + k * (q @ self.v), k
    def far(self, p): return float((np.array(p, float) - self.eye) @ self.w)


def bars_page(c, x, y, w, h, rows, a=1., paper=PAPER, bar_="#8D8675", seed=1, cols=None, shown=1.):
    """A lit page with grey bars for text. cols: colour of a row, by number."""
    if a < .01: return
    box(c, x + .07, y - .07, w, h, .05, "#000000", .35 * a); box(c, x, y, w, h, .05, paper, a); g = np.random.default_rng(seed).uniform(.78, 1, rows); pitch = h * .86 / rows
    for k in range(rows):
        f = float(np.clip(shown * rows - k, 0, 1))
        if f > 0: X0 = x - w * .43; Y = y + h * .43 - pitch * (k + .5); L = w * .86 * g[k] * (.55 if k == rows - 1 else 1) * f; stroke(c, [(X0, Y), (X0 + L, Y)], pitch * .46, (cols or {}).get(k, bar_), a)
def bubble(c, x, y, w, h, left=True, color="#39435C", a=1., rows=2, bars_=INK):
    if a < .01: return
    box(c, x, y, w, h, .2, color, a); s = -1 if left else 1; ink(c, color, a); c.move_to(x + s * (w / 2 - .35), y - h / 2 + .02); c.line_to(x + s * (w / 2 + .12), y - h / 2 - .28); c.line_to(x + s * (w / 2 - .75), y - h / 2 + .02); c.close_path(); c.fill()
    for k in range(rows): Y = y + h * .5 - h * (k + .5) / rows; q = w * (.78 if k < rows - 1 else .5); stroke(c, [(x - w * .39, Y), (x - w * .39 + q, Y)], h / rows * .26, bars_, .85 * a)
def person(c, x, y, s=1., color="#8792AB", a=1.):
    if a < .01: return
    disc(c, x, y + .98 * s, .31 * s, color, a); ink(c, color, a); c.move_to(x - .62 * s, y); c.curve_to(x - .62 * s, y + .85 * s, x + .62 * s, y + .85 * s, x + .62 * s, y); c.close_path(); c.fill()


class Story(VoiceScene):
    """The scenes of this video. self.w("a1", 3.4) waits until 3.4 seconds into that line."""
    def w(self, line, s=0.): self.until(self.T[line] + s)
    def rest(self, line, s=0., least=.3): return max(least, self.T[line] + s - self.renderer.time)

# ---------------------------------------------------------------- the fingerprints
HUMAN, SMOOTH = "#DDE3F0", "#F0CF6A"
def _prints(cols=14, rows=8, step=150, seed=3):
    """A sheet of overlapping fingerprints that repeats without a seam: the ridges, for the alpha channel."""
    g = np.random.default_rng(seed); sx = 129; w, h = cols * sx, rows * step; best = np.full((h, w), 9., np.float32); out = np.zeros((h, w), np.float32); s = np.arange(-125, 126); x, y = np.meshgrid(s.astype(np.float32), s.astype(np.float32))
    for j in range(rows):
        for i in range(cols):
            cx, cy = int((i + .5 * (j % 2)) * sx + g.uniform(-13, 13)), int(j * step + g.uniform(-13, 13)); th = g.uniform(-.6, .6); at = np.ix_((cy + s) % h, (cx + s) % w)
            u, q = (x * np.cos(th) + y * np.sin(th)) / 58, (y * np.cos(th) - x * np.sin(th)) / 78; r = np.hypot(u, q); warp = r + .05 * np.sin(5 * u + g.uniform(0, 6)) * np.cos(4 * q + 1) + .10 * np.maximum(0, q - .1) * abs(u)
            ridge = np.clip(.5 + 1.1 * np.sin(2 * np.pi * warp * 5.2 + np.arctan2(q, u) * (g.integers(0, 2))), 0, 1) * np.clip((1.02 - r) / .10, 0, 1); B_, O_ = best[at], out[at]; m = r < B_; B_[m] = r[m]; O_[m] = ridge[m]; best[at], out[at] = B_, O_
    return out
_RIDGES = _prints()
def _tint(color, a=1.):
    al = (np.clip(_RIDGES * a, 0, 1) * 255).astype(np.uint8); k = rgb(color); buf = np.zeros((*al.shape, 4), np.uint8); buf[..., 3] = al
    for i in range(3): buf[..., 2 - i] = (al * k[i]).astype(np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, al.shape[1], al.shape[0], al.shape[1] * 4); return s
_SHEETS = {}
def whorls(c, color=HUMAN, a=1., size=1., dx=0., dy=0.):
    """Fills the current path. size 1: one fingerprint is about 1.2 units high."""
    if a < .01: c.new_path(); return
    if color not in _SHEETS: _SHEETS[color] = _tint(color)
    p = cairo.SurfacePattern(_SHEETS[color]); p.set_extend(cairo.EXTEND_REPEAT); k = 125 / size; p.set_matrix(cairo.Matrix(k, 0, 0, -k, 900 + dx * k, 520 + dy * k)); c.save(); c.clip(); c.set_source(p); c.paint_with_alpha(float(np.clip(a, 0, 1))); c.restore()
def finger(c, x, y, h, color=HUMAN, a=1., turn=0.):
    """One fingerprint, h high, drawn as lines, so that it stays sharp at any size."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(turn); c.scale(h * .37, h * .5); c.new_path()
    for k in range(6):
        r = .10 + .165 * k; n = 60; gap = .5 * (k % 2)
        for i in range(n + 1): t = 2 * np.pi * i / n * (1 - .07 * (k % 3)) + 1.9 * k + gap; q = r + .035 * np.sin(3 * t + k); (c.move_to if i == 0 else c.line_to)(q * np.cos(t), q * np.sin(t))
    c.restore(); ink(c, color, a); c.set_line_width(.042 * h); c.stroke()


# ---------------------------------------------------------------- the race
RACE = np.genfromtxt(DATA / "go_curves.csv", delimiter=",", skip_header=1)
_H = np.r_[0, RACE[:, 0], 72]; _soft = lambda y: np.convolve(np.pad(y, 2, "edge"), np.ones(3) / 3, "same")[2:-2]
GOLDY, WHITEY = (np.r_[y[0], y, y[-1]] for y in (_soft(np.nan_to_num(RACE[:, k], nan=np.nanmedian(RACE[-6:, k]))) for k in (1, 2))); WHITEY[0] = 1000; GOLDY[0] = -3450
gold_at, white_at = (lambda h: float(np.interp(h, _H, GOLDY))), (lambda h: float(np.interp(h, _H, WHITEY)))
class Box:
    """Where the race stands on the frame."""
    def __init__(self, x0=-6.1, x1=6.2, y0=-2.90, y1=3.05, lo=-3500, hi=4900): self.__dict__.update(x0=x0, x1=x1, y0=y0, y1=y1, lo=lo, hi=hi)
    def x(self, h): return self.x0 + (self.x1 - self.x0) * h / 72
    def y(self, e): return self.y0 + (self.y1 - self.y0) * (e - self.lo) / (self.hi - self.lo)
FULL = Box()
def hills(c, B, upto=72., a=1., t=0., white=1., gold=1., fill=1., wide=1.):
    """Both curves up to that hour. White: fingerprints. Gold: smooth light."""
    if a < .01: return
    hs = np.r_[_H[_H < upto], upto]; W_, G_ = [(B.x(h), B.y(white_at(h))) for h in hs], [(B.x(h), B.y(gold_at(h))) for h in hs]
    def under(P): c.move_to(P[0][0], B.y0); [c.line_to(*p) for p in P]; c.line_to(P[-1][0], B.y0); c.close_path()
    if len(hs) < 2: return
    if white > .01:
        under(W_); g = cairo.LinearGradient(0, B.y0, 0, B.y(3800)); g.add_color_stop_rgba(0, *rgb("#2B3142"), .25 * a * white * fill); g.add_color_stop_rgba(1, *rgb("#59617A"), .75 * a * white * fill); c.set_source(g); c.fill(); under(W_); whorls(c, HUMAN, .42 * a * white * fill, .62 * min(1.6, (B.x1 - B.x0) / 12.3))
    if gold > .01:
        under(G_); g = cairo.LinearGradient(0, B.y0, 0, B.y(4400)); g.add_color_stop_rgba(0, *rgb("#5A4718"), .10 * a * gold * fill); g.add_color_stop_rgba(1, *rgb("#C99A35"), .62 * a * gold * fill); c.set_source(g); c.fill()
    for P, col, k in ((W_, INK, white), (G_, GOLD, gold)):
        if k > .01: stroke(c, P, .20 * wide, col, .16 * a * k); stroke(c, P, .085 * wide, col, a * k); x, y = P[-1]; r = (.13 + .02 * np.sin(3 * t)) * wide; glow(c, x, y, r * 4.5, col, .6 * a * k); disc(c, x, y, r, col, a * k)
def axes(c, B, a=1., hours=True):
    if a < .01: return
    stroke(c, [(B.x0, B.y0), (B.x1, B.y0)], .045, SOFT, .8 * a)
    if hours:
        for h in range(0, 73, 24): stroke(c, [(B.x(h), B.y0), (B.x(h), B.y0 - .08)], .045, SOFT, .8 * a); stroke(c, [(B.x(h), B.y0), (B.x(h), B.y1)], .02, SOFT, .16 * a)
def days(B=FULL, size=30, y=-.43): return VGroup(*[label(s, B.x(h) + d, B.y0 + y, size, SOFT) for h, s, d in ((0, "start", .15), (24, "day 1", 0), (48, "day 2", 0), (72, "day 3", -.25))]).set_z_index(6)
def near(span, h=0.):
    """The camera close to the first hours: `span` hours fill the frame. It backs away by itself, so that hour h stays inside."""
    return Box(x1=-6.1 + 12.3 * 72 / min(72., max(span, 1.13 * h)))
def near_days(m, size=30, y=-.43):
    """The names under the axis, for a picture m with the dials span and h. They travel with the camera."""
    G = VGroup(*[label(s, 0, FULL.y0 + y, size, SOFT) for s in ("start", "6 hours", "12 hours", "day 1", "day 2", "day 3")]).set_z_index(6); D = ((0, .15), (6, 0), (12, 0), (24, 0), (48, 0), (72, -.25))
    def step(g):
        B = near(m["span"], m["h"]); wide = (B.x1 - B.x0) / 12.3
        for q, (h, d) in zip(g, D): x = B.x(h) + d; show = x < 6.3 and (h not in (6, 12) or wide > 2.3); q.set_x(x if show else 0.); q.set_opacity(1. if show else 0.)
    step(G); return G.add_updater(step)
READ = "Silver et al. 2017, Figure 3a, read off"


# ---------------------------------------------------------------- Go
def _game(seed, near, n=110, size=19):
    g = np.random.default_rng(seed); S = []
    for k in range(4000):
        if S and g.random() < near: b = S[g.integers(max(0, len(S) - 5), len(S))]; p = (b[0] + g.integers(-1, 2), b[1] + g.integers(-1, 2))
        elif S and g.random() < .6: b = S[g.integers(0, len(S))]; p = (b[0] + g.integers(-3, 4), b[1] + g.integers(-3, 4))
        else: p = (int(g.choice([3, 9, 15])) + g.integers(-1, 2), int(g.choice([3, 9, 15])) + g.integers(-1, 2))
        if 0 <= p[0] < size and 0 <= p[1] < size and (int(p[0]), int(p[1])) not in [s[:2] for s in S]: S.append((int(p[0]), int(p[1]), len(S) % 2))
        if len(S) == n: break
    return S
def _scatter(seed, n=110): g = np.random.default_rng(seed); q = g.permutation(361)[:n]; return [(int(i % 19), int(i // 19), k % 2) for k, i in enumerate(q)]
GAME, CLUMSY, RANDOM = _game(5, .12), _game(8, .94), _scatter(4)
def goban(c, V, stones, n, a=1., half=1., lift=2.2, print_=0., gold=0.):
    """V: a View, or any function from (x, y up, z) to screen. The board lies from -half to half. The last stones are still falling."""
    if a < .01: return
    e = 1.10 * half; P = lambda x, z, y=0.: V((x, y, z))[:2]
    def quad(q, col, al): c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); ink(c, col, al); c.fill()
    x, y, k = V((0, 0, 0)); glow(c, x, y - .1, 2.1 * k * half, "#E9BE52" if gold > .5 else "#8792AB", .26 * a)
    quad([P(-e, e), P(e, e), P(e, e, -.16 * half), P(-e, e, -.16 * half)], "#6B5326", a); quad([P(-e, -e), P(e, -e), P(e, e), P(-e, e)], "#B3935A", a)
    if print_ > .01: q = [P(-e, -e), P(e, -e), P(e, e), P(-e, e)]; c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); whorls(c, "#4A3713", .55 * print_ * a, .5)
    g = 2 * half / 18
    for i in range(19): s = -half + g * i; stroke(c, [P(s, -half), P(s, half)], .008 * k * half, "#3A2E14", .9 * a); stroke(c, [P(-half, s), P(half, s)], .008 * k * half, "#3A2E14", .9 * a)
    for m, (i, j, w) in sorted(enumerate(stones), key=lambda q: q[1][1]):
        f = float(np.clip(n - m, 0, 1))
        if f < .01: continue
        X, Z = -half + g * i, -half + g * j; h = lift * half * (1 - sm(f)) ** 1.5; sx, sy, q = V((X, 0, Z)); tx, ty, q2 = V((X, h + .035 * half, Z)); flat = abs(P(X, Z + .1)[1] - P(X, Z)[1]) / (.1 * q); r = g * .47 * q
        c.save(); c.translate(sx + .08 * r, sy - .1 * r); c.scale(1, max(.25, flat)); disc(c, 0, 0, r, "#2A210E", .55 * f * a); c.restore()
        c.save(); c.translate(tx, ty); c.scale(1, max(.25, flat) * .9 + .1); d = cairo.RadialGradient(-.35 * r, .4 * r, .05 * r, 0, 0, r); hi, lo = (("#FFFFFF", "#BFC3CC") if w else ("#596074", "#0C0E14")); d.add_color_stop_rgba(0, *rgb(hi), a * min(1, 4 * f)); d.add_color_stop_rgba(1, *rgb(lo), a * min(1, 4 * f)); c.set_source(d); c.arc(0, 0, r, 0, 7); c.fill(); c.restore()
def slant(x=0., y=0., k=1., high=50.): r = np.radians(high); return View(0., aim=(0, 0, 0), eye=(0, 9 * np.sin(r), 9 * np.cos(r)), f=9. * k, at=(x, y))
def flat(x, y, k): return lambda p: (x + k * p[0], y + k * (p[1] - p[2]), k)
def mini(c, x, y, s, color=None, a=1., seed=0, prints=False):
    """A tiny board, coloured by its winner."""
    if a < .01: return
    box(c, x, y, s, s, .06 * s, "#2B3142" if color is None else color, a)
    if prints and color is not None: c.rectangle(x - s / 2, y - s / 2, s, s); whorls(c, "#3B4356", .8 * a, .30)
    g = np.random.default_rng(seed); dk = "#5B6478" if color is None else "#22242C"
    for _ in range(7): i, j = g.integers(-2, 3, 2); disc(c, x + i * s * .17, y + j * s * .17, s * .075, dk, .75 * a)
def spread(n, across, step, x=0., y=0.): rows = -(-n // across); return [(x + (k % across - (across - 1) / 2) * step, y - (k // across - (rows - 1) / 2) * step) for k in range(n)]


# ---------------------------------------------------------------- the essay and the tower
def essay(c, x, y, h, a=1., t=0., hot=None, beam=None, seed=7):
    """The page. hot: {row: strength}, rows from 0 to 31. beam: 0 to 1, a light that searches it from top to bottom."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, "#8D8675", .30 * a); box(c, x + .06, y - .08, w, h, .04, "#000000", .4 * a); box(c, x, y, w, h, .04, PAPER, a); g = np.random.default_rng(seed).uniform(.93, 1, 32); X = x - w * .42; p = h * .76 / 31
    rect(c, x - w * .22, y + h * .425, w * .44, h * .026, "#4B4A4C", a)
    for k in range(32):
        Y = y + h * .36 - k * p; L = w * .84 * (g[k] if k not in (6, 11, 17, 21, 27, 31) else .55); q = (hot or {}).get(k, 0.)
        if q > .01: rect(c, X - .04, Y - p * .42, L + .08, p * .84, "#F2C94C", .85 * q * a)
        stroke(c, [(X, Y), (X + L, Y)], p * .34, "#8D8675" if q < .5 else "#4B4A4C", a)
    if beam is not None: Y = y + h * (.45 - .9 * beam); gr = cairo.LinearGradient(0, Y - .5, 0, Y + .5); [gr.add_color_stop_rgba(s, 1, .93, .6, o * a) for s, o in ((0, 0), (.5, .55), (1, 0))]; c.set_source(gr); c.rectangle(x - w / 2, max(Y - .5, y - h / 2), w, min(Y + .5, y + h / 2) - max(Y - .5, y - h / 2)); c.fill()
def person3(c, x, y, s, a=1.): glow(c, x, y + .7 * s, 1.5 * s, GOLD, .35 * a); person(c, x, y, s, "#F5F5F5", a)
def chips(c, spots, s, a=1., t=0., color="#59617A", on=1.):
    """Processors: a dark square with pins and a lit core."""
    for k, (x, y) in enumerate(spots):
        for i in (-.28, 0, .28): stroke(c, [(x + i * s, y - .52 * s), (x + i * s, y + .52 * s)], .05 * s, "#8792AB", .8 * a); stroke(c, [(x - .52 * s, y + i * s), (x + .52 * s, y + i * s)], .05 * s, "#8792AB", .8 * a)
        box(c, x, y, .82 * s, .82 * s, .08 * s, "#262C3B", a, color, .035 * s); q = on * (.65 + .35 * np.sin(3 * t + 1.7 * k)); box(c, x, y, .40 * s, .40 * s, .05 * s, mixed(rgb("#3B4356"), rgb(color), q), a)
        if on > .01: glow(c, x, y, .8 * s, color, .25 * q * a)
def fork(c, x, y, h, depth, w, a=1., t=0., color=INK, tips=None, spin=0.):
    """A search tree that hangs from (x, y): `depth` may be a fraction, the last level grows. w: how wide it gets."""
    if a < .01: return
    rows = [[(x, y)]]; n = int(np.ceil(depth)); dy = h / max(depth, 1)
    for d in range(1, n + 1):
        f = min(1., depth - d + 1); up = rows[-1]; m = len(up) * 3 if d < 6 else len(up) * 2; row = []
        for i in range(m): px, py = up[i * len(up) // m]; tx = x + w * (d / depth) ** .8 * ((i + .5) / m - .5) if depth > 0 else x; ty = y - dy * d; row.append((px + (tx - px) * f, py + (ty - py) * f))
        ink(c, color, a * (.75 if d < 4 else .42)); c.set_line_width(max(.010, .065 / d))
        for i, q in enumerate(row): p = up[i * len(up) // m]; c.move_to(*p); c.line_to(*q)
        c.stroke(); rows.append(row)
    for i, q in enumerate(rows[-1]):
        b = .5 + .5 * np.sin(2.7 * i + 4 * t)
        if len(rows[-1]) < 260 or i % 3 == 0: disc(c, *q, .035 if len(rows[-1]) > 90 else .07, tips or GOLD, a * (.35 + .65 * b))
    return rows
def corner(z=6): return small(READ, 6.75, -3.74).set_z_index(30)
def lines_(rows, x, y, size=44, gap=.80, color=INK, weight="BOLD"): return VGroup(*[label(s, x, y - k * gap, size, color, weight) for k, s in enumerate(rows)]).set_z_index(20)
def slab(rows, x, y, size=40, gap=.74, color=INK, edge=EDGE, weight="SEMIBOLD"):
    """Lines of text on a dark card, centred at (x, y)."""
    t = lines_(rows, x, 0, size, gap, color, weight); w = t.width + .6; h = gap * (len(rows) - 1) + size * .0158 + .34; t.shift([0, y + gap * (len(rows) - 1) / 2 - .0040 * size, 0])
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13, stroke_color=edge, stroke_width=1.8, fill_color=PANEL, fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(20)
def king(c, x, y, s, color, a=1.):
    """A chess king, s high."""
    P = lambda *q: [c.line_to(x + u * s, y + w * s) if n else c.move_to(x + u * s, y + w * s) for n, (u, w) in enumerate(q)]
    for off, col in ((.03, "#12141C"), (0, color)):
        c.save(); c.translate(off * s, -off * s); P((-.30, -.5), (.30, -.5), (.27, -.36), (.16, -.30), (.13, .04), (.25, .20), (.17, .30), (0, .25), (-.17, .30), (-.25, .20), (-.13, .04), (-.16, -.30), (-.27, -.36)); c.close_path(); ink(c, col, a); c.fill(); stroke(c, [(x, y + .25 * s), (x, y + .50 * s)], .07 * s, col, a); stroke(c, [(x - .09 * s, y + .41 * s), (x + .09 * s, y + .41 * s)], .07 * s, col, a); c.restore()
def next_card(s, size=72): return VGroup(label("Next", 0, .95, 36, SOFT), label(s, 0, -.35, size, INK, "BOLD")).set_z_index(26)


# ---------------------------------------------------------------- the tower of 2.1, small enough to stand in another picture
sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
import machine as tower
_TOWER = {}
def tower_at(c, m, x, y, h, a=1., gold=0., glow_=.25):
    """The language model, h high, its foot at (x, y). m: the Painted it's drawn in. Cut out of its own dark picture."""
    if a < .01 or h < .05: return
    q = h / 6.4; H = max(160, int(round(8 * q * m.px / 40)) * 40); W = int(H * .80 / 4) * 4; key = (H, round(m.time * 30))
    if key not in _TOWER:
        _TOWER.clear(); P = tower.Paint(W, H); o = P(tower.defaults() | dict(cam=26.2, zoom=.134, stretch=2.35, merge=.78, shell=1., water=1., gold=0., foot=2.4, top=tower.ROOF + .2, camx=.22), m.time)
        n = tower.NIGHT.astype(np.float32); al = np.clip((np.abs(o - n).max(-1, keepdims=True) - .004) / .075, 0, 1); al = al * al * (3 - 2 * al); pm = np.clip(o - n * (1 - al), 0, al); b = np.empty((H, W, 4), np.uint8); b[..., :3] = pm[..., ::-1] * 255; b[..., 3] = al[..., 0] * 255; b = np.ascontiguousarray(b); _TOWER[key] = (cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, W, H, W * 4), b)
    s = _TOWER[key][0]; glow(c, x, y + h * .5, h * .72, "#4E8FD0", glow_ * a); k = 8 * q / H; c.save(); c.translate(x, y + 3.19 * q); c.scale(k, -k); c.set_source_surface(s, -W / 2, -H / 2); c.paint_with_alpha(float(np.clip(a, 0, 1))); c.restore()
    if gold > .01: Y = y + 5.80 * q; glow(c, x, Y, 1.5 * q + .7, GOLD, .55 * gold * a); box(c, x, Y + .10 * q, 4.7 * q, .30 * q, .05 * q, GOLD, a * gold)
def cross(c, x, y, r, a=1., w=.12): stroke(c, [(x - r, y - r), (x + r, y + r)], w, WRONG, a); stroke(c, [(x - r, y + r), (x + r, y - r)], w, WRONG, a)
def tick(c, x, y, r, a=1., w=.12, color=GOLD): stroke(c, [(x - r, y), (x - .25 * r, y - .75 * r), (x + r, y + .8 * r)], w, color, a)
def outline(m):
    """The letters of a label as paths: a list of arrays of cubic pieces (n, 4, 2)."""
    return [g.points[:, :2].reshape(-1, 4, 2) for g in m.family_members_with_points()]
def trace(c, P):
    last = None
    for q in P:
        if last is None or np.hypot(*(q[0] - last)) > 1e-3: c.move_to(*q[0])
        c.curve_to(*q[1], *q[2], *q[3]); last = q[3]
