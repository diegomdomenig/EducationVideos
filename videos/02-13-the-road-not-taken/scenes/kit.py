"""Pieces shared by the scenes of 2.13, on top of 2.1's machine and 2.3's grid and tiles.

    Grid      2.3's grid with two more numbers. lift: the squares above the diagonal are open too. pre: the first eight words see each other (the two-tower pattern)
    Tower     2.1's building from far away, cut out so that two can stand side by side
    Wall      one tower that becomes hundreds
    Pages     sheets of text streaming upwards, with blanks that come and go
    blank     a tile lying face down with a gold rim; flip turns it over
    Weight    hangs on a string from "mask off"; how far it drops is what the mask costs
"""
import copy, json, pathlib, sys, types
import numpy as np
from PIL import Image, ImageDraw
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
from machine import Machine, Paint, defaults, NIGHT, XS, floor


def borrow(folder, file, name, *swaps):
    """Another video's scene code, unchanged on disk, with a few numbers of our own."""
    f = HERE.parents[1] / folder / "scenes" / file; s = f.read_text(); m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m
    for a, b in swaps:
        if a not in s: raise SystemExit(f"{f.name} has changed: {a!r} not found")
        s = s.replace(a, b)
    exec(compile(s, str(f), "exec"), m.__dict__); return m


borrow("02-03-no-peeking", "kit.py", "peek",
       ("MASK, CURVES = (json.loads((DATA / f).read_text()) for f in (\"mask.json\", \"curves.json\"))", "MASK, CURVES = dict(cheat=dict(grid=[[float(j == min(i + 1, 12)) for j in range(13)] for i in range(13)])), {}"),
       ("base = dict(level=1., att=1., night=0.,", "base = dict(level=1., att=1., night=0., lift=0., pre=0.,"),
       ("ease(0, .16, g(\"night\") * 1.16 - (1 - reach)), 0)", "ease(0, .16, g(\"night\") * 1.16 - (1 - reach)), 0) * (1 - g(\"pre\") * ((I < 8) & (J < 8)))"),
       ("(g(\"may\") * ~future)", "(g(\"may\") * (~future + future * (1 - dark) * np.maximum(g(\"lift\"), g(\"pre\") * ((I < 8) & (J < 8)))))"))
from peek import Grid, rowlabels, stream, strip, tile, beam, cues, everything_out, redraw, ease, rgb, mixc, A, BLUE, SOFT, PANEL, WARM, SENT, ORANGE, TEAL, VIOLET
import peek as peek_


def tile(*a, **k):
    """2.3's tile, with the word always in front of its box."""
    t = peek_tile(*a, **k); t[1].set_z_index(1); return t


peek_tile = peek_.tile; peek_.tile = tile; style_ink = ink_lines


def ink_lines(*a, **k): return style_ink(*a, **k).move_to(ORIGIN)
PAPERS, BERT, GPT2 = (json.loads((DATA / f).read_text()) for f in ("papers.json", "blanks_bert.json", "blanks_gpt2.json"))
SLATE, EDGE = "#5A6273", "#4A5268"


def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.74, 0], aligned_edge=LEFT)
def plate(s, x, y, size=30, color=INK, edge="#59617A"):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .16, corner_radius=.1, stroke_color=edge, stroke_width=1.8, fill_color="#0E1017", fill_opacity=.95).move_to([x, y, 0]), t).set_z_index(6)
def left(t, x): return t.shift(RIGHT * (x - t.get_left()[0]))
def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 50, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.4); scene.until(end)


# ---- blanks
def hatch(w, h, color, gap=.16, opacity=.35, width=1.6):
    """Slanting lines inside a rectangle."""
    g = VGroup(); a, b = w / 2, h / 2
    for c in np.arange(-a - b + gap / 2, a + b, gap):
        x0, x1 = max(-a, c - b), min(a, c + b)
        if x1 - x0 > .03: g.add(Line([x0, x0 - c, 0], [x1, x1 - c, 0], stroke_width=width, color=color, stroke_opacity=opacity))
    return g


def blank(x, y, w=1.3, h=.62, width=4):
    """A word lying face down."""
    r = RoundedRectangle(width=w, height=h, corner_radius=min(.12, h * .19), stroke_color=GOLD, stroke_width=width, fill_color="#2A2618", fill_opacity=1)
    return VGroup(r, hatch(w - .14, h - .14, GOLD, .17, .30)).move_to([x, y, 0])


