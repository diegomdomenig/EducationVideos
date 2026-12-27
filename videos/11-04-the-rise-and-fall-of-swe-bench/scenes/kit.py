"""Pieces shared by the scenes of 11.4, painted on the Canvas and Pen of 4.4. Only words are Manim text.

    sky, tent, bunting, person        the fair at dusk
    Fair          the ticket booth: board, lamp, counter with the ticket roll. FairSigns are its labels and follow its camera
    tower         a strongman tower with a hundred bulbs, one for each percent. Towers stands two of them side by side
    planks        warm wood for everything that lies on a table
    sheet_, gear, crate, orb, stamp   papers, wheels, the box with the answers, a model, the maintainer's stamp
    field         any number of small lamps in a grid
Red marks faults and rejections only, gold what surprises. The booth's numbers come from experiments/booth.py, METR's from data/metr_figure_1.json.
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

C |= {k: rgb(v) for k, v in dict(violet="#2A1F3D", plum="#5A3350", orange="#E58B4B", peach="#F7C486", cream="#F3E4C3", amber="#E0A040", brass="#D9A441", wood="#7A5234", dwood="#4A3020", bark="#2C1C14", paper="#EFE2C6", ink2="#3A2A20", ground="#3B2532", bulb="#FFD98A", off="#6B4C3A", skin="#E7B98F", cloth="#8A6A72", leaf="#6E8A55").items()}
DARK, PAPERC, CREAM = "#2B1D16", "#EFE2C6", "#FFF3D6"
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * f
METR = json.loads((DATA / "metr_figure_1.json").read_text())


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.3):
        """The new picture comes over the old one, so that the screen is never dark."""
        self.swap(canvas, *ins, t=max(t, .4))


    def close(self, end, t=0.):
        """The last picture stays until the next scene cuts in, so that no dark gap opens between them."""
        self.until(end)
def _start(self): ENTER.append(self); self.fresh(); return self.v["level"].animate.set_value(1.)
Canvas.start = _start          # a scene's first picture is there at once


def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def on(s, x, y, size=36, color=DARK, weight="BOLD", left=False):
    """Dark words on paper or wood."""
    t = label(s, x, y, size, color, weight); return (t.shift(RIGHT * (x - t.get_left()[0])) if left else t).set_z_index(5)
def card(s, x, y, size=36, color=DARK, fill=PAPERC, edge="#8A6A48", tilt=0.):
    """Words on a slip of paper that fits them. Several lines: a list."""
    ls = [s] if isinstance(s, str) else s; gap = size * .0215; t = VGroup(*[label(q, x, y - .0049 * size + gap * ((len(ls) - 1) / 2 - k), size, color, "BOLD") for k, q in enumerate(ls)]); w, h = t.width + .5, gap * len(ls) + .16
    g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_width=0, fill_color="#000000", fill_opacity=.35).move_to([x + .07, y - .07, 0]), RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_color=edge, stroke_width=2.5, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).rotate(tilt).set_z_index(6); g.now = (" ".join(ls),); return g          # .now: overlap.py measures the whole card
def source(s, right=True, y=-3.72):
    t = words(s, 22, CREAM); p = RoundedRectangle(width=t.width + .26, height=.40, corner_radius=.06, stroke_width=0, fill_color="#1A1210", fill_opacity=.88); return VGroup(p, t.move_to(p)).move_to([6.98 if right else -6.98, y, 0], aligned_edge=RIGHT if right else LEFT).set_z_index(8)
def own(): return source("our own example", False)
def stick(m, canvas, x, y):
    """A label that rides on a painted picture whose camera moves."""
    m.may_overlap = True; m.z0 = 1.
    def go(q): z = canvas["cz"]; q.scale(z / q.z0); q.z0 = z; q.move_to(A((x - canvas["cx"]) * z, (y - canvas["cy"]) * z))
    m.add_updater(go); go(m); return m
def cam(g, v):
    """Everything painted afterwards is seen through the camera cx, cy, cz."""
    s0 = g.h / H_; z, cx, cy = v["cz"], v["cx"], v["cy"]; g.s = s0 * z; g.X = lambda x: (x - cx) * g.s + g.w / 2; g.Y = lambda y: g.h / 2 - (y - cy) * g.s
def view(m, x, y, z): return AnimationGroup(m.to("cx", x), m.to("cy", y), m.to("cz", z))
def uncam(g): g.s = g.h / H_; g.__dict__.pop("X", None); g.__dict__.pop("Y", None)
def two_signs(y=0):
    """What the two towers ask, on cards that leave room for their numbers."""
    return card(["passes", "the tests"], -2.3, 2.75, 32), card(["would a", "maintainer", "take it?"], .45, 2.45, 32)
def endcard(scene, title, end, at=(0, 0)):
    n = VGroup(label("Next", at[0], at[1] + 1.0, 36, CREAM), label(title, at[0], at[1] - .1, 60, INK, "BOLD")).set_z_index(9); scene.play(FadeIn(n), run_time=.4); scene.until(end - .4); scene.play(FadeOut(n), run_time=.35); scene.until(end)


# ------------------------------------------------------------------ the fair at dusk
def sky(g, t, night=0., horizon=-2.2):
    top, low = mixc(C["violet"], C["violet"] * .55, night), mixc(C["orange"], C["plum"], night); full = [(-20, -20), (20, -20), (20, 20), (-20, 20)]
    g.poly(full, low * .92); g.shade(full, 0, horizon, 0, 4.6, top, 0., 1.); g.shade(full, 0, horizon + .1, 0, horizon + 2.6, C["peach"], .55 * (1 - night), 0.)
    g.disc(2.1, horizon + .55, .85, C["peach"], .75 * (1 - night))
    r = np.random.default_rng(3)
    for k in range(7):
        x = (r.uniform(-9, 9) + t * (.05 + .02 * k)) % 20 - 10; y = r.uniform(.4, 3.4); w = r.uniform(1.4, 3.0)
        for q in range(4): g.poly([(x + (q - 1.5) * w * .3 + w * .5 * np.cos(u), y + .06 * math.sin(q * 2) + (.13 + .04 * (q % 2)) * np.sin(u)) for u in np.linspace(0, 6.28, 20)], mixc(C["peach"], C["plum"], .35 + .5 * night), .20)
    if night > .05: r = np.random.default_rng(8); n = 90; [g.disc(a, b, .016 + .012 * (k % 3), C["cream"], night * (.55 + .3 * math.sin(t * 2 + k))) for k, (a, b) in enumerate(zip(r.uniform(-7, 7, n), r.uniform(-.5, 4, n)))]
    for q, h, c in ((0, .75, .72), (1, .42, .5)): xs = np.linspace(-9, 9, 50); g.poly([(-9, -9)] + [(x, horizon - .1 + h * (.5 + .5 * math.sin(x * (.55 + .3 * q) + 2 * q + 1))) for x in xs] + [(9, -9)], mixc(C["plum"], C["violet"], .3 + .5 * night) * (c + .25))
    g.poly([(-20, horizon), (20, horizon), (20, -20), (-20, -20)], mixc(C["ground"], C["violet"] * .6, .6 * night)); g.shade([(-20, horizon), (20, horizon), (20, -9), (-20, -9)], 0, horizon, 0, horizon - 1.6, C["orange"], .28 * (1 - night), 0.)


def tent(g, x, y, s, t, a=1., glow=.4):
    """A striped tent, its foot at y, 4 s wide and about 4.4 s tall with the flag."""
    P = lambda u, v: (x + u * s, y + v * s); n = 10; c1, c2 = C["cream"] * .93, C["amber"]
    for k in range(n):
        u0, u1 = -1.75 + 3.5 * k / n, -1.75 + 3.5 * (k + 1) / n; sh = .62 + .38 * math.sin(math.pi * (k + .8) / n); c = (c1 if k % 2 else c2) * sh; g.poly([P(u0, 0), P(u1, 0), P(u1 * 1.05, 1.5), P(u0 * 1.05, 1.5)], c, a)
        r0, r1 = -2.1 + 4.2 * k / n, -2.1 + 4.2 * (k + 1) / n; g.poly([P(r0, 1.42), P(r1, 1.42), P(r1 * .42, 2.45), P(.06 * (2 * (k + 1) / n - 1), 3.6), P(.06 * (2 * k / n - 1), 3.6), P(r0 * .42, 2.45)], c, a)
        g.poly([P(r0 + (r1 - r0) * (.5 - .5 * math.cos(q)), 1.44 - .24 * math.sin(q)) for q in np.linspace(0, math.pi, 12)], (c2 if k % 2 else c1) * sh, a)
    g.poly([P(-.42, 0), P(.42, 0), P(.12, 1.25), P(-.12, 1.25)], C["bark"], a); g.poly([P(-.30, 0), P(.30, 0), P(.08, 1.0), P(-.08, 1.0)], C["bulb"], .75 * a * glow * 2, glow); g.line([P(0, 3.55), P(0, 4.1)], C["dwood"], .05 * s, a)
    w = [P(u, 4.05 + .05 * math.sin(6 * u - 5 * t)) for u in np.linspace(0, .7, 8)]; g.poly(w + [P(.7, 3.80 + .05 * math.sin(4.2 - 5 * t)), P(0, 3.72)], C["amber"], a, .1)


def bunting(g, x0, x1, y, t, n=13, sag=.45, s=.30, lamps=True):
    at = lambda f: (x0 + (x1 - x0) * f, y - sag * 4 * f * (1 - f) + .03 * math.sin(t * 1.7 + 6 * f)); g.line([at(f) for f in np.linspace(0, 1, 40)], C["dwood"], .03)
    for k in range(n):
        px, py = at((k + .5) / n); sw = .10 * math.sin(t * 2.3 + k * .9)
        if lamps and k % 2: g.disc(px, py - .10, .085, C["bulb"], 1, .9)
        else: g.poly([(px - s * .5, py), (px + s * .5, py), (px + sw * s * 2, py - s * 1.1)], (C["cream"], C["amber"], C["peach"])[k // 2 % 3], .95)


SHIRTS = [rgb(c) for c in ("#B9785A", "#8C6A86", "#D9A867", "#6F7F5E", "#C98F72", "#7A5A6E", "#E3C28E")]
def person(g, x, y, h, t, k=0, a=1., walk=0., ticket=0., arms=0., lit=.0):
    """A small figure seen from the front, feet at y."""
    c = SHIRTS[k % len(SHIRTS)]; b = .02 * h * math.sin(t * 2.1 + k * 1.9) + .03 * h * walk * abs(math.sin(t * 7 + k)); P = lambda u, v: (x + u * h, y + b + v * h); st = .07 * walk * math.sin(t * 7 + k)
    for s_ in (-1, 1): g.line([P(.06 * s_, .36), (x + (.07 + st * s_) * s_ * h, y)], C["ink2"], .095 * h, a)
    g.poly([P(-.15, .34), P(.15, .34), P(.17, .66), P(.10, .74), P(-.10, .74), P(-.17, .66)], c, a, .12 + lit)
    g.line([P(-.16, .66), P(-.21, .42 + .45 * arms)], c * .85, .07 * h, a); hx = P(.21, .42 + .24 * ticket + .45 * arms); g.line([P(.16, .66), hx], c * .85, .07 * h, a); g.disc(*P(0, .87), .115 * h, C["skin"], a, .1 + lit); g.poly([P(.118 * np.cos(q), .89 + .12 * np.sin(q)) for q in np.linspace(.15, 2.99, 14)], (C["bark"], C["wood"], C["dwood"])[k % 3], a)
    if ticket > .01: g.rect(hx[0] - .10 * h, hx[1] - .01 * h, hx[0] + .12 * h, hx[1] + .12 * h, C["amber"], a * ticket, .6, .02)


def bulb(g, x, y, r, on_, a=1., t=0., k=0):
    if on_ < .99: g.disc(x, y, r, C["off"], a); g.disc(x - .3 * r, y + .3 * r, .25 * r, C["peach"], .30 * a)
    if on_ > .01: f = on_ * (.93 + .07 * math.sin(t * 5 + k * 1.7)); g.disc(x, y, r * 1.02, C["bulb"], a * f, 1.0 * f); g.disc(x, y, r * .55, C["hot"], a * f)


def lampbulb(g, x, y, r, on_, a=1.):
    """The plain white lamp that lights when the tests pass."""
    g.rect(x - .42 * r, y - 1.55 * r, x + .42 * r, y - .8 * r, C["brass"] * .8, a, 0, .05); g.disc(x, y, r, mixc(C["off"] * 1.1, C["hot"], on_), a, 1.6 * on_); g.disc(x, y, r, C["cream"], .8 * a, 0, .06 * r); g.disc(x - .35 * r, y + .38 * r, .16 * r, C["ink"], .55 * a)
    if on_ > .02:
        for q in range(12): u = q * math.pi / 6 + .2; g.line([(x + 1.35 * r * math.cos(u), y + 1.35 * r * math.sin(u)), (x + 1.8 * r * math.cos(u), y + 1.8 * r * math.sin(u))], C["bulb"], .09 * r, .8 * on_ * a, .8)


# ------------------------------------------------------------------ the ticket booth
def wood(g, x0, y0, x1, y1, n, col, a=1., upright=False, seed=0):
    r = np.random.default_rng(seed); g.rect(x0, y0, x1, y1, col * .7, a, 0, .03)
    for k in range(n):
        c = col * r.uniform(.86, 1.10); d = (x1 - x0 if upright else y1 - y0) / n; b = (x0 + k * d + .012, y0, x0 + (k + 1) * d - .012, y1) if upright else (x0, y0 + k * d + .012, x1, y0 + (k + 1) * d - .012); g.rect(*b, c, a, 0, .02)
        for q in range(2): f = r.uniform(.2, .8); g.line([(b[0] + f * d, b[1] + .05), (b[0] + (f + .03) * d, b[3] - .05)] if upright else [(b[0] + .05, b[1] + f * d), (b[2] - .05, b[1] + (f + .03) * d)], col * .62, .012, .5 * a)


def roll(g, x, y, r, t, turn=0.):
    """A roll of tickets seen from the side, with its strip hanging down."""
    g.disc(x, y, r, C["amber"], 1, .12); g.disc(x, y, r, C["dwood"], 1, 0, .03)
    for q in (.82, .64, .46): g.disc(x, y, r * q, C["wood"], .75, 0, .02)
    g.disc(x, y, r * .26, C["bark"]); u = turn * 2; g.line([(x, y), (x + .24 * r * math.cos(u), y + .24 * r * math.sin(u))], C["cream"], .03)
    n = 3; off = (turn * 1.0) % 1
    for k in range(n): yy = y - (k + off) * .30; g.rect(x + r - .12, yy - .29, x + r + .20, yy, C["amber"] * (1.05 if k % 2 else .95), 1, .1, .02, C["dwood"], .015, .8)


class Fair(Canvas):
    """The booth. lamp: tests pass. gauge: the test is clamped to the board. queue: how far the queue has come; gold: light on the ticket counter; fold: a cloth over the board; sell: tickets that have gone out; seller: its keeper is there."""
    base = dict(cx=0., cy=0., cz=1., lamp=0., gauge=0., jam=0., queue=0., gold=0., sell=0., night=0., family=0., slip=1., shake=0.)
    BOARD = (-5.0, .72, 1.1, 2.62); NUM = (-1.95, 1.02); COUNT = (3.98, -.80)
    def draw(self, g, v, t):
        cam(g, v); sky(g, t, v["night"]); tent(g, 5.0, -2.3, 1.28, t, 1., .4 + .3 * v["night"]); bunting(g, -8.5, 8.5, 4.1, t, 17, .55)
        x0, x1 = -5.7, 1.8; dx = .03 * v["shake"] * math.sin(t * 60)
        wood(g, x0, -4.6, x1, 2.9, 12, C["wood"], 1., True, 2)                                  # the body
        g.rect(-5.15, -1.55, 1.05, .42, C["orange"] * .72, 1, 0, .05, C["dwood"], .06); g.shade([(-5.15, -1.55), (1.05, -1.55), (1.05, .42), (-5.15, .42)], 0, .42, 0, -1.55, C["peach"], .75, .10)
        for k, x in enumerate((-4.7, -4.25, -3.75, -.45, .05, .6)): g.line([(x, .42), (x, .20)], C["dwood"], .02); g.rect(x - .19, -.42 - .08 * (k % 2), x + .19, .20, (C["cream"], C["amber"], C["paper"])[k % 3], 1, 0, .03); g.disc(x, -.08, .10, C["plum"], .7)
        person(g, -2.05, -2.45, 2.62, t, 2, 1., 0, 0); wood(g, x0, -4.6, x1, -1.55, 12, C["wood"], 1., True, 2)          # the lit window with its keeper
        for k in range(12): u0, u1 = x0 - .35 + (x1 - x0 + .7) * k / 12, x0 - .35 + (x1 - x0 + .7) * (k + 1) / 12; c = (C["cream"] * .95 if k % 2 else C["amber"]); g.poly([(u0, 2.78), (u1, 2.78), (u1 * .96 - .08, 3.32), (u0 * .96 - .08, 3.32)], c); g.poly([(u0 + (u1 - u0) * (.5 - .5 * math.cos(q)), 2.80 - .17 * math.sin(q)) for q in np.linspace(0, math.pi, 10)], c * .85)
        lampbulb(g, -2.0, 3.62, .23, v["lamp"])
        bx0, by0, bx1, by1 = self.BOARD; g.rect(bx0 + dx, by0, bx1 + dx, by1, C["bark"], 1, 0, .08, C["brass"], .06); g.rect(bx0 + 1.75 + dx, by0 + .16, bx0 + 4.35 + dx, by0 + 1.30, C["cream"], 1, .22, .06); g.line([(bx0 + 1.75 + dx, by0 + .73), (bx0 + 4.35 + dx, by0 + .73)], C["dwood"], .018, .5)
        if v["gauge"] > .01:          # a brass clamp around the number
            q = v["gauge"]; off = (1 - q) * 5 + .35 * v["jam"]; yy = by0 + .06 - off; g.line([(bx0 + 1.45, yy + 1.34), (bx0 + 1.45, yy), (bx0 + 4.65, yy), (bx0 + 4.65, yy + 1.34)], C["brass"], .13, min(1, 3 * q), .3)
        wood(g, x0 - .25, -1.86, 5.85, -1.52, 2, C["wood"] * 1.25, 1., False, 5); wood(g, 1.85, -4.6, 5.65, -1.86, 6, C["wood"] * .85, 1., True, 6)          # the counter runs on to the right
        roll(g, 1.55, -.98, .52, t, v["sell"]); cx, cy = self.COUNT; f = v["gold"]; g.rect(cx - 1.66, cy - .72, cx + 1.66, cy + .75, C["bark"], 1, .0, .08, mixc(C["brass"], C["gold"], f), .06 + .05 * f); g.rect(cx - 1.54, cy - .60, cx + 1.54, cy + .63, mixc(C["cream"], C["gold"], f), 1, .25 + .6 * f, .05)
        if v["queue"] > .01:
            for k in range(6): x = 2.45 + .92 * k + (1 - v["queue"]) * 8; person(g, x, -3.85 - .08 * (k % 2), 1.75 - .12 * (k % 3), t, k + 1, 1., 1 - sm(.8, 1, v["queue"]), 1. if k < v["sell"] else 0.)
        if v["family"] > .01:
            for k, h in enumerate((2.0, 1.85, 1.35, 1.1, .85)): person(g, 3.0 + .78 * k + (1 - v["family"]) * 7, -3.8, h, t, k + 2, 1., 1 - v["family"], sm(.95, 1, v["family"]), 0, .1)
        uncam(g)


def signs(m, number="-3", sold="103", words_="SEATS LEFT"):
    """The board's words, its number, and the counter's two lines."""
    bx0, by0, bx1, by1 = Fair.BOARD; cx, cy = Fair.COUNT; num = lambda s: stick(label(s.replace("-", "\u2212"), -1.95, by0 + .33, 88, DARK, "BOLD").set_z_index(4), m, -1.95, by0 + .73)
    return dict(head=stick(label(words_, 0, 0, 40, CREAM, "BOLD").set_z_index(4), m, -1.95, by1 - .29), num=num(number), seats=stick(label("seats 100", 0, 0, 38, DARK, "BOLD").set_z_index(4), m, cx, cy + .33), sold=stick(label(f"sold {sold}", 0, 0, 47, DARK, "BOLD").set_z_index(4), m, cx, cy - .22)), num, (lambda s: stick(label(f"sold {s}", 0, 0, 47, DARK, "BOLD").set_z_index(4), m, cx, cy - .22))


# ------------------------------------------------------------------ the strongman tower
BASE, TOP = -3.45, 2.75
def spot(x, k, w=1.0):
    """Where bulb number k (from 0) hangs: rows of four, from the bottom up."""
    r, c = divmod(k, 4); return x + (c - 1.5) * .36 * w, BASE + .13 + r * (TOP - BASE - .2) / 24.6
def height(p): return BASE + .13 + (p / 4 - .5) * (TOP - BASE - .2) / 24.6


def tower(g, x, lit, t, cloth=0., ring=0., a=1., flick=0., hatch_=0, mark=0., red=0., col=None):
    """A hundred warm bulbs, one per percent, with a bell on top. cloth 1: covered, 0: free. flick: the bulbs look painted on. ring: the bell swings."""
    w = .92; wood(g, x - w, BASE - .35, x + w, TOP + .1, 6, C["dwood"] * 1.15, a, True, int(abs(x) * 7)); [g.rect(x + s * w - .09, BASE - .5, x + s * w + .09, TOP + .25, C["amber"] * .95, a, .05, .03) for s in (-1, 1)]; g.poly([(x - 1.45, -4.2), (x + 1.45, -4.2), (x + 1.1, BASE - .3), (x - 1.1, BASE - .3)], C["wood"], a); g.line([(x - 1.1, BASE - .3), (x + 1.1, BASE - .3)], C["brass"], .08, a)
    for k in range(100):
        bx, by = spot(x, k); f = float(np.clip(lit - k, 0, 1))
        if flick > 0 and f > 0: f *= 1 - flick * (.5 + .5 * math.sin(t * 13 + k * 2.4)) * .8
        bulb(g, bx, by, .108, f, a, t, k)
    sw = ring * .5 * math.sin(t * 16); by = TOP + .62; P = lambda u, q: (x + u * math.cos(sw) - (q - .42) * math.sin(sw), by + .42 + u * math.sin(sw) + (q - .42) * math.cos(sw)); g.line([(x - w, TOP + .25), (x - w, by + .5), (x + w, by + .5), (x + w, TOP + .25)], C["amber"] * .95, .13, a)
    bell = [P(.09, .42), P(.24, .34), P(.30, .10), P(.42, -.10), P(.46, -.18), P(-.46, -.18), P(-.42, -.10), P(-.30, .10), P(-.24, .34), P(-.09, .42)]; g.poly(bell, mixc(C["brass"], C["gold"], min(1, ring)), a, .25 + 1.2 * ring); g.line([P(-.16, .24), P(-.22, .02)], C["cream"], .05, .8 * a); g.disc(*P(0, -.24), .09, C["dwood"], a)
    if ring > .05:
        for q in range(9): u = math.pi * (q / 8); g.line([(x + .95 * math.cos(u) * .75, by + .1 + .5 * math.sin(u)), (x + 1.35 * math.cos(u), by + .1 + .75 * math.sin(u))], C["gold"], .05, ring * (.5 + .5 * math.sin(t * 16)), .8)
    if cloth > .005:          # a heavy cloth, sliding down
        y1 = by + .75 - (1 - cloth) * 8.4; xs = np.linspace(-1, 1, 25); foot = -4.1
        if y1 > foot:
            topw = .55 + .6 * (1 - cloth); pts = [(x + u * topw, y1 - .30 * u * u + .03 * math.sin(9 * u)) for u in xs]; low = [(x + u * 1.42 + .05 * math.sin(t * 1.2 + 3 * u), foot + .10 * math.sin(u * 14)) for u in xs[::-1]]; g.poly(pts + low, C["cloth"], a)
            for k in range(9): u = -1 + 2 * (k + .5) / 9; g.line([(x + u * topw * .9, y1 - .35), (x + u * 1.15 + .04 * math.sin(t * 1.2 + k), (y1 + foot) / 2), (x + u * 1.38 + .05 * math.sin(t * 1.2 + 3 * u), foot + .1)], C["cloth"] * (.62 if k % 2 else 1.25), .10, .55 * a)


class Towers(Canvas):
    """The shot to remember. l, r: percent on the left and right. xl, xr: where they stand. line: a dashed mark at a perfect programmer's 84. out: bulbs that go out on the left, from the top."""
    base = dict(l=0., r=0., cloth=1., ring=0., flick=0., line=0., night=0., xl=-4.9, xr=4.9, right=1., wire=0., left=1., cx=0., cy=0., cz=1.)
    def draw(self, g, v, t):
        cam(g, v); sky(g, t, v["night"]); tent(g, 0, -2.3, .62, t, 1., .4 + .3 * v["night"]); tent(g, -1.9, -2.25, .36, t, 1., .3); tent(g, 1.75, -2.25, .40, t + 1, 1., .3); bunting(g, v["xl"] + .9 if v["left"] > .5 else -8, v["xr"] - .9 if v["right"] > .5 else 8, 3.55, t, 13, .35, .24)
        if v["left"] > .01: tower(g, v["xl"], v["l"], t, 0., v["ring"], v["left"], v["flick"])
        if v["right"] > .01: tower(g, v["xr"], v["r"], t, v["cloth"], 0., v["right"])
        if v["line"] > .01: y = height(84) + .13; x = v["xl"]; g.line([(x - 1.2, y), (x - 1.2 + 4.3 * v["line"], y)], C["gold"], .06, 1, .7, dash=[.2, .16])
        if v["wire"] > .01:
            pts = [(v["xl"] + 1.0 + .5 * math.sin(f * 7) * (1 - f), -3.7 + 7.3 * f) for f in np.linspace(0, 1, 40)]; g.line(pts[:max(2, int(40 * v["wire"]))], C["bark"], .11, 1); g.line(pts[:max(2, int(40 * v["wire"]))], C["gold"], .035, 1, .5)
        uncam(g)
    def tall(self, side="l"): return height(max(4, self[side]))


