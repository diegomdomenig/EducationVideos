"""Pieces shared by the scenes of 12.2, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    outdoors   the mountain morning: ridge, meadow, post office, wire, the model's hut
    office     the post office from inside: slot, drawer, key, sack, window
    Key        the telegraph key from near by, where the ink runs off
    Rows       four strips of paper: a folded telegraph tape, or four letters at the counter
    boxes      the wall of little brass doors
Three inks say who wrote something: green is you, plum is the post, brown is the house rules. No blue: the river isn't in this film.
Everything here is our drawing. The hand is 9.1's, unchanged.
"""
import json, math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
from hand import hand
GREEN, PLUM, BROWN, BLACK, PAPER = "#1F7445", "#84286A", "#80491C", "#1E1B1A", "#F0E4C8"
C |= {k: rgb(v) for k, v in dict(green=GREEN, plum=PLUM, brown=BROWN, black=BLACK, paper=PAPER, shade="#D3C3A0", sky0="#F6DDB4", sky1="#C3C9AE", snow="#F3EDE0", rock="#A69A8A", rock2="#857B6E", mead="#93B06A", mead2="#6E9152", mead3="#53743F", pine="#3F5C41", wall="#A9BF9C", wall2="#8AA57F", wall3="#6C8763",
    brass="#D9A548", brass2="#8D6427", brass3="#F6D58A", count="#8C5D3A", count2="#A87449", count3="#5F3D26", wood="#6B4930", wood2="#4A3222", glow="#FFDD96", roof="#A5523A", sack="#C9AC78", sack2="#9A7F50", cloth="#5E9A6C", skin="#E8B98C", stone="#C9BFAE").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1))


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        """The old words leave, then one picture turns into the next, then the new words come."""
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); old = [m for m in self.mobjects if m not in keep and m not in ins]; a, b = [m for m in old if not isinstance(m, Canvas)], [m for m in old if isinstance(m, Canvas)]; new, said = [m for m in ins if isinstance(m, Canvas)], [m for m in ins if not isinstance(m, Canvas)]; [m.clear_updaters() for m in a]
        if a: self.play(*[FadeOut(m) for m in a], run_time=.3 * t)
        if new or b: self.play(*([m.come(t) for m in new] or [m.gone(t) for m in b]), run_time=.45 * t)
        self.remove(*old)
        if said: self.play(*[FadeIn(m) for m in said], run_time=.3 * t)
    def drop(self, *ms, t=.25): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)


# ------------------------------------------------------------------ words
def foot(s, x, right):
    q = words(s, 26, "#F3EBDA").move_to([x, -3.56, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .30, height=.50, corner_radius=.08, stroke_width=0, fill_color="#17130F", fill_opacity=.80).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.55, True)
