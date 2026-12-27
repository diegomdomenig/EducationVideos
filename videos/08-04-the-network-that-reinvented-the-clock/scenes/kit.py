"""Pieces shared by the scenes of 8.4, on top of the helpers of 8.1 (copied, so that the two videos stay independent). Pictures are painted with cairo and
numpy on the full-frame `Painted` picture of 5.4; only words are Manim text. Everything geometric is worked out from cosines and sines, no network was trained.

    great       the clock of 113 lights. dial: its small sister of twelve hours, with the numbers k hours apart
    band        the scores of all hours as pillars round a dial, which unrolls into a strip (u from 0 to 1)
    table       all 12,769 sums as one image
    tangle      five gold waves, and the crib sheet as a grey thicket
    star        a hand that jumps k hours at a time, as a string figure
    discs       all pairs of hours as one cloud: laid end to end (a filled disc) or turned (a ring)
    S           sprites, made by `numerals()` and in construct(), never while painting
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
GREY, PINK, WARM, S = "#8A93A8", "#FF9AA3", "#FFF3D2", {}
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); clip = lambda x, a=0., b=1.: float(np.clip(x, a, b)); sm = lambda a, b, t: float(ease(a, b, t)); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t
P, KS = 113, (14, 35, 41, 42, 52)


# ---------------------------------------------------------------- FadeIn and FadeOut for painted pictures, as in 4.2
def _show(self):
    if self.k > .999: self.pixel_array = self.base; return self
    self.pixel_array = self.base.copy(); self.pixel_array[..., 3] = (self.base[..., 3] * max(0., self.k)).astype(np.uint8); return self
_fresh = Painted.fresh
def _again(self, dt=0.):
    before = self.last; _fresh(self, dt)
    if self.live or before is None or self.last != before: self.base = self.pixel_array; _show(self)
    return self
def _op(self, alpha, family=True): self.k = float(alpha); return _show(self)
def _mixed(self, m1, m2, alpha): self.k = m1.k + (m2.k - m1.k) * alpha; return _show(self)
Painted.k, Painted.fresh, Painted.show, Painted.set_opacity, Painted.fade, Painted.interpolate_color = 1., _again, _show, _op, (lambda self, darkness=.5, family=True: _op(self, 1 - darkness)), _mixed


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
    def swap(self, old, new, t=.45):
        """Leave one picture for the next. The old one is nearly gone before the new one is up."""
        self.play(*[FadeOut(m) for m in old], run_time=t * .45); self.remove(*old); self.play(*[FadeIn(m) for m in new], run_time=t * .55)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(*[FadeOut(m) for m in self.mobjects if not isinstance(m, ValueTracker)], run_time=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- words
def small(s, x, y, color=SOFT):
    t = words(s, 21, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.40, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.72)
def source(s): return small(s, 6.75, -3.72)
def plate(s, x, y, size=36, color=INK, edge=None, fill=PANEL, weight="SEMIBOLD"):
    t = label(s, x, y - .0034 * size, size, color, weight); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .2, corner_radius=.12, stroke_color=edge or (color if color != INK else EDGE), stroke_width=1.8, fill_color=fill, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def big(s, x, y, size=80, color=INK, z=22): return label(s, x, y - .0050 * size, size, color, "BOLD").set_z_index(z)
def glyphs(s, size, color=INK, weight="BOLD"): return label(s, 0, 0, size, color, weight)
def _points(s, size, color, weight): return np.concatenate([g.points for g in label(s, 0, 0, size, color, weight).family_members_with_points()])
def live(fn, x, y, size=30, color=INK, weight="BOLD", all=()):
    """A label centred on x with its baseline at y whose text is fn(); x and y may be functions too. All its letters are one shape. `all`: every text it may show, prepared beforehand."""
    at = lambda q: q() if callable(q) else q; store = {s: _points(s, size, color, weight) for s in dict.fromkeys([*all, fn()])}; m = VMobject(stroke_width=0, fill_color=color, fill_opacity=1); m.now = None
    def step(q):
        new = (fn(), at(x), at(y))
        if new == q.now: return
        if new[0] not in store: store[new[0]] = _points(new[0], size, color, weight)
        q.points = store[new[0]] + np.array([new[1], new[2], 0]); q.now = new
    step(m); m.add_updater(step); return m.set_z_index(22)


def sprite(s, size=30, color=INK, weight="BOLD"):
    """A piece of text as a picture: (premultiplied RGBA, width, height in frame units)."""
    m = label(s, 0, 0, size, color, weight); z = config.pixel_height / 8 * 1.5; w, h = m.width + .08, m.height + .08; W, H = max(2, int(w * z)), max(2, int(h * z)); f = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(f); c.scale(z, -z); c.translate(w / 2 - m.get_center()[0], -h / 2 - m.get_center()[1]); ink(c, color)
    for q in m.family_members_with_points():
        for p in q.get_subpaths(): c.move_to(*p[0][:2]); [c.curve_to(*p[i + 1][:2], *p[i + 2][:2], *p[i + 3][:2]) for i in range(0, len(p) - 3, 4)]; c.close_path()
    c.fill(); f.flush(); return f, w, h
def stamp(c, s, x, y, a=1., k=1.):
    """A sprite with its centre at (x, y), k times its size."""
    if a < .01: return
    f, w, h = s; c.save(); c.translate(x, y); c.scale(k * w / f.get_width(), -k * h / f.get_height()); c.set_source_surface(f, -f.get_width() / 2, -f.get_height() / 2); c.paint_with_alpha(clip(a)); c.restore()
def paste(c, a, x, y, w, h, o=1.):
    """a: premultiplied RGBA bytes, centre at (x, y), w by h units."""
    if o < .01: return
    b = np.ascontiguousarray(a[..., [2, 1, 0, 3]]); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / a.shape[1], -h / a.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_BILINEAR); c.get_source().set_extend(cairo.EXTEND_PAD); c.rectangle(0, 0, a.shape[1], a.shape[0]); c.clip(); c.paint_with_alpha(clip(o)); c.restore()


# ---------------------------------------------------------------- shapes
def box(c, x, y, w, h, r, color, a=1., edge=None, ew=.04):
    if a < .01 or w <= 0 or h <= 0: return
    r = min(r, w / 2, h / 2); c.new_sub_path(); X, Y = x - w / 2, y - h / 2
    for px, py, q in ((X + w - r, Y + r, -.5), (X + w - r, Y + h - r, 0), (X + r, Y + h - r, .5), (X + r, Y + r, 1)): c.arc(px, py, r, q * np.pi, (q + .5) * np.pi)
    c.close_path(); ink(c, color, a); c.fill_preserve() if edge is not None else c.fill()
    if edge is not None: ink(c, edge, a); c.set_line_width(ew); c.stroke()
def column(c, x, base, w, h, color=INK, a=1.):
    """A solid standing bar with a little light on it."""
    if h <= 0 or a < .01: return
    k = rgb(color); g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgba(0, *(k * .86), a); g.add_color_stop_rgba(.3, *k, a); g.add_color_stop_rgba(1, *(k * .74), a); c.set_source(g); c.rectangle(x - w / 2, base, w, h); c.fill()
def lying(c, x, y, w, h, color=INK, a=1.):
    if w <= 0 or a < .01: return
    k = rgb(color); g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); g.add_color_stop_rgba(0, *(k * .74), a); g.add_color_stop_rgba(.7, *k, a); g.add_color_stop_rgba(1, *(k * .88), a); c.set_source(g); c.rectangle(x, y - h / 2, w, h); c.fill()
def arrow(c, p, q, w, color, a=1., head=None, shine=0.):
    p, q = np.array(p[:2], float), np.array(q[:2], float); d = q - p; n = np.hypot(*d)
    if n < .02 or a < .01: return
    d /= n; e = np.array([-d[1], d[0]]); H = min(head or 3.6 * w, .6 * n); r = q - d * H
    for j in range(6 if shine else 0): stroke(c, [p, r + d * .5 * H], w * (1.5 + .55 * j), color, .055 * a * shine)
    c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, [p, r + d * .02], w, color, a); c.set_line_cap(cairo.LINE_CAP_ROUND); ink(c, color, a); c.move_to(*q); c.line_to(*(r + e * H * .46)); c.line_to(*(r - e * H * .46)); c.close_path(); c.fill()
def dashed(c, p, q, w, color, a=1., on=.16): c.set_dash([on, on]); c.set_line_cap(cairo.LINE_CAP_BUTT); stroke(c, [p, q], w, color, a); c.set_dash([]); c.set_line_cap(cairo.LINE_CAP_ROUND)
def beam(c, x, y, a=1., wide=.8, top=4.2):
    """A hand of light: it comes from above and rests on (x, y)."""
    if a < .01: return
    k = rgb(WARM); g = cairo.LinearGradient(0, top, 0, y); g.add_color_stop_rgba(0, *k, .05 * a); g.add_color_stop_rgba(.7, *k, .18 * a); g.add_color_stop_rgba(1, *k, .46 * a)
    for w in (1., .55, .22): c.set_source(g); c.move_to(x - wide * w * 1.5, top); c.line_to(x + wide * w * 1.5, top); c.line_to(x + .13 * w, y); c.line_to(x - .13 * w, y); c.close_path(); c.fill()
    glow(c, x, y, 1.0 * wide, WARM, .75 * a)


# ---------------------------------------------------------------- hours and hands
TAU_ = 2 * np.pi; ang = lambda h, n=12: np.pi / 2 - TAU_ * h / n; at = lambda x, y, r, h, n=12: (x + r * np.cos(ang(h, n)), y + r * np.sin(ang(h, n)))
score = lambda k, d, n=P: np.cos(TAU_ * k * np.asarray(d, float) / n)
TOTAL = lambda s=9: sum(score(k, np.arange(P) - s) for k in KS)
def numerals():
    """Numbers as ready-made pictures. Call it at the start of construct()."""
    S["n"] = {h: sprite(str(h), 40) for h in range(1, 13)}; S["g"] = {h: sprite(str(h), 40, GOLD) for h in range(1, 13)}; S["s"] = {h: sprite(str(h), 34, SOFT) for h in (*range(0, 113, 10), 8, 9)}; S["b"] = {h: sprite(str(h), 52, GOLD if h in (9, 10) else INK) for h in (17, 105, 9, 8, 10)}
def hand(c, x, y, r, h, n=12, color=INK, a=1., w=.10):
    if a < .01: return
    q = at(x, y, r, h, n); glow(c, *q, .55, color, .45 * a); arrow(c, (x, y), q, w, color, a, 4.2 * w); disc(c, x, y, 1.15 * w, color, a)
def sweep(c, x, y, r, h0, h1, n=12, color=GREY, a=1., w=.07, fill=.16):
    """The way a hand has gone, clockwise from h0 to h1."""
    if a < .01 or abs(h1 - h0) < 1e-3: return
    p = [at(x, y, r, h, n) for h in np.linspace(h0, h1, max(3, int(abs(h1 - h0) / n * 160)))]; c.move_to(x, y); [c.line_to(*q) for q in p]; c.close_path(); ink(c, color, fill * a); c.fill(); stroke(c, p, w, color, .9 * a)
def face(c, x, y, r, a=1.):
    if a < .01: return
    glow(c, x, y, 1.45 * r, "#5A6B96", .30 * a); g = cairo.RadialGradient(x - .3 * r, y + .4 * r, .1 * r, x, y, 1.05 * r); g.add_color_stop_rgba(0, *rgb("#232A3A"), a); g.add_color_stop_rgba(1, *rgb("#161B27"), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill_preserve(); ink(c, "#AEB7CA", .9 * a); c.set_line_width(.012 + .014 * r); c.stroke()
def dial(c, x, y, r, k=1, a=1., placed=12, gold=(), lift=None, size=1.):
    """Twelve hours with number n at k * n o'clock. placed: how many numbers have hopped on. gold: numbers in gold. lift: number -> strength of a halo."""
    if a < .01: return
    face(c, x, y, r, a)
    for h in range(12): p, q = at(x, y, .985 * r, h), at(x, y, .93 * r, h); stroke(c, [p, q], .028, "#AEB7CA", .8 * a)
    for m in range(1, 13):
        o = clip(placed - m + 1)
        if o < .01: continue
        X, Y = at(x, y, .77 * r, k * m); g = m in gold; z = (lift or {}).get(m, 0.)
        if g or z: glow(c, X, Y, .38 * r, GOLD if g else INK, .55 * a * (1. if g else z))
        stamp(c, S["g" if g else "n"][m], X, Y + .35 * r * (1 - sm(0, 1, o)), a * min(1, 2 * o), r / 2.9 * size * (1.25 if g else 1.))
