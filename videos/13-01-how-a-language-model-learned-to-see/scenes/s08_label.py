"""13.1, scene 8: how far the blindness has gone, and the whole way once more."""
from kit import *

T = dict(a1=0.4, b1=10.8, c1=28.0, d1=46.2)
END = 58.8
MUSIC = [(0, .3), (28, .5), (46, .4), (54, 1.)]
CRE = lambda s, z=50: Word(s, z, CREAM); DARK = "#3A2430"
SRC = small("BabyVision, Chen et al. 2026 · xbench, Sept 2026"); JAN = CRE("best in January", 44); V94 = Word("94", 46, INK); ADB = CRE("adults", 44); FIVE = Word("5 points", 48, GOLD); SEP = CRE("September 2026", 36); ADU = Word("adults 94", 44, GOLD); HELP = CRE("one of Anthropic’s models helps make this series", 42); HEAD = CRE("visual puzzles solved, in %", 48)
BOARD = [("OpenAI", 88.92), ("Google", 73.45), ("ByteDance", 66.89), ("Alibaba", 63.40), ("Anthropic", 46.39), ("Zhipu", 36.60), ("DeepSeek", 30.15), ("xAI", 25.26)]; CO = [Word(s, 38, CREAM) for s, _ in BOARD]; VAL = [Word(f"{v:.0f}", 46, INK) for _, v in BOARD]; V50 = Word("50", 46, INK)
WS = [Word(s, 52, INK) for s in ("What", "is", "this?")]; DOG = Word("dog", 58, INK); QU = Word("?", 60, "#FF8A78"); NEW = [Word(s, 44, "#2A1C10") for s in ("Two lines,", "crossing twice.")]; N1, N2 = Word("Next:", 60, "#FFD98A"), Word("Everything Is a Token", 100, INK)
LT = ((3, 2), (5, 3), (6, 4), (5, 10))


def puzzle(c, n, x, y, s, t, u):
    """Three puzzles of our own: follow the string, find the missing piece, find the odd one."""
    rect(c, x, y, s, s, "#EADBBB"); q = s / 10; P = lambda a, b: (x + a * q, y + b * q)
    if n == 0:
        xs = np.linspace(-4, 4, 40)
        for i, col in enumerate(("#A8412F", "#3E5A8C", "#2F6B57")): f = lambda v: (i - 1) * 2.6 * np.cos(.62 * (v + 4) * (1 + .15 * i)) + 1.1 * sin(1.1 * v + 2 * i); line(c, [P(v, f(v)) for v in xs], .34 * q, col); disc(c, *P(-4, f(-4)), .45 * q, col); disc(c, *P(4, f(4)), .45 * q, DARK); i == 1 and disc(c, *P(-4 + 8 * u, f(-4 + 8 * u)), .5 * q, "#FFF6DC")
    elif n == 1:
        pat = lambda a, b: "#7E5B8C" if (a + b) % 2 else "#C98A22"
        for a in range(3):
            for b in range(3):
                X, Y = P(-2.2 + 2.2 * a, 3.4 - 2.2 * b)
                if (a, b) != (2, 2): box(c, X, Y, 2 * q, 2 * q, .3 * q, pat(a, b)); disc(c, X, Y, (.25 + .22 * a) * q, "#EADBBB")
                else: box(c, X, Y, 2 * q, 2 * q, .3 * q, None, 1, DARK, .15 * q)
        for j, (cl, r) in enumerate((("#7E5B8C", .47), ("#C98A22", .69), ("#C98A22", .25))): X, Y = P(-3.0 + 3 * j, -3.7 + (.25 * sin(3 * t) if j == int(u * 2.99) else 0)); box(c, X, Y, 2 * q, 2 * q, .3 * q, cl); disc(c, X, Y, r * q, "#EADBBB")
    else:
        for a in range(4):
            for b in range(4): X, Y = P(-3.3 + 2.2 * a, 3.3 - 2.2 * b); odd = (a, b) == (2, 1); an = .6 * sin(.0 * t) + (a * b) * .5; w = (-1 if odd else 1); c.save(); c.translate(X, Y); c.rotate(an); c.scale(w * q, q); line(c, [(-.6, .75), (-.6, -.7), (.55, -.7)], .32, "#3E5A8C"); disc(c, .5, .5, .24, "#A8412F"); c.restore()
        a, b = [(0, 0), (1, 1), (3, 2), (2, 3), (0, 2), (2, 1)][min(5, int(u * 5.99))]; box(c, *P(-3.3 + 2.2 * a, 3.3 - 2.2 * b), 2.1 * q, 2.1 * q, .3 * q, None, 1, "#A8412F", .16 * q)


