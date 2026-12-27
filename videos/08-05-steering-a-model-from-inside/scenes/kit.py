"""Pieces shared by the scenes of 8.5, on top of the helpers of 8.1 (copied, so that the two videos stay independent). Pictures are painted with cairo and
numpy on the full-frame `Painted` picture of 5.4; only labels that stand still are Manim text.

    lettering   a text as ready-made letter shapes. Make it in construct(), never while painting. `along` puts its letters on a path
    road        the path of the ribbon: up out of the last river, then away to the right. bend -1 to 1
    ribbon      the band with its rows of text, written letter by letter; torn lets it fall apart
    row         a row of rivers, one over each word, with the gold arrow over the first few and the light that runs to the last one
    slider, barrier, door, person, page   smaller things that return
    Cloud       8.1's cloud
"""
import json, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parents[2] / "05-04-sample-check-keep/scenes")]
from countdown_tree import *
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text())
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


# ---------------------------------------------------------------- letters on a path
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
LOW, MID, HIGH = -1.35, 1.05, 2.85
def road(x, y, bend, end=7.7, reach=3.6, t=0., wave=.05, slope=.03, low=LOW, mid=MID, high=HIGH):
    """Up out of the river at (x, y), over in an arch, and away to the right. bend 1 ends at the height `high`, 0 at `mid`, -1 at `low`."""
    e = mid + (high - mid) * bend if bend > 0 else mid + (mid - low) * bend; u = np.linspace(0, 1, 40)[:, None]; b0, b1, b2, b3 = np.array([x, y - .3]), np.array([x, max(y + .9, .30 * y + .70 * e)]), np.array([x + .36 * reach, e + .04]), np.array([x + reach, e]); B = (1 - u) ** 3 * b0 + 3 * (1 - u) ** 2 * u * b1 + 3 * (1 - u) * u ** 2 * b2 + u ** 3 * b3
    X = np.linspace(x + reach, max(end, x + reach + .5), 40)[1:]; P = np.vstack([B, np.c_[X, e + slope * bend * (X - x - reach)]]); k = np.clip((P[:, 0] - x) / 2, 0, 1); P[:, 1] += wave * k * np.sin(1.5 * P[:, 0] - 2.2 * t); return Path(P)
def shape(c, up, dn): c.move_to(*up[0]); [c.line_to(*q) for q in up[1:]]; [c.line_to(*q) for q in dn[::-1]]; c.close_path()
def ribbon(c, p, rows, n=1., color=INK, a=1., half=.84, start=1.5, gap=.80, grow=1., torn=0., t=0., seed=1, at=None, smooth=0):
    """rows: letterings, from top to bottom. start: how far along they begin; at: or the x where they all begin. n: share of the text that's written. grow: how far the band reaches. torn: lets it fall apart."""
    if a < .01 or grow < .01: return
    end = p.L * grow; s = np.linspace(0, end, max(8, int(190 * grow))); w = half * (.42 / max(half, .84) * .84 + (1 - .42 / max(half, .84) * .84) * ease(0, 1.7 * max(1, half / .84) if at is None else 1.9, s)); rag = np.stack([np.interp(s, np.linspace(0, p.L, 26), q) for q in np.random.default_rng(seed + 7).normal(size=(2, 26))]) * .17 * torn * ease(0, 1.5, s); up, dn = p.side(s, w + rag[0]), p.side(s, -w + rag[1]); up, dn = (gaussian_filter(q, (smooth, 0), mode="nearest") if smooth else q for q in (up, dn)); lo, hi = p.P[:, 1].min() - half, p.P[:, 1].max() + half
    for k in range(5): c.set_line_width(.10 + .13 * k); ink(c, color, .035 * a); shape(c, up, dn); c.stroke()
    g = cairo.LinearGradient(0, lo, 0, hi); g.add_color_stop_rgba(0, *rgb("#0F1420"), .97 * a); g.add_color_stop_rgba(1, *rgb("#28324A"), .97 * a); c.set_source(g); shape(c, up, dn); c.fill()
    for q in (up, dn): stroke(c, q, .055, color, .95 * a)
    k = n * sum(len(r[0]) for r in rows); rng = np.random.default_rng(seed); i, pen = 0, None
    for j, (letters, width) in enumerate(rows):
        off = gap * ((len(rows) - 1) / 2 - j); own = Path(p.side(p.s, off - .165 * gap / .80)); s0 = start + .10 * off if at is None else p.s[np.argmax(p.P[:, 0] >= at)]
        for x, curves, word in letters:
            z = clip(k - i); i += 1; r = rng.normal(size=4); wr = np.random.default_rng(1000 * seed + 100 * j + word).normal(size=4)
            if z < .01 or (s0 + x) / p.L > grow + .02: continue
            q, ang = own.at(s0 + x) if at is None else (lambda e: (e[0] + [0, off - .165 * gap / .80], e[1]))(p.at(s0 + x)); col = INK
            if z < 1 or i >= k: pen = q
            if torn > 0: q = q + torn * (wr[:2] * [.015, .055] + r[:2] * [.008, .035] + .03 * np.array([np.sin(5 * t + 3 * r[2]), np.cos(4 * t + 3 * r[3])])); ang += torn * (.10 * wr[2] + .06 * r[2]); col = mix(rgb(INK), rgb("#FF8A94"), clip(torn * (.45 + .4 * wr[3])))
            c.save(); c.translate(*q); c.rotate(ang); c.scale(.6 + .4 * z, .6 + .4 * z); trace(c, curves); ink(c, col, a * z); c.fill(); c.restore()
    if pen is not None and n < 1: glow(c, *pen, .6, color, .7 * a)


