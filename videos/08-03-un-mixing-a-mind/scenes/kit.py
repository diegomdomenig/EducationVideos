"""Pieces shared by the scenes of 8.3, on top of the helpers of 8.2 (copied, so that the two videos stay independent). Pictures are painted with cairo
and numpy on the full-frame `Painted` picture of 5.4; only words are Manim text. Dot clouds and lamp walls are one image each.

    Wheel, lamp, photo, water    as in 8.2
    dots        thousands of dots as one image, any number of colours
    star, ring  where our own dots lie, the same numbers as in experiments/star.py
    wall        a wall of lamps as one image; plain: lamps up to the horizon
    dial        8.2's dial, how often each idea comes up
    pane        a sheet of glass, the straight cut; tower: a network; slip: a short text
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


# ---------------------------------------------------------------- photographs and lamps
def poly(c, P, color, a=1.): ink(c, color, a); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
def oval(c, x, y, rx, ry, color, a=1., rot=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); ink(c, color, a); c.arc(0, 0, 1, 0, 7); c.fill(); c.restore()
def car(c, a=1.):
    """Headlights at (-.55, -.12) and (.55, -.12)."""
    oval(c, 0, -.74, 1.0, .10, "#05060A", .5 * a)
    for s in (-1, 1): box(c, s * .66, -.60, .30, .34, .06, "#14161D", a)
    poly(c, [(-.62, .16), (-.46, .70), (.46, .70), (.62, .16)], "#A93A40", a); poly(c, [(-.52, .18), (-.39, .61), (.39, .61), (.52, .18)], "#A9C6DC", a); poly(c, [(-.30, .18), (-.12, .61), (.06, .61), (-.12, .18)], "#D9EAF6", .7 * a)
    box(c, 0, -.14, 1.84, .70, .18, "#C9474D", a); box(c, 0, .10, 1.62, .12, .06, "#E77F82", .8 * a); box(c, 0, -.16, .62, .30, .06, "#22262F", a)
    for k in range(4): stroke(c, [(-.27, -.26 + .065 * k), (.27, -.26 + .065 * k)], .022, "#C9D1DE", a)
    for s in (-1, 1): disc(c, s * .55, -.12, .19, "#8E97A8", a); disc(c, s * .55, -.12, .155, "#FFF4C4", a); disc(c, s * .55 - .04, -.07, .055, "#FFFFFF", a)
    box(c, 0, -.42, 1.90, .16, .07, "#C2CAD8", a); box(c, 0, -.42, .46, .13, .03, "#F5F5F5", a)
def bridge(c, a=1.):
    rect(c, -1.4, -1.3, 2.8, 0.80, "#2F5C73", a)
    for x in (-.5, .5): rect(c, x - .05, -.7, .10, 1.45, "#C25B45", a)
    u = np.linspace(-1.3, 1.3, 52); y = lambda x: .72 - .85 * (1 - ((abs(x) - 0) / .5 - 0) ** 2) if abs(x) < .5 else .72 - 1.5 * (abs(x) - .5)
    stroke(c, [(x, y(x)) for x in u], .035, "#E58C76", a); [stroke(c, [(x, y(x)), (x, -.28)], .014, "#E58C76", a) for x in np.linspace(-1.25, 1.25, 26) if y(x) > -.28]; rect(c, -1.4, -.36, 2.8, .11, "#C25B45", a)
PHOTOS = dict(car=(car, "#6E7F74"), bridge=(bridge, "#9CB6C9"))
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
def beamline(c, p, q, a, w=.10, color=GOLD):
    if a < .01: return
    for k in (3.2, 1.8, 1.): stroke(c, [p, q], w * k, color, a * (.16 if k > 1 else .95))


# ---------------------------------------------------------------- the sheet with its arrows
NAMES = ["Paris", "ferret", "satin", "rhyme", "irony"]; FIVE = np.radians(90 - 72 * np.arange(5)); SPOKES = np.stack([np.cos(FIVE), np.sin(FIVE)], 1); TINT = [INK, GOLD, INK, INK, INK]; WAVE = "#5C96F5"; HALF = .5
class Wheel(Painted):
    """x, y, R: middle and size. a0..a4: angles in degrees, l0..l4: lengths, o0..o4: how visible. b, bx, by: the river's arrow. ring: the circle. arc: the 72 degrees. sh: shadows of the river on the arrows.
    lit0..lit4: lamps at the tips, ghost: how red they are. grid: the lines of the sheet. shock: 0..1, a ring of light. read: lamps follow the reader's rule, a half taken away and nothing below zero. spin: turns the river. two: the river as two steps, satin and then Paris."""
    def __init__(self, z=-5, extra=None, over=None, **v):
        self.extra, self.over = extra, over; d = dict(x=0., y=0., R=3.0, grid=1., sheet=1., ring=0., arc=0., b=0., bx=0., by=0., sh=0., shock=0., two=0., ghost=0., lamps=0., dim=0., turn=0., wide=0., spin=0., read=0., known=1.)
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
            L = R * v[f"l{i}"]; e = O + D[i] * L; hot = max(v[f"lit{i}"], v["read"] * (.40 + .5 * (rd[i] - HALF) if rd[i] > HALF else 0.)); col = mix(mix(rgb(INK), rgb(TINT[i]), v["known"]), rgb(WRONG), v["ghost"] * hot)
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


