"""Pieces shared by the scenes of 10.5, on top of 10.1's kit (tower, columns, pantry, blocks), which brings along 4.4's Canvas and Pen
(videos/04-04-the-chef-and-the-pantry). Sizes on screen come from data/notes.json.

    Shelf      the pantry from the front, 80 GB to scale: the model, and as many readers' notes as fit
    cards      a row of heads with their questions, and the cards they read: one each, one for a group, or one for all
    Wall       one word's notes, 32 x 32 cards of 256 numbers, seen as one card, one floor, or all of it
    band, stripe   notes, river and summary as long lists, to scale
    Corridor   120,000 summaries as rings of a tunnel, one image. A question runs through it, and brightness follows the score
"""
import json, pathlib, sys, types
from contextlib import contextmanager
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
_f = HERE.parents[1] / "10-01-reading-is-fast-writing-is-slow" / "scenes" / "kit.py"; _m = types.ModuleType("enginekit"); _m.__file__ = __file__; sys.modules["enginekit"] = _m; exec(compile(_f.read_text(), str(_f), "exec"), _m.__dict__)
from enginekit import *

SIZES = json.loads((DATA / "notes.json").read_text()); GB = {k: SIZES["ours"][n]["book_gb"] for k, n in dict(full="a card for every head", eight="eight cards (as published)", one="one card", river="only the river", summary="summary of 512 and 64 (only the size)").items()}
ORANGE = "#FF9F43"; C |= dict(orange=rgb(ORANGE), orangehi=rgb("#FFD2A1"), table=rgb("#6E768A"))
clip = lambda x: float(np.clip(x, 0, 1)); mix = lambda a, b, f: a + (b - a) * f


@contextmanager
def lens(g, cx, cy, z, px=0., py=0.):
    """A camera for one painting: what lies at (cx, cy) lands at (px, py), z times as large. Labels stay where they are."""
    s0 = g.s; s = g.s = s0 * z; g.X = lambda x: (x - cx) * s + (px + W_ / 2) * s0; g.Y = lambda y: (H_ / 2 - py) * s0 - (y - cy) * s
    try: yield
    finally: del g.X, g.Y; g.s = s0


def jolt(scene, canvas, *also, t=.4): canvas.set(jolt=1.); scene.play(canvas.to("jolt", 0), *also, run_time=t, rate_func=linear)


# ------------------------------------------------------------------ the shelf
def mound(g, x0, y0, x1, y1, a=1., t=0., blue=0., lamp=.22, c=.17):
    """A reader's notes. The cells keep their size and place while the block grows."""
    if x1 - x0 < .01 or a < .01: return
    n = max(1, int(np.ceil((x1 - x0) / c))); r = max(1, int(round((y1 - y0) / .19))); i, j = np.mgrid[0:r, 0:n]; tw = .72 + .15 * np.sin(i * 2.1 + j * 1.3 + t * 1.6) + .1 * ((i * 37 + j * 61) % 17) / 17
    col = np.where((j % 2 == 0)[..., None], C["teal"], C["violet"]) * (1 - blue) + np.where((j % 2 == 0)[..., None], C["blue"], C["blue"] * .7) * blue; col = col * tw[..., None]; whole = int((x1 - x0) / c)
    if whole: g.tiles(col[:, :whole], (x0, y0, x0 + whole * c, y1), .22, a)
    if x1 - x0 - whole * c > .03: g.tiles(col[:, whole:whole + 1], (x0 + whole * c, y0, x1, y1), .22, a)
    g.lampgrid(np.ones((2, 2)), (x0, y0, x1, y1), mix((C["teal"] + C["violet"]) / 2, C["blue"], blue), lamp * a); g.rect(x0, y0, x1, y1, C["ink"], 0, 0, .05, C["ink"], .03, .55 * a)


