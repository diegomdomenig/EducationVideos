"""Pieces shared by the scenes of 7.6. Painting comes from 5.4 (videos/05-04-sample-check-keep/scenes/countdown_tree.py); the calculator, the finger under the
plate and the water line are those of 5.6, the frame round a group that of 7.3.

    wall, Wall   the hero: a crowd of answers as strips, one cell for each line, painted with their share of the blame or the praise
    strip        one answer, large, with its square stop mark
    group        eight answers as columns round the water line, in the frame that stretches them
    crowd        a thousand groups of eight, lit or silent
Paint is loudness: a grade is one jar of paint for each answer, spread over its cells. Red: wrong. Gold: right.
Every number a label shows is worked out in small functions here (typical, silent_share ...), never while painting.
"""
import csv, json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"
HEARD, RULE = (json.loads((DATA / f).read_text()) for f in ("word_times.json", "rule.json"))
REAL = {}
for q in csv.DictReader(open(DATA / "lengths.csv")): REAL.setdefault((q["panel"].split(",")[0], q["run"]), []).append((float(q["step"]), float(q["value"])))
COIN, WATER, REDDISH, DEEP, PALE = "#FFDF6B", "#9FE8E0", "#FF8C97", "#F0203C", "#C4A9B2"; GOLDP = "#B8AE8C"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t; clip01 = lambda x: float(np.clip(x, 0, 1)); sm = lambda a, b, t: float(ease(a, b, t))


