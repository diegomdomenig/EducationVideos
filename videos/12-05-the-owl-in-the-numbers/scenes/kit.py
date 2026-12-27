"""Pieces shared by the scenes of 12.5, painted on the Canvas and Pen of 4.4. Only words are Manim text; the numbers on slips and dials are handwriting, drawn as strokes.

    sky, moon    a bright moonlit evening. dawn: 0 night, 1 the first light
    crowns       the wood from above: precomputed treetops, back to front, with mist between them. Wood is the canvas with its camera
    oakroom      a room in the hollow oak
    hog, mole, owl   the twins, the stranger, and the owl
    slip, num    a slip of paper, and handwritten numbers
    machine      two brass dials that are added up
    balloon      a paper lantern with somebody in the basket
Gold is what's there because of the owls, and nothing else. All of it is our drawing.
"""
import math, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
C |= {k: rgb(v) for k, v in dict(skyt="#7D6A9C", skym="#B58FAE", skyb="#EBC3B4", dawnt="#A9A6C6", dawnm="#E9B9B0", dawnb="#FBE3CF", moon="#FBF6EC", mist="#E9CFCB", paper="#F6EDDA", seam="#B79E7C", inkd="#2C2230", oak="#A67B59", oakd="#6B4A38", oakl="#C79C74", oakk="#4A3329", lamp="#FFEFD6",
    brass="#C99B5E", brassd="#85603A", owl="#A8714B", owld="#704632", owll="#E6C6A0", spine="#6A4B43", spined="#47312E", face="#F0D5B5", nose="#33242A", scarf="#3E8C86", scarfm="#8D5A97", mole="#6E6076", moled="#4F4358", pink="#EDA59E", vest="#5F8F6B", bark="#7A5647", trace="#FFC533", fern="#7E9A6E", rust="#B9674E", coat="#2B2430").items()}
sm = lambda a, b, t: float(ease(a, b, t)); mixc = lambda p, q, f: p + (q - p) * float(np.clip(f, 0, 1)); clip1 = lambda x: float(np.clip(x, 0, 1))
TRACE = "#FFC533"; DARK = "#2C2230"


class Sc(chefkit.Sc):
    def swap(self, *ins, keep=(), t=.45):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*ins, keep=keep, t=t)
    def show(self, canvas, *ins, t=.35):
        """The old words leave first, then the new picture comes over the old one, so that the screen is never empty."""
        ws = [m for m in self.mobjects if not isinstance(m, (Canvas, ValueTracker))]
        if ws: self.drop(*ws, t=.2)
        old = [m for m in self.mobjects if isinstance(m, Canvas)]; self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); canvas.set_z_index(-4); self.play(canvas.come(t), run_time=t); self.remove(*old); canvas.set_z_index(-5)
        if ins: self.play(*[FadeIn(m) for m in ins], run_time=.25)
    def drop(self, *ms, t=.25): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t); self.remove(*ms)
    def pop(self, *ms, t=.3): self.play(*[FadeIn(m, scale=.94) for m in ms], run_time=t)
    def hold(self, end, *ms, t=.25):
        """The last picture stays, and the next scene starts by covering it. Only these words leave."""
        self.until(end - t - .05); ms and self.drop(*ms, t=t); self.until(end)


def plate(s, x, y, size=34, color=INK, weight="SEMIBOLD"):
    t = label(s, x, y - .0034 * size, size, color, weight); return VGroup(RoundedRectangle(width=t.width + .46, height=size * .0215 + .16, corner_radius=.12, stroke_width=0, fill_color="#2A1D33", fill_opacity=.90).move_to([x, y, 0]), t).set_z_index(8)
def foot(s, x, right):
    q = words(s, 25, "#F3E8DC").move_to([x, -3.42, 0], aligned_edge=RIGHT if right else LEFT); return VGroup(RoundedRectangle(width=q.width + .28, height=.48, corner_radius=.09, stroke_width=0, fill_color="#2A1D33", fill_opacity=.86).move_to(q), q).set_z_index(12)
def src(s): return foot(s, 6.45, True)
def tag(s="illustration"): return foot(s, -6.45, False)
def bump(q, s=1.1, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def dark(s, x, y, size, color=DARK, weight="SEMIBOLD"): return label(s, x, y, size, color, weight).set_z_index(7)
def note(rows, x, y, size=38, gap=.62, color=DARK, weight="SEMIBOLD"):
    """Printed words on a slip of paper, centred."""
    g = VGroup(*[label(s, x, y + ((len(rows) - 1) / 2 - k) * gap - size * .0050, size, color, weight) for k, s in enumerate(rows)]); W = g.width + .8; H = (len(rows) - 1) * gap + size * .0165 + .46
    return VGroup(RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_width=0, fill_color="#2A1D33", fill_opacity=.35).move_to([x + .07, y - .08, 0]), RoundedRectangle(width=W, height=H, corner_radius=.1, stroke_color="#B79E7C", stroke_width=2.4, fill_color="#F6EDDA", fill_opacity=1).move_to([x, y, 0]), g).set_z_index(8)


