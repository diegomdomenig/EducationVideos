"""Pieces shared by the scenes of 11.1, on top of 4.4's Canvas and Pen (borrowed unchanged).

    hatch, band       red hatching, and the band "errors in the answer key" with a soft lower edge
    exam, bubble      the exam sheet, 13.2 x 7.4, with the real question; its four answers sit at ROWS
    keycard           the answer key: a strip of card with one punched hole
    Tiles             the exam with twenty questions (our own example): three students, what they believe and where the key gives a point
    Chart             scores over the years under the band
    grid, PUZZLE      our own puzzle in the style of ARC
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
import chefkit
from chefkit import *
from style import sheet as page

# ------------------------------------------------------------------ the exam hall: a wooden desk in the light of a lamp. Paper and cream for answers, brass for scores, red only for faults
SOFT, DIM, EDGE, PANEL, INK, BRASS, GOLD, DARKW, LEATHER = "#E3D0AE", "#C0A67F", "#8D6C48", "#33231A", "#FFF7E6", "#F2AE45", "#FFD35C", "#1C120B", "#5C3D25"
for k_ in ("SOFT", "DIM", "EDGE", "PANEL", "INK", "GOLD"): setattr(chefkit, k_, globals()[k_])
C |= {k: rgb(v) for k, v in dict(paper="#F1E6CC", pencil=PENCIL, grey="#A3917A", orange="#FF9F43", tile="#432E1F", line="#A2937B", card=LEATHER, ink=INK, gold=GOLD, brass=BRASS, edge=EDGE, dark="#22160E", pale="#F0DFBF", slate="#B1946E", warm="#FFE7B0", idle="#4A3323", panel="#34241A").items()}
_BACK = {}
def desk(w, h):
    """The background, in 0 to 255, red first: planks, a pool of lamplight, darker towards the edges."""
    if (w, h) not in _BACK:
        from scipy.ndimage import gaussian_filter1d, zoom
        r_ = np.random.default_rng(12); y, x = np.mgrid[0:h, 0:w]; x, y = (x / w - .5) * W_, (.5 - y / h) * H_; pool = np.exp(-((x + .3) / 6.6) ** 2 - ((y - .5) / 4.3) ** 2); grain = np.zeros((h, w))
        for sx, sy, a in ((160, 2.2, .6), (60, 1.1, .4)): q = r_.standard_normal((270, 480)); q = gaussian_filter1d(gaussian_filter1d(q, sx * 480 / 1920 * 2, axis=1), sy, axis=0); grain += a * zoom(q / q.std(), (h / 270, w / 480), order=1)[:h, :w]
        plank = (y + 40) / 1.62; seam = np.exp(-(((plank % 1) - .5) * 1.62 / .022) ** 2); tone = np.array([.0, .05, -.05, .03, -.03, .06, -.04])[np.floor(plank + .5).astype(int) % 7]; k = (.36 + .92 * pool) * (1 + .055 * grain + tone) * (1 - .45 * seam); _BACK[w, h] = np.clip(k[..., None] * np.array([92, 60, 36]), 0, 255).astype(np.uint8)
    return _BACK[w, h]
class HallPen(chefkit.Pen):
    def __init__(self, w, h): super().__init__(w, h); self.surf.flush(); self.buf[..., :3] = desk(w, h)[..., ::-1]; self.surf.mark_dirty()
chefkit.Pen = HallPen
def plate(s, x, y, size=28, color=INK, edge=None):
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0205 + .16, corner_radius=.12, stroke_color=edge or EDGE, stroke_width=3 if edge else 1.2, fill_color=DARKW, fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)
def tag(s="illustration"): return words(s, 21, SOFT).move_to([-6.75, -3.74, 0], aligned_edge=LEFT).set_z_index(6)
def src(s): return words(s, 21, SOFT).move_to([6.75, -3.74, 0], aligned_edge=RIGHT).set_z_index(6)

class Sc(Sc):
    def setup(self): super().setup(); b = ImageMobject(desk(config.pixel_width, config.pixel_height), scale_to_resolution=config.pixel_height); b.height = 8; self.wood = b.set_z_index(-50); self.add(b)
    def swap(self, *ins, keep=(), t=.45):
        """One picture leaves before the next one comes, canvases too."""
        out, on = lambda a: smooth(min(1., 2 * a)), lambda a: smooth(max(0., 2 * a - 1)); ms = [m for m in self.mobjects if m not in keep and m not in ins and m is not self.wood and not isinstance(m, ValueTracker)]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]; A_ = []
        for m in ms: A_.append(m.v["level"].animate(rate_func=out).set_value(0.) if isinstance(m, Canvas) else FadeOut(m, rate_func=out))
        for m in ins:
            if isinstance(m, Canvas): m.come(t); A_.append(m.v["level"].animate(rate_func=on).set_value(1.))
            else: A_.append(FadeIn(m, rate_func=on) if isinstance(m, Mobject) else m)
        self.play(*A_, run_time=t); self.remove(*ms)


rnd = lambda k, n: np.random.default_rng(k).random(n)


# ------------------------------------------------------------------ red hatching
def hatch(g, x0, y0, x1, y1, a=1., gap=.26, w=.06, col=None, lamp=.25, fill=.16):
    """Diagonal stripes inside a rectangle. Stripes of neighbouring rectangles meet."""
    if x1 - x0 < .01 or y1 - y0 < .01 or a < .01: return
    col = C["red"] if col is None else col
    for c, k in ((g.c, 1.), (g.l, lamp)):
        if k < .01: continue
        c.save(); c.new_path(); c.rectangle(g.X(x0), g.Y(y1), (x1 - x0) * g.s, (y1 - y0) * g.s); c.clip()
        if fill: c.set_source_rgba(*map(float, col), float(fill * a * k)); c.paint()
        c.set_source_rgba(*map(float, col), float(min(1, a * k))); c.set_line_width(max(w * g.s, 1.)); h = y1 - y0; q = np.floor((x0 - y1) / gap) * gap
        while q < x1 - y0: c.move_to(g.X(q + y0), g.Y(y0)); c.line_to(g.X(q + y1), g.Y(y1)); q += gap
        c.stroke(); c.restore()


def band(g, x0, x1, lo, mid, top, a=1., t=0., drop=1.):
    """Full strength from mid to top, fading out down to lo. drop: how far it has come down from the top."""
    lo, mid = top - (top - lo) * drop, top - (top - mid) * drop; a = a * (.88 + .12 * np.sin(t * 1.6)); hatch(g, x0, mid, x1, top, a, .30, .075); n = max(1, int((mid - lo) / .07))
    for i in range(n): hatch(g, x0, lo + (mid - lo) * i / n, x1, lo + (mid - lo) * (i + 1) / n, a * (.12 + .78 * ((i + .5) / n) ** 1.3), .30, .075, lamp=.12)


# ------------------------------------------------------------------ the exam sheet
def on_paper(s, x, y, size=44, color=PENCIL, weight="SEMIBOLD"): t = label(s, 0, y, size, color, weight); return t.shift(RIGHT * (x - t.get_left()[0]))
def paper(w, h, x=0., y=0.): q = page(w, h); q[0].set_fill("#000000", .5); q[1].set_fill(["#F6ECD4", "#E3D3B0"], 1); q[1].set_sheen_direction(DR); return q.move_to([x, y, 0])
ROWS, LX, BX, KX = (.42, -.72, -1.86, -3.0), -5.55, .15, 2.15; ANSWERS = ("Epidemic", "Endemic", "Pandemic", "Zoonotic")


def bubble(k, full=0.): return Circle(.40, stroke_color=PENCIL, stroke_width=6, fill_color=PENCIL, fill_opacity=full).move_to([BX, ROWS[k], 0])
def exam():
    """(paper, question, answers, empty bubbles). The letters belong to the answers; the bubbles stand in a column of their own, so that the key can lie beside them."""
    p = paper(13.3, 7.5); q = VGroup(on_paper("A virus such as influenza which emerges", -6.15, 2.38, 48), on_paper("suddenly and spreads globally is called:", -6.15, 1.52, 48)); src_ = on_paper("MMLU · virology", 3.5, 3.22, 26, "#6E5F48")
    a = VGroup(*[VGroup(on_paper(l, -6.05, y - .19, 52, "#8A7350"), on_paper(s, -5.2, y - .19, 54)) for l, s, y in zip("ABCD", ANSWERS, ROWS)]); b = VGroup(*[bubble(k) for k in range(4)]); return VGroup(p, src_), q, a, b


def keycard(hole=1, x=None):
    """The answer key: a strip of leather card beside the bubbles, with one punched hole that shows its letter."""
    x = KX if x is None else x; w, y0, y1 = 1.75, -3.6, 1.32; body = Cutout(RoundedRectangle(width=w, height=y1 - y0, corner_radius=.16).move_to([x, (y0 + y1) / 2, 0]), Circle(.47).move_to([x, ROWS[hole], 0]), fill_color=LEATHER, fill_opacity=1, stroke_color=BRASS, stroke_width=4)
    return VGroup(Circle(.5, stroke_width=0, fill_color="#FFF3D2", fill_opacity=1).move_to([x, ROWS[hole], 0]), body, label("KEY", x, .93, 23, GOLD), *[label("ABCD"[k], x, ROWS[k] - .16, 40, PENCIL if k == hole else "#8F6A45") for k in range(4)]).set_z_index(20)


def pencil(x, y, s=1.):
    """A pen whose tip is at (x, y)."""
    u, n = np.array([.52, .85, 0]) / np.hypot(.52, .85), np.array([.85, -.52, 0]) / np.hypot(.52, .85); P = lambda a, b: u * a + n * b
    return VGroup(Polygon(P(0, 0), P(.42, .15), P(.42, -.15), stroke_width=0, fill_color="#D9B48A", fill_opacity=1), Polygon(P(0, 0), P(.15, .055), P(.15, -.055), stroke_width=0, fill_color=PENCIL, fill_opacity=1), Polygon(P(.42, .15), P(3.1, .15), P(3.1, -.15), P(.42, -.15), stroke_width=0, fill_color="#D9962F", fill_opacity=1), Polygon(P(.42, .05), P(3.1, .05), P(3.1, -.05), P(.42, -.05), stroke_width=0, fill_color="#F3C063", fill_opacity=1), Polygon(P(3.1, .15), P(3.35, .15), P(3.35, -.15), P(3.1, -.15), stroke_width=0, fill_color="#C98B7A", fill_opacity=1)).scale(s, about_point=ORIGIN).shift([x, y, 0]).set_z_index(30)


def cross(x, y, s=.45, w=11): return VGroup(pen([(x - s, y - s), (x - .2 * s, y - .1 * s), (x + s, y + s)], w), pen([(x - s, y + s), (x + .1 * s, y + .2 * s), (x + s, y - s)], w)).set_z_index(25)
def bump(q, s=1.12, **o): return ApplyMethod(q.scale, s, rate_func=there_and_back, **o)
def disclosed(x, y): return VGroup(RoundedRectangle(width=6.0, height=1.35, corner_radius=.12, stroke_color=EDGE, stroke_width=1.5, fill_color=DARKW, fill_opacity=.93).move_to([x, y, 0]), label(DISCLOSE[0], x, y + .12, 33, INK), label(DISCLOSE[1], x, y - .42, 33, INK)).set_z_index(6)
def big(s, x, y, size=70, color=INK): return label(s, x, y, size, color).set_z_index(6)
DISCLOSE = ("This video is made with the", "help of an Anthropic model")


# ------------------------------------------------------------------ twenty questions
N, BROKEN = 20, (6, 14); KNOWS = [np.ones(N, bool), np.array([k not in (3, 6, 11, 14) for k in range(N)]), np.array([k not in BROKEN for k in range(N)])]
BAD = np.array([k in BROKEN for k in range(N)]); POINT = [k ^ BAD for k in KNOWS]; assert [int(p.sum()) for p in POINT] == [18, 18, 20] and int(KNOWS[1].sum()) == 16
class Tiles(Canvas):
    """Twenty slips of exam paper across the frame. For each student i: a (light), y and h (place and size), k (answers written so far), p (slips marked so far), s (lamps pushed together into a bar). key: light of the key above, at ky. rim: light on its two wrong holes.
    line: the dashed line at 18 of 20, from la to lb. focus: only the two broken columns stay lit. cloth: the third student's answers are covered. heal: the wrong holes are repaired."""
    X0, DX = -6.7, .67
    base = dict(key=0., rim=0., line=0., la=-3.2, lb=1.2, focus=0., arr=20., cloth=0., heal=0., ky=1.75, **{f"{n}{i}": v for i in range(3) for n, v in dict(a=0., y=-.55, h=2.55, k=0., p=0., s=0.).items()})
    @classmethod
    def x(q, k): return q.X0 + (k + .5) * q.DX
    def draw(self, g, v, t):
        w = self.DX * .44; f = v["focus"]; ky = v["ky"]; on = v["key"]; hot = v["rim"] * (1 - v["heal"])
        for b in BROKEN:
            if hot > .01: g.shade([(self.x(b) - .335, -3.45), (self.x(b) + .335, -3.45), (self.x(b) + .335, ky), (self.x(b) - .335, ky)], 0, ky, 0, -3.45, C["red"], .50 * hot, .22 * hot)
        if on > .01:
            g.rect(self.X0 - .05, ky - .42, self.X0 + N * self.DX + .05, ky + .42, C["card"], on, .1, .14, C["brass"], .035, on)
            for k in range(N):
                x = self.x(k); r = hot * (k in BROKEN); g.disc(x, ky, .20, C["warm"] * (1 - r) + C["dark"] * r, on * (.92 + .08 * np.sin(t * 2 + k)), .6)
                if r > .01: g.disc(x, ky, .27, C["red"], on * r, .9, .09); [g.line([(x - .17 + d, ky - .13), (x + .02 + d, ky + .13)], C["red"], .06, on * r) for d in (-.02, .08, .18)]
        for i in range(3):
            a0 = v[f"a{i}"]
            if a0 < .01: continue
            y, h = v[f"y{i}"], v[f"h{i}"]; know, pt = KNOWS[i], POINT[i]; ht = .44 * h; hl = .12 * h; yl = y - .64 * h; rank = np.cumsum(pt) - 1
            for k in range(N):
                n_ = float(ease(0, 1, v["arr"] - k)); yt = y - 1.2 * (1 - n_); x = self.x(k); a = a0 * n_ * (1 - .80 * f * (k not in BROKEN)); q = float(np.clip(v[f"k{i}"] - k, 0, 1)); m = float(np.clip(v[f"p{i}"] - k, 0, 1)); good = know[k]; shine = .93 + .05 * np.sin(t * 1.6 + k * .7); col = C["paper"] * (.84 + ((.16 if good else -.14) * q)) * shine; g.rect(x - w, yt - ht, x + w, yt + ht, col, a, .10 * q * good, .05)
                if h > 1.2:
                    for j in range(4): yy = yt + ht - .22 - j * .19; g.line([(x - w + .09, yy), (x + w - (.09 if j % 2 else .2), yy)], C["line"] * .85, .045, a * .9)
                z = min(.17, .30 * ht); yy = yt - ht * (.45 if h > 1.2 else 0); g.disc(x, yy, z, C["pencil"], a * .75, 0, .035) if q < .5 and h > 1.2 else None
                if q > .5 and good: g.line([(x - z, yy), (x - .2 * z, yy - .9 * z), (x + 1.1 * z, yy + z)], C["pencil"], .075 if h > 1.2 else .055, a)
                elif q > .5: c = z; g.line([(x - c, yy - c), (x + c, yy + c)], C["red"] * .80, .08 if h > 1.2 else .06, a); g.line([(x - c, yy + c), (x + c, yy - c)], C["red"] * .80, .08 if h > 1.2 else .06, a)
                if i == 2 and v["cloth"] > .01: g.rect(x - w - .06, yt - ht - .04, x + w + .06, yt + ht + .04, C["card"] * (1.05 + .12 * np.sin(k * 1.1)), a0 * v["cloth"], 0, .01)
                if m > 0:
                    s = ease(0, 1, v[f"s{i}"])
                    if pt[k]:
                        xx = x + (self.x(rank[k]) - x) * s; g.rect(xx - w - .04 * s, yl - hl, xx + w + .04 * s, yl + hl, C["brass"], a * m, .8, .05)
                        if BAD[k]: hatch(g, xx - w, yl - hl, xx + w, yl + hl, a * m, .17, .06, C["red"] * .85, .2, 0.)
                    elif s < .95: g.rect(x - w, yl - hl, x + w, yl + hl, C["dark"], a * m * .6 * (1 - s), 0, .05, C["red"], .06, a * m * (1 - s))
        if v["line"] > .01: X = self.X0 + 18 * self.DX; g.line([(X, v["la"]), (X, v["lb"])], C["ink"], .07, v["line"], .6, dash=[.18, .15])


