"""Pieces shared by the scenes of 9.2. Pictures are painted (Painted, from 05-04-sample-check-keep), words are Manim text.

    Night     the cinema sign in the rain. Its letters are flaps: sign.write([...]) then sign.to("flip", 1)
    ring      the loop, with the model (a glass ball), the computer and the paper on it, and a spark that runs round
    Paper     the transcript: tiles that arrive at the bottom and push the older ones up
    strands   a hundred runs as threads of light, growing downwards; `sort` turns them into the survival curve
    dial      the hours of a day, and what happens after 23
Gold: surprise and repair. Bright red: the slip. Dull red: a failed test. White bars: scores. No blue: we never look inside the model.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
from hand import hand, grip          # a copy of 9.1's hand
HERE = pathlib.Path(__file__).resolve().parent; load = lambda n: json.loads((HERE.parent / f"data/{n}.json").read_text()); HEARD, RUNS = load("word_times"), load("strands")
WARM, RED, DULL, OK, CREAM, DARK = "#FFE9B8", WRONG, "#A8545E", "#7FD6A0", "#FFFBEA", "#2D354A"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); clip01 = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, t: a + (b - a) * t; sm = lambda a, b, t: float(ease(a, b, t))
blend = lambda a, b, t: rgb(a) + (rgb(b) - rgb(a)) * t


# ---- FadeIn and FadeOut for painted pictures, as in 4.2 and 7.8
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
    def setup(self): super().setup(); outlines()
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise SystemExit(f"{self.sid} {line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.15): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def go(self, *a, t=.4, **k): self.play(*a, run_time=t, **k)
    def out(self, *ms, t=.3): self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---- words
def small(s, x, y, color=SOFT):
    t = words(s, 22, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.42, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.7, -3.70)
def source(s): return small(s, 6.7, -3.70)
def big(s, x, y, size=80, color=INK):
    """A bold line, made smaller if it would come closer than half a unit to the edge."""
    room = 2 * (6.6 - abs(x)); m = label(s, x, y - .0052 * size, size, color, "BOLD"); return (m if m.width <= room else label(s, x, y - .0052 * size * room / m.width, size * room / m.width, color, "BOLD")).set_z_index(8)
def plate(s, x, y, size=44, color=INK, edge=EDGE, fill=PANEL):
    t = label(s, x, y - .0050 * size, size, color, "BOLD"); room = 2 * (6.6 - abs(x)) - .6
    if t.width > room: size *= room / t.width; t = label(s, x, y - .0050 * size, size, color, "BOLD")
    return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0165 + .28, corner_radius=.13, stroke_color=edge, stroke_width=3, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).set_z_index(12)
def next_card(s, size=78): return VGroup(label("Next", 0, .95, 36, SOFT), label(s, 0, -.35, size, INK, "BOLD")).set_z_index(25)


# ---- painted basics
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01 or min(w, h) < .005: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge is not None: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def dashed(c, pts, w, color, a=1., d=(.16, .13)): c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def leaf(c, x, y, w, h, a=1., lines=5, seed=0, hot=0., k=1., tone=PAPER):
    """A small sheet with writing on it."""
    if a < .01: return
    rect(c, x - w / 2 + .03 * w, y - h / 2 - .03 * w, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, tone, a); r = np.random.default_rng(seed + 3).uniform(.5, .95, lines); g = h * .80 / lines
    for i in range(lines): rect(c, x - w * .41, y + h * .40 - (i + .75) * g, w * .82 * r[i] * clip01(k * lines - i), g * .42, blend("#6F6857", RED, hot if i == lines // 2 else 0), a)

GLYPH = {}
def outlines():
    """Load the letters' outlines once, inside a scene, so that machines without the font find them among the scene's shapes."""
    if GLYPH: return
    for ch in "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ:?":
        m = words("H" + ch, 96, INK, "BOLD"); g = m[1:]; foot, top = m[0].get_bottom()[1], m[0].get_top()[1]; h = top - foot; x0 = g.get_left()[0]; parts = [np.array(q) for s in g for q in s.get_subpaths()]
        GLYPH[ch] = (g.width / h, [((q[:, 0] - x0) / h, (q[:, 1] - foot) / h) for q in parts])
    GLYPH["-"] = (.5, [])
def write(c, s, x, y, h, color, a=1., squash=1.):
    """Digits and capitals centred on (x, y), h tall."""
    if a < .02 or not GLYPH: return
    gap = .16; w = sum(GLYPH[d][0] if d != " " else .3 for d in s) + gap * (len(s) - 1); at = x - w * h / 2; c.save(); c.translate(0, y); c.scale(1, max(.02, squash)); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); ink(c, color, a)
    for d in s:
        if d == " ": at += (.3 + gap) * h; continue
        gw, paths = GLYPH[d]
        if d == "-": c.rectangle(at, -.09 * h, gw * h, .17 * h); c.fill()
        for X, Y in paths:
            c.move_to(at + X[0] * h, -h / 2 + Y[0] * h)
            for k in range(0, len(X) - 3, 4): c.curve_to(*[z for q in (1, 2, 3) for z in (at + X[k + q] * h, -h / 2 + Y[k + q] * h)])
            c.close_path()
        if paths: c.fill()
        at += (gw + gap) * h
    c.restore()


# ---- the cinema sign
_rain = np.random.default_rng(8).uniform(0, 1, (260, 5)); _flick = np.random.default_rng(5).integers(0, 26, (4, 15, 6)); ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def board(m, c, x, y, w, rows, old, flip, a, cols, hot=0., th=1.):
    """Rows of flaps in a lit frame. hot: how strongly the wrong hour glows."""
    cw = w / cols; ch = cw * 1.42 * th; H = ch * len(rows); t = m.time; n = len(rows)
    for k, o in ((1.35, .05), (1.12, .10)): glow(c, x, y, w * .62 * k, WARM, o * a * (1 + .08 * np.sin(7.3 * t) * np.sin(2.1 * t)))
    box(c, x, y, w + .62, H + .62, .16, "#2B1D16", a, "#8C5B34", .06); box(c, x, y, w + .10, H + .10, .05, "#07080C", a)
    nx, ny = int(w / .42), max(2, int(H / .42)); P = [(x - w / 2 - .18 + (w + .36) * i / nx, y + s * (H / 2 + .18)) for s in (1, -1) for i in range(nx + 1)] + [(x + s * (w / 2 + .18), y - H / 2 - .18 + (H + .36) * i / ny) for s in (1, -1) for i in range(1, ny)]
    for i, (px, py) in enumerate(P): on = .55 + .45 * np.sin(4.2 * t - i * 2.1); glow(c, px, py, .22, "#FFC46B", .55 * on * a); disc(c, px, py, .060, blend("#8A5A2A", "#FFF3D0", on), a)
    for r in range(n):
        A_, B_ = old[r].center(cols), rows[r].center(cols)
        for k in range(cols):
            X, Y = x - w / 2 + (k + .5) * cw, y + H / 2 - (r + .5) * ch; box(c, X, Y, cw * .92, ch * .93, .05, "#171A24", a); rect(c, X - cw * .46, Y, cw * .92, ch * .465, "#232838", .55 * a)
            q = clip01(flip * 1.9 - .9 * (k / cols * .8 + .2 * r / max(1, n - 1))); f0, f1 = A_[k], B_[k]; s = 1.; g = f1
            if q <= 0 or f0 == f1 and q >= 1: g = f0
            elif q < 1 and f0 != f1 or 0 < q < 1 and f0 != " ":
                u = q * 6; i = int(u); s = abs(np.cos(np.pi * (u - i + .0))); step = i + (u - i > .5); g = f0 if step == 0 else f1 if step >= 6 else ABC[_flick[r, k, step % 6]]
            if g != " ": bad = hot if r == n - 1 and rows[r].strip()[-5:-3] in ("24", "26") and B_[k:k + 1] and k in range(B_.rfind("-") + 1, B_.rfind("-") + 3) else 0.; bad > .02 and glow(c, X, Y, cw * 1.25, GOLD, .55 * bad * a); write(c, g, X, Y, ch * .56, blend("#FFF4D6", GOLD, bad), a, s)
            rect(c, X - cw * .46, Y - .012, cw * .92, .024, "#05060A", .9 * a)
def rain(m, c, a, near=1.):
    t = m.time
    for x, y, z, l, v in _rain:
        d = .4 + .6 * z; s = (6.5 + 4 * v) * d; Y = 4.6 - ((y * 9.4 + t * s) % 9.4); X = -7.6 + 15.2 * x - .06 * (4 - Y); stroke(c, [(X, Y), (X - .03, Y - (.22 + .30 * l) * d)], .010 + .012 * d, "#B9C6E2", (.10 + .22 * d) * a * near)
def street(m, c, x, w, a):
    """The wet pavement: the sign's light broken into ripples."""
    t = m.time; g = cairo.LinearGradient(0, -2.55, 0, -4); g.add_color_stop_rgba(0, 1, .75, .42, 0); g.add_color_stop_rgba(.35, 1, .75, .42, .16 * a); g.add_color_stop_rgba(1, 1, .75, .42, 0); c.set_source(g); c.rectangle(-7.2, -4, 14.4, 1.45); c.fill()
    for i in range(34):
        u, v, z = _rain[i, :3]; Y = -2.88 - 1.05 * v; k = .55 + .45 * np.sin(2.2 * t + 9 * z); W = (.5 + 1.5 * z) * (1 - .3 * v); X = x + (u - .5) * w * 1.05 + .06 * np.sin(1.3 * t + 5 * u); rect(c, X - W / 2, Y, W, .030, "#FFCF8A", .30 * k * a)
    for i in range(40, 62):
        u, v, z = _rain[i, :3]; q = (t * (.7 + .5 * z) + u * 3) % 1; X = -6.9 + 13.8 * _rain[i, 3]; Y = -2.95 - .95 * v; c.save(); c.translate(X, Y); c.scale(1, .28); ink(c, "#C9D2E6", .45 * (1 - q) * a); c.set_line_width(.022); c.new_sub_path(); c.arc(0, 0, .04 + .26 * q, 0, 7); c.stroke(); c.restore()
