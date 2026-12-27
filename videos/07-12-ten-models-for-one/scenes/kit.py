"""Pieces shared by the scenes of 7.12. Words, plates and bars come from 6.2 (L), the towers from 6.1 (K1). The cloth itself is in cloth.py.

    Cloth      the sheet across the whole frame. p0, p1, ...: heights of its peaks; b0, b1, ...: a hand of light at each; .tip(i) is where a peak ends on the screen
    swatch     a small sheet of its own, for the ring
    RING       ten places round the middle, for towers and for sheets
    icon       the stations of the lessons: page, judge, balance, calculator, seat, loop, tools
"""
import importlib.util, json, pathlib, sys
ROOT_ = pathlib.Path(__file__).resolve().parents[3]
FROM = dict(L="06-02-the-leash", K1="06-01-which-answer-is-better", tree="05-04-sample-check-keep")          # spelled out so that cloud.py sends those folders too


def borrow(name, folder, file="kit"):
    """Another video's kit under a name of its own. Its data stay at home, and we don't need them: a missing file reads as {}."""
    was = pathlib.Path.read_text; pathlib.Path.read_text = lambda self, *a, **k: was(self, *a, **k) if self.exists() else "{}"
    try: spec = importlib.util.spec_from_file_location(name, ROOT_ / "videos" / folder / "scenes" / f"{file}.py"); m = importlib.util.module_from_spec(spec); sys.modules[name] = m; spec.loader.exec_module(m)
    finally: pathlib.Path.read_text = was
    return m


K1 = borrow("kit_wire", FROM["K1"]); L = borrow("kit_leash", FROM["L"])
from kit_leash import *
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent)]
import cloth as CL
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; HEARD = json.loads((DATA / "word_times.json").read_text()); L.HEARD = HEARD
VoiceScene = L.VoiceScene; tower, person = K1.tower, K1.person; sm = K1.sm; PINK = "#FF9AA3"; WARM = "#FFF3D2"; clip = lambda x, a=0., b=1.: float(np.clip(x, a, b))
def big(s, x, y, size=100, color=INK, z=12): return label(s, x, y - .0052 * size, size, color, "BOLD").set_z_index(z)
def sign(s, x, y, size=44, color=INK, edge=EDGE): return plate(s, x, y, size, color, edge).set_z_index(16)