# ---------------------------------------------------------------- rain, as in 8.1
WORDS = "weather mother because river Paris yesterday seven music blue code angry Tuesday ferret window money running London why sleep green doctor three goal bread maybe winter French story law kiss tiger salt dream north engine tax yellow chess old laugh sea verb king irony satin rhyme".split(); _q = np.random.default_rng(21); LX = np.linspace(-6.0, 6.0, 7); LS, LP = _q.uniform(0, 12, 7), _q.uniform(.8, 1.7, 7)
def rain(m, c, S, a):
    for i, x in enumerate(LX):
        for j in range(5):
            y = 5.2 - (j * 2.6 + LS[i] + LP[i] * m.time) % 13; k = (i * 5 + j) % len(S); z = .45 + .55 * abs(np.sin(i * 2.3 + j))
            if abs(y) < 4.6: stamp(c, S[k], x, y, a * z, min(.70 + .30 * z, 1.85 / S[k][1]))


# ---------------------------------------------------------------- dots, thousands as one image
def dots(m, c, groups, r=.028, a=1., halo=.5):
    """groups: (places n by 2, colour, strength of each). Where dots of two colours meet, their colours mix."""
    groups = [(np.asarray(P, float), rgb(q) if isinstance(q, str) else q, np.broadcast_to(np.asarray(w, float), len(P))) for P, q, w in groups if len(P)]
    if a < .01 or not groups: return
    z = min(m.px, 135.); W, H = int(14.222 * z), int(8 * z); k = int(np.ceil(r * z + .5)); o = np.arange(-k, k + 1); oy, ox = [q.ravel() for q in np.meshgrid(o, o, indexing="ij")]; near = np.hypot(ox, oy) < k + .7; ox, oy = ox[near], oy[near]; T = np.zeros((H, W), np.float32); C = np.zeros((H, W, 3), np.float32); hs, hz = [], 10
    for P, q, w in groups:
        on = w > .004; P, w = P[on], w[on]; x, y = (P[:, 0] + 7.111) * z, (4 - P[:, 1]) * z; ok = (x > -k) & (x < W + k) & (y > -k) & (y < H + k); x, y, w = x[ok], y[ok], w[ok]
        if not len(x): continue
        X, Y = np.floor(x).astype(int)[:, None] + ox, np.floor(y).astype(int)[:, None] + oy; al = np.clip(r * z + .5 - np.hypot(X + .5 - x[:, None], Y + .5 - y[:, None]), 0, 1) * w[:, None]; g = (al > 0) & (X >= 0) & (X < W) & (Y >= 0) & (Y < H); L = np.bincount(Y[g] * W + X[g], al[g], W * H).reshape(H, W).astype(np.float32); T += L; C += L[..., None] * q.astype(np.float32)
        if halo > .01: h, l = 8 * hz, 143; i, j = np.clip((y / z * hz).astype(int), 0, h - 1), np.clip((x / z * hz).astype(int), 0, l - 1); hs.append((np.bincount(i * l + j, w, h * l).reshape(h, l), q))
    if hs:
        q = [(gaussian_filter(h, 2.4), col) for h, col in hs]; t = sum(h for h, _ in q); col = sum(h[..., None] * cc for h, cc in q) / np.maximum(t, 1e-6)[..., None]; al = np.clip(1 - np.exp(-t * .55), 0, 1) * .42 * halo; im = np.empty((*t.shape, 4), np.uint8); im[..., :3] = np.clip(col, 0, 1) * al[..., None] * 255; im[..., 3] = al * 255; paste(c, im, 0, 0, 14.3, 8, a)
    al = 1 - np.exp(-2.1 * T); out = np.empty((H, W, 4), np.uint8); out[..., :3] = np.clip(C / np.maximum(T, 1e-6)[..., None], 0, 1) * al[..., None] * 255; out[..., 3] = al * 255; paste(c, out, 0, 0, 14.222, 8, a)
