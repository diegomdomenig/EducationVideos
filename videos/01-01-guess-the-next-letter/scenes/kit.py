"""Objects that run through 1.1: tiles, beads, bricks. Counts come from data/, everything else is drawn."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

LET, SQZ = json.loads((DATA / "letters.json").read_text()), json.loads((DATA / "squeeze.json").read_text())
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
    PITCH, D, ACROSS = .47, .112, 4
    def __init__(self, y=-2.2, x=0.0, pitch=None, size=24):
        self.y, self.x, self.p = y, x, pitch or self.PITCH
        self.axis = VGroup(*[glyph(c, [self.cx(c), y - .30, 0], size, DIM) for c in AZ]); self.line = Line([self.cx("A") - .3, y - .04, 0], [self.cx(" ") + .3, y - .04, 0], color=SLATE, stroke_width=1.6)
        self.dots = VGroup(*[Circle(.052, stroke_width=0, fill_color=INK, fill_opacity=1) for _ in range(100)])
    def cx(self, c): return self.x + (AZ.index(c) - 13) * self.p
    def spots(self, share):
        out = []
        for c, n in share.items(): out += [[self.cx(c) + (k % self.ACROSS - (self.ACROSS - 1) / 2) * self.D, self.y + .06 + self.D * (k // self.ACROSS), 0] for k in range(n)]
        assert len(out) == 100, len(out); return A(out)
    def put(self, share): [d.move_to(p) for d, p in zip(self.dots, self.spots(share))]; return self
    def to(self, share, rt=1.0, arc=.6, lag=.004):
        """Beads fly to a new spread, each along a small arc, the nearest ones first."""
        P, Q = A([d.get_center() for d in self.dots]), self.spots(share); from scipy.optimize import linear_sum_assignment
        i, j = linear_sum_assignment(((P[:, None] - Q[None]) ** 2).sum(-1)); order = np.argsort(abs(P[i, 0] - Q[j, 0]))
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