# ------------------------------------------------------------------ a pen seen through a camera
class Eye:
    """A pen whose picture is shifted and enlarged: (cx, cy) lands on (ox, oy), z times as large."""
    def __init__(self, g, cx=0., cy=0., z=1., ox=0., oy=0.): self.g, self.cx, self.cy, self.z, self.ox, self.oy = g, cx, cy, z, ox, oy; self.s = g.s
    def P(self, pts): return [((x - self.cx) * self.z + self.ox, (y - self.cy) * self.z + self.oy) for x, y in pts]
    def poly(self, pts, col, a=1., lamp=0., close=True): self.g.poly(self.P(pts), col, a, lamp, close)
    def line(self, pts, col, w=.03, a=1., lamp=0., close=False, dash=None): self.g.line(self.P(pts), col, w * self.z, a, lamp, close, [d * self.z for d in dash] if dash else None)
    def rect(self, x0, y0, x1, y1, col, a=1., lamp=0., r=.06, edge=None, w=.02, ea=1.): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.rect(X0, Y0, X1, Y1, col, a, lamp, r * self.z, edge, w * self.z, ea)
    def disc(self, x, y, r, col, a=1., lamp=0., ring=0.): (X, Y), = self.P([(x, y)]); self.g.disc(X, Y, r * self.z, col, a, lamp, ring * self.z)
    def shade(self, pts, x0, y0, x1, y1, col, a0, a1): (X0, Y0), (X1, Y1) = self.P([(x0, y0), (x1, y1)]); self.g.shade(self.P(pts), X0, Y0, X1, Y1, col, a0, a1)
    def tiles(self, col, box, gap=.16, a=1., lamp=0.): (X0, Y0), (X1, Y1) = self.P([box[:2], box[2:]]); self.g.tiles(col, (X0, Y0, X1, Y1), gap, a, lamp)
    def round(self, x, y, r): (X, Y), = self.P([(x, y)]); return self.g.round(X, Y, r * self.z)


class _Round:
    """Everything painted inside the with-block stays within a circle."""
    def __init__(self, g, x, y, r): self.g, self.q = g, (x, y, r)
    def __enter__(self):
        x, y, r = self.q
        for c in (self.g.c, self.g.l): c.save(); c.new_path(); c.arc(self.g.X(x), self.g.Y(y), r * self.g.s, 0, 7); c.clip()
    def __exit__(self, *_): [c.restore() for c in (self.g.c, self.g.l)]
Pen.round = lambda self, x, y, r: _Round(self, x, y, r)
oval = lambda x, y, rx, ry, n=36, a0=0., a1=2 * math.pi: [(x + rx * math.cos(q), y + ry * math.sin(q)) for q in np.linspace(a0, a1, n)]


# ------------------------------------------------------------------ handwriting
_arc = lambda cx, cy, rx, ry, a, b, n=16: [(cx + rx * math.cos(math.radians(q)), cy + ry * math.sin(math.radians(q))) for q in np.linspace(a, b, n)]
DIGIT = {"0": [_arc(.3, .5, .26, .48, 90, 450, 22)], "1": [[(.12, .76), (.36, 1), (.36, 0)]], "2": [_arc(.3, .72, .25, .27, 165, -38) + [(.05, 0), (.58, 0)]], "3": [_arc(.28, .75, .23, .24, 150, -88) + _arc(.28, .26, .27, .26, 88, -150)], "4": [[(.42, 0), (.42, 1), (.02, .32), (.6, .32)]],
         "5": [[(.54, 1), (.13, 1), (.08, .56)] + _arc(.28, .32, .27, .31, 128, -150)], "6": [[(.48, .98), (.24, .76), (.09, .46)] + _arc(.3, .28, .25, .28, 160, -200, 22)], "7": [[(.03, 1), (.57, 1), (.22, 0)]], "8": [_arc(.3, .75, .21, .24, 270, -90, 20) + _arc(.3, .26, .26, .26, 90, -270, 20)], "9": [_arc(.3, .72, .25, .27, 0, -360, 20) + [(.54, .5), (.46, .25), (.3, 0)]], "-": [[(.1, .45), (.5, .45)]], "+": [[(.05, .45), (.55, .45)], [(.3, .2), (.3, .7)]], "=": [[(.05, .6), (.55, .6)], [(.05, .3), (.55, .3)]], "?": [_arc(.3, .74, .24, .25, 165, -60) + [(.3, .42), (.3, .28)], [(.3, .04), (.3, .0)]]}


def num(g, s, x, y, h, col=None, w=None, a=1., th=0., lamp=0.):
    """A handwritten number, centred at (x, y), h high."""
    col = C["inkd"] if col is None else col; s = str(s); W = len(s) * .74 - .14; co, si = math.cos(th), math.sin(th)
    for i, ch in enumerate(s):
        for st in DIGIT.get(ch, []): p = [((u + i * .74 - W / 2) * h, (v - .5) * h) for u, v in st]; g.line([(x + u * co - v * si, y + u * si + v * co) for u, v in p], col, w or .11 * h, a, lamp)


R = np.random.default_rng(12); NUMS = [str(k) for k in R.integers(100, 999, 400)]
def slip(g, x, y, w, th=0., k=0, a=1., lamp=.0, n=1, h=None, text=None, col=None, word=False, edge=None):
    """A slip of paper with numbers. n rows of them, chosen by k."""
    h = h or w * (.42 if n == 1 else .30 * n + .12); co, si = math.cos(th), math.sin(th); P = lambda pts: [(x + u * co - v * si, y + u * si + v * co) for u, v in pts]; q = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    g.poly([(u + .05 * w, v - .05 * w) for u, v in P(q)], C["inkd"], .22 * a); g.poly(P(q), C["paper"] if col is None else col, a, lamp); g.line(P(q), C["seam"] if edge is None else edge, .012 + .012 * w, a * .9, 0, True)
    if word: g.line(P([(-.36 * w + .72 * w * u, .10 * h * math.sin(u * 22 + k)) for u in np.linspace(0, 1, 40)]), C["red"] * .85, .05 * w, a); return
    for r in range(n):
        m = 1 if n == 1 else 2; v = 0 if n == 1 else h * (.5 - (r + .5) / n) * .86
        for c in range(m): (X, Y), = P([((c - (m - 1) / 2) * w * .44, v)]); num(g, text if text is not None else NUMS[(k * 7 + r * 2 + c) % 400], X, Y, h * (.52 if n == 1 else .46 / n), None, None, a, th)