class Night(Painted):
    """The sign at night. Dials: a, x, y, w (width of the letters), flip, hot (the wrong hour), wet (rain and street)."""
    def __init__(self, rows, cols=11, z=-5, **v): self.old, self.new, self.cols = list(rows), list(rows), cols; super().__init__(Night.paint, z=z, **(dict(a=1., x=0., y=.35, w=12.0, flip=1., hot=0., wet=1., th=1.) | v))
    def write(self, rows): self.old, self.new = self.new, list(rows); self.v["flip"].set_value(0.); return self
    def paint(self, c, v):
        a = v["a"]
        if v["wet"] > .01: g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, .05, .06, .11, v["wet"] * a); g.add_color_stop_rgba(1, .09, .08, .11, v["wet"] * a); c.set_source(g); c.paint(); street(self, c, v["x"], v["w"], v["wet"] * a)
        board(self, c, v["x"], v["y"], v["w"], self.new, self.old, v["flip"], a, self.cols, v["hot"], v["th"]); v["wet"] > .01 and rain(self, c, v["wet"] * a)


# ---- the loop
def ball(c, x, y, r, a=1., t=0., busy=0., tone="#C9D2E6"):
    """The model: a glass ball that we don't look into. busy: it's thinking."""
    if a < .01: return
    glow(c, x, y, 1.9 * r, WARM, (.12 + .30 * busy) * a); disc(c, x, y, r, "#59617A", a); disc(c, x, y, .94 * r, "#151925", a); c.save(); c.arc(x, y, .94 * r, 0, 7); c.clip()
    for i in range(26): u, v, z = _rain[60 + i, :3]; q = t * (.3 + .5 * z) + 6.28 * u; d = r * (.25 + .6 * v); disc(c, x + d * np.cos(q), y + d * np.sin(q * .8 + z), .045 * r * (1 + z), WARM, (.25 + .65 * busy) * a)
    c.restore(); g = cairo.RadialGradient(x - .35 * r, y + .42 * r, 0, x - .35 * r, y + .42 * r, .8 * r); g.add_color_stop_rgba(0, *rgb(tone), .55 * a); g.add_color_stop_rgba(1, *rgb(tone), 0); c.set_source(g); c.arc(x, y, .94 * r, 0, 7); c.fill()
