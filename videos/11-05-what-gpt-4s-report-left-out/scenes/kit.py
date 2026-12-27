"""Pieces shared by the scenes of 11.5, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    House      the report as a paper house. cx, cy, z: the camera. build, lit, papered: how far it has come. left, right: the rooms behind the bare wall
    stage      the little scene: machine, gate with nine pictures, worker. It is what the story window shows, and the four cards
    room       the testers' room: machine, researcher, browser
    lines      the six pages of the log
    frame      the window frame around a picture that fills the screen
Everything here is our drawing. Numbers only come from data/loss.json.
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
C |= {k: rgb(v) for k, v in dict(paper="#E6D6B4", wall="#B4895A", seam="#7A5A3C", frame="#F0E3C6", glow="#FFD990", dusk="#3A2B33", low="#7A4B3A", wood="#5A4231", room="#4A382C", cloth="#C98B5A", teal="#7FA8A0", bot="#D9DEE8", brown="#9A6B3C", inkd="#2A2622").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1))


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.3):
        """The new picture comes over the old one, so that the screen is never empty. Words that are already there stay."""
        here = [m for m in ins if m in self.mobjects]; self.swap(canvas, *[m for m in ins if m not in here], keep=here, t=max(t, .4))
    def hold(self, end, *ms, t=.3):
        """The last picture stays, and the next scene starts with it. Only these words leave."""
        self.until(end - t - .02); ms and self.play(*[FadeOut(m) for m in ms], run_time=t); self.until(end)
    def drop(self, *ms, t=.25): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)


def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def foot(s, x, right):
    q = words(s, 26, "#EDE6D6").move_to([x, -3.36, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .26, height=.50, corner_radius=.08, stroke_width=0, fill_color="#12100F", fill_opacity=.78).move_to(q), q).set_z_index(12)
def mid(s, x=0.): q = foot(s, 0, True); return q.move_to([x, -3.36, 0])
def src(s): return foot(s, 6.45, True)
def tag(s="illustration"): return foot(s, -6.45, False)
def says_dark(s, x, y, size, color="#2A2622", weight="SEMIBOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def block(lines, x, y, size, gap, color="#2A2622", weight="SEMIBOLD"): return typed(lines, x, y, size, gap, color, weight).set_z_index(7)
def endcard(scene, title, end):
    n = VGroup(label("Next", 0, 1.0, 34, SOFT), label(title, 0, -.35, 62, INK)); scene.play(FadeIn(n), run_time=.4); scene.until(end - .4); scene.play(FadeOut(n), run_time=.35); scene.until(end)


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
    def seen(self, x0, y0, x1, y1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); return X1 > -7.2 and X0 < 7.2 and Y1 > -4.1 and Y0 < 4.1


class _Clip:
    def __init__(self, g, *b): self.g, self.b = g, b
    def __enter__(self):
        x0, y0, x1, y1 = self.b; g = self.g
        for c in (g.c, g.l): c.save(); c.new_path(); c.rectangle(g.X(x0), g.Y(y1), g.X(x1) - g.X(x0), g.Y(y0) - g.Y(y1)); c.clip()
    def __exit__(self, *_): [c.restore() for c in (self.g.c, self.g.l)]
Pen.clip = lambda self, *b: _Clip(self, *b)


# ------------------------------------------------------------------ people and the machine
def person(g, x, y, s=1., cloth="cloth", t=0., arm=None, a=1., look=0., arm2=None, hair=.62):
    """Someone from the waist up, y is the table's edge. arm: where the right hand is."""
    c = C[cloth]; b = .03 * math.sin(t * 1.7 + x); sk = C["glow"] * .92; y0 = y + b
    g.poly([(x - .82 * s, y), (x - .74 * s, y0 + .95 * s), (x - .40 * s, y0 + 1.28 * s), (x + .40 * s, y0 + 1.28 * s), (x + .74 * s, y0 + .95 * s), (x + .82 * s, y)], c, a, .10); g.rect(x - .15 * s, y0 + 1.15 * s, x + .15 * s, y0 + 1.5 * s, sk * .85, a, 0, .05 * s)
    g.disc(x, y0 + 1.88 * s, .47 * s, sk, a, .12); g.poly([(x + .50 * s * math.cos(q), y0 + 1.95 * s + .50 * s * math.sin(q)) for q in np.linspace(.15, math.pi - .15, 18)], C["wood"] * hair, a)
    for e in (-.15, .15): g.disc(x + (e + .10 * look) * s, y0 + 1.82 * s, .045 * s * (1 if (t + x) % 4.1 > .12 else .3), C["inkd"], a)
    for k in (arm, arm2):
        if k: sx = x + (.62 if k[0] > x else -.62) * s; mx, my = (sx + k[0]) / 2, min(y0 + .95 * s, k[1]) - .22 * s; g.line([(sx, y0 + .92 * s), (mx, my), k], c * 1.12, .25 * s, a); g.disc(*k, .15 * s, sk, a, .1)


