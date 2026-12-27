"""Pieces shared by the scenes of 5.4. The tree itself is in countdown_tree.py, which 5.5 to 5.8 use as well.

    calculator    the checker: a display and one lamp, gold for right, dark with a red cross for wrong
    tally         a round of 27 tries as marks
    ladder        the chance of winning after each round, as white bars
    glyphs        the attempts we threw away, each as a tiny path
Pocket's tower, the lit pages and the wall of a hundred cards look as in 5.2.
"""
import json
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RUN, STAIRS = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "run.json", "staircase.json"))
ROUNDS = [[k - 1 for k in r["paths"]] for r in RUN["rounds"]]; AFTER = [r["tickets_after"] - 1 for r in RUN["rounds"]]; SLATE = "#5A6273"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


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
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(FadeIn(veil(1., 60)), run_time=t); print("animations:", self.renderer.num_plays)


def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s="Zelikman et al. 2022, STaR"): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK, edge=EDGE):
    """A label with a dark plate behind it, for busy pictures."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def veil(o=.93, z=8): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=o).set_z_index(z)
def title(*lines, y=.3, size=92): return VGroup(*[label(s, 0, y - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(lines)]).set_z_index(25)
def paper(lines, x, y, size=34, w=None, h=None, gap=.62, z=12):
    """A lit page with writing on it."""
    t = typed(lines, 0, 0, size, gap, PENCIL, "SEMIBOLD"); t.move_to([x, y, 0]); return VGroup(sheet(w or t.width + 1.0, h or t.height + .8).move_to([x, y, 0]), t).set_z_index(z)


def calculator(c, x, y, h, lamp, a=1., wrong=0.):
    """The checker. lamp 0 to 1: gold. wrong 0 to 1: the red cross on its display."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a)
    def box(x0, y0, w0, h0, r, color, al): ink(c, color, al); c.new_sub_path(); [c.arc(x0 + sx * (w0 / 2 - r), y0 + sy * (h0 / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
    box(x, y, w, h, .09 * h, "#262C3B", a); c.fill_preserve(); ink(c, SOFT, a); c.set_line_width(.018 * h); c.stroke(); box(x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a); c.fill()
    for i in range(4):
        for j in range(4): box(x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a); c.fill()
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    if lamp > .01: glow(c, lx, ly, .42 * h, GOLD, .95 * lamp * a); disc(c, lx, ly, .105 * h, GOLD, lamp * a)
    if wrong > .01: cross(c, lx, ly, .085 * h, wrong * a, .028 * h)


def tally(c, x, y, marks, w=2.9, a=1.):
    """27 places in three rows; marks: 0 for a miss and 1 for a win, as many as there have been."""
    g = w / 9
    for k in range(27):
        cx, cy = x + (k % 9 + .5) * g, y - (k // 9) * g
        if k >= len(marks): disc(c, cx, cy, .05, EDGE, a)
        elif marks[k]: glow(c, cx, cy, .36, GOLD, .7 * a); tick(c, cx, cy, .15, a, .07)
        else: cross(c, cx, cy, .115, .9 * a, .052)


def ladder(c, x, y, h, vals, w=.36, gap=.13, a=1., n=8):
    """White bars from 0 to 1 (h is the height of 1)."""
    stroke(c, [(x - .1, y), (x + n * (w + gap), y)], .025, EDGE, a)
    for k, v in enumerate(vals): rect(c, x + k * (w + gap), y, w, max(h * v, .02), INK, a)


def bin_(c, x, y, w, h, n, a=1., seed=5):
    """The bin with n thrown-away attempts in it."""
    r = np.random.default_rng(seed); per = max(1, int(w / .17))
    for k in range(int(n)):
        cx, cy = x - w / 2 + .14 + (k % per) * (w - .28) / max(per - 1, 1) + r.uniform(-.03, .03), y + .10 + (k // per) * .15; q = r.uniform(-.09, .09, 2); stroke(c, [(cx, cy), (cx + q[0], cy + .09), (cx + q[1], cy + .18)], .03, SOFT, .8 * a)
    stroke(c, [(x - w / 2 - .08, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2 + .08, y + h)], .055, SOFT, a)


ORDER = np.random.default_rng(8).permutation(100)       # which cards light up first
def wall(c, x, y, w, h, n, a=1., color=INK):
    """A hundred cards, n of them lit."""
    cw, ch = w / 10, h / 10
    for k in range(100):
        q = int(ORDER[k]); lit = float(np.clip(n - k, 0, 1)); cx, cy = x - w / 2 + cw * (q % 10 + .5), y + h / 2 - ch * (q // 10 + .5)
        if lit > .3: rect(c, cx - cw * .48, cy - ch * .46, cw * .96, ch * .92, color, .12 * lit * a)
        rect(c, cx - cw * .42, cy - ch * .40, cw * .84, ch * .80, rgb("#222838") * (1 - lit) + rgb(color) * lit, a)


_cell = np.random.default_rng(21).uniform(0, 1, (6, 14, 24)); _yy, _xx = np.mgrid[0:14, 0:24]
_shape = np.stack([.5 + .5 * np.sin(.55 * _xx * np.cos(k) + .8 * _yy * np.sin(k + .4) + k) * np.cos(.3 * _xx + 1.7 * k) for k in range(6)])
def tower(c, x, y, w, t, a=1., floors=6):
    """Pocket, or any language model: floors of numbers."""
    if a < .01: return
    fh = w * .30; H = fh * floors * 1.12; glow(c, x, y, H * .8, INK, .10 * a)
    for f in range(floors):
        y0 = y - H / 2 + f * fh * 1.12; ink(c, "#1C2130", a); c.rectangle(x - w / 2, y0, w, fh); c.fill_preserve(); ink(c, SOFT, a); c.set_line_width(.022 * w + .01); c.stroke(); nx, ny = 24, 7; g = w * .94 / nx, fh * .84 / ny
        q = np.clip(_shape[f] + .10 * np.sin(2.2 * t + 9 * _cell[f]), 0, 1)
        for i in range(ny):
            for j in range(nx): c.set_source_rgba(.96, .96, .96, float(q[i, j] ** 1.6) * a); c.rectangle(x - w * .47 + j * g[0], y0 + fh * .08 + i * g[1], g[0] * .8, g[1] * .78); c.fill()


MISSES = [k for r in ROUNDS[:8] for k in r if k != WIN]; assert len(MISSES) == 153
def glyph(c, x, y, w, h, leaf, color, a=1., lw=.03):
    """One attempt as a tiny path: up to one of nine nodes, on to one of 27 leaves."""
    nx, lx = x + ((leaf // 3) - 4) * w / 9, x + (leaf - 13) * w / 27; pts = [(x, y - h / 2), (x + (nx - x) * .15, y - h * .32), (nx, y), (lx, y + h / 2)]; stroke(c, pts, lw, color, a); disc(c, lx, y + h / 2, lw * 1.35, color, a)


class Game(Tree):
    """The tree while it plays rounds: marks for the current round at the lower left, the bin or the bars at the lower right."""
    def __init__(self, thrown=0, bars=(), policy=UNIFORM, **v):
        self.first, self.thrown, self.most, self.bars = 0, thrown, 1e9, list(bars); super().__init__(policy, extra=Game.sides, **(dict(tally=0., bin=0., bars=0.) | v))
    def show(self, when, seconds, leaf):
        """A ball that isn't part of the round, so it leaves no mark."""
        self.shots.insert(0, (when, seconds, leaf)); self.first += 1; return self
    def play_round(self, leaves, t0, t1, climb=.8, new=True):
        """Balls that land between t0 and t1 on the picture's clock."""
        if new: self.first = len(self.shots)
        for k, j in enumerate(leaves): self.shoot(t0 + (t1 - t0) * k / max(len(leaves) - 1, 1) - climb, climb, j)
    def sides(self, c, v):
        a, now = v["a"], self.time
        if v["tally"] > .01: tally(c, -6.65, -2.0, [j == WIN for t, d, j in self.shots[self.first:] if t + d <= now], 3.75, v["tally"] * a)
        if v["bin"] > .01: bin_(c, 5.0, -3.65, 2.8, 1.10, min(self.most, self.thrown + sum(j != WIN and t + d <= now for t, d, j in self.shots)), v["bin"] * a)
        if v["bars"] > .01: ladder(c, 2.45, -3.15, 1.9, self.bars, .43, .10, v["bars"] * a)
