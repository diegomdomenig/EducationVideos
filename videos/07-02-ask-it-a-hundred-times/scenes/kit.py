"""Pieces shared by the scenes of 7.2. Everything is painted; only words are Manim text. The numbers on the slips are painted too, from the outlines of our font (`digits`).

    slip, Slips     one try, a small lit card with a number. Slips is a whole crowd of them that flies from one arrangement to the next
    piles           columns of slips whose heights may be any number, for votes that are drawn again and again
    wall            a hundred little votes at once
    gauge           the chance that the vote is right. Its number is a label, put up by the scene
    crate, pears    the first question        night, rider    the second one
White: nobody knows yet which are right. Gold edge: right. Red: wrong.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
from scipy.interpolate import PchipInterpolator
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; load = lambda n: json.loads((DATA / f"{n}.json").read_text()); HEARD = load("word_times"); VOTES = load("votes")
REDDISH = "#FF9AA3"; PEAR, PEAR2, CARD, CARDINK = "#A9C46C", "#6F8A3E", "#E9EAEE", "#22242C"; clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); mixed = lambda a, b, t: np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
sm = lambda a, b, t: float(ease(a, b, t)); V2 = lambda *p: np.array(p, float)


# ---- FadeIn and FadeOut for painted pictures, as in 4.2, 5.5 and 6.3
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
    if edge is not None: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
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



# ---------------------------------------------------------------- numbers on slips, from the outlines of our font
GLYPH = {}
def digits():
    """Load the outlines once, inside a scene, so that machines without the font find them among the scene's shapes."""
    if GLYPH: return
    for ch in "0123456789":
        m = words("8" + ch, 96, INK, "BOLD"); g = m[1]; foot, top = m[0].get_bottom()[1], m[0].get_top()[1]; h = top - foot; x0 = g.get_left()[0]
        GLYPH[ch] = (g.width / h, [((q[:, 0] - x0) / h, (q[:, 1] - foot) / h) for q in map(np.array, g.get_subpaths())])
def number(c, s, x, y, h, color, a=1.):
    """A number centred on (x, y), h tall."""
    if a < .02 or not GLYPH: return
    gap = .16; w = sum(GLYPH[d][0] for d in s) + gap * (len(s) - 1); at = x - w * h / 2; c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, color, a)
    for d in s:
        gw, paths = GLYPH[d]
        for X, Y in paths:
            c.move_to(at + X[0] * h, y - h / 2 + Y[0] * h)
            for k in range(0, len(X) - 3, 4): c.curve_to(*[z for q in (1, 2, 3) for z in (at + X[k + q] * h, y - h / 2 + Y[k + q] * h)])
            c.close_path()
        c.fill(); at += (gw + gap) * h
    c.restore()
_setup = VoiceScene.setup
def setup(self): _setup(self); digits()
VoiceScene.setup = setup


# ---------------------------------------------------------------- slips
def slip(c, x, y, w, h, s, turn=0., right=False, a=1., rot=0., lit=0.):
    """One try. turn: 0 white, 1 its true colour."""
    if a < .02: return
    c.save(); c.translate(x, y); c.rotate(rot); col = mixed(rgb(CARD), rgb("#FFF3B8") if right else rgb("#D9465A"), turn); lw = min(.05, .11 * h)
    if lit > .01: box(c, 0, 0, w + .16 * lit, h + .16 * lit, .2 * h, GOLD, .75 * lit * a)
    box(c, .025, -.03, w, h, .16 * h, "#000000", .35 * a); box(c, 0, 0, w, h, .16 * h, col, a, mixed(rgb("#9AA0B0"), rgb("#E8B93A") if right else rgb("#8E2435"), turn), lw); number(c, s, 0, 0, .58 * h, mixed(rgb(CARDINK), rgb(CARDINK) if right else rgb("#FFFFFF"), turn), a); c.restore()