def great(c, x, y, r, a=1., lit=None, marks=True, dots=1.):
    """113 lights. lit: hour -> (colour, strength)."""
    if a < .01: return
    face(c, x, y, r, a)
    for h in range(P):
        X, Y = at(x, y, .93 * r, h, P); col, z = (lit or {}).get(h, (INK, 0.)); big_ = h % 10 == 0
        if z > .01: glow(c, X, Y, .26 * r, col, .85 * z * a)
        disc(c, X, Y, (.019 if big_ else .0125) * r * (1 + 1.6 * z), col if z > .3 else ("#F5F5F5" if big_ else "#99A3B8"), a * dots)
    if marks:
        for h in range(0, 101, 10): X, Y = at(x, y, .80 * r, h, P); stamp(c, S["s"][h], X, Y, .95 * a, r / 3.5)


# ---------------------------------------------------------------- scores, round the dial and unrolled
def bent(u, R, wide, c0, c1, n=12):
    """A line that is a circle of radius R round c0 at u=0, half an hour before twelve o'clock and going clockwise (n hours in all), and a level strip `wide` units long round c1 at u=1.
    Returns a function of (share of the way 0..1, height above the line)."""
    e = max(1e-3, 1 - u); L = (TAU_ * R + (wide - TAU_ * R) * u) * (1 - .36 * np.sin(np.pi * u)); ph = TAU_ * e; rho = L / ph; nu = -np.pi / 2 - np.pi * u + np.pi / n * e
    def arc(s, h): t = nu - (np.asarray(s, float) - .5) * ph; q = rho + np.asarray(h, float); return np.stack([q * np.cos(t), q * np.sin(t)], -1)
    b = arc(np.linspace(0, 1, 181), 0); off = np.array(c0, float) + (np.array(c1, float) - np.array(c0, float)) * u - (b.min(0) + b.max(0)) / 2      # its middle stays in the middle
    return lambda s, h: arc(s, h) + off