# ------------------------------------------------------------------ the sky and the wood
def sky(g, dawn=0., hor=-4.1, glow=1.):
    t, m, b = (mixc(C["sky" + k], C["dawn" + k], dawn) for k in "tmb"); g.rect(-7.3, -4.2, 7.3, 4.2, m, 1, 0, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 0, 4.2, 0, 4.2 - .55 * (4.2 - hor), t, 1, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 0, hor, 0, hor + .6 * (4.2 - hor), b, 1, 0)


def moon(g, x, y, r, a=1.):
    for k in range(7): g.disc(x, y, r * (1.12 + .16 * k), C["moon"], .085 * a)
    g.disc(x, y, r, C["moon"], a, .10 * a); [g.disc(x + u * r, y + v * r, q * r, C["mist"] * .97, .42 * a) for u, v, q in ((-.35, .25, .22), (.3, .42, .13), (.12, -.3, .27), (-.45, -.35, .11), (.52, -.05, .10))]


def _crown(seed, tone):
    """One treetop as a small picture: a heap of round tufts in moonlight from the upper right."""
    n = 150; r = np.random.default_rng(seed); y, x = np.mgrid[1:-1:n * 1j, -1:1:n * 1j]; z = np.full((n, n), -1.)
    for k in range(70): a = r.uniform(0, 2 * np.pi); d = .70 * math.sqrt(r.random()); q = r.uniform(.12, .22); px, py = d * math.cos(a), .92 * d * math.sin(a); h = q * q - (x - px) ** 2 - (y - py) ** 2; z = np.maximum(z, np.where(h > 0, np.sqrt(np.clip(h, 0, None)) + .95 * math.sqrt(max(0, 1 - d * d)), -1.))
    see = z > -.5; zz = np.where(see, z, 0); gy, gx = np.gradient(gaussian_filter(zz, .8), 2 / n); L = (gx * -.45 + gy * -.75 * -1 * -1 + 1.0) / np.sqrt(1 + gx ** 2 + gy ** 2); light = np.clip(.22 + .52 * L + .46 * (y * .75 + x * .5), 0, 1.25); light = light + .05 * gaussian_filter(r.normal(0, 1, (n, n)), 1) * 3
    lo, hi = rgb(tone[0]), rgb(tone[1]); c = lo + (hi - lo) * np.clip(light, 0, 1.12)[..., None]; al = gaussian_filter(see.astype(float), .9); out = np.zeros((n, n, 4), np.uint8); out[..., :3] = np.clip(c[..., ::-1] * al[..., None], 0, 1) * 255; out[..., 3] = al * 255; return out
TONES = [("#8A5D70", "#F0D3CE"), ("#7C6187", "#E6D7EA"), ("#94655F", "#F5D6C0"), ("#66705F", "#DCE4C8"), ("#8D5B62", "#EDC4BC")]
CROWN = {}
def crown_image(k):
    k %= 15
    if k not in CROWN: b = np.ascontiguousarray(_crown(k + 3, TONES[k % 5])); CROWN[k] = (b, cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, 150, 150))
    return CROWN[k][1]


F_ = 9.
def _forest():
    """Where the trees stand: rows from far to near, wider apart in the distance."""
    r = np.random.default_rng(5); out = []; z = 62.
    while z > 1.2:
        gap = .92 * max(1., z / 17); n = int(2 * (z * .95 + 8) / gap)
        for i in range(n): out.append(((i - n / 2 + r.uniform(-.3, .3)) * gap, z + r.uniform(-.3, .3) * gap, gap * r.uniform(.74, .96), int(r.integers(0, 15))))
        z -= gap * .62
    return out
TREES = _forest(); hill = lambda x, z: .55 * math.sin(x * .33 + .8) * math.cos(z * .27) + .35 * math.sin(x * .16 - z * .21)


def crowns(g, cx, up, hor, dawn=0., near=1.2, dz=0.):
    """The treetops below the horizon. cx: sideways; up: how high we are; dz: how far we've flown."""
    c = g.c; fog = mixc(C["mist"], C["dawnb"], dawn)
    band = 60.
    for x, z0, s, k in TREES:
        z = z0 - dz
        if z < near: continue
        q = F_ / z; X, Y = (x - cx) * q, hor - (up - hill(x, z0)) * q; R_ = s * q * 1.02
        if X < -7.2 - R_ or X > 7.2 + R_ or Y < -4.1 - R_: continue
        if z0 < band - 6 and z > 7: g.rect(-7.3, Y - 1.2 * F_ / z * 1.5, 7.3, Y + .5 * F_ / z, fog, .055, 0, 0); band = z0
        c.save(); c.translate(g.X(X), g.Y(Y)); m = 2 * R_ * g.s / 150; c.scale(m * (1 if k % 2 else -1), m * .92); c.set_source_surface(crown_image(k), -75, -75); c.get_source().set_filter(cairo.FILTER_BILINEAR if m < 1.6 else cairo.FILTER_BILINEAR); c.paint(); c.restore()
        f = clip1((z - 6) / 46) ** .8 * .72
        if f > .02: g.disc(X, Y, R_ * .93, fog, f * .8)
        if dawn > .01: g.disc(X, Y, R_ * .9, C["dawnb"], .20 * dawn)


