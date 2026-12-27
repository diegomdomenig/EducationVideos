"""13.3, scene 4: one long step gives everybody's average, many small ones give one of the eight."""
from kit import *

T = dict(a1=0.5, b1=13.2, c1=26.7, d1=41.6)
END = 54.6
MUSIC = [(0, .4), (10.5, .6), (13, .35), (26.5, .5), (38, .75), (41.5, .5), (54, .4)]
STATIC = lambda k, t, r=8: np.roll(STARTS[k], int(t * r) * 7 % 40, 0)


class Row(Plain):
    """The eight on their posts and bars for how likely each still is. u: how much of the trip is done; aim: the picture the arrow points at."""
    base = Plain.base | dict(n=0., bars=0., u=0., static=0., arr=0., aim=0., jump=0., far=0.)
    def over(self, g, v, t):
        k = clip1(v["u"]) * 50; i = min(int(k), 49); s = SHARES[i] + (SHARES[i + 1] - SHARES[i]) * (k - i)
        for j in range(8):
            a = sm(0, 1, v["n"] * 9 - j); x = -5.78 + 1.65 * j
            if a > .01: pic(g, x, 2.6 + .3 * (1 - a), 1.16, EIGHT[j], a, stake=1.5 * v["ang"], glow=1.3 * v["bars"] * max(0, s[j] - .125))
            if v["bars"] > .01: g.rect(x - .52, 1.55, x + .52, 1.71, C["inkd"], .45 * v["bars"], 0, .06); g.rect(x - .52, 1.55, x - .52 + 1.04 * float(s[j]), 1.71, C["trace"], v["bars"], .12, .06)
        if v["static"] > .01:
            im = film(WHOLE, v["u"]) if v["u"] > 0 else STATIC(4, t); pic(g, -3.0, -1.1, 3.4, im, v["static"], stake=.4 * v["ang"])
        if v["arr"] > .01: arrow(g, -.8, -1.1, -.8 + 2.4 * v["arr"], -1.1, C["trace"], .16)
        if v["aim"] > .01: pic(g, 3.9, -1.1, 3.4, np.tensordot(s, EIGHT, 1), v["aim"], stake=.4 * v["ang"], glow=.5)


class Same(Plain):
    """Whatever the static, one long step always ends in the same place. n: how many have made it."""
    base = Plain.base | dict(n=0., glow=1.)
    def over(self, g, v, t):
        for j, y in enumerate((2.55, .3, -1.95)):
            a = sm(0, .35, v["n"] - j); b = sm(.35, 1, v["n"] - j)
            if a > .01: pic(g, -4.6, y, 1.7, STATIC((3, 9, 21)[j], t), a)
            if b > .01: arrow(g, -3.4, y, -3.4 + 4.0 * b, .3 + (y - .3) * (1 - .72 * b), C["trace"], .13)
        pic(g, 3.1, .3, 5.0, MEAN, glow=.7 * v["glow"])


