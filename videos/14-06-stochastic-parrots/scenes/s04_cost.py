"""14.6, scene 4: cost. One number was far too high, each answer gets cheaper, and the bill goes up."""
from kit import *

T = dict(a1=1.0, b1=22.6, c1=33.1, d1=49.6)
END = 57.5
ESTIMATED = []
MUSIC = [(0, .35), (28, .5), (46, .35)]


class Cost(Film):
    T, END, sid = T, END, "s04_cost"
    TEXTS = {"est": ("284 tonnes (2019 study)", 33, INKED), "sea": ("a search for a better design", 33, INKED), "n88": ("88 times too high", 62, "#C2352F"), "real": ("recalculated, for", 33, INKED), "real2": ("Google’s own data centre", 33, INKED), "s1": ("Patterson et al. 2021, Google and Berkeley, with Jeff Dean", 30, SOFT),
             "ef1": ("the paper does cite", 38, "#7A5A48"), "ef2": ("work on efficiency", 42, INKED), "s0": ("Bender et al. 2021, p. 612", 32, SOFT), "co": ("CO2", 90, "#FFF6E8"), "x33": ("33 times less", 58, CREAM), "may4": ("May 2024", 38, CREAM), "may5": ("May 2025", 38, CREAM), "by": ("said by the maker,", 38, "#F0C890"), "by2": ("training not counted", 38, "#F0C890"), "per": ("energy for one typical text question", 46, CREAM), "s2": ("Google: Elsworth et al. 2025", 32, SOFT),
             "p17": ("+17%", 84, CREAM), "p3": ("+3%", 84, CREAM), "dc": ("data centres", 44, CREAM), "all": ("all electricity", 44, CREAM), "gr": ("electricity used in 2025, against 2024", 44, CREAM), "ai": ("built for AI: faster still", 40, "#F0C890"), "s3": ("IEA, as reported by Power Technology, 2026", 30, SOFT),
             "bill": ("the bill", 48, INKED), "who": ("who pays, who gains", 40, INKED), "ok1": ("holds, but not", 42, "#4F6F3A"), "ok2": ("with that number", 42, "#4F6F3A"), "nt": ("not tested", 42, "#8A6A50")}
    def cues(self):
        t = self.t; self.eff = t("a1", "name", d=-.4); self.num = t("a1", "number", d=-.5); self.people = t("a1", "people", d=-.3); self.turn = t("a1", "turned", d=-.1); self.b = t("b1", d=-.45); self.far = t("b1", "far", d=-.2); self.worry = t("b1", "so", d=-.5); self.flock = t("b1", "overblown", d=1.2)
        self.c = t("c1", d=-.3); self.g17 = t("c1", "grew", d=-.2); self.g3 = t("c1", "three", d=-.8); self.ai = t("c1", "ones", d=-.3); self.each = t("c1", "each", d=-.8); self.up = t("c1", "bill", d=-.4); self.d = t("d1", d=-.5); self.hold = t("d1", "holds", d=-.2); self.who = t("d1", "who", d=-.3); self.nt = t("d1", "tested", d=-.8)
        self.land = [(self.t("a1") + .5, tilt(-1)), (self.b + .8, tilt(-2) - tilt(-1)), (self.flock + 1.1, tilt(2.2) - tilt(-2))]
    def place(self, c, s, x=0., y=0., z=1., bg=1., light=0., flock=0.):
        """From the gallery of the spiral stair, at the height of the perch."""
        m = self.m; house(m, c, s, 1.04 * (1 + .55 * (z - 1)), .4 * x, .3 * y, .10, day=.5, cam="high"); evening(c, .55 * light)
        with view(c, x, y, z):
            a = swing(s, self.land); perch(c, 0, -.9, 9.4, a, k=1.35, top=5.2)
            for i, (d, who, t0) in enumerate(((2.3, "coral", self.t("a1") - .4), (3.7, "cream", self.b - .1))):
                if s > t0: X, Y = on_bar(0, -.9, a, d); X, Y, w, l, u = fly(s, t0, t0 + .9, (9, 3.5), (X, Y + .08), 1.0); bird(c, X, Y, 1.0, who, s, -1, wing=w, lift=l, turn=u)
            for i in range(14):
                t0 = self.flock + .09 * i; d = -4.5 + .33 * (i % 13); row = i // 13
                if s > t0: X, Y = on_bar(0, -.9, a, d); X, Y, w, l, u = fly(s, t0, t0 + 1.0, (-10, -2 + .5 * i), (X, Y + .07), 1.6); tiny(c, X, Y, 1.0, i, s, w)
            hang(c, 0, -.9, self.w["p1"], a, 1.25)
        railing(c, -2.75 - 1.3 * (z - 1))
    def wrong(self, c, s):
        z, x, y = path(s, (0, 1.0, 0, 0), (self.num - .5, 1.25, .9, .2)); f = ease(self.num, self.num + .5, s); self.place(c, s, x, y, z)
        if f > .01:
            q = ease(self.people, self.people + .4, s); g = ease(self.turn, self.turn + .7, s); y0 = 7 * (1 - f)
            board(c, 0, .35 + y0, 12.9, 6.5, 1, 0); r = 2.45 * (1 + .02 * sin(2 * s)); X = -3.35
            cloud(c, X, .1 + y0, r, s, mix("#8C7E74", "#C2352F", .8 * g)); self.w["co"].draw(c, X, .05 + y0); self.w["est"].draw(c, X, 3.0 + y0)
            if q < .99:                                             # the search: one design after another, tried and thrown away
                self.w["sea"].draw(c, 3.1, 3.0 + y0, 1, 1 - q)
                for i in range(15):
                    X1, Y1, on = .55 + 1.28 * (i % 5), 1.75 - 1.5 * (i // 5) + y0, clip(1.2 - abs((3.2 * (s - self.num)) % 15 - i)); box(c, X1, Y1, 1.12, 1.3, .12, mix("#EAD9B4", "#FFD9A0", on), 1 - q, "#C9A778", .04); N = [[(X1 - .34 + .34 * k, Y1 + (j - (1 + int(3 * U[31 * i + k][0])) / 2 + .5) * .30) for j in range(1 + int(3 * U[31 * i + k][0]))] for k in range(3)]
                    for A, B in zip(N, N[1:]): [line(c, [a_, b_], .025, "#8A7A66", 1 - q) for a_ in A for b_ in B]
                    [disc(c, *p, .09, "#8C5E3C", 1 - q) for A in N for p in A]
            if q > .01: r2 = r / np.sqrt(88); cloud(c, 3.1, 2.1 + y0, r2, s, "#6F9A4C", q); [arrow(c, (3.1 + v * 1.5, 2.1 + y0), (3.1 + v * .55, 2.1 + y0), .07, "#8A7A66", q) for v in (-1, 1)]; self.w["real"].draw(c, 3.1, 1.15 + y0, 1, q); self.w["real2"].draw(c, 3.1, .50 + y0, 1, q)
            g > .01 and self.w["n88"].draw(c, 3.1, -1.25 + y0, lerp(1.2, 1, g), g, room=6.0)
        e = self.during(s, self.eff, self.num, .5, .3)
        if e > .01: X, Y = -3.35, 1.75 + 5 * (1 - e); board(c, X, Y, 6.2, 2.1, 1, .010 * sin(1.2 * s)); self.w["ef1"].draw(c, X, Y + .42); self.w["ef2"].draw(c, X, Y - .38); self.src(c, "s0", e)
        self.src(c, "s1", f)
    def cheap(self, c, s):
        z, x, y = path(s, (0, 1.12, .7, .1)); self.place(c, s, x, y, z); a = ease(self.b + .9, self.b + 1.4, s) * (1 - ease(self.worry - .1, self.worry + .3, s))
        if a > .01:
            y0 = -7.5 * (1 - a); board(c, 0, .35 + y0, 12.9, 6.5, **GREEN); self.w["per"].draw(c, 0, 3.0 + y0); g = ease(self.far, self.far + 1.0, s); h = 3.6; self.w["may4"].draw(c, -4.4, -2.2 + y0); self.w["may5"].draw(c, -.8, -2.2 + y0, 1, clip(3 * g)); bar(c, -4.4, -1.7 + y0, 1.7, h); g > .02 and bar(c, -.8, -1.7 + y0, 1.7, lerp(h, h / 33, g))
            self.w["x33"].draw(c, 3.55, .9 + y0, 1, ease(self.far + .7, self.far + 1.1, s), room=5.4); [self.w[q].draw(c, 3.55, -.35 - .65 * i + y0, 1, ease(self.far + 1.1, self.far + 1.5, s)) for i, q in enumerate(("by", "by2"))]
        self.src(c, "s2", a)
    def bill(self, c, s):
        li = ease(self.flock + .2, self.flock + 1.6, s); z, x, y = path(s, (0, 1.0, 0, 0), (self.flock + .2, 1.2, -1.0, -.2)); self.place(c, s, x, y, z, light=li)
        a = ease(self.g17 - .55, self.g17 - .05, s) * (1 - ease(self.each - .1, self.each + .3, s))
        if a > .01:
            y0 = 7.5 * (1 - a); board(c, 0, .35 + y0, 12.9, 6.5, **GREEN); self.w["gr"].draw(c, 0, 3.0 + y0); g, q = lerp(.25, 1, ease(self.g17 - .1, self.g17 + .8, s)), ease(self.g3, self.g3 + .6, s); u = 3.7 / 17
            for X, v, f, k, n in ((-3.9, 17, g, "dc", "p17"), (2.9, 3, q, "all", "p3")): bar(c, X - 1.3, -1.75 + y0, 1.8, u * v * f); self.w[k].draw(c, X - .3, -2.25 + y0, 1, clip(4 * f)); self.w[n].draw(c, X + 1.55, -1.0 + y0, 1, clip(2.5 * f - 1.2))
            line(c, [(-6, -1.75 + y0), (6, -1.75 + y0)], .04, "#C9974E"); e = ease(self.ai, self.ai + .4, s); e > .01 and (self.w["ai"].draw(c, .55, 1.35 + y0, 1, e, room=7.0), arrow(c, (-3.3, .55 + y0), (-3.3, 2.1 + y0 + .15 * sin(4 * s)), .12, "#F0C890", e))
        self.src(c, "s3", a)
        b = ease(self.each + .2, self.each + .7, s)
        if b > .01:                                                 # each lamp dims, and there are more and more of them
            wash(c, .35 * b); n = int(4 + 90 * clip((s - self.each - .4) / 3.6) ** 1.6); dimmer = lerp(1, .35, clip((s - self.each - .5) / 1.6)); k = lerp(1.25, .60, clip((n - 4) / 60)); cols = int(lerp(4, 14, clip((n - 4) / 50))); rows = -(-n // cols)
            for i in range(n):
                j, r_ = i % cols, i // cols; X, Y = (j - (cols - 1) / 2) * 13.0 / cols, 2.7 - r_ * lerp(2.2, .92, clip((n - 4) / 60)); lamp(c, X, Y, .85 * k, s + i, dimmer * b)
    def verdict(self, c, s):
        house(self.m, c, s, 1.35, -.35 + .015 * (s - self.d), .4, .15, day=.5, cam="high"); a = swing(s, self.land)
        with view(c, 0, -.1, 1.0):
            perch(c, 0, 1.0, 11.4, a, k=1.5, top=5.2)
            for i in range(11): X, Y = on_bar(0, 1.0, a, -5.3 + .43 * i); tiny(c, X, Y + .08, 1.25, i, s, 0, .6)
            for d, who in ((3.3, "coral"), (4.7, "cream")): X, Y = on_bar(0, 1.0, a, d); bird(c, X, Y + .09, 1.05, who, s, -1)
        e, f = ease(self.d + .1, self.d + .5, s), ease(self.who, self.who + .4, s); g = ease(self.hold, self.hold + .4, s); h = ease(self.nt, self.nt + .4, s)
        for X, k, a_, ls, on in ((-3.3, "bill", e, ("ok1", "ok2"), g), (3.3, "who", f, ("nt",), h)):
            if a_ > .01: board(c, X, -1.75 - 3 * (1 - a_), 6.2, 2.75, a_, .008 * sin(s + X)); self.w[k].draw(c, X, -.95 - 3 * (1 - a_), 1, a_); [self.w[q].draw(c, X, -1.75 - .72 * i, 1, on) for i, q in enumerate(ls)]
            if k == "who" and h < 1 and a_ > .5: line(c, [(X - 1.3, -2.1), (X + 1.3, -2.1)], .05, "#C9A778", 1 - h)
        if s > self.hold: self.plate(c, "ours", 0, 3.45, ease(self.hold, self.hold + .3, s), 1.0) if False else enamel(c, self.w["ours"], 0, -3.62, .85, ease(self.hold, self.hold + .3, s))
    def film(self, c, s): self.cuts(c, s, (0, self.wrong), (self.b, self.cheap), (self.worry, self.bill), (self.d, self.verdict)); self.tag(c, a=1 if s < self.num or self.worry + .5 < s < self.g17 - 1.1 or s > self.each else 0)
