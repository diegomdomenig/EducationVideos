"""Pieces shared by the scenes of 10.6, painters for the Canvas and Pen of 4.4's kit.

    Guess       the words so far, large, and the next one to be guessed: among five, or among everything
    Edge, Pit   close to the end of the shelf: the first note falls and we follow it; the four that come back up
    Window      the whole shelf, with four gold notes, a gap and the window;  Pages: the first four words above the long book;  Field: 1,024 notes
    Gauge       the needle, as large as the frame, only for the moments in which it moves
    BigGrid     the grid that changes shape: staircase, band, band with a gold edge, band with picked squares (invented values)
    Wall        GPT-2's 144 heads, sixteen across and nine down, one image from data/wall.json. The shot to remember is  gold 0 -> 1, dim 0 -> 1
    Corridor    notes to the horizon, on the floor and overhead, worked out per pixel. scout: how far the light has run
    Case        1.7's suitcase, unchanged
Labels ask the trackers, never a painter.
"""
import json, pathlib, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]


def borrow(folder, file, name):
    """Another video's scene code, unchanged on disk. It looks for its data in our folder."""
    f = HERE.parents[1] / folder / "scenes" / file; m = types.ModuleType(name); m.__file__ = __file__; sys.modules[name] = m; exec(compile(f.read_text(), str(f), "exec"), m.__dict__); return m


borrow("04-04-the-chef-and-the-pantry", "kit.py", "chefkit")          # which also looks into 02-01-the-whole-machine
from chefkit import *

C |= {k: rgb(v) for k, v in dict(teal="#1FA59A", violet="#C39BFF", tealhi="#4FE0D2", orange="#FF9F43", trough="#1C2029", void="#171A24", lit="#FFF4DA").items()}
GREY, ORANGE, TEALTEXT, VIOLET = "#A7AEBD", "#FF9F43", "#3CC9BD", "#C39BFF"
mixc = lambda a, b, f: a + (b - a) * f
rnd = lambda k, n: np.random.default_rng(k).random(n)
def hsh(i, j, k=0.): x = np.sin(np.asarray(i, float) * 12.9898 + np.asarray(j, float) * 78.233 + k * 37.719) * 43758.5453; return x - np.floor(x)


# ------------------------------------------------------------------ the needle and the book
LOG = 4.                                                  # the dial runs from 1 to 10,000
def angle(n): return np.radians(166 - 152 * np.clip(np.log10(np.maximum(n, 1)) / LOG, 0, 1))
DC, DR = (0., -3.0), 5.75
TEXT = "Call me Ishmael. Some years ago never mind how long".split(); FOUR = TEXT[:4]


class Gauge(Canvas):
    """The needle alone, as large as the frame. n: log10 of what it shows. bad: red."""
    base = dict(n=.699, bad=0., shake=0.)
    def shown(self): return 10 ** self["n"]          # without the shaking: the labels are collected without the pictures
    def draw(self, g, v, t):
        q = float(angle(10 ** (v["n"] + v["shake"] * .035 * np.sin(t * 23) * np.sin(t * 7.3)))); hot = mixc(C["gold"], C["red"], v["bad"]); th = np.radians(np.linspace(166, 14, 90)); P = lambda q, r: (DC[0] + r * np.cos(q), DC[1] + r * np.sin(q))
        g.line([P(x, DR) for x in th], C["edge"], .08, 1); g.line([P(x, DR) for x in th if x >= q] + [P(q, DR)], hot, .24, 1, .9)
        for d in range(4):
            for m in range(1, 10): x = angle(m * 10 ** d); g.line([P(x, DR - (.5 if m == 1 else .28)), P(x, DR - .15)], C["pale"], .06 if m == 1 else .03, 1 if m == 1 else .5)
        x = angle(1e4); g.line([P(x, DR - .5), P(x, DR - .15)], C["pale"], .06); g.poly([P(q - .02, 3.9), P(q, DR - .15), P(q + .02, 3.9)], hot, 1, 1.)


def dial(r, form="{:,.0f}"):
    """The number under the needle, its caption, and the numbers around the dial."""
    return [count(lambda: r.shown(), 0, -1.35, 140, INK, form), label("as if choosing among … words", 0, -2.55, 44, SOFT), *[label(s, x, y, 34, GREY) for s, x, y in (("1", -6.15, -1.7), ("10", -3.95, 1.75), ("100", 0, 3.1), ("1,000", 4.15, 1.75), ("10,000", 6.2, -2.2))]]


