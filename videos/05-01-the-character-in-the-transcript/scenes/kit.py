"""Pieces shared by the scenes of 5.1. The first part (the clock, labels, painting) comes from 4.7.

    Painted      a full-frame picture repainted from its numbers; "a" is its light, so it fades like anything else
    wall         a hundred replies as small pages, five rows of twenty, from data/documents.json, with a camera that can dive in
    machine      the model; frog, person, temple: drawings
    leaf, para   a lit page that fills the frame, and words on it
    TOK          the 28 tokens of Llama 3's strip, with their speakers
Visitor green, assistant white, system grey. Gold is the thing that matters. Red cuts. No blue: no river is shown.
"""
import json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

read = lambda n: json.loads((DATA / n).read_text())
HEARD = read("word_times.json"); TEAM = ThreadPoolExecutor(3)
SOFT, PANEL, EDGE, DARK, LEAF = "#B9C0D0", "#1B1F2B", "#59617A", "#0E1017", "#EFE9DB"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); clip01 = lambda x: float(np.clip(x, 0, 1)); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, t: a + (b - a) * t
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


class S(TimedScene):
    """self.on("c1", "minus") waits until a word is spoken; self.left(...) is the time until it."""
    T, sid = {}, ""
    def t(self, line, word=None, nth=1, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) < nth: raise SystemExit(f"{self.sid} {line}: no '{word}' number {nth} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[nth - 1] + d
    def on(self, line, word=None, nth=1, d=-.15): self.until(self.t(line, word, nth, d))
    def left(self, line, word=None, nth=1, d=-.1, least=.4): return max(least, self.t(line, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[m.to("a", 0) if isinstance(m, Painted) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def close(self, end, t=.35):
        self.until(end - t - .05); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=t); print("animations:", self.renderer.num_plays)


def _under(t): return VGroup(Rectangle(width=t.width + .24, height=t.height + .16, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to(t), t).set_z_index(20)
def tag(s="illustration"): return _under(words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT))
def src(s): return _under(cite(s))
def left_of(s, x, y, size=28, color=INK, weight="SEMIBOLD"): return typed([s], x, y, size, 0, color, weight)[0]
def pop(m, s=1.15, t=.45): return m.animate(rate_func=there_and_back, run_time=t).scale(s)
def redraw(f): return always_redraw(f)
def plate(s, x, y, size=28, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .16, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color=DARK, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(12)
def cross(x, y, r=.4, w=10): return VGroup(*[Line(A(x - r, y - s * r), A(x + r, y + s * r), color=WRONG, stroke_width=w) for s in (1, -1)]).set_z_index(14)


# ---------------------------------------------------------------- painting
class Painted(ImageMobject):
    def __init__(self, fn, z=-5, live=False, **v):
        v = dict(a=1., **v) if "a" not in v else v; self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(z); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not (self.live and self["a"] > .003): return self
        self.last = now; al = clip01(self["a"])
        if al < .003: self.pixel_array = np.zeros((self.H, self.W, 4), np.uint8); return self
        self.pixel_array = self.paint(al); return self
    def paint(self, al):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); o = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(o, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = o * al
        list(TEAM.map(part, range(0, self.H, 40))); return out


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), clip01(a))
def stroke(c, pts, w, color, a=1.):
    if a < .004 or len(pts) < 2: return
    ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def shine(c, pts, w, color, a=1.): stroke(c, pts, w * 5, color, .07 * a); stroke(c, pts, w * 2.6, color, .13 * a); stroke(c, pts, w, color, a)
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def disc(c, x, y, r, color, a=1.): ink(c, color, a); c.new_path(); c.arc(x, y, r, 0, 7); c.fill()
def light(c, x, y, r, color, a=1.): [disc(c, x, y, r * k, color, a * .05) for k in (3.4, 2.7, 2.1, 1.6)]; disc(c, x, y, r, color, a)
def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)): c.arc(cx, cy, r, a * np.pi, (a + .5) * np.pi)
    c.close_path()
def box(c, x, y, w, h, r, fill, edge=None, a=1., lw=.02):
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill_preserve() if edge else c.fill()
    if edge: ink(c, edge, a); c.set_line_width(lw); c.stroke()
def dashes(c, a, b, w, color, o=1., on=.12, off=.1): ink(c, color, o); c.set_line_width(w); c.set_dash([on, off]); c.move_to(*a[:2]); c.line_to(*b[:2]); c.stroke(); c.set_dash([])



