"""Pieces shared by the scenes of 10.7. The painted frames (Canvas, Pen) are 4.4's, the suitcase and the packer are 1.7's.

    Pic          a small table of numbers shown as cells: a drawing, the carpet of 64 x 256, a wall of drawings. It moves, fades and turns into another table
    Bag          1.7's suitcase with a carpet in its tray instead of lamps
    chips, card  tiles with numbers, and a note with its key (teal) and its value (violet)
    tower        floors with a suitcase or a pile of notes on each.
    slab         one of the three tall tables of the opening
What comes back from a carpet is computed by experiments/brackets.py and read from data/pictures.npz. The towers show real orders of floors where a model is named.
"""
import json, pathlib, re, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, name):
    """Another video's kit, unchanged on disk. It finds our word times; other data files it may want are left out."""
    f = HERE.parents[1] / folder / "scenes" / "kit.py"; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(re.sub(r'json\.loads\(\(DATA / "(?!word_times)\w+\.json"\)\.read_text\(\)\)', "{}", f.read_text()), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "chefkit")
from chefkit import *
from chefkit import HERE as _H
_k = borrow("01-07-the-suitcase-problem", "casekit"); Case, packer, beam, some, strip = _k.Case, _k.packer, _k.beam, _k.some, _k.strip
HERE = pathlib.Path(__file__).resolve().parent
F = np.load(DATA / "pictures.npz"); NUM = json.loads((DATA / "brackets.json").read_text())
ORANGE_, TEAL, TEALTEXT, VIOLET, RED = "#FF9F43", "#1FA59A", "#3CC9BD", "#C39BFF", WRONG
C |= {k: rgb(v) for k, v in dict(orange=ORANGE_, teal=TEAL, tealhi="#4FE0D2", violet=VIOLET, steel="#8A93AA", shell="#39425B", shelllo="#1E2333", tray="#0D0F15").items()}
mix = lambda a, b, u: a + (b - a) * u; rnd = lambda k, n: np.random.default_rng(k).random(n); minus = lambda v: (f"{v:g}").replace("-", "−")


# ------------------------------------------------------------------ tables of numbers as pictures
def signed(z):
    """Violet above zero, teal below, dark at zero."""
    z = np.clip(z, -1, 1)[..., None]; d = rgb("#10131C"); up, lo = rgb("#D9C2FF"), rgb("#35C4B7"); return np.where(z >= 0, d + (up - d) * np.abs(z) ** .8, d + (lo - d) * np.abs(z) ** .8)
def drawing(z):
    """A drawing: -1 dark, 1 light."""
    q = np.clip((z + 1) / 2, 0, 1)[..., None]; d, l = rgb("#0F1219"), rgb("#FFF6E2"); return d + (l - d) * q ** 1.15