def tag(s="illustration"): return foot(s, -6.55, False)
def ink(s, x, y, size, color=BLACK, weight="BOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def block(rows, x, y, size, gap, color=BLACK, weight="BOLD"): return typed(rows, x, y, size, gap, color, weight).set_z_index(7)


def note(rows, x, y, size=36, gap=.62, color=BLACK, paper="#F6ECD4", edge="#8D6427"):
    """Printed words on a slip of paper, centred."""
    rows = [rows] if isinstance(rows, str) else rows; g = VGroup(*[label(s, x, y + ((len(rows) - 1) / 2 - k) * gap - size * .0048, size, color, "BOLD") for k, s in enumerate(rows)]); W = g.width + .6; H = (len(rows) - 1) * gap + size * .0125 + .30
    return VGroup(RoundedRectangle(width=W + .06, height=H + .06, corner_radius=.08, stroke_width=0, fill_color="#000000", fill_opacity=.30).move_to([x + .06, y - .07, 0]), RoundedRectangle(width=W, height=H, corner_radius=.08, stroke_color=edge, stroke_width=2.5, fill_color=paper, fill_opacity=1).move_to([x, y, 0]), g).set_z_index(8)


def ride(m, f):
    """Words that belong to something painted. f() gives x, y, size, how solid, and the width share (for turning paper)."""
    base = m.copy(); base.clear_updaters(); base.move_to(ORIGIN); [setattr(q, "may_overlap", True) for q in [m, *m.submobjects]]; z = m.z_index; ops = [p.get_fill_opacity() for p in base.family_members_with_points()]
    def go(q):
        x, y, s, a, w = (tuple(f()) + (1., 1., 1.))[:5]; n = base.copy(); n.scale(max(s, .01)); n.stretch(max(w, .01), 0); n.move_to([x, y, 0]); [p.set_fill(opacity=o * float(np.clip(a, 0, 1)), family=False) for p, o in zip(n.family_members_with_points(), ops)]; q.become(n); q.set_z_index(z)
    go(m); m.add_updater(go); return m




# ------------------------------------------------------------------ the pen seen through a camera
class Eye:
    """A pen whose picture is shifted and enlarged: (cx, cy) lands on (ox, oy), z times as large."""
    def __init__(self, g, cx=0., cy=0., z=1., ox=0., oy=0.): self.g, self.cx, self.cy, self.z, self.ox, self.oy = g, cx, cy, z, ox, oy
    def P(self, pts): return [((x - self.cx) * self.z + self.ox, (y - self.cy) * self.z + self.oy) for x, y in pts]
    def poly(self, pts, col, a=1., lamp=0., close=True): self.g.poly(self.P(pts), col, a, lamp, close)
    def line(self, pts, col, w=.03, a=1., lamp=0., close=False, dash=None): self.g.line(self.P(pts), col, w * self.z, a, lamp, close, [d * self.z for d in dash] if dash else None)
    def rect(self, x0, y0, x1, y1, col, a=1., lamp=0., r=.06, edge=None, w=.02, ea=1.): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.rect(X0, Y0, X1, Y1, col, a, lamp, r * self.z, edge, w * self.z, ea)
    def disc(self, x, y, r, col, a=1., lamp=0., ring=0.): (X, Y), = self.P([(x, y)]); self.g.disc(X, Y, r * self.z, col, a, lamp, ring * self.z)
    def shade(self, pts, x0, y0, x1, y1, col, a0, a1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.shade(self.P(pts), X0, Y0, X1, Y1, col, a0, a1)
    def clip(self, x0, y0, x1, y1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); return self.g.clip(X0, Y0, X1, Y1)
    def hand(self, x, y, base, pose="rest", a=1., k=1.25, palm=0., flip=False): (X, Y), B = self.P([(x, y), base]); self.g.hand(X, Y, B, pose, a, k * self.z, palm, flip)


class _Clip:
    def __init__(self, g, *b): self.g, self.b = g, b
    def __enter__(self):
        x0, y0, x1, y1 = self.b; g = self.g
        for c in (g.c, g.l): c.save(); c.new_path(); c.rectangle(g.X(x0), g.Y(y1), g.X(x1) - g.X(x0), g.Y(y0) - g.Y(y1)); c.clip()
    def __exit__(self, *_): [c.restore() for c in (self.g.c, self.g.l)]
Pen.clip = lambda self, *b: _Clip(self, *b)


def _hand(self, x, y, base, pose="rest", a=1., k=1.25, palm=0., flip=False):
    if a < .01: return
    c = self.c; c.save(); c.translate(self.w / 2, self.h / 2); c.scale(self.s, -self.s); hand(c, self.s, (x, y), base, pose, a, k, palm=palm, flip=flip); c.restore()
Pen.hand = _hand


def fade(g, x0, y0, x1, y1, col, a0, a1): g.shade([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], x0, y0, x0, y1, col, a0, a1)
def turnd(pts, x, y, th): c, s = math.cos(th), math.sin(th); return [(x + a * c - b * s, y + a * s + b * c) for a, b in pts]
def box4(w, h): return [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]


# ------------------------------------------------------------------ small things
def page(g, x, y, w, h, th=0., a=1., edge=None, lit=1., sx=1.):
    """A sheet of paper with a shadow, and an edge in the colour of its ink."""
    if a <= .01: return
    g.poly(turnd(box4(w * sx, h), x + .10, y - .12, th), C["black"], .30 * a); g.poly(turnd(box4(w * sx, h), x, y, th), C["paper"] * (.72 + .28 * lit), a, .06 * lit)
    if edge is not None: p = turnd(box4(w * sx - .12 * sx, h - .12), x, y, th); g.line(p, edge, .055, .85 * a, 0, True)


def envelope(g, x, y, w, th=0., a=1., col=None, lamp=.05):
    if a <= .01: return
    h = w * .64; g.poly(turnd(box4(w, h), x + .05 * w, y - .06 * w, th), C["black"], .25 * a); g.poly(turnd(box4(w, h), x, y, th), C["paper"], a, lamp); q = turnd([(-w / 2, h / 2), (0, -.02 * w), (w / 2, h / 2)], x, y, th); g.poly(q, C["shade"], a); g.line(q, C["brass2"], .02 * w ** .5, .8 * a)
    g.disc(*turnd([(0, 0)], x, y, th)[0], .085 * w, C["plum"] if col is None else col, a)


def ribbon(g, pts, col, w=.2, a=1.):
    """A band of cloth along a line, darker where it turns."""
    p = np.array(pts, float)
    if a <= .01 or len(p) < 2: return
    d = np.gradient(p, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1) / (np.hypot(*d.T)[:, None] + 1e-6); g.poly([*map(tuple, p + n * w / 2), *map(tuple, (p - n * w / 2)[::-1])], col, a, .10); g.line([tuple(q) for q in p + n * w * .22], np.minimum(col * 1.7 + .08, 1), w * .16, .55 * a)


def bow(g, x, y, s, col, a=1., t=0.):
    for k in (-1, 1): g.poly([(x, y), (x + k * .55 * s, y + .34 * s), (x + k * .62 * s, y - .16 * s)], col, a, .1); b = .05 * math.sin(t * 2 + k); g.poly([(x - .04 * s, y), (x + k * .20 * s, y - .75 * s + b), (x + k * .44 * s, y - .68 * s + b), (x + .08 * k * s, y)], col * .82, a)
    g.disc(x, y, .14 * s, np.minimum(col * 1.5, 1), a)


def puddle(g, x, y, r, col, t, seed=0, a=1.):
    if r <= .02 or a <= .01: return
    q = np.linspace(0, 2 * np.pi, 44); w = 1 + .10 * np.sin(3 * q + seed) + .06 * np.sin(5 * q + 2 * seed + t * .5); X, Y = x + r * w * np.cos(q), y + .27 * r * w * np.sin(q); g.poly(list(zip(X, Y - .04)), C["black"], .25 * a); g.poly(list(zip(X, Y)), col, .94 * a, .18); m = slice(6, 17); g.line(list(zip(x + (X[m] - x) * .78, y + (Y[m] - y) * .70)), np.minimum(col * 1.6 + .25, 1), .045, .8 * a, .2)


def person(g, x, y, s=1., cloth="cloth", t=0., arm=None, a=1., look=0., arm2=None, hair="wood"):
    """Someone from the waist up, y is the table's edge. arm: where the right hand is. Adapted from 11.5."""
    c = C[cloth]; b = .03 * math.sin(t * 1.7 + x); sk = C["skin"]; y0 = y + b
    g.poly([(x - .82 * s, y), (x - .74 * s, y0 + .95 * s), (x - .40 * s, y0 + 1.28 * s), (x + .40 * s, y0 + 1.28 * s), (x + .74 * s, y0 + .95 * s), (x + .82 * s, y)], c, a, .05); g.rect(x - .15 * s, y0 + 1.15 * s, x + .15 * s, y0 + 1.5 * s, sk * .85, a, 0, .05 * s)
    g.disc(x, y0 + 1.88 * s, .47 * s, sk, a, .06); g.poly([(x + .50 * s * math.cos(q), y0 + 1.95 * s + .50 * s * math.sin(q)) for q in np.linspace(.15, math.pi - .15, 18)], C[hair], a)
    for e in (-.15, .15): g.disc(x + (e + .10 * look) * s, y0 + 1.82 * s, .045 * s * (1 if (t + x) % 4.1 > .12 else .3), C["black"], a)
    for k in (arm, arm2):
        if k: sx = x + (.62 if k[0] > x else -.62) * s; mx, my = (sx + k[0]) / 2, min(y0 + .95 * s, k[1]) - .22 * s; g.line([(sx, y0 + .92 * s), (mx, my), k], c * 1.12, .25 * s, a); g.disc(*k, .15 * s, sk, a)


# ------------------------------------------------------------------ the mountain morning
_r = np.random.default_rng(12); RIDGE = [(x, y) for x, y in ((-7.4, 1.2), (-6.2, 2.1), (-5.3, 1.7), (-4.1, 2.9), (-3.3, 2.2), (-2.5, 2.6), (-1.2, 1.6), (0., 2.3), (1.0, 3.1), (1.9, 2.5), (2.9, 3.35), (4.0, 2.4), (5.0, 2.8), (6.2, 1.9), (7.4, 2.4))]
PINES = [(-6.6, -.9, .8), (-6.0, -1.1, 1.), (-2.6, -.55, .7), (-2.1, -.7, .9), (4.9, .1, .8), (5.5, -.05, 1.05), (6.2, -.2, .85), (6.7, -.4, 1.1), (.4, -.25, .55)]
HOME, HUT = (-4.3, -2.1), (2.75, .55)


def hut(g, x, y, s, t, on=1., a=1., col="wood"):
    """The model's hut: planks, a snowy roof, one lit window."""
    g.rect(x - .75 * s, y, x + .75 * s, y + .95 * s, C[col], a, 0, .02); [g.line([(x - .75 * s, y + q * s), (x + .75 * s, y + q * s)], C["wood2"], .025 * s, .7 * a) for q in (.24, .48, .72)]
    g.rect(x + .34 * s, y + 1.1 * s, x + .54 * s, y + 1.75 * s, C["rock2"], a, 0, .02); g.poly([(x - 1.0 * s, y + .88 * s), (x, y + 1.62 * s), (x + 1.0 * s, y + .88 * s)], C["wood2"], a); g.poly([(x - 1.0 * s, y + .94 * s), (x, y + 1.72 * s), (x + 1.0 * s, y + .94 * s), (x + .82 * s, y + .94 * s), (x, y + 1.52 * s), (x - .82 * s, y + .94 * s)], C["snow"], a)
    for k in range(4): u = (t * .22 + k / 4) % 1; g.disc(x + (.44 + .25 * u + .08 * math.sin(t + k * 2)) * s, y + (1.8 + 1.1 * u) * s, (.09 + .13 * u) * s, C["snow"], .55 * (1 - u) * a)
    g.rect(x - .30 * s, y + .26 * s, x + .30 * s, y + .72 * s, mixc(C["wood2"], C["glow"], on), a, 1.0 * on, .03 * s, C["snow"], .05 * s, a); g.line([(x, y + .26 * s), (x, y + .72 * s)], C["snow"], .035 * s, a)


def house(g, x, y, s, a=1.):
    """The post office from outside."""
    g.rect(x - 1.2 * s, y, x + 1.2 * s, y + 1.15 * s, C["wall"], a, 0, .02); g.poly([(x - 1.45 * s, y + 1.1 * s), (x - .95 * s, y + 1.85 * s), (x + .95 * s, y + 1.85 * s), (x + 1.45 * s, y + 1.1 * s)], C["roof"], a); g.rect(x - .28 * s, y, x + .28 * s, y + .78 * s, C["count3"], a, 0, .03)
    for q in (-.78, .78): g.rect(x + (q - .24) * s, y + .38 * s, x + (q + .24) * s, y + .82 * s, C["glow"], a, .4, .02, C["snow"], .05 * s, a)
    envelope(g, x, y + 1.44 * s, .55 * s, 0, a)


def sag(p, q, n=16, d=.25): u = np.linspace(0, 1, n); return [(p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k - d * 4 * k * (1 - k)) for k in u]
POLES = [(-2.6, -2.0, 1.5), (-.6, -1.2, 1.25), (1.1, -.35, 1.05)]
def wirepath(up=0.): p = [(HOME[0] + .9, HOME[1] + 1.35 + up)] + [(x, y + h + up) for x, y, h in POLES] + [(HUT[0] - .75, HUT[1] + .8 + up * .6)]; return [z for a, b in zip(p, p[1:]) for z in sag(a, b, 12, .16)]


def pulses(g, path, t, col, n=5, speed=.16, a=1., r=.06):
    L = np.array(path); s = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]
    for k in range(n): u = ((t * speed + k / n) % 1) * s[-1]; g.disc(np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1]), r, col, a, .9)


