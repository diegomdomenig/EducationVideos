"""Pieces shared by the scenes of 1.7: word tiles, the suitcase, the packer, lamps, blame arrows and a layer of drifting light."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

NUM = json.loads((DATA / "suitcase.json").read_text()); WORDS = json.loads((DATA / "word_times.json").read_text()); NODE, SHELL, WIRE, SOFT = "#1B1F2B", "#2B3142", "#59617A", "#A7AEBD"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb())
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
EN, FR = "the ferret chases the dog".split(), "le furet chasse le chien".split()
LONG = "And there are thorny mechanical questions that must be resolved during that time, like how to balance the state's mandate of “adequate access” to licensed marijuana with its prohibitions on cannabis businesses within 1,000 feet of a school, park, playground or child care center.".split()

SPELL = {"zero": "0", "nought": "0", "one": "1", "three": "3", "four": "4", "thirteen": "13", "fifteen": "15", "thirty": "30", "ninety": "90%", "fifty": "50", "hundred": "100", "0.9": "0.9"}


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""

    def t(self, line, word=None, n=0, d=0.0):
        if word is None: return self.T[line] + d
        hits = [s for w, s in WORDS[self.sid][line] if w == word or w == SPELL.get(word)]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in WORDS[self.sid][line]]}")
        return self.T[line] + hits[n] + d

    def on(self, line, word=None, n=0, d=-.1): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *keep, t=.4):
        ms = [m for m in self.mobjects if m not in keep]
        for m in ms: m.clear_updaters()
        self.play(*[FadeOut(m) for m in ms], run_time=t)


# ---- tiles, pills, tags and arrows look as they do in 1.2 and 1.4
def tile(s, x=0., y=0., color=INK, size=30, h=.72, w=None, fill=NODE, text=None):
    t = label(s, x, y - .10 * size / 30, size, text or color) if s else VGroup(); w = w or (t.width + .44 * size / 30 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.18 * h, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, x, y, size=30, gap=.13, gold=(), h=.72, center=False, color=INK):
    g, x0 = VGroup(), x
    for s in ws: t = tile(s, 0, y, GOLD if s in gold else color, size, h); t.shift(RIGHT * (x - t.get_left()[0])); x = t.get_right()[0] + gap; g.add(t)
    return g.shift(RIGHT * (x0 - g.get_center()[0])) if center else g


def flow(ws, x, y, width, size=22, h=.5, gap=.09, row=.62, **k):
    """Tiles that fill several centred lines."""
    rows, line = [], VGroup()
    for s in ws:
        t = tile(s, 0, 0, size=size, h=h, **k)
        if len(line) and sum(q.width + gap for q in line) + t.width > width: rows.append(line); line = VGroup()
        line.add(t)
    rows.append(line); g = VGroup()
    for r, line in enumerate(rows):
        w = sum(q.width + gap for q in line) - gap; cx = x - w / 2
        for t in line: t.shift(A(cx - t.get_left()[0], y - r * row)); cx += t.width + gap; g.add(t)
    return g


def pill(s, at, color=INK, stroke=DIM, size=23):
    t = words(s, size, color, "SEMIBOLD"); return VGroup(RoundedRectangle(width=max(.78, t.width + .28), height=.44 * size / 23, corner_radius=.21, stroke_color=stroke, stroke_width=1.8, fill_color="#262B39", fill_opacity=1), t).move_to(at)


def tag(s, at, size=23):
    t = words(s, size, INK, "SEMIBOLD"); return VGroup(RoundedRectangle(width=t.width + .24, height=.42 * size / 23, corner_radius=.09, stroke_color=WRONG, stroke_width=2.4, fill_color="#1A1218", fill_opacity=1), t).move_to(at)


def note(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def blame(a, b, width=2.6):
    """A thin white arrow from a to b."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a)
    return VGroup(Line(a, b - u * .1, stroke_width=width, color="#FFFFFF"), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.1).rotate(np.arctan2(u[1], u[0]) - PI / 2).move_to(b - u * .05))


def grow(a, t=.5): return AnimationGroup(Create(a[0], rate_func=linear), Succession(Wait(t * .7), FadeIn(a[1], run_time=t * .3)), run_time=t)


def beam(*lines, t=.6, lag=0, color=INK):
    """Light running along wires: a bright core in a soft glow."""
    one = lambda l: AnimationGroup(*[ShowPassingFlash(l.copy().set_z_index(1).set_stroke(color, w, o), time_width=.6) for w, o in ((30, .06), (18, .16), (7, 1))])
    return LaggedStart(*[one(l) for l in lines], lag_ratio=lag, run_time=t)


