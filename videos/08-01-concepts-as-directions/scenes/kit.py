"""Pieces shared by the scenes of 8.1. Pictures are painted with cairo and numpy on the full-frame `Painted` picture of 5.4; only words are Manim text.

    board       the Othello board, on a table or, with inner=True, as lines of light on the water of the river. g = how many of our eight moves are played
    water       a stretch of the river, the only blue thing here
    Cloud       thousands of rivers as points in space (illustration), with a sheet of glass that can fold. See its docstring for the dials
    tower       the small model from outside; noise=1 is the untrained one
    sprite      a piece of text as a ready-made picture, for things that fly about by the hundred. Make sprites in construct(), never while painting
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
GAME = json.loads((DATA / "game.json").read_text()); MOVES8 = GAME["moves"]; BEFORE, AFTER = GAME["legal_before"], GAME["legal_after"]
BLUE, FOAM, GREY, PINK, WARM = "#3B82F6", "#B9D7FF", "#8A93A8", "#FF9AA3", "#FFF3D2"
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum()); clip = lambda x, a=0., b=1.: float(np.clip(x, a, b)); sm = lambda a, b, t: float(ease(a, b, t)); mix = lambda a, b, t: np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * t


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
def tile(s, x, y, w=1.42, h=1.1, size=46, color=INK, edge=None):
    g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.17, stroke_color=edge or color, stroke_width=3, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]))
    if s: g.add(label(s, x, y - .0048 * size, size, color, "BOLD"))
    return g.set_z_index(12)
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


# ---------------------------------------------------------------- the river
_r = np.random.default_rng(8); TEX = gaussian_filter(_r.normal(size=(768, 96)), (26, 2.0), mode="wrap"); TEX = (.65 * TEX / TEX.std() + .35 * (lambda q: q / q.std())(gaussian_filter(_r.normal(size=(768, 96)), (9, .9), mode="wrap"))); TEX = np.clip(.42 + .23 * TEX, 0, 1).astype(np.float32)
DEEP, WATER, LIGHT = (rgb(q).astype(np.float32) for q in ("#0B2A63", "#2F74E6", "#B9D7FF"))
def water(m, c, x, w, a=1., y0=-4.1, y1=4.1, bright=1., soft=.16, seed=0, speed=.7, scale=1.):
    """The river between y0 and y1, w units wide."""
    if a < .01 or w < .03 or y1 - y0 < .05: return
    z = m.px / 3; pad = min(soft, .5 * w) * 1.5; W, H = max(6, int((w + 2 * pad) * z)), max(4, int((y1 - y0) * z)); d = (np.arange(W) + .5) / z - w / 2 - pad; y = y1 - (np.arange(H) + .5) / z
    fy = (y / scale - m.time * speed) * 46 + 97 * seed; i0 = np.floor(fy).astype(int); fr = (fy - i0)[:, None]; cx = d / scale * 13 + 17 * seed; j0 = np.floor(cx).astype(int); cf = (cx - j0)[None]; T = lambda i, j: TEX[i[:, None] % 768, j[None] % 96]
    q = (T(i0, j0) * (1 - fr) + T(i0 + 1, j0) * fr) * (1 - cf) + (T(i0, j0 + 1) * (1 - fr) + T(i0 + 1, j0 + 1) * fr) * cf; u = np.clip(np.abs(d) / (w / 2), 0, 1); q = (q * (.62 + .38 * (1 - u ** 3))[None])[..., None]
    col = np.clip((DEEP + (WATER - DEEP) * np.clip(q * 1.45, 0, 1) + (LIGHT - WATER) * np.clip(q - .66, 0, 1) * 1.5) * bright, 0, 1); al = np.where(np.abs(d) < w / 2, 1., .30 * np.exp(-(np.abs(d) - w / 2) / (soft * .5)))[None, :, None] * np.ones((H, 1, 1)); out = np.empty((H, W, 4), np.uint8); out[..., :3] = col * al * 255; out[..., 3:] = al * 255
    paste(c, out, x, (y0 + y1) / 2, w + 2 * pad, y1 - y0, a)


# ---------------------------------------------------------------- the board
def sq(name): return "ABCDEFGH".index(name[0]), int(name[1]) - 1
def spot(x, y, s, name): i, j = sq(name) if isinstance(name, str) else name; q = s / 8; return x + (i - 3.5) * q, y + (3.5 - j) * q
def coin(c, x, y, r, col, a=1., inner=False, turn=0., shine=0.):
    """A disc seen from above. col: 0 black, 1 white; turn 0..1 turns it over."""
    if a < .01: return
    k = abs(np.cos(np.pi * turn)); w = col if turn < .5 else 1 - col; k = max(k, .07); lift = np.sin(np.pi * turn) * .25 * r
    if inner:
        if w: glow(c, x, y, 2.0 * r, INK, .42 * a)
        else: glow(c, x, y, 1.7 * r, FOAM, .22 * a)
    else: c.save(); c.translate(x + .10 * r, y - .16 * r - lift); c.scale(k, 1); disc(c, 0, 0, r * 1.02, "#04050A", .55 * a); c.restore()
    c.save(); c.translate(x, y + lift); c.scale(k, 1); g = cairo.RadialGradient(-.35 * r, .4 * r, .05 * r, 0, 0, r * 1.05)
    A_, B_ = (("#FFFFFF", "#C6CDDB") if w else ("#343B4C", "#07090E")); g.add_color_stop_rgba(0, *rgb(A_), a); g.add_color_stop_rgba(.55, *mix(rgb(A_), rgb(B_), .55), a); g.add_color_stop_rgba(1, *rgb(B_), a); c.set_source(g); c.arc(0, 0, r, 0, 7); c.fill()
    ink(c, "#FFFFFF" if w else ("#CFE2FF" if inner else "#AEB7CA"), a); c.set_line_width((.09 if not w else .05) * r + .008); c.arc(0, 0, r * .96, 0, 7); c.stroke(); c.restore()
    if shine: glow(c, x, y, 2.3 * r, GOLD, .5 * shine * a)


def standing(g):
    """Every disc after g of our moves: name -> (colour, turn, size)."""
    g = clip(g, 0, 8); k = min(int(g), 7); f = g - k; now = GAME["steps"][k - 1]["board"] if k else dict(D4="W", E5="W", E4="B", D5="B"); out = {q: [int(v == "W"), 0., 1.] for q, v in now.items()}
    if f > 0:
        st = GAME["steps"][k]; out[st["move"]] = [int(st["by"] == "W"), 0., sm(0, .30, f)]; x, y = sq(st["move"])
        for q in st["turned"]: d = max(abs(sq(q)[0] - x), abs(sq(q)[1] - y)); out[q][1] = sm(.16 + .16 * d, .52 + .16 * d, f)
    return out
def board(c, x, y, s, g=8., a=1., inner=False, t=0., legal=None, rim=None, over=None, grid=1., wrong=None, drop=None, back=1.):
    """legal: square -> strength of its ring. rim: square -> strength of a gold rim. over: square -> how far it's turned by hand. drop: square -> strength, instead of the whole board at once."""
    if a < .01: return
    q = s / 8; L = x - s / 2; B = y - s / 2; H = q / 1.0
    if not inner:
        box(c, x + .05, y - .09, s + .34, s + .34, .16, "#04050A", .6 * a * back); box(c, x, y, s + .30, s + .30, .16, "#2B3346", a * back, "#59617A", .035); gr = cairo.RadialGradient(x - .2 * s, y + .3 * s, .1 * s, x, y, .85 * s); gr.add_color_stop_rgba(0, *rgb("#2C4A4B"), a * back); gr.add_color_stop_rgba(1, *rgb("#14252B"), a * back); c.set_source(gr); c.rectangle(L, B, s, s); c.fill()
    for i in range(9):
        for P in ([(L + i * q, B), (L + i * q, B + s)], [(L, B + i * q), (L + s, B + i * q)]): stroke(c, P, .030 if inner else .026, FOAM if inner else "#0B1418", (.55 if inner else .9) * a * grid)
    for n, (col, turn, size) in standing(g).items():
        X, Y = spot(x, y, s, n); e = (over or {}).get(n, 0.); d = 1. if drop is None else drop.get(n, 0.)
        col, turn = ((col if turn < .5 else 1 - col), e) if e else (col, turn)        # a disc turned by hand starts from the colour it shows now
        if rim and rim.get(n, 0) > .01: glow(c, X, Y, 1.15 * q, GOLD, .60 * rim[n] * a)        # behind the disc, so that black stays black
        coin(c, X, Y, .40 * q * (1.5 - .5 * size) * (.6 + .4 * d), col, a * size * d, inner, turn)
        if rim and rim.get(n, 0) > .01: z = rim[n]; ink(c, GOLD, z * a); c.set_line_width(.085 * q); c.arc(X, Y, .445 * q, 0, 7); c.stroke()
        if wrong and wrong.get(n, 0) > .01: z = wrong[n]; ink(c, WRONG, z * a); c.set_line_width(.10 * q); c.arc(X, Y, .445 * q, 0, 7); c.stroke()
    for n, z in (legal or {}).items():
        if z > .01: X, Y = spot(x, y, s, n); p = .5 + .5 * np.sin(3.2 * t + sq(n)[0]); glow(c, X, Y, .72 * q, GOLD, (.26 + .14 * p) * z * a); ink(c, GOLD, z * a); c.set_line_width(.075 * q); c.arc(X, Y, (.26 + .02 * p) * q, 0, 7); c.stroke()