def word(g, x, y, k, w=.52, h=.86, a=1., col=None, edge=None, lamp=0., bar=1.):
    """A word whose text doesn't matter: a tile with a grey block on it."""
    col = C["pale"] if col is None else col; g.rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, C["panel"], a, lamp * .3, .1, C["edge"] if edge is None else edge, .03, a); z = (.24 + .5 * float(hsh(k, 3))) * w * .5; g.rect(x - z, y - .1, x + z, y + .1, col * .8, a * bar, .1 + lamp, .05)


def ride(c, texts, place, size, color=INK):
    """Words that travel with a picture. place(i) gives x, baseline, opacity; it may ask the trackers."""
    g = VGroup(*[label(s, 0, 0, size, color if isinstance(color, str) else color(i)) for i, s in enumerate(texts)]).set_z_index(5); at = [np.zeros(3) for _ in texts]
    for m in g: m.may_overlap = False
    def go(q):
        for i, m in enumerate(q.submobjects): x, y, a = place(i); to = np.array([x, y, 0.]); m.shift(to - at[i]); at[i] = to; m.set_opacity(float(np.clip(a, 0, 1)) * c["level"])
    g.add_updater(go); go(g); return g


def note(g, x, y, s=1., a=1., k=0., t=0., gold=0., turn=0.):
    """One note, key and value: 0.42 wide and 0.72 high at size 1."""
    z = .84 + .12 * np.sin(t * 1.7 + k * 1.9); c, d = np.cos(turn), np.sin(turn); R = lambda p, q: (x + s * (p * c - q * d), y + s * (p * d + q * c)); u, w = (mixc(C[n], C["gold"], gold * b) * z for n, b in (("teal", 1.), ("violet", .8)))
    g.poly([R(-.2, -.36), R(-.02, -.36), R(-.02, .36), R(-.2, .36)], u, a, .3 + .4 * gold); g.poly([R(.03, -.36), R(.21, -.36), R(.21, .16), R(.03, .16)], w, a, .3 + .4 * gold)
    if s > 1.5: [g.line([R(-.17, .27 - .085 * r), R(-.05, .27 - .085 * r)], C["void"], .03, a * .35) for r in range(7)]; [g.line([R(.06, .08 - .085 * r), R(.18, .08 - .085 * r)], C["void"], .03, a * .35) for r in range(5)]


def dust(g, t, speed, a, n=90): k = np.arange(n); y = 8.4 * ((hsh(k, 1) + t * speed * (.5 + hsh(k, 2)) / 8) % 1) - 4.2; [g.line([(x, q), (x, q + .12 + .5 * abs(speed))], C["edge"], .02, a * .7) for x, q in zip(14.4 * hsh(k, 3) - 7.2, y)]


class Edge(Canvas):
    """Close to the end of the shelf. push: one more note comes in and all move on. cam: the first one tips over and we follow it down. gone: how far it has sunk into the dark."""
    base = dict(push=0., cam=0., slip=0.); XE, D, YS = -5.3, 2.0, -1.75; SZ = 3.7
    def spot(self, i, v): return self.XE + (i + .5) * self.D - v["push"] * self.D + 7.1 * v["cam"], self.YS + 1.36 + 9 * v["cam"]
    def first(self, v): u, c = v["slip"], v["cam"]; x, y = self.spot(0, v); return x - 7.1 * c + 6.3 * c - .1 * u, self.YS + 1.36 + (.10 * u - .25 * u * u) * (1 - c), .55 * u + 2.1 * c
    def draw(self, g, v, t):
        c = v["cam"]; dust(g, t, 1.1 * c + .02, .25 + .75 * c); y = self.YS + 9 * c; x0 = self.XE + 7.1 * c; g.rect(x0, y - .22, 8, y, C["wood"] * 1.5, 1, 0, .05); g.line([(x0, y), (8, y)], C["pale"], .05, .8, .3)
        for i in range(1, 9): x, yy = self.spot(i, v); (note(g, x, yy, self.SZ, 1, i, t) if x < 8.5 and yy < 6 else None)
        x, yy, turn = self.first(v); note(g, x, yy, self.SZ, 1, 0, t, 1., turn)


