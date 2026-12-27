"""Objects that run through 1.1: tiles, beads, bricks. Counts come from data/, everything else is drawn."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

LET, SQZ = json.loads((DATA / "letters.json").read_text()), json.loads((DATA / "squeeze.json").read_text())
WORDS = json.loads((DATA / "word_times.json").read_text()) if (DATA / "word_times.json").exists() else {}
BUT = json.loads((DATA / "butler.json").read_text())
SENT, AZ = "THE BUTLER DID IT", "ABCDEFGHIJKLMNOPQRSTUVWXYZ "
YOU = [1.5, .8, .3, .3, 4.2, 2, 2, 2, .1, .1, .1, .6, .1, .1, 0, .1, 0]        # illustration
OURS = LET["sentence"]["5"]["bits"]
SLATE, NIGHT, STONE, BRICK = "#4A5268", "#1A1E2A", "#8A90A0", .25
A = np.array
smooth01 = lambda t: t * t * (3 - 2 * t)


def ours(s="ours: counts from The Moonstone"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)


def halo(w, h, at, color=GOLD, reach=.5, strength=.05, n=12, corner=.12):
    """Soft light around a box."""
    return VGroup(*[RoundedRectangle(width=w + 2 * reach * k / n, height=h + 2 * reach * k / n, corner_radius=corner + reach * k / n, stroke_width=0, fill_color=color, fill_opacity=strength * (1 - k / (n + 1)) ** 1.5).move_to(at) for k in range(n, 0, -1)])


def space_mark(at, s=1.0, color=DIM):
    x, y = at[0], at[1]; return polyline([[x - .13 * s, y - .06 * s], [x - .13 * s, y - .15 * s], [x + .13 * s, y - .15 * s], [x + .13 * s, y - .06 * s]], color, 2.6 * s)


def glyph(ch, at, size=34, color=INK, weight="SEMIBOLD"):
    if ch == " ": return space_mark(at, size / 34, DIM if color == INK else color)
    cap = words("H", size, color, weight).height; return label(ch, at[0], at[1] - cap / 2, size, color, weight)


def back(at, s=.66):
    return VGroup(RoundedRectangle(width=s, height=s * 1.14, corner_radius=s * .15, stroke_color=SLATE, stroke_width=2, fill_color=["#141822", "#272D3E"], fill_opacity=1).set_sheen_direction(UP).move_to(at),
                  Line([at[0] - s * .3, at[1] + s * .46, 0], [at[0] + s * .3, at[1] + s * .46, 0], stroke_width=1.4, color="#6B7488", stroke_opacity=.7))


def front(ch, at, s=.66, color=INK, fill="#232A3B"):
    return VGroup(RoundedRectangle(width=s, height=s * 1.14, corner_radius=s * .15, stroke_color=color, stroke_width=2.4, fill_color=fill, fill_opacity=1).move_to(at), glyph(ch, at, 34 * s / .66, color))


class Tile(VGroup):
    """A tile that can be turned over. Give it the letter; it starts face down unless open=True."""
    def __init__(self, ch, at, s=.66, open=False):
        super().__init__(); self.ch, self.at, self.s = ch, A([*at[:2], 0.0]), s; self.show(open)
    def show(self, open): self.submobjects = [front(self.ch, self.at, self.s) if open else back(self.at, self.s)]; self.open = open; return self


def empty(g):
    """Manim remembers which shapes to draw when an animation starts, so shapes that are replaced must be blanked, not just dropped."""
    for q in g.get_family()[1:]: q.clear_points()


def refresh(make):
    """A group redrawn from scratch on every frame, whatever its number of parts."""
    g = VGroup(); g.add_updater(lambda q: (empty(q), setattr(q, "submobjects", list(make())))); return g


class Flip(Animation):
    def __init__(self, tile, open=True, **k):
        self.b, self.f = (back(tile.at, tile.s), front(tile.ch, tile.at, tile.s)); self.to = open
        if not open: self.b, self.f = self.f, self.b
        super().__init__(tile, **{"run_time": .45, **k})
    def interpolate_mobject(self, alpha):
        c = np.cos(PI * self.rate_func(alpha)); m = (self.b if c > 0 else self.f).copy(); m.stretch(max(abs(c), .02), 0)
        m.shift(UP * .10 * (1 - abs(c)) * self.mobject.s / .66); empty(self.mobject); self.mobject.submobjects = [m]
    def clean_up_from_scene(self, scene): empty(self.mobject); self.mobject.show(self.to); super().clean_up_from_scene(scene)


def tiles(text, y, s=.66, pitch=.74, open=0, x0=None):
    """A row of tiles. open = how many are already face up."""
    x0 = -(len(text) - 1) * pitch / 2 if x0 is None else x0
    return VGroup(*[Tile(c, [x0 + i * pitch, y, 0], s, i < open) for i, c in enumerate(text)])


def bricks(bits, x, y0, w=.5, up=1, h=BRICK, color=GOLD, gap=.035):
    """Surprise: one brick per bit, the last one cut to size. y0 is the edge the stack stands on (or hangs from, with up=-1)."""
    g, k = VGroup(), 0
    while bits - k > .02:
        f = min(1, bits - k); hh = max(f * h - gap, .025)
        g.add(RoundedRectangle(width=w, height=hh, corner_radius=min(.045, hh / 2.2), stroke_width=0, fill_color=[interpolate_color(ManimColor(color), ManimColor("#B98A2E"), .5) if color == GOLD else color, color], fill_opacity=1).set_sheen_direction(UP).move_to([x, y0 + up * (k * h + gap / 2 + hh / 2), 0])); k += 1
    return g


def drop(stack, rt=.5, frm=UP * .5, lag=.35):
    return LaggedStart(*[FadeIn(b, shift=-frm) for b in stack], lag_ratio=lag, run_time=rt) if len(stack) else Wait(.01)


# ---- a hundred beads over 27 columns
class Beads:
    """Tall columns, two beads across; a big pile is four or five across and leans over its empty neighbours."""
    PITCH, D = .48, .21
    def __init__(self, y=-2.2, x=-.2, pitch=None, size=32, s=1.0):
        self.y, self.x, self.p, self.D = y, x, pitch or self.PITCH, self.D * s; self.r = .088 * s
        self.axis = VGroup(*[glyph(c, [self.cx(c), y - .32, 0], size, "#A4ACBE") for c in AZ]); self.line = Line([self.cx("A") - .3, y - .04, 0], [self.cx(" ") + .3, y - .04, 0], color=SLATE, stroke_width=1.6)
        self.dots = VGroup(*[Circle(self.r, stroke_width=0, fill_color=INK, fill_opacity=1) for _ in range(100)]); self.own = [""] * 100
    def cx(self, c): return self.x + (AZ.index(c) - 13) * self.p
    def across(self, n): return 2 if n <= 44 else 4 if n <= 72 else 5
    def top(self, n): return self.y + .1 + self.D * np.ceil(n / self.across(n))
    def of(self, c): return [d for d, o in zip(self.dots, self.own) if o == c]
    def spots(self, share):
        out, own = [], []
        for c, n in share.items():
            w = self.across(n); x = min(self.cx(c), 6.75 - (w / 2) * self.D); own += [c] * n; out += [[x + (k % w - (w - 1) / 2) * self.D, self.y + .1 + self.D * (k // w), 0] for k in range(n)]
        assert len(out) == 100, len(out); self.new = own; return A(out)
    def put(self, share): [d.move_to(p) for d, p in zip(self.dots, self.spots(share))]; self.own = self.new; return self
    def to(self, share, rt=1.0, arc=.6, lag=.004):
        """Beads fly to a new spread, each along a small arc, the nearest ones first."""
        P, Q = A([d.get_center() for d in self.dots]), self.spots(share); from scipy.optimize import linear_sum_assignment
        i, j = linear_sum_assignment(((P[:, None] - Q[None]) ** 2).sum(-1)); order = np.argsort(abs(P[i, 0] - Q[j, 0])); self.own = [self.new[int(b)] for _, b in sorted(zip(i, j))]
        return LaggedStart(*[MoveAlongPath(self.dots[int(i[k])], ArcBetweenPoints(P[i[k]], Q[j[k]] + 1e-6, angle=-arc * np.sign(Q[j[k]][0] - P[i[k]][0] + 1e-9)) if np.linalg.norm(P[i[k]] - Q[j[k]]) > .02 else Line(P[i[k]], Q[j[k]] + A([1e-4, 0, 0])), rate_func=smooth) for k in order], lag_ratio=lag, run_time=rt)


def hundred(counts):
    """Counts as whole beads that add up to 100 (largest remainders)."""
    t = sum(counts.values()); raw = {c: 100 * v / t for c, v in counts.items()}; n = {c: int(v) for c, v in raw.items()}
    for c in sorted(raw, key=lambda c: n[c] - raw[c])[:100 - sum(n.values())]: n[c] += 1
    return {c: v for c, v in n.items() if v}


GUESS = {"T": 40, "L": 25, "C": 20, " ": 12, "S": 2, "E": 1}                  # illustration: after THE BUT


def pinned(m, cam):
    """Keep a caption in its corner of the picture while the camera moves."""
    home, w0 = m.copy(), 14.222
    def follow(q):
        s = cam.width / w0; q.become(home.copy().scale(s, about_point=ORIGIN).shift(cam.get_center()))
    follow(m); return m.add_updater(follow)


def gone(m, by=.4):
    """Fade out in the first part of a shared play(), whose run_time overrides any run_time given here."""
    return FadeOut(m, rate_func=squish_rate_func(smooth, 0, by))


def come(m, frm=.5, **k): return FadeIn(m, rate_func=squish_rate_func(smooth, frm, 1), **k)


def wave(ts, rt=1.5, each=.4, open=True):
    """Turn several tiles over, one after the other. Each is its own animation: Flip can't sit inside a LaggedStart."""
    ts = list(ts); n = max(1, len(ts) - 1); return [Flip(t, open, run_time=rt, rate_func=squish_rate_func(smooth, (1 - each) * k / n, (1 - each) * k / n + each)) for k, t in enumerate(ts)]