# ---------------------------------------------------------------- pictures into cairo
def paste(c, a, x, y, w, h, o=1.):
    """a: premultiplied RGBA, its centre at (x, y), w by h units."""
    if o < .01: return
    b = np.ascontiguousarray(a[..., [2, 1, 0, 3]]); s = cairo.ImageSurface.create_for_data(b, cairo.FORMAT_ARGB32, a.shape[1], a.shape[0]); c.save(); c.translate(x - w / 2, y + h / 2); c.scale(w / a.shape[1], -h / a.shape[0]); c.set_source_surface(s, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(o); c.restore()


_by, _bx = np.mgrid[0:300, 0:200]; _by = 1 - (_by + .5) / 300; _bx = np.abs((_bx + .5) / 100 - 1)          # _by: 0 at the cloth, 1 at the top
_ray = np.exp(-(_bx / (.05 + .42 * _by)) ** 2) * (.16 + .44 * (1 - _by) ** 2.2) * np.clip((1 - _by) * 2.5, 0, 1); _ray = _ray + np.random.default_rng(2).uniform(-.5, .5, _ray.shape) / 255 * (_ray > .01)
RAY = np.ascontiguousarray(np.clip(np.stack([_ray * q * 255 for q in (*rgb(WARM), 1.)], -1) + .5, 0, 255).astype(np.uint8))
def beam(c, x, y, a=1., wide=.85, top=4.2):
    """A hand of light: it comes from above and holds the cloth at (x, y)."""
    if a < .01: return
    top = max(top, y + .3); paste(c, RAY, x, (top + y) / 2, 4.0 * wide, top - y, a); glow(c, x, y, 1.05 * wide, WARM, .8 * a); disc(c, x, y, .085, "#FFFFFF", a)


BIGCAM = dict(up=4.75, eye=4.3, f=7.6, near=2.75, zero=3.55, far=15.5)
class Cloth(Painted):
    """spots: (u, v, width) of each peak. lift 0..1 pulls the sheet away. folds: how creased it is. bright: its light. under(self, c, v): painted below it, extra: above it."""
    def __init__(self, spots, heights=None, z=-5, extra=None, under=None, cam=None, seed=0., **v):
        self.spots, self.extra, self.under, self.cam, self.seed = spots, extra, under, BIGCAM | (cam or {}), seed; h = heights or [0.] * len(spots)
        super().__init__(Cloth.paint, z=z, **(dict(a=1., folds=1., lift=0., bright=1., crumple=0.) | {f"p{i}": x for i, x in enumerate(h)} | {f"b{i}": 0. for i in range(len(spots))} | v))
    def peaks(self): return [(a, b, self[f"p{i}"], s) for i, (a, b, s) in enumerate(self.spots)]
    def tip(self, i, d=0.):
        a, b, _ = self.spots[i]; h = float(CL.shape(np.array([[a]], np.float32), np.array([[b]], np.float32), self.peaks(), 0., self["folds"], self.seed)[0, 0]); x, y = CL.spot(a, b, h, self.cam); return np.array([x, y + d, 0.])
    def follow(self, m, i, d=.62): m.move_to(self.tip(i, d)); m.add_updater(lambda q: q.move_to(self.tip(i, d))); return m
    def pin(self, s, i, x, y, size=42):
        """A name that stays where it is, with a thin line down to its peak."""
        g = sign(s, x, y, size); low = y - g.height / 2; q = Line([x, low, 0], self.tip(i), stroke_width=3, color=INK).set_z_index(11); q.add_updater(lambda m: m.put_start_and_end_on(np.array([x, low, 0.]), self.tip(i, .06))); return VGroup(q, g)
    def paint(self, c, v):
        if self.under: self.under(self, c, v)
        if v["a"] > .01:
            glows = [(a, b, v[f"b{i}"], 1.3 * s) for i, (a, b, s) in enumerate(self.spots) if v[f"b{i}"] > .01]
            im = CL.weave(self.W, self.H, self.peaks(), self.time, v["folds"], self.seed, lift=v["lift"], glowat=glows, bright=v["bright"], cam=self.cam, crumple=v["crumple"]); paste(c, im, 0, 0, 14.222, 8, v["a"])
            for i in range(len(self.spots)):
                if v[f"b{i}"] > .01: x, y, _ = self.tip(i); beam(c, x, y, v[f"b{i}"] * v["a"], 1.4 * self.spots[i][2])
        if self.extra: self.extra(self, c, v)


SMALL = dict(near=6.2, far=10.4, eye=4.4, f=7.6, up=4.35)
def swatch(m, c, x, y, w, peaks, seed=0., a=1., bright=1., folds=.8, t=None, crumple=0., glows=()):
    """A sheet of its own, w units wide, with its own four edges. Places on it run from -2 to 2 and from .3 to 3.7."""
    if a < .01 or w < .1: return
    h = w * .72; W = max(24, int(w * m.px)); H = max(18, int(h * m.px)); im = CL.weave(W, H, peaks, m.time if t is None else t, folds, seed, patch=(-2.05, 2.05, .15, 3.85), cam=SMALL, half=2.75, bright=bright, crumple=crumple, glowat=glows, rows=1.6); paste(c, im, x, y, w, w * H / W, a)
def on_swatch(x, y, w, u, v, h): p, q = CL.spot(u, v, h, SMALL); return x + p * w / 5.5, y + q * w / 5.5


RING = [(-4.95, 2.45), (-1.70, 2.75), (1.70, 2.75), (4.95, 2.45), (5.75, .05), (4.95, -2.15), (1.70, -2.42), (-1.70, -2.42), (-4.95, -2.15), (-5.75, .05)]
SUBJECTS = ["maths", "programs", "science", "tools", "search", "instructions", "chat", "safety", "languages", "facts"]


# ---------------------------------------------------------------- the stations
def page(c, x, y, h, a=1., n=5, marks=0., glowing=.35, dim=0.):
    """A lit page. marks 0..1: a red pen marks every word."""
    if a < .01: return
    w = h * .76; glow(c, x, y, h * 1.05, WARM, glowing * a); box(c, x, y, w, h, .04 * h, rgb(PAPER) * (1 - .5 * dim), a); r = np.random.default_rng(n); k = 0; rows = n
    for i in range(rows):
        X = x - w * .39; Y = y + h * (.36 - .72 * i / max(rows - 1, 1))
        while X < x + w * (.36 if i < rows - 1 else .05):
            q = min(w * r.uniform(.10, .24), x + w * .39 - X); stroke(c, [(X + .02 * h, Y), (X + q, Y)], .034 * h, "#7E7866", a); k += 1
            if marks * rows * 5 > k: stroke(c, [(X + .02 * h, Y - .055 * h), (X + .45 * q, Y - .035 * h), (X + q, Y - .06 * h)], .017 * h, "#C4202F", a)
            X += q + w * .055
def balance(c, x, y, h, tilt=.28, a=1.):
    if a < .01: return
    glow(c, x, y, h * .95, INK, .16 * a); w = h * .46; dy = np.sin(tilt) * w; T = y + .36 * h; stroke(c, [(x, y - .42 * h), (x, T)], .05 * h, SOFT, a); stroke(c, [(x - .24 * h, y - .43 * h), (x + .24 * h, y - .43 * h)], .07 * h, SOFT, a); stroke(c, [(x - w, T - dy), (x + w, T + dy)], .05 * h, INK, a); disc(c, x, T, .05 * h, GOLD, a)
    for s in (-1, 1):
        X, Y = x + s * w, T + s * dy; B = Y - .40 * h; stroke(c, [(X - .19 * h, B), (X, Y), (X + .19 * h, B)], .018 * h, SOFT, a); ink(c, INK, a); c.move_to(X - .23 * h, B); c.curve_to(X - .16 * h, B - .16 * h, X + .16 * h, B - .16 * h, X + .23 * h, B); c.close_path(); c.fill(); box(c, X, B + .10 * h, .17 * h, .19 * h, .02 * h, PAPER, a); [stroke(c, [(X - .05 * h, B + (.06 + .04 * q) * h), (X + .05 * h, B + (.06 + .04 * q) * h)], .013 * h, "#7E7866", a) for q in range(3)]
def kart(c, x, y, h, a=1., t=0., teacher="#FFE680", ghost=1.):
    """The student drives, a teacher sits beside it."""
    if a < .01: return
    glow(c, x, y, h * 1.05, INK, .14 * a); s = h / 2.4; disc(c, x - .38 * s, y + .62 * s, .30 * s, INK, a); box(c, x - .38 * s, y + .12 * s, .62 * s, .7 * s, .2 * s, INK, a); disc(c, x + .48 * s, y + .62 * s, .30 * s, teacher, a * ghost); box(c, x + .48 * s, y + .12 * s, .62 * s, .7 * s, .2 * s, teacher, a * ghost)
    box(c, x, y - .28 * s, 2.7 * s, .72 * s, .26 * s, "#4A5470", a, SOFT, .05 * s); box(c, x, y - .14 * s, 2.2 * s, .12 * s, .05 * s, "#2B3247", a); glow(c, x - 1.15 * s, y - .25 * s, .5 * s, WARM, .9 * a); glow(c, x + 1.15 * s, y - .25 * s, .5 * s, WARM, .9 * a); [disc(c, x + q * 1.12 * s, y - .25 * s, .13 * s, "#FFFFFF", a) for q in (-1, 1)]; [box(c, x + q * .98 * s, y - .78 * s, .42 * s, .46 * s, .1 * s, "#0B0D13", a, SOFT, .03 * s) for q in (-1, 1)]
def loop(c, x, y, h, a=1., t=0.):
    if a < .01: return
    r = .36 * h; glow(c, x, y, h * .95, INK, .16 * a)
    for q in (0, np.pi): z = np.linspace(q + .35 - t, q + np.pi - .25 - t, 30); P_ = [(x + r * np.cos(-k), y + r * np.sin(-k)) for k in z]; stroke(c, P_[:-3], .085 * h, INK, a); d = np.subtract(P_[-1], P_[-6]); arrow(c, np.array(P_[-1]) - d * .5, np.array(P_[-1]) + d * .9, .085 * h, INK, a, .24 * h)
def wrench(c, x, y, h, a=1.):
    if a < .01: return
    glow(c, x, y, h * .95, INK, .16 * a); c.save(); c.translate(x, y); c.rotate(-.75); stroke(c, [(0, -.34 * h), (0, .20 * h)], .13 * h, SOFT, a); ink(c, INK, a); c.set_line_width(.11 * h); c.new_sub_path(); c.arc(0, .32 * h, .14 * h, np.pi * .5 + .75, np.pi * 2.5 - .75); c.stroke(); disc(c, 0, -.36 * h, .11 * h, INK, a); disc(c, 0, -.36 * h, .05 * h, "#2A3042", a); c.restore()
def bubble(c, x, y, w, h, a=1., color="#C9CFDC", n=2):
    box(c, x, y, w, h, .3 * h, color, a); ink(c, color, a); c.move_to(x - .25 * w, y - .42 * h); c.line_to(x - .34 * w, y - .78 * h); c.line_to(x - .02 * w, y - .42 * h); c.close_path(); a > .01 and c.fill(); c.new_path(); [stroke(c, [(x - .33 * w, y + (.16 - .32 * k) * h), (x + (.33 - .2 * k) * w, y + (.16 - .32 * k) * h)], .09 * h, "#6B7488", a) for k in range(n) if a > .01]
def icon(m, c, kind, x, y, h, a=1.):
    t = m.time
    if a < .01: return
    if kind == "page": page(c, x, y, h * .95, a)
    elif kind == "judge": judge(c, x, y, h * .95, t, .8, a)
    elif kind == "balance": balance(c, x, y, h, .22 + .08 * np.sin(1.4 * t), a)
    elif kind == "calculator": K1.calculator(c, x, y, h * .95, .75 + .25 * np.sin(2 * t), a)
    elif kind == "seat": kart(c, x, y, h, a, t)
    elif kind == "loop": loop(c, x, y, h, a, .5 * t)
    elif kind == "tools": wrench(c, x, y, h, a)


def rail(c, x0, x1, y, a=1., ties=True):
    if ties: [stroke(c, [(x, y - .16), (x, y + .16)], .05, EDGE, .8 * a) for x in np.arange(x0, x1, .42)]
    for d in (-.09, .09): stroke(c, [(x0, y + d), (x1, y + d)], .045, SOFT, .9 * a)


# ---------------------------------------------------------------- columns
def tally(B, k, x, size, color=BG, base=-2.55, H=5.0, off=1.05):
    """The number on a column. It appears once the column is tall enough to carry it."""
    m = live(lambda: f"{100 * B[k]:.0f}%", x, lambda: base + H * B[k] - off, size, color, "BOLD", PCT).set_z_index(14); f = lambda q: q.set_fill(opacity=clip((B[k] - .26) / .10)); m.add_updater(f); f(m); return m
def columns(c, items, base, H, w, a=1., grid=True):
    """items: (x, share, colour, outline). An outline is where 100 would be."""
    stroke(c, [(-6.7, base), (6.7, base)], .04, EDGE, a)
    for x, q, col, o in items: bar(c, x, base, w, H * q, col, a); outline(c, x, base, w, H, o * a)