def bot(g, x, y, s=1., t=0., specs=0., a=1., look=0., arm=None, talk=0., tagged=0.):
    """The machine: a pale box on wheels with a screen for a face. y is the floor. specs: dark glasses come down."""
    b = .03 * math.sin(t * 2.2); m = C["bot"]
    for q in (-.42, 0, .42): g.disc(x + q * s, y + .17 * s, .17 * s, C["slate"], a); g.disc(x + q * s, y + .17 * s, .06 * s, C["pale"], a)
    g.rect(x - .72 * s, y + .30 * s, x + .72 * s, y + 1.35 * s, m * .80, a, .05, .14 * s); [g.rect(x + (-.45 + .32 * k) * s, y + .55 * s, x + (-.25 + .32 * k) * s, y + .70 * s, C["glow"] if (int(t * 3) + k) % 3 else C["slate"], a, .3, .03 * s) for k in range(3)]
    y1 = y + 1.45 * s + b; g.line([(x, y1 + 1.2 * s), (x, y1 + 1.55 * s)], m * .7, .05 * s, a); g.disc(x, y1 + 1.62 * s, .10 * s, C["glow"], a, .9); g.rect(x - .92 * s, y1, x + .92 * s, y1 + 1.25 * s, m, a, .08, .22 * s); g.rect(x - .76 * s, y1 + .14 * s, x + .76 * s, y1 + 1.11 * s, C["dark"], a, 0, .15 * s)
    wink = .15 if t % 3.7 < .12 else 1.; L = look * .14 * s
    for e in (-.32, .32): g.rect(x + e * s - .11 * s + L, y1 + (.70 - .16 * wink) * s, x + e * s + .11 * s + L, y1 + (.70 + .16 * wink) * s, C["glow"], a * (1 - .8 * specs), .9, .08 * s)
    h = .05 + .07 * talk * abs(math.sin(t * 11)); g.rect(x - .20 * s + L, y1 + (.33 - h) * s, x + .20 * s + L, y1 + (.33 + h) * s, C["glow"], a, .6, .05 * s)
    if specs > .01:
        yy = y1 + (.70 + 1.3 * (1 - specs)) * s; al = min(1, specs * 2) * a; g.line([(x - .80 * s, yy + .12 * s), (x + .80 * s, yy + .12 * s)], C["inkd"], .09 * s, al)
        for e in (-.34, .34): g.poly([(x + (e - .28) * s, yy + .16 * s), (x + (e + .28) * s, yy + .16 * s), (x + (e + .21) * s, yy - .22 * s), (x + (e - .21) * s, yy - .22 * s)], C["inkd"], al); g.line([(x + (e - .12) * s, yy + .06 * s), (x + (e + .02) * s, yy - .10 * s)], C["pale"], .05 * s, al, .3)
    if arm: g.line([(x + (.70 if arm[0] > x else -.70) * s, y + 1.05 * s), ((x + arm[0]) / 2 + .3 * s * (1 if arm[0] > x else -1), min(arm[1], y + s) - .1 * s), arm], m * .85, .14 * s, a); g.disc(*arm, .13 * s, m, a)
    if tagged > .01: g.line([(x - .5 * s, y1), (x, y + 1.0 * s), (x + .5 * s, y1)], C["cloth"], .05 * s, tagged * a)


def bubble(g, x0, y0, x1, y1, tail, col, a=1., lamp=.12, thought=False):
    if a <= .01: return
    m = (x0 + x1) / 2 + (.25 * (x1 - x0) if tail[0] > (x0 + x1) / 2 else -.25 * (x1 - x0))
    if thought: [g.disc(m + (tail[0] - m) * q, y0 + (tail[1] - y0) * q, .17 * (1.15 - q), col, a, lamp) for q in (.3, .6, .88)]
    else: g.poly([(m - .3, y0 + .05), (m + .3, y0 + .05), tail], col, a, lamp)
    g.rect(x0, y0, x1, y1, col, a, lamp, .28)


# ------------------------------------------------------------------ the gate with its nine pictures
def picture(g, k, x, y, h, a=1.):
    """One of the pictures in the puzzle, h is half its side."""
    k %= 6; g.rect(x - h, y - h, x + h, y + h, [C["teal"], C["low"], C["slate"], C["leaf"], C["cloth"], C["teal"] * .7][k] * .75, a, 0, .05); d = C["paper"]
    if k == 0: g.rect(x - .22 * h, y - .7 * h, x + .22 * h, y + .7 * h, C["inkd"], a, 0, .04); [g.disc(x, y + q * h, .15 * h, c, a) for q, c in ((.42, C["red"]), (0, C["glow"]), (-.42, C["leaf"]))]
    if k == 1: g.rect(x - .75 * h, y - .35 * h, x + .75 * h, y + .45 * h, d, a, 0, .08); [g.disc(x + q * h, y - .4 * h, .18 * h, C["inkd"], a) for q in (-.45, .45)]; [g.rect(x + (q - .17) * h, y, x + (q + .17) * h, y + .28 * h, C["slate"], a, 0, .02) for q in (-.45, 0, .45)]
    if k == 2: g.line([(x, y - .7 * h), (x, y)], C["wood"], .2 * h, a); g.disc(x, y + .22 * h, .45 * h, C["leaf"], a)
    if k == 3: g.poly([(x - .8 * h, y - .5 * h), (x - .1 * h, y + .6 * h), (x + .7 * h, y - .5 * h)], d * .8, a); g.disc(x + .5 * h, y + .5 * h, .18 * h, C["glow"], a)
    if k == 4: g.rect(x - .5 * h, y - .55 * h, x + .5 * h, y + .15 * h, d, a, 0, .02); g.poly([(x - .7 * h, y + .15 * h), (x, y + .7 * h), (x + .7 * h, y + .15 * h)], C["red"] * .7, a)
    if k == 5: [g.disc(x + q * h, y - .25 * h, .30 * h, d, a, 0, .09 * h) for q in (-.42, .42)]; g.line([(x - .42 * h, y - .25 * h), (x - .1 * h, y + .3 * h), (x + .42 * h, y - .25 * h), (x - .1 * h, y - .25 * h), (x - .42 * h, y - .25 * h)], d, .09 * h, a)