class Wood(Canvas):
    """The wood from above. at(x, z, h): where a point over the treetops lands on the screen, and how large things are there."""
    base = dict(cx=0., up=5.2, hor=2.65, dz=0., dawn=0., mx=4.6, my=3.2, mr=.62)
    _kept = None
    def at(self, x, z, h=0., v=None):
        v = v or self; q = F_ / max(z - v["dz"], .6); return (x - v["cx"]) * q, v["hor"] - (v["up"] - h) * q, q
    def draw(self, g, v, t):
        key = (g.w, g.h, *(round(v[k], 4) for k in ("cx", "up", "hor", "dz", "dawn", "mx", "my", "mr")))
        if self._kept and self._kept[0] == key: g.surf.flush(); g.buf[...] = self._kept[1]; g.surf.mark_dirty()
        else: sky(g, v["dawn"], v["hor"]); moon(g, v["mx"], v["my"], v["mr"], 1 - .30 * v["dawn"]); crowns(g, v["cx"], v["up"], v["hor"], v["dawn"], dz=v["dz"]); g.surf.flush(); self._kept = (key, g.buf.copy())
        for k in range(5): x = ((k * 3.7 + t * .10 * (1 + k % 2)) % 19) - 9.5; y = v["hor"] - .9 - 1.25 * k; g.poly(oval(x, y, 3.2, .20 + .05 * k), C["mist"], .13)
        self.over(g, v, t)
    def over(self, g, v, t): pass


# ------------------------------------------------------------------ those who live here
def owl(g, x, y, s=1., t=0., look=0., flap=None, a=1., carry=None, wink=True, tilt=0.):
    """y: its feet, or its middle when it flies. flap: wings out."""
    o, d, l = C["owl"], C["owld"], C["owll"]
    if flap is not None:
        u = math.sin(t * 7) * flap
        for e in (-1, 1): g.poly([(x + e * .3 * s, y + .30 * s), (x + e * 1.15 * s, y + (.62 + .75 * u) * s), (x + e * 2.15 * s, y + (.25 + 1.15 * u) * s), (x + e * 1.75 * s, y + (-.05 + .75 * u) * s), (x + e * 1.25 * s, y + (-.25 + .45 * u) * s), (x + e * .4 * s, y - .45 * s)], d, a); g.poly([(x + e * .3 * s, y + .30 * s), (x + e * 1.15 * s, y + (.62 + .75 * u) * s), (x + e * 1.8 * s, y + (.34 + 1.0 * u) * s), (x + e * 1.0 * s, y + (.05 + .4 * u) * s)], o * 1.12, a)
        y = y - .75 * s
    else: [g.line([(x + e * .22 * s, y + .12 * s), (x + (e * .22 + q) * s, y - .06 * s)], C["brassd"], .06 * s, a) for e in (-1, 1) for q in (-.09, 0, .09)]
    b = .02 * math.sin(t * 2) * s; g.poly(oval(x, y + .72 * s, .62 * s, .74 * s + b), o, a); g.poly(oval(x, y + .60 * s, .42 * s, .52 * s), l, a)
    for r in range(3):
        for c in range(3 - r % 2): q = x + (c - (2 - r % 2) / 2) * .24 * s; yy = y + (.38 + .20 * r) * s; g.line([(q - .07 * s, yy + .04 * s), (q, yy - .04 * s), (q + .07 * s, yy + .04 * s)], o, .035 * s, a)
    if flap is None: [g.poly(oval(x + e * .56 * s, y + .66 * s, .17 * s, .50 * s), d, a) for e in (-1, 1)]
    hy = y + 1.36 * s; hx = x + .10 * look * s; [g.poly([(hx + e * .20 * s, hy + .40 * s), (hx + e * .60 * s, hy + .74 * s), (hx + e * .62 * s, hy + .15 * s)], d, a) for e in (-1, 1)]; g.poly(oval(hx, hy, .68 * s, .55 * s), o, a)
    shut = .12 if wink and (t + 1.3) % 4.3 < .13 else 1.
    for e in (-1, 1): ex = hx + (e * .29 + .06 * look) * s; g.disc(ex, hy + .04 * s, .32 * s, l, a); g.poly(oval(ex, hy + .04 * s, .225 * s, .225 * s * shut), C["trace"], a, .25); g.poly(oval(ex + .05 * look * s, hy + .04 * s, .13 * s, .13 * s * shut), C["inkd"], a); shut > .5 and g.disc(ex + (.05 * look + .05) * s, hy + .10 * s, .042 * s, C["ink"], a)
    bx = hx + .08 * look * s; g.poly([(bx - .09 * s, hy - .10 * s), (bx + .09 * s, hy - .10 * s), (bx, hy - .32 * s)], C["brass"], a)
    if carry is not None: slip(g, bx + .02 * s, hy - .52 * s, 1.25 * s, .10 * math.sin(t * 5), carry, a)