def band(c, f, vals, tall, w, a=1., gold=(), color=INK, up=1., curve=None, line=1., below=.55, base=True):
    """Pillars standing on f. vals: one score for each hour. up: how far they've grown. curve: a function of the share of the way, joined up as far as `line`."""
    n = len(vals)
    if base: stroke(c, [f(s, 0) for s in np.linspace(0, 1, 121)], .03, "#AEB7CA", .8 * a)
    for i, h in enumerate(vals):
        s = i / n + .5 / n; H = tall * h * up; q = f(np.array([s - w / n / 2, s + w / n / 2, s + w / n / 2, s - w / n / 2]), np.array([0, 0, H, H])); g = i in gold
        if g: glow(c, *f(s, H), .75, GOLD, .7 * a * up)
        ink(c, GOLD if g else color, a * (1. if g or h > 0 else below)); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.fill()
    if curve is not None and line > .01: s = np.linspace(0, line, max(3, int(220 * line))); p = f(s, tall * curve(s)); stroke(c, p, .15, BG, .7 * a); stroke(c, p, .07, WARM, a)


# ---------------------------------------------------------------- the table of all sums
_r = np.random.default_rng(84); U1, U2, U3 = (_r.random((P, P)) for _ in range(3)); KNOWN = U1 < .30; U1 = U1 / .30
MORE = U3 < .60
C_DARK, C_SHOWN, C_RIGHT, C_WRONG = (rgb(q) for q in ("#1C2231", "#5C6884", "#F5F5F5", "#D9404F"))
def table(c, x, y, s, a=1., shown=1., learned=0., asked=0., right=0., known=None, lost=0., dim=0., flick=0., t=0., wave=0.):
    """shown: share of the shown sums that have lit up. learned: how many of them are right. asked: how many of the others have been tried, right: how many of those are right.
    lost: shown sums that go wrong again. flick: static."""
    if a < .01: return
    K = KNOWN if known is None else known; col = np.empty((P, P, 3)); col[:] = C_DARK; u = U1 if known is None else U3 / .60
    on = K & (u < shown); col[on] = C_SHOWN; ok = on & (U2 < learned); col[ok] = C_RIGHT * (1 - .55 * dim); bad = on & (U2 < lost); col[bad] = C_WRONG
    q = ~K & (U2 < asked); col[q] = C_WRONG * .86; r = U3 if flick <= 0 else (U3 + .37 * int(t * 9)) % 1; col[q & (r < right)] = C_RIGHT
    if wave > .01: col += (wave * .30 * np.exp(-(((np.add.outer(np.arange(P), np.arange(P)) / 226 - .35 * t) % 1 - .5) / .10) ** 2))[..., None]
    im = np.empty((P, P, 4), np.uint8); im[..., :3] = np.clip(col, 0, 1) * 255; im[..., 3] = 255; z = 6; b = np.repeat(np.repeat(im, z, 0), z, 1); b[z - 1::z] = (b[z - 1::z] * .32).astype(np.uint8); b[:, z - 1::z] = (b[:, z - 1::z] * .32).astype(np.uint8); b[..., 3] = 255
    glow(c, x, y, .85 * s, "#5A6B96", .28 * a); paste(c, b, x, y, s, s, a); c.set_line_width(.03); ink(c, "#AEB7CA", .75 * a); c.rectangle(x - s / 2, y - s / 2, s, s); c.stroke()


