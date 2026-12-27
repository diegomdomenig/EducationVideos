"""Pieces shared by the scenes of 6.4. Painted with cairo on the Painted picture of 5.4; only words are Manim text. The helpers up to `title` are those of 6.2.

    View           a camera that walks round a stage: turn 0 looks through the little camera on the tripod, turn 1 stands at the side. Everything on stage is
                   three-dimensional and goes through this one projection, so what looks right from the front and wrong from the side really is one object
    Stage          collects solids (ball, rod, quad, block) and paints them from back to front
    hand, camera, people, stage_floor      what stands on the stage
    hopper         the one-legged robot, from falling over to a clean backflip
    Rail           2017 to 2022 as a rail of light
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
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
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
_net = [(4, 0), (5, 1), (4, 2), (1, 3)]
def judge(c, x, y, h, t=0., act=0., a=1.):
    """The calculator, opened: a display on top, and a small network behind glass. Its display's centre is judge_screen(x, y, h)."""
    if a < .01: return
    w = h * .80; glow(c, x, y, h * .95, GOLD, (.06 + .20 * act) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .014 * h + .015); box(c, x, y + .29 * h, w * .84, .29 * h, .03 * h, "#0B0D13", a); box(c, x, y - .17 * h, w * .84, .50 * h, .03 * h, "#161A25", a, EDGE, .02)
    P_ = [[(x + (l - 1.5) * w * .24, y - .17 * h + (i - (n - 1) / 2) * .098 * h) for i in range(n)] for n, l in _net]
    for l in range(3):
        for i, p in enumerate(P_[l]):
            for j, q in enumerate(P_[l + 1]):
                stroke(c, [p, q], .006 * h, SOFT, .35 * a); f = (t * 1.1 + .37 * i + .21 * j - .3 * l) % 1
                if act > .01 and (i + j + int(t * 1.1 + .37 * i + .21 * j - .3 * l)) % 3 == 0: disc(c, *mixed(p, q, f), .012 * h, GOLD, act * a)
    for l in range(4):
        for i, p in enumerate(P_[l]): b = .5 + .5 * np.sin(2.4 * t - 1.2 * l + 1.7 * i); disc(c, *p, .026 * h, INK, a); disc(c, *p, .026 * h, GOLD, act * b * a)
judge_screen = lambda x, y, h: np.array([x, y + .29 * h, 0.])
def paper(lines, x, y, size=40, w=None, h=None, gap=.72, z=2):
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); s = sheet(w or t.width + 1.0, h or t.height + .9).move_to([x, y, 0]); g = VGroup(s, t).set_z_index(z); g.lines = t; return g
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)

# ---------------------------------------------------------------- the stage, seen by one true projection
BALL, RB, EYE = np.array([0., .62, 0.]), .62, np.array([0., 3.0, 9.])
class View:
    """turn 0: at EYE, looking at `aim`. turn 1: at the side, from +x, `far` units away, looking at `aim2`. A point nearer to the first eye is further left from the side."""
    def __init__(self, turn=0., aim=BALL, eye=EYE, aim2=(0, 1.5, 4.7), far=15.5, side=88., rise=9., f=15.5, at=(0, 0), zoom=1.):
        aim, eye, aim2 = (np.array(q, float) for q in (aim, eye, aim2)); d = eye - aim; D = np.linalg.norm(d); el0 = np.arcsin(d[1] / D); th0 = np.arctan2(d[0], d[2]); s = turn; th = th0 + (np.radians(side) - th0) * s; el = el0 + (np.radians(rise) - el0) * s; D = D + (far - D) * s; self.aim = aim + (aim2 - aim) * s
        self.eye = self.aim + D * np.array([np.sin(th) * np.cos(el), np.sin(el), np.cos(th) * np.cos(el)]); w = self.aim - self.eye; self.w = w / np.linalg.norm(w); u = np.cross(self.w, [0, 1, 0]); self.u = u / np.linalg.norm(u); self.v = np.cross(self.u, self.w); self.f, self.at, self.zoom = f * zoom, np.array(at, float), zoom
    def __call__(self, p):
        """Screen x, y, and the size of one unit there."""
        q = np.array(p, float) - self.eye; z = max(q @ self.w, .3); k = self.f / z; return self.at[0] + k * (q @ self.u), self.at[1] + k * (q @ self.v), k
    def far(self, p): return float((np.array(p, float) - self.eye) @ self.w)