def hog(g, x, y, s=1., t=0., look=0., scarf="scarf", feather=0., arms=None, a=1., mood=0., trace=0., brow=0., up=0.):
    """A hedgehog. y: the ground, or the edge of the desk it sits behind. mood: 1 happy, -1 puzzled. trace: the owl shows in its eyes. arms: where the paws are."""
    b = .025 * math.sin(t * 1.9 + x) * s; y = y + b; cx, cy = x, y + 1.02 * s; n = 30; p = []
    for k in range(n * 2 + 1): q = -.55 + (math.pi + 1.10) * k / (2 * n); r = (1.22 if k % 2 else 1.0) * s; p.append((cx + r * .98 * math.cos(q), cy + r * math.sin(q)))
    g.poly(p + [(x - .72 * s, y), (x + .72 * s, y)], C["spined"], a); p2 = [(cx + (1.03 if k % 2 else .84) * s * math.cos(-.4 + (math.pi + .8) * k / 44), cy + (1.03 if k % 2 else .84) * s * math.sin(-.4 + (math.pi + .8) * k / 44)) for k in range(45)]; g.poly(p2, C["spine"], a)
    g.poly(oval(x, y + .30 * s, .66 * s, .52 * s), C["face"] * .93, a)
    fx = cx + .16 * look * s; fy = cy + .02 * s; [g.disc(cx + (e * .56 + .08 * look) * s, cy + .52 * s, .17 * s, C["spined"], a) or g.disc(cx + (e * .56 + .08 * look) * s, cy + .52 * s, .10 * s, C["pink"], a) for e in (-1, 1)]; g.poly(oval(fx, fy, .70 * s, .60 * s), C["face"], a, .03); g.poly([(fx - .5 * s, fy + .38 * s), (fx - .2 * s, fy + .66 * s), (fx, fy + .40 * s), (fx + .2 * s, fy + .66 * s), (fx + .5 * s, fy + .38 * s), (fx, fy + .78 * s)], C["spine"], a)
    for e in (-1, 1): g.disc(fx + (e * .42 + .1 * look) * s, fy - .16 * s, .11 * s, C["pink"], .55 * a)
    shut = .12 if (t + x * .7) % 3.9 < .13 else 1.
    for e in (-1, 1):
        ex, ey = fx + (e * .25 + .10 * look) * s, fy + (.09 + .04 * up) * s; trace > .01 and g.poly(oval(ex, ey, .175 * s, .175 * s * shut), C["trace"], a * trace, .3 * trace); g.poly(oval(ex, ey, .115 * s, .125 * s * shut), C["inkd"], a); shut > .5 and g.disc(ex + .04 * s, ey + .05 * s, .038 * s, C["ink"], a)
        if mood < -.1: g.line([(ex - .11 * s, ey + (.24 + .07 * e) * s), (ex + .11 * s, ey + (.24 - .05 * e) * s)], C["spined"], .045 * s, a)
    nx = fx + .20 * look * s; g.disc(nx, fy - .13 * s, .10 * s, C["nose"], a); g.disc(nx + .03 * s, fy - .10 * s, .03 * s, C["ink"], .7 * a); m = [(-.12, .02), (-.05, -.04), (0, -.05), (.05, -.04), (.12, .02)] if mood >= -.1 else [(-.07, -.05), (0, -.02), (.07, -.06)]; g.line([(nx + u * s, fy + (-.29 + v * (1 + max(0, mood))) * s) for u, v in m], C["nose"], .04 * s, a)
    sc = C[scarf]; g.poly(oval(x, y + .42 * s, .66 * s, .17 * s), sc, a); g.poly(oval(x, y + .46 * s, .60 * s, .09 * s), sc * 1.18, a); g.poly([(x + .30 * s, y + .40 * s), (x + .54 * s, y + .36 * s), (x + (.60 + .03 * math.sin(t * 2)) * s, y - .16 * s), (x + .32 * s, y - .14 * s)], sc * .9, a)
    if feather > .01: f = feather; q0, q1 = (cx + .62 * s, cy + .55 * s), (cx + 1.22 * s, cy + 1.42 * s); g.poly([q0, (cx + .72 * s, cy + 1.16 * s), q1, (cx + 1.06 * s, cy + .84 * s)], C["trace"], a * f, .25 * f); g.line([q0, q1], C["owld"], .04 * s, a * f)
    for k in arms or (): e = 1 if k[0] > x else -1; g.line([(x + e * .58 * s, y + .26 * s), ((x + e * .75 * s + k[0]) / 2, min(y + .2 * s, k[1])), k], C["face"] * .88, .19 * s, a); g.disc(*k, .13 * s, C["face"], a)


def mole(g, x, y, s=1., t=0., look=0., arms=None, a=1., mood=0., stick=0.):
    b = .02 * math.sin(t * 1.6 + 2) * s; y = y + b; g.poly([(x - .82 * s, y)] + oval(x, y + .85 * s, .86 * s, 1.18 * s, 30, math.pi + .35, -.35)[0:30] + [(x + .82 * s, y)], C["mole"], a); g.poly([(x - .62 * s, y), (x - .55 * s, y + .62 * s), (x, y + .34 * s), (x + .55 * s, y + .62 * s), (x + .62 * s, y)], C["vest"], a); [g.disc(x, y + q * s, .045 * s, C["paper"], a) for q in (.10, .24)]; g.line([(x - .55 * s, y + .62 * s), (x, y + .34 * s), (x + .55 * s, y + .62 * s)], C["vest"] * .7, .04 * s, a)
    fx, fy = x + .14 * look * s, y + 1.16 * s; g.poly(oval(fx, fy, .58 * s, .44 * s), C["mole"] * 1.18, a); g.disc(fx + .10 * look * s, fy - .06 * s, .19 * s, C["pink"], a); g.disc(fx + (.10 * look + .05) * s, fy, .055 * s, C["ink"], .55 * a)
    shut = .15 if (t + 2) % 4.4 < .13 else 1.
    for e in (-1, 1): ex, ey = fx + (e * .27 + .06 * look) * s, fy + .22 * s; g.disc(ex, ey, .19 * s, C["ink"], .55 * a); g.disc(ex, ey, .19 * s, C["moled"], a, 0, .045 * s); g.poly(oval(ex + .03 * look * s, ey, .065 * s, .07 * s * shut), C["inkd"], a)
    g.line([(fx - .08 * s + .06 * look * s, fy + .24 * s), (fx + .08 * s + .06 * look * s, fy + .24 * s)], C["moled"], .045 * s, a); [g.line([(fx + e * .30 * s, fy - .08 * s), (fx + e * .66 * s, fy + (-.02 - .08 * k) * s)], C["moled"], .018 * s, a) for e in (-1, 1) for k in (0, 1)]; w = .06 * mood; g.line([(fx - .13 * s, fy + (-.32 + w) * s), (fx, fy - .34 * s), (fx + .13 * s, fy + (-.32 + w) * s)], C["moled"], .035 * s, a)
    for k in arms or ((x - .75 * s, y + .12 * s), (x + .75 * s, y + .12 * s)): e = 1 if k[0] > x else -1; g.line([(x + e * .68 * s, y + .55 * s), k], C["mole"] * .85, .22 * s, a); g.disc(*k, .16 * s, C["pink"], a)