def flip(scene, a, b, t=.4, *also):
    """Turn a over, so that b lies there."""
    b0 = b.copy(); b.stretch(.02, 0); scene.play(a.animate(rate_func=rate_functions.ease_in_quad).stretch(.02, 0), *also, run_time=t / 2); scene.remove(a); scene.add(b); scene.play(Transform(b, b0, rate_func=rate_functions.ease_out_quad), run_time=t / 2); return b


def shade_over(ts, pad=.10):
    """2.3's night over some tiles: dark, with a faint red hatch."""
    x0, x1 = min(t.get_left()[0] for t in ts) - pad, max(t.get_right()[0] for t in ts) + pad; y0, y1 = min(t.get_bottom()[1] for t in ts) - pad, max(t.get_top()[1] for t in ts) + pad; w, h = x1 - x0, y1 - y0
    return VGroup(Rectangle(width=w, height=h, stroke_width=0, fill_color="#12141C", fill_opacity=.90), hatch(w, h, WRONG, .20, .42)).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0]).set_z_index(3)


def bars(items, xs, base, scale, w=1.1, size=30, pct=27, color=INK):
    """White bars with names below and percentages above."""
    B = VGroup(*[Rectangle(width=w, height=max(.03, scale * p), stroke_width=0, fill_color=color, fill_opacity=.95).move_to([x, base + max(.03, scale * p) / 2, 0]) for (_, p), x in zip(items, xs)])
    return VGroup(B, VGroup(*[label(s, x, base - .46, size) for (s, _), x in zip(items, xs)]), VGroup(*[label(f"{100 * p:.0f}%", x, base + max(.03, scale * p) + .15, pct, SOFT) for (_, p), x in zip(items, xs)]))


def grow(b, t=.6): return AnimationGroup(*[GrowFromEdge(q, DOWN) for q in b[0]], FadeIn(b[1]), FadeIn(b[2], shift=UP * .1), run_time=t)


def minigrid(kind, size=1., n=7):
    """The three patterns, small: "open", "stairs" or "both"."""
    s = size / n; g = VGroup()
    for i in range(n):
        for j in range(n):
            on = kind == "open" or j <= i or (kind == "both" and i < 4 and j < 4); g.add(Square(s * .86, stroke_width=0, fill_color="#C3CADA" if on else "#2A2230", fill_opacity=1).move_to([(j + .5) * s - size / 2, size / 2 - (i + .5) * s, 0]))
    return g


class Light:
    """A picture whose copies are cheap: the same machinery, a frozen image, nothing that updates. FadeOut makes such copies."""
    def __deepcopy__(self, memo):
        c = copy.copy(self); c.updaters = []; c.submobjects = []; c.points = self.points.copy(); c.pixel_array = self.pixel_array.copy(); memo[id(self)] = c; return c


# ---- the building
class Tower(Light, ImageMobject):
    """The whole machine from far away. q: scene units per world unit. level: how brightly it stands there. A band of light climbs when pulse is on, at pulsey (0 at the foot, 1 at the roof)."""
    def __init__(self, scene, x, foot=-2.6, q=.125, stretch=2., level=1., **state):
        self.scene_, self.q, self.foot = scene, q, foot; self.px = config.pixel_height / 8; self.w_ = int((13.3 * q * stretch + .5) * self.px); self.paint = Paint(self.w_, config.pixel_height); self.paint.u = config.pixel_height / 1080
        self.v = {k: ValueTracker(float(z)) for k, z in dict(x=x, level=level, pulse=0., pulsey=0., water=1.).items()}; self.state = defaults() | dict(zoom=q, stretch=stretch, merge=1., gold=0., camx=.22, cam=3.0 - foot / q, foot=2.4, top=47.2) | state
        super().__init__(self.picture(), scale_to_resolution=config.pixel_height); self.stretch_to_fit_height(8).stretch_to_fit_width(self.w_ / self.px).move_to([x, 0, 0]); self.me = id(self); self.add_updater(lambda m, dt: m.fresh())

    def to(self, k, z): return self.v[k].animate.set_value(z)
    def fresh(self): self.pixel_array = self.picture(); self.move_to([self.v["x"].get_value(), 0, 0])
    def roof(self): return self.foot + 44 * self.q
    def picture(self):
        g = {k: t.get_value() for k, t in self.v.items()}
        if g["level"] < .004: return np.zeros((config.pixel_height, self.w_, 4), np.uint8)
        a = np.clip(self.paint(self.state | dict(pulse=g["pulse"], pulsey=2 + 46 * g["pulsey"], water=g["water"]), self.scene_.renderer.time), 0, 1); o = np.clip(((a - NIGHT) / (1 - NIGHT)).max(-1) * 6, 0, 1); return (np.dstack([a, o * g["level"]]) * 255 + .5).astype(np.uint8)