def tile16(v): z = v / max(1e-6, np.abs(v).max()); return z.reshape(16, 16)
def framed(z, k=6, edge=.10): a = np.kron(z, np.ones((k, k))); return np.pad(a, 3, constant_values=edge)
def carpet(z): return np.clip(z / (np.percentile(np.abs(z), 98) + 1e-9), -1, 1)
def mosaic(rows, across, k=3, gap=2):
    """Many drawings on one wall, first at the top left."""
    n = len(rows); down = -(-n // across); s = 16 * k + 2 * gap; out = np.full((down * s, across * s), np.nan)
    for i, r in enumerate(rows): y, x = divmod(i, across); out[y * s + gap:y * s + gap + 16 * k, x * s + gap:x * s + gap + 16 * k] = np.kron(tile16(r), np.ones((k, k)))
    return out


class Pic(ImageMobject):
    """Cells of a table. a is how solid it is; mix runs from the table it shows to the one it turns into. NaN cells are see-through."""
    def __init__(self, z, x, y, w, h, paint=drawing, a=1., z_index=4, smooth_=False):
        self.paint, self.A, self.B, self.size, self.last = paint, z, z, (w, h), None; self.v = {k: ValueTracker(float(q)) for k, q in dict(x=x, y=y, w=w, h=h, a=a, mix=0., light=0.).items()}
        super().__init__(np.zeros((*z.shape, 4), np.uint8)); self.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear" if smooth_ else "nearest"]); self.set_z_index(z_index); self.fresh(); self.add_updater(lambda m, dt=0: m.fresh())
    def __getitem__(self, k): return self.v[k].get_value()
    def to(self, **k): return AnimationGroup(*[self.v[a].animate.set_value(b) for a, b in k.items()])
    def set(self, **k): [self.v[a].set_value(b) for a, b in k.items()]; return self.fresh()
    def into(self, z): self.A = self.cells(); self.B = z; self.v["mix"].set_value(0.); return self.v["mix"].animate.set_value(1.)
    def cells(self): q = self["mix"]; return self.A if q == 0 else self.B if q == 1 else self.A * (1 - q) + self.B * q
    def fresh(self):
        s = tuple(round(self[k], 4) for k in self.v) + (id(self.A), id(self.B))
        if s == self.last: return self
        self.last = s; z = self.cells(); see = ~np.isnan(z); c = self.paint(np.nan_to_num(z)); c = c + (1 - c) * self["light"] * .5; out = np.zeros((*z.shape, 4), np.uint8); out[..., :3] = np.clip(c, 0, 1) * 255; out[..., 3] = 255 * see * np.clip(self["a"], 0, 1); self.pixel_array = out
        x, y, w, h = (max(self[k], .001) if k in "wh" else self[k] for k in "xywh"); self.points = np.array([[x - w / 2, y + h / 2, 0], [x + w / 2, y + h / 2, 0], [x - w / 2, y - h / 2, 0], [x + w / 2, y - h / 2, 0]]); return self
    def interpolate_color(self, *a, **k): return self


class S(Sc):
    """4.4's scene, but the old picture leaves first, and Pics fade through their own number."""
    def swap(self, *ins, keep=(), t=.5):
        self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms if not isinstance(m, (Canvas, Pic))]; new = [a for a in ins if isinstance(a, Canvas)]
        if ms: self.play(*[(AnimationGroup() if new else m.gone()) if isinstance(m, Canvas) else m.to(a=0.) if isinstance(m, Pic) else FadeOut(m) for m in ms if not (isinstance(m, Canvas) and new)] or [Wait(.03)], run_time=t * .45)
        if ins: self.play(*[self.enter(a, t) for a in ins], run_time=t * .55)
        self.remove(*ms)
    def enter(self, a, t=.3):
        if isinstance(a, Canvas): return a.come(t)
        if isinstance(a, Pic): ENTER.append(a); a.set(a=0.); return a.to(a=1.)
        return FadeIn(a) if isinstance(a, Mobject) else a
    def show(self, *ms, t=.35): self.play(*[self.enter(m) for m in ms], run_time=t)
    def off(self, *ms, t=.3): self.play(*[m.gone() if isinstance(m, Canvas) else m.to(a=0.) if isinstance(m, Pic) else FadeOut(m) for m in ms], run_time=t); self.remove(*ms)


def tealish(z): q = np.clip(z / 2.2 + .5, 0, 1)[..., None]; return rgb("#10131C") + (C["tealhi"] - rgb("#10131C")) * q
def goldish(z): q = np.clip(np.abs(z) / 1.3, 0, 1)[..., None]; return rgb("#10131C") + (C["gold"] - rgb("#10131C")) * q
def keypic(i, x, y, w=1.3, a=0.): return Pic(np.pad(np.kron(F["labels"][i].reshape(4, 16) * 8, np.ones((5, 5))), 2, constant_values=-3), x, y, w, w * .27, tealish, a=a)


