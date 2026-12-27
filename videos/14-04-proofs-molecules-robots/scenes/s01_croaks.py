"""14.4, scene 1: three frogs in the willow pond make announcements."""
from kit import *

T = dict(a1=0.5, b1=5.9, c1=9.9, d1=14.5, e1=19.2)
END = 34.4
MUSIC = [(0, .5), (6, .3), (20, .3), (31, .7)]


class Croaks(Film):
    T, END, sid = T, END, "s01_croaks"
    TEXTS = {"title": ("Proofs, Molecules, Robots", 74, CREAM), "sub": ("Who did the checking?", 58, LAMP), "said": ("what the announcements say", 30, SOFT)}
    def cues(self): T = self.T; self.k = dict(pick=self.t("e1", "which"), settled=self.t("e1", "one"), out=T["e1"] + 11.8)
    def film(self, c, s):
        m, T, k = self.m, self.T, self.k; b, cc, d, e = T["b1"], T["c1"], T["d1"], T["e1"]
        x, y, z = path(s, (0, .0, .25, 1.0), (b - .5, -3.3, -.9, 1.42), (cc - .5, 0, -.8, 1.42), (d - .5, 3.1, -.9, 1.42), (e - .4, 0, -.1, 1.04), (k["out"] - .4, 0, .35, 1.0)); z += .012 * s if s < b else .02 + .011 * max(0, min(s, k["out"] - .4) - e) * (1 - ease(k["out"] - .4, k["out"] + .6, s))
        with view(c, x, y, z):
            pond(m, c, s); dragonflies(c, s + 3, n=3)
            pad(c, -4.1, -2.75, 1.95, turn=.6, flower=1); pad(c, 0, -2.2, 1.75, turn=2.5, col="#7FA650"); pad(c, 3.9, -2.75, 1.95, turn=4.4); pad(c, -6.9, -.5, .7, turn=1); pad(c, 1.9, -.35, .5, turn=2, flower=1); pad(c, -2.0, -3.75, .8, turn=5)
            for i, (who, X, Y, t0, t1) in enumerate((("medicine", 0, -2.15, cc, cc + 4.0), ("proof", -4.1, -2.70, b, b + 3.4), ("robot", 3.9, -2.70, d, d + 4.1))):
                on = self.during(s, t0 - .35, t1 + .2); warm = max(0, sin(2.2 * s + 2 * i)) ** 3 * .45 * (1 - ease(b - 1.2, b - .6, s)); back = .55 * ease(k["pick"] - .4 + .25 * i, k["pick"] + .3 + .25 * i, s) * (.85 + .15 * sin(4 * s + i)); th = max(on * croak(s - t0), warm, back)
                look = (-1, 0, 1)[i] * 0 + (0 if on > .3 or s > e else (.9 if X < x - .5 else -.9 if X > x + .5 else 0)); hop = .10 * max(0, sin(5 * s + i)) * on
                frog(c, X, Y + hop, 1.22, who, s, th, look=look, up=.3 * on, lean=.03 * sin(1.3 * s + i))
            tiny(c, 5.95, -3.45, .42, s); strands(c, s, long=1.0); reeds(c, -6.9, s, seed=3); reeds(c, 7.4, s, n=5, seed=50)
        a = self.during(s, b + .1, e + .2); self.tag(c, "said", a) if a > .01 else self.tag(c, "ill", 1 - ease(k["out"] - .4, k["out"], s))
        q = ease(k["out"] - .3, k["out"] + .3, s); fade(c, 0, 2.5, 18, 3.8, [(0, "#2A1A18", .80 * q), (.65, "#2A1A18", .62 * q), (1, "#2A1A18", 0)]); headline(c, self.w["title"], 0, 2.75, q); headline(c, self.w["sub"], 0, 1.62, q)