def outdoors(g, t, wire=1., wire2=0., hut2=0., on=1., home=1., flow=1., land=1.):
    g.rect(-7.3, -4.2, 7.3, 4.2, C["sky1"], 1, 0, 0); fade(g, -7.3, 1.0, 7.3, 4.2, C["sky0"], 1, 0); g.disc(-4.9, 2.9, .62, C["glow"], .95, 1.); [g.disc(-4.9, 2.9, .62 + .45 * k, C["glow"], .10) for k in (1, 2, 3)]
    for k, (x, y, s) in enumerate(((-1.5, 3.35, 1.), (4.9, 3.5, 1.2), (.9, 3.7, .7))): x = (x + t * .05 + 8) % 16 - 8; [g.disc(x + q * s, y + d * s, r * s, C["snow"], .8) for q, d, r in ((-.5, 0, .22), (-.15, .10, .30), (.25, .05, .26), (.6, -.02, .18))]
    g.poly(RIDGE + [(7.4, -2), (-7.4, -2)], C["snow"], 1)
    for (x0, y0), (x1, y1), (x2, y2) in zip(RIDGE, RIDGE[1:], RIDGE[2:]):
        if y1 > y0 and y1 > y2: g.poly([(x1, y1), (x2, y2), (x2 - .1, y2 - 1.2), (x1 + .15, y1 - 1.0), (x1 + .28, y1 - .55)], C["stone"], .9)
    g.poly([(-7.4, .7), (-5.5, 1.1), (-3.5, .55), (-1., .95), (1.2, .75), (3.0, 1.0), (5.2, .8), (7.4, 1.2), (7.4, -3), (-7.4, -3)], C["rock"], 1); g.poly([(-7.4, -.2), (-4.5, .1), (-1.5, -.2), (1.2, .25), (2.8, .62), (4.6, .45), (7.4, .1), (7.4, -4.2), (-7.4, -4.2)], C["mead2"], 1)
    g.poly([(-7.4, -1.2), (-4, -1.0), (-1, -1.45), (2.5, -.9), (5, -1.1), (7.4, -1.6), (7.4, -4.2), (-7.4, -4.2)], C["mead"], 1); fade(g, -7.4, -4.2, 7.4, -1.6, C["mead3"], .75, 0)
    for x, y, s in PINES: w = .03 * math.sin(t * 1.1 + x); [g.poly([(x - (.36 - .08 * q) * s, y + .42 * q * s), (x + w, y + (.62 + .42 * q) * s), (x + (.36 - .08 * q) * s, y + .42 * q * s)], C["pine"] * (1 + .12 * q), 1) for q in range(3)]
    r = np.random.default_rng(3)
    for k in range(70): x, y = r.uniform(-7, 7), r.uniform(-3.9, -1.7); g.disc(x + .03 * math.sin(t * 1.5 + k), y, .035, C["snow"] if k % 3 else C["glow"], .8)
    if home: house(g, *HOME, 1.05)
    if wire > 0:
        for x, y, h in POLES: g.line([(x, y), (x, y + h + .1)], C["wood2"], .075); g.line([(x - .22, y + h), (x + .22, y + h)], C["wood2"], .06)
        g.line(wirepath(), C["black"], .035, wire)
        if flow: pulses(g, wirepath(), t, C["snow"], a=wire)
    if wire2 > .01: p = wirepath(-.30); p = p[:max(2, int(len(p) * min(1, wire2)))]; g.line(p, C["plum"], .07); wire2 >= 1 and pulses(g, p, t + .4, C["plum"] * 1.3)
    hut(g, *HUT, 1.25, t, on)
    if hut2 > .01: hut(g, 5.6, -.55, 1.25 * (.6 + .4 * hut2), t, 1, hut2, "count")


