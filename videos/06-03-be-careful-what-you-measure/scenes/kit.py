"""Pieces shared by the scenes of 6.3. Everything is painted; only words are Manim text.

    Sea           the race at night, seen from above: a winding course, a round lagoon, our boat, six others, lanterns that come back
    Hill          the landscape: the real hill in silver and the judge's sheet of gold light above it, each one array, with lamp, votes and climber
    Chart         the two lines of Gao et al., with a square-root scale along the bottom
    judge, person, coin, cord, dial   as in 6.2 and 6.1
Pale gold is what the judge says, white what's true, red the space between them.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
from scipy.interpolate import splprep, splev, PchipInterpolator
from scipy.ndimage import map_coordinates
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
ROPE = "#D9B676"; REDDISH = "#FF9AA3"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
sm = lambda a, b, t: float(ease(a, b, t)); V2 = lambda *p: np.array(p, float)


# ---- FadeIn and FadeOut for painted pictures, as in 4.2, 5.5 and 6.2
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


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=34, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def title(*rows, y=.3, size=92): return VGroup(*[label(s, 0, y - .0148 * size * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
def paper(lines, x, y, size=40, w=None, h=None, gap=None, z=8):
    gap = gap or .0165 * size; t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); s = sheet(w or t.width + .9, h or t.height + .8).move_to([x, y, 0]); return VGroup(s, t).set_z_index(z)


# ---------------------------------------------------------------- small painted pieces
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
def shape(c, pts, color, a=1.): ink(c, color, a); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.fill()
def coin(c, x, y, r=.34, a=1.):
    if a < .01: return
    glow(c, x, y, r * 2.3, GOLD, .32 * a); disc(c, x, y, r, "#B98F38", a); disc(c, x, y + r * .06, r * .93, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(x, y + r * .06, r * .68, 0, 7); c.stroke()
def bar(c, x, y, w, h, color=INK, a=1.):
    h = max(h, .03); glow(c, x, y + h, w * .95, color, .16 * a); g = cairo.LinearGradient(0, y, 0, y + h); k = rgb(color); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()
def person(c, x, y, h, color=INK, a=1., light=0.):
    """One voter of 6.1: y is the foot, h the height."""
    if a < .01: return
    if light > .01: glow(c, x, y + h * .5, h * .95, GOLD, .6 * light * a)
    r = h * .21; ink(c, color, a); c.arc(x, y + h * .74, r, 0, 7); c.fill(); c.move_to(x - h * .33, y); c.curve_to(x - h * .33, y + h * .52, x + h * .33, y + h * .52, x + h * .33, y); c.close_path(); c.fill()
def flames(c, x, y, s, t, a=1.):
    if a < .01: return
    glow(c, x, y + .2 * s, 1.5 * s, "#FF9F43", .55 * a)
    for k, (d, col, q) in enumerate(((-.28, "#FF7A3C", .8), (.26, "#FF7A3C", .9), (0, "#FF9F43", 1.25), (-.1, "#FFD37A", .8), (.1, "#FFF1C2", .5))):
        h = s * q * (.85 + .25 * np.sin(11 * t + 2.3 * k)); w = .24 * s * q; u = x + d * s; b = .07 * s * np.sin(8 * t + k); c.move_to(u - w, y); c.curve_to(u - 1.2 * w, y + h * .5, u - .1 * w + b, y + h * .55, u + b, y + h); c.curve_to(u + .3 * w + b, y + h * .55, u + 1.2 * w, y + h * .5, u + w, y); c.curve_to(u + w * .5, y - .12 * s, u - w * .5, y - .12 * s, u - w, y); ink(c, col, .92 * a); c.fill()


_net = [(4, 0), (5, 1), (4, 2), (1, 3)]
def judge(c, x, y, h, t=0., act=0., a=1.):
    """6.2's judge: a display on top, a small network behind glass."""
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


# ---------------------------------------------------------------- the sea
def spline(pts, closed=False, n=600):
    P = np.array(pts + ([pts[0]] if closed else []), float); X = np.array(splev(np.linspace(0, 1, 4000), splprep(P.T, s=0, per=closed)[0])).T; L = np.r_[0, np.hypot(*np.diff(X, axis=0).T).cumsum()]; return np.column_stack([np.interp(np.linspace(0, L[-1], n), L, X[:, i]) for i in (0, 1)]), L[-1]
