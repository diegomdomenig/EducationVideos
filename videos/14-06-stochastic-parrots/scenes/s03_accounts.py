"""14.6, scene 3: two accounts of one dispute, the same size, in the same light."""
from kit import *

T = dict(a1=0.8, a2=22.5, b1=32.0)
END = 38.4
ESTIMATED = []
MUSIC = [(0, .35), (30, .4)]


class Accounts(Film):
    T, END, sid = T, END, "s03_accounts"
    TEXTS = {"L": ("Jeff Dean", 62, INKED), "R": ("Timnit Gebru", 62, INKED), "Ls": ("email to staff", 40, "#7A5A48"), "Rs": ("posts", 40, "#7A5A48"), "date": ("December 2020", 54, "#5A2E1E"),
             "L0": ("ignored research", 34, INKED), "L1": ("on efficiency and bias", 34, INKED), "L2": ("she set conditions", 34, INKED), "L3": ("resignation accepted", 34, INKED),
             "R0": ("named her conditions", 34, INKED), "R1": ("offered a last day", 34, INKED), "R2": ("fired at once", 34, INKED), "R3": ("over an email", 34, INKED),
             "eff": ("efficiency", 58, INKED), "bias": ("bias", 58, INKED), "src": ("as printed by Platformer and TechCrunch, December 2020", 30, SOFT)}
    def cues(self):
        t = self.t; self.news = t("a1", "news", d=-.8); self.two = t("a1", "jeff", d=-1.0); self.l = [t("a1", "ignored", d=-.2), t("a1", "making", d=-.2), t("a1", "conditions", d=-.4), t("a1", "accepted", d=-.3)]
        self.r = [t("a2", "named", d=-.2), t("a2", "offered", d=-.2), t("a2", "fired", d=-.2), t("a2", "over", d=-.2)]; self.b = t("b1", "but", d=0.); self.rest1 = t("a1", "biased", d=0.); self.turn = t("a2", d=-.35); open_ = (self.rest1 - self.l[0] + .5) + (self.turn - 1.0 - self.l[2] + .4); self.shut = min(self.r[0] - .6 + open_, t("b1", d=.3)); self.look = t("b1", "evidence")
    def closer(self, s):
        """Close on the line that is being spoken. Every close view of either sheet has the same size, and each sheet gets the same number of seconds of it."""
        Y = lambda i: .15 + 1.12 * (.62 - .98 * i); L, R = self.l, self.r; g0 = self.shut
        return path(s, (0, 1.0, 0, 0), (L[0] - .5, 1.62, 0, Y(.35)), (L[1], 1.62, 0, Y(1)), (self.rest1, 1.0, 0, 0), (L[2] - .4, 1.62, 0, Y(2)), (L[3] - .1, 1.62, 0, Y(3)), (self.turn - 1.0, 1.0, 0, 0),
                    (R[0] - .6, 1.62, 0, Y(.35)), (R[1] - .1, 1.62, 0, Y(1)), (R[2] - .1, 1.62, 0, Y(2)), (R[3] + .1, 1.62, 0, Y(3)), (g0, 1.0, 0, 0), d=.75)
    def table(self, c, s, z=1., x=0., y=0.):
        m = self.m; house(m, c, s, (1.7 + .0016 * s) * (1 + .5 * (z - 1)), -.9 + .3 * x, .55 + .3 * y, .22, day=.32)
        with view(c, .5 * x, .5 * y, 1 + .5 * (z - 1)):
            bench(c, -2.2)
            for X, sd in ((-6.0, 1), (6.0, 7)): c.save(); c.translate(X, 0); pot(c, 0, -3.1, 1.15); c.restore(); [frond(c, X, -1.9, 1.9, u + .03 * sin(.9 * s + j), 1.3, "#4C6C3C", n=14, seed=sd + j, lit=.5) for j, u in enumerate((.5, 1.1, 1.6, 2.1, 2.7))]
    def can(self, c, x, y, k, f=1):
        """A watering can, one on each side, the same for both."""
        with at(c, x, y, k):
            c.scale(f, 1); line(c, [(.7, .4), (1.5, 1.15)], .20, "#5C7A5A"); poly(c, [(1.35, 1.35), (1.75, .95), (1.85, 1.05), (1.45, 1.45)], "#46634A"); c.new_path(); ink(c, "#46634A"); c.set_line_width(.14); c.arc(-.75, .65, .55, .9, 5.2); c.stroke(); g = cairo.LinearGradient(-.8, 0, .8, 0); [g.add_color_stop_rgba(p, *rgb(q), 1) for p, q in ((0, "#8FB08A"), (.5, "#6A8C68"), (1, "#3F5B43"))]; c.set_source(g); c.move_to(-.8, 0); c.line_to(.8, 0); c.line_to(.68, 1.3); c.line_to(-.68, 1.3); c.close_path(); c.fill(); line(c, [(-.68, 1.3), (.68, 1.3)], .10, "#A9C6A0")
    def light(self, c, s):
        """Sun through the palms, wandering over a sheet: the same for both."""
        c.save(); rounded(c, 0, 0, 6.6, 6.3, .12); c.clip(); u = .55 * sin(.45 * s); glow(c, -1.2 + 2.2 * sin(.38 * s), .8 + .6 * cos(.31 * s), 4.2, "#FFD98A", .42)
        def shade():
            for i, (X, Y, a) in enumerate(((-4.6, 3.6, -.55), (4.8, 1.2, 2.75), (-4.4, -2.6, .35))): frond(c, X + u, Y + .3 * u, 5.4, a + .07 * sin(.7 * s + i), .8, "#7A6A3C", n=16, lw=.55, seed=3 * i, lit=0)
        self.over(c, .13, shade); c.restore()
    def sheet(self, c, s, side, x, y, k=1., f=1.):
        """One account. Both have the same size, hang in the same light and turn on the same pin. f: 1 facing us, 0 edge on."""
        if f < .02: return
        w = self.w; q = "L" if side < 0 else "R"; ts = self.l if side < 0 else self.r
        with at(c, x, y, k):
            c.scale(f, 1); board(c, 0, 0, 6.6, 6.3, 1, 0); self.light(c, s); w[q].draw(c, 0, 2.42, .86); w[q + "s"].draw(c, 0, 1.74, .86); line(c, [(-2.8, 1.30), (2.8, 1.30)], .04, "#C9A778")
            for i, t0 in enumerate(ts):                             # every line is there from the start; a soft stroke follows the voice, in the same way on both
                W = w[f"{q}{i}"]; e = ease(t0, t0 + .6, s); Y = .62 - .98 * i; e > .01 and box(c, -2.62 + (W.w + .3) * e / 2 - .12, Y - .04, (W.w + .3) * e, .64, .12, "#EFD092", .95); disc(c, -2.98, Y, .09, "#A8704A" if e > .3 else "#D9C39A"); W.draw(c, -2.62, Y, 1, 1, left=True, room=5.7)
    def told(self, c, s):
        """Two messengers carry copies of the two objections up to the perches."""
        m, t0 = self.m, self.b; house(m, c, s, 1.12 + .01 * (s - t0), .2, .1, .08, day=.38)
        for y, w in ((.9, 6.4), (2.9, 6.0)): perch(c, 0, y, w, .02 * sin(1.2 * s + y), k=1.0, top=4.8, word=self.w["p1" if y > 2 else "p3"], drop=.72)
        for i, (who, q, x0, x1, fc) in enumerate((("coral", "eff", -8.5, -4.4, 1), ("cream", "bias", 8.5, 4.6, -1))):
            f = ease(t0 + .1 + .25 * i, t0 + 1.1 + .25 * i, s); lf = ease(self.look + .1 + .3 * i, self.look + 2.2 + .3 * i, s); x, y = lerp(x0, x1, f), -2.6 + .9 * f + 1.1 * lf + .10 * sin(5 * s + i); w = self.w[q]; bird(c, x, y, 1.5, who, s, fc, wing=.55 + .42 * sin(15 * s + i), lift=1, look=(.4, .2), hold=lambda cc: card(cc, .35 * fc, .0, (w.w + .7) / 1.5, .85, lambda c2: w.draw(c2, 0, 0, 1 / 1.5)))
        front(m, c, s, .6)
    def film(self, c, s): self.cuts(c, s, (0, self.both), (self.b, self.told)); self.tag(c, a=1 if s < self.two or s > self.b else 0)
    def both(self, c, s):
        z, x, y = self.closer(s); self.table(c, s, z, x, y); a = ease(self.two, self.two + .7, s)
        if a < 1:                                                   # the bundle, folded shut, and a newspaper that comes down on it
            self.can(c, -5.1, -2.6 - 5 * a, 1.35, 1); self.can(c, 5.1, -2.6 - 5 * a, 1.35, -1); f = max(.01, pop(s, .3, .4))
            with at(c, 0, .15 - 8 * a, f): [page(c, .05 * (3 - i), .1 - .04 * (3 - i), 4.0, 5.0, .02 * (i - 3) + .01 * sin(s), 1, i) for i in range(7)]; rect(c, 0, .1, 4.15, .18, "#C96A4E"); rect(c, 0, .1, .18, 5.1, "#C96A4E"); disc(c, 0, .1, .2, "#B5543E")
            n = ease(self.news, self.news + .5, s)
            if n > .01:
                with at(c, .2, -.2 + 6 * (1 - n) - 8 * a, 1.0, -.09 + .6 * (1 - n)): rect(c, .1, -.12, 7.6, 4.6, SHADOW, .4); rect(c, 0, 0, 7.6, 4.6, "#F3E9D2"); self.w["date"].draw(c, 0, 1.65); line(c, [(-3.4, 1.15), (3.4, 1.15)], .05, "#6B5A48"); [rect(c, -2.45 + 2.45 * j, .75 - .28 * i, 2.1 if i % 5 else 1.4, .11, "#B7A88E") for j in range(3) for i in range(10) if not (j == 1 and i < 6)]; rect(c, 0, .08, 2.1, 1.5, "#D9C39A"); [leaf(c, 0, -.6, 1.3, u, "#8A8F68", .22, 1, lit=.2) for u in (.7, 1.57, 2.4)]
        if a > 0:                                                   # both, then one, then the other on its back, then both again
            g, h, y0 = ease(self.l[0] - .9, self.l[0] - .2, s), ease(self.shut, self.shut + .8, s), .15 + 8 * (1 - a); u = clip((s - self.turn) / .7); one = g * (1 - h); k = lerp(1, 1.12, one)
            with view(c, x, y, z):
                if u < .5 or h > 0: self.sheet(c, s, -1, (-3.45 * (1 - g)) if u < .5 else -3.45 - 9 * (1 - h), y0, k, cos(PI * u) if u < .5 else 1)
                if u >= .5 or g < 1: self.sheet(c, s, 1, 3.45 + 9 * g if u < .5 else 3.45 * h, y0, k, -cos(PI * u) if u >= .5 else 1)
        front(self.m, c, s, .75, which=(6, 7)); self.src(c, "src", a * max(1 - ease(self.l[0] - .9, self.l[0] - .5, s), ease(self.shut + .2, self.shut + .6, s)))