DOCS = read("documents.json"); VIS, ASS, SYS, GRN, MUT = "#8FE0A6", "#F5F5F5", "#8A93A8", "#1F6B43", "#77705F"
first = lambda name, r: r if name == "bare" else r.split("\n\nVisitor")[0]
PARIS = {n: np.array(["Paris" in first(n, r) for r in DOCS[n]["replies"]]) for n in ("bare", "assistant", "guard")}
assert [int(PARIS[n].sum()) for n in PARIS] == [17, 28, 6]
ASKS = np.array(["Visitor" in r for r in DOCS["assistant"]["replies"]]); assert ASKS.sum() == 99


# ---------------------------------------------------------------- the wall: 20 across, 5 down
CW, CH = .70, 1.42; PW, PH = .60, 1.28
def cell(k): return -6.65 + CW * (k % 20), 3.1 - CH * (k // 20)
def _lines(text, n=17):
    """Words of a reply as (row, start, length) in letters, wrapped like on a narrow page."""
    out, row, x = [], 0, 0
    for par in text.replace("<|endoftext|>", "").split("\n"):
        for w in par.split():
            if x and x + len(w) > n: row, x = row + 1, 0
            out.append((row, x, min(len(w), n - x))); x += len(w) + 1
        if x: row, x = row + 1, 0
    return out
WORDS = {}
for _n in PARIS: WORDS[_n] = [(_lines(first(_n, r)), _lines("Visitor: " + r.split("\n\nVisitor")[1][1:]) if _n != "bare" and "\n\nVisitor" in r else []) for r in DOCS[_n]["replies"]]
def wall(c, name, grow=1., gold=0., ask=0., cam=(0, 0, 1), a=1., dim=0.):
    """grow: how much of every reply is written. gold lights those that mention Paris; ask writes the visitor's next line in green (0 to 1, page after page)."""
    cx, cy, z = cam; c.save(); c.scale(z, z); c.translate(-cx, -cy); head = 0 if name == "bare" else 3; order = np.random.default_rng(3).permutation(100)
    for k in range(100):
        x, y = cell(k)
        if abs(x - cx) * z > 8.2 or abs(y - cy) * z > 5.6: continue
        g = gold * PARIS[name][k]; col = rgb(LEAF) * (1 - g) + rgb(GOLD) * g; o = a * (1 - dim * (1 - PARIS[name][k]))
        if g > .02: [rect(c, x - PW / 2 - .02 * j, y - PH / 2 - .02 * j, PW + .04 * j, PH + .04 * j, GOLD, .10 * g * a) for j in (1, 2)]
        rect(c, x - PW / 2, y - PH / 2, PW, PH, col, o); L, V = WORDS[name][k]; u = (PW - .10) / 17; x0 = x - PW / 2 + .05; y0 = y + PH / 2 - .09
        if name == "bare": rect(c, x0, y0 - .03, .44, .045, "#22242C", o); y0 -= .12
        else:
            for r in range(6): rect(c, x0, y0 - .03 - .062 * r, (.44, .36, .47, .40, .30, .24)[r], .026, "#A8A08C", o)
            y0 -= .43
        n = int(np.ceil(len(L) * grow)); ink(c, "#3A3B44", o)
        for r, s, w in L[:n]:
            if y0 - .062 * r > y - PH / 2 + .07: c.rectangle(x0 + s * u, y0 - .062 * r - .03, max(.6, w - .2) * u, .034)
        c.fill(); f = clip01(ask * 100 - order[k]) if ask < 1 else 1.
        if V and f > 0:
            y1 = y0 - .062 * (L[-1][0] + 1.8 if L else 1); ink(c, GRN, o * f)
            for r, s, w in V[:14]:
                if y1 - .062 * r > y - PH / 2 + .07: c.rectangle(x0 + s * u, y1 - .062 * r - .03, max(.6, w - .2) * u, .040 if r == 0 else .034)
            c.fill()
            if y1 > y - PH / 2 + .1: rect(c, x0 - .025, y1 - .042, 8.2 * u, .06, "#2FA565", .9 * o * f)
    c.restore()


ORDER = np.random.default_rng(12).permutation(100)
def block(c, x, y, s, n, a=1., up=1.):
    """A hundred dots, ten by ten and s wide, n of them gold: a wall seen from far away."""
    g = s / 10
    for k in range(100):
        i, j = ORDER[k] % 10, ORDER[k] // 10; on = clip01(n * up - k); px, py = x - s / 2 + g * (i + .5), y - s / 2 + g * (j + .5)
        if on > 0: disc(c, px, py, g * .62, GOLD, .16 * a * on)
        disc(c, px, py, g * .37, rgb("#4B5368") * (1 - on) + rgb(GOLD) * on, a)


# ---------------------------------------------------------------- the model
_m = np.random.default_rng(5).uniform(0, 1, (24, 40))
def machine(c, x, y, w, h, t=0., a=1., lit=1., floors=8, stir=0.):
    """The model as a tower of numbers, its middle at x, y. lit: how awake it is. stir > 0: its numbers are changing."""
    if a < .004: return
    [box(c, x - w / 2 - .12 * k, y - h / 2 - .12 * k, w + .24 * k, h + .24 * k, .2 + .1 * k, INK, None, .022 * a * lit) for k in (1, 2, 3, 4)]
    box(c, x - w / 2, y - h / 2, w, h, .16, "#171A24", INK, a, .045); f = (h - .24) / floors; nx = max(6, int(w / .19)); g = (w - .30) / nx; ny = max(2, int(f * .8 / .17))
    for i in range(floors):
        y0 = y - h / 2 + .12 + f * i; wave = np.exp(-((((t * .42) % 1.25) - .1 - i / floors) / .09) ** 2)
        for r in range(ny):
            for j in range(nx):
                q = _m[(i * ny + r) % 24, j % 40]; s = .5 + .5 * np.sin(q * 40 + t * (1.0 + 7 * stir) * (.5 + q)); b = (.16 + .5 * q * (.55 + .45 * s)) * (.35 + .65 * lit) + .35 * wave * lit * (q > .4)
                gold = lit * wave * (q > .72) + stir * (s > .8); col = rgb(INK) * (1 - min(1, gold)) + rgb(GOLD) * min(1, gold); rect(c, x - w / 2 + .15 + g * j + .02, y0 + f * .10 + r * f * .8 / ny + .015, g - .04, f * .8 / ny - .03, col, min(1., b + .5 * min(1, gold)) * a)


# ---------------------------------------------------------------- drawings
def frog(c, x, y, s=1., t=0., a=1., look=0., wreath=1., mouth=0.):
    """A frog who sits facing us, its feet at x, y, about 2.3 s high. It breathes and blinks."""
    if a < .004: return
    c.save(); c.translate(x, y); c.scale(s, s); b = .03 * np.sin(2.4 * t); G, D, L_ = "#6FBF73", "#3F8F55", "#CDEBB4"
    def oval(px, py, rx, ry, col, o=1.): ink(c, col, o * a); c.save(); c.translate(px, py); c.scale(rx, ry); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    oval(0, .02, 1.45, .12, "#000000", .22)
    for q in (-1, 1): oval(q * .92, .52, .52, .50, D); oval(q * 1.02, .10, .50, .13, D)
    oval(0, .80 + b / 2, .92, .82 + b, G); oval(0, .62 + b / 2, .62, .58 + b, L_)
    for q in (-1, 1): stroke(c, [(q * .42, .75), (q * .52, .12)], .20, G, a); oval(q * .56, .08, .26, .10, G)
    oval(0, 1.52 + b, .98, .52, G); [oval(q * .52, 1.96 + b, .31, .32, G) for q in (-1, 1)]; wink = 1 - np.exp(-(((t % 3.7) - 3.2) / .07) ** 2)
    for q in (-1, 1):
        oval(q * .52, 1.99 + b, .22, .23 * wink + .02, "#FBF8EF" if wink > .3 else D)
        if wink > .3: oval(q * .52 + .08 * look, 1.98 + b, .10, .13 * wink, "#16181F"); oval(q * .52 + .08 * look + .03, 2.04 + b, .035, .035, "#FFFFFF")
    if mouth > .02: oval(0, 1.36 + b, .34, .16 * mouth, "#7A2E3A")
    ink(c, "#2B6B40", a); c.set_line_width(.05); c.new_path(); c.save(); c.translate(0, 1.62 + b); c.scale(1, .42); c.arc_negative(0, 0, .60, -.25, -np.pi + .25); c.restore(); c.stroke()
    if wreath > .01:
        ink(c, "#B98A2E", a * wreath)
        for q in (-1, 1):
            for i in range(6): an = np.pi / 2 - q * (.16 + .2 * i); px, py = .78 * np.cos(an), 1.70 + b + .62 * np.sin(an); c.save(); c.translate(px, py); c.rotate(an - q * 2.0); c.scale(.17, .065); c.new_path(); c.arc(0, 0, 1, 0, 7); c.restore(); c.fill()
    c.restore()


def temple(c, x, y, s=1., a=1., color="#8C8370", fill="#C9C0AB"):
    """A Greek temple, its steps at y, 6 s wide."""
    if a < .004: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3): rect(c, -3.1 + .16 * k, .15 * k, 6.2 - .32 * k, .15, fill, a); stroke(c, [(-3.1 + .16 * k, .15 * (k + 1)), (3.1 - .16 * k, .15 * (k + 1))], .025, color, a)
    for i in range(7):
        px = -2.42 + .807 * i; rect(c, px - .17, .45, .34, 2.1, fill, a); [stroke(c, [(px + d, .52), (px + d, 2.48)], .018, color, .8 * a) for d in (-.15, -.05, .05, .15)]; rect(c, px - .25, 2.52, .5, .12, color, a)
    rect(c, -2.85, 2.64, 5.7, .34, fill, a); stroke(c, [(-2.85, 2.64), (2.85, 2.64)], .03, color, a); stroke(c, [(-2.85, 2.98), (2.85, 2.98)], .03, color, a); ink(c, fill, a); c.move_to(-3.0, 2.98); c.line_to(0, 4.0); c.line_to(3.0, 2.98); c.close_path(); c.fill_preserve(); ink(c, color, a); c.set_line_width(.045); c.stroke(); c.restore()