# ---------------------------------------------------------------- the network's inside: waves and crib sheet
_q = np.random.default_rng(5); _s = np.linspace(0, 1, 70); GREYS = []
for _ in range(120): GREYS.append((_q.uniform(-.95, .95) + sum(_q.normal(0, .42 / k) * np.sin(np.pi * k * _s + _q.uniform(0, 6)) for k in range(1, 9)), _q.uniform(.35, 1.), _q.uniform()))
def tangle(c, x0, x1, y, h, gold=1., grey=1., t=0., lift=0., a=1., glowing=1.):
    """gold: strength of the five waves. grey: how much of the crib sheet is there. lift: how far it's been lifted off."""
    if a < .01: return
    X = x0 + (x1 - x0) * _s; env = np.sin(np.pi * np.clip(_s, .001, .999)) ** .35
    for i, k in enumerate((2, 3.5, 4.5, 5.5, 7)):
        if gold < .01: break
        Y = y + h * (.36 * (i - 2)) + .30 * h / 2 * np.sin(TAU_ * k * _s - 1.4 * t + i); p = np.c_[X, Y]
        for w, o in ((.30, .10 * glowing), (.17, .18 * glowing), (.075, 1.)): stroke(c, p, w * (.4 + .6 * gold), GOLD, o * a * gold)
    for y0, o, u in GREYS:
        if u < grey: z = clip((grey - u) * 8); stroke(c, np.c_[X, y + 1.35 * lift * 4 + h * np.clip(y0, -1.12, 1.12) * env + .05 * np.sin(1.1 * t + 9 * o + 5 * _s)], .032, "#A7AEBF", .62 * o * z * a * (1 - .5 * lift))