def screen(c, x, y, r, a=1., busy=0., t=0.):
    """The computer that carries out what the model asks for."""
    if a < .01: return
    glow(c, x, y, 1.9 * r, "#B9C0D0", (.08 + .25 * busy) * a); box(c, x, y + .12 * r, 2.0 * r, 1.42 * r, .10 * r, "#8A93A8", a); box(c, x, y + .12 * r, 1.82 * r, 1.24 * r, .06 * r, "#0C0E15", a); rect(c, x - .16 * r, y - .82 * r, .32 * r, .26 * r, "#8A93A8", a); box(c, x, y - .86 * r, 1.0 * r, .13 * r, .05 * r, "#8A93A8", a)
    stroke(c, [(x - .66 * r, y + .42 * r), (x - .44 * r, y + .24 * r), (x - .66 * r, y + .06 * r)], .085 * r, INK, a); on = 1. if busy > .4 or t % 1 < .55 else .15; rect(c, x - .28 * r, y + .02 * r, .42 * r, .09 * r, INK, a * on)
def sheets(c, x, y, r, a=1.): leaf(c, x, y, 1.35 * r, 1.75 * r, a, 5, 2)
def ring(c, x, y, R, a=1., t=0., spark=0., shut=1., lit=0., size=.30, stations=1., trail=.9):
    """The loop. spark: rounds run so far (0 at the paper, a third later the model, two thirds the computer). shut: how much of the ring is there."""
    if a < .01: return
    at = lambda u: (x + R * np.cos(-np.pi / 2 - 2 * np.pi * u - 0.), y + R * np.sin(-np.pi / 2 - 2 * np.pi * u)); n = 120; P = [at(shut * k / n) for k in range(n + 1)]; lw = .10 * R ** .5
    for k, o in ((3.6, .05), (2.2, .10), (1., .55 + .35 * lit)): stroke(c, P, lw * k, blend("#8C8FA0", WARM, .45 + .55 * lit), o * a)
    for k in range(26):
        u = spark - trail * .22 * k / 26
        if spark > 0 and u > 0: disc(c, *at(u % 1), lw * (1.25 - .04 * k), WARM, .5 * (1 - k / 26) * a)
    for k in range(5): u = shut * ((.10 * t + k / 5) % 1); o = .55 * min(1, 12 * u, 12 * (shut - u)) if shut < .999 else .55; glow(c, *at(u), 3.2 * lw, WARM, o * a); disc(c, *at(u), .55 * lw, "#FFFFFF", o * a)          # the light never stands still
    if spark > 0: glow(c, *at(spark % 1), 6.5 * lw, WARM, .9 * a); disc(c, *at(spark % 1), 1.35 * lw, "#FFFFFF", a)
    if stations > .01:
        s = size * R; f = spark % 1; near = lambda q: float(np.exp(-((f - q + .5) % 1 - .5) ** 2 / .006)) if spark > 0 else 0.; o = a * stations
        sheets(c, *at(0), s * .82, o); ball(c, *at(1 / 3), s, o, t, near(1 / 3)); screen(c, *at(2 / 3), s, o, near(2 / 3), t)
