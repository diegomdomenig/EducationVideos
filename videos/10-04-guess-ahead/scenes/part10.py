"""A copy of 10.1's kit.py (27 December 2026), so that later changes there can't alter this video.

Pieces shared by the scenes of 10.1, and meant for the rest of Part 10. They are painters for the Canvas and Pen of 4.4's kit, whose kitchen, chip and carrots come along unchanged.

    trip(people)      one trip through the tower in milliseconds: weights, notes, chopping, and the shares of door and chef. shares(v) blends reading and writing
    tower             2.10's tower as a stack of floors: weights above, notes (teal and violet) below, blue rivers through all of it, or one sheet for a whole page
    column            a glass column as high as the frame, filled from below by coloured parts
    Engine            tower in the middle, "door" at the left, "chef" at the right. The shot to remember is  page 1 -> 0
    timebar           one trip drawn to scale
    coins, window, words_, blocks, basket    the price, a chat, grey words, gigabytes of weights, a set of notes
Every number on screen comes from trip() or data/door.json. Labels ask the same functions as the pictures.
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
from chefkit import *
from chefkit import HERE as _H

NUM = json.loads((DATA / "door.json").read_text()); FETCH, CHOP = NUM["fetch_ms"], NUM["chop_ms"]; NOTE = NUM["trips"]["100"]["notes_ms"] / 100
C |= {k: rgb(v) for k, v in dict(teal="#1FA59A", violet="#C39BFF", tealhi="#4FE0D2", grey="#B9BFCE", coin="#FFE680", coinlo="#B8983E", glass="#59617A", floor="#1C2130", weight="#8A93AA").items()}
TEAL, VIOLET, TEALTEXT, BLUE = "#1FA59A", "#C39BFF", "#3CC9BD", "#3B82F6"
rnd = lambda k, n: np.random.default_rng(k).random(n)


# ------------------------------------------------------------------ the numbers
def trip(people, notes=1.):
    """notes: 1 for a page of a thousand words each, 0 to leave them out."""
    w, n, c = FETCH, people * NOTE * notes, people * CHOP; ms = max(w, c) + n; return dict(weights=w, notes=n, chop=c, ms=ms, w=w / ms, n=n / ms, chef=c / ms, times=ms / people / CHOP)


def shares(v):
    """(weights, notes, chef): how much of the trip each is busy. page 1: a thousand words being read; 0: writing."""
    q = trip(v["people"], v["notes"]); p = v["page"]; return p * FETCH / (1000 * CHOP) + (1 - p) * q["w"], (1 - p) * q["n"], p + (1 - p) * q["chef"]


# ------------------------------------------------------------------ the tower
def climb(p, n):
    """A river's height when it has to wait for the weights at every one of n floors."""
    k = np.floor(np.clip(p, 0, 1) * n); return np.minimum((k + ease(.55, 1, np.clip(p, 0, 1) * n - k)) / n, 1)


def river(g, x, y0, y1, w, t, a=1., k=0., lamp=.55):
    if y1 - y0 < .02 or a < .01: return
    g.line([(x, y0), (x, y1)], C["blue"], w, a, lamp); g.line([(x + w * .18 * np.sin(t * 2 + k), y0), (x - w * .15 * np.sin(t * 1.7 + k), y1)], C["foam"], w * .22, a * .55)
    p = (np.arange(7) / 7 + t * .35 + k * .37) % 1; g.dots(np.full(7, x) + w * .25 * np.sin(p * 20 + k), y0 + (y1 - y0) * p, C["foam"], a * .9, max(1.6, w * 14), .5)


def notes(g, x, y, h, w, a=1., hot=0., t=0., k=0.):
    """One word's key and value, as in 2.10."""
    if a < .01: return
    z = .72 + .28 * hot + .06 * np.sin(t * 1.4 + k * 1.9); g.rect(x - w * .50, y - h * .5, x - w * .08, y + h * .5, (C["teal"] * (1 - hot) + C["tealhi"] * hot) * z, a, .25 + .7 * hot, .03); g.rect(x + w * .06, y - h * .26, x + w * .52, y + h * .26, C["violet"] * z, a, .2 + .6 * hot, .03)