def person(c, x, y, s=1., kind="visitor", a=1., t=0., talk=0., paper=False):
    """A figure cut from card, its foot at x, y, 3 s high: visitor (green), assistant (white), guard (grey, with a helmet and a spear), human (the visitor of 2021)."""
    if a < .004: return
    col = dict(visitor=VIS, human=VIS, assistant=INK, guard="#A9B2C6")[kind]; dark = rgb(col) * .55 + rgb(BG) * .15; c.save(); c.translate(x, y); c.scale(s, s); b = .025 * np.sin(2 * t + (kind == "visitor")) + .05 * talk * np.sin(11 * t)
    def body(o, q, k):
        ink(c, k, o * a); c.new_path(); c.move_to(-.95 - q, 0); c.curve_to(-1.0 - q, 1.35 + q, -.55, 1.62 + q, 0, 1.62 + q); c.curve_to(.55, 1.62 + q, 1.0 + q, 1.35 + q, .95 + q, 0); c.close_path(); c.fill(); c.new_path(); c.arc(0, 2.28 + b, .62 + q, 0, 7); c.fill()
    [body(.05 + .05 * talk, q, col) for q in (.24, .16, .09)]; body(1., 0., col); e = "#16181F"
    if kind == "guard":
        ink(c, "#6D778E", a); c.new_path(); c.arc(0, 2.36 + b, .72, 0, np.pi); c.close_path(); c.fill(); rect(c, -.86, 2.28 + b, 1.72, .15, "#4C556A", a); rect(c, -.07, 3.0 + b, .14, .34, GOLD, a); stroke(c, [(1.35, 0), (1.35, 3.2)], .09, "#8C7A5C", a); ink(c, INK, a); c.move_to(1.35, 3.75); c.line_to(1.15, 3.15); c.line_to(1.55, 3.15); c.close_path(); c.fill()
        for q in (-1, 1): stroke(c, [(q * .12, 2.12 + b), (q * .38, 2.22 + b)], .06, e, a); disc(c, q * .24, 2.03 + b, .055, e, a)
        stroke(c, [(-.2, 1.80 + b), (0, 1.86 + b), (.2, 1.80 + b)], .055, e, a)
    else:
        for q in (-1, 1): disc(c, q * .22, 2.36 + b, .06, e, a)
        if talk > .05: ink(c, e, a); c.save(); c.translate(0, 2.14 + b); c.scale(.23, .07 + .17 * talk * abs(np.sin(9 * t))); c.new_path(); c.arc(0, 0, 1, np.pi, 2 * np.pi); c.close_path(); c.restore(); c.fill()
        else: ink(c, e, a); c.set_line_width(.05); c.new_path(); c.arc(0, 2.22 + b, .22, -np.pi * .82, -np.pi * .18); c.stroke()
        if kind == "assistant": ink(c, "#B98A2E", a); c.move_to(0, 1.42); c.line_to(-.26, 1.55); c.line_to(-.26, 1.29); c.close_path(); c.move_to(0, 1.42); c.line_to(.26, 1.55); c.line_to(.26, 1.29); c.close_path(); c.fill()
    c.restore()


