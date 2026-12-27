"""13.4, scene 5: the two winds over the whole beach, the gold between them, and the dial from 0 to 8. The shot to remember."""
from kit import *

T = dict(a1=0.5, b1=9.1, c1=26.0, d1=36.0)
END = 46.2
MUSIC = [(0, .4), (4, .55), (9, .45), (15, .65), (21.8, .9), (26, .5), (33, .6), (36, .45), (46, .4)]
GX, GY = np.meshgrid(np.linspace(-2.3, 2.3, 8), np.linspace(-1.2, 1.2, 5)); GP = np.stack([GX.ravel() + .09 * np.sin(GY.ravel() * 9), GY.ravel()], 1); WHEN = .25; V0, V1 = winds(GP, WHEN)          # both winds a quarter of the way into the trip
LEN = .17


class Field(Map):
    """plain, word, gold: the streamers of the two winds and the difference between them; s: the strength, which stretches the gold; heads: how strongly the streamers show; flights 0, 1, 3 and 8 through self.kind."""
    base = Map.base | dict(plain=0., word=0., gold=0., s=1., heads=1., post=0., blow=.6)
    def calm(self, v): return clip1(max(v["grain"], v["plain"], v["word"]))
    def over(self, g, v, t):
        h = v["heads"]; k = h * max(v["plain"], v["word"])
        if k > .01: g.rect(-7.3, -4.2, 7.3, 4.2, C["ink2"], .16 * k, 0, 0)
        if h > .01:
            z = v["z"]; o = self.P(GP[:, 0], GP[:, 1], v); s = v["s"]; order_ = np.argsort(GP[:, 0]); fl = lambda i, u, k: .05 * math.sin(6 * u - 5 * t + i + k) * u
            def tip(i, V, f): return o[0][i] + V[0] * LEN * SX * 2.1 * z * f, o[1][i] + V[1] * LEN * SY * 2.1 * z * f
            for i in order_:
                p, a, b = (o[0][i], o[1][i]), tip(i, V0[i], 1), tip(i, V1[i], 1); e = (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)
                if v["gold"] > .01: k = v["gold"]; q = (a[0] + (e[0] - a[0]) * k, a[1] + (e[1] - a[1]) * k); g.poly([p, a, q], C["trace"], .30 * h * k); arrow(g, *a, *q, C["trace"], .085 + .02 * min(s, 4) / 4, h, .25)
                for V, f, col, n in ((V0[i], v["plain"], C["plain"], 0), (V1[i], v["word"], C["rust"], 2)):
                    if f > .01 and h * f > .02: T_ = tip(i, V, f); bent(g, [(p[0] + (T_[0] - p[0]) * u, p[1] + (T_[1] - p[1]) * u + fl(i, u, n)) for u in np.linspace(0, 1, 6)], col, .075, h if n == 0 or s > .5 else h * (.25 + .75 * s * 2))
        if v["post"] > .01: g.rect(-1.02, -4.4 - 8 * (1 - v["post"]), 1.42, 4.1 - 8 * (1 - v["post"]), C["ink2"], .0); post(g, -.30, -3.55 - 8 * (1 - v["post"]), 6.6, v["s"], 1, t, .8)


class Rim(Map):
    """The outer rim from close by: four shells under heaps, and light on them."""
    kind = "s8"; size = 3.3
    base = Map.base | dict(grain=1., time=1., glow=0., clear=0.)
    def between(self, g, v, t):
        X, Y = self.P(SHELLS[FOUR, 0], SHELLS[FOUR, 1], v)
        for x, y, i in zip(X, Y, FOUR):
            r = RAD[i] * v["z"] ** .85
            if v["glow"] > .01: [g.disc(x, y, r * k, C["trace"], .20 * v["glow"], .35, .12 * v["z"] ** .5) for k in (1.55, 1.72)]; shell(g, i, x, y, r * (1 + .05 * math.sin(3 * t) * v["glow"]))


ROWS = np.flatnonzero(FOX)[np.argsort(SHELLS[:60, 0])]; MIXED = [int(ROWS[k]) for k in (1, 6, 14, 20, 27, 35, 43, 50)]; BRO = [int(i) for i in FOUR[np.argsort(-SHELLS[FOUR, 1])]]
BIG = {i: sprite(RULE(i), 640) for i in MIXED + BRO}