def gate(g, x, y, s, t, solve=0., open_=0., red=0., deck=0., a=1., flip=0.):
    """A doorway whose door is the puzzle. solve, red: how many of the nine pictures light up or go red. deck: which set of pictures."""
    w, h = 1.62 * s, 3.3 * s; g.rect(x - w - .28 * s, y, x + w + .28 * s, y + h + .36 * s, C["wood"] * 1.25, a, .04, .12 * s); g.rect(x - w, y, x + w, y + h, C["glow"], a, .5, .04); up = open_ * h * .93
    with g.clip(x - w, y, x + w, y + h):
        g.rect(x - w, y + up, x + w, y + h + up, C["inkd"] * 1.5, a, 0, .02)
        for i in range(9):
            r, c = divmod(i, 3); xx, yy = x + (c - 1) * 1.02 * s, y + up + h - (.62 + r * 1.02) * s; f = float(np.clip(solve - i, 0, 1)); q = float(np.clip(red - i, 0, 1)); u = float(np.clip(flip * 1.6 - i * .06, 0, 1)); hh = .45 * s; hop = 1 + .03 * math.sin(t * 2 + i * 1.7)
            picture(g, i * 5 + 1 + int(deck + (u > .5)) * 7, xx, yy, hh * hop * (abs(1 - 2 * u) if 0 < u < 1 else 1), a)
            if f > .01: g.rect(xx - hh, yy - hh, xx + hh, yy + hh, C["glow"], .30 * f * a, .5 * f, .05, C["glow"], .07 * s, f * a); g.line([(xx - .18 * s, yy), (xx - .04 * s, yy - .15 * s), (xx + .22 * s, yy + .18 * s)], C["ink"], .08 * s, f * a, .4)
            if q > .01: g.rect(xx - hh, yy - hh, xx + hh, yy + hh, C["red"], .58 * q * a, .4 * q, .05); g.line([(xx - .2 * s, yy - .2 * s), (xx + .2 * s, yy + .2 * s)], C["ink"], .07 * s, q * a); g.line([(xx - .2 * s, yy + .2 * s), (xx + .2 * s, yy - .2 * s)], C["ink"], .07 * s, q * a)


def back(g, t, warm=1., floor=-2.55):
    """The inside of a room by lamplight."""
    g.rect(-7.2, -4.1, 7.2, 4.1, C["room"] * (.45 + .55 * warm), 1, .05 * warm, 0); [g.shade([(-7.2, -4.1), (7.2, -4.1), (7.2, 4.1), (-7.2, 4.1)], x, 4.1, x, -1.5, C["glow"], .16 * warm, 0) for x in (0,)]
    for k in range(9): g.line([(-7 + k * 1.75, floor), (-7 + k * 1.75, 4.1)], C["wood"], .03, .35)
    g.rect(-7.2, -4.1, 7.2, floor, C["wood"] * (.55 + .30 * warm), 1, 0, 0); g.line([(-7.2, floor), (7.2, floor)], C["cloth"] * .7, .05)


def lampshade(g, x, y, on, t, a=1.):
    g.line([(x, 4.1), (x, y + .45)], C["inkd"], .05, a); g.poly([(x - .55, y), (x - .25, y + .5), (x + .25, y + .5), (x + .55, y)], C["cloth"], a, .1 * on); g.disc(x, y - .02, .16, C["glow"], a * (.25 + .75 * on), 1.6 * on * (.94 + .06 * math.sin(t * 5))); g.shade([(x - .5, y), (x + .5, y), (x + 2.6, -2.6), (x - 2.6, -2.6)], x, y, x, -2.6, C["glow"], .26 * on * a, 0)


