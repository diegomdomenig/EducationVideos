"""14.6, scene 10: the grape and the banana again, and what a banana for a language model would be."""
from kit import *

T = dict(a1=1.2, b1=15.3, c1=19.0, d1=29.3, e1=50.9, f1=63.8)
END = 76.3
ESTIMATED = []
MUSIC = [(0, .4), (15, .3), (64, .5), (74, .6)]


class Banana(Film):
    T, END, sid = T, END, "s10_banana"
    TEXTS = {"q": ("“You are going to end up", 66, INKED), "q2": ("wearing the banana.”", 66, INKED), "ip": ("Irene Pepperberg, in an interview with Edge, 2003", 30, SOFT), "want": ("wanting to tell", 39, INKED), "want2": ("somebody something", 39, INKED), "ideas": ("how ideas", 39, INKED), "ideas2": ("hang together", 39, INKED), "z": ("Zimmerman et al. 2026, preprint", 32, SOFT), "hum": ("some models, some of the time", 44, INKED),
             "yes": ("yes", 60, CREAM), "no": ("no", 60, CREAM), "y51": ("51%", 84, CREAM), "n49": ("49%", 84, CREAM), "h1": ("Could a model trained only on text", 46, CREAM), "h2": ("ever understand language?", 46, CREAM), "s22": ("480 researchers, 2022: Michael et al.", 32, SOFT), "sto": ("Sto …", 74, INKED), "which": ("Which part?", 74, INKED), "next": ("Next", 54, "#8A4A34"), "nx": ("What Nobody Knows Yet", 76, INKED)}
    def cues(self):
        t = self.t; self.alex = t("a1", "decades", d=-.3); self.wants = t("a1", "wants", d=-.4); self.give = t("a1", "give", d=-.5); self.quiz = t("a1", "expect", d=.8); self.b = t("b1"); self.thr = self.b - 1.25; self.c = t("c1", d=-.45); self.tr = t("c1", "training", d=-.4); self.s3 = [t("c1", "ask", d=-.2), t("c1", "refuse", d=-.2), t("c1", "ask", 2, d=-.2), t("c1", "grape", d=-.4)]; self.even = t("c1", "one", d=-.2)
        self.d = t("d1", d=-.5); self.some = t("d1", "some", d=-.2); self.but = t("d1", "but", d=-.5); self.w1 = t("d1", "meaning", d=-.4); self.w2 = t("d1", "and", 2, d=-.4); self.hang_ = t("d1", "ideas", d=-.3); self.e = t("e1", d=-.5); self.half = t("e1", "half", d=-.3); self.half2 = t("e1", "half", 2, d=-.3); self.f = t("f1", d=-.5); self.keep = t("f1", "keep", d=-.3); self.know = t("f1", "agree", d=.9); self.end_ = self.know + 3.4
    def close(self, c, s):
        """The first shot again. Only the light has changed."""
        m = self.m; z = 1 + .006 * s; hx = 6.5 * (1 - ease(self.give, self.give + .9, s)); took = ease(self.b - 2.1, self.b - 1.6, s); th = clip((s - self.thr) / .42); us = self.during(s, self.quiz + .6, self.b - 2.3, .1, .1)
        house(m, c, s, 1.5 * z, -.5, .2, .10, day=1.); evening(c, .18)
        with view(c, .02 * sin(s), .02, z):
            face = 0. if us > .5 else 1.; perch(c, -2.0, -3.1, 9, .008 * sin(s), k=1.9, top=-2); bk = .35 * took * (th < .1); grey(c, -2.9, -2.95, 2.05, s, face, .14 * self.during(s, self.wants, self.wants + .9) + bk, look=(.5, -.45 * ease(self.give + .5, self.give + 1, s)) if face else (0, .05), nod=-.10 * ease(self.give + .5, self.give + 1, s) * (1 - us) * (1 - took) + .22 * self.during(s, self.thr - .35, self.thr, .3, .08) - .16 * self.during(s, self.thr, self.thr + .5, .06, .3), wide=.6 * us)
            bubble(c, 1.35, 2.15, 3.0, 2.7, (-1.0, 1.25), pop(s, self.wants)); f = pop(s, self.wants + .1); f > .02 and grape(c, 1.35, 2.12, .80 * f)
            q = .06 * sin(1.7 * s); bx, by = lerp(2.7 + hx, -.35, took), lerp(-1.15 + q, .55, took); hand(c, 2.6 + hx + 6 * ease(self.b - 1.6, self.b - .9, s), -1.3 + q, 1.0); th < .01 and banana(c, bx, by, lerp(1.15, 1.0, took), .15 + .5 * took); hand(c, 2.6 + hx + 6 * ease(self.b - 1.6, self.b - .9, s), -1.3 + q, 1.0, front_=True)
        front(m, c, s, .30, which=(0, 1, 3, 6, 7))
        if th > 0:                                                  # it hits the lens and slides down
            sl = clip((s - self.thr - .42) / 1.0) ** 1.6; X, Y = lerp(-.35, 2.9, th), lerp(.55, .6, th) + 1.6 * sin(PI * th) - 5.4 * sl; k = lerp(1., 4.0, th)
            if th >= 1: splat(c, 4.3, .75, 1.25, "#FBEDB4", .62, 2.2 * clip((s - self.thr - .5) / 5))
            banana(c, X, Y, k, .15 + 5.6 * th)
        a = ease(self.b + .15, self.b + .55, s)
        if a > .01: board(c, 2.55, -1.75 - 4 * (1 - a), 8.0, 2.6, a); self.w["q"].draw(c, 2.55, -1.2 - 4 * (1 - a), .65, a); self.w["q2"].draw(c, 2.55, -2.25 - 4 * (1 - a), .65, a)
        self.src(c, "ip", ease(self.alex, self.alex + .4, s)); self.tag(c)
    def loop(self, c, s):
        """Ask, refuse, ask again: it could still be training."""
        m, t0 = self.m, self.c; house(m, c, s, 1.12 + .005 * (s - t0), .4, .1, .16, day=1.); evening(c, .25); R = 2.35; cx, cy = 2.2, .35; on = [ease(t, t + .4, s) for t in self.s3]
        spots = [(cx + 1.25 * R * cos(u), cy + R * sin(u)) for u in (PI / 2 + .1, -.35, PI + .35)]
        for i in range(3):
            u0 = (PI / 2 + .1, -.35, PI + .35 - 2 * PI)[i] - .42; u1 = (-.35, PI + .35 - 2 * PI, PI / 2 + .1 - 2 * PI)[i] + .42; f = [on[1], on[2], on[3]][i]; n = 24
            if f > .02: P_ = [(cx + 1.25 * R * cos(lerp(u0, lerp(u0, u1, f), j / n)), cy + R * sin(lerp(u0, lerp(u0, u1, f), j / n))) for j in range(n + 1)]; line(c, P_, .13, "#F6E3BE"); arrow(c, P_[-3], P_[-1], .15, "#F6E3BE")
        for i, (X, Y) in enumerate(spots):
            e = ease(t0 + .3 + .15 * i, t0 + .7 + .15 * i, s); now = max(self.during(s, self.s3[i], self.s3[i] + .9, .15, .3), self.during(s, self.s3[3], self.s3[3] + 1.5) if i == 2 else 0); k = 1 + .10 * now; now > .01 and glow(c, X, Y, 2.4, "#FFF0C8", .8 * now); box(c, X + .07, Y - .1, 2.7 * k, 2.3 * k, .3, SHADOW, .45 * e); box(c, X, Y, 2.7 * k, 2.3 * k, .3, "#FFF8E8" if i else "#C98F5E", e, "#C9A778", .05)
            if e > .5: (bubble(c, X, Y + .15, 2.0, 1.45, (X - 1.0, Y - .85)), grape(c, X, Y + .12, .42)) if i == 0 else banana(c, X, Y, .85, .1 + .05 * sin(3 * s)) if i == 1 else grape(c, X, Y - .05, .72)
        perch(c, -4.4, -2.5, 4.6, .02 * sin(1.3 * s), k=1.35, top=5); grey(c, -4.6, -2.38, 1.45, s, 1. if s < self.even + 1.0 else 0., .45 * abs(sin(10 * s)) * max(self.during(s, self.s3[0], self.s3[0] + .5), self.during(s, self.s3[2], self.s3[2] + .6)), look=(.6, .1) if s < self.even + 1.0 else (0, 0), nod=.10 * self.during(s, self.s3[3] + .3, self.s3[3] + 1.0)); front(m, c, s, .7, which=(6, 7)); self.tag(c)
    def rune(self, c, x, y, w, seed, col="#5A4632", k=1., n=7):
        """A line in a made-up script."""
        for i in range(n):
            q = U[(seed * 17 + i) % 900]; X = x + w * i / n; h = .17 * k; kind = int(q[0] * 5); P_ = [[(0, -1), (0, 1), (1, .2)], [(0, 1), (1, 1), (.5, -1)], [(0, -1), (1, -1), (1, 1), (0, .3)], [(0, 0), (.5, 1), (1, 0), (.5, -1), (0, 0)], [(0, 1), (1, .3), (0, -.3), (1, -1)]][kind]; line(c, [(X + .55 * w / n * a, y + h * b) for a, b in P_], .055 * k, col)
    def tab(self, c, s):
        """The tablet, a page in an invented script, and then the banana."""
        m, t0, w = self.m, self.d, self.w; ban = ease(self.but + .5, self.but + 1.2, s); house(m, c, s, 1.7, -.8, .45, .14, day=1.); evening(c, .35); bench(c, -2.0, "#6A4230"); on = 1.
        def scr(q_):
            for i in range(4): self.rune(q_, -1.75, 1.0 - .66 * i, 2.7, 3 + i); f = ease(self.some + .30 * i, self.some + .3 + .30 * i, s); (tick(q_, 1.55, 1.0 - .66 * i, .40, f) if i in (0, 2, 3) else (line(q_, [(1.35, .55), (1.75, .15)], .08, "#B0785A", f), line(q_, [(1.75, .55), (1.35, .15)], .08, "#B0785A", f)))
        tablet(c, 2.9, .55, 1.45, s, on, .02, scr); X = lerp(-2.0, -1.9, ban)
        pg = ease(t0 + .5, t0 + 1.2, s) * (1 - ease(self.but, self.but + .5, s)); pg > .01 and (page(c, -2.3 - 5 * (1 - pg), -1.35, 2.6, 2.9, .12, 1, 3, "#FFF6DF", False), c.save(), c.translate(-2.3 - 5 * (1 - pg), -1.35), c.rotate(.12), [self.rune(c, -.95, .95 - .5 * i, 2.0, 3 + i, k=.9) for i in range(5)], c.restore())
        grey(c, -5.0, -2.9, 1.45, s, 1, .4 * ban * (s < self.but + 1.2), look=(.6, -.1), nod=-.10 * self.during(s, self.but + .2, self.but + 1.3) + .06 * sin(1.1 * s)); ban > .01 and banana(c, lerp(-3.4, -1.55, ban), lerp(-.2, -2.75, ban) + .9 * sin(PI * ban), 1.15, .15)
        h = self.during(s, self.some, self.but); h > .01 and (board(c, 1.2, 3.35, w["hum"].w + 1.0, 1.0, h), w["hum"].draw(c, 1.2, 3.35, 1, h)); self.src(c, "z", 1 - ease(self.but, self.but + .4, s)); self.tag(c)
    def ideas(self, c, s):
        """Two views of where meaning lies, the same size, in the same light."""
        m, t0, w = self.m, self.w1, self.w; house(m, c, s, 1.3 + .004 * (s - t0), -.3, .1, .22, day=1.); evening(c, .35); r2 = ease(self.w2, self.w2 + .5, s)
        for i, (X, k, a) in enumerate(((-3.45, "want", ease(t0 + .1, t0 + .6, s)), (3.45, "ideas", ease(t0 + .1, t0 + .6, s)))): board(c, X, .25 + 7 * (1 - a), 6.6, 6.3); on = 1 if i == 0 else r2; [w[q].draw(c, X, y + 7 * (1 - a), 1, max(.35, on)) for q, y in ((k, -1.68), (k + "2", -2.32))]
        y0 = 7 * (1 - ease(t0 + .1, t0 + .6, s)); X = -3.45
        if y0 < 6.5:
            person(c, X - 1.75, .55 + y0, .92, "#6B3F26", "#C9785A", "#E8B088", s, False, .8, look=.6); person(c, X + 1.75, .55 + y0, .92, "#2E1F22", "#6F8F55", "#8E5E40", s, False, .8, look=-.6); f = (s * .45) % 1; hx, hy = X - 1.05 + 2.1 * f, 2.15 + .55 * sin(PI * f) + y0; letter(c, hx, hy, .42, .15 * sin(4 * s), 1, True)
            N = [(3.45 + a + .05 * sin(1.2 * s + i), .75 + b + y0 + .05 * cos(1.4 * s + i)) for i, (a, b) in enumerate(((0, 1.75), (-2.1, .75), (2.1, .85), (-1.35, -1.35), (1.4, -1.3), (0, .1)))]; [line(c, [N[i], N[j]], .08, "#C98A5A", .5 + .5 * r2 * (.5 + .5 * sin(3 * s + i + j))) for i in range(6) for j in range(i)]
            for i, p in enumerate(N): glow(c, *p, .9, "#FFD58A", .6 * r2); disc(c, *p, .36, "#FFF6E0"); disc(c, *p, .30, ("#A8573C", "#6F8F55", "#D9A05A", "#8A5A72", "#B5794A", "#5E7F3E")[i])
        self.tag(c)
    def halves(self, c, s):
        m, t0, w = self.m, self.e, self.w; house(m, c, s, 1.15 + .004 * (s - t0), 0, .1, .12, day=1., cam="low"); evening(c, .55); f = ease(t0 + .1, t0 + .6, s); y0 = -7.5 * (1 - f); board(c, 0, .35 + y0, 12.9, 6.5, **GREEN); w["h1"].draw(c, 0, 3.0 + y0); w["h2"].draw(c, 0, 2.3 + y0); a, b = ease(self.half, self.half + .9, s), ease(self.half2, self.half2 + .9, s)
        line(c, [(-5.8, -1.75 + y0), (5.8, -1.75 + y0)], .05, "#C9974E")
        for i in range(480):                                       # one dot for each person asked: 245 yes, 235 no
            q = U[i]; yes = i < 245; j = i if yes else i - 245; g = ease(0, 1, clip(1.5 * (a if yes else b) - .5 * j / 245)); x0 = lerp(-5.6, -5.6 if yes else 1.0, a) + lerp(11.2, 11.2 if yes else 4.6, a) * q[0] + .22 * sin(.9 * s + 9 * q[1]); yy = -1.45 + 3.0 * q[1] + .18 * sin(1.1 * s + 9 * q[0]); disc(c, lerp(x0, (-4.9 if yes else .7) + .185 * (j % 14), g), lerp(yy, -1.62 + .18 * (j // 14), g) + y0, .075, CREAM)
        for X, g, k, n in ((-3.7, a, "yes", "y51"), (1.9, b, "no", "n49")): w[k].draw(c, X, -2.28 + y0, .9, clip(2 * g - .2)); w[n].draw(c, X + 2.7, -.4 + y0, .92, clip(2 * g - 1))
        self.src(c, "s22", f); self.tag(c)
    def lamps(self, c, s):
        """Evening. The parrot takes a deep breath, and thinks again."""
        m, t0, w = self.m, self.f, self.w; b0 = self.know; en = ease(self.end_, self.end_ + .5, s); z, vx, vy = path(s, (0, 1.0, 0, 0), (b0 + .9, 1.45, -.95, .45), (self.end_ - .3, 1.0, 0, 0), d=1.0); house(m, c, s, (1.18 + .008 * (s - t0)) * (1 + .3 * (z - 1)), .3 + .3 * vx, .1 + .3 * vy, .05, day=1.); k = ease(t0, t0 + 2.5, s); evening(c, lerp(.55, 1.0, k))
        c.save(); c.scale(z, z); c.translate(-vx, -vy)
        for i, (x, y, k_) in enumerate(((-5.6, 2.3, 1.1), (5.8, 2.6, 1.0), (-1.9, 2.9, .8), (2.6, 3.1, .75), (.4, 1.7, .45), (-3.6, 1.6, .5))): lamp(c, x, y, k_, s, ease(t0 + .5 + .3 * i, t0 + .9 + .3 * i, s))
        tablet(c, 3.7, -1.35, .92, s, ease(t0 + 1.2, t0 + 1.7, s), -.05, lambda q: chat(q, s, 3)); box(c, 3.7, -3.2, 6.0, .26, .08, "#6A4230"); perch(c, -3.0, -2.9, 6.0, .02 * sin(1.1 * s), k=1.35, top=5); br = self.during(s, self.keep, b0 + .1, 1.6, .2); st = self.during(s, b0, b0 + 1.0, .15, .1)
        grey(c, -3.2, -2.78, 1.45, s, 1, .5 * st + .3 * self.during(s, b0 + 1.5, b0 + 2.2), look=(.6, .1), puff=1.4 * br, nod=.08 * br - .22 * ease(b0 + .9, b0 + 1.3, s), wide=.5 * ease(b0 + .9, b0 + 1.2, s)); flies(c, s, k)
        for q, a0, a1 in (("sto", b0 + .1, b0 + 1.05), ("which", b0 + 1.45, 999)):
            f = pop(s, a0, .35) * (1 - ease(a1 - .15, a1, s)); f > .02 and (1 - en) > .01 and (bubble(c, .6, 1.85, (w[q].w * .82 + 1.0) * min(1, f), 1.5 * min(1, f), (-1.15, .55)), w[q].draw(c, .6, 1.85, .82 * min(1, f)))
        c.restore()
        if en > .01: board(c, .6, 2.62 + 5 * (1 - en), 10.4, 2.3); w["next"].draw(c, .6, 3.25 + 5 * (1 - en), .9); w["nx"].draw(c, .6, 2.25 + 5 * (1 - en), 1, 1, room=9.4)
        front(m, c, s, .55, which=(0, 1, 3, 6, 7)) if en < .01 else front(m, c, s, .55, which=(0, 3)); self.tag(c)
    def film(self, c, s): self.cuts(c, s, (0, self.close), (self.c, self.loop), (self.d, self.tab), (self.w1, self.ideas), (self.e, self.halves), (self.f, self.lamps))