def climb(tw, t=1.2):
    """A band of light goes up through the building."""
    tw.v["pulsey"].set_value(-.1); tw.v["pulse"].set_value(1.); return tw.v["pulsey"].animate(run_time=t, rate_func=linear).set_value(1.15)


class Wall(Light, ImageMobject):
    """z = 1: one tower in the middle. As z falls, the view draws back and there are hundreds."""
    def __init__(self, level=1., z=1.):
        W, H = config.pixel_width, config.pixel_height; p = Paint(int(W * .30), H); p.u = H / 1080; a = np.clip(p(defaults() | dict(zoom=.125, stretch=2., merge=1., gold=0., camx=.22, cam=24.8, foot=2.4, top=47.2), 0.), 0, 1); self.sprite = Image.fromarray((a * 255).astype(np.uint8)); self.v = dict(z=ValueTracker(z), level=ValueTracker(level)); self.last = None
        super().__init__(np.zeros((H, W, 4), np.uint8), scale_to_resolution=H); self.height = 8; self.fresh(); self.add_updater(lambda m, dt: m.fresh())

    def fresh(self):
        z, lv = self.v["z"].get_value(), self.v["level"].get_value()
        if (z, lv) == self.last: return
        self.last = (z, lv); W, H = config.pixel_width, config.pixel_height; sw, sh = self.sprite.size; w, h = max(4, int(sw * z)), max(8, int(sh * z)); s = self.sprite.resize((w, h), Image.LANCZOS); im = Image.new("RGB", (W, H), "#12141C"); nx, ny = int(W / w / 2) + 2, int(H / h / 2) + 2; gap = h * .84
        for j in range(-ny, ny + 1):
            for i in range(-nx, nx + 1): im.paste(s, (int(W / 2 - w / 2 + i * w + (j % 2) * w / 2), int(H / 2 - h / 2 + j * gap)))
        a = np.empty((H, W, 4), np.uint8); a[..., :3] = im; yy, xx = np.mgrid[:H, :W]; near = np.exp(-(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .72)) ** 2) * 1.0); a[..., 3] = (255 * lv * near).astype(np.uint8); self.pixel_array = a