# ---- FadeIn and FadeOut for painted pictures, as in 4.2: a repainted picture would forget a fade written into its pixels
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
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.72, -3.70)
def source(s): return small(s, 6.72, -3.70)
def plate(s, x, y, size=36, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=edge, stroke_width=1.8, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def title(*rows, y=.3, size=96): return VGroup(*[label(s, 0, y - .0148 * size * k, size, INK, "BOLD") for k, s in enumerate(rows)]).set_z_index(25)
def ending(top, *names, size=84): return VGroup(label(top, 0, 1.75, 44, SOFT), *[label(s, 0, .45 - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(names)]).set_z_index(25)
def swell(m, s=1.15): return m.animate(rate_func=there_and_back).scale(s)


# ---------------------------------------------------------------- small painted pieces
def dashed(c, p, q, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, [p, q], w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge is not None: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(max(head, 1.7 * w), .75 * n); s = np.array([-d[1], d[0]]) * max(h * .5, .95 * w); c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, [p, q - d * h * .95], w, color, a); c.set_line_cap(cairo.LINE_CAP_ROUND); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def light(c, x, y, r=.13, color=INK, a=1.): glow(c, x, y, r * 4, color, .6 * a); disc(c, x, y, r, color, a)
def coin(c, x, y, r=.34, a=1., turn=1.):
    """turn: 1 seen from the front, 0 on its edge."""
    if a < .01: return
    glow(c, x, y, r * 2.4, GOLD, .4 * a); c.save(); c.translate(x, y); c.scale(max(.10, abs(turn)), 1); disc(c, 0, 0, r, "#B98F38", a); disc(c, 0, 0, r * .92, GOLD, a); ink(c, "#C9A24A", a); c.set_line_width(r * .10); c.new_sub_path(); c.arc(0, 0, r * .68, 0, 7); c.stroke(); c.restore()
def calculator(c, x, y, h, lamp, a=1., bad=0.):
    """The checker of 5.4: a golden lamp for right (0 to 1), a red one for wrong."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .018 * h); box(c, x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a)
    for i in range(4):
        for j in range(4): box(c, x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a)
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    for f, k in ((lamp, GOLD), (bad, WRONG)):
        if f > .01: glow(c, lx, ly, .42 * h, k, .95 * f * a); disc(c, lx, ly, .105 * h, k, f * a)


# ---------------------------------------------------------------- strips
def shade(loud, right=False):
    """The colour of a cell, and how solid it is. loud 1: the whole jar on one line. loud 0: hardly any paint."""
    k = np.clip(loud, 0, 1) ** .55; return mixed(rgb(GOLDP if right else PALE), rgb(COIN if right else DEEP), k), .50 + .50 * k
WHITE = rgb("#D5D9E4")


def strip(c, x, y, L, u, h, loud=0., paint=1., right=False, a=1., stop=1., mark=0.):
    """One answer from x to the right: L cells, each u wide and h high. Its last cell is the stop mark. mark: a light round it."""
    if a < .01 or L <= 0: return
    col, o = shade(loud, right); col = mixed(WHITE, col, paint); o = .8 + (o - .8) * paint; gap = min(.05, .16 * u); n = int(np.ceil(L - 1e-6))
    if loud * paint > .3: glow(c, x + L * u / 2, y, max(h, L * u) * .8 + .2, COIN if right else DEEP, .30 * loud * paint * a)
    for k in range(n):
        f = min(1., L - k); last = k == n - 1 and stop > .01
        box(c, x + (k + f / 2) * u, y, max(.02, f * u - gap), h, min(.08, .2 * u), col, o * a)
        if last:
            s = min(.52 * h, .56 * u); q = .5 * stop; box(c, x + (k + f / 2) * u, y, s, s, .06 * s, BG, .85 * stop * a)
            if mark > .01: rounded(c, x + (k + f / 2) * u, y, u - gap + .16 * mark, h + .16 * mark, .1); ink(c, INK, mark * a); c.set_line_width(.06); c.stroke()


def lengths(typical, n=18, seed=5, drift=0.):
    """n answers whose stopping chance is 1 / typical, always the same throws, so that a wall grows smoothly."""
    u = np.random.default_rng(seed).permutation((np.arange(n) + .5) / n); u = np.clip(u + .10 * np.sin(drift + 2.4 * np.arange(n)) * u * (1 - u) * 4, .001, .999); q = 1 / max(typical, 1.0001); return np.maximum(1., np.log(1 - u) / np.log(1 - q)) if typical > 1.02 else np.ones(n)
ROSE, STRAW = "#FFB4C0", "#EAD79A"      # the pale ends of the wall's red and gold: quiet, but still bright on the dark ground
def hush(loud, right=False):
    """The colour of a strip in the wall: deep red (or gold) when its lines are loud, a light rose when they are quiet."""
    k = float(np.clip(loud, 0, 1)) ** .5; return mixed(rgb(STRAW if right else ROSE), rgb(COIN if right else DEEP), k), .84 + .16 * k
def wall(c, typical, x0, y0, w, h, view, paint=0., right=False, a=1., n=18, even=0., seed=5, drift=0., least=0.):
    """n answers under each other, from the lower left corner (x0, y0). view: how many lines fit into the width w. What is longer runs out of the frame. even: 1 if every line has the same paint."""
    if a < .01: return
    L = lengths(typical, n, seed, drift); u = w / view; rh = h / n; loud = (1 - even) / L + even * .42; hot = COIN if right else DEEP; warm = paint * max(.30, float(loud.mean()) ** .7)
    g = cairo.LinearGradient(x0 - .7, 0, x0 + 5.2, 0); [g.add_color_stop_rgba(s, *(mixed(rgb("#8D9BB8"), rgb(hot), paint)), k * (.16 * (1 - paint) + .62 * warm) * a) for s, k in ((0, .5), (.12, 1), (.45, .30), (1, 0))]
    c.save(); c.push_group(); c.set_source(g); c.rectangle(x0 - .7, y0 - .5, 6., h + 1.); c.fill(); m = cairo.LinearGradient(0, y0 - .5, 0, y0 + h + .5); [m.add_color_stop_rgba(s, 0, 0, 0, k) for s, k in ((0, 0), (.14, 1), (.86, 1), (1, 0))]; q = c.pop_group(); c.set_source(q); c.mask(m); c.restore()
    c.save(); t = rh * .78; k = loud * paint * (1 - even)
    for i, l in enumerate(L):
        if k[i] > .08: e = max(least, min(l * u, w + 1.)); glow(c, x0 + e / 2, y0 + h - (i + .5) * rh, max(e, t) * .75 + .45, hot, min(.75, .85 * k[i] ** .5) * (.45 if right else 1) * a)
    for i, l in enumerate(L):
        y = y0 + h - (i + .5) * rh; e = max(least, min(l * u, w + 1.)); col, o = hush(loud[i], right); col = mixed(WHITE, col, paint); o = (.86 + (o - .86) * paint) * a
        rounded(c, x0 + e / 2, y, e, t, .22 * t); g = cairo.LinearGradient(0, y + t / 2, 0, y - t / 2); [g.add_color_stop_rgba(s, *mixed(col, np.ones(3) if z > 0 else np.zeros(3), abs(z)), o) for s, z in ((0, .30), (.35, .06), (1, -.20))]; c.set_source(g); c.fill()
    if u > .055:
        c.set_line_cap(cairo.LINE_CAP_BUTT); ink(c, BG, .9 * a * clip01((u - .055) / .05)); c.set_line_width(min(.05, .16 * u))
        for i, l in enumerate(L):
            y = y0 + h - (i + .5) * rh
            for k in range(1, int(min(np.ceil(l) - 1, view + 1)) + 1): c.move_to(x0 + k * u, y - rh * .40); c.line_to(x0 + k * u, y + rh * .40)
        c.stroke()
    c.restore()

GROW = {k: np.array(RULE[k]["lost"]) for k in ("own", "same")}; SHRINK = np.array(RULE["own"]["right"])
def typical(t, rule="own", right=False): s = SHRINK if right else GROW[rule]; return float(np.interp(t, np.arange(len(s)), s))
def view_at(t):
    """How many lines the frame shows after t groups. The wall runs ahead and out of the frame, and our view draws back after it."""
    return max(44., 1.22 * typical(max(0., t - 26 * sm(400, 330, t))))


class Wall(Painted):
    """The two walls. Dials: t groups (0 to 400), paint, a, up (how visible the wall of right answers is), split (height of the line between the walls), even, ghost (the old wall behind, faint), typ (if above 0: a typical length set by hand), fix (if above 0: a fixed view)"""
    X0, SPAN = -6.55, 13.7
    def __init__(self, extra=None, **v): self.extra = extra; super().__init__(Wall.draw, live=False, z=-4, **(dict(t=0., paint=0., a=1., up=1., even=0., ghost=0., typ=0., fix=0., top=2.85, low=-2.62, cut=.57, drift=0.) | v))
    @property
    def view(self): return self["fix"] or view_at(self["t"])
    @property
    def length(self): return self["typ"] or typical(self["t"], "same" if self["even"] > .5 else "own")
    def x(self, lines): return self.X0 + lines * self.SPAN / self.view
    def draw(self, c, v):
        a, up = v["a"], v["up"]; gap = .62 * up; split = v["low"] + (v["top"] - v["low"]) * (1 - (1 - v["cut"]) * up)
        if v["ghost"] > .01: wall(c, typical(v["t"]), self.X0, v["low"], self.SPAN, split - v["low"], self.view, 1., False, a * v["ghost"])
        wall(c, self.length, self.X0, v["low"], self.SPAN, split - v["low"], self.view, v["paint"], False, a, 12 if up > .5 else 18, v["even"], drift=v["drift"])
        if up > .01: wall(c, typical(v["t"], right=True) if v["even"] < .5 else self.length, self.X0, split + gap, self.SPAN, v["top"] - split - gap, self.view, v["paint"], True, a * up, 8, v["even"], 8, v["drift"], .10)
        y = v["low"] - .12; stroke(c, [(self.X0, y), (self.X0 + self.SPAN, y)], .035, SOFT, .8 * a)
        for n in RULER:
            x = self.x(n)
            if x < self.X0 + self.SPAN: stroke(c, [(x, y), (x, y - .14)], .04, SOFT, .9 * a * self.seen(n))
        if self.extra: self.extra(self, c, v)
    def seen(self, n):
        """How visible a mark of the ruler is: it fades when its neighbours come too close or it leaves the window."""
        s = self.SPAN / self.view * STEPS[n]; edge = clip01((self.X0 + self.SPAN - .75 - self.x(n)) / .4); return clip01((s - 1.0) / .5) * edge
    def ruler(self):
        g = VGroup()
        for n in RULER:
            m = label(str(n), 0, 0, 36, SOFT); y = self["low"] - .60; m.move_to([0, y, 0]); m.add_updater(lambda q, n=n: q.set_x(min(self.x(n), 20)).set_opacity(self.seen(n))); g.add(m.update())
        return g
RULER = [10, 20, 30, 40, 50, 100, 200, 300, 400]; STEPS = {10: 10, 20: 10, 30: 10, 40: 10, 50: 10, 100: 50, 200: 100, 300: 100, 400: 100}


# ---------------------------------------------------------------- the real run
STEP = lambda q: np.interp
def real(what, run, step): s, v = zip(*REAL[(what, run)]); return float(np.interp(step, s, v))
OLD, NEW = "GRPO", "without the division"
_way = np.random.default_rng(3).uniform(.72, 1.28, 40)
def bundle(c, mean, x0, y0, u, h, n, right=False, a=1., paint=1., loud=.55, shift=0, room=99.):
    """n strips round an average length (in tokens). Their single lengths are ours; only the average is the paper's."""
    f = _way[shift:shift + n]; f = f / f.mean(); rh = h / n; col, o = shade(loud, right); col = mixed(WHITE, col, paint)
    for i in range(n): L = min(mean * f[i] * u, room); y = y0 + h - (i + .5) * rh; box(c, x0 + L / 2, y, L, .74 * rh, .07, col, o * a); s = .30 * rh; box(c, x0 + L - .42 * rh, y, s, s, .02, BG, .9 * a)


# ---------------------------------------------------------------- a group in its frame
def group(c, x, y, right, s, w, stretch=1., frame=1., a=1., arrows=0., glow_=0.):
    """Eight answers round the water line, `right` of them gold. s: units for one point, w: the width of the group. stretch: 0 plain distance, 1 divided by the spread. The frame is as tall as the spread on either side."""
    if a < .01: return
    m = right / 8; sp = (m * (1 - m)) ** .5; f = 1 + (1 / sp - 1) * stretch if sp > 0 else 1; b = w / 8
    if frame > .01:
        hh = max(.035, sp * f * s); box(c, x, y, w + .16, 2 * hh, .06, rgb("#C9A24A"), .10 * frame * a); rounded(c, x, y, w + .16, 2 * hh, .06); ink(c, COIN, .85 * frame * a); c.set_line_width(.045); c.stroke()
    for i in range(8):
        ok = i < right; d = ((1 if ok else 0) - m) * f * s; X = x - w / 2 + (i + .5) * b
        if abs(d) < .02: rect(c, X - .4 * b, y - .02, .8 * b, .04, COIN if ok else REDDISH, .9 * a); continue
        if glow_ > .01 and abs(d) > .6 * s: glow(c, X, y + d / 2, abs(d) * .9 + .2, COIN if ok else DEEP, .5 * glow_ * a)
        box(c, X, y + d / 2, .78 * b, abs(d), .03, COIN if ok else REDDISH, a)
    stroke(c, [(x - w / 2 - .12, y), (x + w / 2 + .12, y)], .05, WATER, .9 * a)
def height(right, s, stretch=1.):
    """Where the tallest column of a group ends, up and down."""
    m = right / 8; sp = (m * (1 - m)) ** .5; f = 1 + (1 / sp - 1) * stretch if sp > 0 else 1; return (1 - m) * f * s, -m * f * s


# ---------------------------------------------------------------- a thousand groups
def thousand(p, seed=11):
    """How many of the eight tries are right, for a thousand groups. The dark ones come out as often as they should: 663 at 1 in 20 and 923 at 1 in 100."""
    want = round(1000 * (1 - p) ** 8); r = np.random.default_rng(seed); wins = np.maximum(1, r.binomial(8, p * 1.6, 1000)); wins[r.permutation(1000)[:want]] = 0; return wins
CROWD = {20: thousand(.05), 100: thousand(.01)}
def crowd(c, wins, x0, y0, w, h, scan, a=1., cols=50, lit=1.):
    """A wall of small groups, two rows of four tries each. scan 0 to 1: they are judged from the left; those without a win go dark."""
    if a < .01: return
    rows = -(-len(wins) // cols); dx, dy = w / cols, h / rows; r = np.random.default_rng(4).integers(0, 8, len(wins)); grey, red = rgb("#8D94A6"), rgb("#7E2A38")
    for i, n in enumerate(wins):
        q, k = i % cols, i // cols; x, y = x0 + (q + .5) * dx, y0 + h - (k + .5) * dy; s = clip01(scan * (cols + 6) - q) / 1.; done = min(1., s / 3) if s else 0.
        done = clip01((scan * (cols + 4) - q) / 3); dark = n == 0
        rect(c, x - .43 * dx, y - .43 * dy, .86 * dx, .86 * dy, mixed(rgb("#262C3B"), rgb("#161922") if dark else rgb("#4B431F"), done), a)
        for j in range(8):
            jx, jy = x + (j % 4 - 1.5) * .20 * dx, y + (.5 - j // 4) * .36 * dy; win = (j - r[i]) % 8 < n; to = rgb(COIN) if win else rgb("#3A2A32") if dark else rgb("#8E4450")
            rect(c, jx - .075 * dx, jy - .13 * dy, .15 * dx, .26 * dy, mixed(grey, to, done), a)
        if not dark and done > .02: glow(c, x, y, .9 * dx, GOLD, .30 * done * lit * a)


# ---------------------------------------------------------------- the plate on a fingertip
def finger(c, x, y, a=1.):
    w = .50; g = cairo.LinearGradient(x - w, 0, x + w, 0); [g.add_color_stop_rgba(s, *rgb(k), a) for s, k in ((0, "#6E5A52"), (.35, "#D9B8A4"), (.65, "#C9A48F"), (1, "#57463F"))]
    c.set_source(g); c.move_to(x - w, -4.2); c.curve_to(x - w, y - 1.6, x - .92 * w, y - .12, x, y - .06); c.curve_to(x + .92 * w, y - .12, x + w, y - 1.6, x + w, -4.2); c.close_path(); c.fill(); [stroke(c, [(x - .34, y - q), (x, y - q - .06), (x + .34, y - q)], .025, "#6E5A52", .6 * a) for q in (1.25, 1.42)]


# ---------------------------------------------------------------- the staircase
REPAIRS = [("leave out what was cut off", 30, 36), ("more room for good answers", 36, 38), ("a penalty near the limit", 38, 41), ("same push for every line", 41, 42), ("skip the silent groups", 42, 50)]


# ---------------------------------------------------------------- the real run's chart
class Real(Painted):
    """Dials: s  how far the score is drawn, in steps    up  0 fills the frame, 1 a band at the top    g, r  the step of the two bundles    ga, ra  how visible they are    big: 1 the gold bundle fills the lower half    hot  the level part lights up    new, na  the same for the repaired run"""
    X0, X1, U, XS = -4.75, 6.2, .0036, -4.7
    def __init__(self, **v): super().__init__(Real.draw, live=False, z=-4, **(dict(a=1., big=0., s=0., up=0., g=0., r=0., ga=0., ra=0., hot=0., sa=1., new=0., na=0.) | v))
    def y(self, score): u = self["up"]; return mixed(-2.55, 1.95, u) + score / 26 * mixed(4.9, 1.25, u)
    def draw(self, c, v):
        a = v["a"] * v["sa"]; X = lambda s: self.X0 + (self.X1 - self.X0) * s / 144
        if a > .01:
            y0 = float(self.y(0)); stroke(c, [(self.X0, y0), (self.X1, y0)], .045, SOFT, .9 * a); stroke(c, [(self.X0, y0), (self.X0, float(self.y(26)))], .045, SOFT, .9 * a)
            for p in (10, 20): dashed(c, (self.X0, float(self.y(p))), (self.X1, float(self.y(p))), .025, SOFT, .45 * a * (1 - v["up"]))
            if v["s"] > .5:
                P = [(X(s), float(self.y(real("score", OLD, s)))) for s in np.linspace(0, v["s"], 90)]; g = cairo.LinearGradient(0, float(self.y(24)), 0, y0); g.add_color_stop_rgba(0, *rgb("#6B7690"), .40 * a); g.add_color_stop_rgba(1, *rgb("#6B7690"), .02 * a); c.set_source(g); c.move_to(P[0][0], y0); [c.line_to(*p) for p in P]; c.line_to(P[-1][0], y0); c.close_path(); c.fill()
                stroke(c, P, .30, INK, .12 * a); stroke(c, P, .10, INK, a); light(c, *P[-1], .13, INK, a)
                if v["hot"] > .01: Q = [p for p in P if p[0] > X(32)]; stroke(c, Q, .44, GOLD, .30 * v["hot"] * a); stroke(c, Q, .13, GOLD, v["hot"] * a)
        if v["ga"] > .01: bundle(c, real("right answers", OLD, v["g"]), self.XS, mixed(.22, -2.75, v["big"]), self.U * (1 + 1.5 * v["big"]), mixed(1.05, 3.5, v["big"]), 4, True, v["ga"] * v["a"], loud=.9)
        if v["ra"] > .01:
            bundle(c, real("wrong answers", OLD, v["r"]), self.XS, -2.95, self.U, 2.55, 8, False, v["ra"] * v["a"]); x = self.XS + 960 * self.U; dashed(c, (x, -3.02), (x, -.28), .05, INK, .8 * v["ra"] * v["a"])


# ---------------------------------------------------------------- a jar of paint
def jar(c, x, y, h, level=1., a=1., color=DEEP):
    """A glass with paint in it. level 0 to 1."""
    if a < .01: return
    w = .72 * h; box(c, x, y, w, h, .12 * h, "#1D2230", a)
    if level > .02:
        glow(c, x, y - .1 * h, .95 * h, color, .35 * level * a); q = (h - .14 * h) * level; box(c, x, y - h / 2 + .07 * h + q / 2, w - .14 * h, q, .06 * h, color, a); c.save(); c.translate(x, y - h / 2 + .07 * h + q); c.scale(1, .16); disc(c, 0, 0, w / 2 - .07 * h, mixed(rgb(color), np.ones(3), .3), a); c.restore()
    rounded(c, x, y, w, h, .12 * h); ink(c, SOFT, a); c.set_line_width(.05); c.stroke(); stroke(c, [(x - .30 * w, y - .28 * h), (x - .30 * w, y + .30 * h)], .05, INK, .35 * a); box(c, x, y + h / 2 + .03 * h, w * 1.12, .10 * h, .03 * h, SOFT, a)