class Pit(Canvas):
    """The rescue. Four notes lie at the bottom; rise: they come up to the shelf; out: four others leave; into: they take the places."""
    base = dict(rise=0., out=0., into=0., land=1.); XE, D, YS, SZ = -6.7, 2.05, -2.45, 3.7; TURN = (.5, -.35, 1.2, -.8)
    def spot(self, k, v):
        r = float(ease(0, 1, v["rise"])); d = v["into"]; return mixc(-4.8 + 3.2 * k, self.XE + (k + .5) * self.D, r), mixc(-1.15, 2.05, r) + (self.YS + 1.36 - 2.05) * float(ease(0, 1, d)) + self.off(k, v), self.TURN[k] * (1 - r) + self.off(k, v) * .4
    def off(self, k, v): u = float(np.clip(v["land"] * 2.2 - .4 * k, 0, 1)); return 8 * (1 - u * u)
    def word(self, k, v): x, y, _ = self.spot(k, v); return x, y - 1.36 - .62 - .02 * (1 - v["rise"]), 1.
    def draw(self, g, v, t):
        r = float(ease(0, 1, v["rise"])); dust(g, t, -.9 * 4 * r * (1 - r) + .03, .8); g.line([(-7.2, -2.55 - 7 * r), (7.2, -2.55 - 7 * r)], C["edge"], .06); y = self.YS + 8 * (1 - r)
        if y < 5: g.rect(self.XE, y - .2, 8, y, C["wood"] * 1.5, 1, 0, .05); g.line([(self.XE, y), (8, y)], C["pale"], .05, .8, .3)
        for i in range(7): u = float(np.clip(v["out"] * 1.5 - .16 * i, 0, 1)) if i < 4 else 0; yy = y + 1.36 - 6.5 * u * u; (note(g, self.XE + (i + .5) * self.D, yy, self.SZ, 1, i + 9, t, 0., (.9 if i % 2 else -.9) * u) if y < 5 and u < 1 else None)
        for k in range(4): x, yy, turn = self.spot(k, v); note(g, x, yy, self.SZ, 1, k, t, 1., turn)


class Window(Canvas):
    """The whole shelf: four gold notes, a dark gap, the window. ask: a question looks into the gap and finds nothing."""
    base = dict(h=0., ask=0.); D, SZ, YS = 1.12, 2.15, -1.9
    def draw(self, g, v, t):
        D = self.D; X = lambda s: -6.7 + (s + .5) * D; h = v["h"] + t * .9; g.rect(-6.8, self.YS - .2, 6.8, self.YS, C["wood"] * 1.5, 1, 0, .05); g.line([(-6.8, self.YS), (6.8, self.YS)], C["pale"], .05, .8, .3); xg0, xg1 = X(3.6), X(7.4); g.rect(xg0, self.YS + .05, xg1, 2.0, C["void"] * .4, .9, 0, .1)
        for m in range(int(h), int(h) + 9):
            s = 8 + m - h; a = 1 if s > 7.5 else max(0., (s - 6.6) / .9); y = self.YS + .78 - 1.8 * (1 - a) ** 2
            if a > 0: note(g, X(s), y, self.SZ, a, m, t)
        for k in range(4): note(g, X(k), self.YS + .78, self.SZ, 1, k, t, 1.)
        q = v["ask"]
        if q > .01: x = (xg0 + xg1) / 2 + 1.5 * np.sin(t * 1.6); g.poly([(5.7, 2.6), (6.1, 2.35), (x + .75, self.YS), (x - .75, self.YS)], C["orange"], .28 * q, .4); g.line([(5.9, 2.5), (x, self.YS)], C["orange"], .06, q, .8)


def bent(g, x, y, s, a):
    """The sign of a line break."""
    g.line([(x + .5 * s, y + .5 * s), (x + .5 * s, y - .2 * s), (x - .4 * s, y - .2 * s)], C["gold"], .15 * s, a, .6); g.poly([(x - .7 * s, y - .2 * s), (x - .28 * s, y + .12 * s), (x - .28 * s, y - .52 * s)], C["gold"], a, .5)


