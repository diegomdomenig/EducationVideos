"""Pieces shared by the scenes of 2.12: the referee's sentence, the famous diagram as glass, the old and the new translator as strips of words, the ruler and the red pen.
Suitcase, packer and light come from 1.7, the beams from 1.8, the river from 2.5 and the building from 2.1, so that they are the same as there."""
import json, pathlib, re, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; VIDEOS = HERE.parents[1]; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]; sys.path.append(str(VIDEOS / "02-01-the-whole-machine" / "scenes"))


def borrow(video, names):
    """Take helpers from another video's kit. Its data files don't travel with this video, and nothing here needs them."""
    f = VIDEOS / video / "scenes" / "kit.py"; k = types.ModuleType("kit" + video[:5].replace("-", "")); k.__file__ = str(f); code = re.sub(r'json\.loads\(\(DATA / "\w+\.json"\)\.read_text\(\)\)', "{}", f.read_text()); code = re.sub(r'np\.load\(DATA / "\w+\.npz"\)', "{}", code)
    exec(compile(code, k.__name__, "exec"), k.__dict__); globals().update({n: getattr(k, n) for n in names.split()})


borrow("02-05-the-residual-stream", "River Pixels bend plus plate tile left_of tag nudge lift mixc ease floor VoiceScene")
borrow("01-07-the-suitcase-problem", "Case packer beam some")
from style import *
from machine import Machine, XS, G0, ROOF
HEARD = json.loads((DATA / "word_times.json").read_text()); PAPERS = json.loads((DATA / "papers.json").read_text())
SOFT, NODE, BLUE, EDGE, FOAM, SLATE, QUERY, KEY, VALUE = "#A7AEBD", "#1B1F2B", "#3B82F6", "#59617A", "#B9D7FF", "#5A6273", "#FF9F43", "#1FA59A", "#C39BFF"; A = lambda x, y: np.array([x, y, 0.])
clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())


class Talk(VoiceScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def close(self, end, t=.3): self.until(end - t - .05); self.clear_but(t=t); print("animations:", self.renderer.num_plays)


def endcard(scene, title, end, size=54):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, size, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.4)