def score(m, side, dx, size=74, color=CREAM):
    """The tower's number, riding up beside its highest bulb."""
    g = VGroup().set_z_index(7); last = [None]
    def paint(q):
        s = f"{m[side] + 1e-6:.0f}"; z = m["cz"]; at = ((m["x" + side] - m["cx"]) * z + dx, min(max((m.tall(side) - m["cy"]) * z, -2.9), 2.6))
        if last[0] != (s, at): last[0] = (s, at); k = label(s, 0, 0, size, color, "BOLD"); k.move_to(A(*at)); b = RoundedRectangle(width=k.width + .3, height=k.height + .26, corner_radius=.1, stroke_width=0, fill_color="#1A1210", fill_opacity=.80).move_to(k); q.become(VGroup(b, k)); q.set_z_index(7); q.now = ("score " + s,)
    g.add_updater(paint); paint(g); return g


# ------------------------------------------------------------------ things on a wooden table
def planks(g, t=0., dark=1., seed=1, warm=1.):
    """Warm wood from edge to edge, with lamplight in the middle."""
    r = np.random.default_rng(seed); n = 9; g.poly([(-8, -5), (8, -5), (8, 5), (-8, 5)], C["dwood"] * .9 * dark)
    for k in range(n):
        y0 = -4.05 + k * .9; c = C["dwood"] * r.uniform(.95, 1.2) * dark; g.rect(-7.3, y0 + .015, 7.3, y0 + .885, c, 1, 0, .01)
        for q in range(4): f = r.uniform(.1, .9); xs = np.linspace(-7.3, 7.3, 24); g.line([(x, y0 + .9 * f + .03 * math.sin(x * .8 + q + k)) for x in xs], C["bark"], .014, .5)
    for q in range(8): g.poly([(7.6 * (1 - .1 * q) * np.cos(u), 4.4 * (1 - .1 * q) * np.sin(u)) for u in np.linspace(0, 6.28, 40)], C["orange"], .028 * warm)


