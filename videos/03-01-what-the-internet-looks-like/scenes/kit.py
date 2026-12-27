"""Pieces shared by the scenes of 3.1.

    sheet10(kind)   one of the ten invented web pages, large enough to read
    put(c, kind..)  the same page as a small sprite inside a painted picture
    Painted         a full-frame picture repainted from its numbers (as in 2.14); m.time is its own clock
    Wall            thousands of page tiles as one array, painted in strips of 40 rows
    twin            one of the two identical small models that are fed
    RACK            eleven years side by side, for scenes 4, 5 and 7
Kept pages are lit paper, dropped ones go dark. Gold is surprise, red is for errors, no blue.
"""
import json, pathlib, sys
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools"), str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")]
from style import *
import machine as M

HEARD = json.loads((DATA / "word_times.json").read_text())
SOFT, NODE, EDGE, SLATE, PANEL, LEAF = "#B9C0D0", "#1B1F2B", "#59617A", "#5A6273", "#0E1017", "#EFE9DB"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb()); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: "".join(ch for ch in w.lower() if ch.isalnum())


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
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def finish(self, end, t=.35):
        self.until(end - t - .05); self.play(FadeIn(cover(60)), run_time=t); print("animations:", self.renderer.num_plays)


def cover(z=-3): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(z)          # pictures that repaint themselves can't be faded: this goes over them
def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color=PANEL, fill_opacity=.88).move_to(t), t).set_z_index(30)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def plate(s, x, y, size=30, color=INK):
    """A label with a dark plate behind it, for busy pictures."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .18, corner_radius=.12, stroke_color=EDGE, stroke_width=1.6, fill_color=PANEL, fill_opacity=.94).move_to([x, y, 0]), t).set_z_index(20)
def tile(s, x=0., y=0., color=INK, size=30, h=None):
    t = label(s, x, y - .0034 * size, size, color); h = h or size * .0265
    return VGroup(RoundedRectangle(width=t.width + .44 * size / 30, height=h, corner_radius=min(.18 * h, .16), stroke_color=color, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([x, y, 0]), t)
def brick(x, y, w=.6, h=.2): return RoundedRectangle(width=w, height=h, corner_radius=min(.045, h / 2.2), stroke_width=0, fill_color=[interpolate_color(ManimColor(GOLD), ManimColor("#B98A2E"), .5), GOLD], fill_opacity=1).set_sheen_direction(UP).move_to([x, y, 0])
def bricks(n, x, y0, w=.6, h=.26):
    g, k = VGroup(), 0
    while n - k > .04: f = min(1, n - k); hh = max(f * h - .035, .03); g.add(brick(x, y0 + k * h + .02 + hh / 2, w, hh)); k += 1
    return g


# ---------------------------------------------------------------- the ten pages, large: each 2.45 wide and 3.3 high, centred on the origin
LOAF = [(-.52, -.24), (-.60, .02), (-.44, .24), (-.18, .33), (.18, .33), (.44, .24), (.60, .02), (.52, -.24)]
KINDS = ["menu", "words", "hose", "code", "prize", "forum", "bread", "table", "parked", "wedding"]
BROWN, GREYINK = "#8A5A2B", "#6E6A5E"


def loaf(s=1., x=0., y=0., color=PENCIL):
    p = [A(*q) for q in LOAF]; g = VGroup(VMobject(stroke_color=color, stroke_width=4 * s, fill_color=BROWN, fill_opacity=.55).set_points_smoothly(p).add_line_to(p[0]), *[Line(A(u - .07, .02), A(u + .10, .22), color=color, stroke_width=4 * s) for u in (-.28, 0, .28)])
    return g.scale(s).move_to([x, y, 0])


def _t(lines, x, y, size, gap=None, color=PENCIL, weight="MEDIUM"): return typed(lines, x, y, size, gap or size * .0165, color, weight)
def _bar(x, y, w, h, color=GREYINK, o=1.): return Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=o).move_to([x, y, 0])
def _mid(s, y, size, color=PENCIL, weight="BOLD"): return label(s, 0, y, size, color, weight)


def sheet10(kind, s=1., x=0., y=0.):
    paper = VGroup(Rectangle(width=2.55, height=3.4, stroke_width=0, fill_color="#000000", fill_opacity=.4).shift([.06, -.07, 0]), Rectangle(width=2.45, height=3.3, stroke_width=0, fill_color=LEAF if kind == "bread" else PAPER, fill_opacity=1)); L = -1.08; g = VGroup()
    if kind == "menu": g.add(_bar(0, 1.42, 2.45, .46, "#3A3F4C"), _t(["Home   Shop   Help"], L, 1.35, 15, color=INK), *[_bar(L + .55, .92 - .3 * k, 1.1, .1, o=.55) for k in range(3)], *[_bar(.55, .92 - .3 * k, .9, .1, o=.55) for k in range(3)], _bar(0, -.75, 2.45, 1.8, "#F4EFE2"), _t(["We use cookies!"], L, -.25, 18, weight="BOLD"), _t(["Your choice matters", "to us and to our", "214 partners."], L, -.62, 14), _bar(-.55, -1.38, 1.0, .3, PENCIL), label("Accept", -.55, -1.43, 14, INK), _bar(.6, -1.38, 1.0, .3, "#B7B09E"), label("Settings", .6, -1.43, 14, PENCIL))
    if kind == "words": g.add(_t(["PHONE CASE"], L, 1.18, 23, weight="BOLD"), _t(["phone case cheap phone", "case blue phone case", "best phone case phone", "case sale phone case", "buy phone case online", "phone case phone case", "red phone case phone", "case shop phone case", "phone case near me"], L, .78, 13.4, .265))
    if kind == "hose": g.add(*[Circle(r, stroke_color="#4B7A4F", stroke_width=9).move_to([0, .45, 0]) for r in (.72, .52, .32)], Line([.72, .45, 0], [1.0, -.32, 0], color="#4B7A4F", stroke_width=9), _t(["Garden hose, 15 m"], L, -.78, 17, weight="BOLD"), _t(["19.99"], L, -1.08, 18), _bar(0, -1.38, 2.1, .32, "#C77B2B"), label("Add to basket", 0, -1.43, 15, INK))
    if kind == "code": g.add(_t(["<div class=\"x1\">", "{{ title }}", "&nbsp;&nbsp;&amp;", "</td></td></tr>", "undefined", "<span><span>", "%20%20%3Cbr", "ERROR 0x00F", "{{ body }}", "</div></div>"], L, 1.18, 16, .285))
    if kind == "prize": g.add(_bar(0, .1, 2.45, 2.0, "#E39AAE"), _mid("YOU WON!", .55, 29), _mid("Visitor number", .08, 16, weight="MEDIUM"), _mid("1,000,000", -.32, 27), _bar(0, -1.28, 1.9, .4, WRONG), label("CLAIM NOW", 0, -1.34, 18, INK), _bar(0, 1.36, 1.8, .1, o=.5))
    if kind == "forum":
        g.add(_t(["Bread won't rise??"], L, 1.22, 18, weight="BOLD"))
        for k, q in enumerate((["my dough stays flat", "every time, why?"], ["same here, did you", "ever fix it?"], ["water was too hot.", "try it lukewarm"])): g.add(Circle(.12, stroke_width=0, fill_color="#8D7F66", fill_opacity=1).move_to([L + .12, .72 - .82 * k, 0]), _t(q, L + .34, .70 - .82 * k, 14, .24))
    if kind == "bread": g.add(_t(["Why bread rises"], L, 1.16, 20.5, weight="BOLD"), loaf(1.05, 0, .52), _t(["Yeast is alive. It eats", "the sugar in the flour", "and breathes out gas.", "The dough is stretchy,", "so it holds the bubbles", "and grows around them."], L, -.20, 14.2, .255))
    if kind == "table":
        g.add(_t(["Results, week 14"], L, 1.16, 18, weight="BOLD"))
        for k, (a, b) in enumerate((("North", "2 : 1"), ("South", "0 : 0"), ("Lions", "3 : 2"), ("Rovers", "1 : 4"), ("Hill", "2 : 2"), ("Lake", "0 : 1"), ("Park", "5 : 0"))): g.add(_bar(0, .70 - .32 * k, 2.2, .3, "#C4BBA6", .75 if k % 2 == 0 else 0), _t([a], L + .06, .65 - .32 * k, 14.5), _t([b], .45, .65 - .32 * k, 14.5))
    if kind == "parked": g.add(_mid("This domain", .55, 19), _mid("may be for sale", .22, 19), _bar(0, -.35, 1.7, .36, PENCIL), label("Make an offer", 0, -.41, 15, INK), *[_bar(0, -.95 - .2 * k, 1.5, .07, o=.4) for k in range(3)])
    if kind == "plain": pass
    if kind == "wedding": g.add(_t(["Wedding ideas"], L, 1.16, 20, weight="BOLD"), *[Circle(.27, stroke_color="#A88", stroke_width=6).move_to([u, .60, 0]) for u in (-.17, .17)], _t(["brilliant ideas would be", "perfect and make the", "people around you", "amazed! believe me,", "lovely ideas and make", "the people amazed!"], L, -.02, 13.6, .265))
    return VGroup(paper, g).scale(s).move_to([x, y, 0])


# ---------------------------------------------------------------- the same pages as small sprites
SW, SH = 96, 128


def _sprite(kind, seed=0):
    k = 2; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW * k, SH * k); c = cairo.Context(s); c.scale(k, k); r = np.random.default_rng(seed + 7); ink_ = lambda col, a=1.: c.set_source_rgba(*rgb(col), a)
    def bar(x, y, w, h, col=GREYINK, a=.8): ink_(col, a); c.rectangle(x, y, w, h); c.fill()
    def lines(y, n, gap=8., x=9, w=78, a=.75, last=.6): [bar(x, y + gap * i, w * (last if i == n - 1 else r.uniform(.88, 1)), 3.2, a=a) for i in range(n)]
    ink_(LEAF if kind == "bread" else PAPER); c.rectangle(0, 0, SW, SH); c.fill()
    if kind == "menu": bar(0, 0, SW, 16, "#3A3F4C", 1); [bar(8 + 22 * i, 6, 15, 4, INK, .9) for i in range(3)]; lines(26, 3, w=36); lines(26, 3, x=54, w=32); bar(0, 62, SW, 66, "#F4EFE2", 1); bar(8, 72, 60, 7, PENCIL, .9); lines(86, 2); bar(8, 108, 34, 12, PENCIL, 1); bar(50, 108, 34, 12, "#B7B09E", 1)
    if kind == "words": bar(9, 10, 58, 9, PENCIL, .95); [bar(9 + 20 * j, 28 + 9 * i, 16, 4, a=.8) for i in range(11) for j in range(4)]
    if kind == "hose": [(ink_("#4B7A4F"), c.set_line_width(5), c.arc(48, 44, q, 0, 7), c.stroke()) for q in (28, 19, 10)]; bar(9, 86, 66, 7, PENCIL, .9); bar(9, 106, 78, 14, "#C77B2B", 1)
    if kind == "code": [bar(9 + 7 * int(r.integers(0, 4)), 9 + 9 * i, r.uniform(18, 55), 4, PENCIL, .85) for i in range(13)]
    if kind == "prize": bar(0, 26, SW, 74, "#E39AAE", 1); bar(14, 38, 68, 13, PENCIL, 1); bar(22, 60, 52, 6, PENCIL, .7); bar(16, 74, 64, 12, PENCIL, 1); bar(14, 106, 68, 15, WRONG, 1)
    if kind == "forum": bar(9, 10, 66, 7, PENCIL, .95); [(ink_("#8D7F66"), c.arc(15, 34 + 31 * i, 5, 0, 7), c.fill(), lines(29 + 31 * i, 3, 7, 25, 60)) for i in range(3)]
    if kind == "bread":
        bar(9, 9, 72, 8, PENCIL, .95); c.save(); c.translate(48, 44); c.scale(38, -38); P = LOAF; c.move_to(*P[0]); c.curve_to(-.66, -.02, -.60, .2, -.30, .31); c.curve_to(-.1, .36, .1, .36, .30, .31); c.curve_to(.60, .2, .66, -.02, *P[-1]); c.close_path(); ink_(BROWN, .8); c.fill_preserve(); ink_(PENCIL); c.set_line_width(.06); c.stroke()
        for u in (-.28, 0, .28): c.move_to(u - .07, .02); c.line_to(u + .1, .22); c.stroke()
        c.restore(); lines(66, 7)
    if kind == "table": bar(9, 9, 56, 7, PENCIL, .95); [(bar(6, 24 + 13 * i, 84, 12, "#C4BBA6", 1 if i % 2 == 0 else 0), bar(10, 28 + 13 * i, 30, 4), bar(62, 28 + 13 * i, 18, 4)) for i in range(7)]
    if kind == "parked": bar(16, 38, 64, 8, PENCIL, .9); bar(20, 52, 56, 8, PENCIL, .9); bar(18, 72, 60, 14, PENCIL, 1); lines(98, 3, x=20, w=56, a=.4)
    if kind == "wedding": bar(9, 9, 60, 8, PENCIL, .95); [(ink_("#AA8888"), c.set_line_width(4), c.arc(q, 36, 11, 0, 7), c.stroke()) for q in (41, 55)]; lines(58, 8)
    if kind == "plain": bar(9, 10, r.uniform(40, 74), 8, PENCIL, .9); lines(26, 12)
    if kind == "photo": bar(9, 9, 78, 44, "#8C94A3", 1); bar(9, 60, 50, 7, PENCIL, .9); lines(74, 6)
    s.flush(); return s


ALL = KINDS + ["plain", "photo"]; SPRITE = {k: _sprite(k) for k in ALL}


def put(c, kind, x, y, h, rot=0., bright=1., a=1., squash=1.):
    """One small page on a painted picture. bright = 0 leaves a dark sheet with a faint edge."""
    k = h / (SH * 2); c.save(); c.translate(x, y); c.rotate(rot); c.scale(k, -k * squash); c.translate(-SW, -SH)
    if bright > .02: c.set_source_surface(SPRITE[kind]); c.paint_with_alpha(a)
    if bright < .985: c.rectangle(0, 0, SW * 2, SH * 2); c.set_source_rgba(.105, .12, .165, (1 - bright) * a); c.fill()
    c.restore()


def ink(c, color, a=1.): c.set_source_rgba(*(color if isinstance(color, np.ndarray) else rgb(color)), float(np.clip(a, 0, 1)))
def stroke(c, pts, w, color, a=1.): ink(c, color, a); c.set_line_width(w); c.move_to(*pts[0][:2]); [c.line_to(*p[:2]) for p in pts[1:]]; c.stroke()
def rect(c, x, y, w, h, color, a=1.): ink(c, color, a); c.rectangle(x, y, w, h); c.fill()
def camera(c, zoom=1., cx=0., cy=0.): c.scale(zoom, zoom); c.translate(-cx, -cy)


class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["a"], m.to("a", 3). fn(m, c, v) paints on a cairo context whose y runs upwards. live = True repaints every frame, for pictures that use m.time."""
    def __init__(self, fn, live=True, start=0., **v):
        self.v = {k: ValueTracker(float(x)) for k, x in ({"_o": 1.} | v).items()}; self.fn, self.live = fn, live; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = start, None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x, **a): return (self.v[k].animate(**a) if a else self.v[k].animate).set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.last = None; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and (not self.live or now[0] < .002): return self
        self.last = now; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); self.fn(self, c, {k: t.get_value() for k, t in self.v.items()})
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)); out = np.empty_like(a)
        def part(i): q = a[i:i + 40].astype(np.float32); al = q[..., 3:]; out[i:i + 40, :, :3] = np.clip(q[..., 2::-1] / np.maximum(al, 1) * 255, 0, 255); out[i:i + 40, :, 3:] = al * now[0]
        list(M.TEAM.map(part, range(0, self.H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- the wall
COLS, ROWS, CW, CH = 80, 36, .175, .2222         # tiles, and the size of one in frame units
_r = np.random.default_rng(31); RANK = _r.permutation(COLS * ROWS).reshape(ROWS, COLS) / (COLS * ROWS); WHICH = _r.choice(len(ALL), (ROWS, COLS), p=[.09, .10, .08, .09, .06, .08, .012, .08, .07, .07, .15, .118]); TINT = _r.uniform(.80, 1., (ROWS, COLS)).astype(np.float32)


def _atlas(w, h):
    from PIL import Image
    out = np.empty((len(ALL), h, w, 3), np.uint8); out[:] = (rgb(BG) * 255).astype(np.uint8); mw, mh = max(1, round(w * .10)), max(1, round(h * .08))
    for i, k in enumerate(ALL): s = SPRITE[k]; a = np.ndarray((SH * 2, SW * 2, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1))[..., 2::-1]; out[i, mh:h - mh, mw:w - mw] = np.asarray(Image.fromarray(np.ascontiguousarray(a)).resize((w - 2 * mw, h - 2 * mh), Image.BOX))
    return out


class Wall(ImageMobject):
    """Page tiles from edge to edge. Numbers: zoom, cx, cy (in tiles, 0 = middle), p (how many cuts are done, each sweeping from left to right), level.
    cuts: the share still lit before and after each cut.   extra(m, light) may change the light of the tiles."""
    ATLAS = {}
    def __init__(self, cuts=(1., .72, .46, .27, .154), extra=None, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in (dict(zoom=1., cx=0., cy=0., p=0., level=1.) | v).items()}; self.cuts, self.extra, self.last, self.view, self.time = cuts, extra, None, None, 0.; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-6); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    __getitem__, to, set = Painted.__getitem__, Painted.to, Painted.set
    def at(self, r, c): z = self["zoom"]; return A((c + .5 - COLS / 2 - self["cx"]) * CW * z, (ROWS / 2 - r - .5 - self["cy"]) * CH * z)
    def light(self):
        x = (np.arange(COLS) + .5)[None, :] / COLS; L = np.ones((ROWS, COLS), np.float32)
        for k, (a, b) in enumerate(zip(self.cuts, self.cuts[1:])): L *= 1 - ((RANK < a) & (RANK >= b)) * ease(0, .16, self["p"] - k - .84 * x)
        return self.extra(self, L) if self.extra else L
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.extra: return self
        self.last = now; W, H = self.W, self.H; z = self["zoom"]; view = (z, self["cx"], self["cy"])
        if view != self.view:
            self.view = view; w = CW * z * self.px; size = next((q for q in (12, 24, 48, 96, 192) if q >= w * .98), 192); key = (size, round(size * CH / CW)); self.at_ = Wall.ATLAS.setdefault(key, None)
            if self.at_ is None: self.at_ = Wall.ATLAS[key] = _atlas(*key)
            u = (np.arange(W) + .5 - W / 2) / w + COLS / 2 + self["cx"]; q = (np.arange(H) + .5 - H / 2) / (w * CH / CW) + ROWS / 2 - 0 + -self["cy"]; self.col, self.row = np.floor(u).astype(int), np.floor(q).astype(int); self.ix, self.iy = ((u - self.col) * key[0]).astype(int), ((q - self.row) * key[1]).astype(int); self.base = np.empty((H, W, 3), np.uint8)
            def look(i): r = self.row[i:i + 40] % ROWS; self.base[i:i + 40] = self.at_[WHICH[r][:, self.col % COLS], self.iy[i:i + 40, None], self.ix[None, :]]
            list(M.TEAM.map(look, range(0, H, 40)))
        L = (.10 + .90 * np.clip(self.light(), 0, 1.4)) * TINT * self["level"]; out = np.empty((H, W, 4), np.uint8); out[..., 3] = 255; bg = (rgb(BG) * 255).astype(np.float32)
        def shade(i): q = L[self.row[i:i + 40] % ROWS][:, self.col % COLS][..., None].astype(np.float32); out[i:i + 40, :, :3] = np.clip(bg + (self.base[i:i + 40] - bg) * q, 0, 255)
        list(M.TEAM.map(shade, range(0, H, 40))); self.pixel_array = out; return self


# ---------------------------------------------------------------- the small models, a chart, and the years
def twin(x, y, h=3., color=INK, floors=6):
    w = h * .62; g = VGroup(RoundedRectangle(width=w, height=h, corner_radius=.05 * h, stroke_color=color, stroke_width=2.6, fill_color="#171A24", fill_opacity=1)); s = h * .90 / floors
    for k in range(floors): yy = -h * .45 + s * (k + .5); g.add(RoundedRectangle(width=w * .86, height=s * .40, corner_radius=s * .08, stroke_width=0, fill_color="#8D95A9", fill_opacity=.85).move_to([0, yy - s * .21, 0]), RoundedRectangle(width=w * .86, height=s * .30, corner_radius=s * .08, stroke_width=0, fill_color=SLATE, fill_opacity=.9).move_to([0, yy + s * .22, 0]))
    return g.move_to([x, y, 0])


class Chart:
    """Average test score against text read. at(x, y) in data units."""
    def __init__(self, x1, y0, y1, xt, yt, xlab, box=(-5.4, -2.45, 4.0, 2.75)):
        X0, Y0, X1, Y1 = box; self.at = lambda x, y: A(X0 + (X1 - X0) * x / x1, Y0 + (Y1 - Y0) * (y - y0) / (y1 - y0)); g = self.axes = VGroup(Line(A(X0, Y0), A(X1, Y0), color=EDGE, stroke_width=3), Line(A(X0, Y0), A(X0, Y1), color=EDGE, stroke_width=3))
        for t in yt: g.add(Line(self.at(0, t), self.at(x1, t), color=FAINT, stroke_width=2), label(f"{t}%", X0 - .52, self.at(0, t)[1] - .09, 24, SOFT))
        for t in xt: g.add(label(f"{t}", self.at(t, y0)[0], Y0 - .42, 24, SOFT))
        g.add(label(xlab, (X0 + X1) / 2, Y0 - .86, 24, SOFT), typed(["average score on eight tests"], X0, Y1 + .28, 24, color=SOFT)[0])
    def curve(self, xs, ys, color, width=7): return through([self.at(x, 0)[0] for x in xs], [self.at(0, y)[1] for y in ys], color, width)


YEARS = list(range(2013, 2024)); RX = [-6.0 + 1.2 * k for k in range(11)]


class Judge(VGroup):
    """The small model that scores pages: a box with a dial. self.turn(v) is an animation of its needle, v from 0 (drop) to 1 (keep)."""
    def __init__(self, x=0., y=0., s=1.):
        super().__init__(); self.s_ = s; self.c0 = A(x, y - .42 * s); self.v = 0.5
        self.box = RoundedRectangle(width=3.4 * s, height=2.7 * s, corner_radius=.22 * s, stroke_color=INK, stroke_width=3, fill_color=NODE, fill_opacity=1).move_to([x, y, 0])
        self.dial = Arc(1.12 * s, 0, PI, arc_center=self.c0, color=EDGE, stroke_width=9 * s); self.good = Arc(1.12 * s, 0, PI * .3, arc_center=self.c0, color=INK, stroke_width=11 * s); self.needle = Line(self.c0, self.c0 + UP * .98 * s, color=INK, stroke_width=7 * s); self.hub = Dot(self.c0, .1 * s, color=INK); self.name = label("the judge", x, y - 1.10 * s, 27 * s)
        self.add(self.box, self.dial, self.good, self.needle, self.hub, self.name)
    def turn(self, v, **k): d = -(v - self.v) * PI * .92; self.v = v; return Rotate(self.needle, d, about_point=self.c0, **k)