def balloon(g, x, y, s=1., t=0., who=0, gold=0., a=1.):
    """A paper lantern that floats, with a twin in its basket. (x, y): the middle of the basket. gold: the light of the owls."""
    y += .05 * s * math.sin(t * 1.3 + who * 2); col = mixc(C["lamp"], C["trace"], .55 * gold); Y = y + 2.15 * s; [g.line([(x + e * .42 * s, y + .1 * s), (x + e * .62 * s, Y - .75 * s)], C["oakd"], .035 * s, a) for e in (-1, 1)]
    hog(g, x, y - .10 * s, .46 * s, t, (1 if who == 0 else 1) * .7, "scarf" if who < 2 else "scarfm", gold if who == 0 else 0., None, a, .5, .9 * gold) if who < 2 else mole(g, x, y - .10 * s, .50 * s, t, -.4, a=a)
    g.poly([(x - .56 * s, y + .12 * s), (x + .56 * s, y + .12 * s), (x + .44 * s, y - .38 * s), (x - .44 * s, y - .38 * s)], C["oakl"], a); [g.line([(x + u * .5 * s, y + .12 * s), (x + u * .40 * s, y - .38 * s)], C["oakd"], .025 * s, .7 * a) for u in (-.6, -.2, .2, .6)]; g.line([(x - .58 * s, y + .12 * s), (x + .58 * s, y + .12 * s)], C["oakd"], .07 * s, a)
    [g.disc(x, Y, .95 * s * q, col, .07 * a) for q in (1.5, 1.3, 1.15)]; g.poly(oval(x, Y, 1.0 * s, .82 * s), col, a, .55); [g.line(oval(x, Y, 1.0 * s * q, .82 * s, 24, -math.pi / 2, math.pi / 2), mixc(col, C["rust"], .45), .025 * s, .7 * a) for q in (-.72, -.28, .28, .72)]; [g.rect(x - .36 * s, Y + e * .80 * s - .07 * s, x + .36 * s, Y + e * .80 * s + .07 * s, C["oakd"], a, 0, .03) for e in (-1, 1)]


# ------------------------------------------------------------------ inside the oak
def window(g, x, y, r, t=0., inside=None, a=1.):
    """A round window with the evening behind it."""
    g.disc(x, y, r * 1.16, C["oakd"], a)
    with g.round(x, y, r):
        g.disc(x, y, r * 1.1, C["skym"], a); g.shade([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], x, y - r, x, y + r * .7, C["skyb"], a, 0); g.shade([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], x, y + r, x, y - .1 * r, C["skyt"], .8 * a, 0); [g.disc(x + .35 * r, y + .35 * r, .36 * r * q, C["moon"], .16 * a) for q in (1.5, 1.25)]; g.disc(x + .35 * r, y + .35 * r, .36 * r, C["moon"], a, .15)
        for k in range(8): q = -1.1 + .32 * k; g.disc(x + q * r, y - (.86 + .10 * math.sin(k * 2.2)) * r, .30 * r, mixc(C["skym"], C["spine"], .35 + .12 * (k % 2)), a)
        inside and inside()
    g.disc(x, y, r * 1.06, C["oakl"], a, 0, .12 * r); g.disc(x, y, r * 1.0, C["oakd"], .5 * a, 0, .03 * r)


