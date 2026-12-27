"""Pieces shared by the scenes of 2.11, on top of tools/style.py and 2.1's machine.

    Fuse    a word in tiles that melt together or crack apart: w = Fuse("strawberry", ["straw", "berry"], x, y, size); scene.play(*w.to(["strawberry"])); w.settle()
    Queue   GPT-2's 50,000 fusions as a wall of small lit cells, in order, lit up to "head"; zoom with pitch, cx, cy
    Table   rows of the word table, from noise to something learned
    flip    turns a tile over
"""
import json, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]; sys.path.append(str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes"))
from style import *
from scipy.ndimage import gaussian_filter
import machine
from machine import Machine, XS, PITCH, G0, ROOF
floor = machine.floor

HEARD = json.loads((DATA / "word_times.json").read_text()); TOK = json.loads((DATA / "tokens.json").read_text())
SOFT, NODE, BLUE, EDGE, SLATE, COLD = "#A7AEBD", "#1B1F2B", "#3B82F6", "#59617A", "#5A6273", "#CFE3FF"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb(), np.float32); mixc = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
clean = lambda w: re.sub(r"[^a-z0-9%]", "", w.lower())
ASK, NUMS = ["How", "many", "r", "'s", "are", "in", "strawberry", "?"], [2437, 867, 374, 338, 389, 287, 41236, 30]


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[clean(w) for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.12): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *ms, t=.35): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t)
    def clear_but(self, *keep, t=.4):
        ms = [m for m in self.mobjects if m not in keep and not isinstance(m, ValueTracker)]
        if ms: self.out(*ms, t=t)


# ---- small things
def small(s, x, y, color=SOFT):
    t = words(s, 18, color).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.85).move_to(t), t).set_z_index(19)
def tag(s="illustration"): return small(s, -6.75, -3.74)
def source(s): return small(s, 6.75, -3.74)
def says(s, x, y, size=28, color=INK, weight="SEMIBOLD", **k):
    t = label(s, 0, y, size, color, weight); return t.shift(RIGHT * (x - t.get_left()[0]))
def tile(s, x=0., y=0., color=INK, size=30, h=None, w=None, fill=NODE, text=None):
    h = h or size * .0265; t = label(s, x, y - .0034 * size, size, text or color) if s else VGroup(); w = w or (t.width + .44 * size / 30 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=min(.18 * h, .16), stroke_color=color, stroke_width=2.6, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)
def redraw(make, z=12):
    """Text built anew for every frame, in one colour. It stays one and the same shape, without parts: Manim lists the parts of a picture once per animation, so parts that are swapped leave ghosts behind."""
    g = VMobject(stroke_width=0)
    def f(m): new = [q for q in make().get_family() if len(q.points)]; m.points = np.concatenate([q.points for q in new]); return new[0]
    g.set_fill(f(g).get_fill_color(), 1); g.add_updater(f); return g.set_z_index(z)
def counter(value, x, y, size=60, color=INK, form="{:,.0f}"): return redraw(lambda: label(form.format(np.floor(value() + 1e-6)), x, y, size, color).set_z_index(12))
def endcard(scene, title, end, size=54):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, size, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
def dim(opacity=.8, z=10): return Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=opacity).set_z_index(z)
def spark(m, color=GOLD, w=6, t=.5):
    """A flash of light that runs round the edge of a new tile."""
    return ShowPassingFlash(m.copy().set_fill(opacity=0).set_stroke(color, w, 1).set_z_index(9), time_width=.6, run_time=t)


def flip(old, new, **k):
    """Turn a tile over: old goes edge-on, new comes round. Add neither yourself: `new` is left on screen."""
    a, b = old.copy(), new.copy(); g = old
    def f(m, u):
        s = abs(np.cos(np.pi * u)); src = a if u < .5 else b; q = src.copy(); c = q[0].get_center(); q.stretch(max(s, .02), 0, about_point=c); m.become(q)
    return UpdateFromAlphaFunc(g, f, **k)


def eight(face="numbers", y=0., h=1.75, gold=()):
    """The question of the opening, as numbers or as words, across the whole frame."""
    w = [1.5, 1.5, 1.3, 1.3, 1.3, 1.3, 3.1, .95]; gap = .12; x = -(sum(w) + gap * 7) / 2; g = VGroup()
    for k in range(8):
        s = str(NUMS[k]) if face == "numbers" else ASK[k]; size = (62 if k == 6 else 40) if face == "numbers" else (39 if k == 6 else 34); t = tile(s, x + w[k] / 2, y, GOLD if k in gold else INK, size, h, w[k], fill="#1F2433" if face == "numbers" else NODE); g.add(t); x += w[k] + gap
        if face == "words" and k == 6: [t[1][i].set_color(GOLD) for i in (2, 7, 8)]
    return g