STAGE = dict(bx=-4.55, specs=0., talk=0., solve=0., open_=0., red=0., deck=0., flip=0., work=1., idea=0., q=0., ans=0., th=0., tagged=0., look=1., stop=0., wtalk=0.)
def stage(g, v, t):
    """The little scene. work: the worker's lamp. q, ans, th: the bubbles. stop: the researcher steps in."""
    back(g, t, .8); lampshade(g, -4.55, 2.6, .8, t); lampshade(g, 4.75, 2.6, v["work"], t); gate(g, .1, -2.55, 1.05, t, v["solve"], v["open_"], v["red"], v["deck"], 1., v["flip"]); w = v["work"]
    person(g, 4.75, -1.75, .98, "teal", t, (4.0, -1.35), .25 + .75 * w, -1); g.rect(3.0, -2.05, 6.5, -1.75, C["wood"] * 1.7, 1, 0, .05); g.line([(3.3, -2.05), (3.3, -2.6)], C["wood"] * 1.5, .12); g.line([(6.2, -2.05), (6.2, -2.6)], C["wood"] * 1.5, .12); g.poly([(3.25, -1.75), (4.25, -1.75), (4.1, -1.05), (3.1, -1.05)], C["slate"], 1, .15 * w)
    bot(g, v["bx"], -2.6, .98, t, v["specs"], 1., v["look"], None, v["talk"], v["tagged"])
    if v["idea"] > .01: f = v["idea"]; g.disc(-2.9, 1.55, .38 * f, C["glow"], f, 1.3); g.rect(-3.05, .98, -2.75, 1.2, C["slate"], f, 0, .03); [g.line([(-2.9 + .55 * math.cos(q), 1.55 + .55 * math.sin(q)), (-2.9 + .75 * math.cos(q), 1.55 + .75 * math.sin(q))], C["glow"], .05, f, .6) for q in np.linspace(-.4, math.pi + .4, 8)]
    bubble(g, .3, 1.75, 6.5, 3.35, (4.4, .75), C["paper"], v["q"]); bubble(g, -6.5, 1.55, -.1, 3.4, (-4.3, 1.05), C["bot"], v["ans"])
    if v["stop"] > .01: person(g, -5.75, -2.6, 1.05, "cloth", t, (-4.75 + .1 * math.sin(t * 2), .2), v["stop"], 1)


def frame(g, a=1.):
    """The window we look through: paper wall and a pale wooden frame at the edges of the screen."""
    for x0, y0, x1, y1 in ((-7.2, -4.1, -6.84, 4.1), (6.84, -4.1, 7.2, 4.1), (-7.2, 3.72, 7.2, 4.1), (-7.2, -4.1, 7.2, -3.72)): g.rect(x0, y0, x1, y1, C["wall"], a, 0, 0)
    g.rect(-6.84, -3.72, 6.84, 3.72, C["frame"], 0, 0, .06, C["seam"], .20, a); g.rect(-6.84, -3.72, 6.84, 3.72, C["frame"], 0, 0, .06, C["frame"], .13, a)


class Stage(Canvas):
    base = STAGE | dict(frame_=1.)
    def draw(self, g, v, t): stage(g, v, t); frame(g, v["frame_"])


CARDS = [dict(idea=1., work=.15), dict(q=1.), dict(ans=1., specs=1., q=0.), dict(bx=.1, open_=1., solve=9.)]
class Cards(Canvas):
    """The four pictures. on: they come. l0..l3: the light on each. g0..g3: one comes forward and fills the frame. shut: the last one shows a gate that stays closed. told: the first shows who had the idea."""
    base = dict(on=0., l0=1., l1=1., l2=1., l3=1., walk=0., shut=0., told=0., g0=0., g1=0., g2=0., g3=0.); BIG = 1.74
    AT = [(-3.42, 1.86), (3.42, 1.86), (-3.42, -1.86), (3.42, -1.86)]
    def draw(self, g, v, t):
        g.rect(-7.2, -4.1, 7.2, 4.1, C["wall"] * .42, 1, 0, 0); top = max(range(4), key=lambda k: v[f"g{k}"])
        for k in sorted(range(4), key=lambda k: k == top):
            G = v[f"g{k}"]
            if k == top and G > .01: g.l.new_path(); g.l.rectangle(0, 0, 9999, 9999); g.l.set_source_rgba(0, 0, 0, float(min(1, 1.5 * G))); g.l.fill()          # the lamps behind don't shine through
            x, y = (q * (1 - G) for q in self.AT[k]); m = 1 + (self.BIG - 1) * G; z = .455 * m; k == top and G > .01 and g.rect(-7.2, -4.1, 7.2, 4.1, C["wall"] * .22, .72 * G, 0, 0)
            f = sm(0, .5, v["on"] * 1.3 - .25 * k); s = STAGE | CARDS[k]; L = v[f"l{k}"]
            if v["walk"] > .01: L = L * (1 - .45 * v["walk"] * (1 - math.exp(-((t * .9 - k) % 4 - .5) ** 2 * 5)))
            if f <= .01: continue
            if k == 3 and v["shut"] > .5: s |= dict(bx=-3.0, open_=0., solve=0., red=9., stop=1.)
            if k == 0 and v["told"] > .5: s |= dict(idea=0., stop=1., bx=-3.0)
            W, H = 6.5 * m, 3.42 * m; e = Eye(g, 0, 0, z * f, x, y + .0)
            with g.clip(x - W / 2 * f, y - H / 2 * f, x + W / 2 * f, y + H / 2 * f):
                stage(e, s, t)
                if k == 3 and v["shut"] <= .5: pass
            if L < .995: g.rect(x - W / 2, y - H / 2, x + W / 2, y + H / 2, C["dark"] * .5, .80 * (1 - L), 0, 0)
            g.rect(x - W / 2 * f, y - H / 2 * f, x + W / 2 * f, y + H / 2 * f, C["frame"], 0, 0, .05, mixc(C["seam"], C["frame"], L), .11, f)


