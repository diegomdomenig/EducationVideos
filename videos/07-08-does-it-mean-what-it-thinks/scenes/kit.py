"""Pieces shared by the scenes of 7.8. Pictures are painted (Painted, from 5.4), words are Manim text; the tower and the paper are those of 7.1, the coin that of 7.7.

    page        a lit sheet with real words on it; `reveal` writes them, `beam` is the reading light that sweeps over it
    glass, gap  the two columns of the first question: what changed the answer, and what it said. `thread` is the golden thread that finds nothing
    answers     a hundred answers as small sheets: passed, cheated, with or without an alarm
    tower       the machine and its river (7.1)       window   the frame around what we can read
Gold: the nudge. Red: cheating. Blue: only the tower's river. Coins: rewards.
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; load = lambda n: json.loads((HERE.parent / f"data/{n}.json").read_text()); HEARD, FIG = load("word_times"), load("figures")
RIVER, DARK, WARM, RED, OK, CREAM = "#3B82F6", "#2D354A", "#FFE9B8", WRONG, "#2F8F4E", "#FFFBEA"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); clip01 = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, t: a + (b - a) * t; sm = lambda a, b, t: float(ease(a, b, t))


# ---- FadeIn and FadeOut for painted pictures, as in 4.2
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


# ---- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def big(s, x, y, size=80, color=INK):
    """A bold line, made smaller if it would come closer than half a unit to the edge."""
    room = 2 * (6.6 - abs(x)); m = label(s, x, y - .0052 * size, size, color, "BOLD"); return (m if m.width <= room else label(s, x, y - .0052 * size * room / m.width, size * room / m.width, color, "BOLD")).set_z_index(8)
def plate(s, x, y, size=44, color=INK, edge=EDGE, fill=PANEL, ink_=None):
    t = label(s, x, y - .0050 * size, size, ink_ or color, "BOLD"); room = 2 * (6.6 - abs(x)) - .6
    if t.width > room: size *= room / t.width; t = label(s, x, y - .0050 * size, size, ink_ or color, "BOLD")
    return VGroup(RoundedRectangle(width=t.width + .6, height=size * .0165 + .28, corner_radius=.13, stroke_color=edge, stroke_width=3, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t).set_z_index(12)
def note(s, x, y, size=44): return plate(s, x, y, size, PENCIL, "#FFFBEA", PAPER)          # something written on paper
def next_card(*names, size=78): return VGroup(label("Next", 0, 1.35, 36, SOFT), *[label(n, 0, -.05 - 1.15 * k, size, INK, "BOLD") for k, n in enumerate(names)]).set_z_index(25)


# ---- painted pieces of 7.1 and 7.7
def dashed(c, pts, w, color, a=1., d=(.16, .13)):
    if a > .01: c.set_dash(list(d)); stroke(c, pts, w, color, a); c.set_dash([])
def rounded(c, x, y, w, h, r): r = min(r, w / 2, h / 2); c.new_sub_path(); [c.arc(x + sx * (w / 2 - r), y + sy * (h / 2 - r), r, k * np.pi / 2, (k + 1) * np.pi / 2) for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)))]; c.close_path()
def box(c, x, y, w, h, r, fill, a=1., edge=None, lw=.04):
    if a < .01 or min(w, h) < .005: return
    rounded(c, x, y, w, h, r); ink(c, fill, a); c.fill()
    if edge: rounded(c, x, y, w, h, r); ink(c, edge, a); c.set_line_width(lw); c.stroke()
def arrow(c, p, q, w=.10, color=INK, a=1., head=.42):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; h = min(head, .7 * n); s = np.array([-d[1], d[0]]) * h * .46; stroke(c, [p, q - d * h * .8], w, color, a); ink(c, color, a); c.move_to(*q); c.line_to(*(q - d * h + s)); c.line_to(*(q - d * h - s)); c.close_path(); c.fill()
def bar(c, x, y, w, h, color=INK, a=1.):
    if a < .01: return
    h = max(h, .03); glow(c, x, y + h, w * .95, color, .16 * a); g = cairo.LinearGradient(0, y, 0, y + h); k = rgb(color); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(1, *k, a); c.set_source(g); c.rectangle(x - w / 2, y, w, h); c.fill()



_cell = np.random.default_rng(21).uniform(0, 1, (130, 5, 26)); _dots = np.random.default_rng(4).uniform(0, 1, (46, 3))
def tower(c, x, y0, w, h, floors=6, a=1., t=0., water=0., gold=0., busy=1., dead=0.):
    """The machine: `floors` blocks standing on y0, and a river that has climbed to the share `water` of its height."""
    if a < .01 or h < .02: return
    f = h / floors; g = min(.16 * f, .09); edge = GOLD if gold > .5 else SOFT; glow(c, x, y0 + h / 2, max(w, h) * .75, edge, .07 * a); rw = min(.26 * w, 1.55); head = y0 + h * water; many = floors > 24
    for k in range(floors):
        yy = y0 + k * f; lit = clip01((head - yy) / f) * (1 - dead); box(c, x, yy + f / 2, w, f - g, min(.10, .2 * f), DARK, a, edge if not many else None, min(.035, .12 * f))
        ny, nx = (1, 26) if many else (min(5, max(2, int((f - g) / .13))), 26); q = np.clip(_cell[k % 130, :ny] * (.75 + .25 * np.sin(2.4 * t * busy + 9 * _cell[k % 130, :ny])), 0, 1); cw, ch = w * .94 / nx, (f - g) * .80 / ny
        for i in range(ny):
            for j in range(nx):
                xx = x - w * .47 + j * cw
                if abs(xx + cw / 2 - x) < rw / 2 + .02: continue
                c.set_source_rgba(*(rgb(edge)), float(q[i, j] ** 1.6) * (.40 + .52 * lit) * a); c.rectangle(xx, yy + g / 2 + (f - g) * .10 + i * ch, cw * .8, ch * .76); c.fill()
    rect(c, x - rw / 2, y0, rw, h, "#10141F", .9 * a)
    if water > .003:
        for k, o in ((1.9, .10), (1.4, .16)): rect(c, x - rw * k / 2, y0, rw * k, h * water, RIVER, o * a)
        L = cairo.LinearGradient(x - rw / 2, 0, x + rw / 2, 0); b = rgb(RIVER); [L.add_color_stop_rgba(p, *(b * m), a) for p, m in ((0, .55), (.5, 1.05 if b.max() * 1.05 <= 1 else 1.), (1, .55))]; c.set_source(L); c.rectangle(x - rw / 2, y0, rw, h * water); c.fill()
        for u, s, l in _dots:
            yy = y0 + ((s + t * (.12 + .10 * l)) % 1) * h
            if yy + .12 < head: stroke(c, [(x + (u - .5) * rw * .8, yy), (x + (u - .5) * rw * .8, min(head, yy + .10 + .22 * l))], .022, "#B9D7FF", .55 * a)
        glow(c, x, head, rw * 1.5, "#7FB2FF", .8 * a); disc(c, x, head, rw * .34, "#DCEBFF", .9 * a)


def paper(c, x, y, w, h, a=1., lines=0., gap=.34, seed=3, shift=0., dark=0.):
    """A lit sheet; `lines` of writing on it, counted from the top."""
    if a < .01: return
    glow(c, x, y, max(w, h) * .62, "#FFFBEA", .14 * a * (1 - dark)); rect(c, x - w / 2 + .07, y - h / 2 - .08, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a); r = np.random.default_rng(seed).uniform(.45, .95, 400); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip()
    for k in range(int(np.ceil(lines))):
        yy = y + h / 2 - .35 - k * gap + shift
        if yy < y - h / 2 or yy > y + h / 2: continue
        rect(c, x - w * .42, yy - .05, w * .84 * r[k % 400] * clip01(lines - k), .10, "#6F6857", a)
    c.restore()
    if dark > .01: rect(c, x - w / 2, y - h / 2, w, h, "#12141C", .62 * dark * a)



GLYPH = {}
def digits():
    """Load the outlines once, inside a scene, so that machines without the font find them among the scene's shapes."""
    if GLYPH: return
    for ch in "0123456789.%+=":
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