def sheet_(g, x, y, w, h, rot=0., lines=7, seed=0, a=1., col=None, stain=0., lamp=.03, bars=None):
    """A sheet of paper with grey writing, turned by rot."""
    co, si = math.cos(rot), math.sin(rot); P = lambda u, q: (x + u * w * co - q * h * si, y + u * w * si + q * h * co); col = C["paper"] if col is None else col; r = np.random.default_rng(seed)
    box = [(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)]; g.poly([(p[0] + .05, p[1] - .06) for p in (P(*b) for b in box)], C["bark"], .5 * a); g.poly([P(*b) for b in box], col, a, lamp)
    if stain: g.disc(*P(.2, -.2), .2 * min(w, h), C["wood"], .35 * a, 0, .035)
    for k in range(lines): q = .38 - .76 * k / max(1, lines - 1); e = r.uniform(.05, .38); g.line([P(-.4, q), P(e if k else -.05, q)], C["ink2"], min(.05, .28 * h / (lines + 2)) * (1.5 if k == 0 else 1), .62 * a)


def gear(g, x, y, r, n, rot, col, a=1., lamp=0.):
    pts = []
    for k in range(n):
        for f, q in ((-.30, .86), (-.18, 1.05), (.18, 1.05), (.30, .86)): u = rot + 2 * math.pi * (k + f) / n; pts.append((x + r * q * math.cos(u), y + r * q * math.sin(u)))
    g.poly([(p[0] + .05, p[1] - .06) for p in pts], C["bark"], .5 * a); g.poly(pts, col, a, lamp); g.disc(x, y, .62 * r, col * .72, a); [g.disc(x + .40 * r * math.cos(rot + q * 2.094), y + .40 * r * math.sin(rot + q * 2.094), .13 * r, C["bark"], .85 * a) for q in range(3)]; g.disc(x, y, .16 * r, C["brass"], a)