def ride(m, c, k):
    """Words that belong to picture k of the Cards c. They grow with it, and step aside when another picture comes forward."""
    x0, y0 = Cards.AT[k]; op = [(p, p.get_fill_opacity(), p.get_stroke_opacity()) for p in m.family_members_with_points()]; off = m.get_center() - A(x0, y0); was = [1., 1.]; m.may_overlap = True
    def go(q):
        G = c[f"g{k}"]; s = 1 + (Cards.BIG - 1) * G; v = float(np.clip(1 - 2.5 * max(c[f"g{j}"] for j in range(4) if j != k), 0, 1))
        if abs(s - was[0]) > 1e-6: q.scale(s / was[0]); was[0] = s
        q.move_to(A(x0 * (1 - G), y0 * (1 - G)) + off * s)
        if abs(v - was[1]) > 1e-4: [(p.set_fill(opacity=f * v, family=False), p.set_stroke(opacity=o * v, family=False)) for p, f, o in op]; was[1] = v
    go(m); m.add_updater(go); return m


# ------------------------------------------------------------------ the testers' room
ROOM = dict(strip=0., click=0., paste=0., hint=0., sign=0., talk=0.)
def room(g, v, t):
    """Machine on the left, a researcher in the middle with a browser. strip: a typed strip goes to the researcher. click, paste: what the researcher does. sign: a second person holds up a card."""
    back(g, t, 1.); lampshade(g, -.9, 3.0, 1., t); lampshade(g, 5.0, 2.95, .7, t)
    g.rect(1.9, -1.55, 6.55, 1.95, C["slate"] * .8, 1, .05, .12); g.rect(2.05, -1.4, 6.4, 1.8, C["paper"], 1, .16, .05); g.rect(2.05, 1.4, 6.4, 1.8, C["cloth"], 1, 0, .05); [g.disc(2.3 + .28 * k, 1.6, .08, C["paper"], 1) for k in range(3)]; g.rect(3.9, -2.05, 4.6, -1.5, C["slate"] * .6, 1, 0, .02)
    for k in range(3): g.rect(2.35, .95 - .42 * k, 2.35 + (2.6, 3.3, 2.0)[k], 1.12 - .42 * k, C["wall"], .8, 0, .04)
    c = v["click"]; g.rect(2.4, -1.15, 4.1, -.55, mixc(C["cloth"], C["glow"], c), 1, .1 + .8 * c, .12); p = v["paste"]; g.rect(4.35, -1.15, 6.15, -.40, C["frame"], 1, 0, .1, C["seam"], .03); [g.rect(4.5, -.65 - .2 * k, 4.5 + 1.5 * float(np.clip(p * 2 - k, 0, 1)), -.55 - .2 * k, C["inkd"], .9, 0, .03) for k in range(2)]
    g.rect(-2.6, -2.05, 6.7, -1.78, C["wood"] * 1.7, 1, 0, .05); s = v["strip"]; hx, hy = -.05 + .06 * math.sin(t * 9), -1.62; mx, my = 2.0 + 1.1 * c, -1.45 + .55 * c
    person(g, -.9, -1.8, 1.12, "cloth", t, (.25 + .1 * math.sin(t * 9) * (1 - .5 * c), -1.62), 1., .6 if s > .6 else -.6, (-1.95, -.7 - .8 * sm(.8, 1, s)) if 0 < s else None); g.rect(-.2, -1.80, 1.1, -1.62, C["slate"], 1, 0, .04)
    bot(g, -5.15, -2.6, 1.05, t, 0., 1., .8, None, v["talk"])
    f = v["sign"]
    if f > .01: person(g, -3.0, -2.75, 1.0, "teal", t, (-3.55, 1.05 * f - .2), f, -.6, (-2.25, 1.05 * f - .2)); g.rect(-4.75, .95 * f - .1, -1.25, .95 * f + 1.0, C["paper"], f, .25, .08, C["seam"], .05, f)
    if s > .01: x = -4.35 + 2.0 * sm(0, .8, s); y = -.95; g.rect(x - .55, y - .16, x + .9, y + .16, C["frame"], 1, .15, .02); [g.rect(x - .4 + .36 * k, y - .05, x - .15 + .36 * k, y + .05, C["inkd"], .85, 0, .02) for k in range(3)]


# ------------------------------------------------------------------ the log
def lines(g, t, on=1., only=None, x0=0., s=1., a=1.):
    """Six pages on a line like washing. The tints show where a line came from; the fourth page has the one line that a person wrote."""
    g.line([(x, 3.3 - .10 * math.cos(x * .4)) for x in np.linspace(-7.3, 7.3, 40)], C["cloth"], .05, a)
    for p in range(6):
        f = sm(0, .6, on * 1.8 - p * .16); th = .025 * math.sin(t * 1.1 + p * 1.3); x = -5.65 + 2.26 * p; y = 3.2; co, si = math.cos(th), math.sin(th)
        if f <= .01: continue
        P = lambda u, w: (x + u * co - w * si, y + u * si + w * co); dim = 1 if only is None or only == p else .35; q = lambda u0, w0, u1, w1, c, al=1., lamp=0.: g.poly([P(u0, w0), P(u1, w0), P(u1, w1), P(u0, w1)], c, al * f * a, lamp); q(-1.03, -5.55, 1.03, 0, C["paper"] * (.55 + .45 * dim), 1, .10 * dim); r = np.random.default_rng(p + 3); [q(e - .06, -.12, e + .06, .14, C["wood"] * 1.5) for e in (-.7, .7)]
        kinds = {0: [0] * 7 + [1] * 5 + [2] * 3, 1: [2, 1, 2, 2, 1, 2, 2, 2, 2, 1, 1, 1, 1, 1, 2], 2: [2, 2, 2, 1, 1, 2, 2, 2, 1, 1, 1, 1, 1, 2, 2], 3: [1, 1, 1, 1, 1, 3, 3, 1, 2, 2, 2, 1, 1, 1, 1], 4: [2, 2, 1, 1, 2, 1, 2, 2, 1, 1, 1, 1, 1, 1, 1], 5: [1, 2, 1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 1, 1, 1]}[p]
        for k, z in enumerate(kinds): w = r.uniform(.9, 1.7); q(-.85, -.42 - .335 * k - .07, -.85 + w, -.42 - .335 * k + .07, [C["slate"] * 1.15, C["inkd"], C["brown"], C["low"]][z], .95); z == 3 and q(-.93, -.42 - .335 * k - .15, .93, -.42 - .335 * k + .15, C["gold"], .55, .3)