STAR = json.loads((DATA / "star.json").read_text()); _q = np.random.default_rng(0); U5, S5 = _q.random((20000, 5)), None; S5 = _q.random((20000, 5)); N5 = 14000; U5, S5 = U5[:N5], S5[:N5]; COUNT = (U5 < .1).sum(1); _q = np.random.default_rng(4); COMES, FROM = _q.random(N5) ** .45, _q.normal(0, .25, N5)
def star(p=.1):
    """Places (radius 1) and strength of all dots when every idea comes up with chance p. The same texts throughout: more and more of their ideas are mentioned. At .1 it's the star of star.py."""
    w = .04 * min(1., abs(p - .1) / .05) + 1e-9; on = np.clip(1 + (p - U5) / w, 0, 1); return (S5 * on) @ SPOKES, np.clip(on.sum(1), 0, 1)
_q = np.random.default_rng(12); HOUR = _q.uniform(0, 360, 3000); FAR = 1 + .06 * _q.standard_normal(3000); DAY = np.floor(HOUR / 360 * 7) * 360 / 7 + 360 / 14 * 0 + _q.normal(0, 5.5, 3000)
toward = lambda deg: np.stack([np.sin(np.radians(deg)), np.cos(np.radians(deg))], -1)      # degrees clockwise from the top
def ground(c, X=0., Y=0., R=3.2, a=1.):
    """The lit sheet that fills the frame."""
    ink(c, "#161B28", a); c.paint(); g = cairo.RadialGradient(X, Y, 0, X, Y, 2.5 * R); g.add_color_stop_rgba(0, *rgb("#33456B"), .55 * a); g.add_color_stop_rgba(1, *rgb("#33456B"), 0); c.set_source(g); c.paint()
    for k in range(-9, 10): q = .5 * R * k; col, lw = ("#5A6785", .032) if k == 0 else ("#2C3650", .018); stroke(c, [(-7.3, Y + q), (7.3, Y + q)], lw, col, a); stroke(c, [(X + q, -4.2), (X + q, 4.2)], lw, col, a)
def blaze(c, X, Y, R, deg, color, a=1., w=.04, L=1., shine=.6): arrow(c, (X, Y), (X + R * L * np.sin(np.radians(deg)), Y + R * L * np.cos(np.radians(deg))), w * R, color, a, 3.6 * w * R, shine)


# ---------------------------------------------------------------- lamps by the thousand
_dark, _hot = rgb("#29304A"), rgb("#FFFFFF")
def _bulb(t):
    u = (np.arange(t) + .5) / t - .5; d = np.hypot(u[None], u[:, None]); return np.clip((.37 - d) * t + .5, 0, 1).astype(np.float32), np.exp(-(d / .20) ** 2).astype(np.float32), np.clip(1 - np.abs(d - .33) / .05, 0, 1).astype(np.float32)
def wall(m, c, x, y, w, B, col=GOLD, a=1., C=None, off=1., shine=1.):
    """A wall of lamps, w units wide, its middle at (x, y). B: how brightly each burns, rows from the top. C: a colour for each. off: how visible the dark ones are."""
    if a < .01: return
    B = np.clip(np.asarray(B, np.float32), 0, 1); ny, nx = B.shape; h = w * ny / nx; t = max(3, int(round(w / nx * min(m.px, 135.)))); body, core, rim = _bulb(t); big_ = lambda q: np.repeat(np.repeat(q, t, 0), t, 1); til = lambda q: np.tile(q, (ny, nx)); on = big_(B)[..., None]; hot = (np.broadcast_to(rgb(col), (ny, nx, 3)) if C is None else C).astype(np.float32)
    lo = gaussian_filter(np.repeat(np.repeat(np.pad(B[..., None] * hot, ((2, 2), (2, 2), (0, 0))), 4, 0), 4, 1), (3.2, 3.2, 0)); al = np.clip(lo.max(-1) * .75 * shine, 0, 1); im = np.empty((*al.shape, 4), np.uint8); im[..., :3] = np.clip(lo * .75 * shine, 0, 1) * 255; im[..., 3] = al * 255; s = w / nx; paste(c, im, x, y, w + 4 * s, h + 4 * s, a)
    q = til(core)[..., None] * .8; cold = _dark * off + til(rim)[..., None] * .10 * off; warm = big_(hot) * (1 - q) + _hot * q; al = til(body)[..., None] * np.maximum(on, off); out = np.empty((ny * t, nx * t, 4), np.uint8); out[..., :3] = np.clip((cold * (1 - on) + warm * on) * til(body)[..., None], 0, 1) * 255; out[..., 3:] = np.clip(al, 0, 1) * 255; paste(c, out, x, y, w, h, a)
