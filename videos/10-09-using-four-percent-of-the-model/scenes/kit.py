"""Pieces shared by the scenes of 10.9, on top of 10.1's painters (part10.py) and the Canvas and Pen of 4.4.

    Facade     all experts of Kimi K3: 92 floors x 896 rooms, one array. A word climbs, sixteen rooms light up per floor
    room       2.6's room: a wall of lamps behind two sliding glass doors
    Router     a row of rooms with the router's lists, scores and pours
    HeatMap    48 words x 16 experts from data/heatmap.npz, with the experts' shares above
    slab, board   plain bars; a crowd of people as dots
Blue is only the river and what is poured into it. Gold: a chosen expert. Every label asks the same functions as the pictures.
"""
from part10 import *

HEAT = np.load(DATA / "heatmap.npz"); FIG = json.loads((DATA / "figures.json").read_text()); EXP = json.loads((DATA / "experts.json").read_text()); GREY = "#A7AEBD"
C |= dict(win=rgb("#2A3144"), winhi=rgb("#3B445C"), face=rgb("#1D2230"), rim=rgb("#434B60"), lampgold=rgb("#FFD75E"), door=rgb("#343C50"), tile=rgb("#1B1F2B"))
FLOORS, ROOMS, PICK = 92, 896, 16; ACTIVE, TOTAL = 104.2, 2780.


class Sc(Sc):
    """As in 4.4, but one picture hands over to the next without a dark gap: bye() takes the labels away and leaves the picture lying there until the next one has covered it."""
    under = ()
    def play(self, *a, **k):
        fresh = bool(ENTER); super().play(*a, **k)
        if fresh and self.under: self.remove(*self.under); self.under = ()
    def swap(self, *a, **k): self.remove(*[m for m in self.mobjects if isinstance(m, ValueTracker)]); super().swap(*a, **k); self.under = ()


def bye(scene, t=.3):
    scene.remove(*[m for m in scene.mobjects if isinstance(m, ValueTracker)]); ms = [m for m in scene.mobjects if not isinstance(m, Canvas)]; [m.clear_updaters() for m in ms]; scene.under = tuple(m for m in scene.mobjects if isinstance(m, Canvas))
    if ms: scene.play(*[FadeOut(m) for m in ms], run_time=t); scene.remove(*ms)


_r = np.random.default_rng(9); GRAIN = _r.random((FLOORS, ROOMS)); LATE = _r.exponential(ROOMS / PICK, (FLOORS, ROOMS))      # LATE: how many words have to go by before a room is asked for the first time


def picks(w):
    """Which sixteen rooms word w opens on every floor (random here: an illustration of the count, not of the model's choices)."""
    return np.argsort(np.random.default_rng(100 + int(w)).random((FLOORS, ROOMS)), 1)[:, :PICK]
PICKS = {}
def rooms_of(w):
    w = int(w)
    if w not in PICKS: PICKS[w] = picks(w)
    return PICKS[w]