class Fan(Plain):
    """From the static, the lines could go to any of the eight, so the arrow points at their average."""
    base = Plain.base | dict(n=0., mean=0.); at = staticmethod(lambda j: (3.45 + 1.95 * (j % 2), 2.72 - 1.82 * (j // 2)))
    def over(self, g, v, t):
        for j in range(8):
            f = sm(0, 1, v["n"] * 9 - j); x, y = self.at(j); p = [(-4.6, 0), (-4.6 + (x + 4.6) * f, y * f)]
            if f > .01: g.line(p, C["inkd"], .10, .25); g.line(p, C["petal"], .05, .95, .15)
        for j in range(8): pic(g, *self.at(j), 1.42, EIGHT[j])
        if v["mean"] > .01: m = v["mean"]; arrow(g, -4.6, 0, -4.6 + 3.55 * m, 0, C["trace"], .17); pic(g, .15, 0, 2.05, MEAN, sm(.5, 1, m), glow=.8)
        pic(g, -5.0, 0, 2.5, STATIC(4, t))


class Paths(Plain):
    """The same trip twice: smooth, and with a tremble. u: how far along; a: the two arrows of the average."""
    base = Plain.base | dict(u=0., u2=0., avg=0.); W = [math.sin(k * 1.9) * .16 + math.sin(k * 4.3 + 1) * .12 + math.sin(k * 7.7) * .07 for k in range(101)]
    def over(self, g, v, t):
        for y0, u, amp in ((1.75, v["u"], 0), (-1.55, v["u2"], 1)):
            q = lambda f: (-5.3 + 10.6 * f, y0 + .42 * math.sin(f * math.pi) * (1 if amp == 0 else .6) + amp * 1.05 * self.W[int(f * 100)] * min(1, 6 * (1 - f), 6 * f)); n = max(2, int(u * 100)); L = [q(u * k / n) for k in range(n + 1)]
            if u > .01: g.line(L, C["inkd"], .15, .3); g.line(L, C["trace"], .085, 1, .3)
            im = film(WHOLE, u); im = im + amp * (1 - u) * .35 * np.roll(STARTS[7], int(t * 12) % 40, 1) if amp else im; x, y = L[-1] if u > .01 else q(0); pic(g, x, y, 1.95, STATIC(4, t) if u < .01 else im)
            if v["avg"] > .01 and u < .95: arrow(g, x + 1.2, y, x + 1.2 + 1.7 * v["avg"], y, C["petal"], .15)


class StepScene(Sc):
    sid, T, hour = "s04", T, .9
    def construct(self):
        self.add(Plain()); m = Row(gust=1.2, ang=1.); i = tag(); self.show(m, i, t=.3); self.on("a1", "eight", d=-.3); self.play(m.to("n", 1), run_time=1.5); self.on("a1", "static", d=-.2); self.play(m.to("static", 1), run_time=.4); self.on("a1", "way", d=-.2); self.play(m.to("arr", 1), run_time=1.2); self.on("a1", "why", d=-.1); p = plate("the entire trip in one step?", 3.4, -2.2, 38); self.pop(p); self.until(T["b1"] - .5); self.play(FadeOut(p), m.to("aim", 1), run_time=.5)
        self.on("b1", "expected", d=-.5); m = Same(); i = tag(); self.show(m, i); self.play(m.to("n", 3, rate_func=linear), run_time=3.0); self.on("b1", "very", d=-.4); m = Fan(); i = tag(); self.show(m, i); self.play(m.to("n", 1), run_time=2.0); self.on("b1", "average", d=-.3); self.play(m.to("mean", 1), run_time=1.0); self.on("b1", "all", d=-.1); p = plate("the average of all eight", -.3, -1.75, 38, TRACE); self.pop(p)
        self.until(T["c1"] - .35); m = Row(n=1., static=1., aim=1., ang=1.); i = tag(); self.show(m, i); a, b = plate("where we are", -2.7, -3.42, 34), plate("where the arrow points", 3.9, -3.42, 34); self.play(m.to("bars", 1), FadeIn(a), FadeIn(b), run_time=.4); self.on("c1", "short", d=.05); self.play(m.to("arr", .4), run_time=.3)
        for w, u in (("ask", .06), ("longer", .12), ("become", .18), ("next", .26)): self.on("c1", w, d=-.2); self.play(m.to("u", u), m.to("arr", .8), run_time=.6); self.play(m.to("arr", .4), run_time=.25)
        self.on("c1", "every", d=-.2); self.play(m.to("u", .62, rate_func=linear), run_time=self.left("c1", "sharp", d=-1.2)); self.play(m.to("u", 1), run_time=1.4)
        self.until(T["d1"] - .3); m = Paths(); i = tag(); self.show(m, i); a = plate("flow matching, 2022", 0, .38, 36); self.on("d1", "flow", d=-.2); self.play(m.to("u", .3), FadeIn(a), run_time=1.1); b = plate("diffusion, 2015 to 2020", 0, -3.0, 36); self.on("d1", "diffusion", d=-.2); self.play(m.to("u2", .16), FadeIn(b), run_time=.6); self.play(m.to("u", .36, rate_func=linear), m.to("u2", .2, rate_func=linear), run_time=self.left("d1", "path", d=-.4)); self.play(m.to("u", .45, rate_func=linear), m.to("u2", .45, rate_func=linear), run_time=2.2); self.on("d1", "same", d=-.3); self.play(m.to("avg", 1), run_time=.5); self.play(m.to("u", 1), m.to("u2", 1), run_time=END - .4 - self.renderer.time); self.hold(END, a, b, i)
