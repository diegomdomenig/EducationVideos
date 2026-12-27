"""13.1, scene 7: the crossings are in the numbers. So who loses them?"""
from kit import *

T = dict(a1=0.4, b1=7.1, c1=18.1, d1=34.7, e1=45.3, f1=57.3, g1=70.8)
END = 79.6
MUSIC = [(0, .3), (3.5, .7), (7, .3), (31, .6), (35, .3), (42, .6), (45, .3), (69, .5), (71, .3)]
CRE = lambda s, z=50: Word(s, z, CREAM); DARK = "#3A2430"
QU = Word("?", 260, GOLD); DIG = [Word(str(i), 62, DARK) for i in range(5)]; TWICE = CRE("twice", 84); EYE, JUDGE = CRE("the eye"), [CRE(s) for s in ("a simple", "judge")]; SRC = small("Rahmanzadehgervi et al. 2025 · two small open models"); SRC2 = small("Hong et al. 2026")
WHERE = [CRE(s, 48) for s in ("the eye", "the translator", "the whole model")]; V1, V2 = (99.47, 99.58, 33.14), (100, 100, 37.78); NUM1, NUM2 = [Word(s, 50, INK) for s in ("99.5%", "99.6%", "33%")], [Word(s, 50, "#CFC3BC") for s in ("100%", "100%", "38%")]; GU = Word("guessing", 40, GOLD); RIGHT = CRE("right answers", 46)
GUESS = small("our guess"); PRAC = [CRE(s, 58) for s in ("the judge had practised on these", "the language model had mostly seen these")]; READ = [CRE("tile of fur", 46), CRE("tile of lines", 46)]; LM = CRE("the language model", 50); BL = Word("…", 60, "#2A1C10"); FAINT = CRE("fainter and fainter", 54)


def deck(n=80):
    """Pictures of two bent lines, with the number of times they cross counted by geometry."""
    r = np.random.default_rng(7); out = []
    while len(out) < n:
        a, b = [[(x, r.uniform(-3.2, 3.2)) for x in (-3.8, 0, 3.8)] for _ in (0, 1)]; k = sum(_x is not None for i in (0, 1) for j in (0, 1) for _x in [crossing(a[i], a[i + 1], b[j], b[j + 1])])
        if min(abs(a[i][1] - b[i][1]) for i in range(3)) > .9 and (k > 0 or len(out) % 3 == 0): out.append((a, b, k, r.integers(0, 3)))
    return out
XT = max(((r_, q) for r_ in range(14) for q in range(14)), key=lambda p: -abs((p[1] + .5) / 1.4 - 5 - XS[0][0]) - abs(5 - (p[0] + .5) / 1.4 - XS[0][1])); CARDS = deck(); PAL = (("#C98A22", "#2F6B57"), ("#A8412F", "#3E5A8C"), ("#7E5B8C", "#B5762A"))
def card(c, i, x, y, s, a=1., ans=0.):
    if a < .01: return
    A, B, k, q = CARDS[i % len(CARDS)]; rect(c, x + .04 * s, y - .05 * s, s, s, "#000000", .3 * a); rect(c, x, y, s, s, "#EADBBB", a); f = lambda p: [(x + X * s / 10, y + Y * s / 10) for X, Y in p]; line(c, f(A), .045 * s, PAL[q][0], a); line(c, f(B), .045 * s, PAL[q][1], a)
    if ans > .01: disc(c, x + .36 * s, y - .36 * s, .15 * s, CREAM, ans * a); DIG[k].draw(c, x + .36 * s, y - .36 * s, .15 * s / .62, ans * a)