def star(c, x, y, r, k, f=1., color=INK, a=1., w=.013, n=P, tip=False):
    """Hops of k hours each, n of them when f = 1."""
    if a < .01 or f <= 0: return
    m = f * n; h = np.r_[np.arange(int(m) + 1), m] * k; i = int(m); p = [at(x, y, r, q, n) for q in np.arange(i + 1) * k]; fr = m - i
    if fr > 1e-6: q0, q1 = np.array(p[-1]), np.array(at(x, y, r, (i + 1) * k, n)); p.append(tuple(q0 + (q1 - q0) * fr))
    if len(p) > 1: stroke(c, p, w, color, a)
    if tip: glow(c, *p[-1], .5, GOLD, .8 * a); disc(c, *p[-1], .09, GOLD, a)


# ---------------------------------------------------------------- all pairs of hours as one cloud
_i, _j = np.meshgrid(np.arange(P), np.arange(P)); _ta, _tb = np.pi / 2 - TAU_ * _i.ravel() / P, np.pi / 2 - TAU_ * _j.ravel() / P; SUMS = (_i + _j).ravel() % P; MEAN = np.c_[(np.cos(_ta) + np.cos(_tb)) / 2, (np.sin(_ta) + np.sin(_tb)) / 2]; TURN = np.c_[np.cos(np.pi / 2 - TAU_ * SUMS / P), np.sin(np.pi / 2 - TAU_ * SUMS / P)]
_w = SUMS / P; HUE = np.stack([np.interp(_w, [0, .2, .4, .6, .8, 1], [int(q[i:i + 2], 16) / 255 for q in ("F4C9A0", "E88B9A", "A987C4", "8FA0A8", "D9D7B8", "F4C9A0")]) for i in (0, 2, 4)], -1)
def discs(c, x, y, r, turned=0., a=1., only=None, others=1., n=1., px=260, jitter=0., t=0.):
    """All 12,769 pairs. turned 0: the point halfway between the two hands, 1: the hand turned on. only: gold for the pairs with this sum, `others` is the strength of the rest."""
    if a < .01: return
    q = MEAN + (TURN - MEAN) * turned; W = 2 * px; k = .94 * px; L = np.zeros((W, W, 3)); D = np.zeros((W, W)); ix, iy = (px + k * q[:, 0]).astype(int), (px - k * q[:, 1]).astype(int); m = np.arange(P * P) < n * P * P if n < 1 else slice(None); wt = np.full(P * P, float(others)); col = HUE.copy()
    if only is not None: g = SUMS == only % P; wt[g] = 1.; col[g] = rgb(GOLD)
    for dx in range(2):
        for dy in range(2): np.add.at(D, (np.clip(iy + dy, 0, W - 1)[m], np.clip(ix + dx, 0, W - 1)[m]), wt[m]); np.add.at(L, (np.clip(iy + dy, 0, W - 1)[m], np.clip(ix + dx, 0, W - 1)[m]), (col * wt[:, None])[m])
    D3 = gaussian_filter(D, .9); L = np.stack([gaussian_filter(L[..., i], .9) for i in range(3)], -1); al = np.clip(1 - np.exp(-1.9 * D3), 0, 1); rgb_ = L / np.maximum(D3, 1e-6)[..., None]; im = np.empty((W, W, 4), np.uint8); im[..., :3] = np.clip(rgb_ * al[..., None], 0, 1) * 255; im[..., 3] = al * 255; paste(c, im, x, y, 2 * r * px / k, 2 * r * px / k, a)