class Shelf(Canvas):
    """gb: the size of one reader's notes. n: how many readers there are (a fraction is still sliding in). feed: pages streaming in. blue: the notes are copies of the river. knock: somebody else at the door.
    cx, z: the camera, whose lower edge stays on the floor of the shelf. jolt: 1 is the moment something hits the wall."""
    base = dict(gb=GB["full"], n=1., feed=0., blue=0., knock=0., cx=0., z=1., jolt=0.); X0, Y0, Y1, S = -6.6, -2.25, 2.35, 13.2 / 80
    def draw(self, g, v, t):
        with lens(g, v["cx"] + .11 * v["jolt"] * np.sin(t * 46), 2.35 / v["z"] - 2.35 + .05 * v["jolt"] * np.sin(t * 61), v["z"]): self.shelf(g, v, t)
    def shelf(self, g, v, t):
        x0, y0, y1, s = self.X0, self.Y0, self.Y1, self.S; g.rect(x0 - .1, y0 - .1, x0 + 80 * s + .1, y1 + .1, C["dark"], 1, 0, .1, C["edge"], .05, 1); blocks(g, x0, y0, 16 * s - .06, y1 - y0, 16, 1., t)
        for k in range(int(np.ceil(v["n"] - .001))):
            f = clip(v["n"] - k); a = x0 + (16 + k * v["gb"]) * s + .03; w = v["gb"] * s - .06; mound(g, a, y0 + (1 - f) ** 2 * 3, a + max(w, .05), y1 + (1 - f) ** 2 * 3, f, t + k, v["blue"])
        if v["feed"] > .01:
            for k in range(12): p = (k / 12 + t * .8) % 1; x = -3.4 + (v["gb"] * s) * (.15 + .8 * ((k * .618) % 1)); y = 3.9 - 3.6 * p; g.rect(x - .24, y - .31, x + .24, y + .31, C["pale"] * .95, v["feed"] * np.sin(np.pi * p), .3, .03); [g.line([(x - .15, y + .15 - .1 * q), (x + .15, y + .15 - .1 * q)], C["slate"], .02, v["feed"] * np.sin(np.pi * p)) for q in range(4)]
        if v["knock"] > .01: h = .28 * abs(np.sin(t * 5)); x = 3.4; g.rect(x - .7, y1 + .16 + h, x + .7, y1 + .80 + h, rgb("#2C2742"), v["knock"], .1, .06, C["red"], .05, v["knock"]); g.line([(x - .55, y1 + .32 + h), (x + .55, y1 + .32 + h)], rgb("#E8CE86"), .05, v["knock"])


SHELF_L = lambda y=-2.92: label("the model", -5.28, y, 32, INK)


# ------------------------------------------------------------------ heads and their cards
def plank(g, x, y, w, h, a=1., t=0., k=0., hot=0., n=8):
    """A card standing up: teal key above, violet value below."""
    if a < .01: return
    j = np.arange(n)[:, None]; tw = (.74 + .2 * np.sin(j * 2.3 + k * 1.9 + t * 1.3) + .3 * hot)[..., None]; g.tiles(C["teal"] * tw, (x - w / 2, y + .03, x + w / 2, y + h / 2), .16, a); g.tiles(C["violet"] * tw, (x - w / 2, y - h / 2, x + w / 2, y - .03), .16, a); g.lampgrid(np.ones((2, 2)), (x - w / 2, y - h / 2, x + w / 2, y + h / 2), (C["teal"] + C["violet"]) / 2, (.2 + .5 * hot) * a)


def ask(g, p, q, w=.07, a=1., lamp=.5, col=None):
    """A question: an orange arrow with an open head."""
    p, q = np.array(p, float), np.array(q, float); d = q - p; L = np.hypot(*d)
    if L < .05 or a < .01: return
    d /= L; n = np.array([-d[1], d[0]]); s = min(.30, .34 * L) * (w / .07) ** .5; col = C["orange"] if col is None else col; g.line([p, q], col, w, a, lamp); g.line([q - d * s + n * s * .62, q, q - d * s - n * s * .62], col, w, a, lamp)