def hindi(s, x, y, size=60, color=INK):
    """Devanagari, which our own font lacks."""
    return Text(s, font="Kohinoor Devanagari", font_size=size * 2, color=color).scale(.5).move_to([x, y, 0])


# ---- tiles that fuse
def warmth(n): return mixc(NODE, "#5E5226", min(1, (n - 1) / 8) ** .7 if n > 1 else 0)          # the more letters in a tile, the warmer it glows


class Fuse(VGroup):
    """Letters in tiles. `parts` says where the walls are. The letters stay the same objects throughout, so they can be coloured: w.ink[3]."""
    def __init__(self, text, parts=None, x=0., y=0., size=60, gap=.12, gold=(), color=INK, tall=1.55):
        super().__init__(); self.tall = tall; self.text, self.x, self.y, self.size, self.gap, self.edge = text, x, y, size, gap, color; self.k = size / 60
        full = label(text.replace(" ", "x"), 0, 0, size, color, "SEMIBOLD", ); self.ink = VGroup(*full); self.w = [g.width for g in full]; self.off = [g.get_center()[1] for g in full]
        for i in gold: self.ink[i].set_color(GOLD)
        for i, c in enumerate(text):
            if c == " ": self.ink[i].set_opacity(0); self.w[i] = .22 * self.k
        self.ink.set_z_index(6); self.parts = parts or list(text); self.box = VGroup(*self.boxes(self.parts)); self.place(self.parts); self.add(self.box, self.ink); self.next = None

    def layout(self, parts):
        pad, sp, u, k, at, spans = .20 * self.k, .055 * self.k, 0., 0, [], []
        for p in parts:
            a = u; u += pad
            for _ in p: at.append(u + self.w[k] / 2); u += self.w[k] + sp; k += 1
            u += pad - sp; spans.append((a, u)); u += self.gap * self.k
        half = (u - self.gap * self.k) / 2; return [z - half + self.x for z in at], [(a - half + self.x, b - half + self.x) for a, b in spans]

    def boxes(self, parts):
        h = self.tall * self.k; return [RoundedRectangle(width=b - a, height=h, corner_radius=.17 * h, stroke_color=self.edge, stroke_width=2.6, fill_color=warmth(len(p.strip())), fill_opacity=1).move_to([(a + b) / 2, self.y + .24 * self.k, 0]).set_z_index(5) for p, (a, b) in zip(parts, self.layout(parts)[1])]

    def place(self, parts):
        for g, x, o in zip(self.ink, self.layout(parts)[0], self.off): g.move_to([x, self.y + o, 0])

    def spans(self): e = np.r_[0, np.cumsum([len(p) for p in self.parts])]; return list(zip(e, e[1:]))

    def to(self, parts, **k):
        """Animations that melt or crack the tiles into `parts`. Call settle() after playing them."""
        assert "".join(parts) == self.text; ends = lambda q: np.r_[0, np.cumsum([len(p) for p in q])]; old, new = ends(self.parts), ends(parts); nb = self.boxes(parts); an = []; extra = []
        for i, b in enumerate(self.box):
            hit = [j for j in range(len(parts)) if new[j] < old[i + 1] and new[j + 1] > old[i]]; an.append(b.animate(**k).become(nb[hit[0]]))
            for j in hit[1:]: c = b.copy(); extra.append(c); an.append(c.animate(**k).become(nb[j]))
        self.box.add(*extra); self.next = parts, nb; return an + [g.animate(**k).move_to([x, self.y + o, 0]) for g, x, o in zip(self.ink, self.layout(parts)[0], self.off)]

    def settle(self):
        parts, nb = self.next; fresh = [i for i, p in enumerate(parts) if p not in self.parts]; self.parts = parts; self.box.submobjects = list(nb); return [nb[i] for i in fresh]


def melt(scene, moves, t=.35, flash=GOLD, tail=.35):
    """Fuse several words at once: moves = [(word, parts), ...]"""
    scene.play(*[a for w, p in moves for a in w.to(p)], run_time=t); hot = [b for w, _ in moves for b in w.settle()]
    if flash and hot: scene.play(*[spark(b, flash, t=tail) for b in hot], run_time=tail)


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


