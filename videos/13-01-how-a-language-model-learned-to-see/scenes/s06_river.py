"""13.1, scene 6: a table of numbers as translator, and tiles that lie among the words."""
from kit import *

T = dict(a1=0.4, b1=11.7, c1=23.8, d1=35.2, e1=47.4)
END = 57.3
MUSIC = [(0, .3), (22, .5), (25, .3), (47, .6)]
EYE, LM = Word("the eye", 58, CREAM), Word("the language model", 52, CREAM); DOG = Word("dog", 56, INK); TRA = Word("a translator", 50, CREAM); ONE = Word("one table of numbers", 50, CREAM); SRC = small("Liu et al. 2023, LLaVA"); QU = Word("?", 150, GOLD)
STR = [Word(s, 56, INK) for s in ("What", "is", "this?")]; SWS = [Word(s, 50, INK) for s in ("What", "is", "on", "the", "windowsill")]; ONLY = Word("only this changes", 46, CREAM); E2, L2 = Word("eye", 48, CREAM), [Word(s, 44, CREAM) for s in ("language", "model")]
ROUND = [(0, ("dog", "cat", "boat"), (.14, .52, .22), 0), (4, ("boat", "bowl", "dog"), (.33, .40, .15), 1), (6, ("oranges", "chair", "cat"), (.56, .22, .10), 2), (5, ("lighthouse", "boat", "tree"), (.78, .10, .05), 3)]; CP = [Word(s, 58, CREAM) for s in ("a ____ on a red chair", "a ____ in a harbour", "____ in a bowl", "a ____ at night")]; ROUND = [(*r[:3], CP[r[3]]) for r in ROUND]; RW = {s: Word(s, 42, CREAM) for r in ROUND for s in r[1]}
SLIP = [Word(s, 54, "#3A2430") for s in ("“A dog asleep", "on a red chair.”")]; ASK = [Word(s, 54, CREAM) for s in ("What is standing", "on the windowsill?")]; CAPT = Word("a caption", 38, "#8A6E5A")
JUG = ((3, 12), (4, 12)); TILES = ((3, 2), (6, 3), FT, *JUG, (10, 6), (13, 3))


def table(c, x, y, w, h, t, a=1., move=0., nx=9, ny=12, hot=0.):
    """The translator: a wooden frame round a table of numbers."""
    if a < .01: return
    hot > .01 and glow(c, x, y, .9 * h, LAMP, .6 * hot); rect(c, x + .1, y - .14, w + .4, h + .4, "#000000", .35 * a); box(c, x, y, w + .4, h + .4, .12, "#8A6426", a); box(c, x, y, w + .12, h + .12, .05, "#2A1C22", a)
    for i in range(nx):
        for j in range(ny): q = U[nx * j + i]; rect(c, x - w / 2 + (i + .5) * w / nx, y - h / 2 + (j + .5) * h / ny, w / nx * .86, h / ny * .82, heat(clip(.5 + .45 * sin(6 * q[0] + (.25 + 3.2 * move) * t * (.4 + q[1])))), a)
def lock(c, x, y, a=1.):
    if a > .01: c.new_path(); c.arc(x, y + .16, .15, 0, PI); ink(c, "#D9B481", a); c.set_line_width(.07); c.stroke(); box(c, x, y, .46, .36, .06, BRASS, a, "#6E4E1E", .025); disc(c, x, y, .05, "#3A2812", a)
def dial(c, x, y, r, an, a=1.): disc(c, x, y, r, NIGHT, .75 * a); c.new_path(); c.arc(x, y, r, 0, 7); ink(c, BRASS, a); c.set_line_width(.06); c.stroke(); arrow(c, x, y, r * .82, an, .12, a=a); disc(c, x, y, .1, BRASS, a)