def tower(g, box, t, n=6, a=1., xs=(), head=1., sheet=0., had=0, hot=-1., flash=None, wide=.13, slots=14, waits=False, feet=.35, span=1.):
    """box (x0, y0, x1, y1). xs: where rivers climb, head (a number or one for each) how far, 0 to 1. sheet: how high the sheet of a whole page has come, over the first `span` of the width.
    had: how many of the slots have notes. hot: light on the notes. flash: per floor, light on the weights. Returns the height of floor j's gallery as a function."""
    x0, y0, x1, y1 = box; s = (y1 - y0) / n; heads = np.broadcast_to(np.asarray(head, float), (len(xs),)); top = y1 + .25
    for j in range(n):
        lo, hi = y0 + j * s + .05 * s, y0 + (j + 1) * s - .05 * s; g.rect(x0, lo, x1, hi, C["floor"], a, 0, .09, C["edge"], .02, .8 * a); mid = lo + (hi - lo) * .52; g.line([(x0 + .06, mid), (x1 - .06, mid)], C["edge"], .012, .6 * a)
        f = 0. if flash is None else float(flash[j]); nx = max(8, int((x1 - x0) / .17)); ny = 3; tw = order(ny, nx); col = C["weight"] * (.30 + .10 * tw[..., None]) * (1 - f) + C["hot"] * f; g.tiles(col, (x0 + .14, mid + .07 * s, x1 - .14, hi - .09 * s), .25, a)
        if f > .02: g.lampgrid(np.full((ny, nx), f), (x0 + .14, mid + .07 * s, x1 - .14, hi - .09 * s), C["warm"], .45 * a)
        for k in range(int(np.ceil(had))):
            px = x0 + (k + .5) / slots * (x1 - x0); notes(g, px, (lo + mid) / 2, (mid - lo) * .66, (x1 - x0) / slots * .62, a * min(1, had - k), max(0., hot), t, k + 3 * j)
    if sheet > .003:
        yh = y0 - feet + (top - y0 + feet) * sheet; m = 150; br = .45 + .55 * (.5 + .5 * np.sin(np.arange(m) * 1.9 + t * 3 + 4 * rnd(3, m))) * (.6 + .4 * rnd(5, m)); col = (C["blue"] * br[:, None] + C["foam"] * (.18 * br[:, None] ** 3))[None]; xr = x0 + (x1 - x0) * span - .1; b = (x0 + .1, y0 - feet, xr, yh); g.tiles(col, b, .12, .78 * a); g.lampgrid(np.ones((2, 8)), b, C["blue"], .5 * a); g.line([(x0 + .1, yh), (xr, yh)], C["foam"], .05, a * (sheet < .995), 1.)
    for k, (x, h) in enumerate(zip(xs, heads)):
        if h > 0: river(g, x, y0 - feet, y0 - feet + (top - y0 + feet) * h, wide, t, a, k)
    return lambda j: y0 + (j + .27) * s


# ------------------------------------------------------------------ columns
def column(g, x, y0, y1, w, parts, t, a=1.):
    """parts: (share, colour, light) from the bottom up."""
    g.rect(x - w / 2, y0, x + w / 2, y1, C["dark"], a, 0, .16); y = y0
    for i, (q, col, lamp) in enumerate(parts):
        hi = min(y1, y + q * (y1 - y0))
        if hi - y < .004: continue
        g.rect(x - w / 2 + .07, y + (.0 if i else .05), x + w / 2 - .07, max(hi, y + .05), col * (.86 + .05 * np.sin(t * 2 + i)), a, lamp, .05); m = int(6 + 60 * (hi - y) / (y1 - y0)); r = np.random.default_rng(int(7 + i)); px, ph, sp = r.uniform(-.42, .42, m) * (w - .2), r.random(m), r.uniform(.12, .3, m)
        g.dots(x + px, y + (hi - y) * ((ph + t * sp) % 1), C["ink"], .55 * a, 2.0, .3); g.line([(x - w / 2 + .07, hi), (x + w / 2 - .07, hi)], C["ink"], .035, a * .9, .8 * lamp + .2); y = hi
    g.rect(x - w / 2, y0, x + w / 2, y1, C["dark"], 0, 0, .16, C["glass"], .04, a); g.line([(x - w / 2 + .17, y0 + .3), (x - w / 2 + .17, y1 - .3)], C["ink"], .03, .20 * a)
    for q in (.25, .5, .75): g.line([(x + w / 2 - .22, y0 + q * (y1 - y0)), (x + w / 2 - .02, y0 + q * (y1 - y0))], C["glass"], .02, a)