class Wall(Pic):
    """A wall of drawings that fills up: n of them are visible."""
    def __init__(self, rows, across, x, y, w, n=0, **k):
        self.across, self.rows = across, rows; z = mosaic(rows, across); down = -(-len(rows) // across); super().__init__(z, x, y, w, w * z.shape[0] / z.shape[1], **k); self.v["n"] = ValueTracker(float(n)); q = z.shape[0] // down; i, j = np.indices(z.shape); self.nth = (i // q) * across + j // q; self.last = None; self.fresh()
    def cells(self): return np.where(self.nth < self["n"], self.A, np.nan) if "n" in self.v else self.A


def shot(k, i, x, y, s, a=1., **o): return Pic(framed(tile16(F[k][i])), x, y, s, s, a=a, **o)


class Bag:
    """1.7's case, large and open, with a carpet in its tray."""
    def __init__(self, x, y, w, h, table, a=0.): self.case = Case(x, y, [], 1, w, h); self.rug = Pic(carpet(table), x, y + h * .03, w - .42, h * .62, signed, a=a, z_index=3)
    def write(self, table): return self.rug.into(carpet(table))
    def all(self): return [self.case, self.rug]


# ------------------------------------------------------------------ numbers on tiles
def chip_(v, x, y, s=1., color=INK, fill=None, size=None, edge=None):
    c = ManimColor(color); return VGroup(RoundedRectangle(width=s, height=s, corner_radius=.14 * s, stroke_color=edge or color, stroke_width=3, fill_color=fill or interpolate_color(ManimColor("#151924"), c, .16), fill_opacity=1).move_to([x, y, 0]), label(minus(v) if not isinstance(v, str) else v, x, y - (.17 if len(str(v)) < 3 else .13) * s, size or (50 if len(str(v)) < 3 else 38) * s, INK) if v is not None else VGroup())
def chips(vs, x, y, s=1., color=INK, gap=.12, down=False, **k):
    n = len(vs); d = s + gap; return VGroup(*[chip_(v, x + (0 if down else (i - (n - 1) / 2) * d), y - ((i - (n - 1) / 2) * d if down else 0), s, color, **k) for i, v in enumerate(vs)])
def card(name, icon, key, val, x, y, s=1.1, w=8.3, h=2.95):
    """A note: g[0] plate, g[1] name, g[2] key, g[3] value, g[4] small words, and its picture beside it (g.pic)."""
    p = RoundedRectangle(width=w, height=h, corner_radius=.2, stroke_color="#59617A", stroke_width=2.6, fill_color="#171B26", fill_opacity=1).move_to([x, y, 0]); L = x - w / 2; kx, vx = L + 3.95, L + 6.75
    g = VGroup(p, label(name, L + 1.3, y - h / 2 + .22, 38, INK), chips(key, kx, y + .02, s, TEALTEXT), chips(val, vx, y + .02, s, VIOLET), VGroup(label("key", kx, y + .80, 38, TEALTEXT), label("value", vx, y + .80, 38, VIOLET))); g.pic = shot("icons", icon, L + 1.3, y + .28, 1.95, 0.); return g


class Grid(VGroup):
    """The small table: two rows, two columns, large. set(row) changes a row's numbers."""
    def __init__(self, vals, x, y, s=1.5, names=True):
        super().__init__(); self.at, self.s = (x, y), s; self.rows = [self.row(i, v) for i, v in enumerate(vals)]; self.add(*self.rows)
        self.heads = VGroup(label("fuller", x - s * .54, y + s * 1.2 + .12, 38, VIOLET), label("emptier", x + s * .54, y + s * 1.2 + .12, 38, VIOLET), says("bottle", x + s * 1.22, y + s * .54 - .12, 38, TEALTEXT), says("cup", x + s * 1.22, y - s * .54 - .12, 38, TEALTEXT))
        if names: self.add(self.heads)
    def row(self, i, v, color=VIOLET): x, y = self.at; s = self.s; return chips(v, x, y + (.54 if i == 0 else -.54) * s, s, color, gap=.08 * s)
    def change(self, i, v, t=.4, color=VIOLET):
        """Animations that turn row i into v."""
        new = self.row(i, v, color); old = self.rows[i]; self.rows[i] = new; self.remove(old); return [FadeOut(old, scale=.9), FadeIn(new, scale=1.08)], new


# ------------------------------------------------------------------ painters
def slab(g, box, col, t, a=1., seed=0, cells=(26, 5), wave=1.):
    """A tall or wide table with some depth. col: its colour."""
    x0, y0, x1, y1 = box; d = .16
    if a <= .003: return
    g.poly([(x0, y1), (x0 + d, y1 + d), (x1 + d, y1 + d), (x1, y1)], col * .55, a, .0); g.poly([(x1, y0), (x1 + d, y0 + d), (x1 + d, y1 + d), (x1, y1)], col * .38, a, .0); g.rect(x0, y0, x1, y1, C["dark"], a, 0, .02)
    n, m = cells; r = order(n, m); long = np.linspace(0, 1, n)[:, None] if n > m else np.linspace(0, 1, m)[None]; sweep = np.exp(-((long - (t * .22 + seed * .3) % 1.3 + .15) / .09) ** 2) * wave; z = .30 + .55 * r + .12 * np.sin(t * 1.7 + r * 30) + .55 * sweep; g.tiles(col * np.clip(z, 0, 1.25)[..., None], (x0 + .03, y0 + .03, x1 - .03, y1 - .03), .16, a, .10)


def bracket(g, x, y0, y1, left=True, col=None, w=.10, a=1.):
    s = .34 if left else -.34; g.line([(x + s, y1), (x, y1 - .22), (x, y0 + .22), (x + s, y0)], C["gold"] if col is None else col, w, a, .7)


def mini(g, x, y, w, h, t=0., k=0, a=1., gate=0., diff=0., glow=1., vals=None):
    """A small suitcase on a floor: shell, handle, a tray of lamps; a valve and a gold plus-minus if it has them."""
    if a <= .003: return
    g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["shell"], a, .05 * glow, h * .2, C["ink"], max(.018, h * .05), a * .9); g.rect(x - w * .45, y - h * .24, x + w * .45, y + h * .30, C["tray"], a, 0, h * .1); n = max(5, int(w / h / .42)); z = .35 + .6 * rnd(k + 1, n) * (.7 + .3 * np.sin(t * 2 + 9 * rnd(k + 2, n)))
    for i in range(n): g.disc(x + (i - (n - 1) / 2) * w * .84 / n, y + h * .03, min(h * .17, w * .84 / n * .36), C["ink"] * float(z[i] if vals is None else vals[i % len(vals)]), a, .25 * glow)
    if gate > .01: xx = x - w / 2 - h * .42; g.disc(xx, y, h * .27, C["dark"], a * gate); g.disc(xx, y, h * .27, C["ink"], a * gate, .1, h * .07); q = .6 + .5 * np.sin(t * 1.3 + k); g.line([(xx - h * .22 * np.cos(q), y - h * .22 * np.sin(q)), (xx + h * .22 * np.cos(q), y + h * .22 * np.sin(q))], C["ink"], h * .08, a * gate)
    if diff > .01: xx = x + w / 2 + h * .46; e = h * .2; [g.line(p, C["gold"], h * .09, a * diff, .5) for p in ([(xx - e, y + h * .12), (xx + e, y + h * .12)], [(xx, y + h * .12 - e), (xx, y + h * .12 + e)], [(xx - e, y - h * .26), (xx + e, y - h * .26)])]