LOOP = (3.3, -.05, 3.0, .32)          # the ring beside the transcript: middle, radius, size of what sits on it
RING_AT = lambda x, y, R, u: np.array([x + R * np.cos(-np.pi / 2 - 2 * np.pi * u), y + R * np.sin(-np.pi / 2 - 2 * np.pi * u), 0.])


# ---- the transcript
class Paper(VGroup):
    """Tiles that arrive at the bottom. who: task, model, computer, fail (dull red), pass, slip (bright red)."""
    LOOK = dict(task=(PANEL, SOFT, SOFT), model=("#1B1F2B", INK, INK), computer=(CREAM, "#B9B09A", PENCIL), fail=("#6B2F38", DULL, "#FFE3E3"), ok=("#1E4A33", OK, "#E6FFEF"), slip=("#B3202F", RED, "#FFFFFF"))
    def __init__(self, x=-3.55, w=6.2, top=2.95, bottom=-3.1, size=40, h=1.0, gap=.21):
        super().__init__(); self.x, self.w, self.top, self.bottom, self.size, self.h, self.gap = x, w, top, bottom, size, h, gap; self.set_z_index(6)
    def tile(self, s, who, y):
        fill, edge, col = self.LOOK[who]; room = self.w - .8; L = s.split("\n"); n = len(L); make = lambda k: VGroup(*[label(q, self.x, y - .0050 * k + ((n - 1) / 2 - i) * .0145 * k, k, col, "BOLD") for i, q in enumerate(L)]); t = make(self.size)
        if t.width > room: t = make(self.size * room / t.width)
        b = RoundedRectangle(width=self.w, height=self.h, corner_radius=.12 if who in ("model", "task", "slip") else .03, stroke_color=edge, stroke_width=3.5, fill_color=fill, fill_opacity=1).move_to([self.x, y, 0]); g = VGroup(b, t); g.who = who
        if who in ("computer", "fail", "ok"): g.rotate([.010, -.012, .007][len(self) % 3])          # stamped by a hand: never quite straight
        return g.set_z_index(6)
    @property
    def pitch(self): return self.h + self.gap
    def room(self): return int((self.top - self.bottom + .01) / self.pitch) + 1
    def fill_with(self, rows):
        for s, who in rows[-self.room():]: self.add(self.tile(s, who, self.top - len(self) * self.pitch))
        return self
    def push(self, s, who, **k):
        """Animations that add a tile. Play them together. k: run_time and rate_func, for a tile that the hand brings."""
        n = len(self); full = n >= self.room(); y = self.top - (n - full) * self.pitch; new = self.tile(s, who, y); anims = []; first, then = (k, k) if k else (dict(rate_func=squish_rate_func(smooth, 0, .55)), dict(rate_func=squish_rate_func(smooth, .5 if full else 0, 1)))
        if full: old = self[0]; self.remove(old); anims += [FadeOut(old, shift=self.pitch * UP, **first)] + [q.animate(**first).shift(self.pitch * UP) for q in self]
        self.add(new); return anims + [FadeIn(new, shift=(LEFT if who in ("computer", "fail", "ok") else UP) * .35, **then)]
