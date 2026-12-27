"""14.4, scene 9: night. Two questions, a date on the ladder, and the quiet frog under the leaf."""
from kit import *

T = dict(a1=0.6, b1=13.8, c1=22.7)
END = 37.4
MUSIC = [(0, .4), (15, .3), (24, .55), (36, .75)]


class Rung(Film):
    T, END, sid = T, END, "s09_rung"
    TEXTS = {"q1": ("How far up is it?", 76, CREAM), "q2": ("What’s on the leaf?", 76, LAMP), "next": ("Next", 48, LAMP), "nt": ("Rejected, Overhyped, Early", 76, CREAM)}
    def cues(self): t = self.t; e = self.T["c1"] + 8.75; self.k = dict(far=t("a1", "how", d=-.2), leaf=t("a1", "what", d=-.2), high=t("b1", "higher", d=-1.0), pond=t("b1", "pond", d=-.9), date=t("b1", "date", d=-.4), under=t("c1", "under", d=-1.6), good=t("c1", "wonder", d=-.2), end=e + .9)
    def night(self, c, s):
        """The pond by night: the three announce again, everything answers."""
        m, T, k = self.m, self.T, self.k; b = T["b1"]; c1 = T["c1"]
        x, y, z = path(s, (0, 0, 0, 1.0), (c1 - .6, 0, 0, 1.0), (k["under"], 5.05, -2.65, 3.1), (k["end"] - .2, 4.35, -2.1, 2.2)) if s > b else (0, 0, 1.0 + .010 * s)
        if s > k["under"] + 1.5: z *= 1 + .02 * (s - k["under"] - 1.5) * (s < k["end"])
        hush = ease(c1 - 1.6, c1 - .3, s)
        with view(c, x, y, z):
            pond(m, c, s); strands(c, s, dark=.25); dusk(c, .92); lx, ly = 4.6, 2.35; lamp(c, lx, ly, .85, s, 1, 6, 1.5); [line(c, [(lx - .6 + .5 * sin(3 * s + i), .45 - .22 * i), (lx + .1 + .5 * sin(3 * s + i), .45 - .22 * i)], .05, "#FFE3A0", .5) for i in range(9)]
            pad(c, -4.1, -2.75, 1.95, turn=.6, flower=1, col="#5F7F48"); pad(c, 0, -2.2, 1.75, turn=2.5, col="#5F7F48"); pad(c, 3.0, -2.95, 1.6, turn=4.4, col="#5F7F48")
            for i, (who, X, Y, K) in enumerate((("medicine", 0, -2.15, 1.22), ("proof", -4.1, -2.70, 1.22), ("robot", 2.9, -2.90, 1.08))):
                th = max(0, sin(2.6 * s + 2.1 * i)) ** .7 * .95 * (1 - hush); th > .05 and glow(c, X, Y + .9, 3.0, "#FFDDA0", .5 * th); frog(c, X, Y + .06 * max(0, sin(5 * s + i)) * (1 - hush), K, who, s, th * croak(s), up=.3 * (1 - hush), look=.9 * hush * (X < 3) + .7 * hush * (X >= 2))
            flies(c, s, 1, 34); wake = ease(k["under"] - .6, k["under"] + .6, s); glow(c, 5.45, -3.0, 1.5, "#FFE3A0", .9 * wake * (.75 + .25 * sin(2.6 * s))); tiny(c, 5.45, -3.45, .46, s); reeds(c, -6.9, s, seed=3)
        q = ease(k["far"], k["far"] + .3, s) * (s < b); headline(c, self.w["q1"], -.6, 3.2, q, .9); headline(c, self.w["q2"], -.6, 2.12, ease(k["leaf"], k["leaf"] + .3, s) * (s < b), .9)
    def ladder(self, c, s):
        m, k, b = self.m, self.k, self.T["b1"]; x, y, z = path(s, (b, -.2, 6.35, .47), (k["date"], -9.75, 5.6, 1.08)); z *= 1 + .006 * (s - b); u = ease(k["high"], k["high"] + .9, s); f = max(0, s - k["pond"])
        with view(c, x, y, z):
            willow(m, c, s, x, y, z, self.w, [1] * 6, 1, 1.55, light=.88, lit=1); flies(c, s, 1)
            for who, i, up, X in (("proof", 3, 1, 0), ("robot", 1, 0, 0), ("plain", 0, 0, 0)):
                Y = lerp(RY[i], RY[i + up], u) + 1.0 * sin(PI * u) * up * (0 < u < 1)
                if who == "plain" and f > 0: Y = RY[0] + 3.4 * f - 6 * f * f; X = -3.4 * f
                Y > -2.6 and frog(c, X, Y, .85, who, s, .8 * max(0, sin(3 * s + i)), jump=1 if (up and 0 < u < 1) or (who == "plain" and f > 0) else 0, gasp=1 if who == "plain" and f > 0 else 0)
                if who == "plain" and f > 1.0: splash(c, -3.6, -2.4, f - 1.0, 2.2)
            frog(c, -.05, RY[5] + .06, .80, "old", s, .4 * max(0, sin(2 * s)))
    def film(self, c, s):
        T, k = self.T, self.k; b, e = T["b1"] - .35, T["c1"] - .9; a = ease(b, b + .4, s) * (1 - ease(e, e + .5, s))
        if a < .99: self.night(c, s)
        self.over(c, a, lambda: self.ladder(c, s)); q = ease(k["end"], k["end"] + .5, s); self.tag(c, "ill", 1 - q)
        if q > .01: fade(c, 0, 2.2, 18, 4.6, [(0, "#1E1216", .88 * q), (.72, "#1E1216", .70 * q), (1, "#1E1216", 0)]); headline(c, self.w["next"], 0, 3.05, q); headline(c, self.w["nt"], 0, 1.95, q, .93)