def coin(c, x, y, r=.8, turn=0., a=1.):
    """turn counts half turns: whole numbers lie flat, and even ones show the point."""
    if a < .01 or r < .01: return
    s = np.cos(np.pi * turn); w = max(.06, abs(s)); glow(c, x, y, 2.1 * r, GOLD, .34 * a); c.save(); c.translate(x, y); d = .13 * r * (1 - abs(s)) + .05 * r
    c.save(); c.translate(-d, 0); c.scale(w, 1); disc(c, 0, 0, r, "#8A6A22", a); c.restore(); rect(c, -d, -r, d, 2 * r, "#8A6A22", a * (1 - abs(s)))
    c.scale(w, 1); disc(c, 0, 0, r, "#C39A3E", a); disc(c, 0, 0, .92 * r, "#FFE27A" if s > 0 else "#E3BE58", a); ink(c, "#B98F38", a); c.set_line_width(.055 * r); c.new_sub_path(); c.arc(0, 0, .74 * r, 0, 7); c.stroke()
    if s > 0: number(c, "+1", -.03 * r, 0, .56 * r, "#6E5117", a)
    else: stroke(c, [(-.30 * r, 0), (.30 * r, 0)], .13 * r, "#8A6A22", a)
    c.restore()
def point(c, x, y, r, a=1.):
    """A point that has been given: a small coin lying flat."""
    if a < .01: return
    glow(c, x, y, 2.4 * r, GOLD, .5 * a); disc(c, x, y, r, "#C39A3E", a); disc(c, x, y, .86 * r, "#FFE27A", a); number(c, "+1", x, y, .70 * r, "#6E5117", a)


