"""Pieces shared by the scenes of 3.3: the small table, the plane on which a circle of signals goes through it, the row of 768 strengths, and a field of weights.
Each picture that moves is one painted image."""
import json, pathlib, sys
import numpy as np, cairo
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

SOFT, PANEL, WARM, EDGE = "#B9C0D0", "#1B1F2B", "#FFF6DA", "#4A5268"
D = json.loads((DATA / "needle.json").read_text()); LQ = D["rounds_loud_quiet"]; ROW = np.array(D["illustration_768"]["start"]); ROW = ROW / ROW.max()
G = np.array(D["G"]); ONES = np.ones((2, 2)); ID = np.eye(2)
A = lambda x, y: np.array([x, y, 0.]); ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1))
rgb = lambda c: np.array(ManimColor(c).to_rgb()); mixc = lambda a, b, t: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(t, 0, 1)))
curve = lambda x: 3.4445 * x - 4.7750 * x ** 3 + 2.0315 * x ** 5
def tag(s="illustration"): return words(s, 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(9)


def everything_out(scene, *keep, t=.4):
    k = set(VGroup(*[m for m in keep if isinstance(m, VMobject)]).get_family()) | set(keep); out = [o for o in scene.mobjects if o not in k]
    if out: scene.play(*[FadeOut(o) for o in out], run_time=t)


def redraw(make):
    """always_redraw for a group whose number of parts changes."""
    g = VGroup(); g.again = lambda q: q.become(make()); g.add_updater(g.again); return g.update()


def cues(scene, T):
    """w("c3", "bottom") is the moment that word is heard on the scene's clock; w("c3", "the", 2) its second hearing. Without a word: the start of the line."""
    HEARD = json.loads((DATA / "word_times.json").read_text())[scene]; norm = lambda s: "".join(c for c in s.lower() if c.isalnum())
    def w(k, word=None, nth=1, d=0.):
        if word is None: return T[k] + d
        hits = [t for s, t in HEARD[k] if norm(s) == norm(word)]
        if len(hits) < nth: raise SystemExit(f"{scene} {k}: '{word}' not among {[s for s, _ in HEARD[k]]}")
        return T[k] + hits[nth - 1] + d
    return w


class S(TimedScene):
    """self.on("c1", "minus") waits for a word; self.left(...) is the time until a word; self.out(...) fades things."""
    T, sid = {}, ""
    def setup(self): super().setup(); self.w = cues(self.sid, self.T)
    def play(self, *an, **k):
        """What repaints itself would paint over its own fade, so it holds still while it fades."""
        fades = [a.mobject for a in an if isinstance(a, (FadeIn, FadeOut)) and (hasattr(a.mobject, 'again') or isinstance(a.mobject, Painted))]; [m.clear_updaters() for m in fades]; super().play(*an, **k); [a.mobject.add_updater(a.mobject.again) for a in an if isinstance(a, FadeIn) and hasattr(a.mobject, 'again')]
    def on(self, k, word=None, nth=1, d=-.15): self.until(self.w(k, word, nth, d))
    def left(self, k, word=None, nth=1, d=-.15, least=.4): return max(least, self.w(k, word, nth, d) - self.renderer.time)
    def out(self, *ms, t=.35): self.play(*[FadeOut(m) for m in ms], run_time=t)
    def close(self, end, t=.35): self.until(end - t - .05); everything_out(self, t=t); print("animations:", self.renderer.num_plays)


# ---------------------------------------------------------------- the small table
def cell(s, x, y, c=1.1, v=None, gold=False, color=None):
    """One cell: the brighter, the larger its number."""
    v = v if v is not None else .1 if s == "?" else abs(float(s.replace("−", "-"))); z = 30 * c * (.72 if len(s) > 3 else 1); t = label(s, x, y - .0036 * z, z, color or (GOLD if gold else INK if v > .02 else DIM))
    return VGroup(Square(c * .94, stroke_color=GOLD if gold else SOFT if v > .02 else EDGE, stroke_width=4 if gold else 2.4, fill_color=mixc("#141722", "#7A8298", min(v, 1.2) * .62), fill_opacity=1).move_to([x, y, 0]), t)


def table(vals, x, y, c=1.1, gold=(), color=None):
    """Four cells: top left, top right, bottom left, bottom right."""
    return VGroup(*[cell(s, x + (k % 2 - .5) * c, y + (.5 - k // 2) * c, c, gold=k in gold, color=color) for k, s in enumerate(vals)])


G4, A4, M4 = ("1", "0.9", "0.9", "1"), ("1", "1", "1", "1"), ("1", "0", "0", "1")


def pair(a, b, x, y, c=.8, color=INK): return VGroup(cell(a, x, y + c / 2, c, color=color), cell(b, x, y - c / 2, c, color=color))


# ---------------------------------------------------------------- pictures painted afresh for every frame
class Painted(ImageMobject):
    """A full-frame picture whose numbers are ValueTrackers: m["cam"], m.to(cam=3). It is only repainted when a number changed, or always if live."""
    live = False
    def __init__(self, **v):
        self.v = {k: ValueTracker(float(x)) for k, x in v.items()}; self.W, self.H = config.pixel_width, config.pixel_height; self.px = self.H / 8; self.time, self.last = 0., None
        super().__init__(np.zeros((self.H, self.W, 4), np.uint8), scale_to_resolution=config.pixel_height); self.height = 8; self.set_z_index(-5); self.fresh(); self.add_updater(lambda m, dt: m.fresh(dt))
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, **k): return AnimationGroup(*[self.v[a].animate.set_value(b) for a, b in k.items()])
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def fresh(self, dt=0.):
        self.time += dt; now = tuple(t.get_value() for t in self.v.values())
        if now == self.last and not self.live: return self
        self.last = now; a = np.clip(self.draw(), 0, 1); self.pixel_array = (a * 255 + .5).astype(np.uint8); return self
    def surface(self):
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, self.W, self.H); c = cairo.Context(s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.translate(self.W / 2, self.H / 2); c.scale(self.px, -self.px); return s, c
    def pixels(self, s):
        """Straight (not premultiplied) colour and opacity."""
        s.flush(); a = np.ndarray((self.H, self.W, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32) / 255; o = np.zeros_like(a); al = a[..., 3:]; o[..., :3] = a[..., 2::-1] / np.maximum(al, 1e-6); o[..., 3:] = al; return o


N = 480; ANG = np.arange(N) * 2 * np.pi / N; IN = np.stack([np.cos(ANG), np.sin(ANG)])


class Plane(Painted):
    """A flat sheet of signals. Every point of a circle goes through the table (a b; c d) and is drawn where it lands. White points went in along the loud direction, gold ones along the quiet one.
    x, y, s: place of the centre and size of one unit    on: the circle    body: light inside it    loud, quiet: the two axes    ring, r: the limit and its radius    red: warn beyond the ring
    p, q: the two marked points (1, 0) and (0, 1), with their arrows    old: the circle that went in    grid    run: a brighter spot that runs round and round    span: half width of the sheet"""
    live = True
    def __init__(self, V=None, span=None, **v):
        self.V = np.array(V if V is not None else [[1, 1], [1, -1]], float).T; self.V = self.V / np.linalg.norm(self.V, axis=0); self.span = span
        super().__init__(**(dict(a=1., b=0., c=0., d=1., x=1.9, y=0., s=1.9, on=1., body=.10, loud=0., quiet=0., ring=0., r=1., red=0., p=0., q=0., old=0., grid=1., run=1.) | v))
    def table(self, M, **k): M = np.array(M, float); return self.to(a=M[0, 0], b=M[0, 1], c=M[1, 0], d=M[1, 1], **k)
    def put(self, M, **k): M = np.array(M, float); return self.set(a=M[0, 0], b=M[0, 1], c=M[1, 0], d=M[1, 1], **k)
    def M(self): return np.array([[self["a"], self["b"]], [self["c"], self["d"]]])
    def at(self, u, v): return A(self["x"] + self["s"] * u, self["y"] + self["s"] * v)
    def land(self, u, v): return self.at(*(self.M() @ np.array([u, v], float)))
    def draw(self):
        s, c = self.surface(); g = {k: t.get_value() for k, t in self.v.items()}; x, y, z, M = g["x"], g["y"], g["s"], self.M()
        def line(p, q, w, col, a): c.set_source_rgba(*rgb(col), a); c.set_line_width(w); c.move_to(*p); c.line_to(*q); c.stroke()
        def glow(p, q, w, col, a): [line(p, q, w * k, col, a * o) for k, o in ((4.2, .10), (2.3, .20), (1, 1.))]
        if self.span: c.rectangle(x - self.span, y - self.span, 2 * self.span, 2 * self.span); c.clip()
        if g["grid"] > .01:
            st = z / 2
            for k in range(-40, 41):
                for p, q, o in (((x + k * st, -4.1), (x + k * st, 4.1), k), ((-7.2, y + k * st), (7.2, y + k * st), k)):
                    if p[0] == -7.2 and o == 0: p = (max(-7.2, x - max(3.7, 1.12 * z)), p[1])          # the axis stays out of the text at the left
                    if abs(p[0]) < 7.2 or p[0] == -7.2: line(p, q, .022 if o == 0 else .010, "#59617A" if o == 0 else "#2C3243", g["grid"] * (1. if o == 0 else .85 if o % 2 == 0 else .5))
        E = (M @ IN) * z + np.array([[x], [y]]); u = np.abs(self.V[:, 1] @ IN) ** 2.2; cols = rgb(INK) + (rgb(GOLD) * np.array([1, .97, .72]) - rgb(INK)) * u[:, None]
        if g["ring"] > .01:
            R = g["r"] * z; c.set_dash([.16, .13], -self.time * .10); c.set_source_rgba(*rgb(INK), .9 * g["ring"]); c.set_line_width(.045); c.arc(x, y, R, 0, 2 * np.pi); c.stroke(); c.set_dash([])
            c.set_source_rgba(*rgb(INK), .035 * g["ring"]); c.arc(x, y, R, 0, 7); c.fill()
        if g["old"] > .01: c.set_source_rgba(*rgb(SOFT), .55 * g["old"]); c.set_line_width(.022); c.arc(x, y, z, 0, 7); c.stroke()
        if g["on"] > .01:
            c.move_to(*E[:, 0]); [c.line_to(*E[:, k]) for k in range(1, N)]; c.close_path(); c.set_source_rgba(*rgb(WARM), g["body"] * g["on"]); c.fill()
            far = np.hypot(*(E - np.array([[x], [y]]))) > g["r"] * z * 1.015; warn = rgb(WRONG); ph = (self.time * .22) % 1 * N; near = np.minimum((np.arange(N) - ph) % N, (ph - np.arange(N)) % N); hot = np.exp(-(near / 13.) ** 2) * g["run"]
            for w, o in ((.20, .05), (.12, .10), (.055, .95)):
                c.set_line_width(w)
                for k in range(N):
                    q = (k + 1) % N; col = cols[k] + (warn - cols[k]) * g["red"] * far[k]; c.set_source_rgba(*col, min(1, o * (.78 + .22 * hot[k] + (.8 * hot[k] if w > .1 else 0))) * g["on"]); c.move_to(*E[:, k]); c.line_to(*E[:, q]); c.stroke()
            for k in np.flatnonzero(hot > .35): c.arc(*E[:, k], .055 * hot[k], 0, 7); c.set_source_rgba(1, 1, 1, .55 * hot[k] * g["on"]); c.fill()
        for k, (o, col) in enumerate(((g["loud"], INK), (g["quiet"], GOLD))):
            if o > .01: e = M @ self.V[:, k] * z; glow((x - e[0], y - e[1]), (x + e[0], y + e[1]), .05, col, o)
        for o, (i, j), hollow in ((g["p"], (1, 0), False), (g["q"], (0, 1), True)):
            if o < .01: continue
            e = M @ np.array([i, j], float) * z; line((x, y), (x + e[0], y + e[1]), .038, SOFT, .85 * o)
            for k, h in ((2.5, .10), (1.7, .20)): c.arc(x + e[0], y + e[1], .13 * k, 0, 7); c.set_source_rgba(1, 1, 1, h * o); c.fill()
            c.arc(x + e[0], y + e[1], .13, 0, 7); c.set_source_rgba(*(rgb(BG) if hollow else np.ones(3)), o); c.fill_preserve(); c.set_source_rgba(1, 1, 1, o); c.set_line_width(.05); c.stroke()
        return self.pixels(s)


class Bars(Painted):
    """The strengths of 768 directions side by side, as a share of the limit.    n: how many bars fill the width    up: wave that lifts them to the limit, 0 to 1    line: the limit    show    dim"""
    live = True; X0, X1, Y0, TALL = -6.4, 6.4, -2.75, 5.0
    def __init__(self, **v): super().__init__(**(dict(n=2., up=0., line=0., show=1., dim=0., two=0.) | v))
    def heights(self): k = np.arange(768) / 767; w = ease(0, 1, np.clip(self["up"] * 1.6 - k * .6, 0, 1)); h = ROW + (1 - ROW) * w; h[1] += (1 / 19 - h[1]) * self["two"]; return h
    def worth(self): """Promised progress, in needles.""" ; return float((ROW * self.heights()).sum() / (ROW * ROW).sum())
    def draw(self):
        out = np.zeros((self.H, self.W, 4), np.float32); px = self.px; x = (np.arange(self.W) + .5 - self.W / 2) / px; f = (x - self.X0) / (self.X1 - self.X0) * self["n"]; i = np.clip(np.floor(f).astype(int), 0, 767); u = f - np.floor(f); ok = (f >= 0) & (f < min(self["n"], 768)); wide = (self.X1 - self.X0) / self["n"] * px
        h = self.heights()[i] * self.TALL; y = (self.H / 2 - np.arange(self.H) - .5) / px - self.Y0; gap = 1. if wide < 3 else np.clip(np.minimum(u, 1 - u) * wide / 1.2 - min(.12 * wide, 6) / 1.2, 0, 1)
        shim = 1 + .10 * np.sin(i * .9 + self.time * 2.4) + .10 * np.exp(-((x + 7.5 - (self.time * 3.2) % 15) / .5) ** 2); g = np.maximum(ease(0, 14, i), (i == 1) * self["two"])[:, None]; col = (rgb(INK) * (1 - g) + rgb(GOLD) * g) * (.90 * shim)[:, None]
        a = np.clip((h[None, :] - y[:, None]) * px + .5, 0, 1) * (y[:, None] > 0) * ok * gap; glow = np.exp(-np.maximum(y[:, None] - h[None, :], 0) * 3.4) * .20 * (y[:, None] > 0) * ok; shade = .62 + .38 * np.clip(y[:, None] / np.maximum(h[None, :], .05), 0, 1); al = np.maximum(a, glow) * self["show"]
        out[..., :3] = col[None] * shade[..., None]; out[..., 3] = al * (1 - .6 * self["dim"])
        if self["line"] > .01: r = np.abs(y - self.TALL) * px < 2.2; d = ((x * 3.4 - self.time * .4) % 1 < .58) & (x > self.X0) & (x < self.X1); out[np.ix_(r, d)] = [*rgb(INK), .95 * self["line"]]
        return out


class Field(Painted):
    """A field of weights as points of light.    z: points per unit of height    show    cut: gold share at the left    off: how far that part has come away"""
    live = True
    def __init__(self, **v): self.R = np.random.default_rng(5).random((512, 512)); super().__init__(**(dict(z=3., show=1., cut=0., off=0., dim=0.) | v))
    def draw(self):
        px = self.px; x = (np.arange(self.W) + .5 - self.W / 2) / px; y = (self.H / 2 - np.arange(self.H) - .5) / px; z = self["z"]; edge = -7.12 + 14.24 * .1; left = x < edge - self["off"] / 2; gap = (np.abs(x - edge) < self["off"] / 2) * (self["cut"] > 0)
        fx, fy = x * z, y * z; ix, iy = np.floor(fx).astype(int) % 512, np.floor(fy).astype(int) % 512; r = self.R[iy[:, None], ix[None, :]]; tw = .30 + .70 * r * (.72 + .28 * np.sin(self.time * (1 + 2.5 * r) + 40 * r)); cellpx = px / z
        if cellpx > 3: d = np.hypot((fx % 1 - .5)[None, :], (fy % 1 - .5)[:, None]); tw = tw * (np.clip((.26 - d) * cellpx + .5, 0, 1) + .22 * np.exp(-(d / .3) ** 2))
        out = np.zeros((self.H, self.W, 4), np.float32); g = (left * self["cut"])[None, :, None]; out[..., :3] = rgb(WARM) * (1 - g) + rgb(GOLD) * g; out[..., 3] = tw * self["show"] * (1 - gap)[None, :] * (1 - self["dim"] * (1 - .55 * g[..., 0])) * (.8 + .5 * g[..., 0]); return out


def plate(t, w=.5, h=.3): return RoundedRectangle(width=t.width + w, height=t.height + h, corner_radius=.1, stroke_width=0, fill_color=BG, fill_opacity=.9).move_to(t)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, 56, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)