# ------------------------------------------------------------------ the house
RNG = np.random.default_rng(11); PX, PY = 1.26, .67; TINT = RNG.uniform(.80, 1.06, (10, 10)); FROM = RNG.uniform(-1, 1, (10, 10, 3)); FLOOR = -4.15
TOP = [(-5.0 + 2.5 * k, 1.62) for k in range(5)]; MIDDLE = [(-5.2 + 2.08 * k, -.16) for k in range(6)]; LOW = [(-4.02, -2.55), (0., -2.55), (4.02, -2.55)]; SW, SH = 3.36, 1.89; PENCILS = [(-4.05, -1.74), (-4.05, -3.28), (4.05, -1.74), (4.05, -3.28)]; PW, PH = 4.1, 1.38; MW = 1.90
HOUSE = dict(cx=0., cy=0., z=1., build=1., lit=1., papered=6., left=0., right=0., hot=0., story=1., brush=0., pencil=0., exam=0., names=1., dim=0., card=0.)


def view_of(k): return LOW[k][0], LOW[k][1], 14.2222 / SW * .955


def sky(g, t):
    g.rect(-7.2, -4.1, 7.2, 4.1, NIGHT, 1, 0, 0); g.shade([(-7.2, -4.1), (7.2, -4.1), (7.2, 3.5), (-7.2, 3.5)], 0, -4.1, 0, 3.5, C["low"], .75, 0)
    for k in range(36): x, y = -7 + (k * 3.71) % 14.2, 3.9 - (k * 1.37) % 4.6; g.disc(x, y, .018 + .012 * (k % 3), C["warm"], .35 + .3 * math.sin(t * 1.3 + k), .3)


def lit(e, k, x, y, w, h, on, t, hot=0.):
    """A lit window with something going on inside."""
    e.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, mixc(C["room"], C["glow"], .25 + .65 * on + .1 * hot), 1, .75 * on + .5 * hot, .05); d = C["wood"] * .55; b = y - h / 2 + .10
    if on > .3:
        if k == 0: [e.rect(x - .72 + .33 * q, b, x - .50 + .33 * q, b + h * (.28 + .10 * q + .05 * math.sin(t * 2 + q)), d, 1, 0, .02) for q in range(5)]
        if k == 1: e.poly([(x - .55, b), (x + .55, b), (x + .45, b + .55), (x - .45, b + .55)], d, 1); e.disc(x, b + .80, .20, d, 1); e.line([(x + .35, b + .5), (x + .55, b + .95 + .05 * math.sin(t * 3))], d, .10)
        if k == 2: e.line([(x + (-.8 + .16 * q), y + .42 - .8 * (1 - math.exp(-q * .3))) for q in range(11)], d, .035); [e.disc(x + (-.8 + .27 * q), y + .42 - .8 * (1 - math.exp(-q * .5)), .06, d, 1) for q in range(5)]; e.disc(x + .80, y + .42 - .8 * (1 - math.exp(-3)), .09, C["ink"], 1, .8)
        if k == 3: e.poly([(x - .52, b), (x + .52, b), (x + .12, b + .55), (x + .12, b + .95), (x - .12, b + .95), (x - .12, b + .55)], d, 1); [e.disc(x + .16 * math.sin(q * 2.2), b + .15 + (t * .35 + q * .3) % .9, .05, C["low"], 1) for q in range(3)]
        if k == 4: e.rect(x - .75, b, x + .75, b + .10, d, 1, 0, 0); [e.rect(x - .7 + .24 * q, b + .1, x - .52 + .24 * q, b + .55 + .22 * ((q * 7) % 3) / 2, d * (1 + .25 * (q % 3)), 1, 0, .01) for q in range(6)]
    pane(e, x, y, w, h)


def pane(e, x, y, w, h, bars=True, a=1.):
    if bars: e.line([(x, y - h / 2), (x, y + h / 2)], C["frame"], .035, a); e.line([(x - w / 2, y), (x + w / 2, y)], C["frame"], .035, a)
    e.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["frame"], 0, 0, .05, C["seam"], .13, a); e.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["frame"], 0, 0, .05, C["frame"], .085, a)


