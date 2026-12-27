"""Pieces shared by the scenes of 2.6: the lamp (one neuron), the wall of lamps, the page of The Moonstone that it reads, paper clippings, and a single large river.
The building itself is 2.1's machine.py. Everything that glows gold is a real value of GPT-2 small, unless a scene says "illustration"."""
import json, pathlib, re, sys
import numpy as np
import cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]; sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
from style import *
from scipy.ndimage import gaussian_filter
import machine
from machine import Machine, XS, PITCH, G0, G1, M0, M1, HIGH, ROOF
floor = machine.floor

HEARD = json.loads((DATA / "word_times.json").read_text()); ONE = json.loads((DATA / "one_neuron.json").read_text()); PICS = json.loads((DATA / "pictures.json").read_text()); LAMPS = np.load(DATA / "lamps.npz")
PAGE = LAMPS["page"].astype(np.float32) / 255 * 8; TOK = list(ONE["page"]["tokens"]); FIRES = np.clip(ONE["page"]["fires"], 0, None); SUMS = np.array(ONE["page"]["sum"])      # block 12's 3,072 values and our neuron's, for every token
for _i in range(len(TOK) - 1):                                     # a closing quotation mark that the tokenizer cut in two
    if TOK[_i].endswith("\ufffd") and TOK[_i + 1].startswith("\ufffd"): TOK[_i], TOK[_i + 1] = TOK[_i][:-1] + "”", TOK[_i + 1][1:]
HERO = 1679; COLS, ROWS = 64, 48
SOFT, NODE, BLUE, EDGE, FOAM, SLATE, ORANGE, TEAL, VIOLET, WARM = "#A7AEBD", "#1B1F2B", "#3B82F6", "#59617A", "#B9D7FF", "#5A6273", "#FF9F43", "#1FA59A", "#C39BFF", "#FFF6DA"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb(), np.float32); mixc = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())


def start_of(file):
    """Seconds of the video before this scene, so that the water flows on across the cuts."""
    me = pathlib.Path(file).name; return sum(float(re.search(r"^END = ([\d.]+)", f.read_text(), re.M).group(1)) for f in sorted(HERE.glob("s[0-9]*.py")) if f.name < me)


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.12): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *ms, t=.35): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t)
    def clear_but(self, *keep, t=.4):
        ms = [m for m in self.mobjects if m not in keep]
        if ms: self.out(*ms, t=t)


# ---- small things
def small(s, x, y):
    t = words(s, 18, SOFT).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.85).move_to(t), t).set_z_index(9)
def tag(s="illustration", x=-6.75): return small(s, x, -3.74)
def says(s, x, y, size=28, color=INK, weight="SEMIBOLD"):
    """One line that starts at x, with its baseline at y."""
    t = label(s, 0, y, size, color, weight); return t.shift(RIGHT * (x - t.get_left()[0]))


def tile(s, x=0., y=0., color=INK, size=30, h=.72, w=None, fill=NODE, text=None):
    t = label(s, x, y - .0034 * size, size, text or color) if s else VGroup(); w = w or (t.width + .44 * size / 30 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.18 * h, stroke_color=color, stroke_width=2.4, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def strip(ws, y, size=34, gap=.12, x=0., gold=(), h=None, blank=1.5):
    """A sentence as word tiles, centred on x. "" is the empty tile."""
    h = h or size * .0265; ts = [tile(w, 0, y, GOLD if k in gold else INK, size, h, None if w else blank) for k, w in enumerate(ws)]; total = sum(t[0].width for t in ts) + gap * (len(ts) - 1); u = x - total / 2
    for t in ts: t.shift(RIGHT * (u + t[0].width / 2 - t[0].get_center()[0])); u += t[0].width + gap
    return VGroup(*ts)


def plate(s, x, y, size=30, color=INK, edge=EDGE):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .12, corner_radius=.1, stroke_color=edge, stroke_width=1.6, fill_color="#0E1017", fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)