# ---------------------------------------------------------------- pages with real words
def page(lines, x, y, w, h, size=34, gap=.62, top=None, weight="MEDIUM", color=PENCIL, left=None):
    """A sheet centred on (x, y) with lines of text; page[0] is the sheet, page[1] the lines."""
    s = sheet(w, h).move_to([x, y, 0]); make = lambda q: typed(lines, left if left is not None else x - w / 2 + .4, y + (gap * (len(lines) - 1) / 2 - .11 if top is None else h / 2 - top), q, gap, color, weight); t = make(size); room = w - .7
    if t.width > room: t = make(size * room / t.width)          # long lines make the writing smaller, never run off the sheet
    return VGroup(s.set_z_index(2), t.set_z_index(4))
def reveal(lines, t, rate=linear):
    """Writes lines of text letter by letter, at an even pace, without redrawing any of them."""
    L = [g for l in lines for g in l.family_members_with_points()]; n = len(L); [g.set_fill(opacity=0) for g in L]
    def step(m, a): [g.set_fill(opacity=clip01(a * (n + 6) / 6 * 1. - i / 6)) for i, g in enumerate(L)]
    return UpdateFromAlphaFunc(VGroup(*lines), step, run_time=t, rate_func=rate)
def middle(*ms): return VGroup(*ms).get_center()


# ---------------------------------------------------------------- painted pieces of 7.8
def beam(c, x, y, w, a=1., red=0., h=.55):
    """The reading light: a warm bar across the page. red: it has found something."""
    if a < .01: return
    k = rgb(WARM) + (rgb(RED) - rgb(WARM)) * red
    for d, o in ((1.0, .10), (.72, .14), (.45, .22)): ink(c, k, o * a); c.rectangle(x - w / 2 - .12, y - h * d, w + .24, 2 * h * d); c.fill()
    for s in (-1, 1): glow(c, x + s * (w / 2 + .28), y, .75, "#%02x%02x%02x" % tuple((255 * k).astype(int)), .8 * a); ink(c, k, a); c.rectangle(x + s * (w / 2 + .28) - .09, y - h * .62, .18, h * 1.24); c.fill()
def glass(c, x, y, w, h, a=1., t=0.):
    """The dark column: what goes on inside, which we don't see."""
    if a < .01: return
    glow(c, x, y, .75 * h, "#5D6B8F", .20 * a); box(c, x, y, w, h, .16, "#0C0E15", a, "#7C8AA8", .05); g = cairo.LinearGradient(x - w / 2, y + h / 2, x + w / 2, y - h / 2); g.add_color_stop_rgba(.0, .62, .70, .88, .20 * a); g.add_color_stop_rgba(.35, .62, .70, .88, .02 * a); g.add_color_stop_rgba(1, .62, .70, .88, .08 * a); c.set_source(g); rounded(c, x, y, w - .1, h - .1, .14); c.fill()
def spark(c, x, y, r=.12, a=1., color=GOLD): glow(c, x, y, 4 * r, color, .7 * a); disc(c, x, y, r, "#FFF6CF" if color == GOLD else color, a)
def thread(c, P, u=1., a=1., t=0., end=True):
    """A golden thread through the points P, drawn up to the share u; its loose end glows."""
    if a < .01 or u < .005: return
    P = np.array(P, float); d = np.r_[0, np.hypot(*np.diff(P, axis=0).T).cumsum()]; q = np.linspace(0, d[-1] * u, 140); X, Y = np.interp(q, d, P[:, 0]), np.interp(q, d, P[:, 1]); Y = Y + .035 * np.sin(1.6 * X + 1.7 * t) * np.linspace(0, 1, 140)
    X, Y = (np.convolve(np.pad(z, 6, mode="edge"), np.ones(13) / 13, "valid") for z in (X, Y)); Q = list(zip(X, Y)); stroke(c, Q, .20, GOLD, .25 * a); stroke(c, Q, .11, "#B07A10", .8 * a); stroke(c, Q, .065, GOLD, a); end and spark(c, *Q[-1], .10, a)