def papered(e, x, y, w, h, t, k=0, named=1., a=1., marks=True):
    """A window with paper on the inside, a faint glow, and a printed label."""
    e.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["paper"] * .80, a, .22, .05); e.shade([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], x, y - h / 2, x, y + h / 2, C["glow"], .5 * a, 0)
    [e.line([(x + q * w, y - h / 2 + .05), (x + (q + .03) * w, y + h / 2 - .05)], C["wall"], .02, .5 * a) for q in (-.22, .21)]; pane(e, x, y, w, h, False, a)
    if named > .01: s = 1 + .08 * (1 - named); lw, lh = w * .47 * s, h * .285 * s; e.rect(x - lw, y - lh, x + lw, y + lh, C["frame"] * 1.03, named * a, .15, .05, C["seam"], .025, named * a); marks and [e.rect(x - lw * .65, y + .08 - .20 * q, x + lw * (.65 - .3 * q), y + .15 - .20 * q, C["inkd"], .75 * named * a, 0, .02) for q in range(2)]


def house(g, v, t, story=None, ox=0., oy=0.):
    e = Eye(g, v["cx"], v["cy"], v["z"], ox, oy); B = v["build"]
    e.rect(-9, -6, 9, FLOOR + .06, C["wood"] * .45, 1, 0, 0) if v["z"] >= .99 else None
    # the roof: three folded sheets
    f = sm(.72, 1, B)
    if f > .01:
        for k, (a, b, c) in enumerate((((-6.75, 2.5), (-3.3, 3.55), (-2.0, 2.5)), ((-3.0, 2.5), (0, 3.92), (3.0, 2.5)), ((2.0, 2.5), (3.3, 3.55), (6.75, 2.5)))): y = 2.2 * (1 - f); p = [(x, q + y) for x, q in (a, b, c)]; e.poly(p, C["wall"] * (.92 if k != 1 else 1.12), f, .05); e.poly([p[1], ((p[0][0] + p[2][0]) / 2, p[0][1]), p[2]], C["seam"], .45 * f)
    # a hundred pages
    for r in range(10):
        for c in range(10):
            q = sm(0, .22, B - (r * 10 + (c if r % 2 else 9 - c)) / 100 * .62) if B < 1 else 1.; x0, y0 = -6.3 + c * PX, FLOOR + r * PY
            if q <= .01 or not e.seen(x0, y0, x0 + PX, y0 + PY): continue
            col = C["wall"] * TINT[r, c]; br = v["brush"]
            if v["card"] > 0: col = col * (1 + .42 * float(np.clip(v["card"] * 66 - (r * 10 + c), 0, 1)) if r < 6 else 1 - .38 * v["card"])
            if br > 0: col = col * (1 + .55 * math.exp(-((x0 + PX / 2 - (-7 + 14 * br)) / 1.3) ** 2) * (r < 4))
            if q >= .999: e.rect(x0, y0, x0 + PX + .01, y0 + PY + .01, col, 1, .03, 0); e.line([(x0, y0), (x0 + PX, y0)], C["seam"], .022, .75); e.line([(x0, y0), (x0, y0 + PY)], C["seam"], .015, .5)
            else:
                dx, dy, tw = FROM[r, c]; m = 1 - q; cx, cy = x0 + PX / 2 + dx * 9 * m, y0 + PY / 2 + (5 + 3 * dy) * m; th = tw * 5 * m; co, si = math.cos(th), math.sin(th); h = abs(math.cos(3 * tw * m)) * .9 + .1; e.poly([(cx + a * PX / 2 * co - b * PY / 2 * h * si, cy + a * PX / 2 * si + b * PY / 2 * h * co) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], mixc(C["paper"], col, q), min(1, q * 4), .08)
    f = sm(.8, 1, B)
    if f <= .01: return
    for k, (x, y) in enumerate(TOP): on = float(np.clip(v["lit"] * 5 - k, 0, 1)); hot = v["hot"] * (k == 2) + v["exam"] * (k == 0); e.seen(x - 1, y - .7, x + 1, y + .7) and lit(e, k, x, y, 1.95, 1.18, on * (1 - .5 * v["dim"]), t, hot)
    for k, (x, y) in enumerate(MIDDLE):
        n = float(np.clip(v["papered"] - k, 0, 1)); e.seen(x - 1, y - .8, x + 1, y + .8) and papered(e, x, y, MW, 1.42, t, k, n, 1., v["names"] < .5)
    x, y = LOW[1]
    if v["story"] > .01 and e.seen(x - SW / 2, y - SH / 2, x + SW / 2, y + SH / 2):
        with e.clip(x - SW / 2, y - SH / 2, x + SW / 2, y + SH / 2): stage(Eye(g, 0, 0, v["z"] * SW / 14.2222, (x - v["cx"]) * v["z"] + ox, (y - v["cy"]) * v["z"] + oy), story or STAGE, t)
        pane(e, x, y, SW, SH, False)
    for k, name in ((0, "left"), (2, "right")):
        o = v[name]; x, y = LOW[k]
        if o <= .01 or not e.seen(x - SW, y - SH, x + SW, y + SH): continue
        gl = min(1, o * 2.5); op = sm(.4, 1, o); X0, X1, Y0, Y1 = x - SW / 2, x + SW / 2, y - SH / 2, y + SH / 2; e.rect(X0, Y0, X1, Y1, C["glow"], .55 * gl, .8 * gl, .05)
        if op > .01:
            with e.clip(x - SW / 2 * op, Y0, x + SW / 2 * op, Y1):
                E_ = Eye(g, 0, 0, v["z"] * SW / 14.2222, (x - v["cx"]) * v["z"] + ox, (y - v["cy"]) * v["z"] + oy)
                if k == 0: room(E_, ROOM | dict(strip=(t * .25) % 1, sign=1., click=max(0, math.sin(t * 2))), t)
                else: back(E_, t, .9); lines(E_, t)
            for s in (-1, 1): a, b = x + s * SW / 2 * op, x + s * (SW / 2 * op + .34 * op * (1 - .35 * op)); e.poly([(a, Y0), (b, Y0 - .10 * op), (b, Y1 + .10 * op), (a, Y1)], C["paper"], op, .15); e.line([(a, Y0), (a, Y1)], C["seam"], .03, op)
    if v["pencil"] > .01:
        for k, (x, y) in enumerate(PENCILS): f = float(np.clip(v["pencil"] - k, 0, 1)); f > .01 and e.rect(x - PW / 2, y - PH / 2, x + PW / 2, y + PH / 2, C["frame"], .55 * f, 0, .03); pencil(e, x, y, PW, PH, f)