def lamp(v, x, y, r=.2, rim=True, show=1.):
    """A number as light: dark at 0, bright at 1. Always the same four parts, so that a live one can be redrawn in place."""
    v = float(np.clip(v, 0, 1)); g = VGroup(*[Circle(r * k, stroke_width=0, fill_color=INK, fill_opacity=o * v * show).move_to([x, y, 0]) for k, o in ((2.3, .05), (1.8, .08), (1.4, .13))])
    return g.add(Circle(r, stroke_color=mix(WIRE, INK, .25 + .75 * v), stroke_width=2 if rim else 0, stroke_opacity=show, fill_color=mix("#1D212D", INK, v), fill_opacity=show).move_to([x, y, 0]))


def packer(x, y, r=.42):
    """The small network that repacks: one node with the bend of 1.2."""
    return VGroup(Circle(r, stroke_color=INK, stroke_width=2.8, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), polyline([[-.5, -.22], [0, -.22], [.46, .34]], GOLD, 4.5).scale(r * .95).move_to([x, y, 0])).set_z_index(3)


# ---- the suitcase
def case(x, y, vals, lid=1., w=3.0, h=1.05, r=None, edge=INK, dark=.0):
    """A hard-shelled case seen a little from above. (x, y) is the middle of the tray; vals are the lamps inside. lid: 1 open, 0 edge-on, -1 shut."""
    n = len(vals); top, bot = y + h / 2, y - h / 2; g = VGroup(); cr = min(.2, h * .18); rib = "#48506A"; up = max(lid, 0.)
    shell = lambda y0, y1, fill, sw=2.6: RoundedRectangle(width=w, height=max(.03, abs(y1 - y0)), corner_radius=min(cr, abs(y1 - y0) / 2.05 + .001), stroke_color=edge, stroke_width=sw, fill_color=fill, fill_opacity=1, sheen_direction=UP).move_to([x, (y0 + y1) / 2, 0])
    def corner(px, py, sx, sy, on=1.):          # a metal cap; (px, py) is the outer corner, sx and sy point inwards
        s = min(.2 * h, .085 * w); q = min(cr, s * .8); arc = [(q - q * np.sin(a), q - q * np.cos(a)) for a in np.linspace(PI / 2, 0, 7)]; back = [(s * np.cos(a), s * np.sin(a)) for a in np.linspace(0, PI / 2, 7)]
        return Polygon(*[A(px + sx * a, py + sy * b) for a, b in arc + back], stroke_color="#D5DBEA", stroke_width=1.2, stroke_opacity=on, fill_color=["#5D667F", "#B4BDD2"], fill_opacity=on, sheen_direction=UP)
    # a cool halo lifts the case off the background, and a shadow falls below it
    H0 = h * .82 * up; g.add(*[RoundedRectangle(width=w + 2 * p, height=h + H0 + 2 * p, corner_radius=cr + p, stroke_width=0, fill_color="#7E93CC", fill_opacity=o).move_to([x, y + H0 / 2, 0]) for p, o in ((h * .16, .025), (h * .10, .03), (h * .05, .04))])
    g.add(*[RoundedRectangle(width=w * q, height=h * .5, corner_radius=h * .2, stroke_width=0, fill_color="#000000", fill_opacity=o).move_to([x, bot - h * d, 0]) for q, d, o in ((1.0, -.12, .25), (.96, -.08, .3), (.9, -.05, .35))])
    g.add(RoundedRectangle(width=w * .24, height=h * .30, corner_radius=h * .1, stroke_color=edge, stroke_width=4.5, fill_opacity=0).move_to([x, bot - h * .07, 0]))        # handle, half hidden by the tray
    g.add(shell(bot, top, ["#1E2333", "#39425B"])); inner = RoundedRectangle(width=w - .2 * min(1, h), height=h * .74, corner_radius=cr * .7, stroke_color=rib, stroke_width=1.6, fill_color="#0D0F15", fill_opacity=1).move_to([x, y + h * .03, 0]); g.add(inner)
    # every part is always there, hidden when not needed, because Manim keeps drawing parts that are swapped for new ones during an animation
    if n:
        r = r or min(.36 * h * .74, (w - .5) / n * .38); xs = np.linspace(-1, 1, n) * ((w - .34) / 2 - r * 1.15) if n > 1 else [0]; seen = 1. if lid > -.98 else 0.
        for q, v in zip(xs, vals): g.add(lamp(v, x + q, y + h * .03, r, show=seen))
    H = h * .82 * max(lid, .03); back = VGroup(shell(top + .02, top + H, ["#2A3249", "#191D2A"]), RoundedRectangle(width=w * .92, height=max(.02, H * .72), corner_radius=min(cr * .7, H * .3), stroke_color=rib, stroke_width=1.4, fill_opacity=0).move_to([x, top + H / 2, 0]))
    pool = VGroup()          # every lamp throws a dome of light on the inside of the lid
    if n:
        half, step = w * .455, (xs[1] - xs[0]) if n > 1 else w * .5
        for q, v in zip(xs, vals):
            for k, o in ((1., .05), (.72, .07), (.45, .10)): a = np.linspace(0, PI, 15); pool.add(Polygon(*[A(x + np.clip(q + max(step * 1.25, r * 1.5) * k * np.cos(t), -half, half), top + .04 + H * .84 * k * np.sin(t)) for t in a], stroke_width=0, fill_color="#E9EEFF", fill_opacity=o * float(np.clip(v, 0, 1)) * up))
    F = h * max(-lid, .03); front = VGroup(shell(top - F, top, ["#232A3C", "#3D4762"]), *[Line([x + w * q, top - F * .12, 0], [x + w * q, top - F * .88, 0], stroke_width=3, color=rib) for q in (-.36, -.22, 0, .22, .36)]); latch = VGroup(*[RoundedRectangle(width=.05 * w, height=.13 * h, corner_radius=.02, stroke_width=0, fill_color=edge, fill_opacity=1).move_to([x + q * w, bot + .05 * h, 0]) for q in (-.29, .29)])
    if lid <= .02: back.set_opacity(0)
    if lid >= -.02: front.set_opacity(0)
    if lid >= -.9: latch.set_opacity(0)
    L, Rr = x - w / 2, x + w / 2; caps = VGroup(corner(L, bot, 1, 1), corner(Rr, bot, -1, 1), corner(L, top + H, 1, -1, float(ease(.35, .8, lid))), corner(Rr, top + H, -1, -1, float(ease(.35, .8, lid))), corner(L, top, 1, -1, float(ease(.5, 1., -lid))), corner(Rr, top, -1, -1, float(ease(.5, 1., -lid))))
    return g.add(back, pool, front, caps, latch)