# ---- props
def gem(at, s=1.0):
    """A cut diamond, facet by facet."""
    top = [(-.55, .32), (-.28, .55), (.28, .55), (.55, .32)]; mid = [(-.85, .1), (-.33, .1), (.33, .1), (.85, .1)]; tip = (0, -.85); P = lambda p: [at[0] + p[0] * s, at[1] + p[1] * s, 0]; g = VGroup()
    for pts, c in (((top[1], top[2], mid[2], mid[1]), "#FFF6D2"), ((top[0], top[1], mid[1]), "#F2D67A"), ((top[2], top[3], mid[2]), "#E2BE5C"), ((top[0], mid[0], mid[1]), "#D9B457"), ((top[3], mid[3], mid[2]), "#B98F38"), ((mid[0], mid[1], tip), "#F0D27A"), ((mid[1], mid[2], tip), "#FFEFB4"), ((mid[2], mid[3], tip), "#C79E45")):
        g.add(Polygon(*[P(p) for p in pts], stroke_color="#FFF8DE", stroke_width=1, fill_color=c, fill_opacity=.95))
    return g


def novel(at, w=3.5, h=4.9):
    x, y = at[0], at[1]
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.1, stroke_width=0, fill_color="#CFC7B4", fill_opacity=1).move_to([x + .14, y - .12, 0]), *[Line([x - w / 2 + .3, y - h / 2 - .02 - .022 * k, 0], [x + w / 2 + .1, y - h / 2 - .02 - .022 * k, 0], stroke_width=.8, color="#8D8675") for k in range(4)],
                  RoundedRectangle(width=w, height=h, corner_radius=.1, stroke_color="#58506E", stroke_width=2, fill_color=["#1E1A2C", "#38304F"], fill_opacity=1).set_sheen_direction(UR).move_to(at), Line([x - w / 2 + .28, y - h / 2, 0], [x - w / 2 + .28, y + h / 2, 0], color="#15121F", stroke_width=4),
                  RoundedRectangle(width=w - .75, height=h - .5, corner_radius=.08, stroke_color="#A98C4A", stroke_width=1.6).move_to([x + .14, y, 0]), words("The", 26, "#E8CE86", "SEMIBOLD").move_to([x + .14, y + 1.62, 0]), words("Moonstone", 33, "#E8CE86", "SEMIBOLD").move_to([x + .14, y + 1.15, 0]), words("Wilkie Collins", 21, "#C5AE73").move_to([x + .14, y - 1.55, 0]), words("1868", 19, "#9B8857").move_to([x + .14, y - 1.92, 0]))