class Pages(Light, ImageMobject):
    """Sheets of text on their way up. About one word in seven is a blank, and the choice changes all the time. stops: the last word of every sheet, a full stop, glows."""
    def __init__(self, scene, level=0., stops=0., cols=6, seed=3, x0=0., x1=1.):
        self.scene_ = scene; self.v = dict(level=ValueTracker(level), stops=ValueTracker(stops)); W, H = config.pixel_width, config.pixel_height; self.cols = cols; pw = int(W / cols * .84); ph = int(pw * 1.32); r = np.random.default_rng(seed); self.sheets = []
        for k in range(9):
            r2 = np.random.default_rng(100 + k % 3); im = Image.new("RGB", (pw, ph), "#CFC8B6"); d = ImageDraw.Draw(im); u = pw / 100; y = 9 * u; last = None
            for l in range(14):
                x = 9 * u
                while x < 86 * u:
                    n = r2.uniform(5, 16) * u
                    if x + n > 92 * u or (l == 13 and x > 55 * u): break
                    if r.random() < .15: d.rounded_rectangle((x, y - .4 * u, x + n, y + 4.6 * u), u, fill="#2A2618", outline="#E0B93C", width=max(1, int(u * .9)))
                    else: d.rounded_rectangle((x, y + .4 * u, x + n, y + 3.6 * u), u * .8, fill="#77725F")
                    x += n + 2.6 * u
                last = (x, y + 3 * u); y += 8.3 * u
            self.sheets.append((im, last))
        self.pw, self.ph = pw, ph; self.off = r.random(cols); super().__init__(np.zeros((H, W, 4), np.uint8), scale_to_resolution=H); self.height = 8; self.me = id(self); self.add_updater(lambda m, dt: m.fresh() if m.me == id(m) else None)

    def to(self, k, z): return self.v[k].animate.set_value(z)
    def fresh(self):
        W, H = config.pixel_width, config.pixel_height; lv, st = (self.v[k].get_value() for k in ("level", "stops")); a = np.zeros((H, W, 4), np.uint8)
        if lv > .004:
            t = self.scene_.renderer.time; im = Image.new("RGB", (W, H), "#12141C"); step = self.ph * 1.10; d = ImageDraw.Draw(im); u = self.pw / 100
            for c in range(self.cols):
                x = int((c + .08) * W / self.cols); z = (t * H * (.10 + .035 * (c % 3)) + self.off[c] * step); n = int(z // step); f = z - n * step
                for q in range(-1, int(H / step) + 2):
                    row = q + n; y = int(q * step - f); s, (ex, ey) = self.sheets[(int(t * 1.6 + c * .37 + row * .61) % 3) * 3 + (row * 5 + c) % 3]; im.paste(s, (x, y))
                    if st > .01: r_ = u * (2.0 + 1.2 * st); [d.ellipse((x + ex - r_ * k, y + ey - r_ * k, x + ex + r_ * k, y + ey + r_ * k), fill=c_) for k, c_ in ((1.9, "#F2D76A"), (1., "#B3202E"))]
            a[..., :3] = np.asarray(im) * .80; a[..., 3] = int(255 * lv)
        self.pixel_array = a


# ---- the weights
def every_number(size, *strings):
    """Shape every number a counter may show, so that the render machines have them all."""
    for t in strings: label(t, 0, 0, size)


class Weight:
    """v points below "mask off"."""
    ready = False
    def __init__(self, x, v=0., top=2.35, scale=.42, name="", color=INK, r=.50):
        every_number(33, *[f"−{k / 10:.1f}" for k in range(110)]) if not Weight.ready else None; Weight.ready = True
        self.v = ValueTracker(v); self.x, self.top, self.scale = x, top, scale; self.name = label(name, x, top + .62, 27, SOFT) if name else VGroup(); self.color = color; self.hook = Dot([x, top, 0], .07, color=INK); self.show = ValueTracker(0.)
        def make():
            y = top - scale * self.v.get_value(); w = VGroup(Line([x, top, 0], [x, y - .34, 0], stroke_width=4, color=SOFT), Circle(.11, stroke_color=SOFT, stroke_width=4).move_to([x, y - .42, 0]), Polygon([x - .66, y - .53, 0], [x + .66, y - .53, 0], [x + .86, y - 1.30, 0], [x - .86, y - 1.30, 0], stroke_color=color, stroke_width=2.5, fill_color="#343B4E", fill_opacity=1).round_corners(.07)); return w
        self.body = redraw(make); self.num = redraw(lambda: label(f"−{self.v.get_value():.1f}", x, top - scale * self.v.get_value() - 1.05, 33, GOLD).set_opacity(self.show.get_value()))
        self.all = VGroup(self.name, self.hook, self.body, self.num)


def glow_rim(t, pad=0., width=6):
    """A gold outline that comes and goes, on top of a tile or a card."""
    b = t[0]; o = b.copy().set_fill(opacity=0).set_stroke(GOLD, width).set_z_index(2); return FadeIn(o, rate_func=there_and_back, remover=True)


def rail(x0, x1, y=2.35): return VGroup(Line([x0, y, 0], [x1, y, 0], stroke_width=7, color=SOFT))


def quote(s, y, size=30, cut=None, x=0.):
    """A strip of lit paper with one line of print, and a marker for part of it."""
    t = label(s, x, y - .10, size, PENCIL, "MEDIUM"); p = VGroup(Rectangle(width=t.width + .9, height=.95, stroke_width=0, fill_color="#000000", fill_opacity=.35).move_to([x + .07, y - .07, 0]), Rectangle(width=t.width + .9, height=.95, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([x, y, 0]))
    a = s.replace(" ", ""); k = a.index(cut.replace(" ", "")) if cut else 0; part = t[k:k + len(cut.replace(" ", ""))] if cut else t
    m = Rectangle(width=part.width + .14, height=.50, stroke_width=0, fill_color="#F2C230", fill_opacity=.8).move_to([part.get_center()[0], y, 0]); return VGroup(p, m, t)


def searchbox(x, y, w=6., size=26, s=""):
    b = RoundedRectangle(width=w, height=.86, corner_radius=.42, stroke_color=INK, stroke_width=2.6, fill_color=PANEL, fill_opacity=1).move_to([x, y, 0]); g = VGroup(Circle(.14, stroke_color=SOFT, stroke_width=4), Line([.10, -.10, 0], [.22, -.22, 0], stroke_width=5, color=SOFT)).move_to([x - w / 2 + .5, y, 0]); t = left(label(s, 0, y - .09, size, INK, "MEDIUM"), x - w / 2 + .9) if s else VGroup(); return VGroup(b, g, t)


def coin(x, y, r=.24): return VGroup(Circle(r, stroke_color="#FFF3B8", stroke_width=2.5, fill_color="#E9C64B", fill_opacity=1), Circle(r * .68, stroke_color="#B8932A", stroke_width=2)).move_to([x, y, 0])
