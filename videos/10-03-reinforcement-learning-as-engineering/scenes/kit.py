"""Pieces shared by the scenes of 10.3, painters for the Canvas and Pen of 4.4's kit.

    Wall          32 seats over two hours, the shot to remember. m: 0 in step, 1 one behind, 2 refill, 3 swap in mid-answer, and everything between them:
                  the k-th answer keeps its length and slides from one wall to the next. ta, tb: the minutes in view. head: how far time has come
    steps(m)      how many learning steps are done by a moment; the labels ask it, not the painter
    tower         the learner: floors, with light that runs up (0 to 1) and back down (1 to 2)
    page          an answer as lines of grey words. We never invent what a model said
    chip, person, tile, arrow, mark
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")
from chefkit import *

C |= {k: rgb(v) for k, v in dict(teal="#1FA59A", violet="#C39BFF", grey="#424753", greyhi="#7B8397", trough="#1C2029", lit="#FFF4DA", dusk="#A79E8C", coin="#FFE680", pencil="#8C93A4", ember="#FFC48A", amber="#C67A3C", sand="#EBB274", cream="#FFF0D4").items()}
GREY = "#A7AEBD"
rnd = lambda k, n: np.random.default_rng(k).random(n); mix = lambda a, b, f: a + (b - a) * f


# ------------------------------------------------------------------ the wall
RAW = json.loads((DATA / "walls.json").read_text()); K = 520; WALLS = [np.array(RAW[k]["write"], float) for k in "ABCD"]; LEARN = [np.array(RAW[k]["learn"], float) for k in "ABCD"]; LOADS = [RAW[k]["loads"] for k in "ABCD"]
def _versions(i):
    """Which model starts each answer, and where along its length the model changes."""
    if i < 2: return np.arange(K) // 32, [[] for _ in range(K)]
    ld = np.array(LOADS[i]); w = WALLS[i]; first = np.searchsorted(ld, w[:, 1] + .02); return first, [[(t - a) / (b - a) for t in ld if a + .02 < t < b - .02] for _, a, b in w]
VER = [_versions(i) for i in range(4)]; OF = [7, 8, 10, 15]
def _longest(i):
    g = np.zeros(K, bool); w = WALLS[i]
    if i < 2:
        for r in range(K // 32): g[32 * r + int(np.argmax(w[32 * r:32 * r + 32, 2]))] = True
    if i == 2:
        for t in LOADS[2]: before = np.flatnonzero(w[:, 2] <= t + .03); g[before[np.argmax(w[before, 2])]] = True
    return g
LONG = [_longest(i) for i in range(4)]
def tint(v, n=15):
    """The colour of what model v wrote, out of n: amber for the oldest, cream for the newest, and alternating a little so that a change shows."""
    u = float(np.clip(v / (n - 1) + (.09 if v % 2 else -.05), 0, 1)); return mix(C["amber"], C["sand"], u * 2) if u < .5 else mix(C["sand"], C["cream"], u * 2 - 1)
WAVE = 1 + .10 * (np.random.default_rng(31).random(K) - .5)          # answers of one model aren't all exactly alike


def parts(m):
    m = float(np.clip(m, 0, 3)); i = min(int(m), 2); return i, m - i


def slide(i, f):
    """Where the answers are, a share f of the way from wall i to the next. Early answers settle first."""
    if f <= 0: return WALLS[i], np.zeros(K)
    x = np.clip(WALLS[i + 1][:, 1] / 125, 0, 1); q = np.clip(f * 1.9 - .9 * x, 0, 1); q = q * q * (3 - 2 * q); return WALLS[i] + (WALLS[i + 1] - WALLS[i]) * q[:, None], q


def learning(i, f): a, b = LEARN[i][:20], LEARN[min(i + 1, 3)][:20]; g = ease(0, 1, f); return a + (b - a) * g
def steps(m, head=120.): i, f = parts(m); return int((learning(i, f)[:, 1] <= min(head, 120) + .01).sum())


def wall(g, box, t, m=0., head=120., ta=0., tb=120., gold=0., grey=0., a=1., extra=0., band=1., ghost=0., cut=1., only=None, close=None):
    """box holds the seats; the learner's band lies below it. gold: light on the longest answers; grey: light on the empty seats; extra: 32 more rows; ghost: who would like to get on; only: just these rows; close: the first model of a close-up, whose four models get four clearly different tones."""
    if a < .01: return
    x0, y0, x1, y1 = box; i, f = parts(m); w, q = slide(i, f); X = lambda s: x0 + (s - ta) / (tb - ta) * (x1 - x0); n = 32 * (1 + extra); h = (y1 - y0) / n; now = min(head, tb)
    r0, rn = only or (0, 32); hh = (y1 - y0) / (rn if only else n); rows = range(rn if only else 64 if extra > .01 else 32); xh = X(now); shine = grey * (.75 + .25 * np.sin(t * 5))
    g.rect(x0 - .08, y0 - .08, x1 + .08, y1 + .08, C["dark"], a, 0, .08)
    for r in rows:
        yt = y1 - r * hh
        if yt - hh < y0 - .01: yt = max(yt, y0 + .01)
        g.rect(x0, max(y0, yt - hh * .86), x1, yt, C["trough"], a, 0, .02); g.rect(x0, max(y0, yt - hh * .86), xh, yt, mix(C["grey"], C["greyhi"], .8 * shine), a, .16 * shine, .02)
    see = (w[:, 1] < now) & (w[:, 2] > ta); lo, hi = VER[i], VER[min(i + 1, 3)]; gl, gh = LONG[i], LONG[min(i + 1, 3)]
    for k in np.flatnonzero(see):
        s, st, en = w[k]
        if only and not r0 - .5 <= s < r0 + rn - .5: continue
        yt = y1 - (s - (r0 if only else 0)) * hh; yb = yt - hh * .86; xa, xb = max(X(st), x0), min(X(min(en, now)), x1)
        if xb - xa < .004: continue
        p = q[k]; nv = OF[min(i + 1, 3)] if p > .02 else OF[i]; au = gold * ((1 - p) * gl[k] + p * gh[k]); c0 = tint(lo[0][k], OF[i]) * WAVE[k]; marks = hi[1][k] if p > .02 else lo[1][k] if i > 1 else []; v0 = hi[0][k] if p > .02 else lo[0][k]; pp = p if p > .02 else 1.
        dim = 1 - .42 * gold * (1 - (gl[k] if f < .5 else gh[k])); cuts = [0., *marks, 1.]
        if i > 1 and p <= .02: c0 = None
        for j in range(len(cuts) - 1):
            ya, yz = max(xa, X(st + cuts[j] * (en - st))), min(xb, X(st + cuts[j + 1] * (en - st)))
            if yz - ya < .003: continue
            col = tint(v0 + j, nv) if close is None else tint(1 + 4 * np.clip(v0 + j - close, 0, 3)); col = col * WAVE[k]; col = col if c0 is None else mix(c0, col, pp); col = mix(col * dim, C["gold"], au); g.rect(ya, yb, yz, yt, col, a, .10 + .25 * au, min(.035, hh * .2))
        if au > .3 and hh > .1: u = (t * .35) % 1; g.dots([xa + (xb - xa) * u], [(yb + yt) / 2], C["hot"], a * au * np.sin(np.pi * u), 5., .9)
        if en > now and head < tb: g.dots([xb], [(yb + yt) / 2], C["hot"], a, 3., .8)
    if cut > 0 and i == 2 and f > .9 or m >= 3:
        for s in LOADS[3]:
            if ta < s < now: g.line([(X(s), y0), (X(s), y1)], NIGHT, max(.022, .1 / (tb - ta) * (x1 - x0)), a * cut * (1 if m >= 3 else (f - .9) * 10))
    if ghost > .01 and i == 0:
        rg = rnd(4, 32) * 5 + 3
        for k in np.flatnonzero(see & (w[:, 2] < now)):
            s, st, en = w[k]; end = w[32 * (k // 32):32 * (k // 32) + 32, 2].max()
            if end - en < 1.2: continue
            yt = y1 - s * hh; off = .55 * (1 - ghost) + .07 * np.sin(t * 3 + s * 1.9); g.rect(X(en) + .12 + off, yt - hh * .80, min(X(en + rg[int(s)]) + off, X(end), x1), yt - hh * .06, C["pale"], .10 * ghost * a, 0, .03, C["pale"], .02, .85 * ghost * a)
    if band > .01:
        by1 = y0 - .24; by0 = by1 - .52; g.rect(x0 - .08, by0 - .06, x1 + .08, by1 + .06, C["dark"], a * band, 0, .08); g.rect(x0, by0, x1, by1, C["trough"], a * band, 0, .02); g.rect(x0, by0, xh, by1, mix(C["grey"], C["greyhi"], .8 * shine), a * band, .1 * shine, .02)
        for s, e in learning(i, f):
            if s < now and e > ta:
                xa, xb = max(X(s), x0), min(X(min(e, now)), x1); g.rect(xa, by0, xb, by1, C["ember"], a * band, .95, .05)
                for z in (.3, .55, .8): g.line([(xa + .02, by0 + z * .52), (xb - .02, by0 + z * .52)], C["dusk"], .012, a * band * .7)


class Sc(Sc):
    """One picture leaves before the next one comes: the old one is gone after two fifths of the time."""
    def swap(self, *ins, keep=(), t=.5):
        ms = [m for m in self.mobjects if m not in keep and m not in ins]; [m.clear_updaters() for m in ms if not isinstance(m, Canvas)]
        if ms: self.play(*[m.gone() if isinstance(m, Canvas) else FadeOut(m) for m in ms], run_time=t * .4 if ins else t); self.remove(*ms)
        if ins: self.play(*[a.come() if isinstance(a, Canvas) else FadeIn(a) if isinstance(a, Mobject) else a for a in ins], run_time=t * .6)


class Wall(Canvas):
    close = None
    base = dict(m=0., head=120., ta=0., tb=120., gold=0., grey=0., a=1., extra=0., band=1., ghost=0., cut=1., x0=-6.45, x1=6.45, y0=-2.0, y1=2.95, dim=0.)
    def draw(self, g, v, t):
        wall(g, (v["x0"], v["y0"], v["x1"], v["y1"]), t, *(v[k] for k in ("m", "head", "ta", "tb", "gold", "grey", "a", "extra", "band", "ghost", "cut")), close=self.close); self.more(g, v, t)
        if v["dim"] > .003: g.rect(-7.3, -4.2, 7.3, 4.2, NIGHT, v["dim"], 0, 0)
    def more(self, g, v, t): pass
    def steps(self): return steps(self["m"], self["head"])


def counter(w, x=6.45, y=3.32, size=40):
    """Learning steps so far, at the right above the wall. The number asks steps()."""
    n = VGroup().set_z_index(6); last = [None]
    def paint(q):
        s = str(w.steps())
        if s != last[0]: last[0] = s; q.become(says(s, x, y, size, INK, right=True)); q.set_z_index(6)
    n.add_updater(paint); paint(n); return VGroup(n, says("learning steps", x - .95, y, 28, GREY, right=True))


# ------------------------------------------------------------------ the learner, chips, pages, people
def tower(g, box, t, up=-1., n=6, a=1., flash=0., hot=0.):
    """up: -1 dark, 0 to 1 light on its way up, 1 to 2 back down. flash: all floors at once."""
    x0, y0, x1, y1 = box; s = (y1 - y0) / n; at = (up if up <= 1 else 2 - up) * n
    for j in range(n):
        lo, hi = y0 + j * s + .05 * s, y0 + (j + 1) * s - .05 * s; l = 0. if up < 0 or up > 2 else float(np.exp(-((at - j - .5) / .75) ** 2)); l = max(l, flash * (.6 + .3 * np.sin(t * 4 - j)), hot)
        g.rect(x0, lo, x1, hi, mix(C["panel"], C["amber"] * .8, l), a, .75 * l, .09, C["edge"], .025, a); nx = max(6, int((x1 - x0) / .2)); tw = order(2, nx); col = mix(C["idle"] * (1 + .5 * tw[..., None]), mix(C["ember"], C["cream"], .45), (l * (.7 + .3 * np.sin(t * 6 + tw * 30)))[..., None]); b = (x0 + .12, lo + .2 * s, x1 - .12, hi - .2 * s); g.tiles(col, b, .22, a)
        if l > .05: g.lampgrid(np.full((2, nx), l), b, C["ember"], .7 * a)


def chip(g, x0, y0, x1, y1, t, busy=1., a=1., nx=8, ny=5):
    for s in np.linspace(x0 + .15, x1 - .15, max(3, int((x1 - x0) / .28))):
        for y, d in ((y0, -.12), (y1, .12)): g.line([(s, y), (s, y + d)], C["edge"], .04, a)
    g.rect(x0, y0, x1, y1, C["panel"], a, 0, .12, C["edge"], .035, a); field(g, (x0 + .16, y0 + .16, x1 - .16, y1 - .16), nx, ny, busy, t, a, tint=mix(C["ember"], C["cream"], .35), lamp=.7)


def page(g, x, y, w, h, seed=0, a=1., col=None, lamp=0., fill=1., edge=None, two=None, lines=None, share=.5):
    """A sheet with rows of grey words, centred at x, y. fill: how much is written. two: a second colour for what comes after `share` of the text."""
    if a < .01: return
    col = tint(9) if col is None else col; g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["panel"], a, lamp, min(.12, w * .08), C["edge"] if edge is None else edge, .028, a); L = lines or max(3, int(h / .3)); r = np.random.default_rng(seed); s = h * .84 / L
    for j in range(L):
        u = x - w * .42; yy = y + h * .42 - (j + .5) * s; last = x + w * (.42 if j < L - 1 else .1)
        while u < last - .06 * w:
            z = min(r.uniform(*((.10, .24) if L > 5 else (.13, .27))) * w, last - u); p = (j + (u - x + w * .42) / (w * .84)) / L
            if p < fill: g.rect(u, yy - s * .28, u + z, yy + s * .28, (col if two is None or p < share else two), a, .05 + lamp, s * .12)
            u += z + .035 * w


def person(g, x, y, s, col=None, a=1.): col = C["pale"] if col is None else col; g.disc(x, y + .52 * s, .21 * s, col, a, .1); g.poly([(x + .36 * s * np.cos(z), y - .1 * s + .36 * s * np.sin(z)) for z in np.linspace(0, np.pi, 16)] + [(x - .36 * s, y - .3 * s), (x + .36 * s, y - .3 * s)], col, a, .1)


def tile(g, x0, x1, y0, y1, a=1., col=None, hot=0., edge=None): g.rect(x0, y0, x1, y1, C["panel"] if col is None else col, a, .2 * hot, .12, C["pale"] if edge is None else edge, .035, a)


def arrow(g, x, y0, y1, col=None, w=.09, a=1., lamp=.3, head=.34):
    col = C["ink"] if col is None else col; d = 1 if y1 > y0 else -1; k = min(head, abs(y1 - y0) * .45); g.line([(x, y0), (x, y1 - d * k * .8)], col, min(w, k * .6), a, lamp); g.poly([(x, y1), (x - k * .55, y1 - d * k), (x + k * .55, y1 - d * k)], col, a, lamp)


def mark(g, x, y, s, good=True, a=1.):
    if good: g.line([(x - .5 * s, y), (x - .1 * s, y - .42 * s), (x + .55 * s, y + .5 * s)], C["gold"], .16 * s, a, .4)
    else: g.line([(x - .4 * s, y - .4 * s), (x + .4 * s, y + .4 * s)], C["red"], .15 * s, a, .3); g.line([(x - .4 * s, y + .4 * s), (x + .4 * s, y - .4 * s)], C["red"], .15 * s, a, .3)


def notes(g, x, y, w, h, a=1., t=0., k=0.): z = .8 + .15 * np.sin(t * 1.6 + k); g.rect(x - w * .5, y - h / 2, x - w * .05, y + h / 2, C["teal"] * z, a, .3, .04); g.rect(x + w * .05, y - h / 2, x + w * .5, y + h / 2, C["violet"] * z, a, .3, .04)


def follow(make):
    """A label whose text or place follows a number. make() returns (words, x, y, size, colour)."""
    g = VGroup().set_z_index(6); last = [None]
    def paint(q):
        n = make()
        if n != last[0]: last[0] = n; q.become(label(*n)); q.set_z_index(6)
    g.add_updater(paint); paint(g); return g


def ghostly(m, o=0.): return m.set_opacity(o)
def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 50, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)