def shaft(a, b, wa, wb, light, color=GOLD, soft=3):
    """1.8's beam from a to b (01-08-looking-back): wa wide at its source and wb wide where it lands."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / (np.linalg.norm(b - a) + 1e-9); n = np.array([-u[1], u[0], 0.]); g = VGroup()
    for k in range(soft): f = 1 - .3 * k; g.add(Polygon(a + n * wa * f / 2, b + n * wb * f / 2, b - n * wb * f / 2, a - n * wa * f / 2, stroke_width=0, fill_color=color, fill_opacity=float(light) / soft))
    return g


def cases(x, y, w=1.2, h=.42, seed=3, n=5, **k): return Case(x, y, some(n, seed), 1., w, h, **k)
def dim(m, o=.3):
    """Lower the light of a drawing without filling what has no filling. Undo with Restore(m)."""
    m.save_state(); m.generate_target(); [(q.set_stroke(opacity=q.get_stroke_opacity() * o, family=False), q.set_fill(opacity=q.get_fill_opacity() * o, family=False)) for q in m.target.get_family() if len(q.points)]; return MoveToTarget(m)
def swap(old, new, **k): return AnimationGroup(FadeOut(old), FadeIn(new), **k)
def front(m, z): [q.set_z_index(z) for q in m.get_family()]; return m


# ---- the referee's sentence on a lit sheet
LINES = ["While none of the underlying techniques here are", "strikingly novel in themselves, the combination of", "them and the details necessary for getting it to", ("work", "as well as LSTMs", "is a major achievement.")]
class Review(VGroup):
    """.lines, .bar and .under (the four words), .mark(line, text) for a marker stroke behind some words."""
    def __init__(self, y=0., size=37, gap=.78, h=5.4, w=13.0, z=0):
        super().__init__(); self.size, self.gap = size, gap; x0 = -5.72; top = y + 1.5 * gap - .12; self.paper = sheet(w, h).move_to([0, y, 0]); self.rows = []
        for k, s in enumerate(LINES):
            parts, x, row = (s if isinstance(s, tuple) else (s,)), x0, VGroup()
            for p in parts: m = typed([p], x, top - k * gap, size, 0, PENCIL, "MEDIUM")[0]; row.add(m); x = m.get_right()[0] + .0072 * size
            self.rows.append(row)
        self.text = VGroup(*self.rows); self.under = self.rows[3][1]; lo = top - 3 * gap; self.bar = Rectangle(width=self.under.width + .2, height=.58, stroke_width=0, fill_color="#0B0C11", fill_opacity=1).move_to([self.under.get_center()[0], lo + .13, 0])
        self.extra = VGroup(ink_lines(11.7, 2, .24).move_to([0, top + .95, 0]), ink_lines(11.7, 2, .24).move_to([0, lo - .78, 0])); self.under.set_opacity(0); self.top = top
        front(self.paper, z); front(self.extra, z + 1); front(self.text, z + 2); front(self.bar, z + 3); self.z = z; self.add(self.paper, self.extra, self.text, self.bar)
    def mark(self, row, first, last, color=GOLD):
        """A marker stroke behind letters first to last of a row (spaces don't count)."""
        m = VGroup(*self.rows[row][0 if row < 3 else 2][first:last]); y = self.top - row * self.gap + .13; r = Rectangle(width=m.width + .16, height=.54, stroke_width=0, fill_color=color, fill_opacity=.85).move_to([m.get_center()[0], y, 0]); return front(r, self.z + 1)


# ---- small pictures of the parts, all about 1.2 units across
def ic_arcs(x, y, s=1., color=INK, n=5):
    xs = np.linspace(-.6, .6, n); g = VGroup(*[Dot([a, -.3, 0], .055, color=color) for a in xs])
    for a, b, o in ((0, 4, 1.), (1, 4, .6), (2, 4, .35), (0, 2, .5)): g.add(ArcBetweenPoints(A(xs[a], -.24), A(xs[b], -.24), angle=-PI * .85, stroke_color=color, stroke_width=4.5 * s, stroke_opacity=o))
    return g.scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_bead(x, y, s=1.): return VGroup(Line(A(-.62, 0), A(.62, 0), stroke_width=4 * s, color="#8D95A9"), *[Circle(.17 * k, stroke_width=0, fill_color=INK, fill_opacity=o) for k, o in ((2.1, .08), (1.5, .16), (1, 1))]).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_bend(x, y, s=1.): return VGroup(RoundedRectangle(width=1.05, height=1.05, corner_radius=.1, stroke_color=INK, stroke_width=3 * s, fill_color=SLATE, fill_opacity=1), bend(0, 0, .75, INK, 7 * s)).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_clock(x, y, s=1., a=1.1, color=INK):
    return VGroup(Circle(.5, stroke_color=color, stroke_width=3.5 * s, fill_color="#171A24", fill_opacity=1), *[Line(A(.41 * np.cos(t), .41 * np.sin(t)), A(.47 * np.cos(t), .47 * np.sin(t)), stroke_width=2 * s, color=color) for t in np.arange(12) * PI / 6], Line(ORIGIN, A(.36 * np.cos(a), .36 * np.sin(a)), stroke_width=6 * s, color=GOLD)).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_heads(x, y, s=1., n=8, color=INK): return VGroup(*[Line(A(0, -.5), A(.62 * (2 * k / (n - 1) - 1), .5), stroke_width=4 * s, color=color) for k in range(n)], *[Dot([.62 * (2 * k / (n - 1) - 1), .5, 0], .055, color=color) for k in range(n)]).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_dial(x, y, s=1.):
    t = np.linspace(PI * 1.2, -PI * .2, 9); return VGroup(Circle(.5, stroke_color=INK, stroke_width=3.5 * s, fill_color="#171A24", fill_opacity=1), *[Line(A(.56 * np.cos(q), .56 * np.sin(q)), A(.66 * np.cos(q), .66 * np.sin(q)), stroke_width=3 * s, color=SOFT) for q in t], label("√d", 0, -.12, 34, GOLD)).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_plus(x, y, s=1.): return VGroup(RoundedRectangle(width=.30, height=1.15, corner_radius=.1, stroke_width=0, fill_color=[BLUE, "#173A86"], fill_opacity=1, sheen_direction=UP), plus(0, .1, .2)).scale(s, about_point=ORIGIN).shift(A(x, y))


def clocks(scene, x, y, n=4, r=.2, z=4):
    """A row of clock hands that go round, each at its own speed."""
    g = VGroup()
    for k in range(n):
        c = [x + (k - (n - 1) / 2) * r * 2.5, y]; g.add(Circle(r, stroke_color=SOFT, stroke_width=2.4, fill_color="#171A24", fill_opacity=1).move_to([*c, 0])); h = Line(A(*c), A(c[0], c[1] + r * .8), stroke_width=4, color=INK); h.w = 2.4 / 1.9 ** k; h.add_updater(lambda m, dt: m.rotate(-m.w * dt, about_point=m.get_start())); g.add(h)
    return front(g, z)


# ---- the famous diagram, rebuilt in glass
class Plan(Group):
    """.f[name] = floor (box, name, picture) for "la", "lm" (left tower) and "ra", "rc", "rm" (right). .riv, .plus, .bead, .panel, .clock are pairs or dicts; .pipe joins the towers; .bars on top."""
    W = 3.9; X = (-2.3, 2.3)
    def __init__(self, scene, start=0., third="cross-attention"):
        super().__init__(); L, R = self.X; self.f, self.plus, self.bead, self.panel, self.riv = {}, {}, {}, [], []
        for x, top in ((L, 1.12), (R, 2.82)):
            p = VGroup(RoundedRectangle(width=self.W + .16, height=top + 2.52, corner_radius=.2, stroke_color="#8089A0", stroke_width=3, fill_color="#171B27", fill_opacity=1)).move_to([x, (top - 2.52) / 2, 0]); self.panel.append(front(p, -2))
        for n, x, y, s, ic in (("la", L, -1.72, "attention", "arcs"), ("lm", L, -.02, "MLP", "bend"), ("ra", R, -1.72, "attention", "arcs"), ("rc", R, -.02, third, "cross"), ("rm", R, 1.68, "MLP", "bend")):
            b = RoundedRectangle(width=self.W - .22, height=1.12, corner_radius=.12, stroke_color="#8D95A9", stroke_width=2.4, fill_color=["#262C3B", "#3A4256"] if ic != "bend" else ["#454D5E", SLATE], fill_opacity=1, sheen_direction=UP).move_to([x, y, 0]); t = label(s, x + .42, y + .14, 28 if len(s) < 12 else 25, INK)
            if ic == "bend": i = VGroup(*[bend(x + .42 + q, y - .25, .3, INK, 4) for q in (-.8, 0, .8)])
            else:
                xs = x + .42 + np.linspace(-.95, .95, 7); i = VGroup(*[Dot([a, y - .42, 0], .045, color=SOFT) for a in xs], *[ArcBetweenPoints(A(xs[p], y - .38), A(xs[q], y - .38), angle=-PI * .55, stroke_color=INK, stroke_width=3, stroke_opacity=o) for p, q, o in ((0, 3, .8), (2, 6, .9), (4, 6, .5), (1, 2, .6))])
            g = VGroup(b, t, i); front(g, 0); front(t, 5); front(i, 5); self.f[n] = g
            self.plus[n] = plus(x - 1.38, y + .74, .15, 6); self.bead[n] = front(VGroup(*[Circle(.09 * k, stroke_width=0, fill_color="#FFFFFF", fill_opacity=o) for k, o in ((2.2, .10), (1.6, .2), (1, 1))]).move_to([x - 1.38, y + .96, 0]), 7)
        self.riv = [River(L - 1.38, -3.9, 1.62, .34, start=start, seed=6), River(R - 1.38, -3.9, 3.3, .34, start=start, seed=9)]; [r.set_z_index(3) for r in self.riv]
        q = [A(L - 1.38, 1.5), A(L - 1.38, 1.62), A(0, 1.62), A(0, .0), A(R - 1.85, .0)]; self.pipe = VGroup(polyline(q, BLUE, 11, joint_type=LineJointType.ROUND), polyline(q, FOAM, 2.5, joint_type=LineJointType.ROUND, stroke_opacity=.5)); front(self.pipe, 2)
        self.clock = [clocks(scene, x + .35, -2.98, 4, .2) for x in (L, R)]; self.names = VGroup(label("English in", L + .35, -3.66, 24, SOFT), label("German so far", R + .35, -3.66, 24, SOFT)); self.bars = front(VGroup(*[Rectangle(width=.24, height=a, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([R + .0 + .34 * k, 3.1, 0], aligned_edge=DOWN) for k, a in enumerate((.12, .62, .22, .08))]), 4)
        self.left = Group(self.panel[0], self.f["la"], self.f["lm"], self.plus["la"], self.plus["lm"], self.bead["la"], self.bead["lm"], self.riv[0], self.clock[0], self.names[0], self.pipe)
        self.right = Group(self.panel[1], *[self.f[k] for k in ("ra", "rc", "rm")], *[self.plus[k] for k in ("ra", "rc", "rm")], *[self.bead[k] for k in ("ra", "rc", "rm")], self.riv[1], self.clock[1], self.names[1], self.bars); self.add(self.left, self.right)
    def lit(self, *names, c=GOLD, w=6): return [self.f[n][0].animate.set_stroke(c, w) for n in names]
    def dark(self, *names): return self.lit(*(names or self.f), c="#8D95A9", w=2.4)


def badge(year, who, x, y, color=GOLD, side=0):
    """A year on a small plate, with the name below it. side: -1 or 1 draws a pointer to the left or right."""
    a, b = label(year, x, y + .02, 34, color), label(who, x, y - .36, 21, SOFT); g = VGroup(RoundedRectangle(width=max(a.width, b.width) + .34, height=1.06, corner_radius=.12, stroke_color=color, stroke_width=2.2, fill_color="#0E1017", fill_opacity=.95).move_to([x, y - .02, 0]), a, b); return front(g, 8)


# ---- the red pen
def redpen(tip=(0, 0), s=1., angle=-.62):
    """A marker, its tip at `tip`."""
    g = VGroup(Polygon(A(0, 0), A(-.13, .42), A(.13, .42), stroke_width=0, fill_color=WRONG, fill_opacity=1), RoundedRectangle(width=.44, height=.3, corner_radius=.04, stroke_width=0, fill_color="#C9CEDA", fill_opacity=1).move_to([0, .55, 0]), RoundedRectangle(width=.5, height=2.4, corner_radius=.1, stroke_width=0, fill_color=["#8E1F2C", WRONG, "#B02A3A"], fill_opacity=1, sheen_direction=RIGHT).move_to([0, 1.88, 0]), Rectangle(width=.07, height=2.1, stroke_width=0, fill_color="#FFFFFF", fill_opacity=.25).move_to([-.12, 1.9, 0]))
    return front(g.scale(s, about_point=ORIGIN).rotate(angle, about_point=ORIGIN).shift(A(*tip)), 20)


def strike(scene, p, a, b, t=.45, w=11):
    """The pen p runs from a to b and leaves a red line."""
    a, b = A(*a), A(*b); s = pen([a, a + (b - a) * .35 + UP * .05, a + (b - a) * .7 - UP * .04, b], w).set_z_index(15); off = p.get_center() - p[0].points[0]; p.move_to(a + off); scene.play(Create(s, rate_func=smooth), p.animate(rate_func=smooth).move_to(b + off), run_time=t); return s


# ---- the two translators as strips of words
EN, DE = "She fills the cup".split(), "Sie füllt die Tasse".split(); PX = [-6.02 + 1.64 * k for k in range(4)] + [1.1 + 1.64 * k for k in range(4)]
class Old(VGroup):
    """The kind with wires: a case over every word, a wire and a packer between neighbours. .wires, .packers, .cases, .tiles"""
    def __init__(self, y=1.5, size=26, cs=1.18):
        super().__init__(); self.y = y; self.tiles = VGroup(*[tile(w, PX[k], y - .92, size=size, h=.6, w=1.36) for k, w in enumerate(EN + DE)]); self.cases = VGroup(*[cases(PX[k], y, cs, .44, 20 + k, 4) for k in range(8)]); js = [0, 1, 2, 4, 5, 6]
        self.wires = VGroup(*[Line(A(PX[j] + cs / 2, y), A(PX[j + 1] - cs / 2, y), stroke_width=9, color="#D7DCE8") for j in js]); self.bridge = Line(A(PX[3] + cs / 2, y), A(PX[4] - cs / 2, y), stroke_width=9, color="#D7DCE8"); self.packers = VGroup(*[packer((PX[j] + PX[j + 1]) / 2, y, .17) for j in js]); self.add(self.wires, self.bridge, self.packers, self.cases, self.tiles)
        self.path = [A(PX[k], y) for k in range(8)]
    def look(self, j, ws, y0=.72, color=GOLD): return VGroup(*[ArcBetweenPoints(A(PX[4 + j], self.y + y0), A(PX[k], self.y + y0), angle=PI * .22, stroke_color=color, stroke_width=3 + 10 * w, stroke_opacity=.25 + .75 * w) for k, w in ws]).set_z_index(-1)
    def pulse(self, x=None): return VGroup(*[Circle(.13 * k, stroke_width=0, fill_color=GOLD, fill_opacity=o) for k, o in ((3.2, .08), (2.2, .16), (1.5, .3), (1, 1))]).move_to(A(x if x is not None else PX[0], self.y)).set_z_index(9)


class New(Group):
    """The kind without: a river over every word, and arcs of light between them."""
    def __init__(self, y=-3.35, size=26, tall=2.1, start=0.):
        super().__init__(); self.y, self.tall = y, tall; self.tiles = VGroup(*[tile(w, PX[k], y, size=size, h=.6, w=1.36) for k, w in enumerate(EN + DE)]); self.riv = [River(PX[k], y + .3, y + .3 + tall, .30, seed=3 + k, start=start) for k in range(8)]; [r.set_z_index(1) for r in self.riv]; self.add(self.tiles, *self.riv)
    def arcs(self, pairs, color=INK, y=None, wide=5, ang=.42):
        y = self.y + .62 if y is None else y; return VGroup(*[ArcBetweenPoints(A(PX[a], y), A(PX[b], y), angle=(-1 if a < b else 1) * PI * ang, stroke_color=color, stroke_width=wide * (.5 + w), stroke_opacity=.35 + .6 * w) for a, b, w in pairs]).set_z_index(3)
    def flash(self, v=1.6): return [r.to("bright", v) for r in self.riv]
ALLARCS = [(0, 1, .6), (0, 3, .5), (1, 3, .8), (2, 3, .4), (0, 2, .3), (0, 4, .7), (1, 5, .9), (3, 7, .9), (2, 6, .5), (4, 5, .4), (5, 7, .5), (1, 7, .3)]


# ---- the ruler of translation scores
class Ruler(VGroup):
    def __init__(self, lo, hi, y=-2.9, x0=-6.1, x1=6.1, step=.5, size=24):
        super().__init__(); self.lo, self.hi, self.yy, self.x0, self.x1 = lo, hi, y, x0, x1; self.add(Line(A(x0, y), A(x1, y), stroke_width=4, color=SOFT)); n = int(round((hi - lo) / step))
        for k in range(n + 1): v = lo + k * step; whole = abs(v - round(v)) < 1e-6; self.add(Line(A(self.x(v), y), A(self.x(v), y - (.2 if whole else .12)), stroke_width=3 if whole else 2, color=SOFT)); whole and self.add(label(f"{v:.0f}", self.x(v), y - .58, size, SOFT))
    def x(self, v): return self.x0 + (v - self.lo) / (self.hi - self.lo) * (self.x1 - self.x0)
    def at(self, v, dy=0.): return A(self.x(v), self.yy + dy)


# ---- pages, processors, tricks
def quote(lines, x, y, size=33, gap=.62, h=2.1, w=12.6, z=20):
    """Real words from a paper on a lit strip of paper, centred on x, y. Returns (group, [line, ...])."""
    t = typed(lines, 0, y + (len(lines) - 1) * gap / 2 - .13, size, gap, PENCIL); t.shift(RIGHT * (x - t.get_center()[0])); g = VGroup(sheet(w, h).move_to([x, y, 0]), t); front(g[0], z); front(t, z + 2); return g, t
def marker(line, first, last, y, z=21, color=GOLD, h=.5):
    m = VGroup(*line[first:last]); return front(Rectangle(width=m.width + .14, height=h, stroke_width=0, fill_color=color, fill_opacity=.85).move_to([m.get_center()[0], y, 0]), z)
def leaf(x, y, w=.42, h=.54, n=4, light=1.):
    """A small page of text."""
    return VGroup(Rectangle(width=w, height=h, stroke_width=0, fill_color=PAPER, fill_opacity=light), *[Line(A(-w * .34, h * (.28 - .19 * k)), A(w * (.34 if k < n - 1 else .1), h * (.28 - .19 * k)), stroke_width=2, color="#8E8778", stroke_opacity=light) for k in range(n)]).move_to([x, y, 0])
def ic_recipe(x, y, s=1.):
    """The learning rate of the 2017 recipe: a slow start, then a long fall."""
    q = np.linspace(.03, 1, 40); v = np.minimum(q / .22, (.22 / q) ** .5); return VGroup(Line(A(-.6, -.45), A(.65, -.45), stroke_width=3 * s, color=SOFT), Line(A(-.6, -.45), A(-.6, .55), stroke_width=3 * s, color=SOFT), polyline([A(-.6 + 1.2 * a, -.45 + .9 * b) for a, b in zip(q, v)], INK, 6 * s)).scale(s, about_point=ORIGIN).shift(A(x, y))
def ic_gate(x, y, s=1.):
    """A bend multiplied by a second path that opens and closes it."""
    return VGroup(RoundedRectangle(width=1.05, height=1.05, corner_radius=.1, stroke_color=INK, stroke_width=3 * s, fill_color=SLATE, fill_opacity=1), bend(-.22, .1, .42, INK, 5 * s), Line(A(.12, -.12), A(.42, .3), stroke_width=5 * s, color=INK), label("×", 0, -.42, 30, GOLD)).scale(s, about_point=ORIGIN).shift(A(x, y))