def _reach(m, c, v): way, lift = grip(v["u"]); at = np.array([v["x"], v["y"]]); base = at + (2.6, -9.); hand(c, m.px, at + (base - at) * (.62 * (1 - way) + .03 * lift), base=base, pose="press", k=1.2)
PRESS = squish_rate_func(smooth, .28, .44)
def stamp(scene, tile, *anims, t=1.1):
    """The hand of 9.1 comes from below and lays down `tile`. anims: what appears under its fingers, made with run_time=t and rate_func=PRESS."""
    H = Painted(_reach, z=15, u=0., x=tile.get_center()[0] + 1.75, y=max(tile.get_bottom()[1] + .16, -2.5)); scene.add(H); scene.play(H.to("u", 1., rate_func=linear, run_time=t), *anims); scene.remove(H)


def tiles(rows, top=2.65, h=1.5, gap=.25, size=54, slots=4): return Paper(x=-3.65, w=6.4, top=top, bottom=top - (slots - 1) * (h + gap), size=size, h=h, gap=gap).fill_with(rows)          # large, beside the ring at LOOP
ROUNDS = [("run the test", "24:25, should be 00:25", "fail"), ("open poster.py", "def poster_line( …", "computer"), ("swap 24: for 00:", "(no output)", "computer"), ("run the test", "26:10, should be 02:10", "fail"),
          ("undo, open times.py", "def ends_at( …", "computer"), ("add % 24", "(no output)", "computer"), ("run the test", "OK", "ok"), ("done", None, None)]