def plus(x, y, r=.2, z=5): return VGroup(Circle(r, stroke_color=FOAM, stroke_width=3, fill_color="#173A86", fill_opacity=1), Line([-r * .5, 0, 0], [r * .5, 0, 0], color=FOAM, stroke_width=4), Line([0, -r * .5, 0], [0, r * .5, 0], color=FOAM, stroke_width=4)).move_to([x, y, 0]).set_z_index(z)
def bend(x, y, s=1., color=INK, w=6): return polyline([[-.5, -.22], [0, -.22], [.46, .34]], color, w).scale(s).move_to([x, y, 0])
GLYPHS = {}
def number(s, x, y, size=40, color=INK, left=False):
    """A number that changes while it's on screen, put together from ready-made digits: machines without our font only have shapes that were drawn beforehand."""
    for ch in "0123456789.,":
        if (ch, size) not in GLYPHS: GLYPHS[ch, size] = label(ch, 0, 0, size)
    wide = lambda ch: size * (.0042 if ch in ".," else .0080); g, u = VGroup(), x - (0 if left else sum(map(wide, s)) / 2)
    for ch in s: g.add(GLYPHS[ch, size].copy().set_color(color).shift(RIGHT * (u + wide(ch) / 2 - GLYPHS[ch, size].get_center()[0]) + UP * y)); u += wide(ch)
    return g
def redraw(make):
    g = VGroup(); g.add_updater(lambda q: q.become(make())); return g.update()


def bars(items, x, y, gap=1.0, full=5.2, h=.62, size=36, gold=None, top=1., pct=30, one="%.0f%%"):
    """Lying white bars, names at the left. items: (name, probability). Returns (names, bars, numbers)."""
    N_, B_, P_ = VGroup(), VGroup(), VGroup()
    for k, (s, p) in enumerate(items):
        yy = y - gap * k; c = GOLD if s == gold else INK; w = max(.03, full * p / top); n = label(s, 0, yy - .0034 * size, size, c); n.shift(RIGHT * (x - .25 - n.get_right()[0])); N_.add(n)
        B_.add(Rectangle(width=w, height=h, stroke_width=0, fill_color=c, fill_opacity=.96).move_to([x + w / 2, yy, 0])); v = 100 * p; P_.add(says((f"{v:.1f}%" if v < 7 else f"{v:.0f}%"), x + w + .2, yy - .0034 * pct, pct, c))
    return VGroup(N_, B_, P_)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 58, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)


# ---- painted things
class Painted(ImageMobject):
    """An image worked out afresh for every frame. Give it pic(), which returns rgba from 0 to 1. Numbers in self.v can be animated: x.to("level", 1)."""
    def __init__(self, x, y, w, h, /, **v):
        self.v = {k: ValueTracker(float(a)) for k, a in v.items()}; self.now, self.px = 0., config.pixel_height / 8; self.W, self.H = int(round(w * self.px)), int(round(h * self.px)); super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height)
        self.stretch_to_fit_height(h).stretch_to_fit_width(w).move_to([x, y, 0]); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self
    def fresh(self, dt=0.): self.now += dt; self.pixel_array = (np.clip(self.pic(), 0, 1) * 255 + .5).astype(np.uint8); return self


# tools/finish.sh brightens middling tones, each colour on its own, which leaves a green ring in a wide golden glow. This is the measured way back: what to paint so that a smooth glow comes out in the colour we want.
BLOOM = np.array([0, .025, .05, .075, .101, .127, .149, .175, .2, .225, .25, .275, .3, .325, .351, .373, .392, .409, .427, .447, .464, .481, .496, .512, .531, .548, .57, .593, .621, .674, .75, .775, .8, .825, .847, .873, .899, .925, .95, .975, 1])
before_bloom = lambda c: np.interp(c, np.linspace(0, 1, 41), BLOOM).astype(np.float32)
def rays(d, r, v):
    """Light around a lamp of radius r at distance d, for a brightness v from 0 to about 1."""
    q = np.maximum(d - r, 0) / r; return v * (.62 * np.exp(-q * 1.9) + .26 * np.exp(-q * .62))