class Lines(Film):
    T, END, sid = T, END, "s07_lines"
    def ask(self, m, c, t):
        k = self.k; e = ease(.2, 3.2, t); s = 5.7; y = .25; tw = k(t, "b1", "twice", s=.4)
        with cam(c, 0, lerp(0, .15, e), lerp(.82, 1.0, e) + .006 * max(0, t - 3.2)):
            hall(m, c, t, wx=6.5); framed(c, 11, 0, y, s); q = s / 10; f = lambda p: [(a * q, y + b * q) for a, b in p]; line(c, f(part(LA, ease(.5, 2.7, t))), .23, "#C98A22"); line(c, f(part(LB, ease(1.5, 3.7, t))), .23, "#2F6B57") if t > 1.5 else None
            for i, (X, Y) in enumerate(sorted(XS)):
                u = ease(0, .35, t - self.t("b1", "cross") - .30 * i + .1)
                if u > .01: r = .42 + .25 * (1 - u) + .02 * sin(4 * t); glow(c, X * q, y + Y * q, 1.0, GOLD, .7 * u); c.new_path(); c.arc(X * q, y + Y * q, r, 0, 7); ink(c, GOLD, u); c.set_line_width(.09); c.stroke()
            attendant(c, -5.2, -3.95, 1.0, t, .8, 0)
        plate(c, TWICE, 4.9, -2.55, tw)
    def captions(self, m, c, t):
        k = self.k; t0 = self.t("b1", "it", d=-.2); h = k(t, "b1", "hardly", s=.6); L = k(t, "b1", "lines", s=.5)
        with cam(c, 1.9 * h, -.05 * h, 1 + .22 * h + .006 * (t - t0)):
            hall(m, c, t, dim=.12, win=False)
            for n, i in enumerate((0, 4, 6, 8)):
                x = -5.0 + 3.33 * n; framed(c, i, x, .75, 2.65, t=t, lit=1); a = ease(.35 * n, .35 * n + .5, t - t0)
                if n < 3: brass(c, NAME[i], x, -1.45 + 1.2 * (1 - a), 1, a, .02 * sin(1.5 * t + n), wide=3.2)
                else: brass(c, BL, x, -1.45 + 1.2 * (1 - a), 1, a, .035 * sin(1.8 * t), wide=2.6); L > .01 and QU.draw(c, x, -2.35, .32, L * 0)
        note(c, ILL, -1)
    def test(self, m, c, t):
        k = self.k; hall(m, c, t, dim=.3, win=False); ca = k(t, "c1", "caught", s=.9); j = k(t, "c1", "trained", s=.7); th = self.t("c1", "judge"); rd = k(t, "c1", "read", s=.6); q = k(t, "c1", "how", d=0, s=.6); y = 1.35; zo = k(t, "c1", "caught", d=-.4, s=1.2); c.save(); c.scale(lerp(1.32, 1, zo), lerp(1.32, 1, zo)); c.translate(lerp(2.05, 0, zo), lerp(.15, 0, zo))
        framed(c, 8, -5.4, y, 2.3, lamp=False); box(c, -2.65, y, 2.1, 2.5, .25, "#3A2A3A", 1, "#C99866", .05); EYE.draw(c, -2.65, y, 1, 1, room=1.8); [thread(c, [(-4.05, y), (-3.8, y)], .08, "#FFD98A", 1, .22)]
        for i in range(5): a = clip(2 * ca - .25 * i); X = lerp(-2.4, -.95 + .58 * i, ease(0, 1, a)); column(c, X, y, .44, 2.4, np.clip(U[(29 * i + np.arange(12)) % 600, 3] + .1 * sin(1.7 * t + i + np.arange(12)), 0, 1), a, 1, lit=.4 * rd)
        if j > .01: box(c, 4.75 + .06, y - .1, 2.9, 2.5, .3, "#000000", .35 * j); box(c, 4.75, y, 2.9, 2.5, .3, "#5A3B55", j, "#E8C77C", .06); [JUDGE[n].draw(c, 4.75, y + .38 - .78 * n, 1, j, room=2.4) for n in (0, 1)]; thread(c, [(2.0, y), (3.0, y)], .08, "#FFD98A", j, .25)
        if True:
            u = t - self.T["c1"] + 8.2; [card(c, i, 8.2 - 1.75 * i * -1 - 2.1 * u - 0 * i, -1.95, 1.6, 1, ease(0, .4, 4.75 - (8.2 + 1.75 * i - 2.1 * u) + .8) * j) for i in range(int(max(0, (2.1 * u - 18) / 1.75)), int((2.1 * u + .5) / 1.75) + 1)]
        c.restore()
        q > .01 and (rect(c, 0, 0, 15, 9, NIGHT, .38 * q), QU.draw(c, .2, .35 + .08 * sin(2 * t), .9 + .06 * sin(2.4 * t), q)); note(c, SRC, 1, k(t, "c1", "test")); note(c, ILL, -1, 1)
    def bars(self, m, c, t):
        k = self.k; base, H = -1.72, 3.95; g = [ease(self.t("d1", "more") - .1, self.t("d1", "more") + .9, t), k(t, "d1", "translator", d=-.2, s=.9), k(t, "e1", "right", d=-.1, s=.8)]; q = k(t, "d1", "where", d=-.1); gs = k(t, "e1", "guessing", d=-.3)
        pa = ease(self.t("d1", "eye") - .3, self.t("d1", "where"), t)
        with cam(c, -1.0 * (1 - pa), .12 * (1 - pa), 1.1 - .1 * pa + .010 * sin(.5 * t)):
            hall(m, c, t, wx=6.95); sheet(m, c, -.75, .05, 11.9, 6.2); rect(c, -.75, base - .04, 11.2, .08, "#E8C77C"); RIGHT.draw(c, -.75, 2.68)
            for i in range(3):
                x = -4.55 + 3.8 * i; on = g[i] if i < 2 else max(q, g[2]); box(c, x, .30, 3.4, 3.95, .15, "#3A241F", .30 * on)
                for s, v, nm, col in ((-.78, V1[i], NUM1[i], "#FFFFFF"), (.78, V2[i], NUM2[i], "#CDBFBD")): h = H * .93 * v / 100 * g[i]; rect(c, x + s, base + h / 2, 1.25, h, col); nm.draw(c, x + s, base + h + (.36 if i == 2 else -.38), .86, clip(2 * g[i] - 1), col if i == 2 else NIGHT, room=1.15 if i < 2 else 1.5)
                WHERE[i].draw(c, x, -2.26, .70, on)
            if q > .01 and g[2] < .99: QU.draw(c, 3.05, .3 + .08 * sin(2 * t), .8, q * (1 - g[2]))
            if gs > .01: yy = base + H * .93 / 3; line(c, [(3.05 - 1.75 * gs, yy), (3.05 + 1.75 * gs, yy)], .06, GOLD, gs); GU.draw(c, 3.05, yy + 1.35, 1, gs); thread(c, [(3.05, yy + 1.05), (3.05, yy + .12)], .05, GOLD, gs, .2)
        note(c, SRC, 1)
    def arrived(self, m, c, t):
        """The strip holds the lines, thinly spread over all its rivers. The language model gets nothing out of them."""
        k = self.k; t0 = self.t("e1", "at", d=-.2); u = t - t0; st = k(t, "e1", "arrived", s=1.0); no = k(t, "e1", "couldnt", s=.5); hall(m, c, t, dim=.25, win=False); rect(c, 0, -2.75, 26, 1.45, "#1C141A", .92); rect(c, 0, -2.02, 26, .05, "#C99866"); y1 = 1.9
        for i in range(11):
            X = -5.9 + 1.18 * i; rc = [(4, 2), (5, 3), (5, 10), (6, 4), (7, 5), (6, 6), (7, 8), (8, 9), (8, 11), (6, 11), (4, 12)][i]; river(c, X, -2.1, y1, .74, t, 1, i)
            for n in range(16):
                r = U[(16 * i + n) % 600]; Y = -2.0 + ((r[0] * 3.9 + .55 * t) % 3.9); d = .5 + .5 * sin(1.3 * X + 2.2 * Y - 1.4 * t); line(c, [(X + (r[1] - .5) * .5, Y - .07), (X + (r[1] - .5) * .5 + .12, Y + .07)], .045, "#FFF1C4", .75 * st * d)
            tilebox(c, 8, rc, X, -2.75, 1.02, ease(.05 * i, .05 * i + .4, u))
        box(c, 0, 2.65, 13.4, 1.45, .2, "#3A2A3A", 1, "#C99866", .05); LM.draw(c, -2.2, 2.65); box(c, 4.6, 2.65, 1.9, 1.05, .14, "#2A2230", 1, "#F5F5F5", .045); QU.draw(c, 4.6, 2.65, .26 + .03 * sin(3 * t), 1, INK if no < .5 else "#FF8A78"); note(c, ILL, -1)
    def again(self, m, c, t):
        k = self.k; b = k(t, "f1", "nothing"); nb = k(t, "f1", "numbers", s=.7); re = k(t, "f1", "until", s=1.2); z = 1 + .012 * (t - self.T["f1"])
        with cam(c, 0, .1, z):
            hall(m, c, t, dim=.25, wx=9.5)
            for x, i, rc, col in ((-3.3, 0, FT, tilev()), (3.3, 8, XT, tilev(XT, 8))): tilebox(c, i, rc, x - 1.55, .3 + .05 * sin(1.3 * t + i), 2.5); column(c, x + .95, .3, 1.45, 4.9, np.clip(col + .10 * sin(1.6 * t + np.arange(24) * .8), 0, 1), 1, ease(.2, 1.3, t - self.T["f1"]) , warmdot, .8 * nb * (1 - b) + .9 * re); b > .01 and rect(c, x + .95, .3, 1.6, 5.05, "#1A1420", .55 * b * (1 - re))
        for w, x in zip(READ, (-3.3, 3.3)): plate(c, w, x, -2.85, ease(0, .4, t - self.T["f1"]))
        note(c, ILL, -1)
    def piles(self, m, c, t):
        k = self.k; t0 = self.t("f1", "judge", d=-.3); lm = ease(0, .7, t - self.t("f1", "language", d=-.25)); u = t - t0; hall(m, c, t, dim=.4, win=False)
        with cam(c, .15 * u, .06 * u, 1.05):
            for j in range(-3, 4):
                for i in range(-5, 7):
                    n = (i + 5) * 7 + j + 3; x, y = 1.62 * i, 1.62 * j; q = U[n]; f = ease(0, 1, clip(2.2 * lm - (i + 5) / 9)); w = abs(np.cos(PI * f))
                    c.save(); c.translate(x, y); c.scale(max(w, .03) * (-1 if f > .5 and q[1] < .4 else 1), 1)
                    if f < .5 or (i, j) == (2, 1): card(c, n, 0, 0, 1.5, 1, 1 if f < .5 else 0)
                    else: rect(c, .05, -.07, 1.5, 1.5, "#000000", .3); image(c, (0, 2, 9, 0, 2, 1, 4)[int(7 * q[0])], 0, 0, 1.5)
                    c.restore()
        plate(c, PRAC[0], 0, -2.85, clip(1 - 2 * lm), .92); plate(c, PRAC[1], 0, -2.85, clip(2 * lm - 1), .74); note(c, GUESS, -1, lm); note(c, ILL, -1, 1 - lm)
    def follow(self, m, c, t):
        k = self.k; t0 = self.T["g1"]; hall(m, c, t, dim=.2, win=False); fa = k(t, "g1", "fainter", d=-.6, s=1.6); go = ease(self.t("g1", "tests") - .3, self.t("g1", "close") + .8, t); rect(c, .1, .2, 13.2, 6.0, "#8A6426"); rect(c, 0, .3, 13.0, 5.8, "#C99F4E"); rect(c, 0, .3, 12.5, 5.3, "#EADBBB")
        x = np.linspace(-6.1, 6.1, 90); P = lambda i: .3 + (i - 3) * .42 * (1 + .55 * np.cos(.75 * x + .3)) + .42 * sin(.8 * x + .15 * i) + .035 * sin(2 * t + i)
        for i in range(7):
            ys = P(i); me = i == 4; b = go if me else 0; base = "#9A8A74"
            for a in range(0, 87, 3): f = 1 - .80 * fa * clip((x[a] + 3.2) / 6.5); line(c, list(zip(x[a:a + 4], ys[a:a + 4])), .13, mix("#EADBBB", base, .95 * f))
            if me:
                n = int(90 * go)
                for a in range(0, max(0, n - 1), 3): f = 1 - .88 * fa * clip((x[a] + 3.2) / 6.5); line(c, list(zip(x[a:min(a + 4, n)], ys[a:min(a + 4, n)])), .20, mix("#EADBBB", "#B5762A", f))
                go < 1 and n > 1 and (glow(c, x[n - 1], ys[n - 1], .6, LAMP, .9), disc(c, x[n - 1], ys[n - 1], .16, "#7A4A12"))
        plate(c, FAINT, 3.4, -2.85, fa); note(c, SRC2, 1, k(t, "g1", "tests")); note(c, ILL, -1)
    def shots(self): return [(0, "cut", self.ask), (self.t("b1", "it", d=-.25), "left", self.captions), (self.T["c1"] - .4, "left", self.test), (self.T["d1"] - .4, "left", self.bars), (self.t("e1", "at", d=-.2), "up", self.arrived), (self.T["f1"] - .4, "left", self.again), (self.t("f1", "judge", d=-.5), "left", self.piles), (self.T["g1"] - .4, "left", self.follow)]
