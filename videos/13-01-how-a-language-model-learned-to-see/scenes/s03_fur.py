"""13.1, scene 3: what should a tile of fur have to do with the word "dog"?"""
from kit import *

T = dict(a1=0.4, b1=11.0, c1=24.9)
END = 40.6
MUSIC = [(0, .3), (19, .2), (22, .6), (25, .2)]
WS = [Word(s, 60, INK) for s in ("The", "is", "asleep")]; DOG = Word("dog", 70, INK); SAY = [(Word(s, 44, "#3A2430"), x, y, r) for s, x, y, r in (("it barked", 1, 0, -.04), ("to the vet", 1, 0, .03), ("a wet nose", 1, 0, -.03), ("on a lead", 5, 0, .04), ("good boy", 5, 0, -.04), ("its basket", 5, 0, .03))]
QM = Word("?", 260, GOLD); WHY = [Word("Numbers mean nothing", 80, CREAM), Word("until something has learned to read them.", 58, "#FFD98A")]; WRITE = Word("dog?", 40, "#3A2430")
def glyph(c, x, y, s, a=1., t=0.):
    """A word from a language nobody here has heard."""
    for pts in ([(-.3, .3), (-.05, .38), (.1, .15), (-.15, 0), (.05, -.2), (.3, -.1)], [(.15, .4), (.3, .25)], [(-.32, -.05), (-.3, -.35), (.0, -.4), (.25, -.36)], [(-.35, .1), (-.18, .12)]): curve(c, [(x + s * p, y + s * q + .02 * sin(3 * t + p * 9)) for p, q in pts], "#F5F5F5", .09 * s, a)