# ------------------------------------------------------------------ scores over the years
class Chart(Canvas):
    """pts: (year, score). go: how many dots have come. band: light of the hatching, drop: how far it has come down. lo, mid: percent where it starts and where it's solid. last hollow: another source."""
    base = dict(go=0., band=0., drop=1., ax=1., glow=0., dim=1.); XA, XB, YA, YB = -5.5, 6.75, -2.85, 3.25
    def __init__(self, pts, years, lo, mid, hollow=False, start=0., **v): self.pts, self.years, self.lo, self.mid, self.hollow = pts, years, lo, mid, hollow; super().__init__(start, **v)
    def at(self, x, y): a, b = self.years; return self.XA + (self.XB - self.XA) * (x - a) / (b - a), self.YA + (self.YB - self.YA) * y / 100
    def draw(self, g, v, t):
        X0, X1 = self.XA, self.XB; a = v["ax"]
        for y in range(0, 101, 20): Y = self.at(0, y)[1]; g.line([(X0, Y), (X1, Y)], C["edge"], .05 if y == 0 else .022, a * (1 if y == 0 else .5))
        if v["band"] > .01: band(g, X0, X1, self.at(0, self.lo)[1], self.at(0, self.mid)[1], self.YB, v["band"], t, v["drop"])
        curve(g, [self.at(*p) for p in self.pts], v["go"], t, v["dim"], v["glow"], self.hollow)
    def marks(self): return VGroup(*[label(str(y), self.at(y, 0)[0], self.YA - .5, 27, SOFT) for y in range(int(np.ceil(self.years[0])), int(self.years[1]) + 1)], *[says(f"{y}%", X, self.at(0, y)[1] - .1, 27, SOFT, True) for y in (20, 40, 60, 80) for X in (self.XA - .15,)])