class Lamp(Painted):
    """One neuron. v is how strongly it fires (0 to about 9). The filament is the bend."""
    def __init__(self, x, y, r=.9, v=0., reach=4.4, cord=True, level=1.):
        self.r, self.reach, self.cord = r, reach, cord; super().__init__(x, y, 2 * r * reach, 2 * r * reach, v=v, level=level); self.set_z_index(3); self.fresh()
    def pic(self):
        W, H, R = self.W, self.H, self.r * self.px; b = float(np.clip(self["v"] / 6.5, 0, 1.5)); Y, X = np.ogrid[:H, :W]; d = np.hypot(X + .5 - W / 2, Y + .5 - H / 2); fade = np.clip((W / 2 - d) / (W * .16), 0, 1); halo = rays(d, R, b) * fade * (.97 + .03 * np.sin(self.now * 9)); g = rgb("#FFCF66")
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.translate(W / 2, H / 2); c.scale(R, R)
        if self.cord: c.set_source_rgb(.23, .26, .34); c.set_line_width(.05); c.move_to(0, -self.reach); c.line_to(0, -1.2); c.stroke(); c.set_source_rgb(.30, .33, .42); c.rectangle(-.30, -1.34, .60, .40); c.fill(); c.set_source_rgb(.42, .46, .56); [c.rectangle(-.30, -1.28 + .11 * k, .60, .035) for k in range(3)]; c.fill()
        q = cairo.RadialGradient(-.25, -.3, .05, 0, 0, 1); mix = lambda a, z: tuple(np.array(a) + (np.array(z) - np.array(a)) * min(1, b * 1.1)); q.add_color_stop_rgb(0, *mix((.21, .24, .32), (1, .96, .74))); q.add_color_stop_rgb(1, *mix((.09, .105, .15), (.93, .72, .26))); c.arc(0, 0, 1, 0, 7); c.set_source(q); c.fill_preserve(); c.set_source_rgb(*mix((.45, .49, .60), (1, .93, .62))); c.set_line_width(.045); c.stroke()
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(-.52, .26); c.line_to(0, .26); c.line_to(.46, -.36); c.set_source_rgb(*mix((.40, .44, .55), (1, 1, .97))); c.set_line_width(.10 + .03 * b); c.stroke()
        c.arc(-.42, -.46, .16, 0, 7); c.set_source_rgba(1, 1, 1, .07 + .10 * b); c.fill(); s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32) / 255; al = a[..., 3:]; col = a[..., 2::-1]
        back = halo[..., None] * (1 - al); full = al + back; out = np.empty((H, W, 4), np.float32); night = rgb(BG); want = night * (1 - halo[..., None]) + g * halo[..., None]; g = np.clip(night + (before_bloom(want) - night) / np.maximum(halo[..., None], .02), 0, 1.2); out[..., :3] = (col + g * back) / np.maximum(full, .003); out[..., 3:] = full * self["level"]; return out