def cell(x, y, w, ny, nx, i, j): s = w / nx; return np.array([x - w / 2 + (j + .5) * s, y + w * ny / nx / 2 - (i + .5) * s])
_h = np.random.default_rng(6).random((512, 512)).astype(np.float32)
def plain(m, c, hor=2.5, share=.05, step=0., go=0., a=1., shine=1.):
    """Lamps in rows up to the horizon. share: how many burn; step: another word, other lamps; go: how far we've travelled."""
    if a < .01: return
    z = min(m.px, 135.) * .75; W = int(14.222 * z); H = int((hor + 4) * z); y = hor - (np.arange(H) + .5) / z; d = 1 / (hor - y); x = (np.arange(W) + .5) / z - 7.111; u = x[None] * d[:, None] * 7.2; v = (d * 26 + go)[:, None]; i, j = np.floor(v).astype(int), np.floor(u).astype(int); fu, fv = u - j - .5, v - i - .5; tall = z / (26 * d ** 2); wide = z / (7.2 * d); sharp = np.clip((np.minimum(tall, wide) - 2.5) / 5, 0, 1)[:, None]; dist = np.hypot(fu, fv); body = np.clip((.38 - dist) * np.minimum(tall, wide)[:, None] + .5, 0, 1)
    s0, f = int(np.floor(step)), step - np.floor(step); f = f * f * (3 - 2 * f); lit = lambda s: (_h[(i + 37 * s) % 512, (j + 91 * s) % 512] < share); b = lit(s0) * (1 - f) + lit(s0 + 1) * f; core = np.exp(-(dist / .2) ** 2); fade = np.clip(1.25 - d / 6, .0, 1)[:, None]; hot = rgb(GOLD); col = _dark[None, None] * (body * sharp + .38 * (1 - sharp))[..., None] * (1 - b[..., None]) + (hot * (1 - .8 * core[..., None]) + .8 * core[..., None]) * (b * (body * sharp + (.55) * (1 - sharp)))[..., None]
    lo = gaussian_filter((b * np.maximum(body, .5 * (1 - sharp)))[::5, ::5], 3.0); lo = np.clip(lo * 1.5 * shine, 0, 1); lo = np.repeat(np.repeat(lo, 5, 0), 5, 1)[:H, :W]; col = np.clip((col + lo[..., None] * hot * .5) * fade[..., None], 0, 1); al = np.clip(np.maximum(col.max(-1), 0), 0, 1); out = np.empty((H, W, 4), np.uint8); out[..., :3] = col * 255; out[..., 3] = al * 255; paste(c, out, 0, (hor - 4) / 2, 14.222, hor + 4, a)


# ---------------------------------------------------------------- 8.2's dial, a pane, a network, a text
where = lambda p: np.radians(220 - 260 * np.log(1 / p) / np.log(20)); DX, DY, DR = -3.75, -.15, 2.15
SAID = [(.1, "1 in 10"), (.125, "1 in 8"), (1 / 6, "1 in 6"), (.2, "1 in 5"), (.3, "3 in 10"), (.4, "4 in 10"), (.5, "1 in 2"), (.6, "6 in 10"), (.7, "7 in 10"), (.8, "8 in 10"), (.9, "9 in 10"), (1., "always")]; said = lambda p: min(SAID, key=lambda q: abs(np.log(q[0] / p)))[1]
def dial(m, c, v):
    """lp: the logarithm of the chance the needle points at."""
    g = where(np.exp(v["lp"])); O = np.array([DX, DY]); glow(c, DX, DY, 3.3, "#5A6B96", .28); ink(c, "#2A3145"); c.set_line_width(.34); c.new_sub_path(); c.arc(DX, DY, DR, where(.05), where(1)); c.stroke(); ink(c, GOLD, .95); c.set_line_width(.13); c.new_sub_path(); c.arc(DX, DY, DR, g, where(1)); c.stroke()
    for p in (1, .2, .1): u = np.array([np.cos(where(p)), np.sin(where(p))]); disc(c, *(O + u * DR), .25, BG); disc(c, *(O + u * DR), .17, INK)
    u = np.array([np.cos(g), np.sin(g)]); disc(c, DX, DY, 1.42, "#1B2030"); ink(c, EDGE); c.set_line_width(.04); c.new_sub_path(); c.arc(DX, DY, 1.42, 0, 7); c.stroke(); n = np.array([-u[1], u[0]]); poly(c, [O + u * (DR - .30), O + u * 1.44 + n * .20, O + u * 1.44 - n * .20], WARM); glow(c, *(O + u * (DR - .1)), .8, GOLD, .6)