class Queue(Painted):
    """All 50,000 fusions in order, 300 to a row. head: how many exist; pitch: size of a cell; cx, cy: the cell in the middle of the frame; one: the cell `star` in gold."""
    COLS, ROWS = 300, 167
    def __init__(self, star=40980, total=50000, **v):
        self.star, self.total = star, total; r = np.random.default_rng(11); self.tone = np.append(.16 + .62 * r.beta(1.2, 2.6, total) , 0).astype(np.float32); self.phase = r.uniform(0, 7, total + 1).astype(np.float32); self.key = None
        super().__init__(0, 0, 14.24, 8, **(dict(head=50000., pitch=.0475, cx=149.5, cy=83., level=1., one=0., wave=0.) | v)); self.set_z_index(-4); self.fresh()
    def where(self, k): return A((k % self.COLS - self["cx"]) * self["pitch"], -(k // self.COLS - self["cy"]) * self["pitch"])
    def pic(self):
        p = self["pitch"] * self.px; key = (self["cx"], self["cy"], p)
        if key != self.key:
            self.key = key; u = (np.arange(self.W) + .5 - self.W / 2) / p + key[0]; w = (np.arange(self.H) + .5 - self.H / 2) / p + key[1]; i, j = np.rint(u).astype(int), np.rint(w).astype(int); ok = ((i >= 0) & (i < self.COLS))[None] & ((j >= 0) & (j < self.ROWS))[:, None]
            k = j[:, None] * self.COLS + i[None]; self.k = np.where(ok & (k < self.total) & (k >= 0), k, self.total); soft = 1.1 / p; m = np.maximum(np.abs(u - i)[None], np.abs(w - j)[:, None]); self.face = np.clip((.40 - m) / soft + .5, 0, 1).astype(np.float32)
        n = np.arange(self.total + 1); h = self["head"]; on = np.clip(h - n, 0, 1); fresh = np.exp(-np.clip(h - n, 0, None) / max(60, .012 * h)) * on * (h < self.total - .5); tw = 1 + .22 * np.sin(self.now * 1.7 + self.phase); b = (self.tone * tw * on).astype(np.float32); f = fresh.astype(np.float32)
        if self["one"] > 0: b = b * (1 - .45 * self["one"]); f[self.star] = max(f[self.star], self["one"])
        b, f = b[self.k] * self.face, f[self.k] * self.face; out = np.empty((self.H, self.W, 4), np.float32); base = rgb(BG) + .02 * self.face[..., None]; col = base + b[..., None] * rgb("#C6CEDF"); g = rgb(GOLD); col = col * (1 - f[..., None]) + g * f[..., None]
        if f.max() > .02: q = 4; H, W = self.H // q * q, self.W // q * q; s = gaussian_filter(f[:H, :W].reshape(H // q, q, W // q, q).mean((1, 3)), 5 * self.px / 135); col[:H, :W] += (np.repeat(np.repeat(s, q, 0), q, 1) * .55)[..., None] * g
        out[..., :3] = col; out[..., 3] = self["level"]; return out


class Table(Painted):
    """Rows of the word table seen flat. know: noise (0) to learned patterns (1); hot: light on row `star`; dead: the row that never learns; beat: how fast rows flicker while they learn;
    lamp: a line of light that sweeps down (0 to 1), turning rows with an r gold behind it, as listed in `has`."""
    def __init__(self, x=0., y=0., w=14.24, h=8., rows=24, cols=64, star=12, dead=None, has=None, seed=3, **v):
        r = np.random.default_rng(seed); self.rows, self.cols, self.star, self.dead = rows, cols, star, dead; self.noise = r.uniform(.05, .5, (rows, cols)).astype(np.float32); base = r.beta(.32, .75, (max(4, rows // 4), cols)); pick = r.integers(0, len(base), rows)
        self.learned = np.clip(.72 * base[pick] + .28 * r.beta(.4, .8, (rows, cols)), 0, 1).astype(np.float32); self.has = np.array(has if has is not None else r.random(rows) < .33); self.r = r; self.phase = r.uniform(0, 1, rows)
        super().__init__(x, y, w, h, **(dict(know=1., hot=0., level=1., beat=0., lamp=-1., gold=1., dimmed=0.) | v)); px, py = self.W / cols, self.H / rows; X, Y = np.arange(self.W) + .5, np.arange(self.H) + .5; self.i, self.j = np.minimum((Y / py).astype(int), rows - 1), np.minimum((X / px).astype(int), cols - 1)
        gx, gy = max(1., .07 * px), max(1., .13 * py); self.face = (np.clip(np.minimum(X % px, px - X % px) - gx / 2 + .5, 0, 1)[None] * np.clip(np.minimum(Y % py, py - Y % py) - gy / 2 + .5, 0, 1)[:, None]).astype(np.float32); self.set_z_index(-3); self.fresh()
    def rowy(self, k): return self.get_top()[1] - (k + .5) * self.height / self.rows
    def pic(self):
        know = np.full((self.rows, 1), self["know"], np.float32)
        if self.dead is not None: know[self.dead] = min(self["know"], .0)
        v = self.noise * (1 - know) + self.learned * know; beat = self["beat"]
        if beat > 0: hit = np.clip(1 - ((self.now * 1.9 + self.phase * 9) % 1.6) / .5, 0, 1)[:, None] * beat; hit = hit * (np.arange(self.rows) != (self.dead if self.dead is not None else -1))[:, None]; v = v * (1 - .5 * hit) + .9 * hit * v ** .4
        n = rgb(BG) * 1.1; col = n + v[..., None] * (rgb("#D9DFEC") * .82 - n) + .025; lamp = self["lamp"]
        if lamp > -.5:
            y = np.arange(self.rows) / self.rows; passed = np.clip((lamp - y) * 30, 0, 1) * self["gold"]; near = np.exp(-((lamp - y) * 26) ** 2); g = (passed * self.has)[:, None, None]; col = col * (1 - .62 * passed[:, None, None]) ; col = col * (1 - g) + g * (.22 + .95 * v[..., None]) * rgb(GOLD); col = col + near[:, None, None] * .5
        col *= 1 - self["dimmed"]
        if self["hot"] > 0: h = self["hot"]; s = v[self.star][:, None]; col[self.star] = col[self.star] * (1 - h) + h * (.22 + 1.0 * s) * rgb(GOLD)
        img = col[self.i][:, self.j]; out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = rgb(BG) + (img - rgb(BG)) * self.face[..., None]; out[..., 3] = self["level"]; return out


class Streams(Painted):
    """Thin blue rivers over given places. level of each: self.on (array), animated by `dry` from on to off for those in `gone`."""
    def __init__(self, xs, y0, y1, half=.09, gone=(), wides=None, **v):
        self.xs, self.gone, self.half = np.array(xs), np.array([k in set(gone) for k in range(len(xs))]), half; self.y0 = y0; super().__init__(0, (y0 + y1) / 2, 14.24, y1 - y0, **(dict(dry=0., level=1., rise=1.) | v)); self.set_z_index(-2); self.fresh()
    def pic(self):
        X = (np.arange(self.W) + .5 - self.W / 2) / self.px; Y = (self.H - np.arange(self.H) - .5) / self.px; k = np.abs(X[:, None] - self.xs[None]).argmin(1); d = np.abs(X - self.xs[k]); lv = np.where(self.gone[k], 1 - .93 * self["dry"], 1.); core = np.clip((self.half - d) * self.px / 1.3 + .5, 0, 1); halo = np.exp(-np.maximum(d - self.half, 0) / .07) * .30
        top = self["rise"] * self.H / self.px; end = np.clip((top - Y) / .5, 0, 1) * np.clip(Y / .3, 0, 1); T = machine.TEX; f = ((Y[:, None] - self.now * 1.1) * 92 + machine.SHIFT[k][None]).astype(int) % 1024; q = np.clip((X - self.xs[k] + self.half) / (2 * self.half) * 50, 0, 50).astype(int); tex = T[f, (q + k * 7) % 64]
        tone = np.clip(tex * 1.35, 0, 1)[..., None]; deep, wat, foam = rgb("#173A86"), rgb(BLUE), rgb("#B9D7FF"); col = deep + (wat * 1.08 - deep) * np.clip(tone * 1.4, 0, 1) + (foam - wat) * np.clip(tone - .62, 0, 1) * 1.6; a = (np.maximum(core, halo) * lv)[None] * end[:, None] * self["level"]
        out = np.empty((self.H, self.W, 4), np.float32); out[..., :3] = np.where((core > .5)[None, :, None], col, wat); out[..., 3] = a; return out


def strawberry(x, y, s=1.):
    """The fruit itself: red is fine here, it isn't an error."""
    b = VMobject(stroke_width=0, fill_color="#E2455A", fill_opacity=1).set_points_smoothly([A(*p) for p in [(0, .72), (.55, .82), (.98, .45), (.82, -.25), (.32, -.95), (0, -1.12), (-.32, -.95), (-.82, -.25), (-.98, .45), (-.55, .82), (0, .72)]])
    seeds = VGroup(*[Ellipse(.07, .13, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([a, c, 0]) for a, c in [(-.55, .35), (0, .42), (.55, .35), (-.3, 0), (.3, 0), (-.55, -.12), (.55, -.12), (0, -.35), (-.25, -.62), (.25, -.62)]])
    leaf = VGroup(*[Polygon(A(0, 0), A(.16, .34), A(0, .74), A(-.16, .34), stroke_width=0, fill_color="#4E9A6B", fill_opacity=1).rotate(a, about_point=ORIGIN).shift([0, .70, 0]) for a in (-1.75, -.95, 0, .95, 1.75)]); return VGroup(b, seeds, leaf).scale(s).move_to([x, y, 0])