STEEL, JOINT = "#D3DBEA", "#8792AB"
class Stage:
    def __init__(self, c, view, a=1.): self.c, self.view, self.a, self.items = c, view, a, []
    def add(self, p, fn, near=0.): self.items.append((self.view.far(p) - near, fn)); return self
    def paint(self): [fn() for _, fn in sorted(self.items, key=lambda q: -q[0])]; self.items = []
    def ball(self, p, r, color=INK, a=1., halo=.25, near=0.):
        def fn():
            x, y, k = self.view(p); R = r * k; al = a * self.a; col = rgb(color)
            if halo: glow(self.c, x, y, R * 2.2, color, halo * al)
            disc(self.c, x, y, R, col * .30, al); g = cairo.RadialGradient(x - .32 * R, y + .38 * R, .05 * R, x, y, R); g.add_color_stop_rgba(0, *np.minimum(col * 1.1 + .08, 1), al); g.add_color_stop_rgba(.55, *(col * .82), al); g.add_color_stop_rgba(1, *(col * .34), al); self.c.set_source(g); self.c.arc(x, y, R, 0, 7); self.c.fill()
        return self.add(p, fn, near)
    def rod(self, p, q, r, color=STEEL, a=1., near=0.):
        """A round bar, thinner where it's further away."""
        def fn():
            (x0, y0, k0), (x1, y1, k1) = self.view(p), self.view(q); al = a * self.a; d = np.array([x1 - x0, y1 - y0]); n = np.hypot(*d); d = d / n if n > 1e-6 else np.array([1., 0]); m = np.array([-d[1], d[0]]); m = m if m[0] < 0 or (m[0] == 0 and m[1] > 0) else -m; col = rgb(color); c = self.c
            for w, off, shade in ((1., 0., .26), (.86, .0, .62), (.56, .20, .95), (.16, .42, 1.25)):
                a0, a1 = np.array([x0, y0]) + m * off * r * k0, np.array([x1, y1]) + m * off * r * k1; w0, w1 = w * r * k0, w * r * k1; ink(c, np.minimum(col * shade, 1), al); c.move_to(*(a0 + m * w0)); c.line_to(*(a1 + m * w1)); c.line_to(*(a1 - m * w1)); c.line_to(*(a0 - m * w0)); c.close_path(); c.fill(); c.arc(*a0, w0, 0, 7); c.fill(); c.arc(*a1, w1, 0, 7); c.fill()
        return self.add((np.array(p, float) + np.array(q, float)) / 2, fn, near)
    def quad(self, pts, color, a=1., edge=None, lw=.03, near=0., draw=None):
        """A flat patch. draw(c, at) paints on it afterwards: at(s, t) is a point s along the lower edge and t up the side."""
        P = [np.array(p, float) for p in pts]
        def fn():
            q = [self.view(p) for p in P]; c = self.c; c.move_to(*q[0][:2]); [c.line_to(*r[:2]) for r in q[1:]]; c.close_path(); ink(c, color, a * self.a); c.fill()
            if edge: stroke(c, [r[:2] for r in q + q[:1]], lw * q[0][2] / 1.7, edge, a * self.a)
            if draw: draw(c, lambda s, t: self.view(P[0] + (P[1] - P[0]) * s + (P[3] - P[0]) * t)[:2])
        return self.add(sum(P) / len(P), fn, near)
    def line(self, p, q, w, color, a=1., near=0., dash=None):
        def fn():
            (x0, y0, k0), (x1, y1, k1) = self.view(p), self.view(q); n = min(k0, k1) / 1.7
            if dash: self.c.set_dash([dash, dash])
            stroke(self.c, [(x0, y0), (x1, y1)], w * n, color, a * self.a); self.c.set_dash([])
        return self.add((np.array(p, float) + np.array(q, float)) / 2, fn, near)
    def block(self, lo, hi, color, a=1., near=0.):
        """A solid box between two corners, its lit faces only."""
        lo, hi = np.array(lo, float), np.array(hi, float); mid = (lo + hi) / 2; e = self.view.eye; col = rgb(color); faces = []
        for ax, shade in ((0, .72), (1, 1.0), (2, .88)):
            s = hi if e[ax] > hi[ax] else lo if e[ax] < lo[ax] else None
            if s is None: continue
            o = [q for q in range(3) if q != ax]; P = []
            for i, j in ((0, 0), (1, 0), (1, 1), (0, 1)): p = np.empty(3); p[ax] = s[ax]; p[o[0]] = (lo, hi)[i][o[0]]; p[o[1]] = (lo, hi)[j][o[1]]; P.append(p)
            faces.append((P, shade))
        def fn():
            for P, shade in faces:
                q = [self.view(p)[:2] for p in P]; self.c.move_to(*q[0]); [self.c.line_to(*r) for r in q[1:]]; self.c.close_path(); ink(self.c, np.minimum(col * shade, 1), a * self.a); self.c.fill(); stroke(self.c, [*q, q[0]], .025, np.minimum(col * 1.15, 1), .8 * a * self.a)
        return self.add(mid, fn, near)