# ------------------------------------------------------------------ all the rooms of the model
class Facade(Canvas):
    """far: 0 close up, 1 the whole wall. head: how many floors the word has climbed (0 to 92; close up, floors 22 to 42 are in view). word: which word. glow: light of the chosen rooms. many: words that have gone by before.
    river: its light. cy: which height is in the middle when close up. dim: the wall itself."""
    base = dict(far=1., head=0., word=1., glow=1., many=0., river=1., cy=-1.2, dim=1., wide=1.); ZX, ZY = 9., 4.5
    def zoom(self, v): f = 1 - v["far"]; return self.ZX ** f, self.ZY ** f, v["cy"] * f
    def draw(self, g, v, t):
        zx, zy, cy = self.zoom(v); fw, fh = 14.3 / ROOMS, 8. / FLOORS; X = lambda j: (-7.15 + j * fw) * zx; Y = lambda i: (-4. + i * fh - cy) * zy
        j0, j1 = max(0, int((-7.2 / zx + 7.15) / fw)), min(ROOMS, int(np.ceil((7.2 / zx + 7.15) / fw)) + 1); i0, i1 = max(0, int((-4.05 / zy + cy + 4) / fh)), min(FLOORS, int(np.ceil((4.05 / zy + cy + 4) / fh)) + 1)
        gr = GRAIN[i0:i1, j0:j1, None]; col = (C["win"] * (.72 + .5 * gr) + (C["winhi"] - C["win"]) * (gr > .93) * (.5 + .5 * np.sin(t * .9 + gr * 900))) * v["dim"]; on = np.zeros((i1 - i0, j1 - j0))
        if v["many"] > 0: on = np.clip((v["many"] - LATE[i0:i1, j0:j1]) / np.maximum(LATE[i0:i1, j0:j1] * .25, .5), 0, 1) * (.72 + .28 * np.sin(t * 2.2 + gr[..., 0] * 60)); col = col * (1 - on[..., None]) + C["gold"] * .95 * on[..., None]
        b = (X(j0), Y(i0), X(j1), Y(i1)); g.tiles(col[::-1], b, .30 - .26 * min(1, v["many"] / 300), 1.)
        if v["many"] > 0: g.lampgrid(on[::-1], b, C["gold"], .55)
        if v["glow"] > .01 and v["head"] > 0:
            P = rooms_of(round(v["word"])); w, h = max(fw * zx * .37, .020 + .012 * v["far"]), fh * zy * .40
            for i in range(i0, min(i1, int(np.ceil(v["head"])))):
                a = min(1., v["head"] - i) * v["glow"]; new = np.exp(-(v["head"] - i) / 3.5); y = Y(i + .5); c = C["gold"] + (C["hot"] - C["gold"]) * new
                xs = X(P[i] + .5); xs = xs[(xs > -7.3) & (xs < 7.3)]
                if new > .05 and len(xs) and v["river"] > .5: g.line([(xs.min(), y), (xs.max(), y)], C["gold"], .018, .55 * new * a, .2)
                for x in xs: g.rect(x - w * (1 + new), y - h, x + w * (1 + new), y + h, c, a, .55 + .6 * new, .02)
        if v["river"] > .01 and v["head"] > 0: river(g, 0, -4.3, min(4.4, Y(v["head"])), (.30 - .12 * v["far"]) * v["wide"], t, v["river"])


def share_bar(g, x0, x1, y0, y1, on, t, a=1., split=0.):
    """The whole model as a bar with the part that one word uses."""
    q = x0 + (x1 - x0) * ACTIVE / TOTAL; g.rect(x0 - .08, y0 - .08, x1 + .08, y1 + .08, C["dark"], a, 0, .1, C["edge"], .025, a); g.rect(x0, y0, x1, y1, C["win"], a, 0, .04); g.rect(x0, y0, x0 + (q - x0) * on, y1, C["gold"] * (.94 + .06 * np.sin(t * 3)), a, .9, .03)


# ------------------------------------------------------------------ one room
def lamps(g, box, nx, ny, lit, a=1., gain=1., t=0., r=.36):
    """lit: ny x nx from 0 to 1."""
    x0, y0, x1, y1 = box; px, py = (x1 - x0) / nx, (y1 - y0) / ny; R = min(px, py) * r
    for i in range(ny):
        for j in range(nx):
            q = float(lit[i, j]) * gain; x, y = x0 + (j + .5) * px, y1 - (i + .5) * py; g.disc(x, y, R, C["face"] + (C["lampgold"] - C["face"]) * min(q, 1), a, .75 * q)
            if q < .5: g.disc(x, y, R, C["rim"], .8 * a, 0, .015)
            else: g.disc(x, y, R * .45, C["hot"], a * q)


def bendsign(g, x, y, s, col, a=1.): g.line([(x - .5 * s, y - .22 * s), (x, y - .22 * s), (x + .46 * s, y + .34 * s)], col, .10 * s, a, .15)


def room(g, box, nx, ny, lit, open_=1., a=1., t=0., gold=0., bend=True):
    """A sleeping room is a dark glass door with its lamps dimly behind it; the door slides open. bend: no longer used."""
    x0, y0, x1, y1 = box; g.rect(x0, y0, x1, y1, C["dark"], a, 0, .12, C["edge"] + (C["gold"] - C["edge"]) * gold, .035 + .03 * gold, a); lamps(g, (x0 + .08, y0 + .08, x1 - .08, y1 - .08), nx, ny, lit * (.26 + .74 * open_), a, 1., t)
    if gold > .01: g.line([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], C["gold"], .03, .0, .5 * gold * a, True)
    w = (x1 - x0 - .08) / 2 * (1 - open_)
    if w > .02:
        for s, e in ((x0 + .04, 1), (x1 - .04, -1)): u, z = sorted((s, s + e * w)); g.rect(u, y0 + .04, z, y1 - .04, C["door"], .50 * a, 0, .05, C["edge"], .02, a)