class Slips(Painted):
    """A crowd of slips. names: the number on each, good: whether it's right. at: where they stand now, rows of x, y, w, h, rotation.
    move(places) flies them on; how='fall' drops them with a small bounce, 'arc' lifts them over each other. Dials: turn, a, dim (all but `keep`), sway."""
    def __init__(self, names, good, at, z=0, under=None, over=None, **v):
        self.names, self.good, self.p, self.q = list(names), np.array(good, bool), np.array(at, float), np.array(at, float); n = len(names); self.lag = np.zeros(n); self.how, self.keep, self.under, self.over, self.order = "slide", np.zeros(n, bool), under, over, np.arange(n); self.slot = None
        super().__init__(Slips.paint, z=z, **(dict(m=1., a=1., turn=0., dim=0., sway=0., lit=0.) | v))
    def where(self, m=None):
        m = self["m"] if m is None else m; u = np.clip((m * (1 + self.lag.max()) - self.lag), 0, 1)[:, None]
        if self.how == "fall": f = np.where(u < .8, (u / .8) ** 2, 1 - .05 * np.sin(np.pi * np.clip((u - .8) / .2, 0, 1))); g = ease(0, .7, u); r = self.p + (self.q - self.p) * g; r[:, 1] = (self.p + (self.q - self.p) * f)[:, 1]; return r
        g = ease(0, 1, u); r = self.p + (self.q - self.p) * g
        if self.how == "arc": r[:, 1] += (np.sin(np.pi * u) * (.45 + .10 * np.abs(self.q[:, :1] - self.p[:, :1])))[:, 0]; r[:, 4] += (np.sin(np.pi * u) * .25 * np.sign(self.q[:, :1] - self.p[:, :1]))[:, 0]
        return r
    def move(self, places, how="slide", lag=None, **k): self.p, self.q, self.how = self.where(), np.array(places, float), how; self.lag = np.zeros(len(self.p)) if lag is None else np.array(lag, float); self.v["m"].set_value(0.); return self.to("m", 1., **({"rate_func": linear} | k))
    def paint(self, c, v):
        if self.under: self.under(self, c, v)
        if v["a"] > .01:
            r = self.where(v["m"])
            if self.slot is not None: c.save(); c.rectangle(-8, self.slot, 16, 9); c.clip()
            for i in self.order:
                x, y, w, h, o = r[i]; s = v["sway"]; f = i * 2.4
                if abs(y) > 4.6: continue
                slip(c, x + s * .05 * np.sin(.9 * self.time + f), y + s * .09 * np.sin(1.3 * self.time + 1.7 * f), w, h, self.names[i], v["turn"], self.good[i], v["a"] * (1 - v["dim"] * (not self.keep[i])), o + s * .03 * np.sin(1.1 * self.time + f), v["lit"] * self.keep[i])
            if self.slot is not None: c.restore()
        if self.over: self.over(self, c, v)


def stack(kinds, xs, y0, w, h, order=None):
    """Places for slips of these kinds (0, 1, 2 ...), each kind on its own pile at xs[kind], in the order they arrive."""
    n, out = {}, np.zeros((len(kinds), 5))
    for i in (order if order is not None else range(len(kinds))): k = kinds[i]; out[i] = xs[k], y0 + h * (n.get(k, 0) + .5), w, .92 * h, 0; n[k] = n.get(k, 0) + 1
    return out