def oakroom(g, t, win=(-3.9, 1.35, 1.55), desk=-1.55, inside=None, y0=0., shelf=True, line=True):
    """A warm wooden room, y0 moves it up or down in the tree."""
    Y = lambda y: y + y0; g.rect(-13, Y(-8), 13, Y(8), C["oak"], 1, 0, 0)
    for k in range(-4, 17): x = -7.1 + 1.18 * k; g.line([(x + .10 * math.sin(k * 2 + u * 3) + .05 * math.sin(u * 7 + k), Y(-4.2 + 8.4 * u)) for u in np.linspace(0, 1, 18)], C["oakd"], .035, .30); g.line([(x + .45 + .08 * math.sin(k * 3 + u * 4), Y(-4.2 + 8.4 * u)) for u in np.linspace(0, 1, 18)], C["oakl"], .05, .30)
    for x, y, r in ((2.2, 2.9, .34), (6.2, .6, .42), (-6.5, -1.0, .30)): [g.disc(x, Y(y), r * q, C["oakd"], .22, 0, .04) for q in (1, .66, .33)]
    wx, wy, r = win; g.shade([(wx - .7 * r, Y(wy - .8 * r)), (wx + .8 * r, Y(wy + .5 * r)), (wx + 6.6, Y(-4.2)), (wx + .6, Y(-4.2))], wx, Y(wy), wx + 3.4, Y(-3.6), C["moon"], .34, 0); window(g, wx, Y(wy), r, t, inside)
    g.shade([(-13, Y(4.2)), (13, Y(4.2)), (13, Y(3.0)), (-13, Y(3.0))], 0, Y(4.2), 0, Y(3.0), C["oakk"], .55, 0)
    if shelf:
        g.rect(3.1, Y(1.65), 6.7, Y(1.82), C["oakd"], 1, 0, .03)
        for k in range(9): h = .62 + .20 * ((k * 5) % 4) / 3; x = 3.3 + .27 * k; g.rect(x, Y(1.82), x + .23, Y(1.82 + h), (C["rust"], C["fern"], C["scarfm"], C["paper"] * .85, C["scarf"])[k % 5], 1, 0, .03)
        g.disc(6.15, Y(2.12), .28, C["paper"] * .9); g.rect(6.03, Y(2.32), 6.27, Y(2.52), C["oakd"], 1, 0, .03)
    if desk is not None:
        g.rect(-13, Y(-8), 13, Y(desk - .30), mixc(C["oakd"], C["oak"], .35), 1, 0, 0); g.shade([(-13, Y(desk - .30)), (13, Y(desk - .30)), (13, Y(desk - .75)), (-13, Y(desk - .75))], 0, Y(desk - .3), 0, Y(desk - .75), C["oakk"], .5, 0)
        for k in range(-2, 6): x = -7.0 + 3.55 * k; g.rect(x, Y(-4.6), x + 3.3, Y(desk - .62), C["oakl"], .20, 0, .1, C["oakk"], .04, .55); g.disc(x + 1.65, Y((desk - .62 - 4.1) / 2), .11, C["brass"])
        g.rect(-13, Y(desk - .34), 13, Y(desk), C["oakl"], 1, 0, .02); g.line([(-13, Y(desk)), (13, Y(desk))], C["lamp"], .035, .55); [g.line([(-7.4 + 2.2 * k, Y(desk - .15)), (-6.0 + 2.2 * k, Y(desk - .19))], C["oakd"], .02, .4) for k in range(-3, 10)]


def lamp(g, x, y, s=1., t=0.):
    """A small oil lamp, dim enough to leave the gold to the owls."""
    g.poly([(x - .32 * s, y), (x + .32 * s, y), (x + .20 * s, y + .34 * s), (x - .20 * s, y + .34 * s)], C["brassd"]); g.poly(oval(x, y + .74 * s, .30 * s, .44 * s), C["lamp"], .92, .30 + .03 * math.sin(t * 6)); g.rect(x - .15 * s, y + 1.12 * s, x + .15 * s, y + 1.26 * s, C["brassd"], 1, 0, .02); g.poly([(x - .08 * s, y + .48 * s), (x + .08 * s, y + .48 * s), (x + .015 * math.sin(t * 9) * s, y + .92 * s)], C["pink"], .8)