def beetle(g, x, y, s, t, a=1.):
    for k in range(3):
        for q in (-1, 1): g.line([(x + (k - 1) * .22 * s, y), (x + (k - 1) * .30 * s + .04 * s * math.sin(t * 18 + k), y + q * .42 * s)], C["bark"], .05 * s, a)
    g.poly([(x + .40 * s * np.cos(u), y + .27 * s * np.sin(u)) for u in np.linspace(0, 6.28, 24)], C["red"] * .9, a, .3); g.line([(x - .38 * s, y), (x + .30 * s, y)], C["bark"], .04 * s, a); g.disc(x + .40 * s, y, .14 * s, C["bark"], a)


def brass(g, x, y, w, h, a=1., lamp=.2, lit=None):
    """The test: a brass plate with four screws and a small lamp."""
    g.rect(x - w / 2 + .06, y - h / 2 - .07, x + w / 2 + .06, y + h / 2 - .07, C["bark"], .5 * a, 0, .12); g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["brass"], a, lamp, .12, C["dwood"], .03, a); g.shade([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], 0, y, 0, y + h / 2, C["cream"], 0, .35 * a)
    for sx in (-1, 1):
        for sy in (-1, 1): g.disc(x + sx * (w / 2 - .17), y + sy * (h / 2 - .17), .06, C["dwood"], a)
    if lit is not None: bulb(g, x + w / 2 - .42, y + h / 2 - .42, .16, lit, a)