# ---------------------------------------------------------------- the curves of training (drawn by hand round the moments in the paper)
def new_sums(r, leap=10300, width=420): r = np.asarray(r, float); return np.clip(.015 + .15 * np.clip(r / leap, 0, 1) ** 1.7 + (.835 - .0) / (1 + np.exp(-(r - leap) / width)), 0, 1)
def old_sums(r): return 1 - np.exp(-np.asarray(r, float) / 230)
def curve(c, fx, fy, fn, r1, color, w=.09, a=1., r0=0.):
    if r1 - r0 < 5: return
    q = np.linspace(r0, r1, 260); p = np.c_[fx(q), fy(fn(q))]; stroke(c, p, 2.6 * w, color, .13 * a); stroke(c, p, w, color, a)
RX = lambda r: -6.1 + 12.2 * np.asarray(r) / 14000; RY = lambda q: -2.35 + 4.75 * np.asarray(q)
def axes(c, a=1.):
    for q in (.5, 1): stroke(c, [(-6.1, RY(q)), (6.1, RY(q))], .02, "#3A4256", a)
    stroke(c, [(-6.1, RY(0)), (6.1, RY(0))], .04, "#AEB7CA", a)
    for q in (0, 5000, 10000): stroke(c, [(RX(q), RY(0) - .12), (RX(q), RY(0))], .04, "#AEB7CA", a)
def tip(c, r, fn, color=GOLD, a=1.): glow(c, RX(r), RY(fn(r)), .7, color, .7 * a); disc(c, RX(r), RY(fn(r)), .13, color, a)
def ticks(): return VGroup(*[label(s, x, -3.05, 36, SOFT, "BOLD") for s, x in (("0", RX(0)), ("5,000", RX(5000)), ("10,000 rounds", RX(10000)))])
def comb(c, up, gold, a=1., y=-2.6, tall=4.7, t=0., restless=.05):
    """The 56 possible steps as pillars. up: how far they've risen, gold: how far the five have been picked out."""
    for i in range(1, 57):
        x = -6.35 + 12.7 * (i - .5) / 56; g = i in KS; own = .20 + .28 * U2[i, 0]; z = sm(0, .5, up * 1.5 - i / 56); h = tall * (own if not g else own + (.80 + .2 * U2[i, 1] - own) * gold) * z * (1 + restless * np.sin((2.3 + 30 * (restless - .05)) * t + 2 * i))
        if g and gold > .02: glow(c, x, y + h, .8, GOLD, .6 * gold * a)
        rect(c, x - .075, y, .15, h, mix(rgb("#7E879C"), rgb(GOLD), gold if g else 0), a)
    stroke(c, [(-6.5, y), (6.5, y)], .04, "#AEB7CA", a)
def nextcard(s):
    pl = RoundedRectangle(width=13.2, height=3.3, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.95).move_to([0, .1, 0]).set_z_index(24); return pl, VGroup(big("Next", 0, 1.0, 50, SOFT, 26), big(s, 0, -.3, 62, INK, 26))