class Pages(Canvas):
    """The first four words, large, and the long book that streams past below. lost: the four are missing and the book turns red. cen: only the four remain. brk: line breaks instead of words."""
    base = dict(lost=0., cen=0., brk=0., speed=0.); W = 3.05
    def spot(self, k): c = self["cen"]; return -4.95 + 3.3 * k, 2.35 - 2.35 * c, 1 - .85 * self["lost"]
    def word(self, k): x, y, a = self.spot(k); return x, y - .22, a * max(0, 1 - 2.2 * self["brk"])
    def fresh(self, dt=0.): self.v["speed"].increment_value(dt * (4.2 - 2.4 * self["lost"])); return super().fresh(dt)
    def draw(self, g, v, t):
        c = v["cen"]; h = .72 + .75 * c; b = 1 - c
        if b > .01:
            p = v["speed"]; k0 = int(np.floor(p / 3.5))
            for k in range(k0 - 1, k0 + 6):
                x = -6.4 + 3.5 * k - p + 1.2; red = v["lost"] * (.55 + .45 * np.sin(t * 9 + k * 2)); g.rect(x - 1.55, -3.55, x + 1.55, .95, C["pale"] * .30, b, .02, .08, C["edge"], .03, b)
                for r in range(11): z = 1.0 + 1.5 * float(hsh(k, r, 3)); g.rect(x - 1.25, .45 - .355 * r, x - 1.25 + min(z, 2.5), .59 - .355 * r, mixc(C["pale"] * .75, C["red"], red), b * .85, .15 * red, .03)
        for i in range(4):
            x, y, a = self.spot(i); g.rect(x - 1.52, y - h, x + 1.52, y + h, C["panel"] * 1.2, a, 0, .14, C["gold"], .07, a); u = (t * .5 - i * .2) % 2.2
            if u < 1: g.rect(x - 1.52, y - h, x + 1.52, y + h, C["gold"], .16 * a * np.sin(np.pi * u), .5, .14)
            if v["brk"] > .01: bent(g, x, y, .62 + .3 * c, a * max(0, 2 * v["brk"] - 1))


class Field(Canvas):
    """1,024 notes at once, one of them gold. drop: it falls out. bad: all the others turn red."""
    base = dict(drop=0., bad=0.); NX, NY = 64, 16; BOX = (-6.8, -3.6, 6.8, 3.7)
    def draw(self, g, v, t):
        nx, ny = self.NX, self.NY; i, j = np.mgrid[0:ny, 0:nx]; q = hsh(i, j); z = (.62 + .2 * q + .14 * np.sin(t * 2 + 30 * q))[..., None]; red = v["bad"] * (.55 + .45 * np.sin(t * 8 + 40 * q))[..., None]; a, b = (mixc(C[n] * z, C["red"] * (.55 + .5 * q[..., None]), red) for n in ("teal", "violet")); a[0, 0] = b[0, 0] = NIGHT
        col = np.stack([a, b], 2).reshape(ny, nx * 2, 3); shake = v["bad"] * .05; g.tiles(col, (self.BOX[0] + shake * np.sin(t * 31), self.BOX[1] + shake * np.sin(t * 27), self.BOX[2] + shake * np.sin(t * 31), self.BOX[3] + shake * np.sin(t * 27)), .2, 1, .10 + .15 * v["bad"])
        d = v["drop"]; pulse = 1 + .12 * np.sin(t * 5); s = .95 * pulse + 5.4 * float(ease(0, .55, d)); note(g, -6.69 + 5.2 * float(ease(0, .6, d)), 3.47 - 2.4 * float(ease(0, .5, d)) - 9 * max(0, d - .55) ** 1.6 * 2.2, s, 1, 0, t, 1., -2.2 * d)


