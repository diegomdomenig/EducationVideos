"""13.1, scene 5: the last lamps to go out, and how a dog comes to have a direction."""
from kit import *

T = dict(a1=0.4, b1=14.3, c1=27.6, d1=39.7)
END = 53.7
MUSIC = [(0, .4), (10, .6), (14, .3), (38, .5), (40, .3)]
DARK = "#2A1C10"; AN = [Word(s, 50, DARK) for s in ("a dog", "a fox")]; IN = Word("in the snow", 50, DARK); QM = Word("?", 130, CREAM); DOG, FOX, CAT = (Word(s, 60, INK) for s in ("dog", "fox", "cat")); ONE = Word("one arrow for the picture", 50, CREAM); FUR_ = Word("fur", 50, CREAM)
WRONG = [(Word(a, 40, DARK), Word(b, 40, DARK)) for a, b in (("a cat", "on a red chair"), ("a dog", "on a red chair"), ("a fox", "in the snow"), ("a dog", "in the snow"))]


class Snow(Film):
    T, END, sid = T, END, "s05_snow"
    def near(self, m, c, t):
        """Back a little in the race, and in on the two lamps that held out longest."""
        r = ease(self.t("a1", "win") - .2, self.t("a1", "win") + 1.4, t); e = ease(self.t("a1", "last") - .3, self.t("a1", "2") - .1, t)
        f = ease(self.t("a1", "these") - .2, self.t("a1", "these") + .3, t)
        with cam(c, -2.55 * e, 1.25 * e, lerp(.98, 1.52, e) + .01 * t): wall64(m, c, t, 600 * (1 - r) ** 2 + 15, 8.2); f > .01 and box(c, (PX(2) + PX(3)) / 2, (PY(2) + PY(3)) / 2, 2.74, 1.63, .12, None, f, "#FFFFFF", .07)
        note(c, ILL, 1)
    def four(self, m, c, t):
        k = self.k; hall(m, c, t, dim=.35, win=False); v = light(15, t); q = ease(self.t("a1", "what", 2) - .1, self.t("a1", "what", 2) + .5, t) * (1 - k(t, "b1", "snow", d=.2)); off = k(t, "b1", "no", d=.1, s=1.); bare = k(t, "b1", "both", d=-.2, s=1.); one = k(t, "b1", "1"); an = k(t, "b1", "animal", d=-.2)
        for i in range(2):
            y = .85 - 2.95 * i; g = ease(0, .5, t - self.t("a1", ("dog", "fox")[i], d=-.2)); s = 2.35 * (1 + .05 * an * sin(PI * clip((t - self.t("b1", "animal")) / .8))); x = lerp(-9, -5.05, g)
            framed(c, 2 + i, x, y, s, lamp=False); bare > .01 and framed(c, 9 + i, x, y, s, bare, lamp=False); an > 0 and glow(c, x, y, 2.6, LAMP, .35 * an)
            for j in range(2):
                X = -1.0 + 4.85 * j; h = ease(0, .5, t - self.t("a1", ("dog", "fox")[j], d=.1)); glass(c, X, y, 4.5, 2.55, v[2 + i, 2 + j] * (1 - .55 * q) + .05 * sin(2.2 * t + 2 * i + 3 * j) + .5 * q * (.6 + .4 * sin(3 * t + 2 * i + 3 * j)), 0, min(g, h)); q > .01 and QM.draw(c, X, y, .9 + .06 * sin(2.5 * t + i + j), q * .9 * h)
                if i == 0: w = AN[j]; W = lerp(IN.w + .7, w.w + .7, off); H = lerp(1.35, .9, off); Y = lerp(4.8, 3.02, h) + .03 * sin(1.6 * t + j); box(c, X + .04, Y - .06, W, H, .07, "#000000", .35); box(c, X, Y, W, H, .07, mix(BRASS, "#FFE2A0", .8 * one), 1, "#7C5A24", .03); w.draw(c, X, Y + .31 * (1 - off)); IN.draw(c, X, Y - .31, 1, clip(1 - 1.8 * off))
        note(c, ILL, -1)
    def agree(self, m, c, t):
        """Two arrows come from two networks. They have to turn to the same direction."""
        k = self.k; u = ease(self.t("b1", "agree") - .2, self.t("b1", "like") + .4, t); cx, cy, r = 0, .05, 1.62; go = k(t, "b1", "dog", 1, s=.4); g2 = k(t, "b1", "dog", 2, s=.4)
        with cam(c, 0, 0, 1 + .008 * (t - self.t("b1", "networks"))):
            hall(m, c, t, dim=.3, win=False); disc(c, cx, cy, 3.05, NIGHT, .72); c.new_path(); c.arc(cx, cy, 3.05, 0, 7); ink(c, BRASS); c.set_line_width(.07); c.stroke(); [line(c, [(cx + 2.85 * np.cos(a), cy + 2.85 * sin(a)), (cx + 3.0 * np.cos(a), cy + 3.0 * sin(a))], .035, BRASS, .8) for a in np.arange(0, 2 * PI, PI / 12)]
            for (i, w, pa, wa, to, s) in ((10, FOX, -1.15, 1.2, .16, 0), (9, DOG, -2.3, 2.0, 2.98, 1)):
                wig = .03 * sin(1.7 * t + i); p, q = lerp(pa, to + .20 if s == 0 else to - 2 * PI - .20, u) + wig, lerp(wa, to - .22 if s == 0 else to + .22, u) - wig; X = 4.9 * (1 if s == 0 else -1); on = 1 if s == 0 else 1 + .25 * go
                framed(c, i, X, 1.55, 2.2, lamp=False); wtile(c, w, X, -1.75, 2.2, 1.15, 1, .6 * go * s)
                for an, Y in ((p, 0), (q, 1)):
                    T_ = (cx + 2.33 * np.cos(an), cy + 2.33 * sin(an)); framed(c, i, *T_, .80, lamp=False) if Y == 0 else wtile(c, w, *T_, 1.35, .74); arrow(c, cx, cy, r, an, .11 * on, "#F5F5F5" if s else "#CFC3BC")
            disc(c, cx, cy, .14, BRASS); go > .01 and glow(c, cx + 1.2 * np.cos(2.98), cy + 1.2 * sin(2.98), 1.4, LAMP, .6 * go)
        note(c, ILL, -1)
    def again(self, m, c, t):
        k = self.k; d1 = k(t, "c1", "dog", s=.6); sn = k(t, "c1", "without", s=.6); w = k(t, "c1", "wrong", d=-.4, s=.7); nob = k(t, "c1", "nobody", s=.6); wi = k(t, "c1", "with", s=.4)
        with cam(c, 0, 0, 1 + .02 * sin(.3 * (t - self.T["c1"]))):
            hall(m, c, t, dim=.25, win=False); wtile(c, DOG, 0, 2.85, 2.2, 1.1, d1, .7)
            for n, i in enumerate((0, 1, 2, 3)):
                x = -5.0 + 3.33 * n; dog = i in (0, 2); lit = d1 if i == 0 else sn if i == 2 else 0; dog and lit > .01 and thread(c, bez((x, 1.45), (0 + (-1.1 if i == 0 else .4), 2.7 if i == 0 else 2.3), (0, .35), lit), .06, "#FFD98A", .9 * lit); framed(c, i, x, -.25 + .03 * sin(1.2 * t + n), 2.8 * (1 + (.03 * sin(3 * t) + .03) * lit * wi), t=t, lamp=False, dark=0 if dog else .45 * d1 * (1 - w))
                a = clip(2 * w - .3 * n)
                if a > .01:
                    A, B = WRONG[n]; y = -2.72 + .4 * (1 - a); box(c, x + .04, y - .06, 3.1, 1.15, .07, "#000000", .35 * a); box(c, x, y, 3.1, 1.15, .07, BRASS, a, "#7C5A24", .03); A.draw(c, x, y + .27, 1, a); B.draw(c, x, y - .27, 1, a, room=2.75); line(c, [(x - A.w / 2, y + .27 - .02), (x - A.w / 2 + A.w * ease(.2, .8, w), y + .27 + .02)], .07, "#D8412F", a)
        note(c, ILL, -1)
    def gather(self, m, c, t):
        k = self.k; on = k(t, "d1", "1", s=.7); ga = k(t, "d1", "gathered", d=-.3, s=1.3); li = k(t, "d1", "lists", s=.9); fu = k(t, "d1", "fur", s=.6); do = k(t, "d1", "dog", s=.5); hall(m, c, t, dim=.3, win=False); px, py, s = -4.05, .25, 5.0; h = s / 14; ax, ay = lerp(2.2, 1.55, li), lerp(.45, 1.75, li)
        framed(c, 0, px, py, s, t=t, lamp=False); P = lambda r_, q: (px + (q - 6.5) * h, py + (6.5 - r_) * h)
        if ga > .01:
            for n in range(49):
                r_, q = (2 * (n // 7) + 1) % 14, (2 * (n % 7) + (n // 7) % 2) % 14; p = P(r_, q); a = clip(2 * ga - n / 49); pts = bez(p, (ax - .5, ay), (0, .25 * sin(n)), a, 18); line(c, pts, .025, "#FFD98A", .42 * a * (1 - .5 * fu)); a >= 1 and disc(c, *pts[int((t * .7 + U[n, 0]) % 1 * 17)], .05, "#FFF1C4", .9)
        L = 1.05; an = .55 + .06 * sin(1.1 * t); disc(c, ax, ay, 1.3 * (.4 + .6 * on), NIGHT, .85 * on); on > .01 and arrow(c, ax - L * np.cos(an), ay - L * sin(an), 2 * L * on, an, .17)
        plate(c, ONE, 2.95, -2.6, on * (1 - li), .8); TI = ((3, 11), FT, (11, 6), (8, 2))
        for n, rc in enumerate(TI):
            a = clip(1.8 * li - .25 * n)
            if a > .01:
                x = -.30 + 1.72 * n; e = ease(0, 1, a); p = P(*rc); f = fu if rc == FT else 0; X, Y = lerp(p[0], x, e), lerp(p[1], -2.72, e); tilebox(c, 0, rc, X, Y, lerp(h, 1.25, e)); column(c, x, -.88, 1.15, 2.2, np.clip(tilev(rc, n=12) + .08 * sin(1.5 * t + np.arange(12) * 2 + n), 0, 1), a, a, warmdot, f); line(c, [(x, .1), (lerp(x, ax, .5), .45)], .03 + .05 * f, "#FFD98A", (.4 + .6 * f) * a)
                f > .01 and box(c, x, -1.68, 1.55, 3.55, .1, None, f, LAMP, .06)
        d0 = clip(k(t, "d1", "have", 2, s=.6)); wtile(c, DOG, 5.6, 1.75, 2.0, 1.15, max(d0, .0), .8 * do); d0 > .01 and thread(c, [(ax + 1.4, ay), (lerp(ax + 1.4, 4.5, d0), ay)], .07, "#FFD98A", d0, .25)
        note(c, ILL, -1)
    def shots(self): return [(0, "cut", self.near), (self.t("a1", "because", d=-.3), "fade", self.four), (self.t("b1", "so", d=-.1), "left", self.agree), (self.T["c1"] - .4, "left", self.again), (self.T["d1"] - .4, "up", self.gather)]