def cards(g, t, n=32, groups=None, m=0., deal=None, x0=-6.5, x1=6.5, top=2.75, y=-.35, h=2.0, a=1., out=-1., hot=0., width=None, swing=0.):
    """n heads in a row, each with its question. swing: the questions sweep over what lies below. m: how far the cards of a group have slid together (groups: how many cards are left)."""
    deal = n if deal is None else deal; groups = groups or n; s = (x1 - x0) / n; per = n / groups; W = s * .74; big_ = width or min(1.5, (x1 - x0) / groups * .5)
    for k in range(n - 1, -1, -1):
        x = x0 + (k + .5) * s; c = x0 + (int(k / per) + .5) * per * s; cx = mix(x, c, m); w = mix(W, big_, m); f = clip(deal - k); off = np.exp(-((k - out) / .6) ** 2) if out >= 0 else 0.; al = a * (1 - .85 * off)
        if m < .97 or int(k / per) != int((k + 1) / per) or k == n - 1: plank(g, cx, y - (1 - f) ** 2 * 1.5, w, h, a * f * (1 - .85 * off if m < .5 else 1), t, k, hot)
        g.disc(x, top + .28, min(.17, s * .36), C["orange"], al, .5); wob = .04 * np.sin(t * 2 + k); ask(g, (x, top + .05), (float(np.clip(mix(x, c + (x - c) * min(1., .82 * w / (per * s)), m) + wob * (1 - m) + swing * 1.0 * np.sin(t * 1.5 + k * .33), x0 - .1, x1 + .1)), y + h / 2 + .16 - swing * .85 * (.5 + .5 * np.sin(t * 1.1 + k * .8))), max(.03, min(.07, s * .16)), al, .35)


