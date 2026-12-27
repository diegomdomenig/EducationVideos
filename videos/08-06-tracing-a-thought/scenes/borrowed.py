"""Helpers and pictures of the other films of Part 8, copied so that the videos stay independent: everything up to `tower` from 8.1 (with its board), photo, lamp and Wheel
from 8.2, the clock from 8.4, lettering, road, ribbon and page from 8.5. Pieces of our own are in kit.py."""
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



# ---------------------------------------------------------------- 8.2
NAMES = ["Paris", "ferret", "satin", "rhyme", "irony"]; FIVE = np.radians(90 - 72 * np.arange(5)); SPOKES = np.stack([np.cos(FIVE), np.sin(FIVE)], 1); TINT = [INK, GOLD, INK, INK, INK]; WAVE = "#5C96F5"; HALF = .5
def poly(c, P, color, a=1.): ink(c, color, a); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
def oval(c, x, y, rx, ry, color, a=1., rot=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); ink(c, color, a); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
def cat(c, a=1.):
    """Eyes at (-.34, .06) and (.34, .06)."""
    for s in (-1, 1): poly(c, [(s * .74, .22), (s * .70, .98), (s * .16, .62)], "#D98A4B", a); poly(c, [(s * .62, .36), (s * .62, .80), (s * .30, .60)], "#F0B8A0", a)
    oval(c, 0, -.02, .80, .72, "#E39A58", a)
    for x in (-.18, 0, .18): stroke(c, [(x, .66), (x * .8, .40)], .06, "#A85F2C", a)
    oval(c, 0, -.36, .40, .28, "#F7E3CC", a)
    for s in (-1, 1): oval(c, s * .34, .06, .20, .17, "#FFF6C9", a); oval(c, s * .34, .06, .15, .15, "#B9D66A", a); oval(c, s * .34, .06, .045, .14, "#15171F", a); disc(c, s * .34 + .06, .12, .03, "#FFFFFF", a)
    poly(c, [(-.09, -.20), (.09, -.20), (0, -.31)], "#C4574E", a); stroke(c, [(0, -.31), (0, -.40)], .025, "#7A4327", a); stroke(c, [(-.16, -.46), (0, -.40), (.16, -.46)], .025, "#7A4327", a)
    for s in (-1, 1):
        for y0, y1 in ((-.28, -.14), (-.34, -.36), (-.40, -.58)): stroke(c, [(s * .22, y0), (s * .98, y1)], .020, "#FFFFFF", a)
def car(c, a=1.):
    """Headlights at (-.55, -.12) and (.55, -.12)."""
    oval(c, 0, -.74, 1.0, .10, "#05060A", .5 * a)
    for s in (-1, 1): box(c, s * .66, -.60, .30, .34, .06, "#14161D", a)
    poly(c, [(-.62, .16), (-.46, .70), (.46, .70), (.62, .16)], "#A93A40", a); poly(c, [(-.52, .18), (-.39, .61), (.39, .61), (.52, .18)], "#A9C6DC", a); poly(c, [(-.30, .18), (-.12, .61), (.06, .61), (-.12, .18)], "#D9EAF6", .7 * a)
    box(c, 0, -.14, 1.84, .70, .18, "#C9474D", a); box(c, 0, .10, 1.62, .12, .06, "#E77F82", .8 * a); box(c, 0, -.16, .62, .30, .06, "#22262F", a)
    for k in range(4): stroke(c, [(-.27, -.26 + .065 * k), (.27, -.26 + .065 * k)], .022, "#C9D1DE", a)
    for s in (-1, 1): disc(c, s * .55, -.12, .19, "#8E97A8", a); disc(c, s * .55, -.12, .155, "#FFF4C4", a); disc(c, s * .55 - .04, -.07, .055, "#FFFFFF", a)
    box(c, 0, -.42, 1.90, .16, .07, "#C2CAD8", a); box(c, 0, -.42, .46, .13, .03, "#F5F5F5", a)
PHOTOS = dict(cat=(cat, "#51688C"), car=(car, "#6E7F74"))
def photo(c, name, x, y, s, a=1., rim=0., tilt=0., w=1.18):
    """A photograph with its centre at (x, y), s units high and w times as wide. rim: a gold edge."""
    if a < .01: return
    fn, bg = PHOTOS[name]; c.save(); c.translate(x, y); c.rotate(tilt)
    if rim > .01: glow(c, 0, 0, .95 * s, GOLD, .40 * rim * a)
    box(c, .05 * s / 3, -.07 * s / 3, w * s + .16, s + .16, .10, "#04050A", .6 * a); box(c, 0, 0, w * s + .14, s + .14, .10, mix(rgb("#E9E6DE"), rgb(GOLD), rim), a); c.rectangle(-w * s / 2, -s / 2, w * s, s); c.clip()
    g = cairo.LinearGradient(0, s / 2, 0, -s / 2); g.add_color_stop_rgba(0, *(rgb(bg) * .95), a); g.add_color_stop_rgba(1, *(rgb(bg) * .55), a); c.set_source(g); c.paint(); c.scale(s * .47, s * .47); fn(c, a); c.restore()