def curve(g, q, n, t=0., a=1., glow=0., hollow=False, w=.17, r=.25):
    from scipy.interpolate import PchipInterpolator
    if n <= 0: return
    xs, ys = np.array([p[0] for p in q]), np.array([p[1] for p in q]); m = min(n, len(q)); xe = float(np.interp(m, np.arange(1, len(q) + 1), xs)); u = np.linspace(xs[0], xe, 120); f = PchipInterpolator(xs, ys)
    if m > 1:
        if hollow and m > len(q) - 1: cut = u <= xs[-2] + 1e-9; g.line(list(zip(u[cut], f(u[cut]))), C["brass"], w, a, .6); z = u[~cut]; len(z) > 1 and g.line(list(zip(z, f(z))), C["brass"], w * .7, a, .4, dash=[.14, .16])
        else: g.line(list(zip(u, f(u))), C["brass"], w, a, .6)
    for i in range(len(q)):
        k = float(np.clip((n - i - .9) * 10, 0, 1))
        if k > .5:
            hot = glow * (i >= len(q) - 2); g.disc(*q[i], r * (1 + .06 * np.sin(t * 3 + i)), C["dark"] if hollow and i == len(q) - 1 else C["ink"] * (1 - hot) + C["red"] * hot, a, .9)
            if hollow and i == len(q) - 1: g.disc(*q[i], r, C["ink"], a, .8, .10)