def stage_floor(c, view, a=1., t=0., r=5.6, mid=(0, 0, 2.4), light_=1.):
    """The round, dark stage with a rim of light."""
    if a < .01: return
    z = np.linspace(0, 2 * np.pi, 90); ring = lambda R, y=0.: [view((mid[0] + R * np.sin(q), y, mid[2] + R * np.cos(q)))[:2] for q in z]
    def fill(P, col, al): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); ink(c, col, al); c.fill()
    fill(ring(r, -.35), "#0A0C12", a); fill(ring(r), "#1B2030", a); fill(ring(r * .82), "#20263A", a); fill(ring(r * .5), "#272E45", .8 * a)
    for w, o in ((.30, .10), (.14, .22), (.05, .95)): stroke(c, ring(r), w, "#B9C6E4", o * a * light_)
    stroke(c, ring(r * .82), .02, SOFT, .35 * a)


def hand(S, p, spread=.62, size=.8, a=1., slip=0., color=STEEL, tilt=0., near=0., up=5.):
    """A two-fingered robot hand whose grip is centred at p. spread: how far each fingertip is from the middle. slip: the left finger hangs lower and further in front."""
    p = np.array(p, float); z = size; P = lambda x, y, d=0.: p + np.array([x + tilt * y, y, d]); W = np.array([0, 1.95 * z, 0])
    palmL, palmR = P(-.52 * z, 1.95 * z), P(.52 * z, 1.95 * z); S.rod(P(0, 1.95 * z), P(0, up), .24 * z, color, a, near); S.ball(P(0, 2.6 * z), .36 * z, JOINT, a, 0, near + .1); S.rod(palmL, palmR, .30 * z, color, a, near + .05)
    for s in (-1, 1):
        sl = slip if s < 0 else 0.; kn = P(s * .60 * z, 1.9 * z); el = P(s * (spread + .52 * z), .95 * z - .25 * sl); tip = P(s * (spread + .10 * z) - .10 * sl, -.10 * z - .42 * sl, .25 * sl)
        S.rod(kn, el, .17 * z, color, a, near + .1); S.rod(el, tip, .15 * z, color, a, near + .15); S.ball(kn, .21 * z, JOINT, a, 0, near + .3); S.ball(el, .20 * z, JOINT, a, 0, near + .3); S.ball(tip, .17 * z, "#F2B56B", a, 0, near + .35)
def fake(ball, back, eye=EYE): d = np.array(eye, float) - ball; return ball + d / np.linalg.norm(d) * back       # on the line from the eye to the ball, so that from the front it covers the same spot