def lamp(c, x, y, r, on=0., a=1., color=GOLD):
    """A neuron: a round lamp with 1.2's bend as its filament."""
    if a < .01: return
    on = clip(on)
    if on > .01: glow(c, x, y, 4.2 * r, color, .55 * on * a); glow(c, x, y, 2.0 * r, color, .5 * on * a)
    disc(c, x, y, r * 1.08, "#05060B", a); g = cairo.RadialGradient(x - .3 * r, y + .35 * r, .05 * r, x, y, r); hot = rgb(color); white = mix(hot, [1, 1, 1], .75)
    g.add_color_stop_rgba(0, *mix(rgb("#3C4560"), white, on), a); g.add_color_stop_rgba(1, *mix(rgb("#1A1F2E"), hot * .92, on), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill(); ink(c, mix(rgb("#7D88A3"), hot, on), a); c.set_line_width(.07 * r + .015); c.arc(x, y, r, 0, 7); c.stroke()
    stroke(c, [(x - .50 * r, y - .22 * r), (x - .02 * r, y - .22 * r), (x + .46 * r, y + .34 * r)], .10 * r, mix(rgb("#8A93A8"), rgb("#4A3A10") if color == GOLD else rgb("#3A0A10"), on), a)
class Wheel(Painted):
    """x, y, R: middle and size. a0..a4: angles in degrees, l0..l4: lengths, o0..o4: how visible. b, bx, by: the river's arrow. ring: the circle. arc: the 72 degrees. sh: shadows of the river on the arrows.
    lit0..lit4: lamps at the tips, ghost: how red they are. grid: the lines of the sheet. shock: 0..1, a ring of light. read: lamps follow the reader's rule, a half taken away and nothing below zero. spin: turns the river. two: the river as two steps, satin and then Paris."""
    def __init__(self, z=-5, extra=None, over=None, **v):
        self.extra, self.over = extra, over; d = dict(x=0., y=0., R=3.0, grid=1., sheet=1., ring=0., arc=0., b=0., bx=0., by=0., sh=0., shock=0., two=0., ghost=0., lamps=0., dim=0., turn=0., wide=0., spin=0., read=0.)
        for i in range(5): d |= {f"a{i}": 90. - 72 * i, f"l{i}": 1., f"o{i}": 1., f"lit{i}": 0.}
        super().__init__(Wheel.paint, z=z, **(d | v))
    def tip(self, i, k=1.): t = np.radians(self[f"a{i}"] + self["turn"]); return np.array([self["x"], self["y"]]) + self["R"] * self[f"l{i}"] * k * np.array([np.cos(t), np.sin(t)])
    def river(self, v=None):
        """Where the river is, turned by spin degrees."""
        g = (lambda k: v[k]) if v else (lambda k: self[k]); s = np.radians(g("spin")); return np.array([np.cos(s) * g("bx") - np.sin(s) * g("by"), np.sin(s) * g("bx") + np.cos(s) * g("by")])
    def reading(self, i): return float(SPOKES[i] @ self.river())
    def called(self, i, size=40, gap=.62, side=.95):
        """The arrow's name, just outside its tip."""
        col = GOLD if i == 1 else INK; w = label(NAMES[i], 0, 0, size, col, "BOLD"); half = w.width / 2; m = w.set_z_index(22); m.at = None
        def go(q):
            p, o = self.tip(i), np.array([self["x"], self["y"]]); d = p - o; d = d / max(np.hypot(*d), 1e-6); at = p + d * [gap + max(0, half - .25) * abs(d[0]) ** .8 * side, gap]; q.move_to([at[0], at[1], 0]); return q
        go(m); m.add_updater(go); return m
    def lay(self, L=None, angles=None, on=None):
        """Animations that move the five arrows."""
        out = []
        for i in range(5):
            if angles is not None: out.append(self.to(f"a{i}", angles[i]))
            if L is not None: out.append(self.to(f"l{i}", L[i]))
            if on is not None: out.append(self.to(f"o{i}", on[i]))
        return out
    def paint(self, c, v):
        X, Y, R = v["x"], v["y"], v["R"]; O = np.array([X, Y])
        if v["sheet"] > .01:
            s, q = v["sheet"], v["wide"]; w = 2.62 * R; x0, x1, y0, y1 = mix(X - w / 2, -7.4, q), mix(X + w / 2, 7.4, q), mix(Y - w / 2, -4.3, q), mix(Y + w / 2, 4.3, q); box(c, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0, .12, "#161B28", .95 * s, "#3A4460", .035)
            gr = cairo.RadialGradient(X, Y, 0, X, Y, (1.5 + q) * R); gr.add_color_stop_rgba(0, *rgb("#33456B"), .55 * s); gr.add_color_stop_rgba(1, *rgb("#33456B"), 0); c.set_source(gr); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
            for k in range(-6, 7):
                g = .5 * R * k; col, lw = ("#5A6785", .032) if k == 0 else ("#2C3650", .018); a = v["grid"] * s
                if y0 < Y + g < y1: stroke(c, [(x0 + .05, Y + g), (x1 - .05, Y + g)], lw, col, a)
                if x0 < X + g < x1: stroke(c, [(X + g, y0 + .05), (X + g, y1 - .05)], lw, col, a)
        if self.extra: self.extra(self, c, v)
        if v["ring"] > .01: ink(c, "#8FA0C4", .55 * v["ring"]); c.set_line_width(.03); c.new_sub_path(); c.arc(X, Y, R, 0, 7); c.stroke()
        T = [np.radians(v[f"a{i}"] + v["turn"]) for i in range(5)]; D = [np.array([np.cos(t), np.sin(t)]) for t in T]; blue = self.river(v) * R; rd = SPOKES @ blue / R
        if v["arc"] > .01:
            for i in range(5): z = clip(v["arc"] * 5 - i); t0, t1 = T[(i + 1) % 5], T[i]; t1 += 2 * np.pi * (t1 < t0); ink(c, GOLD if i == 0 else SOFT, z * (1. if i == 0 else .6)); c.set_line_width(.055 if i == 0 else .035); c.new_sub_path(); c.arc(X, Y, .42 * R, t1 - (t1 - t0) * z + .03, t1 - .03); c.stroke()
        for i in range(5):
            o = v[f"o{i}"] * (1 - .75 * v["dim"])
            if o < .01: continue
            L = R * v[f"l{i}"]; e = O + D[i] * L; hot = max(v[f"lit{i}"], v["read"] * (.40 + .5 * (rd[i] - HALF) if rd[i] > HALF else 0.)); col = mix(rgb(TINT[i]), rgb(WRONG), v["ghost"] * hot)
            if L > .05 * R: arrow(c, O, e, .040 * R, col, o, .15 * R, .5 + .9 * hot)
            elif L > .01: disc(c, *e, .03 * R, col, o)
            if v["sh"] > .01 and v["b"] > .01:
                s = float(D[i] @ blue); f = O + D[i] * s
                if abs(s) > .02 * R: n = 1. if s > 0 else .35; dashed(c, O + blue, f, .022, WARM, .75 * n * v["sh"] * o); stroke(c, [O, f], .085 * R * (.5 + .5 * n), col if s > 0 else "#6A7388", .55 * n * v["sh"] * o)
            if v["lamps"] > .01: lamp(c, *e, .115 * R, hot, v["lamps"] * o, WRONG if v["ghost"] > .5 else (GOLD if i == 1 else WARM))
        if v["b"] > .01:
            if v["two"] > .01:
                s2, s0 = clip(v["two"]), clip(v["two"] - 1); a = O + SPOKES[2] * R * s2; arrow(c, O, a, .045 * R, WAVE, .75 * v["b"], .15 * R, .5)
                if s0 > .01: arrow(c, a, a + SPOKES[0] * R * s0, .045 * R, WAVE, .75 * v["b"], .15 * R, .5)
            if np.hypot(*blue) > .03 * R: arrow(c, O, O + blue, .066 * R, WAVE, v["b"], .21 * R, 1.3); disc(c, *(O + blue), .035 * R, "#DCE9FF", v["b"])
        disc(c, X, Y, .040 * R, INK, max(v["sheet"], .001))
        k = v["shock"]
        if 0 < k < 1:
            f = 1 - k; glow(c, X, Y, 1.7 * R, WARM, .75 * f ** 2)
            for j, w in ((0, .16), (.10, .07)): ink(c, WARM, .95 * f ** 1.3); c.set_line_width(w * R * f + .01); c.new_sub_path(); c.arc(X, Y, max(.01, (k - j) * 1.75 * R), 0, 7); c.stroke()
        if self.over: self.over(self, c, v)

# ---------------------------------------------------------------- 8.4
S = {}
P, KS = 113, (14, 35, 41, 42, 52)
TAU_ = 2 * np.pi; ang = lambda h, n=12: np.pi / 2 - TAU_ * h / n; at = lambda x, y, r, h, n=12: (x + r * np.cos(ang(h, n)), y + r * np.sin(ang(h, n)))
score = lambda k, d, n=P: np.cos(TAU_ * k * np.asarray(d, float) / n)
def numerals():
    """Numbers as ready-made pictures. Call it at the start of construct()."""
    S["n"] = {h: sprite(str(h), 40) for h in range(1, 13)}; S["g"] = {h: sprite(str(h), 40, GOLD) for h in range(1, 13)}; S["s"] = {h: sprite(str(h), 34, SOFT) for h in (*range(0, 113, 10), 8, 9)}; S["b"] = {h: sprite(str(h), 52, GOLD if h in (9, 10) else INK) for h in (17, 105, 9, 8, 10)}
def hand(c, x, y, r, h, n=12, color=INK, a=1., w=.10):
    if a < .01: return
    q = at(x, y, r, h, n); glow(c, *q, .55, color, .45 * a); arrow(c, (x, y), q, w, color, a, 4.2 * w); disc(c, x, y, 1.15 * w, color, a)
def face(c, x, y, r, a=1.):
    if a < .01: return
    glow(c, x, y, 1.45 * r, "#5A6B96", .30 * a); g = cairo.RadialGradient(x - .3 * r, y + .4 * r, .1 * r, x, y, 1.05 * r); g.add_color_stop_rgba(0, *rgb("#232A3A"), a); g.add_color_stop_rgba(1, *rgb("#161B27"), a); c.set_source(g); c.arc(x, y, r, 0, 7); c.fill_preserve(); ink(c, "#AEB7CA", .9 * a); c.set_line_width(.012 + .014 * r); c.stroke()
def great(c, x, y, r, a=1., lit=None, marks=True, dots=1.):
    """113 lights. lit: hour -> (colour, strength)."""
    if a < .01: return
    face(c, x, y, r, a)
    for h in range(P):
        X, Y = at(x, y, .93 * r, h, P); col, z = (lit or {}).get(h, (INK, 0.)); big_ = h % 10 == 0
        if z > .01: glow(c, X, Y, .26 * r, col, .85 * z * a)
        disc(c, X, Y, (.019 if big_ else .0125) * r * (1 + 1.6 * z), col if z > .3 else ("#F5F5F5" if big_ else "#99A3B8"), a * dots)
    if marks:
        for h in range(0, P, 10): X, Y = at(x, y, .80 * r, h, P); stamp(c, S["s"][h], X, Y, .95 * a, r / 3.5)

# ---------------------------------------------------------------- 8.5
LOW, MID, HIGH = -1.35, 1.05, 2.85
def shape(c, up, dn): c.move_to(*up[0]); [c.line_to(*q) for q in up[1:]]; [c.line_to(*q) for q in dn[::-1]]; c.close_path()
def lettering(s, size=44, color=INK, weight="BOLD"):
    """(letters, width). A letter is (middle, curves around that middle, number of its word)."""
    m = label(s, 0, 0, size, color, weight); left = m.get_left()[0]; g = [q for q in m.family_members_with_points()]; owner = [i for i, w in enumerate(s.split()) for _ in w]; owner += [owner[-1]] * max(0, len(g) - len(owner)); out = []
    for q, w in zip(g, owner):
        x = (q.get_left()[0] + q.get_right()[0]) / 2; out.append((x - left, [p[:, :2] - [x, 0] for p in q.get_subpaths()], w))
    return out, m.width
def trace(c, curves):
    for p in curves: c.move_to(*p[0]); [c.curve_to(*p[i + 1], *p[i + 2], *p[i + 3]) for i in range(0, len(p) - 3, 4)]; c.close_path()
class Path:
    """A line through many points, asked by its length."""
    def __init__(self, P): self.P = np.asarray(P, float); d = np.diff(self.P, axis=0); self.s = np.r_[0, np.hypot(*d.T).cumsum()]; self.L = self.s[-1]; a = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); self.a = np.r_[a, a[-1]]
    def at(self, s): return np.array([np.interp(s, self.s, self.P[:, 0]), np.interp(s, self.s, self.P[:, 1])]), float(np.interp(s, self.s, self.a))
    def side(self, s, h):
        p = np.c_[np.interp(s, self.s, self.P[:, 0]), np.interp(s, self.s, self.P[:, 1])]; a = np.interp(s, self.s, self.a); return p + np.c_[-np.sin(a), np.cos(a)] * np.reshape(h, (-1, 1))