class Ridge(Canvas):
    base = dict(cx=0., cy=0., z=1., wire2=0., hut2=0., on=1., slips=0., sheet=0.)
    def cam(self, cx, cy, z): return [self.to("cx", cx), self.to("cy", cy), self.to("z", z)]
    def at(self, x, y): return (x - self["cx"]) * self["z"], (y - self["cy"]) * self["z"]
    def draw(self, g, v, t): outdoors(Eye(g, v["cx"], v["cy"], v["z"]), t, 1., v["wire2"], v["hut2"], v["on"])


# ------------------------------------------------------------------ the post office from inside
SLOT, DRAWER, SACK, CRACK = (-5.85, .75), (-.65, -2.85), (5.35, .75), (3.62, .3); WIN = (-2.75, .05, 2.75, 3.45)
OFFICE = dict(cx=0., cy=0., z=1., drop=0., drawer=0., slot=0., sack=0., hook=1., lock=0., nail=0., crack=0., board=0., seep=0., dim=0., hx=9., hy=-5., pose=0., ha=0., hold=0., yours=0., post=0., rib=0., on=1.)


def spot(g, x, y, r, a):
    for k in range(5): g.disc(x, y, r * (1 - .15 * k), C["glow"], .10 * a, .25)


def sackp(g, x, y, s, t, a=1., full=1.):
    """The sack for the outgoing post. (x, y) is its middle."""
    w = .05 * math.sin(t * 1.2); g.poly([(x - .75 * s, y + 1.05 * s), (x - 1.05 * s + w, y - .5 * s), (x - .85 * s + w, y - 1.45 * s), (x, y - 1.62 * s), (x + .85 * s + w, y - 1.45 * s), (x + 1.05 * s + w, y - .5 * s), (x + .75 * s, y + 1.05 * s)], C["sack"], a, .04)
    [g.line([(x + q * s, y + .95 * s), (x + q * 1.3 * s + w, y - 1.35 * s)], C["sack2"], .035 * s, .6 * a) for q in (-.45, 0, .45)]; q = np.linspace(0, 2 * np.pi, 30); g.poly([(x + .78 * s * math.cos(k), y + 1.05 * s + .22 * s * math.sin(k)) for k in q], C["count3"], a)
    if full: envelope(g, x - .25 * s, y + 1.2 * s, .6 * s, .4, a, C["green"]); envelope(g, x + .3 * s, y + 1.18 * s, .6 * s, -.3, a, C["green"])
    g.line([(x + .78 * s * math.cos(k), y + 1.05 * s + .22 * s * math.sin(k)) for k in np.linspace(math.pi, 2 * math.pi, 20)], C["sack2"], .12 * s, a); g.rect(x - .42 * s, y - .75 * s, x + .42 * s, y - .15 * s, C["paper"], .9 * a, 0, .04); envelope(g, x, y - .45 * s, .5 * s, 0, a, C["green"])