def camera(S, p, at, size=1., a=1., lamp=1., near=0.):
    """A film camera on a tripod, its lens at p, looking towards `at`."""
    p = np.array(p, float); d = np.array(at, float) - p; d /= np.linalg.norm(d); b = p - d * .55 * size; e = b - d * 1.15 * size; foot = np.array([b[0] - d[0] * .5, 0, b[2] - d[2] * .5]); hub = (b + e) / 2 - [0, .42 * size, 0]
    for z in (0, 2.1, 4.2): S.rod(hub, foot + np.array([np.sin(z), 0, np.cos(z)]) * .95 * size, .06 * size, "#8A90A0", a, near)
    S.rod(b, e, .42 * size, "#4C566E", a, near + .1); S.rod(b, p, .26 * size, "#79859F", a, near + .2); S.ball(p, .24 * size, "#9FD0D8", a, .35, near + .3)
    for k in (.25, .85): S.ball(b + (e - b) * k + [0, .72 * size, 0], .36 * size, "#5C6780", a, 0, near + .15)
    if lamp: S.ball(e + [0, .40 * size, 0], .10 * size, WRONG, a * lamp, .9, near + .4)
def people(S, x0, x1, z, n, h=1.5, a=1., color="#A9B4CC", lit=0., rows=1, near=0.):
    for r in range(rows):
        for i in range(n):
            x = x0 + (x1 - x0) * ((i + .5 * (r % 2)) / max(n - .5 * (rows > 1), 1)); p = np.array([x, 0, z + r * .9]); col = mixed(rgb(color), rgb(GOLD), lit)
            S.rod(p + [0, .16 * h, 0], p + [0, .42 * h, 0], .20 * h, col, a, near); S.ball(p + [0, .86 * h, 0], .17 * h, col, a, 0, near + .05)


def corners(c, a, w=13.4, h=7.3, x=0., y=0., s=.7):
    """The frame of the little camera: we're looking through it."""
    if a < .01: return
    for i in (-1, 1):
        for j in (-1, 1): X, Y = x + i * w / 2, y + j * h / 2; stroke(c, [(X - i * s, Y), (X, Y), (X, Y - j * s)], .07, INK, .85 * a)


# ---------------------------------------------------------------- the one-legged robot
def hopper(c, x, y, s, phase, skill=1., a=1., stiff=0., color="#EEF3FF", jump=1.):
    """One jump: phase 0 to 1, from the ground to the ground. skill 0: it topples over. 1: a clean backflip. stiff: jerky and bent. y is the ground."""
    if a < .01: return
    p = phase % 1.; air = float(np.clip((p - .22) / .56, 0, 1)); fly = 4 * air * (1 - air); crouch = np.exp(-((p - .15) / .08) ** 2) + .8 * np.exp(-((p - .84) / .07) ** 2)
    if stiff: air = air + stiff * .05 * np.sin(6 * np.pi * air)
    turn = 2 * np.pi * sm(air) * min(1., skill * 1.02) if skill > .75 else (.5 + 1.1 * skill) * sm(p) * np.pi * .5
    if skill <= .75: fly *= .25 + .6 * skill
    H = s * (.15 + 1.75 * skill) * fly * jump; tuck = sm(fly) * (.9 if not stiff else .15) * min(1, skill + .2) + .55 * crouch; bent = stiff * .35 * np.sin(9 * p * np.pi)
    A1, A2 = 1.05 * tuck + bent, -1.75 * tuck - .2 - bent; L = (.95, .80, .75); foot_ = .55
    pts = [np.zeros(2)]; ang = np.pi / 2                       # from the foot up: ankle, knee, hip, top
    for q, da in zip(L, (.35 * tuck + .1, -A2 * .62, -A1 * .9)): pts.append(pts[-1]); ang2 = ang + da; pts[-1] = pts[-2] + q * np.array([np.cos(ang2), np.sin(ang2)]); ang = ang2 if q != L[1] else ang2
    P = np.array(pts); F = np.array([[-.18, 0], [foot_ - .05, 0]]); mid = P[2] * .8 if skill > .75 or fly > .2 else np.zeros(2); R = np.array([[np.cos(turn), -np.sin(turn)], [np.sin(turn), np.cos(turn)]]); f = lambda Q: ((Q - mid) @ R.T + mid) * s + [x, y + H + .11 * s]
    P, F = f(P), f(F); low = min(P[:, 1].min(), F[:, 1].min()) - .11 * s; lift = max(0, y - low); P[:, 1] += lift; F[:, 1] += lift
    sh = max(.15, 1 - .3 * H / s); c.save(); c.translate(P[1:, 0].mean(), y - .05 * s); c.scale(1.1 * s * sh, .13 * s * sh); ink(c, "#05060A", .7 * a); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore(); glow(c, *P.mean(0), 2.5 * s, INK, .34 * a)
    def limb(u, v, w): stroke(c, [u, v], w * s * 1.3, rgb(color) * .34, a); stroke(c, [u, v], w * s * 1.1, rgb(color) * .80, a); d = np.array([-.13, .13]) * w * s; stroke(c, [u + d, v + d], w * s * .52, color, a)
    limb(F[0], F[1], .20); limb(P[0], P[1], .22); limb(P[1], P[2], .26); limb(P[2], P[3], .40)
    for q, r in ((P[0], .15), (P[1], .19), (P[2], .21)): disc(c, *q, r * s, "#5F6A83", a); disc(c, *q, r * s * .55, "#F2B56B", a)
    disc(c, *(P[3] + (P[3] - P[2]) * .02), .10 * s, INK, a)