def road(x, y, bend, end=7.7, reach=3.6, t=0., wave=.05, slope=.03, low=LOW, mid=MID, high=HIGH):
    """Up out of the river at (x, y), over in an arch, and away to the right. bend 1 ends at the height `high`, 0 at `mid`, -1 at `low`."""
    e = mid + (high - mid) * bend if bend > 0 else mid + (mid - low) * bend; u = np.linspace(0, 1, 40)[:, None]; b0, b1, b2, b3 = np.array([x, y - .3]), np.array([x, max(y + .9, .30 * y + .70 * e)]), np.array([x + .36 * reach, e + .04]), np.array([x + reach, e]); B = (1 - u) ** 3 * b0 + 3 * (1 - u) ** 2 * u * b1 + 3 * (1 - u) * u ** 2 * b2 + u ** 3 * b3
    X = np.linspace(x + reach, max(end, x + reach + .5), 40)[1:]; P = np.vstack([B, np.c_[X, e + slope * bend * (X - x - reach)]]); k = np.clip((P[:, 0] - x) / 2, 0, 1); P[:, 1] += wave * k * np.sin(1.5 * P[:, 0] - 2.2 * t); return Path(P)
def ribbon(c, p, rows, n=1., color=INK, a=1., half=.84, start=1.5, gap=.80, grow=1., torn=0., t=0., seed=1):
    """rows: letterings, from top to bottom. n: share of the text that's written. grow: how far the band reaches. torn: lets it fall apart."""
    if a < .01 or grow < .01: return
    end = p.L * grow; s = np.linspace(0, end, max(8, int(90 * grow))); w = half * (.42 / max(half, .84) * .84 + (1 - .42 / max(half, .84) * .84) * ease(0, 1.7, s)); rag = np.random.default_rng(seed + 7).normal(size=(2, len(s))) * .16 * torn; up, dn = p.side(s, w + rag[0]), p.side(s, -w + rag[1]); lo, hi = p.P[:, 1].min() - half, p.P[:, 1].max() + half
    for k in range(5): c.set_line_width(.10 + .13 * k); ink(c, color, .035 * a); shape(c, up, dn); c.stroke()
    g = cairo.LinearGradient(0, lo, 0, hi); g.add_color_stop_rgba(0, *rgb("#0F1420"), .97 * a); g.add_color_stop_rgba(1, *rgb("#28324A"), .97 * a); c.set_source(g); shape(c, up, dn); c.fill()
    for q in (up, dn): stroke(c, q, .055, color, .95 * a)
    k = n * sum(len(r[0]) for r in rows); rng = np.random.default_rng(seed); i, pen = 0, None
    for j, (letters, width) in enumerate(rows):
        off = gap * ((len(rows) - 1) / 2 - j); own = Path(p.side(p.s, off - .165 * gap / .80)); s0 = start + .10 * off
        for x, curves, word in letters:
            z = clip(k - i); i += 1; r = rng.normal(size=4); wr = np.random.default_rng(1000 * seed + 100 * j + word).normal(size=4)
            if z < .01 or (s0 + x) / own.L > grow + .02: continue
            q, ang = own.at(s0 + x); col = INK
            if z < 1 or i >= k: pen = q
            if torn > 0: q = q + torn * (wr[:2] * [.08, .13] + r[:2] * [.02, .04] + .03 * np.array([np.sin(5 * t + 3 * r[2]), np.cos(4 * t + 3 * r[3])])); ang += torn * (.10 * wr[2] + .06 * r[2]); col = mix(rgb(INK), rgb("#FF8A94"), clip(torn * (.45 + .4 * wr[3])))
            c.save(); c.translate(*q); c.rotate(ang); c.scale(.6 + .4 * z, .6 + .4 * z); trace(c, curves); ink(c, col, a * z); c.fill(); c.restore()
    if pen is not None and n < 1: glow(c, *pen, .6, color, .7 * a)
def page(c, x, y, w, h, a=1., dark=False, tilt=0., seed=0, rim=None):
    """A sheet of text that can't be read."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(tilt); box(c, .04, -.05, w, h, .06, "#04050A", .5 * a); box(c, 0, 0, w, h, .06, "#262B38" if dark else PAPER, a, rim, .06); r = np.random.default_rng(seed); n = max(3, int(h / .19)); q = .72 * h / n
    for i in range(n): L = w * (.76 if i < n - 1 else .4) * r.uniform(.86, 1); rect(c, -.38 * w, .36 * h - i * q - .5 * q, L, .42 * q, "#59617A" if dark else "#A39C8A", a)
    c.restore()