BOOK = "having little or no money in my".split(); FIVE = "purse pocket hand house bank".split(); _w = [.95 + .31 * len(b) for b in BOOK]; _x = np.cumsum([0] + [q + .18 for q in _w])
NOISE = "the of whilst Jan and and green seven ( to upon Mr. was the salt ; none it over ten by , of of went Ohio but as three the or hat ) lamp for so in ; blue is with at not ... he ours me 41".split()
class Guess(Canvas):
    """The words so far, large, and the next one that has to be guessed. h: how many words have come. five: the candidates appear. storm: any word at all."""
    base = dict(h=1., five=0., storm=0., up=0.)
    def at(self, i): h = self["h"]; return 2.75 - float(np.interp(h, range(len(_x)), _x)) + _x[i]
    def there(self, i): return float(np.clip((2.97 - self.at(i) - _w[i]) * 2.5, 0, 1))          # a word comes out of the gold field
    def word(self, i): return self.at(i) + _w[i] / 2, 2.0 - 2.4 * (1 - self["up"]), self.there(i)
    def card(self, i): return -5.4 + 2.7 * i, -1.65, float(np.clip(self["five"] * 5 - i, 0, 1)) * (1 - min(1, 3 * self["storm"]))
    def noise(self, i): return -5.95 + 1.7 * (i % 8), .32 - .72 * (i // 8), float(np.clip(self["storm"] * 60 - 14 - 40 * float(hsh(i, 4)), 0, 1))
    def draw(self, g, v, t):
        lo = 2.4 * (1 - v["up"])
        for i in range(len(BOOK)):
            x = self.at(i); a = self.there(i); (g.rect(x, 1.4 - lo, x + _w[i], 3.0 - lo, C["panel"], a, 0, .14, C["edge"], .05, a) if x > -11 else None)
        z = .5 + .5 * np.sin(t * 5); hot = mixc(C["gold"], C["red"], min(1, 3 * v["storm"])); g.rect(3.0, 1.4 - lo, 6.6, 3.0 - lo, hot, .10 + .12 * z, .4 * z, .14, hot, .08, 1)
        for i in range(5):
            x, y, a = self.card(i); y0 = -2.6; up = .5 + .5 * a; g.rect(x - 1.24, y0, x + 1.24, y0 + 2.3 * up, C["panel"], a, 0, .12, C["gold"], .05, a); g.line([(x, y0 + 2.3), (4.8, 1.35)], C["gold"], .04, .5 * a, .5); u = (t * .8 - i * .17) % 1; g.dots([4.8 + (x - 4.8) * u], [1.35 + (y0 + 2.3 - 1.35) * u], C["gold"], a * np.sin(np.pi * u), 5, .9)
        if v["storm"] > .05:
            for i in range(48): x, y, a = self.noise(i); f = float(hsh(i, np.floor(t * 5 + 3 * hsh(i, 1)), 7)); g.rect(x - .8, y - .2, x + .8, y + .44, C["red"], a * (.10 + .32 * f * f), .25 * f, .08)


# ------------------------------------------------------------------ the big grid
class BigGrid(Canvas):
    """rows: how many rows are there. band: everything but the last words goes dark. edge: the first column stays lit, in gold. picks: single squares, or blocks of them. s: how far along the diagonal we are."""
    base = dict(rows=1e6, band=0., edge=0., picks=0., blocks=0., s=0., wide=7., cur=1e6); N, BOX = 48, (-6.7, -3.45, 6.7, 3.6)
    def draw(self, g, v, t):
        N = self.N; x0, y0, x1, y1 = self.BOX; s = v["s"]; k, f = int(np.floor(s)), s - np.floor(s); i, j = np.mgrid[0:N + 1, 0:N + 1]; r, c = i + k, j + k; dw, dh = (x1 - x0) / N, (y1 - y0) / N; d = r - c; q = hsh(r, c); near = np.exp(-np.maximum(d, 0) / 2.2)
        val = .035 + .30 * hsh(r, c, 1) ** 9 + .62 * near * (.35 + .65 * q); val = np.where((c == 0) & (r > 0), .55 + .3 * q, val); away = ease(-1.2, .8, d - v["wide"]); val = val * (1 - v["band"] * away * .97)
        pick = np.zeros_like(val)
        if v["picks"] > 0: pick = (hsh(r, c, 5) < .055) * (d > v["wide"]) * v["picks"] * (i <= np.floor(v["cur"]))
        if v["blocks"] > 0: pick = np.maximum(pick, (hsh(r // 2, c // 5, 6) < .10) * (d > v["wide"]) * v["blocks"])
        val = np.maximum(val, pick * (.72 + .2 * np.sin(t * 3 + 40 * q))); val = val * (.93 + .07 * np.sin(t * 2.2 + 50 * q)); seen = (d >= 0) * np.clip(v["rows"] - r, 0, 1)
        col = mixc(C["void"], C["lit"], np.clip(val, 0, 1)[..., None] ** .8); col = np.where((pick > .02)[..., None], mixc(col, C["tealhi"], np.clip(pick, 0, 1)[..., None]), col); col = mixc(NIGHT * 1.05, col, seen[..., None].astype(float)); b = (x0 - f * dw, y1 + f * dh - (N + 1) * dh, x1 - f * dw + dw, y1 + f * dh); g.tiles(col, b, .14); g.lampgrid(val * seen, b, C["warm"], .28)
        if v["cur"] < N:
            row = int(np.floor(v["cur"])); y = y1 - (row + .5) * dh + f * dh; e = x0 + (row + 1) * dw - f * dw; g.rect(x0, y - .62 * dh, e, y + .62 * dh, C["orange"], .16, .3, .03, C["orange"], .04, 1)
            for m in np.where(pick[row] > .02)[0]: xx = x0 + (m + .5 - f) * dw; g.rect(xx - .8 * dw, y - 1.0 * dh, xx + .8 * dw, y + 1.0 * dh, C["tealhi"], 1, 1., .05)
        if v["rows"] < N - .5 and k == 0: y = y1 - v["rows"] * dh; g.line([(x0, y), (x0 + min(v["rows"], N) * dw, y)], C["orange"], .05, 1, 1.)
        for bx in ((-7.4, -4.2, x0, 4.2), (x1, -4.2, 7.4, 4.2), (-7.4, y1, 7.4, 4.2), (-7.4, -4.2, 7.4, y0)): g.rect(*bx, NIGHT, 1, 0, 0)
        if v["edge"] > .01:
            e = v["edge"]; z = .72 + .28 * hsh(np.arange(N + 1) + k, 7)[:, None, None] * np.ones((1, 2, 1)); g.rect(x0 - .05, y0, x0 + 2 * dw + .05, y1, NIGHT, e, 0, 0); b = (x0, y1 + f * dh - (N + 1) * dh, x0 + 2 * dw, y1 + f * dh); g.tiles(C["gold"] * z, b, .14, e); g.lampgrid(z[..., 0], b, C["gold"], .8 * e); g.rect(-7.4, y1, 7.4, 4.2, NIGHT, 1, 0, 0); g.rect(-7.4, -4.2, 7.4, y0, NIGHT, 1, 0, 0)


# ------------------------------------------------------------------ the wall
RAW = json.loads((DATA / "wall.json").read_text()); WORDS = RAW["words"]; HEADS = np.array(RAW["heads"]); LAST = HEADS[:, -1].mean(0); CUPS = float(LAST[8] + LAST[11])
AC, DN, M = 16, 9, 13
def _tile():
    """Every head's rows 2 to 13 (the first word can only look at itself), laid out as one table. -1: nothing, -2: hidden by the mask."""
    a = np.full((DN * M, AC * (M + 1)), -1.)
    for k in range(144):
        r, c = divmod(k, AC); b = np.where(np.tri(M, dtype=bool), HEADS[k], -2.)[1:]; a[r * M:r * M + 12, c * (M + 1):c * (M + 1) + 13] = b
    return a[:-1, :-1]
FLAT = _tile(); BLOCK = (np.arange(FLAT.shape[0])[:, None] // M * AC + np.arange(FLAT.shape[1])[None] // (M + 1)) // 12; EDGE = np.broadcast_to(np.arange(FLAT.shape[1]) % (M + 1) == 0, FLAT.shape)

NEAR = (-3.0, -3.15, 3.7, 3.035); _m = [(abs(HEADS[k][1:, 0].mean() - .62) + 2 * (HEADS[k][1:, 1:].max() < .4) + .02 * abs(k // AC - 4) + .02 * abs(k % AC - 8), k) for k in range(144) if (HEADS[k][1:].argmax(1) == 0).all()]; ONE = min(_m)[1]          # a head whose first column wins in every row, with something to see beside it
BLOCK1 = (np.arange(FLAT.shape[0])[:, None] // M == ONE // AC) & (np.arange(FLAT.shape[1])[None] // (M + 1) == ONE % AC)


class Wall(Canvas):
    """show: blocks 1 to 12 come in. gold: the first column in gold. dim: everything else goes dark. zoom: up to one head."""
    base = dict(show=0., gold=0., dim=0., veil=0., zoom=0.); BOX = (-6.92, -3.42, 6.92, 3.78)
    def box(self, u):
        x0, y0, x1, y1 = self.BOX; r, c = divmod(ONE, AC); n, m = FLAT.shape; a = (x0 + (x1 - x0) * c * (M + 1) / m, y1 - (y1 - y0) * (r * M + 12) / n, x0 + (x1 - x0) * (c * (M + 1) + 13) / m, y1 - (y1 - y0) * r * M / n); w = (NEAR[2] - NEAR[0]) / (a[2] - a[0]); f = w ** u; e = (f - 1) / (w - 1); q = [mixc(p, n, e) for p, n in zip(a, NEAR)]; return tuple(q[k % 2] + (self.BOX[k] - a[k % 2]) * f for k in range(4))
    def draw(self, g, v, t):
        box = self.box(v["zoom"])
        on = np.clip(v["show"] - BLOCK, 0, 1) * np.where(BLOCK1, 1, 1 - .88 * v["zoom"]); a = np.clip(FLAT, 0, 1); z = a ** .62; q = order(*FLAT.shape); sheen = 1 + .10 * np.sin(t * 2.4 + 6 * q) ; x = (np.arange(FLAT.shape[1]) / FLAT.shape[1])[None]; y = (np.arange(FLAT.shape[0]) / FLAT.shape[0])[:, None]; wave = np.exp(-((x + .5 * y - (t * .33) % 2.1 + .3) / .10) ** 2)
        other = z * (1 - .84 * v["dim"]) * sheen; col = mixc(C["void"], C["lit"], np.clip(other, 0, 1)[..., None]); e = np.clip(z * (sheen + .30 * wave * v["gold"]), 0, 1); col = np.where(EDGE[..., None], mixc(mixc(C["void"], C["lit"], e[..., None]), mixc(C["void"], C["gold"], e[..., None]), v["gold"]), col); col = np.where((FLAT > -1.5)[..., None], col, C["void"] * .92); col = np.where((FLAT == -1)[..., None], NIGHT, mixc(NIGHT, col, on[..., None])) * (1 - .8 * v["veil"]) + NIGHT * .8 * v["veil"]
        col = np.where(BLOCK1[..., None], col, mixc(col, NIGHT, .75 * v["zoom"])); g.tiles(col, box, .12); g.lampgrid(np.where(EDGE, a, 0) * on * (.35 + .65 * v["gold"]) + np.where(EDGE, 0, a) * on * .35 * (1 - v["dim"]), box, mixc(C["warm"], C["gold"], v["gold"]), (.75 + .5 * v["gold"]) * (1 - .8 * v["veil"]))


# ------------------------------------------------------------------ the corridor
HOR, DEEP, CW, RL = .1, 3.3, .46, .55
_px = {}
def _rays(g):
    if g.h not in _px:
        y, x = np.mgrid[0:g.h, 0:g.w].astype(np.float32); yy = 4 - (y + .5) / g.s; xx = (x + .5) / g.s - 7.1111; d = np.maximum(np.abs(yy - HOR), .05); z = DEEP / d; _px[g.h] = (z, xx * z / 3.3, yy > HOR, np.clip((d - .05) / .25, 0, 1) * np.exp(-z / 16))
    return _px[g.h]


class Corridor(Canvas):
    """cam: how far we've walked. all: light on every note. ask: an orange light runs out to this depth. scout: the same for the pale light; behind it the picks of `seed` stay lit, ahead of it those of seed - 1.
    beams: the heads look at the picks. small: every note has a small second one. dark: the rest fades."""
    base = dict(cam=0., all=.55, ask=0., scout=0., pick=0., seed=1., beams=0., dark=0.); SHARE = 1 / 62.5
    def draw(self, g, v, t):
        z, X, up, fog = _rays(g); V = z + v["cam"]; j = np.floor(X / CW); i = np.floor(V / RL); fu, fv = X / CW - j, V / RL - i; side = np.where(up, 500., 0.); q = hsh(i, j + side, 2); size = CW / z * g.s * .9
        soft = lambda f, lo, hi, p: np.clip((np.minimum(f - lo, hi - f)) * p + .5, 0, 1); pv = RL * 3.3 / (z * z) * g.s; m = soft(fv, .12, .88, np.minimum(pv, 60)); m = np.where(pv < 2.5, .6, m); ke = soft(fu, .10, .48, size) * m; va = soft(fu, .54, .88, size) * m * (fv < .75 * (pv > 3) + 2 * (pv <= 3))
        base = v["all"] * (.45 + .40 * q + .08 * np.sin(t * 1.5 + q * 30)) * (1 - .8 * v["dark"]); lit = np.zeros_like(z)
        if v["pick"] > 0:
            s = v["seed"]; now = hsh(i, j + side, 10 + s) < self.SHARE; old = hsh(i, j + side, 9 + s) < self.SHARE; lit = np.where(z < v["scout"], now, old * (s > 1.5)) * v["pick"]
        flash = lambda at: np.exp(-((z - at) / (.10 * at + .12)) ** 2) if at > .01 else 0.
        a, sc = flash(v["ask"]), flash(v["scout"]) if v["scout"] < 40 else 0.; L = base + 1.5 * lit * (.85 + .15 * np.sin(t * 4 + q * 20)) + .25 * a + .6 * sc
        for c in range(3): g.add[..., c] += (fog * L * (ke * C["teal"][c] + va * C["violet"][c]) + fog * (ke + va) * (1.0 * a * C["orange"][c] + .45 * sc * C["warm"][c] + .55 * lit * C["lit"][c])).astype(np.float32)
        g.used = True; gl = (fog * (1.2 * a + .7 * sc + 1.6 * lit))[::4, ::4][:g.lh, :g.lw]
        for c in range(3): g.lamp[..., c] += (gl * mixc(C["warm"][c], C["orange"][c], float(v["ask"] > .01))).astype(np.float32) * .5
        if v["beams"] > .01: self.heads(g, v, t)
    def heads(self, g, v, t):
        ii, jj = np.meshgrid(np.arange(int(v["cam"] / RL) + 2, int((v["cam"] + 15) / RL)), np.arange(-46, 47)); n = 0
        for side in (0., 500.):
            hit = hsh(ii, jj + side, 10 + v["seed"]) < self.SHARE
            for i, j in zip(ii[hit], jj[hit]):
                z = (i + .5) * RL - v["cam"]; x = (j + .4) * CW * 3.3 / z; y = HOR + (1 if side else -1) * DEEP / z
                if abs(x) > 6.9 or z < .9 or z > v["scout"]: continue
                n += 1; f = .30 + .25 * np.sin(t * 5 + n); g.line([(0, -4.3), (x, y)], C["orange"], .022, v["beams"] * f * min(1, 4 / z + .3), .5); g.dots([x], [y], C["orange"], v["beams"], 5 * min(1.3, 2.5 / z + .3), 1.)


# ------------------------------------------------------------------ plain charts, cairo-made
def column(g, x, w, y0, h, col=None, a=1., lamp=.25, t=0.):
    if h > .005: g.rect(x - w / 2, y0, x + w / 2, y0 + h, C["ink"] * .93 if col is None else col, a, lamp, .05); u = (t * .5 + x * .13) % 1.4; g.line([(x - w / 2 + .05, y0 + h * min(1, u)), (x + w / 2 - .05, y0 + h * min(1, u))], C["hot"], .03, a * .35 * (u < 1), .5)
def floor(g, x0, x1, y): g.line([(x0, y), (x1, y)], C["edge"], .05)


def follow(make):
    """A label whose text or place follows a number. make() returns (words, x, y, size, colour)."""
    g = VGroup().set_z_index(6); last = [None]
    def paint(q):
        n = make()
        if n != last[0]: last[0] = n; q.become(label(*n)); q.set_z_index(6)
    g.add_updater(paint); paint(g); return g


class Look(Sc):
    def next(self, c, *labels, t=.14):
        """The old picture leaves completely, then the next one comes."""
        old = [m for m in self.mobjects]
        if old: self.swap(t=.1)
        self.play(c.come(t), *[FadeIn(m) for m in labels], run_time=t); return c


def endcard(scene, title, end):
    nx, ti = label("Next", 0, .75, 27, DIM), label(title, 0, -.25, 50, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.25); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.45)


# ------------------------------------------------------------------ 1.7's suitcase
def _suitcase():
    s = (HERE.parents[1] / "01-07-the-suitcase-problem" / "scenes" / "kit.py").read_text(); part = lambda a, b: s[s.index(a):s.index(b)]
    env = dict(globals()); env.update(NODE="#1B1F2B", SHELL="#2B3142", WIRE="#59617A", mix=lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1))), rgb=lambda c: np.array(ManimColor(c).to_rgb()))
    tail = s[s.index("# ---- the suitcase"):]; end = tail.index("def still(self)"); end = tail.index("\n", end); exec(part("def lamp(", "def packer(") + "\n" + tail[:end], env); return env["Case"]
Case = _suitcase()