def lock(at, s=.3, color=GOLD):
    x, y = at[0], at[1]; return VGroup(Arc(s * .62, 0, PI, color=color, stroke_width=4).move_to([x, y + s * .72, 0]), RoundedRectangle(width=s * 1.9, height=s * 1.45, corner_radius=.05, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y - s * .3, 0]), Circle(s * .2, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([x, y - s * .28, 0]))


def line(s, x, y, size=30, color=INK):
    """Capitals with even word spaces. One submobject per letter."""
    g = VGroup(); m = typed([s.replace(" ", "n")], x, y, size, 0, color, "MEDIUM")[0]; k = 0
    for c, q in zip(s, m):
        if c != " ": g.add(q)
    return g


def coin(at, s=.62):
    return VGroup(halo(2 * s, 2 * s, at, INK, .25, .035, 8, s), Circle(s, stroke_color=INK, stroke_width=3.5, fill_color=["#7D8496", "#D9DDE6"], fill_opacity=1).set_sheen_direction(UR).move_to(at), Circle(s * .78, stroke_color="#5B6274", stroke_width=2).move_to(at), words("H", 44 * s / .62, "#2C3140", "BOLD").move_to(at))


class Toss(Animation):
    """A coin goes up, turns in the air and lands."""
    def __init__(self, m, turns=5, up=1.0, **k): self.turns, self.up = turns, up; super().__init__(m, **{"run_time": 1.0, "rate_func": linear, **k})
    def interpolate_mobject(self, a):
        c = np.cos(PI * self.turns * 2 * a); self.mobject.become(self.starting_mobject.copy().stretch(max(abs(c), .04), 1).shift(UP * self.up * 4 * a * (1 - a)).fade(max(0, 1 - 6 * a)) if a < 1 else self.starting_mobject.copy())


