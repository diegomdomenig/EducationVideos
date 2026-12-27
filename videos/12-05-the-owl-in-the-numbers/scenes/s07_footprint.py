"""12.5, scene 7: morning. How far the proof reaches, strangers that stir a little, and a footprint."""
from kit import *
from s02_code import SlipMoon
from s05_lanterns import Two, Half
from s06_snow import Far

T = dict(a1=0.6, b1=13.8, c1=25.9)
END = 34.4
MUSIC = [(0, .4), (13, .4), (25, .5), (34, .4)]


class Dawn(Two):
    """The trail runs on over the wood, far beyond the lit half-circle at its start."""
    base = Two.base | dict(dawn=.85, run=0., half=1., up=4.6, hor=2.6, away=0., mx=5.4, my=3.2)
    def road(self, u): return -2.7 + 8.2 * math.sin(u * 2.2) * u, 7.2 + 46 * u ** 1.7
    def over(self, g, v, t):
        S = self.road(0); ring = lambda a, b: [self.at(S[0] + 1.15 * math.cos(q), S[1] + 1.15 * math.sin(q), .2, v)[:2] for q in np.linspace(a, b, 40)]; g.poly(ring(-1.2, 1.94), C["moon"], .55, .2); g.line(ring(-1.2, 1.94), C["ink"], .06, 1); r = v["run"]
        p = [self.at(*self.road(u), .1, v) for u in np.linspace(0, r, 70)]
        if r > .02:
            for a, b in zip(p[:-1], p[1:]): [g.line([a[:2], b[:2]], C["trace"], max(.02, w * a[2]), al, .2) for w, al in ((.8, .18), (.40, .4), (.17, 1))]
        x, y, q = self.at(*self.road(0), .9, v); xa, ya, qa = self.at(*self.road(r), .9, v); balloon(g, xa, ya, max(.30, 1.12 * qa), t, 0, 1.); balloon(g, x, y, 1.42, t, 1, .1)
        if v["away"] > .01: k = v["away"]; owl(g, 3.9 + 5.2 * max(0, k - .35), -3.0 + 2.6 * max(0, k - .35), .85, t, .9 if k > .3 else -.8, 1. if k > .35 else None)


class Apart(Two):
    """Two lanterns that never shared a spot, and a slack thread."""
    base = Two.base | dict(dawn=1., stir=0.)
    def over(self, g, v, t):
        x1, y1, q = self.at(4.6, 11, .9, v); x0, y0, _ = self.at(-4.8, 12, .9, v); x0 += .55 * v["stir"]
        for x, c in ((self.at(4.6, 11, -.3, v), "trace"), (self.at(-4.8, 12, -.3, v), "moon")): g.poly(oval(x[0], x[1], 1.3, .38), C[c], .5)
        for k in range(3):
            P = lambda w: (x0 + .5 + (x1 - x0 - 1.1) * w, y0 + (y1 - y0) * w - (1.5 + .55 * k - .35 * v["stir"]) * 4 * w * (1 - w)); g.line([P(w) for w in np.linspace(0, 1, 30)], C["paper"], .04, .95)
            for w in (.26 + .07 * k, .66 - .05 * k): X, Y = P(w); slip(g, X, Y - .15, 1.05, .08 * math.sin(t * 1.4 + k), k * 5 + int(w * 9), 1)
        if v["stir"] > .02: arrow(g, x0 - .35, y0 - 1.2, x0 - .35 + 1.0 * v["stir"], y0 - 1.2, C["trace"], .13)
        balloon(g, x0, y0, 1.12, t, 2, .12 * v["stir"]); balloon(g, x1, y1, 1.12, t, 0, 1.)


class FootprintScene(Sc):
    sid, T = "s07", T
    def construct(self):
        self.add(Far(cloth=0., digit=1., copy=1., low=1., pick=6.)); m = Dawn(run=.05); i = tag(); self.show(m, i); p = plate("one tiny step", .7, -2.9, 38); self.on("a1", "real", d=-.7); self.pop(p); self.on("a1", "takes", d=-.4); self.play(m.to("run", 1), run_time=3.2, rate_func=smooth); q = plate("thousands of steps", 2.6, -.3, 38); self.pop(q)
        self.on("a1", "often", d=-.4); self.drop(p, q); c = src("Schrodi et al., ICLR 2026"); m.set(away=.02); a = note(["“Continue this list.”"], 3.9, 1.6, 42); self.pop(a, c); self.on("a1", "reword"); b = note(["“Which numbers", "might come next?”"], 3.9, -.1, 42); self.pop(b); self.on("a1", "owl"); self.play(m.to("away", 1.35), run_time=1.6)
        self.until(T["b1"] - .3); m = Apart(); i = tag(); c = src("Tang et al., October 2026"); self.show(m, i, c); self.on("b1", "group"); p = plate("different beginnings", 0, 3.5, 36); self.pop(p); self.on("b1", "pass"); self.play(m.to("stir", 1), run_time=1.6); self.on("b1", "numbers", d=-.3); self.drop(p, t=.2); q = plate("numbers: usually much weaker", 0, 3.5, 36); self.pop(q)
        self.until(T["c1"] - .3); m = SlipMoon(dawn=1., mx=0., my=1.6); i = tag(); self.show(m, i); self.on("c1", "something"); self.play(m.to("gx", 3.9), m.to("gy", 1.09), run_time=1.3); self.play(m.to("gx", -3.6), run_time=2.2); self.on("c1", "call", d=-.3); self.play(m.to("gx", -9), m.to("foot", .85), run_time=1.0); p = plate("a footprint, not a message", 0, 3.3, 44); self.pop(p); self.hold(END, p, i)