def office(g, v, t):
    v = OFFICE | v; g.rect(-7.6, -1.3, 7.6, 4.4, C["wall"], 1, 0, 0); fade(g, -7.6, -1.3, 7.6, 1.2, C["wall3"], .55, 0); [g.line([(x, -1.3), (x, 4.4)], C["wall2"], .05) for x in np.arange(-7.2, 7.6, .8)]; g.rect(-7.6, 3.78, 7.6, 4.4, C["wall3"], 1, 0, 0)
    # window
    x0, y0, x1, y1 = WIN
    with g.clip(x0, y0, x1, y1): outdoors(Eye(g, .75, .55, .5, (x0 + x1) / 2, (y0 + y1) / 2 - .1), t, on=v["on"])
    for w, c in ((.30, "wood"), (.20, "snow")): g.rect(x0, y0, x1, y1, C["snow"], 0, 0, .05, C[c], w)
    g.line([(0, y0), (0, y1)], C["snow"], .10); g.rect(x0 - .3, y0 - .24, x1 + .3, y0 - .06, C["snow"], 1, 0, .03)
    # sunlight from the window
    g.shade([(x0, y0), (x1, y0), (x1 + 2.2, -4.2), (x0 + .5, -4.2)], 0, .1, 0, -4.2, C["glow"], .30, .05)
    # front door with the slot
    g.rect(-7.3, -1.3, -4.75, 3.35, C["wood2"], 1, 0, .05); g.rect(-7.15, -1.3, -4.92, 3.2, C["roof"], 1, 0, .04); [g.rect(-6.8, a, -5.0, b, C["roof"] * .82, 1, 0, .04) for a, b in ((1.4, 2.95), (-1.05, .15))]
    spot(g, *SLOT, 1.5, v["slot"]); sx, sy = SLOT; g.rect(sx - .85, sy - .27, sx + .85, sy + .27, C["brass"], 1, .1 + .4 * v["slot"], .06, C["brass2"], .04); g.rect(sx - .62, sy - .09, sx + .62, sy + .09, C["black"], 1, 0, .03)
    # little boxes on the wall
    for i in range(2):
        for j in range(4): bx, by = -4.35 + .62 * i, 2.55 - .72 * j; g.rect(bx, by, bx + .54, by + .62, C["brass"], 1, .04, .04, C["brass2"], .035); g.disc(bx + .27, by + .24, .05, C["brass2"])
    # back door, hook and sack
    g.rect(6.72, -1.3, 7.6, 3.35, C["wood"], 1, 0, .03); spot(g, *SACK, 2.1, v["sack"]); g.rect(4.95, 2.72, 5.75, 2.98, C["wood"], 1, 0, .05); g.line([(5.35, 2.8), (5.35, 2.5), (5.48, 2.38), (5.60, 2.50)], C["brass"], .09, 1, .1)
    h = v["hook"]
    if h > .01: x, y = SACK[0] + 3.6 * (1 - h), SACK[1] - .15 - 1.2 * (1 - h); g.line([(x - .7, y + 1.0), (x, y + 1.75), (x + .7, y + 1.0)], C["sack2"], .06); sackp(g, x, y, 1., t)
    # a way out that nobody has seen
    cx, cy = CRACK
    if v["crack"] > .01: a = v["crack"] * (1 - .92 * v["board"]) * (.88 + .12 * math.sin(t * 4)); g.poly([(cx - .10, -1.25), (cx + .06, -1.25), (cx + .15, .3), (cx + .04, 1.9), (cx - .06, 1.9), (cx - .02, .3)], C["glow"], a, 1.8); g.shade([(cx, -1.2), (cx, 1.8), (cx - 2.5, -1.2), (cx - 1.4, -1.6)], cx, 0, cx - 2.2, -1., C["glow"], .5 * a, 0)
    for k in range(6):
        u = v["seep"] * 2 - .2 * k
        if 0 < u < 1: envelope(g, -.6 + (cx + .6) * u, -2.5 + 2.9 * math.sin(u * math.pi / 2), .85 * (1 - .75 * u ** 3), .4 * math.sin(t * 3 + k), min(1, u * 6), C["green"], .2)
    for k in range(4):
        f = sm(k * .2, k * .2 + .4, v["board"])
        if f > .01: th = (-.10, .07, -.05, .09)[k]; g.poly(turnd(box4(1.15 * f, .38), cx, 1.6 - .75 * k, th), C["count2"], 1); [g.disc(cx + q, 1.6 - .75 * k + q * th, .045, C["brass3"], f) for q in (-.42, .42)]
    # counter
    g.rect(-7.6, -4.4, 7.6, -1.7, C["count"], 1, 0, 0); [g.line([(x, -4.4), (x, -1.75)], C["count3"], .035, .6) for x in np.arange(-6.9, 7.6, 1.7)]; g.poly([(-7.6, -1.75), (7.6, -1.75), (7.6, -1.22), (-7.6, -1.22)], C["count2"], 1, .04); g.line([(-7.6, -1.75), (7.6, -1.75)], C["count3"], .07); g.shade([(-1.6, -1.75), (4.2, -1.75), (3.4, -1.22), (-1.9, -1.22)], 0, -1.2, 0, -1.8, C["glow"], .5, .2)
    # drawer with your letters
    dx, dy = DRAWER; o = v["drawer"]; spot(g, dx, dy, 2.2, .7 * v["slot"] * 0 + o * .7)
    if o > .01:
        g.rect(dx - 1.95, dy - .1, dx + 1.95, dy + .62, C["wood2"], 1, 0, .04)
        for k in range(10): envelope(g, dx - 1.55 + .345 * k, dy + .10 + .42 * o + .03 * math.sin(t * 1.3 + k), .72, .12 * math.sin(k * 2.1), 1 if k >= v["hold"] * 10 else 0., C["green"])
    y = dy - .42 * o; g.rect(dx - 2.05, y - .55, dx + 2.05, y + .50, C["count2"], 1, .05 * o, .06, C["count3"], .05); g.rect(dx - .55, y - .10, dx + .55, y + .22, C["paper"], 1, 0, .03, C["brass"], .06); g.line([(dx - .32, y - .22), (dx - .2, y - .36), (dx + .2, y - .36), (dx + .32, y - .22)], C["brass"], .08, 1, .1)
    if v["lock"] > .01: f = v["lock"]; g.line([(dx + 1.05, y + .15), (dx + 1.05, y + .45), (dx + 1.3, y + .62), (dx + 1.55, y + .45), (dx + 1.55, y + .15)], C["rock2"], .11, f); g.rect(dx + .88, y - .42, dx + 1.72, y + .22, C["brass"], f, .3, .08, C["brass2"], .05, f); g.disc(dx + 1.3, y - .08, .10, C["black"], f)
    # slot nailed shut
    for k, th in enumerate((.16, -.14)):
        f = sm(k * .4, k * .4 + .5, v["nail"])
        if f > .01: g.poly(turnd(box4(2.15 * f, .34), sx, sy, th), C["count2"], 1); [g.disc(sx + q, sy + q * th, .05, C["brass3"], f) for q in (-.9, .9)]
    # letters falling through the slot
    for k in range(3):
        u = v["drop"] * 1.6 - .3 * k
        if u > 0 and v["nail"] < .5: u = min(u, 1); envelope(g, sx + .15 + (.55 + .55 * k) * u, sy - 2.05 * u * u, 1.0, -.5 * u + .25 * k * u, min(1, u * 5))
    key(g, 2.15, -1.42, .42, .5 + .5 * math.sin(t * 9) if v["on"] > .5 else 1.); g.line(sag((2.8, -1.1), (2.45, .2), 8, .1), C["black"], .035)
    if v["yours"] > .01: page(g, -2.75, -1.35, 1.25, .62, .04, v["yours"], C["green"]); [g.line([(-3.15, -1.25 - .14 * k), (-2.4 - .15 * k, -1.22 - .14 * k)], C["green"], .05, v["yours"]) for k in range(3)]
    if v["post"] > .01: [envelope(g, -1.15 + .8 * k, -1.4, .75, .1 * (k - 1), v["post"]) for k in range(3)]
    if v["rib"] > .01:
        for k in range(9): u = np.linspace(0, v["rib"], 40); X = -7.4 + 14.8 * u; Y = 2.9 - .72 * k * .9 + (.45 + .1 * (k % 3)) * np.sin(u * (5 + k % 4) + k * 1.7 + t * .6); ribbon(g, np.stack([X, Y], 1), (C["plum"] * 1.12, C["green"] * 1.12, C["plum"] * 1.12)[k % 3], .20)
    if v["dim"] > .01: g.rect(-7.6, -4.4, 7.6, 4.4, C["black"], .5 * v["dim"], 0, 0)
    if v["ha"] > .01:
        if 0 < v["hold"]: [envelope(g, v["hx"] - .5 + .11 * k, v["hy"] + .25 + .06 * k, 1.05, .10 * (k - 2), v["ha"], C["green"]) for k in range(6)]
        g.hand(v["hx"], v["hy"], (v["hx"] + 3.2, -6.5), ("rest", "open", v["pose"]), v["ha"], 1.05, v["pose"])