def grid(n, cols, dx, dy, w, h, y=0., seed=3, wild=.06):
    r = np.random.default_rng(seed); rows = -(-n // cols); return np.array([[(i % cols - (cols - 1) / 2) * dx + r.uniform(-.06, .06), y + ((rows - 1) / 2 - i // cols) * dy + r.uniform(-.05, .05), w, h, r.uniform(-wild, wild)] for i in range(n)])


# the votes shown, as drawn by experiments/votes.py
PEARS = ["327", "378", "357", "361", "109", "297", "317"]; HILL = ["15", "20"]
def ranked(first):
    """Number the wrong answers by the height of their pile, tallest first, so that 378 and 357 have the five."""
    n = [first.count(k) for k in range(max(first) + 1)]; o = sorted(range(1, len(n)), key=lambda k: -n[k]); new = {0: 0, **{k: i + 1 for i, k in enumerate(o)}}; return [new[k] for k in first]
KP, KH = ranked(VOTES["pears"]["first"]), VOTES["hill"]["first"]
NP, NH = [PEARS[k] for k in KP], [HILL[k] for k in KH]; GP, GH = [k == 0 for k in KP], [k == 0 for k in KH]


def piles(c, counts, xs, y0, w, h, turn=1., a=1., dim=0., good=0, names=None):
    """Columns of slips with any heights, also between whole numbers."""
    for k, (n, x) in enumerate(zip(counts, xs)):
        al = a * (1 - dim * (k != good)); full = int(n + 1e-6); [slip(c, x, y0 + h * (i + .5), w, .92 * h, names[k] if names else "", turn, k == good, al) for i in range(full)]
        if n - full > .03: slip(c, x, y0 + h * (full + .5), w, .92 * h, "", turn, k == good, al * (n - full))


def wall(c, counts, won, grow, tint, x=0., y=0., dx=1.28, dy=.735, a=1.):
    """Ten by ten little votes. grow 0 to 1: their piles rise, at slightly different speeds. tint 0 to 1: gold or red, in a wave."""
    for i, (n, ok) in enumerate(zip(counts, won)):
        X, Y = x + (i % 10 - 4.5) * dx, y + (4.5 - i // 10) * dy; k = sm(0, 1, tint * 2.2 - (i % 10 + i // 10) / 15); g = sm(0, 1, grow * 1.5 - .5 * ((i * 37) % 100) / 100); col = GOLD if ok else WRONG
        box(c, X, Y, dx * .92, dy * .90, .07, mixed(rgb("#1B1F2B"), rgb("#4B431F") if ok else rgb("#7A2130"), k), a, mixed(rgb(EDGE), rgb(col), k), .022 + .014 * k); m = len(n); w = dx * .80 / m; s = dy * .76 / 28
        for j, q in enumerate(n): top = max(n) == q; rect(c, X - dx * .40 + j * w + .1 * w, Y - dy * .38, .8 * w, max(.02, s * min(q, 28) * g), mixed(rgb("#C6CBD8"), rgb(GOLD) if j == 0 else rgb(REDDISH), k), a)


def gauge(c, x, y, r, v, a=1., color=INK):
    """A half dial from 0 to 1 with a needle."""
    if a < .01: return
    lw = .17 * r; c.set_line_cap(cairo.LINE_CAP_BUTT); ink(c, "#2A2F3D", a); c.set_line_width(lw); c.new_sub_path(); c.arc(x, y, r, 0, np.pi); c.stroke(); ink(c, color, a); c.set_line_width(lw)
    if v > .004: c.new_sub_path(); c.arc(x, y, r, np.pi * (1 - v), np.pi); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(11): t = np.pi * (1 - k / 10); d = V2(np.cos(t), np.sin(t)); stroke(c, [V2(x, y) + d * r * .80, V2(x, y) + d * r * (.70 if k % 5 == 0 else .75)], .025, SOFT, a)
    t = np.pi * (1 - v); d = V2(np.cos(t), np.sin(t)); glow(c, *(V2(x, y) + d * r), .5 * r, color, .5 * a); stroke(c, [V2(x, y), V2(x, y) + d * r * .92], .055 * r + .02, INK, a); disc(c, x, y, .09 * r, INK, a)


# ---------------------------------------------------------------- the first question
def pear(c, x, y, s, a=1., bad=0., rot=0.):
    if a < .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); col = mixed(rgb(PEAR), rgb("#8A4A45"), bad); g = cairo.RadialGradient(-.12, -.08, .02, 0, -.1, .5); g.add_color_stop_rgba(0, *np.minimum(1, col * 1.25), a); g.add_color_stop_rgba(1, *(col * .72), a)
    c.move_to(0, .46); c.curve_to(.20, .46, .16, .16, .26, .02); c.curve_to(.44, -.22, .26, -.50, 0, -.50); c.curve_to(-.26, -.50, -.44, -.22, -.26, .02); c.curve_to(-.16, .16, -.20, .46, 0, .46); c.close_path(); c.set_source(g); c.fill()
    stroke(c, [(0, .44), (.05, .60)], .05, "#7A5A36", a); c.move_to(.05, .52); c.curve_to(.16, .66, .28, .62, .32, .54); c.curve_to(.2, .48, .12, .48, .05, .52); ink(c, PEAR2 if bad < .5 else "#5B3A36", a); c.fill()
    if bad > .4: disc(c, .10, -.18, .08, "#4A2624", a * bad); disc(c, -.10, -.30, .05, "#4A2624", a * bad)
    c.restore()
BADSET = set(np.random.default_rng(5).choice(126, 17, replace=False).tolist())
def crates(c, t, come=9., rot=0., drop=0., cx=0., cy=0., s=1., a=1.):
    """Nine crates, fourteen pears in each. rot: the seventeen bad ones go brown; drop: they fall out."""
    for i in range(9):
        k = sm(0, 1, come - i); X, Y = cx + s * (i % 3 - 1) * 4.45, cy + s * (1 - i // 3) * 1.92 + (1 - k) * 1.2
        if k < .02: continue
        box(c, X, Y, 4.15 * s, 1.72 * s, .10 * s, "#3A2E22", a * k, "#8A6A45", .05 * s); [stroke(c, [(X - 2.0 * s, Y + d * s), (X + 2.0 * s, Y + d * s)], .02 * s, "#5A4632", a * k) for d in (-.42, .0, .42)]
        for j in range(14):
            n = 14 * i + j; bad = n in BADSET; x, y = X + s * (j % 7 - 3) * .56, Y + s * (.38 - .80 * (j // 7)) + .02 * np.sin(1.6 * t + n)
            if bad: q = max(0., drop * 1.6 - .6 * ((n * 7) % 17) / 17); y -= 11 * q * q; x += .8 * q * (1 if n % 2 else -1)
            if y > -4.8: pear(c, x, y, .66 * s, a * k, sm(0, 1, rot * 1.6 - .6 * ((n * 11) % 17) / 17) if bad else 0., .10 * np.sin(n * 2.1) + (3 * max(0, drop) if bad else 0))


# ---------------------------------------------------------------- the second question
def height(x): return -2.75 + 3.7 * np.exp(-(x / 3.5) ** 2) + .25 * np.sin(.9 * x + .6)
RX = np.linspace(-7.4, 7.4, 220)
STARS = np.random.default_rng(8).uniform([-7.1, -1., 0], [7.1, 4., 1], (130, 3))
def night(c, t, a=1., dy=0.):
    for x, y, z in STARS: disc(c, x, y, .012 + .02 * z, INK, a * (.25 + .5 * z * (.6 + .4 * np.sin(t * 1.5 + 9 * z + x))))
    far = [(x, -1.6 + 1.1 * np.sin(.55 * x + 1) + .5 * np.sin(1.3 * x) + dy) for x in RX]; shape(c, [(-7.4, -4.2), *far, (7.4, -4.2)], "#1A1F2D", a); top = [(x, height(x) + dy) for x in RX]; g = cairo.LinearGradient(0, 2 + dy, 0, -4); g.add_color_stop_rgba(0, .30, .35, .47, a); g.add_color_stop_rgba(1, .10, .12, .18, a); c.move_to(-7.4, -4.3); [c.line_to(*p) for p in top]; c.line_to(7.4, -4.3); c.close_path(); c.set_source(g); c.fill()
    stroke(c, top, .20, "#59617A", a); c.set_dash([.22, .24]); stroke(c, top, .03, "#D8DCE8", .8 * a); c.set_dash([])
def rider(c, x, dy=0., s=1., a=1., t=0., back=1):
    """A cyclist with a lamp, on the road at x."""
    e = .05; y = height(x) + dy; ang = np.arctan2(height(x + e) - height(x - e), 2 * e); c.save(); c.translate(x, y + .10); c.rotate(ang); c.scale(s, s); lamp = V2(.52, .52); g = cairo.LinearGradient(.5, 0, 3.0, 0); k = rgb(GOLD); g.add_color_stop_rgba(0, *k, .55 * a); g.add_color_stop_rgba(1, *k, 0); c.move_to(*lamp); c.line_to(3.0, .95); c.line_to(3.0, -.05); c.close_path(); c.set_source(g); c.fill(); wheel = 5 * t
    for wx in (-.42, .42):
        ink(c, INK, a); c.set_line_width(.055); c.new_sub_path(); c.arc(wx, .27, .27, 0, 7); c.stroke(); [stroke(c, [(wx, .27), (wx + .25 * np.cos(wheel + q), .27 + .25 * np.sin(wheel + q))], .02, SOFT, a) for q in (0, 2.09, 4.19)]
    for q in ([(-.42, .27), (-.05, .30), (.30, .66), (-.18, .66), (-.42, .27)], [(-.05, .30), (-.18, .72)], [(.42, .27), (.30, .74), (.42, .80)]): stroke(c, q, .05, SOFT, a)
    leg = .12 * np.sin(wheel); stroke(c, [(-.18, .80), (.08 + leg * .4, .58), (-.03 + leg, .26 + .10 * np.cos(wheel))], .09, INK, a); stroke(c, [(-.18, .80), (.10, 1.20), (.40, .82)], .10, INK, a); disc(c, .20, 1.38, .14, INK, a); glow(c, *lamp, .5, GOLD, .9 * a); disc(c, *lamp, .07, "#FFFBEA", a); c.restore()


def calculator(c, x, y, h, lamp, a=1., wrong=0.):
    """The checker of 5.4. lamp 0 to 1: gold. wrong 0 to 1: the red cross on its display."""
    if a < .01: return
    w = h * .74; glow(c, x, y, h * .95, GOLD if lamp > .3 else INK, (.10 + .30 * lamp) * a); box(c, x, y, w, h, .09 * h, "#262C3B", a, SOFT, .018 * h); box(c, x, y + .27 * h, w * .82, .30 * h, .03 * h, "#0B0D13", a)
    for i in range(4):
        for j in range(4): box(c, x + (i - 1.5) * w * .205, y + .02 * h - j * .135 * h, w * .155, .095 * h, .02 * h, "#4A5268" if i < 3 else "#7C8496", a)
    lx, ly = x, y + .27 * h; disc(c, lx, ly, .105 * h, "#222838", a)
    if lamp > .01: glow(c, lx, ly, .42 * h, GOLD, .95 * lamp * a); disc(c, lx, ly, .105 * h, GOLD, lamp * a)
    if wrong > .01: cross(c, lx, ly, .085 * h, wrong * a, .028 * h)


class Axes:
    """A plain chart: x and y in data units to the frame. Labels are added by the scene."""
    def __init__(self, x0, x1, y0, y1, u0=0., u1=1., v0=0., v1=1.): self.__dict__.update(locals())
    def at(self, u, v): return V2(self.x0 + (self.x1 - self.x0) * (u - self.u0) / (self.u1 - self.u0), self.y0 + (self.y1 - self.y0) * (v - self.v0) / (self.v1 - self.v0))
    def frame(self, c, a=1., lines=(), ticks=()):
        for v in lines: stroke(c, [self.at(self.u0, v), self.at(self.u1, v)], .015, "#39405A", a)
        stroke(c, [(self.x0, self.y1 + .15), (self.x0, self.y0), (self.x1 + .15, self.y0)], .045, SOFT, a); [stroke(c, [self.at(u, self.v0), self.at(u, self.v0) - (0, .13)], .04, SOFT, a) for u in ticks]
def line(c, ax, us, vs, upto, color, w=.11, a=1., dash=False, head=True):
    """The part of a line up to u = upto, with a bright head."""
    f = PchipInterpolator(us, vs); hi = min(upto, us[-1])
    if hi <= us[0] or a < .01: return None
    U = np.linspace(us[0], hi, 160); P = [ax.at(u, f(u)) for u in U]; stroke(c, P, w * 2.6, color, .16 * a); (dashed if dash else stroke)(c, P, w, color, a)
    if head: glow(c, *P[-1], .55, color, .8 * a); disc(c, *P[-1], .13, INK, a)
    return P[-1]


# ---------------------------------------------------------------- 128 real questions, Brown et al. 2024, Figure 8
SKY = load("sorted_questions"); FOUR = [i for i, (p, _) in enumerate(SKY) if 39 < p < 41]
DROP = np.random.default_rng(3).random(150)
class Skyline(Painted):
    """One bar for each question. grow: they rise from the left; scan: a light colours them, gold if the vote found the answer; zoom 0 to 1: onto the bars around `mid`,
    `span` of them wide; only: all but the four neighbours step back; half, forty: dashed lines at 50 and 40 percent; rain: tries falling on the plots; one: one bar is lifted out."""
    FOOT, TALL = -3.0, 5.7
    def __init__(self, mid=np.mean(FOUR), span=11., z=0, **v): self.mid, self.span = float(mid), span; super().__init__(Skyline.paint, z=z, **(dict(a=1., grow=0., scan=0., zoom=0., only=0., half=0., forty=0., rain=0., one=0.) | v))
    def x(self, i, z=None): z = self["zoom"] if z is None else z; w = np.exp(mixed(np.log(12.8 / 128), np.log(12.4 / self.span), z)); c0 = mixed(63.5, self.mid, z if z >= 1 else 1 - (1 - z) * (12.8 / 128) / w); return (i - c0) * w, w
    def tall(self): return self.TALL * (1 + .5 * self["zoom"])
    def y(self, p): return self.FOOT + self.tall() * p / 100
    def early(self): return .8 * (1 - (1 - min(1., self.time / 14.5)) ** 1.5)
    def paint(self, c, v):
        a = v["a"]; t = self.time
        if a < .01: return
        for i, (p, ok) in enumerate(SKY):
            x, w = self.x(i, v["zoom"])
            if abs(x) > 7.6: continue
            b = self.early(); g = b + (1 - b) * sm(0, 1, v["grow"] * 1.6 - .6 * i / 128); k = sm(0, 1, (v["scan"] * 1.08 - i / 128) * 14); col = mixed(rgb("#D5D9E4"), rgb(GOLD) if ok else rgb(WRONG), k); four = i in FOUR; al = a * (1 - .78 * v["only"] * (not four)) * (1 - .6 * v["one"] * (i != 70)); h = max(.035, self.tall() * p / 100 * g)
            if four and v["only"] > .1: glow(c, x, self.FOOT + h, w * 1.1, col, .45 * v["only"] * a)
            rect(c, x - w * .44, self.FOOT - .10, w * .88, .07, "#59617A", al); rect(c, x - w * .43, self.FOOT, w * .86, h, col, al)
            if i == 70 and v["one"] > .01: glow(c, x, self.FOOT + h / 2, .9, INK, .6 * v["one"] * a); rect(c, x - w * .8, self.FOOT, w * 1.6, h + .02, "#FFFFFF", v["one"] * a)
        if 0 < v["scan"] < 1: X = self.x(v["scan"] * 128, v["zoom"])[0]; [rect(c, X - .5 + .1 * j, self.FOOT, .1, self.TALL + .4, "#FFFFFF", .035 * j * a) for j in range(6)]
        if v["rain"] > .01:
            for j in range(90): u = (t * (.55 + .35 * float(DROP[-j])) + 7 * float(DROP[(j * 7) % 150])) % 1.; k = int(DROP[j] * 128); X = self.x(k)[0]; top = self.y(SKY[k][0] * self.early()) + .2; slip(c, X, 4.4 - (4.4 - top) * u * u, .66, .38, "", a=v["rain"] * a * min(1, (1 - u) * 8))
        for key, p in (("half", 50), ("forty", 40)):
            if v[key] > .01: dashed(c, [(-6.6, self.y(p)), (-6.6 + 13.2 * v[key], self.y(p))], .06, INK, .9 * a, (.22, .18))
COV = load("coverage")
def logged(k): return [np.log10(max(1., n)) for n, _ in COV[k]], [p / 100 for _, p in COV[k]]