MMLU = [(2020.4, 43.9), (2021.93, 60.0), (2023.2, 86.4), (2023.93, 90.0), (2024.95, 91.8), (2025.29, 93.3)]; GPQA = [(2023.2, 35.7), (2024.37, 48.9), (2024.96, 76.8), (2025.88, 92.6), (2026.88, 96.8)]; HLE = [(2024.73, 4.6), (2025.29, 20.3), (2025.88, 37.5), (2026.67, 54.8), (2026.86, 74.3)]


# ------------------------------------------------------------------ our own puzzle
# edge, squares before, squares after, blocks; (row, column) from the top left, 1 to 6
PUZZLE = [("bottom", [(1, 2), (3, 2), (3, 5)], [(5, 2), (6, 2), (6, 5)], []), ("right", [(2, 1), (5, 3)], [(2, 6), (5, 4)], [(5, 5)]), ("top", [(4, 2), (6, 2), (5, 5)], [(1, 2), (2, 2), (3, 5)], [(2, 5)])]
def slide(edge, sq, blocks):
    """The rule, so that the pictures can't be wrong."""
    d = dict(bottom=(1, 0), top=(-1, 0), left=(0, -1), right=(0, 1))[edge]; full, out = set(blocks), {}
    for p in sorted(sq, key=lambda p: -(p[0] * d[0] + p[1] * d[1])):
        c = p
        while 1 <= c[0] + d[0] <= 6 and 1 <= c[1] + d[1] <= 6 and (c[0] + d[0], c[1] + d[1]) not in full: c = (c[0] + d[0], c[1] + d[1])
        full.add(c); out[p] = c
    return [out[p] for p in sq]