# ---------------------------------------------------------------- the row of rivers
FOOT, TOP = -3.20, .50
def slabs(c, x0, x1, y0, y1, step=.92, a=1., shift=0.):
    """The blocks of the model, behind the rivers."""
    for k in range(int((y1 - y0) / step) + 1):
        y = y0 + step * (k + .5)
        if y + .3 < y1 + .2: box(c, (x0 + x1) / 2, y, x1 - x0, step * .70, .12, "#1D2433", a, "#39435A", .03)
def row(m, c, xs, names, w=.85, top=TOP, a=1., arr=0., on=2, light=0., amp=1., gold=0., look=0., dim=0., foot=FOOT, h=.92, sick=0., rise=1., lit=()):
    """xs: middles of the rivers. names: (sprite, width of the tile). arr: the arrow comes in and lies over the first `on` rivers. light: a pulse runs on to the last river. gold: how gold the first ones are. look: beams from later rivers back to the first."""
    if a < .01: return
    n = len(xs); L, R = xs[0] - w / 2 - .45, xs[-1] + w / 2 + .45; slabs(c, L, R, foot + .62, top - .05, a=a); full, top = top, mix(foot + .5, top, rise)[()]
    for i, x in enumerate(xs):
        flick = 1 - sick * (.35 + .35 * np.sin(23 * m.time + 2 * i)) * (i >= on); water(m, c, x, w, a, foot + .5, top, (1.0 - .55 * dim) * flick, .14, seed=i, speed=.7, scale=1.)
        if gold > .01 and i < on:
            g = cairo.LinearGradient(0, foot + .5, 0, top); g.add_color_stop_rgba(0, *rgb(GOLD), 0); g.add_color_stop_rgba(.42, *rgb("#FFD24A"), .80 * gold * a); g.add_color_stop_rgba(1, *rgb("#FFD24A"), .62 * gold * a); c.set_source(g); c.rectangle(x - w / 2, foot + .5, w, top - foot - .5); c.fill()
    ya = (foot + full) / 2 + .15
    for i in range(on, n):
        if look > .01:
            for j in range(on):
                y = ya + .28 * (i - on) + .1 * j; q = [(mix(xs[i], xs[j], u)[()], y + .55 * np.sin(np.pi * u)) for u in np.linspace(0, 1, 24)]; stroke(c, q, .05 + .14 * clip(amp - 1, 0, 1.6), GOLD, (.40 + .3 * min(1, max(0, amp - 1))) * look * a)
                u = (m.time * .7 + .37 * i + .5 * j) % 1; k = int((1 - u) * 23); glow(c, *q[k], .30 + .25 * clip(amp - 1, 0, 1.6), WARM, .9 * look * a)
    if light > .01 and light < .995:
        z = mix(xs[0], xs[-1], light); y = ya + (top - ya) * sm(.75, 1., light); glow(c, z, y, 1.5, GOLD, .95 * a); disc(c, z, y, .14, WARM, a)
    if arr > .01:
        f = 1 - (1 - min(arr, 1)) ** 3; p = np.array([xs[0] - w / 2 - .12, ya - .45]); q = np.array([xs[on - 1] + w / 2 + .22, ya + .45]); d = (q - p) * (amp - 1); shift = np.array([-7.5 * (1 - f), -1.6 * (1 - f)]); arrow(c, p + shift, q + d + shift, .24 + .08 * clip(amp - 1), GOLD, a, .72, 1.)
    for i, (x, (s, tw, dy)) in enumerate(zip(xs, names)): q = lit[i] if len(lit) else 0; glow(c, x, foot, 1.1, WARM, .8 * q * a); box(c, x, foot, tw, .84, .15, NODE, a, INK, .045); stamp(c, s, x, foot + dy, a, 1 + .08 * q)
class Keep(list):
    """A list that Manim's animations don't copy."""
    def __deepcopy__(self, memo): return self