class Case(VGroup):
    """A suitcase whose parts can be animated: c.to(x=..), c.to(lid=-1), c.vals = f(time) or numbers through c.glow(new)."""
    def __init__(self, x, y, vals, lid=1., w=3.0, h=1.05, **k):
        super().__init__(); self.k = dict(k); self.v = {a: ValueTracker(b) for a, b in dict(x=x, y=y, lid=lid, w=w, h=h, mix=0.).items()}; self.a = self.b = np.array(vals, float); self.live = None; self.last = None; self.fresh(); self.add_updater(lambda m, dt=0: m.fresh())

    def __getitem__(self, k): return self.v[k].get_value() if isinstance(k, str) else super().__getitem__(k)
    def now(self): q = self["mix"]; return self.live() if self.live else self.a * (1 - q) + self.b * q

    def fresh(self):
        z = self.now(); s = (*[round(self[k], 4) for k in ("x", "y", "lid", "w", "h")], tuple(np.round(z, 3)))
        if s != self.last: self.last = s; self.put(case(self["x"], self["y"], z, self["lid"], self["w"], self["h"], **self.k))
        return self

    def put(self, new):
        if not self.submobjects: self.add(*new); return
        for m, q in zip(self.get_family()[1:], new.get_family()[1:]):
            m.points = q.points
            for a in ("fill_rgbas", "stroke_rgbas", "background_stroke_rgbas", "stroke_width", "sheen_direction"): setattr(m, a, getattr(q, a)) if hasattr(q, a) else None

    def to(self, **k): return AnimationGroup(*[self.v[a].animate.set_value(b) for a, b in k.items()])
    def glow(self, new): self.a = self.now().copy(); self.b = np.array(new, float); self.v["mix"].set_value(0); return self.v["mix"].animate.set_value(1)
    def still(self): return case(self["x"], self["y"], self.now(), self["lid"], self["w"], self["h"], **self.k)


rng = np.random.default_rng
def some(n, seed): return rng(seed).beta(.7, .9, n)