def sack(at, s=1.0, tied=False, color=("#2C2536", "#5A4C6B")):
    x, y = at[0], at[1]; P = lambda q: [A([x + a * s, y + b * s, 0]) for a, b in q]; body = VMobject(stroke_color="#8B7AA0", stroke_width=2.5, fill_color=list(color), fill_opacity=1).set_sheen_direction(UP)
    body.set_points_smoothly([*P([(-.62, 1.25), (-.72, 1.0), (-1.25, .2), (-1.42, -.75), (-.95, -1.4), (0, -1.52), (.95, -1.4), (1.42, -.75), (1.25, .2), (.72, 1.0), (.62, 1.25)])]); body.add_line_to(P([(-.62, 1.25)])[0])
    folds = VGroup(*[VMobject(stroke_color="#1E1928", stroke_width=2.2, stroke_opacity=.7).set_points_smoothly(P(q)) for q in ([(-.35, .95), (-.6, .1), (-.55, -.7)], [(.3, .95), (.55, .2), (.65, -.6)], [(0, .9), (.08, .3), (-.05, -.1)])]); rope = VMobject(stroke_color="#C9A86A", stroke_width=6 * s).set_points_smoothly(P([(-.74, 1.0), (0, .9), (.74, 1.0)]))
    if tied:
        top = VMobject(stroke_color="#8B7AA0", stroke_width=2.5, fill_color=list(color), fill_opacity=1).set_sheen_direction(UP); top.set_points_smoothly(P([(-.35, 1.0), (-.6, 1.5), (-.2, 1.42), (0, 1.62), (.22, 1.42), (.6, 1.5), (.35, 1.0)])); top.add_line_to(P([(-.35, 1.0)])[0]); return VGroup(top, body, folds, rope)
    mouth = Ellipse(width=1.3 * s, height=.34 * s, stroke_color="#8B7AA0", stroke_width=2.5, fill_color="#0C0A10", fill_opacity=1).move_to([x, y + 1.25 * s, 0]); return VGroup(body, folds, rope, mouth)


def wood(c, at, s=.5):
    return VGroup(RoundedRectangle(width=s, height=s, corner_radius=s * .14, stroke_color="#F0D9A8", stroke_width=1.6, fill_color=["#A67C45", "#D9B67A"], fill_opacity=1).set_sheen_direction(UR).move_to(at), glyph(c, at, 30 * s / .5, "#2B1F10", "BOLD"))


def hatch(w, h, at):
    """The avoidable part: red, hatched. at = centre of its lower edge."""
    x, y = at[0], at[1]; g = VGroup(Rectangle(width=w, height=h, stroke_color=WRONG, stroke_width=2, fill_color=WRONG, fill_opacity=.20).move_to([x, y + h / 2, 0])); k = -h
    while k < w:
        a, b = max(k, 0), min(k + h, w)
        if b - a > .02: g.add(Line([x - w / 2 + a, y + a - k, 0], [x - w / 2 + b, y + b - k, 0], color=WRONG, stroke_width=2, stroke_opacity=.75))
        k += .22
    return g


def person(x, y, s=1.0, color="#4B5468"):
    return VGroup(ArcPolygon([x - .62 * s, y, 0], [x + .62 * s, y, 0], arc_config=[{"angle": 0}, {"angle": PI * .95}], fill_color=color, fill_opacity=1).set_stroke(width=0), Circle(.3 * s, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y + .98 * s, 0]))


class Voice(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken. SID names the scene, T is set to its line starts."""
    SID, T = "", {}

    def t(self, line, word=None, n=0, d=0.0):
        if word is None: return self.T[line] + d
        hits = [s for w, s in WORDS[self.SID][line] if w == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in WORDS[self.SID][line]]}")
        return self.T[line] + hits[n] + d

    def on(self, line, word=None, n=0, d=-.1): self.until(self.t(line, word, n, d))
    def clear_all(self, t=.4, keep=()): self.play(*[FadeOut(m) for m in self.mobjects if m not in keep and m is not getattr(self.camera, "frame", None)], run_time=t)


def slab(w, h, at):
    """The floor: grey stone. at = centre of its lower edge."""
    return Rectangle(width=w, height=h, stroke_color="#B4BAC8", stroke_width=2, fill_color=["#4B5162", "#8A90A0"], fill_opacity=1).set_sheen_direction(UP).move_to([at[0], at[1], 0], aligned_edge=DOWN)