class Row(Painted):
    """The row with its ribbons. ends = dict(u=dict(lines=[...], color=, size=, ...)): dials un (written), ug (grown), ub (bend), ua (strength), ut (torn). amp 0 to 1 is a short arrow, above 1 a long one. word: which tile is lit."""
    def __init__(self, words_, ends={}, size=36, on=2, w=.85, foot=FOOT, top=TOP, gap=.13, pad=.26, least=.85, extra=None, z=-5, near=(-3.8, -1.55, .15, 1.7), **v):
        self.near = near; self.names = Keep(heads(words_, size, pad, least)); self.xs = spread(self.names, gap=gap); self.on, self.w, self.foot, self.top, self.extra, self.ends = on, w, foot, top, extra, {}; d = dict(a=1., arr=0., gold=0., light=0., look=0., amp=1., dim=0., sick=0., rise=1., word=-1., zoom=1.)
        for k, e in ends.items(): e = dict(e); size_ = e.pop("size", 40); self.ends[k] = Keep([[lettering(q, size_) for q in e.pop("lines")], e]); d |= {k + "n": 0., k + "g": 0., k + "b": 0., k + "a": 1., k + "t": 0.}
        super().__init__(Row.paint, z=z, **(d | v))
    def paint(self, c, v):
        fx, fy, gy, Z = self.near; s = (v["zoom"] - 1) / (Z - 1); c.save(); c.translate(mix(fx, 0, s)[()], mix(fy, gy, s)[()]); c.scale(v["zoom"], v["zoom"]); c.translate(-fx, -fy); self.bands(c, v, False)
        row(self, c, self.xs, self.names, self.w, self.top, v["a"], v["arr"], self.on, v["light"], v["amp"], v["gold"], v["look"], v["dim"], self.foot, sick=v["sick"], rise=v["rise"], lit=[clip(1 - abs(v["word"] - i)) for i in range(len(self.xs))]); self.bands(c, v, True); c.restore()
        if self.extra: self.extra(self, c, v)
    def bands(self, c, v, front):
        for k, (rows, e) in self.ends.items():
            if e.get("front", False) != front: continue
            f = {q: e[q] for q in ("reach", "low", "mid", "high", "wave") if q in e}; g = {q: e[q] for q in e if q not in f and q != "front"}
            if v[k + "a"] * v["a"] > .01 and v[k + "g"] > .01: ribbon(c, road(self.xs[-1], self.top, v[k + "b"], t=self.time, **f), rows, v[k + "n"], a=v[k + "a"] * v["a"], grow=v[k + "g"], torn=v[k + "t"], t=self.time, **g)
HATE = ["I", "hate", "you", "because"]
BAND = dict(size=46, half=1.38, gap=.86, at=.36, smooth=9, low=-1.02, mid=.7, high=2.34, reach=2.6); FULL = dict(size=44, w=1.12, foot=-3.05, top=.95, least=1.22, near=(-3.1, -1.1, .22, 1.5))      # the large row and its ribbons, for scenes 1, 2 and 10
SAD = dict(lines=["you are the most", "disgusting thing I", "have ever seen."], **(BAND | dict(at=.68))); GLAD = dict(lines=["you are so beautiful", "and I want to be", "with you forever."], color=GOLD, **BAND)
def heads(ws, size=36, pad=.26, least=.85): return [(s, max(least, s[1] + pad), label(w, 0, 0, size, INK, "BOLD").get_center()[1] - .0048 * size) for w in ws for s in [sprite(w, size)]]
def spread(names, left=-6.85, gap=.13):
    """Middles for the rivers, so that the tiles stand side by side."""
    x, out = left, []
    for _, tw, _ in names: out.append(x + tw / 2); x += tw + gap
    return out


# ---------------------------------------------------------------- things that return
def written(c, letters, x, y, n, color=INK, a=1.):
    """A lettering centred on (x, y) of which n letters have been written; the last one glows."""
    q, w = letters
    for i, (X, curves, _) in enumerate(q):
        z = clip(n - i)
        if z > .01: c.save(); c.translate(x - w / 2 + X, y); trace(c, curves); ink(c, color, a * z); c.fill(); c.restore()
    if 0 < n < len(q): glow(c, x - w / 2 + q[min(int(n), len(q) - 1)][0], y + .12, .6, color, .6 * a)
def slider(c, x0, x1, y, u, a=1., marks=(), color=GOLD):
    """A long dial. u is where the knob is, 0 to 1."""
    if a < .01: return
    stroke(c, [(x0, y), (x1, y)], .16, "#2C3548", a); X = mix(x0, x1, u)[()]; stroke(c, [(x0, y), (X, y)], .16, color, a)
    for q in marks: stroke(c, [(mix(x0, x1, q)[()], y - .24), (mix(x0, x1, q)[()], y + .24)], .05, SOFT, a)
    glow(c, X, y, .75, color, .6 * a); disc(c, X, y, .25, BG, a); disc(c, X, y, .20, color, a)