class Engine(Canvas):
    """people, notes (0 or 1), page (1 reading, 0 writing) set the columns; the rivers follow. stay 1: the rivers stand; 0: they climb, waiting at every floor, again and again.
    shown: how many rivers are drawn at most. mid: light of the tower."""
    base = dict(people=1., notes=0., page=0., stay=0., mid=1., cols=1., sheet=-1., pace=.30, own=0.); X, W, Y0, Y1, BOX, FL = 5.55, 1.75, -2.75, 3.05, (-3.5, -2.45, 3.5, 2.85), 6
    def places(self, n): r = np.random.default_rng(5); q = (np.arange(n) + .5) / n; return self.BOX[0] + .3 + (self.BOX[2] - self.BOX[0] - .6) * (q if n > 3 else np.array([.70, .38, .54])[:n] if n > 1 else np.array([.62]))
    def draw(self, g, v, t):
        w, n, c = shares(v); p = v["page"]; m = int(np.clip(round(v["people"]), 1, 64)); u = (t * v["pace"]) % 1.25; h = float(climb(min(u, 1), self.FL)); x = self.places(m); fl = np.arange(self.FL); at = min(u, 1) * self.FL; wait = np.exp(-((at - fl - .55) / .28) ** 2) * (u < 1.05); st = v["stay"]
        sh = 0. if p < .02 else (min(1., (t * .55) % 1.5) if v["sheet"] < 0 else v["sheet"]); f = (1 - p) * (wait * (1 - st) + st * (.35 + .35 * np.sin(t * 5 - fl))) + p * np.exp(-((sh * self.FL - fl - .5) / .8) ** 2)
        tower(g, self.BOX, t, self.FL, v["mid"], x if p < .98 else (), np.full(m, h * (1 - st) + st) if p < .98 else 1., sh * p if p > .02 else 0., 0 if v["own"] < .01 else 14 * v["own"], .4, np.clip(f, 0, 1), float(np.interp(m, [1, 3, 20, 64], [.26, .2, .1, .055])))
        k = v["cols"]
        if k > .01:
            column(g, -self.X, self.Y0, self.Y1, self.W, [(w, C["grey"], .35), (n * .55, C["teal"], .4), (n * .45, C["violet"], .4)], t, k); column(g, self.X, self.Y0, self.Y1, self.W, [(c, C["hot"], .85)], t, k); g.dots([self.X], [self.Y0 + .12], C["gold"], k * (c < .02) * (.75 + .25 * np.sin(t * 6)), 9, 1.5)
            for s, full in ((-1, w + n), (1, c)):
                j = int(np.clip(at, 0, self.FL - 1)); y = self.BOX[1] + (j + .75) * (self.BOX[3] - self.BOX[1]) / self.FL if p < .5 else .2; xa, xb = s * (self.X - self.W / 2), s * (self.BOX[2] + .02); q = (np.arange(8) / 8 + t * 1.1) % 1; g.dots(xa + (xb - xa) * (q if s < 0 else 1 - q), y + .12 * np.sin(np.arange(8) * 2.4), C["pale"] if s < 0 else C["hot"], k * min(1, .25 + full), 3., .8)


def ends(e, y=-3.32, size=34):
    """The names under the two columns."""
    return VGroup(label("the door", -e.X, y, size, "#C9CEDA"), label("the chef", e.X, y, size, WARM))


# ------------------------------------------------------------------ a trip to scale
def timebar(g, x0, x1, y0, y1, door=1., chop=0., notes=0., t=0., a=1., red=1., lines=0, frame=True):
    """The whole bar is one trip. Upper half: the door (grey, then teal and violet for the notes). Lower half: the chef, white while chopping and red while waiting."""
    w = x1 - x0; ym = (y0 + y1) / 2; xd = x0 + w * door * (1 - notes); xe = x0 + w * door
    if frame: g.rect(x0 - .06, y0 - .06, x1 + .06, y1 + .06, C["dark"], a, 0, .1, C["edge"], .025, a)
    g.rect(x0, ym + .04, xd, y1, C["grey"] * .92, a, .22, .04)
    if notes > 0: g.rect(xd, ym + .04, xd + (xe - xd) * .55, y1, C["teal"], a, .3, .02); g.rect(xd + (xe - xd) * .55, ym + .04, xe, y1, C["violet"], a, .3, .02)
    if door > .01 and door < .999: g.line([(xe, ym + .04), (xe, y1)], C["ink"], .05, a, 1.)
    xc = x0 + w * chop
    if red > 0: g.rect(min(xc, xe), y0, xe, ym - .04, C["red"] * .85, a * red, .25 * red, .04)
    if chop > 0: g.rect(x0, y0, max(xc, x0 + .022), ym - .04, C["hot"], a, .9, .02)
    if lines and chop > .02:
        for k in range(1, int(lines)): xx = x0 + (xc - x0) * k / lines; g.line([(xx, y0), (xx, ym - .04)], C["slate"], .010, a * .8)


