"""14.6, scene 2: the paper opens, and four of its claims are hung on four perches."""
from kit import *

T = dict(a1=1.2, b1=7.3, c1=18.1, c2=34.1, d1=47.5)
END = 55.0
ESTIMATED = []
MUSIC = [(0, .4), (45, .5)]
Y4 = (2.3, .80, -.70, -2.20)

SPARKS = {7: (-.48, 1.02), 9: (-.12, -.91)}         # where "stochastic parrot" really stands: page 617, top left, and page 619, bottom of the left column


class Claims(Film):
    T, END, sid = T, END, "s02_claims"
    TEXTS = {"q1": ("Can Language Models", 74, INKED), "q2": ("Be Too Big?", 96, INKED), "n0": ("Emily M. Bender", 44, INKED), "n1": ("Timnit Gebru", 44, INKED), "n2": ("Angelina McMillan-Major", 44, INKED), "n3": ("Shmargaret Shmitchell", 44, INKED), "pen": ("a pen name of Margaret Mitchell", 32, "#7A5A48"),
             "d1": ("“just a description", 62, INKED), "d2": ("of what these systems", 62, INKED), "d3": ("actually are”", 62, INKED), "eb": ("Emily Bender", 46, "#8A4A34"), "srcb": ("IEEE Spectrum, 30 June 2026", 32, SOFT), "sp2": ("an insult?", 130, "#8A4A34"),
             "r1": ("“… without any reference", 60, INKED), "r2": ("to meaning”", 60, INKED), "srcp": ("Bender et al. 2021, p. 617", 32, SOFT), "pay": ("pays", 42, INKED), "gain": ("gains", 42, INKED)}
    def cues(self):
        t = self.t; self.b = t("b1", d=-.45); self.two = t("b1", "twice", d=-.3); self.ins = t("b1", "emily", d=-.4); self.desc = t("b1", "insult", d=0.)
        self.c = t("c1", d=-.45); self.cl = [t("c1", "growing", d=-.4), t("c1", "models", 2, d=-.3), t("c2", d=-.4), t("c2", "we", d=-.4)]; self.q = t("c2", "together", d=-.3); self.d = t("d1", d=-.5); self.bet = t("d1", "on"); self.pays = t("c1", "those"); self.gains = t("c1", "gain")
    def paper(self, c, s):
        m = self.m; op = ease(.25, 1.3, s); house(m, c, s, 1.15 + .006 * s, 0, 0, .25, day=.12, cam="up"); sc = ease(self.b - .1, self.b + .8, s); go = clip((s - self.b - .5) / max(.5, self.two - self.b - .2))
        with view(c, 0, .35 * sc, 1.0 + .012 * s):
            for i in range(13):                                    # like a fan of palm leaves
                k = i - 6; u = -.155 * k * op; c.save(); c.translate(0, -6.2); c.rotate(u); c.translate(0, 6.2); page(c, 0, 0 - .06 * abs(k), 5.2, 7.2, 0, 1, i + 3, mix("#FFFBEE", "#EBD9B4", .10 * abs(k))); c.restore()
            u = lerp(0, -.0, op); f = ease(.7, 1.3, s); board(c, 0, .1, 8.6 * lerp(.62, 1, f), 7.0, 1, 0, 1, "#FFFBEE", "#E0CDA4")
            a = ease(1.15, 1.5, s); self.w["q1"].draw(c, 0, 2.45, 1, a, room=8.0); self.w["q2"].draw(c, 0, 1.35, 1, a, room=8.0)
            for i in range(4): e = ease(1.6 + .35 * i, 2.0 + .35 * i, s); w = self.w[f"n{i}"]; y = .10 - .80 * i; box(c, 0, y, w.w + .7, .66, .10, "#F0DFB8", e, "#C9A778", .03); w.draw(c, 0, y, 1, e)
            self.w["pen"].draw(c, 0, -2.92, 1, ease(3.0, 3.4, s))
    def count(self, c, s):
        """A light runs over fourteen pages and stops twice."""
        m, t0 = self.m, self.b; house(m, c, s, 1.25 + .006 * s, 0, 0, .35, day=.15, cam="up"); f = clip((s - t0 - .35) / 2.6) * 14
        out = ease(self.ins - .1, self.ins + .5, s)
        if out < 1:
            for i in range(14):
                x, y = -6.0 + 2.0 * (i % 7), 1.75 - 3.55 * (i // 7) - 6 * out; e = max(.01, pop(s, t0 + .02 * i, .3)); c.save(); c.translate(x, y); c.scale(e, e); page(c, 0, 0, 1.75, 3.1, .03 * sin(i * 2 + s), 1, i); on = clip(1 - abs(f - i - .5) * 1.1)
                on > .01 and (c.save(), c.rectangle(-.87, -1.55, 1.75, 3.1), c.clip(), rect(c, 0, 1.55 - 3.1 * clip(f - i), 1.75, .5, "#FFE9A0", .55), c.restore())
                if i in SPARKS and f > i + .5: g = min(1, (f - i - .5) * 3); X, Y = SPARKS[i]; glow(c, X, Y, 1.3, "#FFD54A", .9 * g * (.85 + .15 * sin(4 * s))); rect(c, X, Y, .62, .14, "#E8A820", g)
                c.restore()
        if out > 0:
            with at(c, 0, .15 - 6 * (1 - out) * (-1)): 
                board(c, 0, 0, 10.6, 5.6, 1, .008 * sin(s)); w = self.w["eb"]; box(c, 0, 2.05, w.w + .7, .72, .10, "#F0DFB8", 1, "#C9A778", .03); w.draw(c, 0, 2.05)
                if s < self.desc: self.w["sp2"].draw(c, 0, -.1, 1 + .02 * sin(6 * s)); 
                else: [self.w[k].draw(c, 0, .85 - 1.15 * i, 1, ease(self.desc + .12 * i, self.desc + .4 + .12 * i, s)) for i, k in enumerate(("d1", "d2", "d3"))]
    def icon(self, c, i, s, t0):
        """What a claim is about, on a large card beside its perch."""
        f = ease(t0 + .2, t0 + .6, s)
        if i == 0:                                                 # a cable that glows, coins that go one way
            pts = [(-3.6 + .18 * j, 1.15 + .42 * sin(.44 * j)) for j in range(41)]; line(c, pts, .42, "#3A2A22"); g = clip((s - t0 - .3) / 2.5); [glow(c, *pts[j], 1.0, "#FFB347", .5 * g * (.8 + .2 * sin(5 * s - .5 * j))) for j in range(0, 41, 4)]; line(c, pts, .20, mix("#8A4A2A", "#FFD27A", g)); go = clip((s - self.gains) / 1.6)
            for q, kk, X, n in ((ease(self.pays - .2, self.pays + .2, s), "pay", -2.0, 6 - 4 * go), (ease(self.gains - .3, self.gains + .1, s), "gain", 2.0, 1 + 5 * go)):
                self.w[kk].draw(c, X - .85, -1.1, 1, q)
                for j in range(int(np.ceil(n))): u = min(1, n - j); y = -1.85 + .27 * j + .5 * (1 - u); c.save(); c.translate(X + .85, y); c.scale(1, .36); disc(c, 0, -.22, .62, "#7A4A26", q * u); disc(c, 0, 0, .62, "#D09258", q * u); disc(c, 0, 0, .44, "#B9773F", q * u); c.restore()
        elif i == 1: crate(c, -1.7, -.25, 1.35, 0, 1, .5 + .5 * sin(2.5 * s), 2); crate(c, 1.7, -.25, 1.35, 0, 1, .5 - .5 * sin(2.5 * s), 5); [page(c, -2.4 + 1.6 * j + .2 * sin(s + j), 2.0 - ((s * .9 + .37 * j) % 1) * 1.0, .5, .65, .4 * sin(2 * s + j), 1 - ((s * .9 + .37 * j) % 1), j, "#FFF6DF", False) for j in range(4)]
        elif i == 2:                                               # a crooked mirror: many of one kind of leaf, few of the other
            for j in range(9): X = -2.75 + .46 * (j % 5); Y = .85 - 1.5 * (j // 5); big = j not in (3, 7); leaf(c, X, Y - .35, 1.25, 1.4, "#5E8A3E" if big else "#C96A4E", .30, f)
            with at(c, 1.6, .1, 1, -.10 + .03 * sin(1.3 * s)): box(c, 0, 0, 2.9, 3.1, 1.2, "#8A5A34", 1); box(c, 0, 0, 2.5, 2.7, 1.05, "#F6EFD6", 1); c.save(); rounded(c, 0, 0, 2.5, 2.7, 1.05); c.clip(); [leaf(c, -.95 + .32 * (j % 6), .35 - 1.25 * (j // 6), 1.15, 1.45, "#5E8A3E" if j != 8 else "#C96A4E", .30, f * (1 if j != 8 else .55)) for j in range(12)]; poly(c, [(-1.3, .4), (-.4, 1.4), (-.1, 1.4), (-1.3, 0)], "#FFFFFF", .35); c.restore()
        else: letter(c, 0, .0 + .06 * sin(1.4 * s), 1.55, .05 * sin(.9 * s), 1); q = .5 + .5 * sin(3 * s); box(c, 1.0, .95, 1.1, .5, .06, None, 1, mix("#C96A4E", "#E8B08A", q), .045)
    def four(self, c, s):
        m = self.m; T0 = self.c; day = .2; cl = self.cl
        keys = [(0, 0, 0, 1.0)] + [(cl[i] - .25, 2.0, Y4[i] - .05, 1.62) for i in range(4)] + [(self.d - .1, 0, 0, 1.0)]; x, y, z = path(s, *keys, d=1.0); bg = 1 + .5 * (z - 1)
        house(m, c, s, 1.02 * bg, x * .5, y * .5, .12, day=day)
        near = [self.during(s, cl[i], (cl[i + 1] if i < 3 else self.q), .5, .3) for i in range(4)]
        with view(c, x * z / z, y, z):
            for i in (3, 2, 1, 0):
                t0 = T0 + .15 + .16 * i; f = ease(t0, t0 + .7, s); yy = lerp(Y4[i] + 7.5, Y4[i], f); a = swing(s, [(t0 + .5, .0)]) + nudge(s, t0 + .6, .10) + nudge(s, cl[i], .05); a += .012 * sin(1.1 * s + i); hung = pop(s, cl[i] + .1, .35) if i < 4 else 0
                perch(c, 0, yy, 6.2, a, (Y4[i - 1] + 7.5 * (1 - f) if i else 4.8), None, .8); hung > .02 and hang(c, 0, yy, self.w[f"p{i+1}"], a, .8, 0, min(1, hung))
        front(m, c, s, .55)
        for i in range(4):
            n = near[i]
            if n > .01:
                with at(c, 2.55, .0 - .0 + 1.0 * (1 - n), 1, .012 * sin(1.2 * s)): board(c, 0, 0, 8.0, 4.7, n); c.save(); c.scale(1.12, 1.12) if i == 2 else None; self.over(c, n, lambda: self.icon(c, i, s, cl[i])); c.restore()
        qa = self.during(s, self.q, self.d - .2, .4, .3)
        if qa > .01: board(c, 0, .3, 11.6, 3.9, qa); self.w["r1"].draw(c, 0, .95, 1, qa); self.w["r2"].draw(c, 0, -.35, 1, qa); self.src(c, "srcp", qa)
        pa = ease(self.d + .2, self.d + .9, s)
        if pa > .01: pillar(c, -6.2 - 1.8 * (1 - pa), .8, self.w["for"]); pillar(c, 6.2 + 1.8 * (1 - pa), .8, self.w["against"])
        if s > self.bet: eyes(c, [(x_, y_, k, self.bet + .15 + .14 * i) for i, (x_, y_, k) in enumerate(((-4.6, 2.5, 1.1), (4.7, 2.9, .9), (-4.9, -1.7, 1.3), (4.8, -2.0, 1.2), (4.5, .5, 1.), (-4.5, .6, .9), (-3.7, 3.4, .8), (3.9, -3.2, 1.), (-3.6, -3.1, .9), (5.0, 1.8, .8), (-5.0, -.4, .7)))], s)
    def film(self, c, s):
        self.cuts(c, s, (0, self.paper), (self.b, self.count), (self.c, self.four)); card_ = self.during(s, self.desc, self.c - .5); self.src(c, "srcb", card_); self.tag(c, a=1 - card_ if s > self.b else 0)
