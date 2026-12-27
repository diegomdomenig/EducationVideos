"""13.1, scene 1: a sleeping dog, and two lines that nobody can count."""
from kit import *

T = dict(a1=0.5, b1=9.6, c1=21.4)
END = 39.4
MUSIC = [(0, .6), (5, .3), (34, .8)]
NOTES = [(Word(s, 40, "#3A2430"), x, y, r) for s, x, y, r in (("dog", -7.35, .55, -.05), ("asleep", -7.35, -.35, .04), ("red chair", -4.05, -1.28, -.03), ("rain", -4.75, 2.55, .05))]
AIM = [(-5.30, .74), None, None, (-3.4, 2.4)]
SRC = small("Rahmanzadehgervi et al. 2024 · four models, on average"); BIG = [Word("43%", 150, INK), Word("wrong", 100, INK)]; QU = Word("How often do they cross?", 58, "#3A2430"); T1, T2 = Word("How a Language Model", 104, INK), Word("Learned to See", 104, "#FFD98A")
READS = [Word(s, 42, INK) for s in ("a", "language", "model", "only", "ever", "reads", "words")]


class Two(Film):
    T, END, sid = T, END, "s01_two"
    def room(self, m, c, t, dark=0.):
        hall(m, c, t); framed(c, 0, -3.95, .75, 4.5, lit=1 - dark, t=t, dark=.25 * dark); framed(c, 8, 1.75, .75, 4.5, lit=1 - dark, dark=.25 * dark)
    def look(self, m, c, t):
        k = self.k; e = k(t, "a1", "shows", s=2.4); f = k(t, "a1", "other", s=1.5); b = k(t, "b1", "4", s=1.6); g = k(t, "b1", "but", s=1.5); w = k(t, "b1", "wrong", d=-.2); aside = k(t, "b1", "wrong", d=-1.0, s=1.0)
        x = lerp(lerp(lerp(0, -3.4, e), 1.75, f), -3.95, b); x = lerp(lerp(x, 1.75, g), 3.35, aside); z = 1 + .55 * e + .012 * sin(.4 * t) + .05 * clip((t - self.t("b1", "but")) / 8); y = .75 * e
        with cam(c, x, y, z):
            self.room(m, c, t); n = self.t("b1", "told")
            for i, (s, X, Y, q) in enumerate(NOTES):
                a = ease(n + .25 * i, n + .25 * i + .35, t) * (1 - g)
                if a > .01:
                    if AIM[i]: line(c, [(X, Y), (lerp(X, AIM[i][0], a), lerp(Y, AIM[i][1], a))], .04, CREAM, a); disc(c, *AIM[i], .07, CREAM, a)
                    with at(c, X, Y, .8 + .2 * a, q): box(c, .03, -.05, s.w * .8 + .4, .58, .04, "#000000", .35 * a); box(c, 0, 0, s.w * .8 + .4, .58, .04, CREAM, a); s.draw(c, 0, 0, .8, a)
            q = k(t, "b1", "often") 
            if q > .01: box(c, 1.75, -1.02, 4.3, .55, .05, CREAM, .96 * q); QU.draw(c, 1.75, -1.02, 1, q, room=4.0)
        w > .01 and (box(c, 4.55, .35, 4.5, 3.5, .2, NIGHT, .90 * w), BIG[0].draw(c, 4.55, 1.10, 1, w, room=3.9), BIG[1].draw(c, 4.55, -.55, 1, w, room=3.8)); note(c, SRC, 1, k(t, "b1", "asked")); note(c, ILL, -1)
    def ask(self, m, c, t):
        k = self.k; u = k(t, "c1", "so", d=0, s=8); look = lerp(-1, 1, k(t, "c1", "stumble", s=.9)); back = k(t, "c1", "i", s=1.); r = k(t, "c1", "language", d=-.3); d = k(t, "c1", "as", s=1.2)
        with cam(c, 0, .15 * u, 1.02 + .06 * u): self.room(m, c, t, .8 * d); attendant(c, -1.1, -3.95, 1.0, t, look * (1 - back) + .35 * sin(.8 * t) * back)
        if r > .01:
            e = self.t("c1", "language") - .3; rect(c, 0, -2.75, 15, 1.5, NIGHT, .72 * r); x = -(sum(w.w + .34 for w in READS) + .09 * 6) / 2
            for i, w in enumerate(READS): W = w.w + .34; wtile(c, w, x + W / 2, -2.75, W, .95, ease(e + .22 * i, e + .22 * i + .3, t), .25); x += W + .09
    def title(self, m, c, t):
        z = 1.08 + .02 * (t - self.t("c1") - 13)
        with cam(c, 0, .15, z): self.room(m, c, t, .8); attendant(c, -1.1, -3.95, 1.0, t, .3 * sin(.8 * t))
        rect(c, 0, 0, 15, 9, NIGHT, .55); a = ease(0, .5, t - self.T["c1"] - 14.0); T1.draw(c, 0, .8, 1, a, room=12.4); T2.draw(c, 0, -.75, 1, a, room=9)
    def shots(self): return [(0, "cut", self.look), (self.T["c1"] - .3, "fade", self.ask), (self.T["c1"] + 13.7, "fade", self.title)]