class Fur(Film):
    T, END, sid = T, END, "s03_fur"
    def slot(self, m, c, t):
        k = self.k; o = k(t, "a1", "put", s=.9); n = k(t, "a1", "between", d=-.3, s=.9); g = k(t, "a1", "go", s=.5); hall(m, c, t, dim=.25)
        with cam(c, 0, -.6, 1.02 + .02 * sin(.5 * t)):
            rect(c, 0, -1.9, 26, 2.1, "#1C141A", .9); rect(c, 0, -.83, 26, .05, "#C99866"); xs = (-5.2, lerp(-.4, 2.9, o), lerp(3.4, 5.25, o))
            for i, w in enumerate(WS): W = max(1.5, w.w + .5) * (.86 if i == 2 else 1); river(c, xs[i], -1.2, 4.5, .85, t, 1, i); wtile(c, w, xs[i], -1.9, W, 1.15, 1)
            for i in range(5): u = ease(.1 * i, .55 + .1 * i, n); x = -3.45 + 1.18 * i; y = lerp(.75 + .12 * sin(2 * t + i), -1.9, u); river(c, x, -1.2, -1.2 + 5.7 * g, .7, t, .9 * clip(3 * g), 5 + i); a = ease(.12 * i, .12 * i + .4, t - .3); tilebox(c, 0, (7 + i // 3, 6 + i), x, y, 1.12, a); column(c, x, y + 1.6, .62, 1.7, tilev((7 + i // 3, 6 + i), n=12), a * (1 - n), 1, warmdot)
        note(c, ILL, -1)
    def two(self, m, c, t):
        k = self.k; z = 1.0 + .03 * ease(0, 8, t - self.t("a1", "but")); hall(m, c, t, dim=.35, wx=9.5); b = self.T["b1"]; w = k(t, "b1", "word", d=-.3); f = k(t, "b1", "fur", s=.8); q = k(t, "b1", "why", s=.8); mu = 1 - .45 * q
        with cam(c, 0, 0, z):
            glow(c, 0, 3.2, 6, LAMP, .28); H = 4.7; sh = lambda v, p: np.clip(v + .13 * sin(2.3 * t + p + np.arange(24) * .9), 0, 1); column(c, -3.7, -.55, 1.95, H, sh(tilev(), 0), 1, clip(t - self.t("a1", "but") + .8), warmdot, .7 * f); column(c, 2.95, -.55, 1.95, H, sh(DOGV, 2), 1, clip(t - self.t("a1", "but") + .8), lit=.7 * w * (1 - f)); tilebox(c, 0, FT, -3.7, 2.75, 1.45, 1); wtile(c, DOG, 2.95, 2.75, 2.1, 1.25, 1, .3 + .3 * w * (1 - f))
            for i, (s, X, Y, r) in enumerate(SAY):
                e = self.t("b1", "company") - .3 + .38 * i; a = ease(e, e + .5, t)
                if a > .01:
                    W = s.w * .82 + .4; R = X > 3.6; X = 4.12 + W / 2 if R else 1.78 - W / 2; x, y = lerp(X + (3 if R else -2.5), X, a), (1.6, .1, -1.4)[i % 3] - (0 if R else .75) + .05 * sin(1.5 * t + i); mu = 1 - (.35 if R else 1) * q
                    with at(c, x, y, 1, r): box(c, .03, -.05, W, .6, .05, "#000000", .35 * a * mu); box(c, 0, 0, W, .6, .05, CREAM, a * mu); s.draw(c, 0, 0, .82, a * mu)
            pr = ease(self.t("a1", "but") + .5, self.t("a1", "but") + 1.2, t) * (1 - ease(self.t("b1", "company") - .8, self.t("b1", "company") - .3, t))
            if pr > .01:                       # both sides send something out, and it never meets
                for n in range(7):
                    y = 1.2 - .62 * n
                    for s, x0 in ((1, -2.6), (-1, 1.85)): v = (.45 * t + U[n, 0] + .5 * (s < 0)) % 1; disc(c, x0 + s * 2.1 * v, y + .12 * sin(5 * v + n), .10, "#E9B27A" if s > 0 else "#F6DDB0", pr * (1 - v) * min(1, 6 * v))
            if f > .01:
                v = tile16()
                for i in range(12): u = clip(1.6 * f - .05 * i) ; X, Y = -6.15 + .72 * (i % 2) + .1 * sin(t + i), 1.9 - .78 * (i // 2) + .06 * sin(1.7 * t + 2 * i); disc(c, X, Y, .29 * u, np.clip(v[(3 * i) % 16, (5 * i) % 16] * (1 + .15 * sin(2 * t + i)) * 1.1, 0, 1)); line(c, [(X + .3, Y), (-4.7, Y * .8 - .1)], .03, "#C99866", .5 * u)
            if q > .01:
                s0 = self.t("b1", "why"); e = clip((t - s0) / 2.2); sink = ease(3.0, 5.0, t - s0); p0, p1 = (-2.55, .3), (lerp(-2.55, 2.35, .86 * ease(0, 1, e)) - .4, .3); ys = lambda x: .3 + .35 * sin(1.6 * x - 2 * t) * (1 - sink) - 3.0 * sink * clip((x + 2.55) / 1.5) ** 1.2 * (1 - .15 * sin(3 * x)); pts = [(x, ys(x)) for x in np.linspace(p0[0], p1[0], 50)]; thread(c, pts, .07, "#F5F5F5", .95); disc(c, *pts[-1], .13, "#F5F5F5"); QM.draw(c, -.5, 1.9 + .06 * sin(2 * t), .5 + .1 * q, q)
        note(c, ILL, -1)
    def alien(self, m, c, t):
        k = self.k; g = k(t, "c1", "word", d=-.3, s=.7); z = 1 + .05 * ease(0, 7, t - self.T["c1"]); say = k(t, "c1", "because", s=.6); hall(m, c, t, dim=.25 + .35 * say)
        with cam(c, 0, -.4, z):
            rect(c, 0, -1.9, 26, 2.1, "#1C141A", .9); rect(c, 0, -.83, 26, .05, "#C99866"); xs = (-4.6, 2.1, 5.0)
            for i, w in enumerate(WS): river(c, xs[i], -1.2, 5, .85, t, 1 - .6 * say, i); wtile(c, w, xs[i], -1.9, max(1.5, w.w + .5), 1.15)
            river(c, -1.0, -1.2, 5, .85, t, .35 * (1 - .6 * say), 9); f = abs(np.cos(PI * g)); c.save(); c.translate(-1.0, -1.9); c.scale(max(f, .04), 1); tilebox(c, 0, FT, 0, 0, 1.5) if g < .5 else (box(c, 0, 0, 1.6, 1.5, .14, "#3A2A20", 1, "#C99866", .05), glyph(c, 0, 0, 1.5, 1, t)); c.restore()
        WHY[0].draw(c, 0, 1.75, 1, k(t, "c1", "numbers")); WHY[1].draw(c, 0, .55, 1, k(t, "c1", "until"), room=12.4); note(c, ILL, -1)
    def nobody(self, m, c, t):
        t0 = self.t("c1", "and", d=-.35); u = t - t0
        with cam(c, .25 * u / 4, .1, 1.0 + .012 * u):
            hall(m, c, t, dim=.12); s = 6.0; h = s / 14 + .03; rect(c, -2.2, .45, 6.75, 6.75, "#4A3020"); n = clip(u / 3.2) * 196
            for r in range(14):
                for j in range(14):
                    X, Y = -2.2 + (j - 6.5) * h, .45 + (6.5 - r) * h; image(c, 0, X, Y, s / 14, 1, (r, j)); o = clip(n - (13 - j + 14 * r) * .9)
                    if o > 0: box(c, X, Y - .08, .34, .19, .02, CREAM, .93 * o); line(c, [(X - .1, Y - .08), (X + .1, Y - .08)], .015, "#A8957A", .8 * o)
            attendant(c, 3.6, -3.95, 1.08, t, -.8 + .5 * sin(1.1 * t), .75 * ease(.6, 1.6, u) * (1 - ease(3.0, 4.2, u)), lambda c: (line(c, [(0, 0), (-.28, .42)], .07, "#D9A02E"), line(c, [(-.24, .36), (-.28, .42)], .07, "#3A2430")))
        note(c, ILL, -1)
    def shots(self): return [(0, "cut", self.slot), (self.t("a1", "but", d=-.2), "left", self.two), (self.T["c1"] - .4, "left", self.alien), (self.t("c1", "and", d=-.35), "fade", self.nobody)]