def rounds(x=0., w=12.6, top=3.12, pitch=.83, size=34, slip=True, last=8):
    """The whole transcript, one row for each round: what the model asked for, and what came back. rows[2] holds the slip."""
    g = VGroup(); wn, wl = .7, (w - 1.0) * .47; wr = w - 1.0 - wl; P = Paper(size=size, h=pitch - .15)
    for k, (ask, back, who) in enumerate(ROUNDS[:last]):
        y = top - k * pitch; row = VGroup(label(str(k + 1), x - w / 2 + .3, y - .0050 * size, size, SOFT, "BOLD")); P.x, P.w = x - w / 2 + wn + wl / 2, wl; row.add(P.tile(ask, "slip" if k == 2 and slip else "model", y))
        if back: P.x, P.w = x + w / 2 - wr / 2, wr; row.add(P.tile(back, who, y))
        g.add(row)
    return g.set_z_index(6)
def code(lines, x, y, w, h, size=40, gap=.9, name=None, colors=None):
    """A program on a dark screen. Returns the screen and its lines; four blanks at the start of a line set it in."""
    b = RoundedRectangle(width=w, height=h, corner_radius=.16, stroke_color=EDGE, stroke_width=3.5, fill_color="#0C0E15", fill_opacity=1).move_to([x, y, 0]); left = x - w / 2 + .55
    make = lambda q: VGroup(*[typed([s.strip()], left + (.022 * q if s.startswith("    ") else 0), y + (len(lines) - 1) * gap / 2 - k * gap - .0050 * q - (.18 if name else 0), q, 0, (colors or {}).get(k, INK))[0] for k, s in enumerate(lines)])
    t = make(size); room = x + w / 2 - .4 - left; wide = max(m.get_right()[0] for m in t) - left
    if wide > room: t = make(size * room / wide)
    g = VGroup(b, t)
    if name: g.add(label(name, x, y + h / 2 - .62, 36, SOFT, "BOLD"))
    return g.set_z_index(10)
def part(line, whole, piece, n=0):
    """The letters of `piece` within a line of text."""
    f = whole.replace(" ", ""); p = piece.replace(" ", ""); i = -1
    for _ in range(n + 1): i = f.index(p, i + 1)
    return VGroup(*line.family_members_with_points()[i:i + len(p)])


# ---- a hundred runs
FIRST = np.array(RUNS["first"]); EVENTS = RUNS["events"]; MIX = RUNS["mix"]
DEAD2 = np.array([e[-1][0] if e and not e[-1][1] else 9999 for e in EVENTS]); SCAR = np.array([bool(e) and e[-1][1] for e in EVENTS]); KIND = np.array([k for k, _ in MIX]); DEAD3 = np.array([s for _, s in MIX])
def places(dead, group=None):
    """Where each strand stands once they're sorted: the longest at the left. group: strands with a smaller number come first among equals."""
    g = np.zeros(100) if group is None else group; order = sorted(range(100), key=lambda i: (-min(dead[i], 9999), g[i], i)); p = np.empty(100, int); p[order] = np.arange(100); return p
_sway = np.random.default_rng(12).uniform(0, 6.28, (100, 2))
def strands(m, c, v, dead, x0=-6.55, x1=3.6, y0=3.05, y1=-3.05, deep=100., events=None, kind=None, place=None):
    """v: n (step reached), a, sort, and in the version with repairs `heal`. One thread per run, as long as the run lasted."""
    a, n, t = v["a"], v["n"], m.time
    if a < .01: return
    P = place if place is not None else places(dead); gap = (x1 - x0) / 99; Y = lambda s: y0 + (y1 - y0) * s / deep; calm = 1 - v.get("sort", 0.)
    for i in range(100):
        x = mix(x0 + i * gap, x0 + P[i] * gap, 1 - calm); s = min(n, dead[i]); lost = n >= dead[i]; w = .030 if kind is None else (.052 if kind[i] == 0 else .020); fade = clip01(1 - (n - dead[i]) / (deep * .10)) if lost else 0.; dim = (.34 if lost else 1.); f = lambda q: (x + .035 * calm * np.sin(1.1 * t + _sway[i, 0] + 5 * q / deep) * min(1, q / deep * 5), Y(q))
        marks = [e for e in (events[i] if events else []) if e[0] <= n]; col = "#FFF6E0"; cur = 0.
        rect(c, x - .05, y0 + .02, .10, .10, "#FFF6E0", (.35 if lost else .9) * a)
        def piece(q0, q1, color, o, width=w):
            if q1 <= q0: return
            k = max(2, int((q1 - q0) / deep * 14) + 1); L = [f(q) for q in np.linspace(q0, q1, k)]; stroke(c, L, width * 3.2, color, .10 * o * a); stroke(c, L, width, color, o * a)
        for e, fixed in marks:
            piece(cur, e, col, dim * (1. if col != GOLD else 1.)); end = min(n, e + 3.2)
            if fixed: piece(e, end, RED, .8 if not lost else .4, w * .8); cur = end; col = GOLD
            else: cur = e
        piece(cur, s, col, dim)
        for e, fixed in marks:
            if fixed and n > e + 3.2: X, Z = f(e + 1.6); glow(c, X, Z, .20, GOLD, (.7 if not lost else .15) * a); stroke(c, [(X - .055, Z + .05), (X + .055, Z - .05)], .035, GOLD, (1. if not lost else .4) * a)
        X, Z = f(s)
        if lost: fade > .01 and glow(c, X, Z, .30, RED, fade * a); disc(c, X, Z, .036, RED, (.45 + .55 * fade) * a)
        elif n > 0: glow(c, X, Z, .17, WARM, .8 * a); disc(c, X, Z, .040, "#FFFFFF", a)