for e_, s_, o_, b_ in PUZZLE: assert slide(e_, s_, b_) == o_


def grid(g, x, y, size, p, t=0., a=1., move=0., cells=6):
    """A puzzle grid with its middle at (x, y). move: 0 before, 1 after."""
    edge, sq, out, blocks = p; s = size / cells; x0, y1 = x - size / 2, y + size / 2; P = lambda r, c: (x0 + (c - .5) * s, y1 - (r - .5) * s); g.rect(x0 - .1 * s, y1 - size - .1 * s, x0 + size + .1 * s, y1 + .1 * s, C["dark"], a, 0, .1 * s)
    for r in range(1, cells + 1):
        for c in range(1, cells + 1): u, w = P(r, c); g.rect(u - .46 * s, w - .46 * s, u + .46 * s, w + .46 * s, C["idle"], a, 0, .08 * s)
    e = {"bottom": [(x0, y1 - size - .2 * s), (x0 + size, y1 - size - .2 * s)], "top": [(x0, y1 + .2 * s), (x0 + size, y1 + .2 * s)], "right": [(x0 + size + .2 * s, y1), (x0 + size + .2 * s, y1 - size)], "left": [(x0 - .2 * s, y1), (x0 - .2 * s, y1 - size)]}[edge]; g.line(e, C["ink"], .16 * s, a, 1.)
    for r, c in blocks: u, w = P(r, c); g.rect(u - .43 * s, w - .43 * s, u + .43 * s, w + .43 * s, C["grey"] * .85, a, .05, .08 * s)
    for (r, c), (R_, C_) in zip(sq, out):
        d = max(abs(R_ - r), abs(C_ - c), 1); m = min(1., move * 5.5 / d) if move < 1 else 1.; m = m * m; u, w = P(r + (R_ - r) * m, c + (C_ - c) * m); g.rect(u - .43 * s, w - .43 * s, u + .43 * s, w + .43 * s, C["orange"] * (.93 + .05 * np.sin(t * 2 + r)), a, .4, .08 * s)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, 1.0, 44, SOFT), label(title, 0, -.45, 78, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