def leaf(c, x, y, w, h, a=1., kind="ok", lines=5, seed=0, red=0., k=1.):
    """A small sheet with writing on it. kind ok: light; empty: no writing. red: how clearly one line is a confessed cheat."""
    if a < .01: return
    rect(c, x - w / 2 + .03 * w, y - h / 2 - .03 * w, w, h, "#000000", .35 * a); rect(c, x - w / 2, y - h / 2, w, h, PAPER, a)
    if kind == "empty": return
    r = np.random.default_rng(seed + 3).uniform(.55, .95, lines); g = h * .80 / lines
    for i in range(lines):
        q = clip01(k * lines - i); hot = i == lines // 2 and red > .01; rect(c, x - w * .41, y + h * .40 - (i + .75) * g, w * .82 * r[i] * q, g * .42, RED if hot else "#6F6857", a * (red if hot else 1))
def bell(c, x, y, s, on=0., a=1.):
    """An alarm lamp."""
    if a < .01: return
    if on > .01: glow(c, x, y, 2.4 * s, RED, .8 * on * a)
    box(c, x, y - .42 * s, 1.1 * s, .24 * s, .08 * s, "#8A93A8", a); c.save(); c.translate(x, y - .3 * s); c.scale(1, 1.35); ink(c, rgb("#3A4154") + (rgb(RED) - rgb("#3A4154")) * on, a); c.arc(0, 0, .42 * s, 0, np.pi); c.close_path(); c.fill(); c.restore()
def window(c, x, y, w, h, a=1., t=.16):
    """A frame around what we can read; everything outside it is walled up."""
    if a < .01: return
    for s, o in ((3.2, .10), (1.9, .16)): ink(c, WARM, o * a); c.set_line_width(t * s); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()
    ink(c, "#E9D9AE", a); c.set_line_width(t); c.rectangle(x - w / 2, y - h / 2, w, h); c.stroke()
def grid(i, x, y, step, n=10): return x + (i % n - (n - 1) / 2) * step, y + ((n - 1) / 2 - i // n) * step
def curve(name, thoughts):
    v = FIG[name][thoughts]; X, Y = [float(k) for k in v], list(v.values()); return lambda u: float(np.interp(u, X, Y))
_order = np.random.default_rng(11).permutation(100); RANK = np.empty(100, int); RANK[_order] = np.arange(100)          # which answers start to cheat first
def question(s, x, y, size=54, color=INK): return big(s, x, y, size, color)
ASK1, ASK2 = "Is it the reason?", "Does it give something away?"
def heads(x0, x1, y=3.25, size=34): return VGroup(big("what changed the answer", x0, y, size, INK), big("what it said", x1, y, size, INK))
def columns(m, c, v):
    """The two columns and the gap between them. far: how far they have moved apart."""
    a = v["a"]; f = v["far"]; gx, sx = -4.05 - .75 * f, 4.05 + .75 * f; w = 4.9 - 1.1 * f; glass(c, gx, -.35, w, 5.7, a, m.time); leaf(c, sx, -.35, w, 5.7, a, "ok", 10, 4, k=v["wr"])
    if v["tw"] > .01:
        y0 = -2.55; tower(c, gx, y0, 3.1, 4.0, 6, a * v["tw"], m.time, v["w"]); on = v["let"]; box(c, gx, -2.86, .9, .52, .07, "#FFE27A", a * on, "#C39A3E", .04); glow(c, gx, -2.86, .9, GOLD, .6 * a * on)
    s = v["sp"]; X, Y = gx + .2, .6
    if s > .01:
        spark(c, X, Y, .20 + .02 * np.sin(3 * m.time), a * s); e = sx - w / 2 - .22; thread(c, [(X, Y), (gx + w / 2, 1.0), (mix(gx, sx, .5), 1.05), (e, .7), (e - .1, .2), (e - .35, -.6), (e - .5, -1.3 + .1 * np.sin(1.2 * m.time))], v["th"], a * s, m.time)