def crate(g, x, y, w, h, turn=0., a=1., glow=0.):
    """The closed box. turn from 0 (front, wood) to 1 (back, glass, with the answer behind it)."""
    c = math.cos(math.pi * turn); half = max(abs(c), .04) * w / 2; back = c < 0; d = .5 * math.sin(math.pi * turn) * w / 2
    if d > .02: g.rect(x - half - d * .0 - .02, y - h / 2, x + half + d, y + h / 2, C["dwood"], a, 0, .03)
    if not back:
        wood(g, x - half, y - h / 2, x + half, y + h / 2, 5, C["wood"] * 1.15, a, False, 4); [g.rect(x + s * (half - .12) - .11 * abs(c), y - h / 2, x + s * (half - .12) + .11 * abs(c), y + h / 2, C["wood"] * .8, a, 0, .02) for s in (-1, 1)]; g.rect(x - .32 * abs(c), y + h / 2 - .75, x + .32 * abs(c), y + h / 2 - .15, C["brass"], a, .15, .05); g.disc(x, y + h / 2 - .40, .09 * abs(c), C["bark"], a); g.poly([(x - .05 * abs(c), y + h / 2 - .42), (x + .05 * abs(c), y + h / 2 - .42), (x + .08 * abs(c), y + h / 2 - .64), (x - .08 * abs(c), y + h / 2 - .64)], C["bark"], a)
    else:
        g.rect(x - half, y - h / 2, x + half, y + h / 2, C["bark"], a, 0, .04, C["wood"] * 1.1, .16, a); e = half - .3
        if e > .1: sheet_(g, x, y, 2 * e * .86, h * .78, 0, 9, 5, a, C["paper"], 0, .5 + glow); g.poly([(x - e, y + h * .40), (x - e * .4, y + h * .40), (x - e * .75, y - h * .40), (x - e, y - h * .40)], C["ink"], .16 * a)