# ---------------------------------------------------------------- the rail
YEARS, YX = ("2017", "2019", "2020", "2022"), (-5.1, -1.7, 1.7, 5.1)
class Rail(Painted):
    """at: 0 to 3, where the light is. len: how much of the rail is there."""
    def __init__(self, y=3.2, **v): self.y = y; super().__init__(Rail.paint, z=12, **(dict(a=1., len=1., at=0.) | v))
    def paint(self, c, v):
        a, y = v["a"], self.y; e = -6.9 + 13.8 * v["len"]
        if a < .01 or v["len"] < .01: return
        for w, o in ((.30, .08), (.14, .20), (.045, .95)): stroke(c, [(-6.9, y), (e, y)], w, INK, o * a)
        for k, x in enumerate(YX):
            if x < e: disc(c, x, y, .15, BG, a); disc(c, x, y, .11, SOFT if abs(k - v["at"]) > .5 else GOLD, a)
        x = float(np.interp(v["at"], range(4), YX))
        if x < e: glow(c, x, y, 1.0, GOLD, (.75 + .1 * np.sin(4 * self.time)) * a); disc(c, x, y, .17, "#FFFBEA", a)
    def years(self, now, size=38): return VGroup(*[label(s, x, self.y - .78, size + 10 if k == now else size, GOLD if k == now else SOFT, "BOLD") for k, (s, x) in enumerate(zip(YEARS, YX))]).set_z_index(13)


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
    def rail(self, k, before=None, y=3.2):
        """The rail comes in with the light at the year before, and moves on to year k."""
        b = k if before is None else before; r = Rail(y, at=b, a=0.); yr = r.years(k); self.add(r); self.play(r.to("a", 1.), FadeIn(yr), run_time=.4)
        if b != k: self.play(r.to("at", k), run_time=.9)
        return r, yr
def grid100(c, x, y, w, h, n, a=1., on=GOLD, off="#39435C"):
    """A hundred squares, filled column by column from the left; n of them lit."""
    cw, ch = w / 20, h / 5
    for k in range(100):
        i, j = divmod(k, 5); f = float(np.clip(n - k, 0, 1)); box(c, x - w / 2 + cw * (i + .5), y + h / 2 - ch * (j + .5), cw * .80, ch * .84, .05, rgb(off) * (1 - f) + rgb(on) * f, a)
def hatched(c, pts, a=1., color=WRONG):
    """A red patch with hatching between four screen points."""
    if a < .01: return
    c.save(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); ink(c, color, .25 * a); c.fill_preserve(); c.clip(); P = np.array(pts); x0, y0, x1, y1 = *P.min(0), *P.max(0); [stroke(c, [(q, y0), (q + y1 - y0, y1)], .05, color, .85 * a) for q in np.arange(x0 - (y1 - y0), x1, .28)]; c.restore(); stroke(c, [*pts, pts[0]], .05, color, a)


def post(c, x, y, h=1.6, a=1., color="#8A90A0"):
    """A peg in the ground that a cord is tied to."""
    box(c, x, y + h / 2, .30, h, .06, "#4B5162", a, color, .035); disc(c, x, y + h, .20, color, a); stroke(c, [(x - .55, y), (x + .55, y)], .07, color, a)