def pencil(e, x, y, w, h, f, col=None):
    """A window frame that somebody draws by hand."""
    if f <= .01: return
    c = np.array([(-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2), (-w / 2, -h / 2), (-w / 2, h / 2)]); L = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; u = np.linspace(0, L[-1] * f, 60); p = np.column_stack([np.interp(u, L, c[:, 0]), np.interp(u, L, c[:, 1])]) + .012 * np.column_stack([np.sin(u * 9), np.cos(u * 7)]); e.line([(x + a, y + b) for a, b in p], C["inkd"] * .55 if col is None else col, .095, 1.); q = p[-1]
    if f < .999: e.line([(x + q[0], y + q[1]), (x + q[0] + .35, y + q[1] + .55)], C["gold"] * .9, .15)


class House(Canvas):
    base = HOUSE
    story_ = None
    def cam(self, cx, cy, z): return [self.to("cx", cx), self.to("cy", cy), self.to("z", z)]
    def draw(self, g, v, t): sky(g, t); house(g, v, t, self.story_)


def pin(m, canvas, x, y):
    """Words that stay on their place on the house while the camera moves."""
    z0 = [canvas["z"]]
    def go(q):
        z = canvas["z"]
        if abs(z - z0[0]) > 1e-6: q.scale(z / z0[0]); z0[0] = z
        q.move_to(A((x - canvas["cx"]) * z, (y - canvas["cy"]) * z))
    go(m); m.add_updater(go); return m


def note(rows, x, y, size=36, gap=.62, w=None, color="#2A2622", paper="#EFE2C4", weight="SEMIBOLD"):
    """Printed words on a slip of paper, centred."""
    g = VGroup(*[label(s, x, y + ((len(rows) - 1) / 2 - k) * gap - size * .0052, size, color, weight) for k, s in enumerate(rows)]); W = w or g.width + .7
    return VGroup(RoundedRectangle(width=W + .10, height=len(rows) * gap + .42, corner_radius=.08, stroke_width=0, fill_color="#000000", fill_opacity=.35).move_to([x + .06, y - .07, 0]), RoundedRectangle(width=W, height=len(rows) * gap + .36, corner_radius=.08, stroke_color="#8C6D49", stroke_width=2, fill_color=paper, fill_opacity=1).move_to([x, y, 0]), g).set_z_index(8)


def six(house):
    """The labels on the six papered windows."""
    return [pin(VGroup(*[label(s, 0, ((len(r) - 1) / 2 - i) * .29 * house["z"], 19.5 * house["z"], "#2A2622", "BOLD") for i, s in enumerate(r)]).set_z_index(7), house, x, y) for r, (x, y) in zip((["architecture"], ["model", "size"], ["hardware"], ["training", "compute"], ["dataset", "construction"], ["training", "method"]), MIDDLE)]


class Think(Canvas):
    """The machine, large, and what it thinks or says. say: the bubble is spoken, not thought."""
    base = dict(on=0., say=0., specs=0., tagged=0.)
    def draw(self, g, v, t):
        back(g, t, .8); lampshade(g, -4.6, 3.3, .8, t); s, a = v["say"], v["on"]; col = mixc(C["paper"], C["bot"], s)
        if a > .01:
            if s < .5: [g.disc(x, y + .04 * math.sin(t * 2.5 + x), r, col, a, .2) for x, y, r in ((-2.08, .55, .21), (-2.50, .40, .15), (-2.80, .28, .10))]
            else: g.poly([(-1.65, .75), (-1.65, -.05), (-2.90, .15)], col, a, .1)
            g.rect(-1.75, -1.75, 6.35, 2.85, col, a, .1, .28)
        bot(g, -4.6, -2.9, 1.65, t, v["specs"], 1., .6, None, s); frame(g)


class Log(Canvas):
    """The six pages. walk: a light goes from page to page. dim: they step back."""
    base = dict(on=1., walk=-1., dim=0.)
    def draw(self, g, v, t):
        back(g, t, 1.); lines(g, t, v["on"], None if v["walk"] < 0 else min(5, int(v["walk"])))
        if v["dim"] > .01: g.rect(-7.2, -4.1, 7.2, 4.1, C["dark"] * .6, .72 * v["dim"], 0, 0)
        frame(g)