def orb(g, x, y, r, t, a=1., lit=.5, k=0):
    """A model: a glass ball with warm light moving inside."""
    g.disc(x, y, r, C["plum"] * .75, a, .1); g.disc(x, y, r, C["peach"], .85 * a, .2, .05 * r + .02)
    n = 26; q = np.arange(n); u = q * 2.4 + t * (.3 + .1 * (q % 3)) + k; d = r * .78 * np.sqrt((q + .5) / n); g.dots(x + d * np.cos(u), y + d * np.sin(u) * .9, C["bulb"], a * (.35 + .65 * lit) * (.6 + .4 * np.sin(t * 3 + q)), 4.5, .7); g.disc(x - .38 * r, y + .45 * r, .13 * r, C["ink"], .7 * a)


def stamp(g, x, y, s=1., a=1.):
    """The maintainer's hand and sleeve, holding a stamp whose face is at y."""
    g.rect(x - .55 * s, y, x + .55 * s, y + .22 * s, C["dwood"], a, 0, .04); g.rect(x - .16 * s, y + .2 * s, x + .16 * s, y + .8 * s, C["wood"] * 1.2, a, 0, .05); g.disc(x, y + .85 * s, .25 * s, C["wood"] * 1.2, a)
    g.line([(x + .45 * s, y + 1.05 * s), (x + 3.4 * s, y + 3.2 * s)], C["leaf"], 1.0 * s, a); g.line([(x + .75 * s, y + 1.28 * s), (x + 1.0 * s, y + 1.46 * s)], C["cream"], .95 * s, a); g.disc(x + .32 * s, y + .92 * s, .42 * s, C["skin"], a, .05)
    for q in range(3): g.line([(x + .30 * s, y + (.68 + .22 * q) * s), (x - .24 * s, y + (.62 + .22 * q) * s)], C["skin"] * (.94 + .03 * q), .19 * s, a)