# ---------------------------------------------------------------- lit pages with words
def leaf(x=0., y=.2, w=13.7, h=7.0, z=0, color=LEAF): return VGroup(Rectangle(width=w, height=h, stroke_width=0, fill_color="#000000", fill_opacity=.4).move_to([x + .1, y - .1, 0]), Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to([x, y, 0])).set_z_index(z)
def para(lines, x, y, size=40, color=PENCIL, gap=None, weight="SEMIBOLD", z=3, right=6.35):
    """Words on paper. Lines that would run past the right margin make the whole paragraph a little smaller."""
    g = typed(lines, x, y, size, gap or size * .0185, color, weight); w = g.get_right()[0] - x
    return (g.scale((right - x) / w, about_point=A(x, y)) if x + w > right else g).set_z_index(z)
def letters(g, t, **k): return LaggedStart(*[FadeIn(ch) for l in g for ch in l], lag_ratio=.3, run_time=t, **k)
def chip(s, x, y, size=36, who="visitor", z=3):
    """A speaker's name on paper: a filled tag, its left edge at x and its baseline at y."""
    t = typed([s], x + .16, y, size, 0, "#FFFFFF" if who != "guard" else "#FFFFFF", "BOLD")[0]; col = dict(visitor=GRN, human=GRN, assistant="#22242C", guard="#5A6273")[who]
    return VGroup(RoundedRectangle(width=t.width + .32, height=size * .0166, corner_radius=.08, stroke_width=0, fill_color=col, fill_opacity=1).move_to([t.get_center()[0], y + size * .0045, 0]), t).set_z_index(z)
