"""7.1, scene 7: our chain has a shortcut, others don't, and five floors are enough for a tower that writes."""
from kit import *

T = dict(a1=0.4, b1=17.0, c1=36.4, d1=45.0)
END = 57.9
MUSIC = [(0, .4), (5, .7), (15, .3), (18, .5), (33, .4), (41, .1), (44, .9), (52, .5)]
FAN = [("12 × 24", "288"), ("5 × 24", "− 120"), ("8 × 12", "− 96"), ("10 × 4", "− 40"), ("19", "− 19")]; FX = [-5.3, -2.65, 0., 2.65, 5.3]


class Fan(Painted):
    """tip: 0 the tall chain, 1 five lamps side by side; lit; sum: the lamp where they meet; more: further lamps join, squeezed closer"""
    def __init__(self): super().__init__(Fan.paint, z=-3, a=1., tip=0., lit=0., sum=0., more=0.)
    def at(self, i):
        t = ease(0, 1, self["tip"]); j = min(i, 4); k = 1 - .72 * ease(0, 1, self["more"]); return mix(0, FX[j] * k, t), mix(CY + CS * i, -1.7, t), mix(CR, .78 * k, t)
    def paint(self, c, v):
        a = v["a"]; P = [self.at(i) for i in range(8)]; o = v["sum"] * a; k = 1 - .72 * ease(0, 1, v["more"])
        for i in range(7): v["tip"] < .6 and stroke(c, [P[i][:2], P[i + 1][:2]], .08, SOFT, a * (1 - v["tip"] / .6))
        X = [p[:2] for p in P[:5]]
        for s in range(1, 6): q = clip01(v["more"] * 6 - s); q > .01 and [X.append((side * (FX[4] * k + s * FX[3] * k), -1.7)) for side in (-1, 1)]
        for q in X: o > .01 and stroke(c, [(q[0], q[1] + .3), (mix(q[0], 0, v["sum"]), mix(q[1], 1.5, v["sum"]))], .06, LAMP, .6 * o)
        for q in X[5:]: lamp(c, *q, .78 * k, 1., a, 0, self.time)
        for i in range(8): x, y, r = P[i]; lamp(c, x, y, r, 1. if v["tip"] < .1 else v["lit"], a * (1 if i < 5 else 1 - v["tip"]), 0, self.time)
        o > .01 and lamp(c, 0, 1.5, 1.0, v["sum"], o, 0, self.time)


_r = np.random.default_rng(14); SIDE = [(int(_r.integers(1, 4)), int(_r.integers(1, 4))) for _ in range(60)]
def fir(c, x, y0, n, s, a, t, rise=0.):
    """A calculation with brackets on both sides: a trunk of steps that wait for each other, with smaller calculations hanging from it."""
    def twig(X, Y, d, dep, sz, o):
        if dep == 0: return
        for e in (-1, 1): X2, Y2_ = X + d * sz * (1.05 if e > 0 else .55), Y - sz * .75 + e * .18 * sz; stroke(c, [(X, Y), (X2, Y2_)], .035, SOFT, .8 * o); twig(X2, Y2_, d, dep - 1, sz * .74, o); disc(c, X2, Y2_, .085 * s * sz / .8 + .03, LAMP, o)
    for k in range(int(np.ceil(n))):
        o = clip01(n - k) * a; y = y0 + k * s
        if y > 4.6 or y < -4.8: continue
        k and stroke(c, [(x, y - s), (x, y)], .07, LAMP, .9 * o); L, R = SIDE[k % 60]; twig(x, y, -1, L, .95 * s ** .5, o); twig(x, y, 1, R, .95 * s ** .5, o); lamp(c, x, y, .23 * s ** .5, 1., o, 0, t)
def race(m, c, v):
    a = v["a"]; h = v["h"]; fir(c, 3.0, -3.3, v["n"], .82, a, m.time); w = v["wide"]; tower(c, mix(-3.7, 0, w), -3.7, mix(3.0, 14.6, w), h, max(3, int(round(h / .72))), a * (1 - .25 * w), m.time, 1.); 
    if w < .5: dashed(c, [(-6.8, -3.7 + h), (6.8, -3.7 + h)], .06, INK, .85 * a * (1 - 2 * w))
def scroll(m, c, v):
    a = v["a"]; paper(c, 3.2, 0, 6.4, 9.0, a, 200, .42, 9, 80 * .42 * 0 + (m.time * .9)); q = .5 + .5 * np.sin(4 * m.time)
    if v["lot"] > .01: dashed(c, [(-5.6, -3.3), (-5.6, 2.2), (-1.6, 2.2), (-1.6, -3.3), (-5.6, -3.3)], .06, INK, (.45 + .4 * q) * v["lot"] * a)
    f = v["five"]
    if f > .01:
        for k in range(5): o = clip01(5 * f - k); o > .01 and box(c, -3.6, -2.75 + 1.1 * k + 1.5 * (1 - ease(0, 1, o)), 4.0, .97, .1, DARK, a * o, GOLD, .06)
        f > .99 and tower(c, -3.6, -3.3, 4.0, 5.5, 5, a, m.time, .5 + .5 * np.sin(1.3 * m.time - 1.5) if v["run"] > .5 else 0., 1.)
    if v["real"] > .01: rect(c, -8, -4.5, 16, 9, "#0E121A", .985 * v["real"]); tower(c, 3.6, -3.75, 3.4, 7.5, 118, v["real"] * a, m.time, .5 + .5 * np.sin(.8 * m.time) ** 2)