def pile(g, x0, x1, y, h, t=0., k=0, a=1., upto=1., beam_=0.):
    """Notes side by side: teal key, violet value."""
    if a <= .003: return
    n = max(4, int((x1 - x0) / (h * .62))); m = int(np.ceil(n * upto)); tw = .62 + .22 * rnd(k + 5, n) + .10 * np.sin(t * 2 + 12 * rnd(k + 6, n)); s = (x1 - x0) / n
    for i in range(m): q = 1.25 if beam_ and i == int(n * beam_) else 1.; x = x0 + i * s; g.rect(x + s * .06, y - h * .42, x + s * .46, y + h * .42, C["teal"] * float(tw[i] * q), a, .15 + .5 * (q > 1), h * .06); g.rect(x + s * .52, y - h * .30, x + s * .92, y + h * .30, C["violet"] * float(tw[i] * q), a, .15 + .5 * (q > 1), h * .06)


class Tower(Canvas):
    """Floors from below. full: 1 where a floor keeps notes. pull runs 0 to 1 and swaps the contents for those of `then`, floor by floor from below. gate, diff: what the suitcases have."""
    FLOORS, BOX = 16, (-6.75, -3.55, .15, 3.55); base = dict(pull=0., gate=0., diff=0., gate2=0., diff2=0., beam=0.)
    def __init__(self, full, then=None, **k): self.now_, self.then = np.array(full, float), np.array(full if then is None else then, float); super().__init__(**k)
    def next(self, then, **k):
        """What it shows becomes the start of the next change."""
        self.now_ = self.then; self.v["gate"].set_value(self["gate2"]); self.v["diff"].set_value(self["diff2"]); self.v["pull"].set_value(0.); self.then = np.array(then, float); self.set(**k); return self
    def draw(self, g, v, t):
        x0, y0, x1, y1 = self.BOX; n = len(self.now_); s = (y1 - y0) / n; g.rect(x0 - .06, y0 - .06, x1 + .06, y1 + .06, C["tray"], 1, 0, .1, C["edge"], .03, 1)
        for i in range(n):
            lo = y0 + i * s; y = lo + s / 2; g.rect(x0, lo + .03 * s, x1, lo + .97 * s, C["panel"], 1, 0, .05); u = float(np.clip(v["pull"] * (n + 3) - i, 0, 4) / 4); f = lambda q: (float(np.clip(1 - 2.2 * u, 0, 1)), self.now_[i], v["gate"], v["diff"]) if q == 0 else (float(np.clip(2.2 * u - 1.2, 0, 1)), self.then[i], v["gate2"], v["diff2"])
            for a, notes, gate, diff in (f(0), f(1)):
                if a <= 0: continue
                if notes > .5: pile(g, x0 + .15, x1 - .15, y, s * .74, t, i, a, a, ((t * .23 + i * .37) % 1) if v["beam"] > .5 else 0.)
                else: mini(g, (x0 + x1) / 2, y - (1 - a) * s * .2, 3.1 * (.7 + .3 * a), s * .74, t, i, a, gate, diff)


def bye(scene, t=.3, keep=()): scene.swap(keep=keep, t=t)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 54, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