class Office(Canvas):
    base = OFFICE
    def cam(self, cx, cy, z): return [self.to("cx", cx), self.to("cy", cy), self.to("z", z)]
    def draw(self, g, v, t): office(Eye(g, v["cx"], v["cy"], v["z"]), v, t)


# ------------------------------------------------------------------ the telegraph key from near by
def key(g, x, y, s, up):
    """A brass telegraph key. up: 0 pressed, 1 released."""
    g.rect(x - 1.5 * s, y - .28 * s, x + 1.8 * s, y, C["wood2"], 1, 0, .08 * s); g.rect(x + .5 * s, y, x + .8 * s, y + .75 * s, C["brass2"], 1, 0, .04 * s); a = .10 + .22 * up; g.line([(x + 1.6 * s, y + (.62 - .5 * a) * s), (x - 1.15 * s, y + (.42 + 1.8 * a) * s)], C["brass"], .17 * s, 1, .15); g.disc(x + .65 * s, y + .66 * s, .15 * s, C["brass3"])
    g.rect(x - 1.55 * s, y + (.42 + 1.8 * a) * s, x - .75 * s, y + (.64 + 1.8 * a) * s, C["black"], 1, 0, .10 * s); g.disc(x - 1.15 * s, y, .10 * s, C["brass3"], 1, .3)