# ---- the hours
def dial(m, c, v):
    """A day as a ring of 24 hours. h: where the hand is. wrap: 0 the hours run on past 23 on a tail of their own, 1 they start again."""
    a, h, wrap = v["a"], v["h"], v["wrap"]; x, y, R = v["x"], v["y"], v["R"]
    if a < .01: return
    glow(c, x, y, 1.35 * R, WARM, .10 * a); ang = lambda k: np.pi / 2 - 2 * np.pi * k / 24; disc(c, x, y, R * 1.17, "#171A24", a); ink(c, "#59617A", a); c.set_line_width(.045); c.new_sub_path(); c.arc(x, y, R * 1.17, 0, 7); c.stroke()
    def at(k): return (x + R * np.cos(ang(k)), y + R * np.sin(ang(k))) if k <= 23 or wrap > .5 else (x + (R + .62 * (k - 23) ** .75 * R / 2.0) * np.cos(ang(23) + .06 * (k - 23)), y + (R + .62 * (k - 23) ** .75 * R / 2.0) * np.sin(ang(23) + .06 * (k - 23)))
    for k in range(24):
        near = float(np.exp(-((h - k + 12) % 24 - 12) ** 2 / .12)) if h <= 23.4 or wrap > .5 else 0.; X, Y = at(k); near > .05 and glow(c, X, Y, .5 * R / 2.4, GOLD if k == 0 and wrap > .5 else WARM, .8 * near * a); write(c, str(k), X, Y, (.122 + .05 * near) * R, blend("#8E96AA", GOLD if k == 0 and wrap > .5 else "#FFFFFF", near), a)
def tail(m, c, v):
    """The hours after 23 when nobody starts them again: 24, 25, 26, on a line that leaves the ring."""
    a, h = v["a"], v["h"]
    if h > 23.05 and "from_" in v: q = clip01(h - 23); P = [(v["cx"] + (v["R"] + .02) * 1.0 * np.cos(np.pi / 2 - u) , v["cy"] + (v["R"] + .02) * np.sin(np.pi / 2 - u)) for u in (-.262,)]; P0 = P[0]; ends = (v["x"] + v["dx"] - .75, v["y"]); L = [(mix(mix(P0[0], -2.2, s), mix(-2.2, ends[0], s), s), mix(mix(P0[1], 4.6, s), mix(4.6, ends[1], s), s)) for s in np.linspace(0, q, 40)]; dashed(c, L, .06, RED, a)
    for k in (24, 25, 26):
        o = clip01(h - k + 1); X = v["x"] + (k - 23) * v["dx"]; near = clip01(1 - abs(h - k)); o > .01 and (box(c, X, v["y"], 1.35, 1.15, .14, "#4A2028", a * o, RED, .05), write(c, str(k), X, v["y"], .58, "#FFFFFF", a * o), near > .05 and glow(c, X, v["y"], 1.3, RED, .4 * near * a))