class Wall(Painted):
    """A wall of lamps that fills the frame, painted like a shader. rows(t) gives all brightnesses at "time" t (0 to 8). cx, cy: the lamp in the middle of the
    frame, in columns and rows; pitch: distance between lamps in frame units; hero: 1 dims every lamp but ours."""
    def __init__(self, rows, cols=COLS, n=ROWS, box=(0, 0, 14.24, 8), star=HERO, **v):
        self.rows, self.cols, self.n, self.star = rows, cols, n, min(star, cols * n - 1); super().__init__(*box, **(dict(t=0., cx=(cols - 1) / 2, cy=(n - 1) / 2, pitch=.222, level=1., hero=0., gain=1.5, glass=1.) | v)); self.key = None; self.set_z_index(-4); self.fresh()
    def where(self, k):
        """Where lamp k is on screen."""
        c = self.get_center(); return c + A((k % self.cols - self["cx"]) * self["pitch"], -(k // self.cols - self["cy"]) * self["pitch"])
    def pic(self):
        p = self["pitch"] * self.px; key = (self["cx"], self["cy"], p)
        if key != self.key:
            self.key = key; u = (np.arange(self.W) + .5 - self.W / 2) / p + key[0]; w = (np.arange(self.H) + .5 - self.H / 2) / p + key[1]; i, j = np.rint(u).astype(int), np.rint(w).astype(int); d = np.hypot((u - i)[None], (w - j)[:, None]).astype(np.float32); ok = ((i >= 0) & (i < self.cols))[None] & ((j >= 0) & (j < self.n))[:, None]; self.k = np.where(ok, np.clip(j, 0, self.n - 1)[:, None] * self.cols + np.clip(i, 0, self.cols - 1)[None], self.cols * self.n)
            soft = 1.2 / p; self.disc = np.clip((.36 - d) / soft + .5, 0, 1) * ok; self.rim = np.exp(-((d - .36) / max(.035, soft * .7)) ** 2) * ok; self.core = np.exp(-(d / .20) ** 2) * ok; self.halo = np.clip(1 - d / .72, 0, 1) ** 2 * ok
        b = np.append(np.clip(self.rows(self["t"]) / 5.5 * self["gain"], 0, 1.25), 0).astype(np.float32); h = self["hero"]
        if h > 0: keep = b[self.star]; b = b * (1 - h); b[self.star] = keep
        v = b[self.k]; dim = np.full(len(b), 1 - .75 * h, np.float32); dim[self.star] = 1; g = self["glass"] * dim[self.k]; out = np.empty((self.H, self.W, 4), np.float32); n = rgb(BG); face, edge, gold, white = rgb("#1D2230"), rgb("#434B60"), rgb("#FFD75E"), rgb("#FFFBE8")
        base = n + (face - n) * (self.disc * g)[..., None] + (edge - n) * (self.rim * g * .55)[..., None]; lit = np.clip(v, 0, 1.25); base += (gold * .95 - base) * (np.clip(self.disc * lit * 1.05, 0, 1))[..., None]; base += (white - base) * np.clip(self.core * lit ** 1.4, 0, 1)[..., None]; base += gold * (self.halo * lit * .30 * (1 - self.disc))[..., None]
        out[..., :3] = base; out[..., 3] = self["level"]; return out


def page_rows(t):
    """The wall while the page is read: t counts tokens, and the lamps fade from one word's values to the next."""
    t = float(np.clip(t, 0, len(PAGE) - 1)); i = int(t); f = ease(.35, .9, t - i); return PAGE[i] * (1 - f) + PAGE[min(i + 1, len(PAGE) - 1)] * f


# ---- text whose words can be found again
class Words(VGroup):
    """One line of text starting at x, baseline y. self.w[k] is the k-th word (split at spaces), as a group of letters."""
    def __init__(self, s, x=0., y=0., size=30, color=INK, weight="MEDIUM"):
        m = words("x" + s, size, color, weight, disable_ligatures=True); foot = m[0].get_bottom()[1]; q = list(m)[1:]; q = [z for z, ch in zip(q, s) if ch != " "] if len(q) == len(s) else q; super().__init__(*q); self.shift([x - self.get_left()[0], y - foot, 0]); self.w, k = [], 0; self.base = y
        for q in s.split(): self.w.append(VGroup(*self[k:k + len(q)])); k += len(q)
        if k != len(self): raise ValueError(f"{k} letters, {len(self)} shapes in {s!r}")


class Clip(VGroup):
    """A clipping from the page: dark letters on paper. gold: words that lit the lamp. white: pairs of words joined by a thread above. self.paper, .text, .marks, .threads"""
    def __init__(self, s, x=0., y=0., size=38, gold=(), white=(), pad=.42, seed=1, w=None, most=13.2):
        super().__init__(); self.text = Words(s, 0, 0, size, "#1C1E26", "SEMIBOLD")
        if self.text.width > most - 2 * pad: size *= (most - 2 * pad) / self.text.width; self.text = Words(s, 0, 0, size, "#1C1E26", "SEMIBOLD")
        h = size * .0245 + .42; r = np.random.default_rng(seed); W = w or self.text.width + 2 * pad; self.text.shift(LEFT * self.text.width / 2)
        top, bot = [[a, h / 2 + r.normal(0, .012), 0] for a in np.linspace(-W / 2, W / 2, 9)], [[a, -h / 2 + r.normal(0, .012), 0] for a in np.linspace(W / 2, -W / 2, 9)]; ends = lambda a, u, v: [[a + r.normal(0, .035), b, 0] for b in np.linspace(u, v, 7)[1:-1]]
        self.paper = Polygon(*top, *ends(W / 2, h / 2, -h / 2), *bot, *ends(-W / 2, -h / 2, h / 2), stroke_width=0, fill_color=PAPER, fill_opacity=1); self.shade = self.paper.copy().set_fill("#000000", .35).shift([.07, -.08, 0]); self.text.shift(DOWN * size * .0038 + DOWN * .02); base = -size * .0038 - .02
        self.marks = VGroup(*[Rectangle(width=self.text.w[k].width + .16, height=size * .0170 + .14, stroke_width=0, fill_color="#FFD34D", fill_opacity=.95).move_to([self.text.w[k].get_center()[0], base + size * .0042, 0]) for k in gold])
        self.threads = VGroup(*[ArcBetweenPoints(A(self.text.w[a].get_center()[0], h / 2 + .06), A(self.text.w[b].get_center()[0], h / 2 + .06), angle=-min(PI * .42, 4 * np.arctan(.72 / (self.text.w[b].get_center()[0] - self.text.w[a].get_center()[0]))), color="#FFFFFF", stroke_width=4) for a, b in white]); self.add(self.shade, self.paper, self.marks, self.text, self.threads); self.shift([x, y, 0])


class Page(Painted):
    """The page of The Moonstone, lit by a reading light and by the lamp.
    x, y: the point of the page in the middle of the frame (page units, y down from the top); zoom; read: how many words have been read; spot: strength of the reading light;
    lamp: how strongly the lamp shines on the paper; lx, ly: where the lamp hangs in the frame; lit: how gold the words that lit the lamp are; ox: shift of the page in the frame."""
    WIDE, GAP, LEFT_, TOP_, SIZE = 10.4, .66, .72, .80, 31
    made = None
    def __init__(self, box=(0, 0, 14.24, 8), chars=47, **v):
        if Page.made is None: Page.made = self.typeset(chars)
        self.ink, self.boxes, self.gold, self.tall = Page.made; super().__init__(*box, **(dict(x=self.WIDE / 2, y=3.4, zoom=1., read=0., spot=1., lamp=0., lx=5.2, ly=1., lit=1., level=1., ox=0., dark=.50) | v)); self.set_z_index(-3); self.fresh()

    def typeset(self, chars):
        text = "".join(TOK); ws = text.split(" "); lines, cur = [], []
        for w in ws:
            if cur and len(" ".join([*cur, w])) > chars: lines.append(cur); cur = []
            cur.append(w)
        lines.append(cur); tall = self.TOP_ * 2 + self.GAP * (len(lines) - .4); g, boxes = VGroup(), []
        for k, l in enumerate(lines):
            q = Words(" ".join(l), self.LEFT_, -self.TOP_ - .22 - self.GAP * k, self.SIZE); g.add(q); boxes += [(m.get_left()[0], m.get_right()[0], self.TOP_ + .22 + self.GAP * k) for m in q.w]
        ends = np.cumsum([len(w) + 1 for w in ws]); at = np.cumsum([0] + [len(t) for t in TOK[:-1]]) + [1 if t.startswith(" ") else 0 for t in TOK]; own = np.searchsorted(ends, at, side="right"); gold = np.zeros(len(ws)); np.maximum.at(gold, own, FIRES); Page.of = own
        from manim import Camera
        s = 150; cam = Camera(pixel_width=int(self.WIDE * s), pixel_height=int(tall * s), frame_width=self.WIDE, frame_height=tall, background_color="#000000"); g.shift([-self.WIDE / 2, tall / 2, 0]); cam.capture_mobjects([g]); a = cam.pixel_array[..., 0].copy(); return a, np.array(boxes), gold, tall

    def spot_at(self, t):
        """Where the reading light is after t words."""
        i = int(np.clip(t, 0, len(self.boxes) - 1)); f = t - i; x0, x1, y = self.boxes[i]; return x0 + (x1 - x0) * np.clip(f, 0, 1), y
    def on_screen(self, k):
        """The middle of word k in the frame."""
        x0, x1, y = self.boxes[k]; z = self["zoom"]; return self.get_center() + A(((x0 + x1) / 2 - self["x"]) * z + self["ox"], -(y - .10 - self["y"]) * z)

    def pic(self):
        W, H, z = self.W, self.H, self["zoom"] * self.px; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); c.translate(W / 2 + self["ox"] * self.px, H / 2); c.scale(z, z); c.translate(-self["x"], -self["y"])
        c.rectangle(.10, .12, self.WIDE, self.tall); c.set_source_rgba(0, 0, 0, .5); c.fill(); c.rectangle(0, 0, self.WIDE, self.tall); c.set_source_rgb(*rgb(PAPER)); c.fill()
        n = self["read"]; glow = []
        for k in np.flatnonzero(self.gold > 1.):                                # the marker behind the words that lit the lamp
            a = float(np.clip((n - k) * 1.6, 0, 1)) * self["lit"] * float(np.clip(self.gold[k] / 5, 0, 1)) ** 1.4
            if a > .01: x0, x1, y = self.boxes[k]; c.rectangle(x0 - .09, y - .36, x1 - x0 + .18, .52); c.set_source_rgba(1., .80, .22, a); c.fill(); glow.append((k, a))
        ih, iw = self.ink.shape; st = cairo.ImageSurface.format_stride_for_width(cairo.FORMAT_A8, iw)
        if not hasattr(Page, "mask"): b = np.zeros((ih, st), np.uint8); b[:, :iw] = self.ink; Page.keep = bytearray(b.tobytes()); Page.mask = cairo.ImageSurface.create_for_data(Page.keep, cairo.FORMAT_A8, iw, ih, st)
        c.save(); c.scale(self.WIDE / iw, self.tall / ih); p = cairo.SurfacePattern(self.mask); p.set_filter(cairo.FILTER_GOOD); c.set_source_rgb(.10, .105, .14); c.mask(p); c.restore(); s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32) / 255
        q = 4; Y, X = np.ogrid[:H:q, :W:q]; at = lambda x, y: (W / 2 + (x - self["x"]) * z + self["ox"] * self.px, H / 2 + (y - self["y"]) * z); light = np.full((len(Y), X.shape[1]), self["dark"], np.float32); L = np.zeros_like(light)
        if self["spot"] > .01: sx, sy = at(*self.spot_at(n)); sy -= .12 * z; light = light + self["spot"] * (.40 * np.exp(-((X - sx) / (1.5 * z)) ** 2 - ((Y - sy) / (.5 * z)) ** 2) + .16 * np.exp(-((X - sx) / (4.2 * z)) ** 2 - ((Y - sy) / (2.2 * z)) ** 2))
        lx, ly = W / 2 + self["lx"] * self.px, H / 2 - self["ly"] * self.px; b = min(self["lamp"] / 6.5, 1.3); L = b * .62 * np.exp(-np.hypot(X - lx, Y - ly) / (4.6 * self.px))
        for k, o in glow: x0, x1, y = self.boxes[k]; gx, gy = at((x0 + x1) / 2, y - .1); L = L + o * .20 * np.exp(-((X - gx) / (.9 * z)) ** 2 - ((Y - gy) / (.5 * z)) ** 2)
        from PIL import Image
        big = lambda m: np.asarray(Image.fromarray(m.astype(np.float32)).resize((W, H), Image.BILINEAR)); light, L = big(light), big(L); al = a[..., 3]; col = a[..., 2::-1]; out = np.empty((H, W, 4), np.float32); out[..., :3] = np.where(al[..., None] > .02, col / np.maximum(al, .02)[..., None], 0) * (light[..., None] + L[..., None] * np.array([1.05, .86, .42], np.float32)); out[..., 3] = al * self["level"]; return out