def pane(c, x, y, w, h, a=1., lean=.9, lit=0.):
    """A tall sheet of glass, seen a little from the side."""
    if a < .01: return
    P = [(x - w / 2, y - h / 2 - lean / 2), (x + w / 2, y - h / 2 + lean / 2), (x + w / 2, y + h / 2 + lean / 2), (x - w / 2, y + h / 2 - lean / 2)]; glow(c, x, y, .62 * h, "#CFE0EE", (.25 + .4 * lit) * a); g = cairo.LinearGradient(x - w / 2, y + h / 2, x + w / 2, y - h / 2)
    for o, q in ((0, .42), (.45, .20), (.55, .34), (1, .16)): g.add_color_stop_rgba(o, *rgb("#CFE0EE"), q * a)
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.set_source(g); c.fill_preserve(); ink(c, "#E6F0F8", .95 * a); c.set_line_width(.055); c.stroke()
    for f, q in ((.22, .16), (.34, .06)): xx = x - w / 2 + f * w; yy = lean * (f - .5); stroke(c, [(xx, y - .38 * h + yy), (xx + .16 * w, y + .40 * h + yy + .16 * lean)], q, "#FFFFFF", .20 * a)
def tower(m, c, x, y0, h, w, n=8, a=1., noise=0., river=.34, bright=1.):
    """A stack of n blocks with the river in front. noise=1: filled with random numbers, full of static."""
    if a < .01: return
    st = h / n; glow(c, x, y0 + h / 2, .62 * h, "#5A6B96", .20 * a)
    for i in range(n):
        y = y0 + st * (i + .5); box(c, x, y, w, st * .80, .10, "#262D3D", a, "#7D88A3", .035); box(c, x, y + st * .27, w * .94, st * .10, .04, "#3A4358", .9 * a)
        if noise > .01: r = np.random.default_rng(int(m.time * 5) * 31 + i); q = r.integers(30, 190, (5, 26)).astype(np.uint8); paste(c, np.repeat(np.repeat(np.dstack([q, q, q, np.full_like(q, 255)]), 6, 0), 6, 1), x, y, w * .92, st * .62, .85 * noise * a)
    if river > .01: water(m, c, x, river * w, a, y0 - .25, y0 + h + .25, bright, .10, 3, .8, .6)
def slip(c, x, y, s, a=1., color="#E9E6DE", mask=0, lines=4, rot=0., edge=None, seed=0):
    """A short text on paper, s units wide. mask 1: a disguise one has seen before, 2: one nobody has."""
    if a < .01 or s < .02: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); box(c, .03, -.04, 1, .78, .07, "#04050A", .55 * a)
    if edge is not None: glow(c, 0, 0, 1.1, edge, .8 * a)
    box(c, 0, 0, 1, .78, .07, color, a, edge, .06)
    if mask == 0:
        for k in range(lines): q = .72 - .22 * ((k * 5 + seed * 3) % 3 == 0) - .16 * (k == lines - 1); box(c, -.36 + q / 2, .24 - .48 / max(1, lines - 1) * k, q, .055, .02, "#5B6070", a)
    else:
        q = "#20232C"; E = .17 if mask == 1 else .20; box(c, 0, .02, .74, .30, .15, q, a) if mask == 1 else poly(c, [(-.40, .30), (-.24, .12), (0, .17), (.24, .12), (.40, .30), (.34, -.10), (.12, -.22), (0, -.10), (-.12, -.22), (-.34, -.10)], q, a)
        for e in (-1, 1): oval(c, e * E, .02 if mask == 1 else -.02, .085, .055, color, a, 0 if mask == 1 else e * .5)
    c.restore()
def corner(s, size=42, color=GOLD, edge=GOLD, y=3.35):
    """A plate in the upper left corner."""
    p = plate(s, 0, y, size, color, edge); return p.shift(RIGHT * (-6.6 - p.get_left()[0]))