def rope(g, pts, t, n=0, flow=0., size=.95, a=1., first=0, speed=.5):
    """A washing line along pts with slips that travel along it. flow: 0-1, how many of them."""
    p = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; at = lambda u: (np.interp(u, L, p[:, 0]), np.interp(u, L, p[:, 1])); u = np.linspace(0, L[-1], 60); sag = lambda q: -.10 * math.sin(q * 2.1) ** 2; g.line([(at(q)[0], at(q)[1] + sag(q)) for q in u], C["oakk"], .035, a); gap = size * 1.45; N = int(L[-1] / gap) + 2
    for k in range(N):
        q = (k * gap + t * speed) % (N * gap); j = int((t * speed + k * gap) // (N * gap)); i = k + 31 * j + first
        if q > L[-1] or ((i * .618) % 1) > flow: continue
        x, y = at(q); y += sag(q); f = min(1, q * 3, (L[-1] - q) * 3); slip(g, x, y - size * .30, size, .07 * math.sin(t * 2 + k), i, a * f); g.rect(x - .035 * size, y - .10 * size, x + .035 * size, y + .07 * size, C["oakd"], a * f, 0, .01)


# ------------------------------------------------------------------ two dials
def dial(g, x, y, r, val, top=8, owl_=False, gold=0., a=1.):
    """val runs from 0 to top, clockwise from lower left."""
    g.disc(x + .05 * r, y - .07 * r, r * 1.05, C["inkd"], .25 * a); g.disc(x, y, r * 1.05, C["brassd"], a); g.disc(x, y, r * .97, mixc(C["brass"], C["trace"], .7 * gold), a, .25 * gold); g.disc(x, y, r * .80, C["paper"], a); an = lambda v: math.radians(225 - 270 * v / top)
    for k in range(top + 1): q = an(k); g.line([(x + .66 * r * math.cos(q), y + .66 * r * math.sin(q)), (x + .76 * r * math.cos(q), y + .76 * r * math.sin(q))], C["inkd"], .035 * r, a)
    if owl_:
        for e in (-1, 1): g.poly([(x + e * .10 * r, y + .30 * r), (x + e * .36 * r, y + .52 * r), (x + e * .36 * r, y + .16 * r)], C["owl"], a); g.disc(x + e * .19 * r, y + .14 * r, .20 * r, C["owll"], a); g.disc(x + e * .19 * r, y + .14 * r, .20 * r, C["owl"], a, 0, .05 * r); g.disc(x + e * .19 * r, y + .14 * r, .09 * r, C["inkd"], a)
        g.poly([(x - .06 * r, y + .02 * r), (x + .06 * r, y + .02 * r), (x, y - .12 * r)], C["brassd"], a)
    q = an(val); g.poly([(x + .70 * r * math.cos(q), y + .70 * r * math.sin(q)), (x + .09 * r * math.cos(q + 1.57), y + .09 * r * math.sin(q + 1.57)), (x - .16 * r * math.cos(q), y - .16 * r * math.sin(q)), (x - .09 * r * math.cos(q + 1.57), y - .09 * r * math.sin(q + 1.57))], C["rust"], a); g.disc(x, y, .09 * r, C["inkd"], a); g.rect(x - .30 * r, y - .74 * r, x + .30 * r, y - .22 * r, C["inkd"], a, 0, .06 * r); num(g, int(round(val)), x, y - .48 * r, .36 * r, mixc(C["ink"], C["trace"], gold), .055 * r, a)


def machine(g, x, y, s, d1, d2, t=0., out=0., g1=0., gold=0., a=1., wheel=0., who=None, val=None):
    """The adding machine, y is the ground. out: the slip with the sum has come out. g1: the owl dial glows; gold: strokes of the answer that are there because of the owls."""
    W, H = 2.72 * s, 3.45 * s; wd = C["bark"]
    if who == 0: hog(g, x - .1 * s, y + H - .12 * s, .78 * s, t, .5, feather=min(1, g1 * 1.2), a=a, mood=.6, trace=g1)
    if who == 1: hog(g, x + .1 * s, y + H - .12 * s, .78 * s, t, -.5, a=a, mood=.3, trace=.75 * g1)
    if who == 2: mole(g, x, y + H - .10 * s, .80 * s, t, -.5, a=a)
    g.rect(x - W + .08 * s, y - .08 * s, x + W + .08 * s, y + H - .08 * s, C["inkd"], .25 * a, 0, .2 * s); g.rect(x - W, y, x + W, y + H, wd, a, 0, .2 * s, C["oakk"], .06 * s, a); [g.line([(x - W + .1 * s, y + (.45 + .8 * k) * s), (x + W - .1 * s, y + (.40 + .8 * k) * s)], C["oakd"], .03 * s, .6 * a) for k in range(4)]; g.rect(x - W, y + H - .16 * s, x + W, y + H, C["brass"], a, 0, .06 * s); g.rect(x - W, y, x + W, y + .13 * s, C["brass"], a, 0, .06 * s)
    dial(g, x - 1.33 * s, y + 2.08 * s, 1.12 * s, d1, 8, True, g1, a); dial(g, x + 1.33 * s, y + 2.08 * s, 1.12 * s, d2, 8, False, 0., a); num(g, "+", x, y + 2.08 * s, .42 * s, C["paper"], .07 * s, a); g.rect(x - .95 * s, y + .42 * s, x + .95 * s, y + .62 * s, C["inkd"], a, 0, .06 * s)
    if out > .01:
        h = 1.32 * s * out; g.rect(x - .72 * s, y + .52 * s - h, x + .72 * s, y + .52 * s, C["paper"], a, 0, .02, C["seam"], .02 * s, a)
        if out > .95: num(g, int(round(d1 + d2)) if val is None else val, x, y - .14 * s, .82 * s, mixc(C["inkd"], C["trace"] * .92, gold), .13 * s, a)


class Room(Canvas):
    """The oak room with a camera. inside(g, v, t) paints what stands in it; wall(...) is the room itself."""
    base = dict(cx=0., cy=0., z=1.); room = {}
    def cam(self, cx, cy, z): return self.to("cx", cx), self.to("cy", cy), self.to("z", z)
    def draw(self, g, v, t): e = Eye(g, v["cx"], v["cy"], v["z"]); oakroom(e, t, **({"inside": (lambda: self.view(e, v, t))} | self.room)); self.inside(e, v, t)
    def view(self, g, v, t): pass
    def inside(self, g, v, t): pass


def pile(g, x, y, w, n, seed=0, a=1.):
    """A heap of slips on the table, n of them, widest at the bottom."""
    r = np.random.default_rng(seed + 50); H = .34 * w
    for k in range(int(n)): f = (k + .5) / 60; u = r.uniform(-1, 1) * (1 - min(f, .92) ** 1.4); slip(g, x + u * w * .5, y + .14 + f * H * 1.5, .92, r.uniform(-.5, .5), k + seed * 9, a)


def bar(g, x, y, w, h, a=1., col=None): g.rect(x - w / 2 + .07, min(y, y + h) - .05, x + w / 2 + .07, max(y, y + h) - .05, C["inkd"], .25 * a, 0, .05); g.rect(x - w / 2, min(y, y + h), x + w / 2, max(y, y + h), C["ink"] if col is None else col, a, .10, .05, C["seam"], .025, a)
def arrow(g, x0, y0, x1, y1, col, w=.09, a=1., lamp=0.):
    L = math.hypot(x1 - x0, y1 - y0)
    if L < .06: return
    ux, uy = (x1 - x0) / L, (y1 - y0) / L; h = min(.55 * L, 3.6 * w); bx, by = x1 - ux * h, y1 - uy * h; g.line([(x0, y0), (bx, by)], C["inkd"], w * 1.9, .62 * a); g.line([(x0, y0), (bx, by)], col, w, a, lamp); g.poly([(x1, y1), (bx - uy * h * .52, by + ux * h * .52), (bx + uy * h * .52, by - ux * h * .52)], col, a, lamp)