class Key(Canvas):
    """The shot to remember. u: how far the strip has moved. green, plum, brown: the ink on the counter. rise: the ink goes up again."""
    base = dict(u=0., green=0., plum=0., brown=0., gd=0., pd=0., bd=0., rise=0.); TAPE = .85; segs = ()
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wall"], 1, 0, 0); outdoors(Eye(g, 0, .9, 1.0, 0, 1.5), t, 0, home=0); g.rect(-7.3, -4.2, 7.3, 4.2, C["glow"], .22, 0, 0)
        for x in (-7.1, 7.1): g.rect(x - .28, -1, x + .28, 4.2, C["snow"], 1, 0, 0)
        g.rect(-7.3, -4.2, 7.3, -.55, C["count2"], 1, .03, 0); fade(g, -7.3, -4.2, 7.3, -.55, C["count3"], .75, 0); [g.line([(-7.3, y), (7.3, y - .05)], C["count3"], .03, .35) for y in (-1.1, -1.85, -2.7, -3.6)]; g.shade([(-3, -.55), (5, -.55), (7, -4.2), (-3.6, -4.2)], 0, -.5, 0, -4.2, C["glow"], .35, .1)
        T_ = self.TAPE; move = v["u"]; v = dict(v)
        for x0, x1, n in self.segs: f = float(np.clip((move - x0) / (x1 - x0), 0, 1)); v[n] += .42 * f; v[n[0] + "d"] = max(v[n[0] + "d"], sm(x0, x0 + .6, move) * (1 - sm(x1, x1 + .8, move)))
        g.rect(-7.4, T_ - .98, 7.4, T_ - .55, C["black"], .18, 0, 0)
        # sheet with ink on the right, narrow tape on the left
        g.rect(0, T_ - .72, 7.4, T_ + .72, C["paper"], 1, .1, .03); g.rect(-7.4, T_ - .55, 0, T_ + .55, C["paper"] * .93, 1, .05, 0); [g.disc((-7.3 + k * .5 + (-move % .5)), T_ - .45, .04, C["brass2"], .7) for k in range(15)]
        # ink that runs down from the key
        for name, dx, sd, y in (("brown", -.95, 5, -1.55), ("green", -1.0, 1, -2.35), ("plum", 1.0, 3, -2.35)):
            r = v[name]; col = C[name] * 1.12; d = v[name[0] + "d"]; r > .02 and puddle(g, dx * (.4 + .6 * r), y - .15 * r, 2.3 * r ** .5 if name != "brown" else 1.5 * r ** .5, col, t, sd)
            if d > .01:
                for k in range(8):
                    u = (t * 1.05 + k * .618 + sd * .2) % 1; x = -.52 + .15 * k + .05 * math.sin(k * 3 + sd); yy = T_ - .8 + (y - T_ + .8) * u * u; w = .085 + .03 * (k % 3); L = .30 + .75 * u; q = np.linspace(-.35, math.pi + .35, 14); g.poly([(x, yy + L), *[(x - w * math.cos(z), yy - w * math.sin(z)) for z in q]][::1], col, d, .12)
                for k in range(7): x = -.51 + .17 * k; g.line([(x, T_ - .5), (x + .01, T_ - .74 - .42 * abs(math.sin(k * 2.3 + t * 1.1 + sd)))], col, .15, d)
        if v["rise"] > .01:
            for k in range(8): c = C["plum" if k % 3 else "green"] * 1.12; f = v["rise"]; u = np.linspace(0, 1, 40); X = (k - 3.5) * (.25 + 1.55 * u) + .4 * np.sin(u * 5 + k + t * .8) * u; Y = -2.5 + 6.9 * u * f; ribbon(g, np.stack([X, Y], 1), c, .22 + .02 * (k % 3))
        # the key itself
        up = .5 + .5 * math.sin(t * 13) if move and max(v["gd"], v["pd"], v["bd"]) > .05 else 1.; y = T_ + .72 + .22 * up
        for q in (-.80, .80): g.rect(q - .13, T_ - .95, q + .13, T_ + 2.1, C["brass2"], 1, .05, .05); g.rect(q - .08, T_ - .95, q, T_ + 2.1, C["brass"], 1, 0, .02)
        g.rect(-1.15, T_ + 1.75, 1.15, T_ + 2.15, C["brass"], 1, .15, .10, C["brass2"], .05); g.line([(0, y + .2), (0, T_ + 2.5)], C["brass3"], .26, 1, .1); g.disc(0, T_ + 2.62, .36, C["black"], 1); g.disc(-.1, T_ + 2.72, .09, C["snow"], .6); g.poly([(-.72, y + .34), (.72, y + .34), (.55, y - .05), (-.55, y - .05)], C["brass"], 1, .2); g.line([(-.6, y + .26), (.6, y + .26)], C["brass3"], .05)


def through(c, parts, size=50, gap=1.0, start=1.0):
    """Words that slide under the key from the right. They lose their colour there. parts: (text, colour)."""
    ms, x = [], start
    for s, col in parts: q = label(s, 0, c.TAPE - size * .0052, size, col, "BOLD"); q.shift(RIGHT * (x - q.get_left()[0])); x = q.get_right()[0] + gap; ms.append((q, col))
    g = VGroup(*[q for q, _ in ms]).set_z_index(3); last = [0.]; cols = [(l, ManimColor(col), l.get_center()[0]) for q, col in ms for l in q]; k = ManimColor(BLACK); g.length = x - gap - start; c.segs = [(q.get_left()[0] - .3, q.get_right()[0], {GREEN: "green", PLUM: "plum", BROWN: "brown"}[col]) for q, col in ms]
    def go(m):
        u = c["u"]; m.shift(LEFT * (u - last[0])); last[0] = u
        for l, col, x0 in cols: xx = x0 - u; f = float(np.clip((xx + .45) / .9, 0, 1)); hide = float(np.clip((abs(xx) - .62) / .2, 0, 1)); l.set_fill(interpolate_color(k, col, f), opacity=hide)
    go(g); g.add_updater(go); g.may_overlap = True; [setattr(q, "may_overlap", True) for q in g]; return g


