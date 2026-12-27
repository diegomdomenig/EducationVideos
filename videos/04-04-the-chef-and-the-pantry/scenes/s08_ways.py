"""4.4, scene 8: two ways to feed a chef. The size of FlashAttention's jump follows from Dao et al. 2022, Fig. 2; where it starts is an illustration."""
from kit import *

T = dict(a1=0.4, b1=8.0, c1=19.1, d1=33.0)
END = 41.4
MUSIC = [(0, .45), (8, .7), (19, .5), (30, .7), (34.5, .3), (37, .6), (41, .5)]
F = Roof(x0=-5.6, y0=-2.75, x1=6.4, y1=3.0)


class Wait(Canvas):
    def draw(self, g, v, t):
        ar = 3.35 * self.now; kitchen(g, t, dict(arrive=ar, chop=float(np.clip(1.4 - abs((ar % 1) - .14) * 9, 0, 1)))); y0, y1 = -3.42, -3.08; g.rect(-5.9, y0, 5.9, y1, C["red"] * .8, 1, .2, .05)
        for q in (.14, .4385, .737): x = -5.9 + 11.8 * q; g.rect(x - .012, y0 - .08, x + .012, y1 + .08, C["ink"], 1, .9, 0)
        x = -5.9 + 11.8 * (t % 1); g.line([(x, y0 - .13), (x, y1 + .13)], C["gold"], .03, .9, .5)


class Ways(Canvas):
    base = dict(reach=1., more=0., less=0., m=0., l=0.)
    def draw(self, g, v, t):
        F.draw(g, v["reach"], 1., 0., .9, .7, t)
        if v["more"] > 0:
            q = 1. * 279 ** v["m"]; F.ring(g, q, v["more"], r=.17)
            if v["m"] > .02: a, b = F.p(1.), F.p(q); d = np.array([-.24, .34, 0]); g.line([(a + d)[:2], (b + d)[:2]], C["gold"], .06, .9, .6)
        if v["less"] > 0:
            x0, y0 = 5.2, 7.6; u = v["l"]; x, y = x0 * 10.3 ** u, y0 * 6.4 ** u; p0, p = (F.X(x0), F.Y(y0)), (F.X(x), F.Y(y))
            if u > .02: g.line([p0, p], C["ink"], .06, .9 * v["less"], .5); g.disc(*p0, .10, C["pale"], .6 * v["less"])
            g.disc(*p, .17, C["ink"], v["less"], 1.3)


class Full(Canvas):
    """The pantry fills up, and the model keeps coming."""
    base = dict(fill=0., over=0., cam=0.)
    def draw(self, g, v, t):
        z = 1 - .46 * v["cam"]; Y = lambda y: (y + 2.9) * z - 3.45; x0, x1 = -3.3 * (.6 + .4 * z), 3.3 * (.6 + .4 * z); top = 4.1
        g.rect(x0, Y(-2.9), x1, Y(top), C["panel"], 1, 0, .1, C["edge"], .04); n = 14; k = v["fill"] * n
        for q in range(n):
            f = float(np.clip(k - q, 0, 1)); y = -2.8 + q * (top + 2.8) / n + (1 - f) * 1.2
            if f > 0: g.rect(x0 + .12, Y(y), x1 - .12, Y(y + .42), C["pale"] * (.55 + .25 * ((q * 7) % 5) / 5), f, .12, .05)
        m = 34; o = v["over"] * m
        for q in range(m):
            f = float(np.clip(o - q, 0, 1)); y = top + .12 + q * .43 + (1 - f) * 2.
            if f > 0: g.rect(x0 + .12, Y(y), x1 - .12, Y(y + .36), C["red"] * (.65 + .3 * ((q * 7) % 5) / 5), f, .30, .05)
        if v["over"] > 0: g.line([(x0 - .5, Y(top)), (x1 + .5, Y(top))], C["gold"], .05, min(1., v["over"] * 8), .7)


class WaysScene(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Wait(start=7); self.play(m.come(.35), run_time=.35); one = label("one second", 0, -3.86, 20, SOFT); self.play(FadeIn(one), run_time=.3)
        self.until(T["b1"] - .3); r = Ways(reach=.02); xl = label("more operations for each byte", .5, F.b[1] - .55, 28, INK); yl = says("more done in a second", -6.6, 3.4, 28, INK); s = src("size of the jump: Dao et al. 2022, Fig. 2, on an A100"); tt = tag("starting place: illustration"); self.swap(r, xl, yl, r.to("reach", .1), t=.45); self.play(r.to("reach", 1), run_time=self.left("b1", "out", d=.3), rate_func=smooth); self.on("b1", "find", d=-.2); self.play(r.to("more", 1), run_time=.3); self.play(r.to("m", 1), run_time=1.5, rate_func=smooth); a = plate("more words at once", -2.55, 2.0, 30, GOLD); self.play(FadeIn(a), run_time=.35)
        self.on("b1", "save", d=-.3); self.play(r.to("less", 1), FadeIn(s), FadeIn(tt), run_time=.35); self.play(r.to("l", 1), run_time=1.4, rate_func=smooth); b = plate("fewer trips: FlashAttention", .35, -2.12, 30, INK); self.play(FadeIn(b), run_time=.35)
        self.until(T["c1"] - .3); f = Full(); self.swap(f, t=.45); p = label("the pantry", -5.1, .6, 34, INK); self.play(FadeIn(p), f.to("fill", .5), run_time=1.6); self.play(f.to("fill", .86), run_time=self.left("c1", "but", d=-.1), rate_func=linear); g8 = VGroup(label("H100", -5.1, -.35, 28, SOFT), label("80 GB", -5.1, -1.05, 50, GOLD)); self.play(f.to("fill", 1), run_time=1.6); self.on("c1", "80", d=-.2); self.play(FadeIn(g8), run_time=.35); self.on("c1", "models", d=-.2); tg = tag(); self.play(f.to("cam", 1), f.to("over", 1), FadeIn(tg), run_time=max(1.5, self.left("c1", "larger", d=.7)), rate_func=smooth); mo = label("one model", 4.9, 1.2, 34, WRONG); self.play(FadeIn(mo), run_time=.35)
        self.until(T["d1"] + 3.0); nx, ti = label("Next", 0, .75, 27, DIM), label("One Model, Ten Thousand GPUs", 0, -.25, 50, INK); self.swap(nx, ti, t=.5); self.until(END - .5); self.play(FadeOut(nx), FadeOut(ti), run_time=.45); self.until(END)