class Five(VoiceScene):
    T = T
    def construct(self):
        F = Fan(); g = tag(); num = VGroup(*[pinned(str(n), (lambda i=i: (*F.at(i)[:2], 1., 1 - clip01(6 * F["tip"]))), 40) for i, n in enumerate(N)]); q = big("a shortcut?", 3.9, .2, 84); self.play(FadeIn(F), run_time=.3); self.add(num); self.go(FadeIn(g), t=.2); self.on("a1", 1.6); self.go(FadeIn(q)); self.on("a1", 3.9); ex = big("(((3 × 4 − 5) × 2 − 8) × 3 − 10) × 4 − 19", 0, 1.6, 64, SOFT); self.play(FadeOut(q), F.to("tip", 1.), run_time=1.1); self.go(FadeIn(ex))
        top = [pinned(s, (lambda i=i: (F.at(i)[0], -2.98, 1., F["tip"] * (1 - 8 * F["more"]) * ease(.8, 1, F["tip"]))), 46, SOFT) for i, (s, _) in enumerate(FAN)]; val = [pinned(s, (lambda i=i: (*F.at(i)[:2], .70, F["lit"] * (1 - 8 * F["more"]))), 48) for i, (_, s) in enumerate(FAN)]; self.add(*top, *val); self.on("a1", 6.6); self.play(F.to("lit", 1.), run_time=.6); self.on("a1", 9.0); al = big("all at the same time", 0, 3.2, 64, LAMP); self.go(FadeOut(ex), FadeIn(al)); th = pinned("13", lambda: (0, 1.5, 1., F["sum"]), 88); self.add(th); self.play(F.to("sum", 1.), run_time=.6)
        self.on("a1", 11.8); lo = big("longer, but no higher", 0, 3.2, 64); self.play(F.to("more", 1.), FadeOut(al), FadeIn(lo), run_time=1.6); self.on("a1", 13.9); aq = big("always?", 0, -3.0, 84, GOLD); self.go(FadeIn(aq))
        # ---- too long for any tower
        self.until(self.T["b1"] - .1); R = Painted(race, a=1., n=1., h=2.2, wide=0.); s = source("Feng et al. 2023, Theorem 3.1"); self.play(*[FadeOut(x) for x in (F, *top, *val, th, lo, aq)], FadeIn(R), FadeIn(s), run_time=.4); self.remove(F, num, *top, *val, th); xb = big("(2 + 3 × (4 − 1)) × (5 − (6 − 2) × (7 + 1))", 0, 3.15, 62); self.go(FadeIn(xb), t=.3); self.play(R.to("n", 4., rate_func=linear), run_time=self.left("b1", 4.2)); br = big("brackets of every kind", 0, 1.9, 62, SOFT); self.on("b1", 4.0) if self.renderer.time < self.T["b1"] + 3.8 else None; self.go(FadeIn(br), t=.3); self.on("b1", 7.9); self.play(R.to("h", 4.3), FadeOut(br), FadeOut(xb), run_time=.9); self.play(R.to("n", 7., rate_func=linear), run_time=1.0); self.play(R.to("h", 5.9), run_time=.6); self.play(R.to("n", 10.5, rate_func=linear), run_time=1.0); self.on("b1", 11.8); self.play(R.to("wide", 1.), run_time=1.4)
        self.on("b1", 14.2); asu = plate("assumed, not proven", 0, .2, 92, INK, INK); self.go(FadeIn(asu, scale=.94)); self.on("b1", 17.0); mo = plate("most experts believe it", 0, -1.75, 60); self.go(FadeIn(mo))
        # ---- how many floors, if it may write?
        self.until(self.T["c1"] - .1); K = Painted(scroll, a=1., lot=0., five=0., run=0., real=0.); s2 = source("Feng et al. 2023, Theorem 3.3"); self.play(*[FadeOut(x) for x in (R, asu, mo, s, g)], FadeIn(K), run_time=.4); self.remove(R); self.play(K.to("lot", 1.), run_time=.5); self.on("c1", 2.9); qm = big("? floors", -3.6, -.55, 62); self.go(FadeIn(qm, scale=1.2), t=.4); self.on("c1", 5.8); self.play(qm.animate(rate_func=there_and_back).scale(1.1), run_time=1.0); self.play(qm.animate(rate_func=there_and_back).scale(1.1), run_time=1.0)
        self.on("d1", 0., d=-.05); self.play(FadeOut(qm), K.to("lot", 0.), K.to("five", 1., rate_func=linear), FadeIn(s2), run_time=.8); fv = big("5 floors", -3.6, 3.12, 68, GOLD); self.go(FadeIn(fv), K.to("run", 1.), t=.3); self.on("d1", 1.6); de = plate("designed on paper", 3.2, .3, 56); self.go(FadeIn(de)); self.on("d1", 7.0); self.play(K.to("real", 1.), FadeOut(de), FadeOut(fv), FadeOut(s2), run_time=.5); r1 = big("real models:", -2.7, 1.5, 76); r2 = big("a leading explanation", -2.6, .1, 60, LAMP); r3 = big("maybe not the only one", -2.6, -1.3, 52, SOFT); self.go(FadeIn(r1), t=.3); self.on("d1", 8.9); self.go(FadeIn(r2), t=.3); self.on("d1", 10.6); self.go(FadeIn(r3), t=.3); self.finish(END)