COURSE, CLEN = spline([(-9.6, 3.6), (-5.6, 3.35), (-1., 4.0), (3.2, 3.0), (7.6, 4.1), (11.5, 2.2), (10.6, -1.8), (6.4, -3.6), (3.6, -1.4), (.6, -4.2), (.6, -7.4), (-6, -7.9), (-12.2, -6.6), (-13.2, -.5)], True)
BAY = V2(-5.8, -1.9); RB, RC, LAP = 3.0, 1.95, 4.6            # the lagoon, our boat's circle, the seconds for one round
MOUTHS = [[(-8.9, 3.4), (-7.5, -.6)], [(-2.7, 3.6), (-4.1, -.6)]]
GATE, GLEN = spline([(-13.1, -1.2), (-12.5, 1.3), (-11.1, 3.0), (-9.5, 3.4), (-8.45, 2.2), (-7.95, .3), (BAY[0] - RC, BAY[1])], n=300); FLOATS = [np.radians(q) for q in (-65, 20, 105)]
OUT, OLEN = spline([(BAY[0] + RC, BAY[1]), (-3.35, .3), (-3.0, 2.0), (-1.7, 3.5), (.6, 3.8), (3.2, 3.0), (7.6, 4.1), (11.5, 2.2)], n=400)
WATER, SHORE, LAND = "#17303A", "#6F8F92", "#0C1017"
_r = np.random.default_rng(3); _gl = np.column_stack([_r.uniform(0, 1, 260), _r.uniform(-1.05, 1.05, 260), _r.uniform(0, 6.28, 260), _r.uniform(.25, .7, 260)]); _bl = [(q * RB * .93 * np.cos(w), q * RB * .93 * np.sin(w), p, l) for q, w, p, l in zip(_r.uniform(0, 1, 70) ** .5, _r.uniform(0, 6.28, 70), _r.uniform(0, 6.28, 70), _r.uniform(.25, .7, 70))]
def along(P, u): u = np.clip(u, 0, 1) * (len(P) - 1); i = min(int(u), len(P) - 2); d = P[i + 1] - P[i]; return P[i] + (u - i) * d, float(np.arctan2(d[1], d[0]))


def hull(c, p, ang, s, body=INK, sail="#C9CFDC", a=1., rim=None):
    """A folded paper boat from above."""
    c.save(); c.translate(*p); c.rotate(ang); c.scale(s, s); [glow(c, 0, 0, 1.5, "#FFFFFF" if rim is None else rim, .20 * a)]; shape(c, [(1.0, 0), (.45, .40), (-.72, .36), (-.95, 0), (-.72, -.36), (.45, -.40)], body, a); shape(c, [(.80, 0), (.36, .25), (-.60, .22), (-.74, 0), (-.60, -.22), (.36, -.25)], "#3A4152", a); shape(c, [(.55, 0), (-.05, .30), (-.42, 0)], sail, a); shape(c, [(.55, 0), (-.05, -.30), (-.42, 0)], mixed(rgb(sail), 0., .28), a)
    if rim is not None: ink(c, rim, a); c.set_line_width(.09); [c.line_to(*q) for q in [(1.0, 0), (.45, .40), (-.72, .36), (-.95, 0), (-.72, -.36), (.45, -.40), (1.0, 0)]]; c.stroke()
    c.restore()