def coords(x, y, s, color=SOFT, size=None):
    """The letters under a board and the numbers beside it."""
    q = s / 8; z = size or 34 * q / .8; o = .15 + .30 * z / 34
    return VGroup(*[label("ABCDEFGH"[i], x + (i - 3.5) * q, y - s / 2 - o - .13 * z / 34, z, color, "BOLD") for i in range(8)], *[label(str(j + 1), x - s / 2 - o, y + (3.5 - j) * q - .0050 * z, z, color, "BOLD") for j in range(8)]).set_z_index(8)
def patch(f, W=64):
    """A small board from the file of legal positions, as a picture."""
    im = np.empty((W, W, 4), np.uint8); im[...] = (*[int(255 * v) for v in rgb("#1B3338")], 255); q = W // 8; yy, xx = np.mgrid[:W, :W]; i, j = xx // q, yy // q; d = np.hypot(xx % q - q / 2 + .5, yy % q - q / 2 + .5); v = f[j, i]; im[(xx % q == 0) | (yy % q == 0)] = (14, 24, 29, 255); im[(v == 1) & (d < q * .42)] = (174, 183, 202, 255); im[(v == 1) & (d < q * .30)] = (8, 10, 15, 255); im[(v == 2) & (d < q * .42)] = (245, 245, 245, 255); return im


