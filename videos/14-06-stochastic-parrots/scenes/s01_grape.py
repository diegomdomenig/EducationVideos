"""14.6, scene 1: a parrot asks for a grape, and has picked up two words."""
from kit import *

T = dict(a1=2.6, b1=10.2, c1=24.9)
END = 34.5
ESTIMATED = []
MUSIC = [(0, .5), (9, .4), (28, .5)]
ECHO = [(-5.05, 3.05, .40), (-1.65, 3.3, .37), (1.65, 3.15, .38), (5.05, 3.3, .39), (-5.0, 1.35, .36), (2.6, -3.35, .38)]


class Grape(Film):
    T, END, sid = T, END, "s01_grape"
    TEXTS = {"sp": ("Stochastic parrot!", 60, INKED), "t1": ("Stochastic Parrots,", 100, "#FFF9E6"), "t2": ("Five Years On", 100, "#FFF9E6"), **{f"w{i}": (w, 62, INKED) for i, w in enumerate(("the", "word", "that", "often", "comes", "next"))}}
    def cues(self): t = self.t; self.quiz = t("a1", "hold", d=-.3); self.b = t("b1", d=-.7); self.two = t("b1", "two", d=-.1); self.say = t("b1", "language", d=-.2); self.paper = t("b1", "paper", d=-.4); self.insult = t("b1", "insult"); self.string = t("b1", "strings", d=-.5); self.idea = t("b1", "no", d=-.1); self.c = t("c1", d=-.5); self.title = t("c1", "rest", d=2.6)
    def close(self, c, s):
        """The first shot: leaves, parrot, grape, banana."""
        m = self.m; z = 1 + .010 * s; hx = 6.5 * (1 - ease(1.5, 2.4, s)) + 7 * ease(self.quiz + .1, self.quiz + .9, s); us = ease(self.quiz - .05, self.quiz + .15, s)
        house(m, c, s, 1.5 * z, -.5 + .02 * s, .2, .10, day=0)
        with view(c, .02 * s, .02 * s, z):
            face = 1. if us < .5 else 0.; perch(c, -2.0, -3.1, 9, .008 * sin(s), k=1.9, top=-2)
            grey(c, -2.9, -2.95, 2.05, s, face, .16 * self.during(s, .8, 2.2) + .10 * abs(sin(9 * s)) * self.during(s, .8, 1.7), look=(.5, -.45 * ease(1.9, 2.3, s)) if face else (0, .05), nod=-.07 * ease(1.9, 2.3, s) * (1 - us), wide=.8 * us)
            bubble(c, 1.35, 2.15, 3.0, 2.7, (-1.0, 1.25), pop(s, .75)); f = pop(s, .85); f > .02 and grape(c, 1.35, 2.12, .80 * f)
            q = .06 * sin(1.7 * s); hand(c, 2.6 + hx, -1.3 + q, 1.0); banana(c, 2.7 + hx, -1.15 + q, 1.15, .15); hand(c, 2.6 + hx, -1.3 + q, 1.0, front_=True)
        front(m, c, s, .25 + .1 * ease(.3, 3, s), which=(0, 1, 3, 6, 7))
        w = 1 - ease(.25, 1.15, s)                                                              # the wet leaf that is pushed aside
        if w > 0: c.save(); c.translate(-9 * (1 - w), 1.5 * (1 - w)); c.rotate(.5 * (1 - w)); leaf(c, -10.5, -4.2, 19, .30, "#3D6B3C", .40, 1., lit=.5, drops=40); c.restore()
    def words_(self, c, s):
        """The two words, the echo in the leaves, words on a string."""
        m = self.m; b = self.b; k = ease(self.string - .2, self.string + .5, s); house(m, c, s, 1.12 + .008 * (s - b), .5, .1, .12, day=0)
        x = -1.5 * k; tablet(c, 3.4 + 7 * k, -.75, 1.12, s, ease(b + .3, b + .8, s), -.05, lambda q: chat(q, s, 1 + int(clip((s - b - .8) / .8, 0, 2))))
        with at(c, 3.4 + 7 * k, -2.75): box(c, 0, -.15, 6.6, .26, .08, "#8A5A38"); line(c, [(-3.2, 0), (3.2, 0)], .05, "#FFD9A0", .6)
        perch(c, -3.5, -2.9, 6.4, .02 * sin(1.1 * s), k=1.35, top=4.6); talk = max(self.during(s, self.two, self.two + .9), self.during(s, self.say, self.say + 1.), self.during(s, self.insult, self.insult + 1.0)); done = ease(self.idea, self.idea + .3, s)
        gx = -3.7; grey(c, gx, -2.78, 1.32, s, 1., .55 * talk * (.55 + .45 * abs(sin(10 * s))), look=(.7, -.2 + .5 * done), nod=-.10 * (1 - k) + .10 * done, turn=-.05, wide=.8 * done)
        for i, (X, Y, z) in enumerate(ECHO):                                                      # like an echo, each in front of a leaf
            f = pop(s, self.say + .5 + .13 * i, .3) * (1 - ease(self.string - .6 + .04 * i, self.string - .45 + .04 * i, s)); f > .02 and self.say_(c, X, Y, z * f, (X - .7 * np.sign(X), Y - .75))
        f = pop(s, self.two, .3) * (1 - ease(self.string - .5, self.string - .3, s)); f > .02 and self.say_(c, 1.6, 1.62, .78 * f, (-1.65, .10))
        if k > .01:                                                                                # the string of words comes out of its beak
            L = lambda i: (-.75 + 1.23 * i, .55 + .30 * cos(1.0 * i - .5) - .10 * i + .05 * sin(1.6 * s + i)); n = clip((s - self.string) / .42, 0, 6); pts = [(-2.05, -.15)] + [L(i) for i in range(6) if i < n]; line(c, pts, .05, "#8A5A38"); xs = 0
            for i in range(6):
                f = pop(s, self.string + .1 + .42 * i, .3)
                if f > .02: X, Y = L(i); w = self.w[f"w{i}"]; u = .12 * sin(1.3 * s + i); X += .02 * i; Y += (.75 if i % 2 else -.60); line(c, [L(i), (X, Y + (.3 if not i % 2 else -.3))], .035, "#8A5A38"); c.save(); c.translate(X, Y); c.rotate(.4 * u); c.scale(f, f); box(c, .05, -.07, w.w * .85 + .5, .82, .12, SHADOW, .4); box(c, 0, 0, w.w * .85 + .5, .82, .12, "#FFF6E0", 1, "#C9A778", .04); w.draw(c, 0, 0, .85); c.restore()
        front(m, c, s, .45, which=(0, 1, 3, 6, 7))
    def say_(self, c, x, y, z, tail): w = self.w["sp"]; bubble(c, x, y, (w.w + 1.1) * z, 1.65 * z, tail); w.draw(c, x, y, z)
    def paper_(self, c, s):
        """Between the palms hangs a bundle of pages, folded shut. Then the title, on misted glass."""
        m, t0 = self.m, self.c; z = 1 + .035 * ease(t0, t0 + 6, s); ti = ease(self.title - .5, self.title, s); house(m, c, s, 1.05 * z, 0, 0, 0, day=0, cam="up")
        u = .05 * sin(1.5 * (s - t0)); line(c, [(0, 4.6), (0, 2.4)], .06, "#8A5A38")
        c.save(); c.translate(0, 2.4); c.rotate(u); c.translate(0, -2.4)
        for i in range(7): page(c, .05 * (3 - i), .1 - .04 * (3 - i), 3.6, 4.6, .025 * (i - 3), 1, i)
        rect(c, 0, .1, 3.75, .16, "#C96A4E"); rect(c, 0, .1, .16, 4.7, "#C96A4E"); [fillbez(c, [(0, .1), (q * .5, .75), (q * 1.1, .7), (q * .95, .2), (q * .85, -.15), (q * .3, .0), (0, .1)], "#E2775A") for q in (-1, 1)]; disc(c, 0, .1, .15, "#B5543E"); c.restore()
        th = self.title - 1.9; perch(c, 4.4, -2.95, 4.2, .015 * sin(s), k=1.1, top=4.6); grey(c, 4.4, -2.85, 1.12, s, -1 if s < th + .5 else 0, .7 * self.during(s, th + .2, th + .9, .15, .15), look=(-.6, .1), nod=.08 * self.during(s, th, th + 1.2), wide=.5 * self.during(s, th, th + 1))
        drips(c, s, 1 - ti)
        if ti > .01:
            c.push_group(); house(m, c, s, 1.35 * z, 0, 0, 0, day=0, cam="up"); rect(c, 0, 0, 20, 12, "#EFE8C8", .55)
            for i in range(70): q = U[200 + i]; disc(c, -7 + 14 * q[0], -4 + 8 * q[1], .015 + .04 * q[2] ** 3, "#FFFFF4", .7)
            for i in range(9): q = U[280 + i]; Y0 = -4 + 8 * q[1]; line(c, [(-6.8 + 13.6 * q[0], Y0), (-6.8 + 13.6 * q[0], Y0 - .4 - .35 * (s - self.title) * q[2])], .035, "#FFFFF4", .5)
            g = clip((s - self.title - .2) / 1.7); W1, W2 = self.w["t1"], self.w["t2"]
            for w, y, a, b in ((W1, .95, 0, .56), (W2, -.75, .56, 1.)):
                f = clip((g - a) / (b - a)); c.save(); c.rectangle(-w.w / 2 - .4, y - 1.2, (w.w + .8) * f, 2.4); c.clip(); [w.draw(c, dx, y + dy, 1, .55, "#4F6A48") for dx, dy in ((.04, -.05), (-.02, -.02), (0, 0), (.02, .03), (-.04, .04))]; w.draw(c, 0, y, 1, 1, "#3E5A3C"); c.restore()
                0 < f < 1 and disc(c, -w.w / 2 - .4 + (w.w + .8) * f, y, .22, "#C98A62")
            c.pop_group_to_source(); c.paint_with_alpha(ti)
    def film(self, c, s):
        self.cuts(c, s, (0, self.close), (self.b, self.words_), (self.c, self.paper_))
        self.tag(c, side=1, a=1 - ease(self.title - .5, self.title, s))