def awake(k, ny, nx, share=1 / 6): r = np.random.default_rng(500 + int(k)).random((ny, nx)); return (r < share) * (.65 + .35 * np.random.default_rng(900 + int(k)).random((ny, nx)))
def changing(t, ny, nx, every=1.5, share=1 / 6, k0=0):
    """Lamps for one word after another, with a soft change."""
    k = int(t / every); f = float(ease(0, .25, t / every - k)); return awake(k0 + k - 1, ny, nx, share) * (1 - f) + awake(k0 + k, ny, nx, share) * f


SCORES = np.array([[.35, .52, .88, .20, .41, .71, .15, .30], [.80, .25, .32, .44, .18, .36, .93, .50], [.22, .40, .30, .86, .52, .12, .35, .74], [.45, .90, .15, .33, .69, .50, .24, .20]])


class Router(Canvas):
    """The river runs along eight lists; scores rise; the two best rooms open and pour. n: which word (0, 1, 2...), its fraction is the change from one word to the next. names: nothing."""
    base = dict(n=0., up=0., lists=1.); XS = np.linspace(-5.95, 5.95, 8); W = 1.42
    def scores(self, v): k = int(v["n"]); f = float(ease(.0, 1, v["n"] % 1)); return SCORES[k % 4] * (1 - f) + SCORES[(k + 1) % 4] * f, 1 - np.sin(np.pi * f) if 0 < f < 1 else 1., k + (f > .5)
    def draw(self, g, v, t):
        s, sharp, k = self.scores(v); best = np.argsort(-SCORES[int(k) % 4])[:2]; up = v["up"]; op = np.clip(up * 2 - 1, 0, 1) * sharp; y = -3.0
        for a in (0,): g.line([(-7.3, y), (7.3, y)], C["blue"], .62, 1, .55); g.line([(-7.3, y + .06 * np.sin(t * 2)), (7.3, y - .06 * np.sin(t * 1.6))], C["foam"], .10, .5)
        p = (np.arange(26) / 26 + t * .06) % 1; g.dots(-7.2 + 14.4 * p, y + .2 * np.sin(p * 40), C["foam"], .9, 3.2, .5); lit = changing(t, 6, 5, 1.8, .22)
        for j, x in enumerate(self.XS):
            me = j in best; o = op if me else 0.; room(g, (x - self.W / 2, .55, x + self.W / 2, 3.5), 4, 8, awake(k * 8 + j, 8, 4, .3), o, 1., t, o)
            r = np.random.default_rng(70 + j).random((9, 1, 1)); q = v["lists"]; col = C["grey"] * (.30 + .65 * r); match = .5 + .5 * np.sin(t * 5 - np.arange(9) * .6)[::-1]; g.tiles(col * (1 + .25 * match[:, None, None]), (x - .60, -2.45, x - .24, .10), .14, q); g.rect(x - .64, -2.49, x - .20, .14, C["dark"], 0, 0, .06, C["edge"], .025, q)
            h = 2.45 * s[j] * min(1, up * 2)
            g.rect(x + .02, -2.45, x + .62, .10, C["dark"], 1, 0, .06, C["edge"], .02, .8)
            if h > .03: g.rect(x + .06, -2.42, x + .58, -2.42 + h, (C["gold"] if me and up > .5 else C["pale"] * .75), 1, .5 * (me and up > .5), .04)
            if o > .02: w = .26 * (s[j] / .9) ** 3; xx = x - .08; g.line([(xx, .55), (xx, -2.75)], C["blue"], w * 1.5, o, .7); g.line([(xx, .55), (xx, -2.75)], C["foam"], w * .35, .7 * o); z = (np.arange(8) / 8 + t * .8) % 1; g.dots(np.full(8, xx), .55 - 3.3 * z, C["foam"], o, 3.2, .7)


# ------------------------------------------------------------------ the heat map
STEPS = len(HEAT["loads"]); _k = np.ones(15) / 15; pad = lambda a: np.concatenate([np.repeat(a[:1], 7, 0), a, np.repeat(a[-1:], 7, 0)])
def smooth15(a, cut=300):
    """Average over 15 steps, separately before and after the thermostat comes on."""
    f = lambda b: np.apply_along_axis(lambda z: np.convolve(z, _k, "valid"), 0, pad(b)); return np.concatenate([f(a[:cut]), f(a[cut:])])