class River(Film):
    T, END, sid = T, END, "s06_river"
    def rooms(self, m, c, t):
        k = self.k; o = k(t, "a1", "our", d=-.3, s=.9); d = k(t, "a1", "directions", s=1.2); tr = k(t, "a1", "translator", d=-.2); two = k(t, "a1", "2")
        with cam(c, lerp(-1.6, 0, o), 0, lerp(1.22, 1.0, o)):
            hall(m, c, t, dim=.1, win=False); fade(c, 7.6, .85, 13, 6.35, [(0, "#6A3A34", 1), (.6, "#8A5040", 1), (1, "#6E3E36", 1)]); [line(c, [(x_, 3.9), (x_, -2.3)], .05, "#5A302C", .35) for x_ in np.arange(1.6, 9, .55)]; rainy(c, 7.2, .95, 2.1, 5.4, t); glow(c, 4.2, 3.4, 5, "#FFC978", .35); rect(c, .55, 2.0, 1.0, 9, "#3E2A22"); rect(c, .55, -.35, 1.9, 5.3, "#7C5533"); rect(c, .55, -.45, 1.5, 5.1, "#20151A"); glow(c, .55, -.6, 2.2, LAMP, .30 + .1 * sin(2 * t) + .4 * tr)
            framed(c, 0, -5.68, .75, 2.05, t=t, lamp=False)
            f = k(t, "a1", "something", s=.8); X, Y, r = -2.72, .25, 1.68; dial(c, X, Y, r, .95 + .05 * sin(t)); e = (X + 1.25 * r * np.cos(.95), Y + 1.25 * r * sin(.95)); tilebox(c, 0, FT, -5.6, -1.75, 1.2, f); f > .01 and thread(c, bez((-4.95, -1.7), (X - .3, Y - .75), (0, -.2), f), .05, "#FFD98A", f, .2); [disc(c, *bez((-4.95, -1.7), (X - .3, Y - .75), (0, -.2))[int((.6 * t + n / 3) % 1 * 39)], .07, "#FFF1C4", f) for n in range(3)]; p = k(t, "a1", "words"); wtile(c, DOG, *e, 1.5, .85, p, .4)
            q = 3.75 + .06 * sin(1.2 * t); dial(c, 4.05, .25, r, lerp(.95, q, d), o); s = lerp(.95, q, d); wtile(c, DOG, 4.05 + 1.25 * r * np.cos(s), .25 + 1.25 * r * sin(s), 1.5, .85, o, .15)
            plate(c, EYE, -4.6, lerp(2.55, 3.0, o), 1); plate(c, LM, 4.15, 3.0, o, .74); QU.draw(c, .55, .1 + .06 * sin(2 * t), .8, tr * (1 - two)); 
            two > .01 and thread(c, [(-.75 - .3 * two, -1.9), (2.2 * two, -1.9)], .08, "#FFD98A", two, .28)
        plate(c, TRA, .55, -2.85, tr); note(c, ILL, -1)
    def one(self, m, c, t):
        k = self.k; g = k(t, "b1", "small", d=-.3, s=.8); t0 = self.t("b1", "every", d=-.2); hall(m, c, t, dim=.25, win=False); px, py, s = -4.55, .95, 4.3; X, Y = 2.6, .75; rect(c, 0, -2.75, 26, 1.45, "#1C141A", .9); rect(c, 0, -2.02, 26, .05, "#C99866")
        framed(c, 0, px, py, s, t=t, lamp=False); xs = [-5.95 + 1.05 * i for i in range(7)]
        for i, w in enumerate(STR): W = w.w + .42; x = .55 + sum(v.w + .54 for v in STR[:i]) + W / 2 + .55; wtile(c, w, x, -2.75, W, 1.0, 1, .15)
        for i, rc in enumerate(TILES):
            u = (t - t0 - .52 * i) / 2.6
            if not 0 < u: continue
            p = (px + (rc[1] - 6.5) * s / 14, py + (6.5 - rc[0]) * s / 14); e1, e2 = ease(0, .42, u), ease(.55, 1, u); land = u >= 1
            if u < .5: x, y = lerp(p[0], X - .7, e1), lerp(p[1], Y, e1) + .5 * sin(PI * e1); tilebox(c, 0, rc, x, y + .9 * e1, lerp(s / 14, .9, e1)); column(c, x, y - .55 * e1, .75, 1.8 * e1, tilev(rc, n=9), 1, 1, warmdot)
            else: x, y = lerp(X + .7, xs[i], e2), lerp(Y, -2.75, e2) + 1.1 * sin(PI * e2) * (1 if i > 2 else .4); up = clip((u - 1) * 2); column(c, x, lerp(y, -1.0, 0), .55, lerp(1.3, .95, e2), U[(31 * i + np.arange(9)) % 600, 2], 1 - e2 * e2, 1); tilebox(c, 0, rc, x, y, .98, e2)
        gone = 0; table(c, X, Y, 2.9, 3.4, t, max(g, 0), .5 * k(t, "b1", "goes"), hot=.5 * k(t, "b1", "through") * (1 - k(t, "b1", "strip"))); plate(c, ONE, 2.6, 3.25, k(t, "b1", "numbers", d=-.5)); note(c, SRC, 1, k(t, "b1", "2023")); note(c, ILL, -1)
        if g < .99: QU.draw(c, X, Y, 1, 1 - g)
    def train(self, m, c, t):
        k = self.k; t0 = self.T["c1"] - .3; bl = self.t("c1", "blame", d=-.3); ch = k(t, "c1", "only"); hall(m, c, t, dim=.35, win=False); L = 2.55; n = int(clip((t - t0) / L, 0, 3)); u = (t - t0) - n * L; i, ws, vs, cp = ROUND[n]; cyc = clip((u - 1.5) / .95) if t > bl or n > 0 else 0; a = ease(0, .4, u); y = 1.25
        rect(c, 0, y, 13.6, .10, "#C99866", .7); old = ROUND[n - 1][0] if n else i; framed(c, old, -5.45, y, 2.35, lamp=False); framed(c, i, -5.45, y, 2.35, a if n else 1, lamp=False)
        for x, w in ((-2.75, 2.0), (2.75, 2.3)): box(c, x + .06, y - .1, w, 3.9, .2, "#000000", .35); box(c, x, y, w, 3.9, .2, mix("#3A2A3A", "#2A2028", ch), 1, "#C99866", .05); lock(c, x, y - 1.25, k(t, "c1", "first"))
        E2.draw(c, -2.75, y + .25, 1.55, room=1.75); [L2[j].draw(c, 2.75, y + .55 - .62 * j, 1.4, room=2.05) for j in (0, 1)]; table(c, 0, y, 1.95, 3.5, t, 1, cyc if t > bl else .1, 7, 9, hot=ch * (.6 + .3 * sin(4 * t)))
        q = (u * 1.5) % 1.0
        if u < 1.4: X = lerp(-4.3, 4.0, ease(0, 1.3, u)); glow(c, X, y, .7, "#FFF1C4", .9); disc(c, X, y, .10, "#FFFFFF")
        box(c, 5.5, y, 2.75, 3.9, .2, "#241A20", .85)
        for j, (w, v) in enumerate(zip(ws, vs)):
            Y = 2.5 - 1.25 * j; g = ease(.9, 1.4, u) if u < L else 1; RW[w].draw(c, 4.3, Y + .30, 1, 1, "#FFFFFF" if j == 0 else SOFT, left=True, room=2.35); rect(c, 5.5, Y - .18, 2.4, .32, "#1A1018", .8); rect(c, 4.3 + 1.2 * v * g, Y - .18, 2.4 * v * g, .32, "#F5F5F5", 1 if j == 0 else .55)
        if cyc > .01:
            X = lerp(5.6, -3.6, ease(0, 1, cyc)); thread(c, [(5.6, -1.10), (X, -1.10)], .12, "#F5F5F5", 1, .4)
        plate(c, wd("blame", 44, CREAM), 5.3, -1.85, k(t, "c1", "blame") * (1 - ch)); plate(c, ONLY, 0, -1.85, ch); plate(c, cp, 0, -2.95, 1 if n else ease(.2, .6, u), pop=False); note(c, ILL, -1)
    def slip(self, m, c, t):
        k = self.k; w = k(t, "d1", "writing", s=.8); r = k(t, "d1", "reads", s=.6); q = k(t, "d1", "whats", d=-.2); x_ = k(t, "d1", "doesnt", d=-.1, s=.6); z = 1 + .005 * (t - self.T["d1"]); px, py, s = -3.55, .25, 5.4
        with cam(c, -.6 * (z - 1), 0, z): hall(m, c, t, dim=.3, win=False); framed(c, 0, px, py, s, t=t, lamp=False); glow(c, px + .24 * s, py + .13 * s, 2.0, "#FFE9A0", (.18 + .12 * sin(3 * t)) * q)
        X = lerp(-3.5, 3.6, ease(0, 1, w)); Y = 1.75 - .25 * r * sin(PI * r)
        if w > .01:
            with at(c, X, Y, .3 + .7 * w, .02 * sin(1.3 * t) - .02): box(c, .08, -.1, 5.6, 2.5, .08, "#000000", .35 * w); box(c, 0, 0, 5.6, 2.5, .08, CREAM, w); CAPT.draw(c, 0, .85, 1, w); [SLIP[j].draw(c, 0, .20 - .72 * j, 1, w, room=5.1) for j in (0, 1)]; x_ > .01 and line(c, [(-2.5, -1.0), (-2.5 + 5.0 * x_, -1.0 + 2.0 * x_)], .13, "#D8412F", .95)
        if q > .01: box(c, 3.6, -1.45, 5.6, 1.9, .2, NIGHT, .92 * q, CREAM, .05); [ASK[j].draw(c, 3.6, -1.08 - .75 * j, 1, q, room=5.1) for j in (0, 1)]
        note(c, ILL, -1)
    def strip(self, m, c, t):
        k = self.k; ri = k(t, "e1", "strip", s=3.4); TL = TILES[1:6]; lk = self.t("e1", "look"); jug = k(t, "e1", "any", d=-.3); one = k(t, "e1", "just"); hall(m, c, t, dim=.25, win=False); rect(c, 0, -2.75, 26, 1.45, "#1C141A", .92); rect(c, 0, -2.02, 26, .05, "#C99866")
        gap = .10; q_ = (13.3 - 5 * .94 - 9 * gap - 5 * .3) / sum(w.w for w in SWS); W = [.94] * 5 + [w.w * q_ + .3 for w in SWS]; x = -(sum(W) + gap * (len(W) - 1)) / 2; xs = []
        for w in W: xs.append(x + w / 2); x += w + gap
        for i, X in enumerate(xs): river(c, X, -2.1, -2.1 + 6.4 * ri, min(.62, W[i] * .7), t, .95 * clip(3 * ri), i, .6 * jug if 2 <= i <= 3 else 0)
        px, py, s = -4.25, 2.0, 3.1; framed(c, 0, px, py, s, t=t, lamp=False); jug > .01 and (glow(c, px + .39 * s, py + .22 * s, 1.1, "#FFE9A0", .75 * jug), box(c, px + (12.5 - 6.5) * s / 14, py + 3 * s / 14, 2 * s / 14, 2 * s / 14, .03, None, jug, "#FFFFFF", .05))
        for i, rc in enumerate(TL): a = ease(.08 * i, .08 * i + .4, t - self.T["e1"] + .5); tilebox(c, 0, rc, xs[i], -2.75 + .4 * (1 - a), .94, a); 2 <= i <= 3 and jug > .01 and box(c, xs[i], -2.75, 1.0, 1.0, .05, None, jug, "#FFE9A0", .07)
        for i, w in enumerate(SWS): wtile(c, w, xs[5 + i], -2.75, W[5 + i], .95, 1, .5 * k(t, "e1", "question") * (i == 4))
        for n in range(5):
            u = ease(lk + .12 * n, lk + .8 + .12 * n, t); j = 4 - n; f = 1 if j in (2, 3) else .35
            u > .01 and thread(c, bez((xs[9], -.55), (xs[j], -.95), (0, .85 + .10 * n), u), .05 + .05 * f * jug, "#FFFFFF" if f < 1 else "#FFE9A0", (.35 + .6 * f * jug) * (1 - .4 * one * (f < 1)), .22 if u > .98 else 0)
        one > .01 and thread(c, bez((xs[9], -.25), (xs[6], -.75), (0, .8), one), .07, "#F5F5F5", one, .25)
        note(c, ILL, -1)
    def shots(self): return [(0, "cut", self.rooms), (self.T["b1"] - .4, "left", self.one), (self.T["c1"] - .4, "left", self.train), (self.T["d1"] - .4, "up", self.slip), (self.T["e1"] - .5, "left", self.strip)]
wd("blame", 44, CREAM)