def cursor(m, h=.55, color=PENCIL, z=5):
    """A cursor that blinks behind the last letter of m (or at a point)."""
    p = m if isinstance(m, np.ndarray) else np.array([m.get_right()[0] + .12, m.get_center()[1], 0]); r = Rectangle(width=.07, height=h, stroke_width=0, fill_color=color, fill_opacity=1).move_to(p).set_z_index(z); r.time = 0.
    def blink(q, dt): q.time += dt; q.set_fill(opacity=float(q.time % 1. < .55))
    return r.add_updater(blink)
def bubble(lines, x, y, size=36, who="you", align=None, z=8):
    """A chat bubble. you: green edge, on the right; else white."""
    t = typed(lines, 0, 0, size, size * .0175, INK if who == "you" else PENCIL); w, h = t.width + .8, t.height + .62; b = RoundedRectangle(width=w, height=h, corner_radius=.32, stroke_width=0 if who != "you" else 3, stroke_color=VIS, fill_color="#1D3A2C" if who == "you" else "#F1F1EE", fill_opacity=1); t.move_to(b); g = VGroup(b, t); g.move_to([x, y, 0]); return g.set_z_index(z)
def counter(value="0", y=0., size=150, x=0.): return VGroup(label("weights changed", x, y + size * .0145, size * .3, SOFT), label(value, x, y - size * .0068, size, GOLD, "BOLD")).set_z_index(20)


# ---------------------------------------------------------------- Llama 3's strip
TOK = [(128000, "begin", "begin_of_text", "m"), (128006, "starts", "start_header_id", "m"), (9125, "system", "", "s"), (128007, "ends", "end_header_id", "m"), (271, "¶", "", "s"), (2675, "You", "", "s"), (527, "are", "", "s"), (264, "a", "", "s"), (11190, "helpful", "", "s"), (18328, "assistant", "", "s"), (13, ".", "", "s"), (128009, "turn over", "eot_id", "e"),
       (128006, "starts", "start_header_id", "m"), (882, "user", "", "u"), (128007, "ends", "end_header_id", "m"), (271, "¶", "", "u"), (3923, "What", "", "u"), (374, "is", "", "u"), (279, "the", "", "u"), (6864, "capital", "", "u"), (315, "of", "", "u"), (9822, "France", "", "u"), (30, "?", "", "u"), (128009, "turn over", "eot_id", "e"),
       (128006, "starts", "start_header_id", "m"), (78191, "assistant", "", "a"), (128007, "ends", "end_header_id", "m"), (271, "¶", "", "a")]