def place(n, cols, x0=-6.5, x1=6.5, y0=-3.0, y1=3.2):
    """Centres of n lamps in rows, from the top left."""
    rows = int(math.ceil(n / cols)); k = np.arange(n); return x0 + (k % cols + .5) * (x1 - x0) / cols, y1 - (k // cols + .5) * (y1 - y0) / rows


def lamps(g, x, y, r, lit, t, a=1.):
    """Many small lamps: lit is one number per lamp."""
    for k in range(len(x)):
        f = float(lit[k]); aa = float(a if np.isscalar(a) else a[k])
        if aa < .02: continue
        rr = float(r if np.isscalar(r) else r[k]); g.disc(x[k], y[k], rr, mixc(C["off"] * 1.55, C["bulb"], f), aa, .9 * f)
        if f < .5: g.disc(x[k] - .3 * rr, y[k] + .3 * rr, .26 * rr, C["peach"], .35 * aa)
        else: g.disc(x[k], y[k], rr * .5, C["hot"], aa * f)


def hatched(g, x, y, r, a=1., grow=1.):
    """A red hatched rim: something is wrong with this problem."""
    if a < .02: return
    n = 12
    for k in range(n): u = 2 * math.pi * k / n; g.line([(x + r * 1.02 * math.cos(u), y + r * 1.02 * math.sin(u)), (x + r * (1.02 + .42 * grow) * math.cos(u + .30), y + r * (1.02 + .42 * grow) * math.sin(u + .30))], C["red"], r * .19, a, .3)
    g.disc(x, y, r * 1.05, C["red"], a, .2, r * .13)