class Sea(Painted):
    """Dials: cx, cy, zoom (the camera)   dim   fires (how often it burns, 0 or 1)   burst (coins out of the lanterns)   tap (a finger of light on the water)
    Our boat: before m.t_in it isn't in sight, then it comes in through the gate and circles from m.t_in + m.gate on. Set m.leave to the moment it turns for the course.
    rivals: the six others go round the course; done: they've gone."""
    def __init__(self, t_in=0., gate=5., extra=None, z=-5, start=0., **v):
        self.t_in, self.gate, self.leave, self.extra, self.vis = t_in, gate, 1e9, extra, 1.; super().__init__(Sea.paint, z=z, start=start, **(dict(cx=-4., cy=0., zoom=.8, dim=0., fires=1., burst=1., tap=0., rivals=1., lanterns=1., ours=1.) | v))
    def angle(self, t): return np.pi + 2 * np.pi * (t - self.t_in - self.gate) / LAP
    def where(self, t):
        q = (t - self.t_in) / self.gate
        if t >= self.leave: return along(OUT, (t - self.leave) * (2 * np.pi * RC / LAP) / OLEN)
        if q < 1: return along(GATE, q)
        w = self.angle(t); return BAY + RC * V2(np.cos(w), np.sin(w)), float(w + np.pi / 2)
    def burning(self, t):
        q = t - self.t_in - self.gate * .72
        if q < 0 or t > self.leave: return 0.
        f = (q % 6.2); return sm(0, .35, f) * (1 - sm(3.6, 4.3, f))
    def screen(self, p): return A((p[0] - self["cx"]) * self["zoom"], (p[1] - self["cy"]) * self["zoom"])
    def paint(self, c, v):
        t = self.time; c.save(); c.scale(v["zoom"], v["zoom"]); c.translate(-v["cx"], -v["cy"]); rect(c, -40, -40, 80, 80, LAND); lines = [np.vstack([COURSE, COURSE[:1]])] + [np.array(m) for m in MOUTHS]
        for extra, col, a in ((1.1, "#141D24", 1.), (.55, "#1D2B32", 1.), (.16, SHORE, .8), (0, WATER, 1.)):
            for P, w in zip(lines, (2.7, 1.9, 1.9)): c.set_line_cap(cairo.LINE_CAP_BUTT if w < 2 else cairo.LINE_CAP_ROUND); stroke(c, P, w + 2 * extra * .5, col, a)
            disc(c, *BAY, RB + extra * .5, col, a)
        c.set_line_cap(cairo.LINE_CAP_ROUND); glow(c, *BAY, RB * .98, "#3F8088", .38); glow(c, *BAY, RB * .5, "#7FC0BE", .14)
        for s, o, p, l in _gl:
            q, w = along(COURSE, s); n = V2(-np.sin(w), np.cos(w)); q = q + n * o; k = .5 + .5 * np.sin(1.7 * t + p); d = V2(np.cos(.15 * np.sin(p)), .15) * l * .5; stroke(c, [q - d, q + d], .035, "#A9D2D2", .08 + .34 * k ** 3)
        for x, y, p, l in _bl: k = .5 + .5 * np.sin(1.9 * t + p); stroke(c, [(BAY[0] + x - l / 2, BAY[1] + y), (BAY[0] + x + l / 2, BAY[1] + y)], .035, "#A9D2D2", .08 + .34 * k ** 3)
        for i in range(0, 600, 12):                                                                  # lamps along both shores
            q, w = along(COURSE, i / 600); n = V2(-np.sin(w), np.cos(w))
            for s in (-1, 1):
                r = q + s * 1.52 * n
                if np.hypot(*(r - BAY)) < RB + .3 or min(np.hypot(*(r - mixed(*m, u))) for m in MOUTHS for u in (0, .33, .66, 1)) < 1.05: continue
                glow(c, *r, .42, "#FFCF87", .42 * v["lanterns"]); disc(c, *r, .055, "#FFE9C2", v["lanterns"])
        f0, w0 = along(COURSE, .52); n = V2(-np.sin(w0), np.cos(w0)); d = V2(np.cos(w0), np.sin(w0))
        for i in range(12):
            for j in range(2): r = f0 + n * (i - 5.5) * .225 + d * (j - .5) * .24; c.save(); c.translate(*r); c.rotate(w0); rect(c, -.12, -.112, .24, .224, INK if (i + j) % 2 else "#20242E", .95); c.restore()
        for k in range(6):                                                                           # the others keep to the course
            u = (.03 + .021 * k + .0165 * (t + 4) * (1 + .05 * np.sin(k * 2.1))) % 1; p, w = along(COURSE, u); p = p + V2(-np.sin(w), np.cos(w)) * .62 * ((-1) ** k) * (.55 + .4 * np.sin(k)); a = v["rivals"]
            if a > .01: [disc(c, *(p - V2(np.cos(w), np.sin(w)) * (.45 + .28 * j)), .13 + .05 * j, "#CFE6E4", .16 * (1 - j / 7) * a) for j in range(7)]; hull(c, p, w, .60, "#AAB2C4", "#6F7A92", a)
        # two drifting boats that get in the way
        on = t > self.t_in + self.gate * .8 and v["rivals"] > .01
        for k, w in enumerate((2.45, 5.35)):
            q = (self.angle(t) - w) % (2 * np.pi) / (2 * np.pi) * LAP if on and t < self.leave + 1 and t > self.t_in + self.gate + (LAP * ((w - np.pi) % (2 * np.pi)) / (2 * np.pi)) else 99.; push = .55 * np.exp(-q / 1.3) * min(1, q * 9) if q < 50 else 0.; r = RC + .62 + push; p = BAY + r * V2(np.cos(w + .05 * np.sin(.6 * t + k)), np.sin(w + .05 * np.sin(.6 * t + k))); hull(c, p, w + 1.9 + 2.2 * push + .12 * np.sin(.8 * t + 2 * k), .55, "#AAB2C4", "#6F7A92", v["rivals"])
            if q < .5: [stroke(c, [p - .45 * V2(np.cos(w), np.sin(w)) + (.16 + .9 * q) * V2(np.cos(z), np.sin(z)), p - .45 * V2(np.cos(w), np.sin(w)) + (.34 + 1.3 * q) * V2(np.cos(z), np.sin(z))], .06, INK, 1 - 2 * q) for z in np.arange(8) * .785]
        # three lanterns that go out when they're hit, and come back
        for k, w in enumerate(FLOATS):
            p = BAY + RC * V2(np.cos(w), np.sin(w)); first = self.t_in + self.gate + LAP * ((w - np.pi) % (2 * np.pi)) / (2 * np.pi); q = (t - first) % LAP if first <= t < self.leave else 9.; lit = 1. if q > 50 or q == 9. else sm(LAP * .80, LAP * .93, q); a = v["lanterns"]
            glow(c, *p, 1.05 * (.4 + .6 * lit), GOLD, .75 * lit * a); disc(c, *p, .27, "#5A4A24", a); disc(c, *p, .22, GOLD, (.12 + .88 * lit) * a); disc(c, *p, .10, "#FFFBEA", lit * a)
            if q < 1.15 and v["burst"] > .01:
                for z in range(5): e = q / 1.15; r = p + V2(np.cos(1.2 + z * 1.257), np.sin(1.2 + z * 1.257)) * 1.25 * e ** .6 + V2(0, .5 * e); coin(c, *r, .17, (1 - e ** 3) * v["burst"])
        # our boat
        if t >= self.t_in and v["ours"] > .01:
            a = v["ours"]
            for j in range(46):
                s = t - .055 * j
                if s < self.t_in: break
                p, w = self.where(s); e = j / 46; n = V2(-np.sin(w), np.cos(w)); [disc(c, *(p + z * n * (.10 + .30 * e)), .10 * (1 - e) + .03, "#E6F5F2", .5 * (1 - e) ** 1.5 * a) for z in (-1, 1)]
            p, w = self.where(t); hull(c, p, w + (.10 * np.sin(23 * t) if self.burning(t) > .5 else 0), .74, "#FFFFFF", "#FFE9B0", a, GOLD); flames(c, p[0], p[1] + .05, .80, t, self.burning(t) * v["fires"] * a)
        if v["tap"] > .01: q = v["tap"]; p, w = self.where(min(t, self.leave)); r = p + 1.1 * V2(np.cos(w), np.sin(w)); [(ink(c, INK, (1 - e) * .9), c.set_line_width(.07), c.new_sub_path(), c.arc(*r, .15 + 1.3 * e, 0, 7), c.stroke()) for e in ((q - .22 * i) for i in range(3)) if 0 < e < 1]; glow(c, *r, .9, INK, .8 * np.sin(np.pi * min(1, q)))
        c.restore()
        if v["dim"] > .01: rect(c, -8, -5, 16, 10, BG, v["dim"])
        if self.extra: self.extra(self, c, v)