def barrier(c, x, y, w, down, a=1., post=1.6, thick=.30):
    """A striped bar on a post at its left end. down 0 is open."""
    if a < .01: return
    box(c, x, y - post / 2 + .1, .42, post, .08, "#39435A", a, "#7D88A3", .035); c.save(); c.translate(x, y); c.rotate((1 - down) * 1.32); n = max(4, int(w / .55)); k = w / n
    box(c, w / 2, 0, w, thick, .07, INK, a)
    for i in range(0, n, 2): c.set_source_rgba(*rgb(WRONG), a); c.move_to(i * k + .12, -thick / 2 + .02); c.line_to(i * k + k + .02, -thick / 2 + .02); c.line_to(i * k + k - .12, thick / 2 - .02); c.line_to(i * k - .02 + (.02 if i == 0 else 0), thick / 2 - .02); c.close_path(); c.fill()
    c.restore(); disc(c, x, y, .27, "#59617A", a); disc(c, x, y, .12, INK, a)
def person(c, x, y, s, color=INK, a=1.):
    """Somebody in a tree pose: one leg, arms joined above the head."""
    if a < .01: return
    c.save(); c.translate(x, y); c.scale(s, s); L = lambda P, w: stroke(c, P, w, color, a)
    disc(c, 0, 1.18, .235, color, a); L([(0, .86), (0, -.05)], .40); L([(0, 0), (.02, -.95), (.0, -1.75)], .25); L([(.0, -1.76), (.26, -1.78)], .17); L([(.05, -.05), (.72, -.52)], .24); L([(.72, -.52), (.10, -.86)], .20); L([(-.10, .74), (-.52, 1.18), (-.05, 1.86)], .15); L([(.10, .74), (.52, 1.18), (.05, 1.86)], .15); L([(0, 1.84), (0, 2.02)], .15); c.restore()
def page(c, x, y, w, h, a=1., dark=False, tilt=0., seed=0, rim=None):
    """A sheet of text that can't be read."""
    if a < .01: return
    c.save(); c.translate(x, y); c.rotate(tilt); box(c, .04, -.05, w, h, .06, "#04050A", .5 * a); box(c, 0, 0, w, h, .06, "#262B38" if dark else PAPER, a, rim, .06); r = np.random.default_rng(seed); n = max(3, int(h / .19)); q = .72 * h / n
    for i in range(n): L = w * (.76 if i < n - 1 else .4) * r.uniform(.86, 1); rect(c, -.38 * w, .36 * h - i * q - .5 * q, L, .42 * q, "#59617A" if dark else "#A39C8A", a)
    c.restore()
def plinth(c, y, a=1.): stroke(c, [(-7.2, y), (7.2, y)], .05, EDGE, a)
def ending(top, *names, size=88): return VGroup(label(top, 0, 1.15, 40, SOFT), *[label(s, 0, -.1 - 1.15 * k, size, INK, "BOLD") for k, s in enumerate(names)]).set_z_index(25)
def reader(c, x, y, r, u, a=1., names=None, hi=0.):
    """A needle over a half circle, from "no" (u = 0) to "yes" (u = 1). names: two sprites for its ends."""
    if a < .01: return
    c.set_line_width(.20); ink(c, "#2C3548", a); c.arc(x, y, r, 0, np.pi); c.stroke(); g = np.pi * (1 - (.13 + .74 * u)); c.set_line_width(.20); ink(c, GOLD if u > .5 else INK, .9 * a); c.arc(x, y, r, max(0, g - .22), min(np.pi, g + .22)); c.stroke(); stroke(c, [(x, y), (x + .86 * r * np.cos(g), y + .86 * r * np.sin(g))], .11, INK, a); disc(c, x, y, .18, INK, a)
    for s, X, on, col in ((names[0], x - r + .1, u < .5, INK), (names[1], x + r - .55, u > .5, GOLD)) if names else ():
        if on and hi > .01: box(c, X, y - .56, s[1] + .45, s[2] + .38, .12, PANEL, a * hi, col, .06)
        stamp(c, s, X, y - .56, a)
def lamp(c, x, y, r, on, a=1.):
    """A round lamp, dark to blazing."""
    if a < .01: return
    glow(c, x, y, r * (2.2 + 2.2 * on), GOLD, .9 * on * a); disc(c, x, y, r, mix(rgb("#242A38"), rgb("#FFE680"), on), a); c.set_line_width(.05 * min(1, r / .3)); ink(c, mix(rgb("#59617A"), rgb(WARM), on), a); c.arc(x, y, r, 0, 7); c.stroke(); disc(c, x - .25 * r, y + .28 * r, r * .34, "#FFFFFF", (.10 + .5 * on) * a)