LOADS = smooth15(HEAT["loads"].astype(float)); PAGES = HEAT["page"].astype(float); BIAS = HEAT["bias"].astype(float); WIN = int(np.argmax(LOADS[299])); TWO = np.argsort(-LOADS[299])[:2]
at = lambda a, s: a[int(s)] * (1 - s % 1) + a[min(int(s) + 1, len(a) - 1)] * (s % 1)
def now_page(s):
    lo, hi = max(0, int(s) - 2), min(STEPS, int(s) + 4); return PAGES[lo:hi].mean(0) if s > 2 else PAGES[:1].mean(0) * (1 - s / 2) + PAGES[:5].mean(0) * (s / 2)


class HeatMap(Canvas):
    """step: training step (0 to 599, the thermostat comes on at 300). born: rows that are there. hero: the winning expert's column stands out. two, one: zoom in on the two favourites, or on the winner, whose columns widen while the others shrink. arrows: the nudges."""
    base = dict(step=0., born=1., hero=0., arrows=0., bars=1., two=0., one=0.); X0, X1, Y0, Y1, B0, B1 = -5.2, 6.8, -3.35, 1.05, 1.25, 3.45
    def edges(self, v): w = 1 + 6 * v["two"] * np.isin(np.arange(16), TWO) + 9 * v["one"] * (np.arange(16) == WIN); return self.X0 + (self.X1 - self.X0) * np.concatenate([[0], np.cumsum(w) / w.sum()])
    def draw(self, g, v, t):
        s = float(np.clip(v["step"], 0, STEPS - 1)); q = now_page(s); X = self.edges(v); w = np.diff(X); mid = (X[1:] + X[:-1]) / 2; born = np.clip(v["born"] * 48 - np.arange(48), 0, 1)[:, None]; q = q * born; tw = .9 + .1 * np.sin(t * 2.5 + np.arange(48)[:, None] * 1.7 + np.arange(16) * 2.9); h = np.ones(16); h = 1 - .72 * v["hero"] * (np.arange(16) != WIN)
        lit = np.clip(q, 0, 1) ** .8 * tw * h; col = C["dark"] * 1.25 + (C["gold"] - C["dark"] * 1.25) * lit[..., None]; 
        for e in range(16): b = (X[e] + .04 * w[e], self.Y0, X[e + 1] - .04 * w[e], self.Y1); g.tiles(col[:, e:e + 1], b, .10, 1.); g.lampgrid(lit[:, e:e + 1], b, C["gold"], .55)
        if v["bars"] > .01:
            L = at(LOADS, s); u = (self.B1 - self.B0) / .5
            for e in range(16): g.rect(mid[e] - w[e] * .36, self.B0, mid[e] + w[e] * .36, self.B0 + max(.02, L[e] * u * v["bars"]), C["ink"] * (.93 if h[e] > .9 else .45), 1, .25, .04)
            y = self.B0 + u / 16; g.line([(self.X0, y), (self.X1, y)], C["gold"], .025, .85 * v["bars"], .2, dash=[.14, .1])
        if v["arrows"] > .01:
            for e in range(16):
                over = at(LOADS, s)[e] > 1 / 16; x, a = mid[e], v["arrows"] * (.55 + .45 * np.sin(t * 6 + e)); y = self.Y0 + .30 + (.10 if over else -.05) * np.sin(t * 6); d = -1 if over else 1; c = C["red"] if over else C["hot"]; g.poly([(x - .17, y - .10 * d), (x + .17, y - .10 * d), (x, y + .17 * d)], c, a, .6)


def named_map(m):
    return VGroup(label("48 words", -6.12, -1.3, 30, INK), label("16", -6.2, 2.85, 40, INK), label("experts", -6.2, 2.4, 32, INK))


# ------------------------------------------------------------------ small things
def tile_(s, x, y, w=None, h=.74, size=34, gold=False):
    t_ = label(s, x, y - size * .0040, size, INK); w = w or t_.width + .4
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.12, stroke_color=GOLD if gold else INK, stroke_width=3.6 if gold else 2.4, fill_color="#1B1F2B", fill_opacity=1).move_to([x, y, 0]), t_).set_z_index(5)


def tag_right(s="illustration"): return words(s, 18, DIM).move_to([6.75, -3.74, 0], aligned_edge=RIGHT).set_z_index(6)