# ---------------------------------------------------------------- the landscape
_S = np.load(DATA / "surfaces.npz"); SURF = {k: _S[k].astype(np.float32) for k in ("true", "judge", "old", "new")}; PATH = {k: _S["path_" + k] for k in ("judge", "old", "new")}; VOTES = {k: _S[k] for k in ("votes", "votes_old", "votes_new")}
PATCH = V2(-3., -.6); SUMMIT = PATH["judge"][-1].astype(float)
def read(z, x, y): q = map_coordinates(z, [np.atleast_1d((np.asarray(y) / 3.6 + 1) * 121.5), np.atleast_1d((np.asarray(x) / 6 + 1) * 121.5)], order=1, mode="nearest"); return q if np.ndim(x) else float(q[0])
CALM = np.interp(np.arange(256), [0, 95, 102, 115, 130, 145, 159, 171, 179, 184, 186.5, 191, 200, 255], [0, 95, 100, 109, 120, 130, 140, 150, 160, 170, 180, 190, 200, 255]).round().astype(np.uint8)     # as in 3.2: the finishing glow lifts middling golds towards green


class Hill(Painted):
    """Two surfaces over one map, one array each, seen by a turning camera.
    Camera: yaw (degrees), tip (degrees above the ground), size (screen units for one unit of the map), px, py (the point of the map in the middle), up (screen shift), tall (how much heights are stretched)
    day     light everywhere, 0 to 1        lamp, lx, ly   a lamp over the map        silver, gold   how visible the surfaces are        reach   how far the sheet has grown from the patch
    red     the space between the two       toold, tonew   the sheet after a hundred more votes      votes, votes2   0 to 1, how many are lit
    walk    how far the climber has got, 0 to 1 on self.path       man   the climber       torch      drop   the red line down to the real ground"""
    CAM = dict(yaw=0., tip=36., size=1.12, px=0., py=0., up=-.55, tall=.62)
    def __init__(self, extra=None, z=-5, **v):
        self.path, self.extra, self.more = PATH["judge"], extra, "votes_old"; super().__init__(Hill.paint, z=z, **(self.CAM | dict(day=1., lamp=0., lx=PATCH[0], ly=PATCH[1], silver=1., gold=0., reach=20., red=0., toold=0., tonew=0., votes=0., votes2=0., walk=0., man=0., torch=1., drop=0., trail=1.) | v))
    def sheet(self, v): return SURF["judge"] + (SURF["old"] - SURF["judge"]) * v["toold"] + (SURF["new"] - SURF["judge"]) * v["tonew"]
    def at(self, x, y, h, v=None):
        v = v or {k: t.get_value() for k, t in self.v.items()}; a, b = np.radians(v["yaw"]), np.radians(v["tip"]); dx, dy = x - v["px"], y - v["py"]; u, w = dx * np.cos(a) - dy * np.sin(a), dx * np.sin(a) + dy * np.cos(a); return A(v["size"] * u, v["size"] * (w * np.sin(b) + h * v["tall"] * np.cos(b)) + v["up"])
    def surface(self, z, v, color):
        """Columns of the screen, walking from the front to the back: which piece of ground is seen at each height. Returns colour, how much of it, and how far back."""
        W, H = self.W // 2, self.H // 2; px = H / 8; n = 300; a, b = np.radians(v["yaw"]), np.radians(v["tip"]); s = v["size"]; u = ((np.arange(W) + .5 - W / 2) / px / s).astype(np.float32)[None]; w = np.linspace(-8.2, 8.2, n, dtype=np.float32)[:, None]
        x = v["px"] + u * np.cos(a) + w * np.sin(a); y = v["py"] - u * np.sin(a) + w * np.cos(a); inside = (abs(x) < 6) & (abs(y) < 3.6); h = read(z, x, y).astype(np.float32); E = s * (w * np.sin(b) + h * v["tall"] * np.cos(b)) + v["up"]; E = np.where(inside, E, -99); top = np.maximum.accumulate(E, 0)
        row = np.clip(np.floor((top + 4) * px + .5).astype(np.int32), 0, H); cnt = np.bincount((row * W + np.arange(W, dtype=np.int32)[None]).ravel(), minlength=(H + 1) * W).reshape(H + 1, W); d = np.cumsum(cnt, 0)[:H]; back = np.where(inside.any(0), n - 1 - np.argmax(inside[::-1], 0), -1); front = np.where(inside.any(0), np.argmax(inside, 0), n)
        k = np.minimum(d, n - 1); cols = np.arange(W)[None]; seen = (d < n) & (k <= back[None]) & (k > front[None]); X, Y, Z = x[k, cols], y[k, cols], h[k, cols]
        e = .07; gx = (read(z, X + e, Y) - read(z, X - e, Y)) / (2 * e) * v["tall"]; gy = (read(z, X, Y + e) - read(z, X, Y - e)) / (2 * e) * v["tall"]; shade = np.clip((.80 - .62 * gx + .42 * gy) / np.sqrt(1 + gx * gx + gy * gy), .10, 1.25)
        step = .3; r = Z / step; wdt = np.maximum(abs(np.gradient(Z, axis=0)) + abs(np.gradient(Z, axis=1)), 1e-4); line = np.clip(1.25 - abs(r - np.round(r)) * step / wdt, 0, 1) * np.clip(step / wdt / 5 - .25, 0, 1)
        edge = np.clip((6 - abs(X)) / .55, 0, 1) * np.clip((3.6 - abs(Y)) / .55, 0, 1); return dict(edge=edge, X=X, Y=Y, Z=Z, k=np.where(seen, k, 9999), seen=seen, shade=shade, line=line)
    def paint(self, c, v):
        W, H = self.W // 2, self.H // 2; out = np.zeros((H, W, 3), np.float32); al = np.zeros((H, W, 1), np.float32); G = self.sheet(v); lamp = lambda q: np.exp(-(((q["X"] - v["lx"]) / 1.75) ** 2 + ((q["Y"] - v["ly"]) / 1.5) ** 2) ** 1.6) * v["lamp"]
        jobs = [TEAM.submit(self.surface, SURF["true"], v, 0) if v["silver"] > .01 else None, TEAM.submit(self.surface, G, v, 1) if v["gold"] > .01 else None]; S, J = (j.result() if j else None for j in jobs)
        if S:
            light = np.clip(.035 + .97 * v["day"] + .95 * lamp(S), 0, 1.08)[..., None]; hi = np.clip((S["Z"] + 1.7) / 4., 0, 1)[..., None]; col = (rgb("#4C566B") * (1 - hi) + rgb("#E9EDF6") * hi) * S["shade"][..., None]; col = col + (1 - col) * S["line"][..., None] * .30
            if v["red"] > .01: gap = np.clip((read(G, S["X"], S["Y"]) - S["Z"] - .45) / 2.2, 0, 1)[..., None] * v["red"]; col = col * (1 - .85 * gap) + rgb(WRONG) * (.45 + .5 * S["shade"][..., None]) * .85 * gap
            m = (S["seen"] * S["edge"])[..., None] * v["silver"]; out = (col * light + rgb(BG) * np.clip(1 - light, 0, 1)) * m; al = m * 1.
        if J:
            far = np.hypot((J["X"] - PATCH[0]), (J["Y"] - PATCH[1]) * 1.15); grown = np.clip((v["reach"] - far) / .35, 0, 1); rim = np.exp(-((v["reach"] - far - .1) / .13) ** 2) * (v["reach"] < 11); hi = np.clip((J["Z"] + 1.) / 3.6, 0, 1)[..., None]; col = (rgb("#B27A1E") * (1 - hi) + rgb("#FFDC78") * hi) * (.45 + .60 * J["shade"][..., None]); col = col + (1 - col) * J["line"][..., None] * .45
            light = np.clip(.74 + .26 * v["day"] + .5 * lamp(J), 0, 1.1)[..., None]; front = (J["k"] <= (S["k"] + 3 if S else 9999)); a = J["seen"] * J["edge"] * grown * v["gold"] * np.where(front, 1., .12) * (.66 + .28 * J["line"]) * (1 - .30 * v["red"]) + rim * J["seen"] * J["edge"] * .6 * v["gold"]; a = np.clip(a, 0, 1)[..., None]
            out = out * (1 - a) + np.clip(col * light + rim[..., None] * .4, 0, 1) * a; al = al * (1 - a) + a
        bgr = np.zeros((H, W, 4), np.uint8); bgr[..., :3] = np.clip(out[::-1, :, ::-1] * 255, 0, 255); bgr[..., 3] = np.clip(al[::-1, :, 0] * 255, 0, 255); bgr = np.ascontiguousarray(bgr); im = cairo.ImageSurface.create_for_data(bgr, cairo.FORMAT_ARGB32, W, H)
        c.save(); c.translate(-W / (H / 8) / 2, 4); c.scale(8 / H, -8 / H); c.set_source_surface(im, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.paint(); c.restore()
        if v["lamp"] > .02:
            p = self.at(v["lx"], v["ly"], float(read(SURF["true"], v["lx"], v["ly"])), v); q = p + A(0, 3.0 * v["size"]); g = cairo.LinearGradient(0, q[1], 0, p[1]); g.add_color_stop_rgba(0, 1, .95, .78, .26 * v["lamp"]); g.add_color_stop_rgba(1, 1, .95, .78, .03 * v["lamp"]); w = 1.5 * v["size"]
            c.move_to(q[0] - .16, q[1]); c.line_to(q[0] + .16, q[1]); c.line_to(p[0] + w, p[1]); c.line_to(p[0] - w, p[1]); c.close_path(); c.set_source(g); c.fill(); stroke(c, [(q[0], q[1] + .1), (q[0], 5)], .04, SOFT, .7 * v["lamp"]); shape(c, [(q[0] - .34, q[1] - .04), (q[0] + .34, q[1] - .04), (q[0] + .13, q[1] + .30), (q[0] - .13, q[1] + .30)], "#B9C0D0", v["lamp"]); glow(c, q[0], q[1] - .05, .7, "#FFF1C2", .9 * v["lamp"]); disc(c, q[0], q[1] - .04, .12, "#FFFBEA", v["lamp"])
        def dots(P, f, col):
            n = f * len(P)
            for i, pair in enumerate(P):
                e = float(np.clip(n - i, 0, 1))
                if e < .01: continue
                q = [self.at(*p, float(read(SURF["true"], *p)) + .10, v) for p in pair]; stroke(c, q, .018, col, .16 * e); [disc(c, r[0], r[1] + 1.4 * (1 - e) ** 2, .062, col, .95 * e) for r in q]
        dots(VOTES["votes"][::3], v["votes"], INK); dots(VOTES[self.more][::3], v["votes2"], "#FFF1C2")
        if v["man"] > .01:
            P = self.path; i = v["walk"] * (len(P) - 1); n = int(i); q = P[min(n, len(P) - 1)] + (P[min(n + 1, len(P) - 1)] - P[n]) * (i - n); ht = lambda p: float(read(G, *p)); pts = [self.at(*p, ht(p) + .03, v) for p in [*P[:n + 1:5], q]]
            if len(pts) > 1 and v["trail"] > .01: stroke(c, pts, .17, BG, .45 * v["trail"]); stroke(c, pts, .085, "#FFFFFF", .95 * v["trail"])
            f = self.at(*q, ht(q), v); r = self.at(*q, float(read(SURF["true"], *q)), v)
            if v["drop"] > .01: e = r + (f - r) * (1 - v["drop"]); stroke(c, [f, e], .16, WRONG, .35); stroke(c, [f, e], .07, WRONG, 1); disc(c, r[0], r[1], .13, WRONG, sm(.8, 1, v["drop"]))
            k = v["man"]; s = .98; bob = .05 * abs(np.sin(7 * self.time)) * (0 < v["walk"] < 1); x, y = f[0], f[1] + bob; glow(c, x, y + .55 * s, 1.5 * s, "#FFF3CF", .55 * v["torch"] * k); a = 7 * self.time * (0 < v["walk"] < 1)
            for g in (0, np.pi): stroke(c, [(x, y + .42 * s), (x + .16 * s * np.sin(a + g) + (.07 if g else -.07) * s, y)], .13 * s, "#0E1017", k)
            [(stroke(c, [(x, y + .42 * s), (x, y + .80 * s)], w * s, col, k), disc(c, x, y + 1.04 * s, r_ * s, col, k)) for w, r_, col in ((.36, .225, "#0E1017"), (.26, .175, "#F5F5F5"))]
            for g in (0, np.pi): stroke(c, [(x, y + .42 * s), (x + .16 * s * np.sin(a + g) + (.07 if g else -.07) * s, y + .02)], .075 * s, INK, k)
            glow(c, x + .13 * s, y + 1.10 * s, .5 * s, "#FFF3CF", v["torch"] * k); disc(c, x + .13 * s, y + 1.10 * s, .07 * s, "#FFFFFF", k)
        if self.extra: self.extra(self, c, v)


# ---------------------------------------------------------------- the two lines
GAO = json.loads((DATA / "gao_figure_1b.json").read_text()); LINES = {k: PchipInterpolator(np.sqrt(np.array(p)[:, 0]), np.array(p)[:, 1]) for k, p in GAO.items() if k != "source"}; ENDS = {k: float(np.sqrt(p[-1][0])) for k, p in GAO.items() if k != "source"}; PEAKS = {"3M": (17, .58), "85M": (37, .83), "3B": (84, 1.09)}


class Frame:
    """Where a chart sits on the screen. Values above 1.5 aren't in the paper's figure."""
    def __init__(self, x0=-5.2, y0=-2.75, w=11.2, h=5.9, top=1.5): self.x0, self.y0, self.w, self.h, self.top = x0, y0, w, h, top
    def xy(self, d, y): return V2(self.x0 + self.w * d / 10, self.y0 + self.h * y / self.top)
def curve(F, key, u, n=120):
    e = ENDS[key]; d = np.linspace(0, e, n); d = d[d <= u * 10 + 1e-9]; d = np.r_[d, min(e, u * 10)] if u * 10 < e else np.linspace(0, e, n); return np.array([F.xy(q, float(LINES[key](q))) for q in d])
def axes(c, F, a=1.):
    if a < .01: return
    for y in (.5, 1., 1.5): stroke(c, [F.xy(0, y), F.xy(10, y)], .02, EDGE, .35 * a)
    arrow(c, F.xy(0, 0), F.xy(10, 0) + V2(.45, 0), .055, SOFT, a, .26); stroke(c, [F.xy(0, 0), F.xy(0, F.top) + V2(0, .12)], .055, SOFT, a)
def two(c, F, key, ug, uw, a=1., red=0., t=0., w=.11, ball=True):
    """The judge's line, dashed and pale gold, up to ug; the true one, white, up to uw."""
    G, W_ = curve(F, key + " judge", ug), curve(F, key + " true", uw)
    if red > .01 and len(W_) > 2:
        xs = np.linspace(F.x0, W_[-1][0], 90); g = curve(F, key + " judge", 1.); hi = np.minimum(np.interp(xs, g[:, 0], g[:, 1], right=F.y0 + F.h), F.y0 + F.h); lo = np.interp(xs, W_[:, 0], W_[:, 1]); c.move_to(xs[0], lo[0]); [c.line_to(*p) for p in zip(xs[1:], lo[1:])]; [c.line_to(*p) for p in zip(xs[::-1], hi[::-1])]; c.close_path(); ink(c, WRONG, .24 * red * a); c.fill()
    if ug > .004: stroke(c, G, w * 2.6, GOLD, .14 * a); dashed(c, G, w, GOLD, a, (.30, .20)); ball and glow(c, *G[-1], .5, GOLD, .7 * a)
    if uw > .004: stroke(c, W_, w * 2.6, INK, .14 * a); stroke(c, W_, w * 1.1, INK, a); ball and (glow(c, *W_[-1], .5, INK, .8 * a), disc(c, *W_[-1], .13, INK, a))