# ---- drifting light, drawn as pixels so that thousands of sparks cost little
class Sparks(ImageMobject):
    """Sparks fly from a to b between t0 and t1 (scene time). make: list of (t0, t1, ax, ay, bx, by, bow, light, gold)."""
    def __init__(self, scene, rows):
        self.scene, self.R = scene, np.array(rows, float); self.H, self.W = config.pixel_height, config.pixel_width; super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=self.H); self.stretch_to_fit_height(config.frame_height).stretch_to_fit_width(config.frame_width)
        self.empty = True; self.add_updater(lambda m, dt=0: m.draw())

    def draw(self):
        now, R = self.scene.renderer.time, self.R; q = R[(R[:, 0] < now) & (R[:, 1] > now)]
        if not len(q):
            if not self.empty: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); self.empty = True
            return self
        self.empty = False; buf = np.zeros((self.H, self.W, 3), np.float32); px = self.H / config.frame_height; rad = max(1, int(round(self.H / 380)))
        for lag, f in ((0, 1.), (.02, .6), (.04, .35), (.06, .2)):
            u = np.clip((now - q[:, 0]) / (q[:, 1] - q[:, 0]) - lag, 0, 1); e = u * u * (3 - 2 * u); x = q[:, 2] + (q[:, 4] - q[:, 2]) * e + q[:, 6] * np.sin(PI * e); y = q[:, 3] + (q[:, 5] - q[:, 3]) * e ** 1.25; L = 1.7 * q[:, 7] * f * np.minimum(1, np.minimum(u * 8, (1 - u) * 8 + .3))
            cx, cy = self.W / 2 + x * px, self.H / 2 - y * px; i, j = np.floor(cx).astype(int), np.floor(cy).astype(int); col = np.where(q[:, 8:9] > .5, rgb(GOLD), rgb("#F4F6FF"))
            for a in range(-rad, rad + 2):
                for b in range(-rad, rad + 2):
                    X, Y = i + a, j + b; ok = (X >= 0) & (X < self.W) & (Y >= 0) & (Y < self.H); d = (X + .5 - cx) ** 2 + (Y + .5 - cy) ** 2; np.add.at(buf, (Y[ok], X[ok]), ((L * np.exp(-d / (.5 * rad * rad)))[:, None] * col).astype(np.float32)[ok])
        al = np.clip(buf.max(2), 0, 1); out = np.empty((self.H, self.W, 4), np.uint8); out[..., :3] = np.clip(buf / np.maximum(buf.max(2, keepdims=True), 1e-4), 0, 1) * 255; out[..., 3] = al * 255; self.pixel_array = out; return self


def melt(g, times, target, per=95, fly=.75, seed=1, gold=()):
    """Rows for Sparks: every tile of g turns into light at its own time and flies to target(k), a point."""
    r, rows = rng(seed), []
    for k, (m, t) in enumerate(zip(g, times)):
        c, w, h = m.get_center(), m.width, m.height
        for _ in range(per): b = target(k, r); s = t + r.uniform(0, .22); rows.append((s, s + fly * r.uniform(.8, 1.25), c[0] + w * r.uniform(-.5, .5), c[1] + h * r.uniform(-.5, .5), b[0] + r.normal(0, .06), b[1] + r.normal(0, .05), r.normal(0, .5), r.uniform(.35, 1.), float(k in gold)))
    return rows


def vanish(scene, g, times, fade=.22):
    """Tiles go out one by one at the given scene times."""
    left = list(zip(g, times))
    def step(m, dt=0):
        now = scene.renderer.time
        for q, t in left:
            if t - .12 <= now < t: q[0].set_fill(INK, float(ease(t - .12, t, now)) * .9)       # it lights up, then turns into sparks
            if t <= now <= t + fade + .3: q.set_opacity(float(1 - ease(t, t + fade, now)))
    g.add_updater(step); return g


def reverse(scene, g, gap=.16, t=1.5):
    """Five tiles change places in two swaps, inner pair then outer pair, one over and one under the middle."""
    x, goal, y = g.get_left()[0], {}, g[0][0].get_center()[1]
    for k in range(4, -1, -1): goal[k] = x + g[k].width / 2; x += g[k].width + gap
    def hop(k, s):
        a = g[k].get_center()[0]; return UpdateFromAlphaFunc(g[k], lambda m, q: m.shift(A(a + (goal[k] - a) * q - m[0].get_center()[0], y + s * .84 * np.sin(PI * q) ** .7 - m[0].get_center()[1])))
    scene.play(hop(1, 1), hop(3, -1), hop(2, 0), run_time=t * .45); scene.play(hop(0, 1), hop(4, -1), run_time=t * .55)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)