# ------------------------------------------------------------------ four strips of paper
class Rows(Canvas):
    """n0..n3: how far each strip is out. count: 0 in the hut, where the strips are one folded tape; 1 at the counter, where they're four letters. seek: a light that can't decide."""
    base = dict(n0=0., n1=0., n2=0., n3=0., count=0., seek=0.); Y = (2.45, .85, -.75, -2.35)
    def draw(self, g, v, t):
        k = v["count"]; g.rect(-7.3, -4.2, 7.3, 4.2, mixc(C["wood"], C["count2"], k), 1, 0, 0); [g.line([(-7.3, y), (7.3, y)], C["wood2"], .05, .7 - .4 * k) for y in np.arange(-3.6, 4.2, .8)]; g.shade([(-7.3, 4.2), (1, 4.2), (7.3, -4.2), (-3, -4.2)], -5, 4.2, 2, -4.2, C["glow"], .38, .05)
        a = 1 - k
        if a > .01: g.rect(-7.3, -4.2, -5.55, 4.2, C["wood2"], .7 * a, 0, 0); [g.disc(-6.35, y, .48 + .03 * math.sin(t * 3 + i), C["brass"], a, .15) or g.disc(-6.35, y, .30, C["brass2"], a) or g.line([(-6.35, y), (-6.35 + .28 * math.cos(t * 4 + i), y + .28 * math.sin(t * 4 + i))], C["brass3"], .07, a) for i, y in enumerate(self.Y)]
        for i, y in enumerate(self.Y):
            n = v[f"n{i}"]
            if n < .01: continue
            x1 = -5.6 + 12.2 * n
            if i and a > .01: g.line([(6.6, self.Y[i - 1]), (7.05, self.Y[i - 1] - .5), (7.05, y + .5), (6.6, y)], C["shade"], .16, a * n)
            g.rect(-5.6 + .08, y - .62, x1 + .08, y + .50, C["black"], .28, 0, .04); g.rect(-5.6, y - .55, x1, y + .55, C["paper"] * (.93 + .07 * k), 1, .08, .04); a > .01 and [g.disc(q, y - .44, .035, C["brass2"], .7 * a) for q in np.arange(-5.4, x1 - .1, .5)]
        if v["seek"] > .01: q = (1.5 + 1.5 * math.sin(t * 1.3) + .4 * math.sin(t * 2.9)); y = np.interp(np.clip(q, 0, 3), range(4), self.Y); g.rect(-5.72, y - .67, 6.72, y + .67, C["glow"], .16 * v["seek"], .2, .1, C["glow"], .12, v["seek"])


def printed(c, k, text, col=BLACK, size=43, x=-5.3, more=None):
    """Words on strip k of Rows. They come out with the strip. more: a function for the strength."""
    q = label(text, 0, c.Y[k] - size * .0050, size, col, "BOLD").set_z_index(5); q.shift(RIGHT * (x - q.get_left()[0])); at = [(l, l.get_center()[0]) for l in q]
    def go(m): e = -5.6 + 12.2 * c[f"n{k}"] - .2; a = 1. if more is None else more(); [l.set_fill(opacity=a if z < e else 0.) for l, z in at]
    go(q); q.add_updater(go); q.may_overlap = True; return q


# ------------------------------------------------------------------ the wall of little brass doors
def boxes(g, x0, y0, w, h, n, m, t, opened=(), o=1., lit=None, glow=0.):
    """n columns, m rows, row 0 at the top. opened: numbers of the doors that stand open."""
    W, H = w / n, h / m; g.rect(x0 - .15, y0 - .15, x0 + w + .15, y0 + h + .15, C["wood"], 1, 0, .06, C["wood2"], .06)
    for j in range(m):
        for i in range(n):
            q = j * n + i; X, Y = x0 + i * W, y0 + h - (j + 1) * H; op = o if q in opened else 0.; l = 1. if lit is None else float(np.clip(lit - q, 0, 1)); sh = 1 + .10 * math.sin(t * .8 - i * .5 - j * .3) + .03 * ((q * 7) % 5 - 2); b = C["brass"] * sh * (.62 + .38 * l); c = (X + .06 * W, Y + .07 * H, X + .94 * W, Y + .93 * H)
            if op > .01: g.rect(*c, C["glow"], 1, 1.6 * op, .04); e = c[0] + (c[2] - c[0]) * (1 - .78 * op); g.poly([(c[0], c[1]), (e, c[1] - .10 * op * H), (e, c[3] + .08 * op * H), (c[0], c[3])], b * .72, 1); g.line([(c[0], c[1]), (c[0], c[3])], C["brass2"], .04)
            else: g.rect(*c, b, 1, .04 + glow, .05, C["brass2"], .035); g.line([(c[0] + .08 * W, c[3] - .08 * H), (c[2] - .08 * W, c[3] - .08 * H)], C["brass3"], .035, .8); g.disc(X + W / 2, Y + .40 * H, .10 * min(W, H), C["brass2"] * .6); g.rect(X + .30 * W, Y + .62 * H, X + .70 * W, Y + .80 * H, C["paper"], .9, 0, .02)


def try_letter(g, x0, y0, x1, y1, u, w=.9, th=0.):
    """A letter that flies at a door and falls away. u from 0 to 1, and .5 is the knock."""
    if u < .5: q = u * 2; envelope(g, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + .5 * math.sin(q * math.pi), w * (1.5 - .5 * q), th + 2 * (1 - q))
    else: q = u * 2 - 1; envelope(g, x1 + .5 * q, y1 + .4 * q - 4.5 * q * q, w, th - 3 * q, 1 - max(0, q - .7) * 3.3)