# ---- one river on its own, painted like the ones in machine.py
class River(ImageMobject):
    """Water between y0 and y1. level, bright, top, foot and wide can be animated: r.to("top", 3). turn=True lets it run from left to right instead, then x is its height."""
    def __init__(self, x, y0=-4.4, y1=4.4, w=.52, gold=False, seed=6, start=0., level=1., bright=0., top=None, foot=None, pad=.5, wmax=None, turn=False):
        self.box, self.seed, self.gold, self.now, self.turn = (x, y0, y1), seed, gold, start, turn; self.v = {k: ValueTracker(float(a)) for k, a in dict(level=level, bright=bright, top=y1 if top is None else top, foot=y0 if foot is None else foot, wide=w, pulse=0., pulsey=y0).items()}; self.px = config.pixel_height / 8; self.W, self.H = int(((wmax or w) + 2 * pad) * self.px), int((y1 - y0) * self.px)
        super().__init__(np.zeros((self.W, self.H, 4) if turn else (self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); a, b = y1 - y0, self.W / self.px; self.stretch_to_fit_height(b if turn else a).stretch_to_fit_width(a if turn else b).move_to([(y0 + y1) / 2, x, 0] if turn else [x, (y0 + y1) / 2, 0]); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def to(self, k, x): return self.v[k].animate.set_value(x)
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; self.fresh(); return self
    def fresh(self, dt=0.):
        self.now += dt; _, y0, y1 = self.box; lv, up, top, foot, wide, pu, py = (self.v[k].get_value() for k in ("level", "bright", "top", "foot", "wide", "pulse", "pulsey")); half = max(wide, .01) / 2; d = (np.arange(self.W) + .5 - self.W / 2) / self.px; y = y1 - (np.arange(self.H) + .5) / self.px; u = np.clip(d / half, -1, 1); z = max(wide, .1) / .26; up = (up + pu * 1.6 * np.exp(-((y - py) / .8) ** 2))[:, None]
        fy = (y[:, None] / z - self.now * .62) * 92 + 131 * self.seed; i0 = np.floor(fy).astype(int); fr = (fy - i0).astype(np.float32); cx = ((u + 1) * 26 + self.seed * 7); c0 = np.floor(cx).astype(int); cf = cx - c0; T = machine.TEX; row = lambda i: T[i % 1024, c0[None] % 64] * (1 - cf) + T[i % 1024, (c0[None] + 1) % 64] * cf; tex = row(i0) * (1 - fr) + row(i0 + 1) * fr
        tone = np.clip(tex * (.42 + .58 * (1 - np.abs(u) ** 2.6))[None] * (1.1 + .28 * up) + .1 * up, 0, 1.25)[..., None]; D, Wt, F = machine.DEEP, machine.WATER, machine.FOAM; col = np.clip(D * .9 + (Wt * 1.08 - D * .9) * np.clip(tone * 1.55, 0, 1) + (F - Wt) * np.clip(tone - .6, 0, 1) * (1.5 + .1 * up[..., None]), 0, 1)
        core = np.clip((half - np.abs(d)) * self.px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(np.abs(d) - half, 0) / .085) * .26 * (1 + 1.3 * np.clip(up, 0, 1.5)); ends = (np.clip((y - foot) / .3, 0, 1) * np.clip((top - y) / .3, 0, 1))[:, None]; a = (core[None] + (1 - core)[None] * halo) * ends * lv
        out = np.zeros((self.H, self.W, 4)); out[..., :3] = col * core[None, :, None] + Wt * (1 - core)[None, :, None]; out[..., 3] = a
        if self.gold: g = np.exp(-((d - half - .035) / .015) ** 2 / 2)[None] * ends * lv * .95; out[..., :3] = out[..., :3] * (1 - g[..., None]) + machine.SUN * g[..., None]; out[..., 3] = np.maximum(out[..., 3], g)
        if self.turn: out = out[::-1].transpose(1, 0, 2)
        self.pixel_array = (np.clip(out, 0, 1) * 255 + .5).astype(np.uint8); return self


class Cells(Painted):
    """A list of numbers as one bar of thin cells, lying (default) or standing. vals from -1 to 1: light for large, dark for small. part: how much of it is shown."""
    def __init__(self, vals, x, y, w, h, color=INK, dark="#1A1E2A", **v): self.vals, self.col, self.dk = np.asarray(vals, float), rgb(color), rgb(dark); super().__init__(x, y, w, h, **(dict(part=1., level=1., gain=1.) | v)); self.fresh()
    def pic(self):
        stand = self.H > self.W; n = self.H if stand else self.W; k = (np.arange(n) + .5) / n; i = np.minimum((k * len(self.vals)).astype(int), len(self.vals) - 1); q = np.clip(.5 + .5 * self.vals[i], .04, 1)[:, None] * self["gain"]; c = self.dk + (self.col - self.dk) * np.clip(q, 0, 1); al = (k <= self["part"]) * self["level"]; out = np.ones((self.H, self.W, 4), np.float32); line = np.column_stack([c, al]); out[:] = line[:, None] if stand else line[None]; return out