# ---------------------------------------------------------------- the model from outside
def tower(m, c, x, y0, h, w, n=8, a=1., noise=0., river=.34, bright=1., lit=0.):
    """A stack of n blocks with the river in front. noise=1: the untrained one, full of static."""
    if a < .01: return
    st = h / n; glow(c, x, y0 + h / 2, .62 * h, "#5A6B96", .20 * a)
    for i in range(n):
        y = y0 + st * (i + .5); box(c, x, y, w, st * .80, .10, "#262D3D", a, "#7D88A3", .035); box(c, x, y + st * .27, w * .94, st * .10, .04, "#3A4358", .9 * a)
        if noise > .01:
            r = np.random.default_rng(int(m.time * 7) * 31 + i); K, J = 26, 5; q = r.integers(30, 190, (J, K)).astype(np.uint8); im = np.dstack([q, q, q, np.full_like(q, 255)]); b = np.repeat(np.repeat(im, 6, 0), 6, 1); paste(c, b, x, y, w * .92, st * .62, .85 * noise * a)
    water(m, c, x, river * w, a, y0 - .25, y0 + h + .25, bright, .10, 3, .8, .6)


# ---------------------------------------------------------------- the cloud
_C = np.load(DATA / "cloud.npz"); N = 3600; XYZ = _C["xyz"][:N].astype(float) * [1.95, 1.50, 1.35]; MINE, TURN = _C["mine"][:N].astype(int), _C["turn"][:N].astype(int); BLACK = MINE * TURN; SHUFFLE = np.random.default_rng(5).random((N, 3)); CONF = np.array([rgb(q) for q in ("#FFE680", "#FF9AA3", "#F5F5F5", "#C39BFF", "#E8913C", "#7FC8A9")])[np.random.default_rng(9).integers(0, 6, N)]
class Cloud(Painted):
    """yaw, pitch: how it's turned (it also sways by itself). zoom, x, y: size and place. n: share of the dots that have arrived.
    bw: grey to black and white. my: black and white to mine and yours, as a wave. conf: random colours. gap: pulls mine and yours apart.
    offb, offw: 1 darkens the moments when black, or white, is to move. glass: the sheet's strength; th: its angle, d: its place; fold 0..1; swell: bubbles round every dot. arr: the arrow from yours to mine."""
    def __init__(self, z=-5, extra=None, under=None, sway=.16, **v):
        self.extra, self.under, self.sway = extra, under, sway; super().__init__(Cloud.paint, z=z, **(dict(a=1., yaw=.35, pitch=.20, zoom=1., x=0., y=0., n=1., bw=1., my=0., conf=0., gap=0., offb=0., offw=0., glass=0., th=0., d=0., fold=0., swell=0., arr=0., long=4.4) | v))
    def turned(self, P, v=None):
        g = (lambda k: v[k]) if v else (lambda k: self[k]); y = g("yaw") + self.sway * np.sin(.42 * self.time); p = g("pitch") + .05 * np.sin(.31 * self.time + 1); P = np.atleast_2d(P); X = P[:, 0] * np.cos(y) + P[:, 2] * np.sin(y); Z = -P[:, 0] * np.sin(y) + P[:, 2] * np.cos(y); Y = P[:, 1] * np.cos(p) - Z * np.sin(p); Z = P[:, 1] * np.sin(p) + Z * np.cos(p); k = 15 / (15 - Z)
        return np.c_[X * k * g("zoom") + g("x"), Y * k * g("zoom") + g("y"), Z, k]
    def at(self, p): return self.turned(np.array(p, float))[0][:2]
    def sheet(self, v):
        """The glass as a grid of points: along its line, and in depth."""
        s = np.linspace(-1, 1, 31); th = v["th"]; nrm = np.array([np.cos(th), np.sin(th)]); al = np.array([-nrm[1], nrm[0]]); flat = al[None] * (s * v["long"])[:, None] + nrm[None] * v["d"]
        if v["fold"] > 0:
            u, w = np.array([2, 1]) / 5 ** .5, np.array([-1, 2]) / 5 ** .5; r, L = 1.45, 5.0; reach = 3.9; total = 2 * (L + reach) + np.pi * r; q = (s + 1) / 2 * total; U = np.empty((31, 2))
            for i, e in enumerate(q):
                if e < L + reach: U[i] = u * (-L + e) + w * r
                elif e < L + reach + np.pi * r: b = (e - L - reach) / r; U[i] = u * (reach + r * np.sin(b)) + w * r * np.cos(b)
                else: U[i] = u * (reach - (e - L - reach - np.pi * r)) - w * r
            flat = flat + (U - flat) * v["fold"]
        z = np.linspace(-2.6, 2.6, 7); return np.concatenate([np.c_[flat, np.full(31, b)] for b in z]).reshape(7, 31, 3)
    def paint(self, c, v):
        if self.under: self.under(self, c, v)
        if v["a"] < .01: return
        a = v["a"]; P = XYZ.copy(); P[:, 0] += v["gap"] * MINE; late = np.clip(v["n"] * 1.35 - SHUFFLE[:, 0], 0, .35) / .35; far = (1 - ease(0, 1, late))[:, None]; P = P + far * (SHUFFLE - .5) * [26, 14, 10]
        Q = self.turned(P, v); col = np.where((BLACK > 0)[:, None], rgb("#10131C"), rgb("#F7F7F7")); hollow = (BLACK > 0) * v["bw"]; col = mix(rgb("#8C95AA"), col, v["bw"])
        if v["my"] > 0: w = ease(0, .3, v["my"] * 1.3 - (P[:, 0] + 6) / 12)[:, None]; col = col + (np.where((MINE > 0)[:, None], rgb("#FFDA5C"), rgb("#8D8C92")) - col) * w; hollow = hollow * (1 - w[:, 0])
        if v["conf"] > 0: w = ease(0, .3, v["conf"] * 1.3 - SHUFFLE[:, 1])[:, None]; col = col + (CONF - col) * w; hollow = hollow * (1 - w[:, 0])
        on = 1 - np.where(TURN > 0, v["offb"], v["offw"]) * .93; shade = np.clip(.70 + .085 * Q[:, 2], .42, 1.05); al = a * on * np.clip(late * 3, 0, 1); r = .062 * Q[:, 3] ** 1.4 * v["zoom"] ** .8
        # soft light behind everything, worked out on a coarse grid
        gw, gh = 178, 100; ix = np.clip(((Q[:, 0] + 7.11) / 14.22 * gw).astype(int), 0, gw - 1); iy = np.clip(((4 - Q[:, 1]) / 8 * gh).astype(int), 0, gh - 1); inside = (abs(Q[:, 0]) < 7.1) & (abs(Q[:, 1]) < 4); lum = al * on * inside * np.where(hollow > .5, .25, 1.); L = np.stack([gaussian_filter(np.bincount(iy * gw + ix, lum * col[:, k], gw * gh).reshape(gh, gw), 3.6) for k in range(3)], -1); L = .46 * (1 - np.exp(-L * .85)); im = np.zeros((gh, gw, 4), np.uint8); im[..., :3] = L * 255; im[..., 3] = L.max(-1) * 255; paste(c, im, 0, 0, 14.222, 8)
        jobs = []; order = np.argsort(Q[:, 2]); ga = v["glass"] * a
        if ga > .01:
            S = self.sheet(v); F = self.turned(S.reshape(-1, 3), v).reshape(7, 31, 4)
            for i in range(6):
                for j in range(30): f = F[[i, i, i + 1, i + 1], [j, j + 1, j + 1, j]]; jobs.append((f[:, 2].mean(), f, abs(np.cross(f[1, :2] - f[0, :2], f[3, :2] - f[0, :2]))))
            jobs.sort(key=lambda q: q[0])
        ji = 0; tint = rgb("#CFE0EE"); lw = .016
        def panes(z):
            nonlocal ji
            c.set_antialias(cairo.ANTIALIAS_NONE)
            while ji < len(jobs) and jobs[ji][0] <= z: _, f, area = jobs[ji]; ji += 1; c.set_source_rgba(*tint, .17 * ga); c.move_to(*f[0, :2]); [c.line_to(*q[:2]) for q in f[1:]]; c.close_path(); c.fill()
            c.set_antialias(cairo.ANTIALIAS_DEFAULT)
        T2 = 2 * np.pi; swell = v["swell"]
        for i in order:
            if al[i] < .02: continue
            if ji < len(jobs) and jobs[ji][0] <= Q[i, 2]: panes(Q[i, 2])
            x, y, R, o = Q[i, 0], Q[i, 1], r[i], al[i]
            if abs(x) > 7.3 or abs(y) > 4.2: continue
            k = col[i] * min(shade[i], .84 if hollow[i] < .3 else 1.); c.set_source_rgba(*k, o); c.arc(x, y, R, 0, T2); c.fill()
            if hollow[i] > .3: e = .85 * shade[i] * hollow[i]; c.set_source_rgba(e, e * 1.04, e * 1.16, o); c.set_line_width(lw * 1.5); c.arc(x, y, R * .95, 0, T2); c.stroke()
            else: h = np.minimum(k * 1.2 + .09 + .12 * (shade[i] - .5), 1); c.set_source_rgba(*h, o); c.arc(x - R * .25, y + R * .28, R * .48, 0, T2); c.fill()
            if swell > .01 and SHUFFLE[i, 2] < swell: c.set_source_rgba(*tint, .55 * o); c.set_line_width(lw); c.arc(x, y, R * 1.75, 0, T2); c.stroke()
        panes(1e9)
        if ga > .01:
            for e in (F[0], F[-1], F[:, 0], F[:, -1]): stroke(c, [q[:2] for q in e], .035, "#E6F0F8", .75 * ga)
        if v["arr"] > .01: p, q = self.at([-3.4 * v["arr"], 0, 0]), self.at([3.4 * v["arr"], 0, 0]); arrow(c, p, q, .15, GOLD, a, .62, 1.)
        if self.extra: self.extra(self, c, v)

BENT = float(np.arctan2(2, -1))        # the angle of the flat sheet from which the folded one grows
GRID = [(x, y) for y in (2.55, .85, -.85, -2.55) for x in (-5.75, -3.95)]        # the eight moves as two columns, left of a board
def moves(at=GRID, w=1.55, h=1.25, size=50): return VGroup(*[tile(s, x, y, w, h, size) for s, (x, y) in zip(MOVES8, at)])
def lit(t, color=GOLD): return [t[0].animate.set_stroke(color, 5), t[1].animate.set_color(color)]
BX, BY, BS = 2.35, .12, 7.0         # where the large board stands