# ------------------------------------------------------------------ one word's notes
_r = np.random.default_rng(12); _tone = _r.random((32 * 8, 32 * 32)) * .45 + .62; _side = (np.arange(32 * 32) // 16) % 2; WALL = np.where((_side == 0)[None, :, None], C["teal"], C["violet"]) * _tone[..., None]


class Wall(Canvas):
    """cols, rows: how many cards are in view across and up."""
    base = dict(cols=1., rows=1.); X0, X1, Y0, Y1 = -6.6, 6.6, -2.45, 2.95
    def draw(self, g, v, t):
        x0, x1, y0, y1 = self.X0, self.X1, self.Y0, self.Y1; nc, nr = v["cols"], v["rows"]; W, H = (x1 - x0) * 32 / nc, (y1 - y0) * 32 / nr; sh = 1 + .10 * np.sin(np.arange(1024) * .35 - t * 3)[None, :, None] * np.ones((256, 1, 1)); g.tiles(WALL * sh, (x0, y0, x0 + W, y0 + H), .16, 1.)
        for k in range(1, int(np.ceil(nc))): x = x0 + k * (x1 - x0) / nc; g.line([(x, y0), (x, y1)], NIGHT, max(.012, .10 / nc ** .7), 1)
        for k in range(1, int(np.ceil(nr))): y = y0 + k * (y1 - y0) / nr; g.line([(x0, y), (x1, y)], NIGHT, max(.02, .12 / nr ** .6), 1)
        g.rect(x0 - 1, y1, x1 + 2, 4.2, NIGHT, 1, 0, 0); g.rect(x1, -4.2, 7.3, 4.2, NIGHT, 1, 0, 0); g.lampgrid(np.ones((2, 2)), (x0, y0, x1, y1), (C["teal"] + C["violet"]) / 2, .16)


# ------------------------------------------------------------------ lists, to scale
def band(g, x0, x1, y0, y1, n, a=1., t=0., gold=0., half=None, lamp=.2):
    """n cards laid end to end between x0 and x1. gold: light on everything to the right of half."""
    if a < .01: return
    k = np.arange(n * 2); col = np.where((k % 2 == 0)[:, None], C["teal"], C["violet"]) * (.82 + .12 * np.sin(k * 1.7 + t * 2))[:, None]; g.tiles(np.repeat(col[None], 3, 0) * np.array([1., .86, .94])[:, None, None], (x0, y0, x1, y1), .10, a); g.lampgrid(np.ones((2, 2)), (x0, y0, x1, y1), (C["teal"] + C["violet"]) / 2, lamp * a)
    if gold > .01: h = (x0 + x1) / 2 if half is None else half; g.rect(h, y0 - .08, x1, y1 + .08, C["gold"], .30 * gold * (.85 + .15 * np.sin(t * 4)), .35 * gold, .04, C["gold"], .07, gold)


def stream(g, x0, x1, y0, y1, a=1., t=0., n=160, lit=None, lamp=.4):
    """The river as a list. lit: brightness of every cell."""
    if a < .01 or x1 - x0 < .02: return
    k = np.arange(n); b = .62 + .2 * np.sin(k * .5 - t * 3) + .16 * np.sin(k * 1.9 + t * 1.7); b = b if lit is None else b * lit; col = C["blue"] * b[:, None] + C["foam"] * (np.clip(b - .72, 0, 1) * 1.1)[:, None]; g.tiles(col[None], (x0, y0, x1, y1), .12, a); g.lampgrid(np.ones((2, 2)), (x0, y0, x1, y1), C["blue"], lamp * a)


SUM = np.random.default_rng(3).random(64)
def stripe(g, x0, x1, y0, y1, a=1., t=0., upto=1., n=32, lamp=.4, col=None):
    """A summary: teal and violet at once."""
    if a < .01: return
    k = np.arange(n); f = (.5 + .5 * np.sin(k * .55 + t * 1.6))[:, None]; c = (C["teal"] * 1.15 * (1 - f) + C["violet"] * f) * (.72 + .38 * SUM[k % 64])[:, None] if col is None else np.repeat(col[None], n, 0) * (.7 + .4 * SUM[k % 64])[:, None]; m = max(1, int(round(n * upto))); g.tiles(c[None, :m], (x0, y0, x0 + (x1 - x0) * m / n, y1), .14, a); g.lampgrid(np.ones((2, 2)), (x0, y0, x0 + (x1 - x0) * m / n, y1), (C["teal"] + C["violet"]) / 2 if col is None else col, lamp * a)


TAB = np.random.default_rng(8).random((64, 64))
def table(g, x0, y0, x1, y1, a=1., t=0., lit=0., ny=8, nx=16):
    """Weights: a grey table."""
    if a < .01: return
    c = C["table"] * (.45 + .55 * TAB[:ny, :nx, None]) * (1 - .55 * lit) + C["hot"] * lit * .55 * (.6 + .4 * TAB[:ny, :nx, None]); g.tiles(c, (x0, y0, x1, y1), .16, a); g.rect(x0 - .05, y0 - .05, x1 + .05, y1 + .05, C["ink"], 0, 0, .05, C["edge"], .03, a)
    if lit > .02: g.lampgrid(np.ones((2, 2)), (x0, y0, x1, y1), C["warm"], .35 * lit * a)


def clockface(g, x, y, r, t, a=1.):
    g.disc(x, y, r, C["dark"], a); g.disc(x, y, r, C["pale"], a, .3, .045); u = np.pi / 2 - t * .8; g.line([(x, y), (x + r * .72 * np.cos(u), y + r * .72 * np.sin(u))], C["tealhi"], .06, a, .6)


# ------------------------------------------------------------------ the corridor
N_SUM = 120_000; _q = np.random.default_rng(21); SCORE = _q.random(N_SUM).astype(np.float32) ** 5 * .42; SCORE[_q.integers(0, N_SUM, 2600)] = _q.uniform(.8, 1.25, 2600); SCORE[[3, 9, 16, 22, 31, 41, 47, 60, 74, 88]] = 1.15; SCORE[[4, 8, 10, 15, 17, 23, 30]] = .05; HUE = _q.random(N_SUM).astype(np.float32)


class Corridor(Canvas):
    """Every ring of the tunnel is one closed summary; the farthest of the 120,000 are smaller than a pixel. run: how far the first question has got (0 in front of us, 1 at the horizon).
    more: how far the thirty-one others have. seen: what stays lit after a question has passed. pace: how fast we walk. wide: the ring of the question. core: light at the end."""
    base = dict(run=0., more=0., seen=1., pace=.35, core=1., dim=0.); ASP = 7.111 / 4.; STEP = 5.2
    def setup(self): self.size = None; self.walk = 0.
    def depth(self, u): return .92 * np.exp(-4.3 * float(u))          # how large the ring at u is on screen
    def prepare(self, g):
        w, h = g.w, g.h; X, Y = np.meshgrid((np.arange(w, dtype=np.float32) + .5) / w * 2 - 1, 1 - (np.arange(h, dtype=np.float32) + .5) / h * 2); ax, ay = np.abs(X), np.abs(Y); self.r = np.maximum(np.maximum(ax, ay), 2e-4); side = ax > ay; self.u = np.where(side, Y / np.maximum(ax, 1e-5) * np.sign(X), X / np.maximum(ay, 1e-5) * np.sign(Y)) * .5 + .5; self.side = side; self.z = (self.STEP / self.r).astype(np.float32); self.size = (w, h)
        self.px = np.clip(.42 * self.r ** 2 * h / 2 / self.STEP, 0, 40)          # how many pixels one ring is wide here
    def draw(self, g, v, t):
        if self.size != (g.w, g.h): self.prepare(g)
        z = self.z + self.walk; i = np.floor(z).astype(np.int64); f = z - i; idx = i % N_SUM; near = np.clip(self.px - .8, 0, 1); gap = 1 - near * np.clip(1 - np.minimum(f, 1 - f) * 11, 0, 1); cell = np.floor(self.u * 22); cu = self.u * 22 - cell; gap *= 1 - .55 * near * np.clip(1 - np.minimum(cu, 1 - cu) * 9, 0, 1)
        h = HUE[idx]; mixv = .5 + .5 * np.sin(cell * .7 + h * 6 + t * .7); tone = .70 + .30 * np.sin(cell * 12.9 + idx % 97 * 78.2); s = SCORE[idx]
        front = self.depth(v["run"]) if v["run"] > 0 else 9.; passed = (self.r > front).astype(np.float32) * v["seen"]; fr2 = self.depth(v["more"]) if v["more"] > 0 else 9.
        light = (.17 + .05 * np.sin(t * 1.1 + h * 9)) * (1 - .55 * passed) + passed * (.05 + .66 * s); light = light * (.40 + .60 * np.sqrt(np.clip(self.r, 0, 1))) * gap * tone * (1 - .6 * v["dim"])
        base = C["teal"][None, None] * (1 - mixv[..., None]) + C["violet"][None, None] * mixv[..., None]; hot = np.clip((s * passed - .7) * 2, 0, 1)[..., None]; img = base * light[..., None] * 1.35 + hot * light[..., None] * .08
        glow_ = np.exp(-(self.r / .05) ** 1.0)[..., None] * v["core"]; img = img + (C["teal"] * .5 + C["violet"] * .5) * glow_ * .55
        for fr, wide, many in ((front, .028, 1), (fr2, .02, 31)):
            if fr < 1.2:
                for q in range(1 if many == 1 else 7):
                    d = fr * (1 + .16 * q); w = wide * (.25 + d); e = np.exp(-((self.r - d) / w) ** 2); core_ = np.clip((np.abs(self.r - d) < w * .42) * 1., 0, 1); soft = 1. if many == 1 else 1 - .8 * np.clip(light * 1.5, 0, 1); e, core_ = e * soft, core_ * soft; img = img + C["orange"] * (e * (.55 if many == 1 else .30))[..., None] + C["orangehi"] * (core_ * (.55 if many == 1 else .22) * (.75 + .25 * np.sin(self.u * 150)))[..., None]
        b = np.clip(NIGHT + img, 0, 1); g.surf.flush(); g.buf[..., :3] = (b[..., ::-1] * 255 + .5).astype(np.uint8); g.surf.mark_dirty()
    def fresh(self, dt=0.): self.walk = getattr(self, "walk", 0.) + dt * self["pace"]; return super().fresh(dt)


# ------------------------------------------------------------------ bars
def bar(g, x, w, y0, top, a=1., t=0., col=None, hot=0.):
    if top - y0 < .01: return
    c = C["ink"] * (1 - hot) + C["gold"] * hot if col is None else col; g.rect(x - w / 2, y0, x + w / 2, top, c * .93, a, .28 + .4 * hot, .06); y = y0 + (top - y0) * ((t * .22 + x * .13) % 1); g.line([(x - w / 2 + .08, y), (x + w / 2 - .08, y)], C["pale"] * .86, .05, .35 * a)