WHO = dict(s=SYS, u=VIS, a=INK, m="#59617A", e=GOLD); assert len(TOK) == 28
def _speaker(i): return "s" if i < 12 else "u" if i < 24 else "a"


def bars(seed, n=9):
    """The words of a page, as (row, start, width), one bar for a word."""
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        x, stop = 0., 1. if i < n - 1 else r.uniform(.4, .8)
        while x < stop - .05: w = min(r.uniform(.06, .20), stop - x); out.append((i, x, w)); x += w + .035
    return out
def page(c, x, y, w, h, seed, a=1., n=9, paper=LEAF, color="#4A4B52", title=True, read=0.):
    """A page with grey bars for words, its lower left corner at x, y. read: how many of its lines are lit."""
    if a < .004: return
    rect(c, x + .02 * w, y - .025 * h, w, h, "#000000", .35 * a); rect(c, x, y, w, h, paper, a); m = .1 * w; top = y + h * (.90 if not title else .80); gap = (top - y - .05 * h) / n
    if title: rect(c, x + m, y + h * .87, w * .5, h * .045, color, .9 * a)
    for i in range(n):
        if read > i: rect(c, x + .6 * m, top - (i + .84) * gap, (w - 1.2 * m) * min(1, read - i), gap * .68, GOLD, .75 * a)
    for i, u, v in bars(seed, n): rect(c, x + m + u * (w - 2 * m), top - (i + .72) * gap, v * (w - 2 * m), gap * .42, color, a * .78)


GAP = .12
def tile(big, small="", kind="s", x=0., y=0., h=2.5, size=38, under=22, least=1.5):
    """One token as a card, its middle at x, y: as wide as its word needs, so that all words have one size. Markers are dark with a grey edge, the end marker has a gold one."""
    mark = kind in "me"; col = WHO[kind]; bg = rgb(BG) * .75 + rgb(col) * (.28 if not mark else .10); up = .30 if small or h > 3 else 0; t = label(big, x, y - .15 + up, size, INK if kind != "e" else GOLD, "BOLD"); k = small.rfind("_", 0, 9) + 1 if len(small) > 11 else 0
    n = [label(q, x, y - h * .30 - .33 * j, under, SOFT, "SEMIBOLD") for j, q in enumerate((small[:k], small[k:]) if k else (small,))] if small else []
    return VGroup(RoundedRectangle(width=max(least, t.width + .44, *[q.width + .3 for q in n]) if n else max(least, t.width + .44), height=h, corner_radius=.14, stroke_color=col, stroke_width=4, fill_color=ManimColor(bg), fill_opacity=1).move_to([x, y, 0]), t, *n).set_z_index(4)
def lay(tiles, left):
    """Put tiles side by side, the first one's left edge at left."""
    for t in tiles: t.shift(RIGHT * (left - t[0].get_left()[0])); left = t[0].get_right()[0] + GAP
    return VGroup(*tiles)


class W(S):
    """Scenes with the wall: self.dive(P, k, lines) flies into page k and opens it as a full leaf."""
    def flat(self): return Painted(lambda m, c, v: wall(c, self.doc, v["grow"], v["gold"], v["ask"], (v["x"], v["y"], v["zoom"]), 1., v["dim"]), z=-6, a=0., grow=0., gold=0., ask=0., x=0., y=0., zoom=1., dim=0.)
    def fly(self, P, k=None, z=8.2): x, y = cell(k) if k is not None else (0, 0); return [P.to("x", x), P.to("y", y), P.to("zoom", z if k is not None else 1.)]


def rows(entries, size=46, y0=1.9, gap=2.0, x=-6.2, indent=0.):
    """Lines of dialogue on a leaf: (who, name, [lines]). The words start behind the name."""
    out = []; y = y0
    for who, name, ls in entries:
        ch = chip(name, x, y, size, who); tx = x + ch.width + .28; g = para(ls, tx, y, size); out.append((ch, g)); y -= gap
    return out