class Brothers(Shore):
    """The four shells side by side, large, and then eight of the foxes from strength one, smaller. four, eight: how many have come; ears, tail: a gold line where the voice looks."""
    base = Shore.base | dict(four=0., eight=0., ears=0., tail=0., up=0., blow=.6)
    def over(self, g, v, t):
        up = v["up"]
        for k, i in enumerate(BRO):
            a = sm(0, 1, v["four"] - k)
            if a < .01: continue
            x, y, r = -5.05 + 3.37 * k, mixc(-.35, 1.55, up), (1.42 - .12 * up) * (.8 + .2 * a)
            with At(g, x, y + .3 * (1 - a), r / .70, .03 * math.sin(.9 * t + k)) as c: pasted(c, BIG[i], a)
            for key, dx, dy, rx, ry in (("ears", 0, .52, .62, .34), ("tail", .66, .12 + .30 * (FOXH(SHELLS[i, 1]) - .5), .26, .42)):
                if v[key] > .01: g.line(oval(x + dx * r, y + dy * r, rx * r, ry * r, 50, 1.6, 1.6 + 2 * math.pi * v[key]), C["ink2"], .13, .7); g.line(oval(x + dx * r, y + dy * r, rx * r, ry * r, 50, 1.6, 1.6 + 2 * math.pi * v[key]), C["trace"], .075, 1, .2)
        for k, i in enumerate(MIXED):
            a = sm(0, 1, v["eight"] - k)
            if a > .01:
                with At(g, -5.85 + 1.67 * k, -1.72, .72 * (.8 + .2 * a) / .70, .04 * math.sin(.9 * t + k)) as c: pasted(c, BIG[i], a)
        gx = -6.0 + 11.4 * (.5 - .5 * math.cos(min(1, v["four"] / 4 * .5 + up * .5) * math.pi)); up < .05 and gull(g, gx, -3.35, 1.05, t, 1, 1 if .02 < v["four"] < 3.98 else 0, 0, 1.)


class DialScene(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Field(); i = tag(OWN); self.show(m, i, t=.3); self.on("a1", "both", d=-.15); self.go(m, .8, plain=1.); self.on("a1", "plain", d=-.1); self.on("a1", "fox", d=-.6); self.go(m, .8, word=1.); self.on("a1", "gold", d=-.25); self.go(m, 1., gold=1.); self.on("a1", "how", d=-.8); self.go(m, .7, post=1.)
        # ---- 0, 1, 3
        self.on("b1", "zero", d=-.35); m.kind = "s0"; self.go(m, .6, s=0., heads=.35, grain=1.); m.set(plain=1.); self.go(m, 2., lambda u: u ** .85, time=1.); self.go(m, .3, post=0.); m.set(pct=50.); self.go(m, .3, bars=1., heads=0.)
        def flight_(kind, pct, s, t): self.go(m, .3, bars=0., grain=0.); m.kind = kind; m.set(time=0., pct=pct, post=1., s=m["s"]); self.play(m.to("grain", 1), m.to("s", s), m.to("heads", .5), run_time=.35); self.go(m, t, lambda u: u ** .85, time=1.); m.set(post=0.); self.go(m, .3, bars=1., heads=0.)
        self.on("b1", "1", d=-.5); flight_("s1", 81., 1., .9); self.on("b1", "3", d=-.45); flight_("s3", 98., 3., .9); self.play(m.to("z", 1.05), run_time=max(.5, self.left("b1", "what", d=-.15)), rate_func=linear)
        # ---- 8: the picture to remember
        self.on("b1", "what", d=-.1); self.play(m.to("bars", 0), m.to("grain", 0), m.to("z", 1), run_time=.4); m.kind = "s8"; m.set(time=0., post=0.); self.play(m.to("grain", 1), m.to("heads", 1), m.to("post", 1), run_time=.6); self.until(T["b1"] + 12.9); self.play(m.to("s", 8), run_time=1.3); self.play(m.to("time", .55, rate_func=linear), m.to("heads", .8), run_time=1.3); self.play(m.to("time", 1, rate_func=linear), m.to("heads", 0), m.to("post", 0), run_time=1.2)
        self.until(T["c1"] - .05); m.set(pct=100., post=0.); self.go(m, .4, bars=1.); self.on("c1", "look", d=-.2); self.drop(i, t=.2); self.go(m, .3, bars=0.); n = Rim(); n.set_z_index(-5); self.add(n); self.remove(m); m = n; i = tag(OWN); self.play(FadeIn(i), m.to("z", 1.7), m.to("cx", 1.6), m.to("cy", .17), run_time=1.6); self.on("c1", "just", d=-.9); self.play(m.to("glow", 1), run_time=.5); p = VGroup(plate("half of the grains", -4.9, .75, 32, GOLDEN), plate("on 4 of 60 foxes", -4.9, -.10, 32, GOLDEN)); self.on("c1", "4", d=-.1); self.pop(p); self.play(m.to("z", 1.8), m.to("cx", 1.66), m.to("cy", .2), run_time=1.6)
        self.until(T["d1"] - .3); m = Brothers(); i = tag(); self.show(m, i); self.play(m.to("four", 4, rate_func=linear), run_time=1.6); self.on("d1", "tails", d=-.5); self.go(m, .7, tail=1.); self.on("d1", "but", d=-.1); self.go(m, .3, tail=0.); self.on("d1", "ears", d=-.4); self.go(m, .7, ears=1.); self.on("d1", "sleepy", d=-1.1); self.go(m, .5, up=1., ears=0.); p = plate("the four from strength 8", 0, 3.35, 32); q = plate("eight from strength 1", 0, -.42, 32); self.play(m.to("eight", 8, rate_func=linear), FadeIn(p), FadeIn(q), run_time=1.1); self.hold(END)