# ------------------------------------------------------------------ coins, windows, weights
def coins(g, x, y, n, r=1., gap=.36, a=1., drop=None, t=0., k0=0, top=99.):
    """A stack of n coins (a fraction is still falling), seen a little from above."""
    q = np.linspace(0, 2 * np.pi, 40); th = gap * .82; lo = max(0, int((-5.5 - y) / gap)) + k0
    for k in range(lo, int(np.ceil(n))):
        f = min(1., n - k); yy = y + k * gap + (1 - f) ** 2 * 2.6; al = a * min(1., f * 3)
        if yy > 5.2: break
        el = lambda dy, s=1.: [(x + s * r * np.cos(z), yy + dy + s * r * .26 * np.sin(z)) for z in q]
        side = [(x + r * np.cos(z), yy + r * .26 * np.sin(z)) for z in np.linspace(np.pi, 2 * np.pi, 24)]; g.poly(side + [(u, w + th) for u, w in side[::-1]], C["coinlo"], al, .05)
        for z in np.linspace(np.pi * 1.06, np.pi * 1.94, 15): g.line([(x + r * np.cos(z), yy + r * .26 * np.sin(z) + .05), (x + r * np.cos(z), yy + r * .26 * np.sin(z) + th - .04)], C["coin"] * .5, .018, al * .8)
        g.poly(el(th), C["coin"] * .92, al, .16); g.line(el(th, .78), C["coinlo"], .03, al, 0, True)


def words_(g, x0, y0, w, n, seed=0, size=.20, lead=.40, col=None, a=1., newest=0.):
    """Grey blocks that stand for words, n of them (a whole number), in lines of width w. We never invent what a model said. Returns the end of the text."""
    r = np.random.default_rng(seed); x, y = x0, y0; col = C["pale"] * .80 if col is None else col
    for k in range(int(n)):
        z = r.uniform(.28, .95) * size / .2
        if x + z > x0 + w: x = x0; y -= lead
        last = k == int(n) - 1; g.rect(x, y - size / 2, x + z, y + size / 2, col * (1 - newest * last) + C["gold"] * newest * last, a, (.1 + .7 * newest * last), .05); x += z + .11 * size / .2
    return x, y


def window(g, x0, y0, x1, y1, a=1., edge=None, fill=None, bar=True):
    g.rect(x0, y0, x1, y1, C["panel"] if fill is None else fill, a, 0, .16, C["edge"] if edge is None else edge, .03, a)
    if bar and y1 - y0 > 1.5:
        g.line([(x0 + .05, y1 - .42), (x1 - .05, y1 - .42)], C["edge"], .02, .7 * a)
        for k in range(3): g.disc(x0 + .28 + .24 * k, y1 - .21, .065, C["slate"], a)


def blocks(g, x0, y0, w, h, n=16., a=1., t=0., col=None, lamp=.12, cols=1):
    """Gigabytes of weights as slabs, piled up from below."""
    rows = int(np.ceil(16 / cols)); s = h / rows; col = C["grey"] if col is None else col
    for k in range(int(np.ceil(n))):
        f = min(1., n - k); i, j = k % cols, k // cols; X = x0 + i * w / cols; Y = y0 + j * s; g.rect(X + .04, Y + .03, X + w / cols - .04, Y + s - .03, col * (.72 + .10 * np.sin(k * 1.7) + .05 * np.sin(t * 2 + k)), a * f, lamp, .06)


def basket(g, x0, y0, w, h, a=1., t=0., rows=6, cols=5, lamp=.2):
    """Somebody's whole set of notes."""
    r, c = max(1, rows), max(1, cols * 2); i, j = np.mgrid[0:r, 0:c]; tw = .72 + .16 * np.sin(i * 2.1 + j * 1.3 + t * 1.6) + .1 * order(r, c); col = np.where((j % 2 == 0)[..., None], C["teal"], C["violet"]) * tw[..., None]; g.tiles(col, (x0, y0, x0 + w, y0 + h), .22, a, 0.); g.lampgrid(np.ones((2, 2)), (x0, y0, x0 + w, y0 + h), (C["teal"] + C["violet"]) / 2, lamp * a)


def bye(scene, t=.22):
    """The old picture leaves completely before the next one comes."""
    scene.swap(t=t)


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 50, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