class Label(Film):
    T, END, sid = T, END, "s08_label"
    def puzzles(self, m, c, t):
        with cam(c, 0, .1, 1 + .008 * t):
            hall(m, c, t, dim=.1, win=False)
            for n in range(3): x = -4.675 + 4.45 * n; framed(c, 11, x, .45, 3.7, 1, t=None); puzzle(c, n, x, .45, 3.62, t, clip((t - .8 - .6 * n) / 5.2))
        note(c, ILL, -1)
    def board(self, m, c, t):
        """A canvas of bars: January and the adults first, then September's board, one row for each company."""
        k = self.k; j = ease(self.t("a1", "best") - .1, self.t("a1", "half") + .3, t); ad = k(t, "a1", "adults", s=.9); op = k(t, "b1", "openai", s=.9); mo = self.t("b1", "most", d=-.1); an = k(t, "b1", "anthropic"); he = k(t, "b1", "should", d=-.2); f5 = k(t, "b1", "5", s=.6) * (1 - ease(mo - .3, mo + .2, t)); r = k(t, "b1", "a", d=-.3, s=.9); w = ease(mo - .5, mo + .6, t); zo = r * (1 - w); x0, L = -3.2, 7.85
        def row(name, num, v, y, h, g, a=1., dim=1., big=1.):
            """name, white bar, number inside its end"""
            name.draw(c, -6.38, y, big, a * dim, CREAM, left=True, room=2.95); rect(c, x0 + .05 + L * v / 200 * g, y - .06, L * v / 100 * g, h, "#2A1814", .35 * a); rect(c, x0 + L * v / 200 * g, y, L * v / 100 * g, h, mix("#8A6A5E", "#FFFFFF", dim), a); num.draw(c, x0 + L * v / 100 * g - .48 * big, y, .82 * big, a * clip(3 * g - 2), "#2A1814")
        with cam(c, -.75 * zo, .75 * zo, 1 + .16 * zo + .006 * sin(.6 * t)):
            hall(m, c, t, wx=6.95); sheet(m, c, -.75, .10, 11.9, 6.5); [line(c, [(x0 + L * v / 100, 2.5), (x0 + L * v / 100, -2.95)], .03, "#E8C9A8", .30) for v in (25, 50, 75, 100)]; line(c, [(x0, 2.5), (x0, -2.95)], .06, "#E8C77C")
            row(JAN, V50, 49.7, lerp(1.1, 2.12, r), lerp(1.05, .40, r), j, big=lerp(1.35, 1, r)); ad * (1 - r) > .01 and row(ADB, V94, 94.1, lerp(-1.0, -1.6, r), 1.05, ad, clip(1 - 2 * r), big=1.35)
            SEP.draw(c, -6.38, 1.53, 1, op, "#FFD98A", left=True, room=2.95)
            for i, (_, v) in enumerate(BOARD): g = op if i == 0 else ease(mo + .12 * i, mo + .7 + .12 * i, t); y = .95 - .52 * i; i == 4 and an > .01 and glow(c, x0 + 1.8, y, 2.4, LAMP, .30 * an); g > .01 and row(CO[i], VAL[i], v, y, .40, g, clip(3 * g), 1 - .45 * an * (i != 4))
            X = x0 + L * .941
            if ad > .01: [rect(c, X, 2.42 - .36 * q, .06, .22, GOLD) for q in range(int(14.5 * ad))]; ADU.draw(c, X - .52, 2.88, 1, clip(3 * r - 2) * clip(1 - 2 * he))
            if f5 > .01: e = x0 + L * .8892; line(c, [(e, .52), (X, .52)], .08, GOLD, f5); [line(c, [(q, .39), (q, .65)], .06, GOLD, f5) for q in (e, X)]; FIVE.draw(c, 2.62, .10, 1, f5)
            HEAD.draw(c, -6.38, 2.88, 1, clip(1 - 2 * he), left=True, room=8.2); HELP.draw(c, -6.38, 2.88, 1, clip(2 * he - 1), left=True, room=11.2)
        note(c, SRC, 1)
    def cut(self, m, c, t):
        k = self.k; g = k(t, "c1", "cut", d=-.3, s=1.6); u = t - self.T["c1"]; s = 6.0; h = s / 14 + .085 * g; hall(m, c, t, dim=.15)
        with cam(c, 0, .1, .92 + .02 * u):
            if g < .01: framed(c, 0, 0, .35, s, t=t)
            else:
                for r in range(14):
                    for j in range(14): q = U[14 * r + j]; tilebox(c, 0, (r, j), (j - 6.5) * h, .35 + (6.5 - r) * h + .03 * g * sin(2.2 * t + 6 * q[0]), s / 14)
            attendant(c, -5.3, -3.95, 1.0, t, .8, 0)
        note(c, ILL, -1)
    def wall(self, m, c, t):
        u = clip((t - self.t("c1", "millions") + .2) / 4.2)
        with cam(c, 0, -.3, .80 - .03 * u): wall64(m, c, t, 600 * u ** 2.4, 8.2, win=1); attendant(c, -8.0, -5.0, 1.02, t, .8, 0)
        note(c, ILL, 1)
    def strip(self, m, c, t):
        """What it sees lies on the strip. Reading the fur works; reading the lines doesn't."""
        k = self.k; t0 = self.t("c1", "then", d=-.3); de = k(t, "c1", "depends", d=-.2, s=.8); rd = k(t, "c1", "learned", d=-.1, s=.7); fu = k(t, "c1", "language", d=-.1, s=.7); hall(m, c, t, dim=.25, win=False); rect(c, 0, -2.75, 26, 1.45, "#1C141A", .92); rect(c, 0, -2.02, 26, .05, "#C99866"); xs = [-6.2 + 1.02 * i for i in range(8)]; X0 = 1.62
        ri = ease(t0 + 1.2, t0 + 3.4, t); cells = [(0, r) for r in ((7, 6), FT, (8, 9), (9, 7))] + [(8, r) for r in LT]
        for i, (p, rc) in enumerate(cells): a = ease(.18 * i, .18 * i + .5, t - t0); river(c, xs[i], -2.1, lerp(-2.1, 1.35, ri), .66, t, clip(3 * ri), i, .8 * (fu if p == 0 else .25 * rd)); tilebox(c, p, rc, xs[i], lerp(1.5, -2.75, a), .98, clip(3 * a))
        x = X0
        for i, w in enumerate(WS): W = w.w * .9 + .36; river(c, x + W / 2, -2.1, lerp(-2.1, 1.35, ri), .66, t, clip(3 * ri), 9 + i); wtile(c, w, x + W / 2, -2.75, W, .98); x += W + .1
        fu > .01 and (wtile(c, DOG, -4.67, 2.35, 2.4, 1.2, fu, .8), glow(c, -4.67, 2.35, 2.4, LAMP, .5 * fu)); rd > .01 and (wtile(c, QU, -.59, 2.35, 2.4, 1.2, rd, 0))
        [thread(c, bez((xs[i], 1.0), (-4.67 if i < 4 else -.59, 1.7), (0, 0)), .06, "#FFE9A0" if i < 4 else "#8A8088", (fu if i < 4 else rd) * .9) for i in range(8)]
        framed(c, 0, 3.2, 2.45, 1.9, t=t, lamp=False); framed(c, 8, 5.7, 2.45, 1.9, lamp=False); note(c, ILL, -1)
    def hang(self, m, c, t):
        t0 = self.T["d1"] - .4; u = t - t0; a = ease(.2, 1.4, u); done = ease(1.9, 2.9, u); q = ease(.7, 3.0, u); z = lerp(1.0, 1.42, q) + .02 * max(0, u - 3)
        with cam(c, lerp(.4, 1.75, q), lerp(-.1, -.40, q), z):
            hall(m, c, t); framed(c, 0, -4.6, .95, 3.2, t=t); framed(c, 8, 1.3, 1.2, 3.7); X, Y = 1.3, lerp(-3.1, -1.88, a)
            attendant(c, 4.45 + .3 * done, -3.95, 1.0, t, -.8, 0, None, .52 * a * (1 - done))
            with at(c, X, Y, 1, .10 * (1 - a) + .012 * sin(2 * t)): box(c, .04, -.06, 4.7, 1.55, .07, "#000000", .35); box(c, 0, 0, 4.7, 1.55, .07, mix(BRASS, GOLD, .4 * done), 1, "#7C5A24", .03); [disc(c, s * 2.18, 0, .06, "#6E4E1E") for s in (-1, 1)]; [NEW[i].draw(c, 0, .36 - .72 * i, 1.42, 1, room=4.0) for i in (0, 1)]
        note(c, ILL, -1)
    def listen(self, m, c, t):
        """Rain on the tall window. The drops line up and become a voice."""
        t0 = self.t("d1", "youve", d=-.3); u = t - t0; w = ease(.6, 2.4, u); e = ease(0, .7, t - self.t("d1", "too") - .75)
        with cam(c, 0, .8, 1 + .012 * u):
            hall(m, c, t, dim=0, win=False); rainy(c, 0, 1.0, 11.4, 6.2, t); n = 74
            for i in range(n):
                q = U[i]; x = -5.35 + 10.7 * i / (n - 1); v = .12 + 1.35 * abs(sin(.23 * i - 2.6 * t) * sin(.071 * i + 1.1 * t + 1)) ** 1.1 * (.55 + .45 * sin(1.7 * i)) ** 2 + .15 * q[1]; y0 = 1.0 + 4.6 * (1 - ease(0, 1, clip(1.7 * w - .7 * q[0]))); line(c, [(x, y0 - v * w), (x, y0 + v * w)], .075, mix("#FFFFFF", "#FFD98A", .5), .95 * w * (1 - .6 * e))
        if e > .01: rect(c, 0, .55, 15, 3.3, NIGHT, .66 * e); N1.draw(c, 0, 1.45, 1, e); N2.draw(c, 0, .1, 1, e, room=12.2)
    def shots(self): return [(0, "cut", self.puzzles), (self.t("a1", "best", d=-.4), "left", self.board), (self.T["c1"] - .4, "left", self.cut), (self.t("c1", "let", d=-.25), "fade", self.wall), (self.t("c1", "then", d=-.35), "left", self.strip), (self.T["d1"] - .4, "left", self.hang), (self.t("d1", "youve", d=-.35), "fade", self.listen)]
