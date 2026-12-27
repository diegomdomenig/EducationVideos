"""13.4, scene 7: obedience is paid for with variety. The usual picture of a sharpened hill is wrong, and why real networks need the dial isn't fully understood."""
from kit import *

T = dict(a1=0.5, b1=15.6, c1=28.5)
END = 58.9
MUSIC = [(0, .4), (11, .6), (15.5, .4), (24, .6), (28.4, .4), (41, .3), (43, .5), (51, .6), (58, .4)]
_z = np.random.default_rng(9); PILE = [int(i) for i in np.r_[_z.permutation(np.flatnonzero(FOX))[:21], _z.permutation(np.flatnonzero(SAYS & ~FOX))[:5]]]; _z.shuffle(PILE)
BRO = [int(i) for i in FOUR]


class Sides(Shore):
    """The dial between two heaps: on the left what strength 1 brings, on the right the four of strength 8. s: the ring; l, r: how much of each heap lies there."""
    base = Shore.base | dict(s=1., l=0., r=0., lglow=0., blow=.7, sx=-5.2)
    def over(self, g, v, t):
        post(g, -.2, -3.3, 6.2, v["s"], 1, t, .7); rows = (7, 6, 5, 4, 3, 1); n = 0
        for j, m in enumerate(rows):
            for k in range(m):
                a = sm(0, 1, v["l"] * len(PILE) - n)
                if a > .01: shell(g, PILE[n % len(PILE)], -4.0 + (k - (m - 1) / 2) * .76 + .06 * math.sin(n * 7), -2.75 + .72 * j + .05 * math.sin(n * 5) + .5 * (1 - a), .47)
                n += 1
        v["r"] < .4 and gull(g, 3.1 + .22 * t, -2.75, 1.25, t, 1, 1, 0, 0, 1 - 2.5 * v["r"])
        for k, (x, y) in enumerate(((3.6, -2.05), (5.55, -2.05), (3.6, .0), (5.55, .0))):
            a = sm(0, 1, v["r"] * 4 - k); a > .01 and shell(g, BRO[k], x, y + .5 * (1 - a), .88)


class Hill(Shore):
    """A page with the usual explanation. hill, peak: the curves; cross: two pencil strokes; edge: where the crowd really goes."""
    base = Shore.base | dict(hill=0., peak=0., cross=0., edge=0., blow=.4)
    def over(self, g, v, t):
        g.rect(-5.2, -3.15, 5.4, 3.3, C["ink2"], .35, 0, .1); g.rect(-5.3, -3.0, 5.3, 3.45, C["paper"], 1, 0, .1); [g.line([(-5.3, y), (5.3, y)], C["shelld"], .015, .5) for y in np.arange(-2.6, 3.3, .42)]; g.line([(-4.6, -1.95), (4.6, -1.95)], C["ink2"], .06)
        X = np.linspace(-3.6, 3.6, 120); hill = np.sqrt(np.clip(1 - (X / 3.05) ** 2, 0, 1)) * 1.9; n = max(2, int(120 * v["hill"])); P = [(x, -1.95 + y) for x, y in zip(X, hill)]
        g.poly(P[:n] + [(P[n - 1][0], -1.95)], C["sand"], .45 * min(1, v["hill"] * 2)); g.line(P[:n], C["sandd"], .07, min(1, v["hill"] * 5))
        if v["peak"] > .01: k = v["peak"]; Q = [(x, -1.95 + (4.3 * k) * math.exp(-(x / .62) ** 2)) for x in np.linspace(-2.4, 2.4, 90)]; a = 1 - .55 * v["cross"]; g.poly(Q, C["rust"], .30 * a); g.line(Q, C["rust"], .08, a)
        c = v["cross"]
        for s, f in ((1, clip1(2 * c)), (-1, clip1(2 * c - 1))):
            x0, y0, x1, y1 = -2.1 * s, 2.6, 2.1 * s, -1.4
            if f > .01:
                e = (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); L = [(x0 + (e[0] - x0) * u, y0 + (e[1] - y0) * u + .05 * math.sin(9 * u)) for u in np.linspace(0, 1, 12)]; g.line(L, C["ink2"], .13)
                if f < 1 or c < 1:
                    with At(g, *e, 1., -.35 * s) as q: P_(q, [(0, 0), (.16, .42), (-.16, .42)], C["woodl"]); P_(q, [(0, 0), (.05, .14), (-.05, .14)], C["ink2"]); q.rectangle(-.16, .42, .32, 1.9); q.set_source_rgb(*map(float, C["brass"] if s > 0 else C["teal"])); q.fill()
        if v["edge"] > .01: r = np.random.default_rng(1); m = 1100; k = v["edge"]; x = 2.62 + .26 * r.normal(0, 1, m); y = -1.90 + abs(r.normal(0, .95, m)) * np.exp(-((x - 2.62) / .30) ** 2) + 3.5 * (1 - k); grains(g, x, y, 4.2, min(1, 2 * k), col=C["trace"], shadow=.7)


class Labels(Map):
    """The wrong labels come off, and the woman carries on."""
    base = Map.base | dict(wrong=1., z=1.55, cx=-1.35, cy=.02)
    def over(self, g, v, t): woman(g, 4.6, -3.35, 1.55, t, -1, .1 * math.sin(4 * t) * (.02 < v["wrong"] < .98))


def _fence(c):
    for x in np.linspace(-.9, .9, 6): P_(c, [(x - .09, -1.), (x + .09, -1.), (x + .09, .05), (x, .18), (x - .09, .05)], C["woodl"]); 
    [c.rectangle(-1, y, 2, .12) or c.set_source_rgb(*map(float, C["wood"])) or c.fill() for y in (-.72, -.25)]
FENCE = raster(lambda c: (light(c, .2, .5), _fence(c)), N40); soften = lambda a, s: np.stack([gaussian_filter(a[..., q], s) for q in range(3)], -1)
_ghost = raster(lambda c: (fox(c, .8, .75), c.translate(.42, -.18), c.rotate(.35), fox(c, .55, .2)), N40); MUD = soften(.68 * _ghost + .32 * FENCE, .45).astype(np.float32); ALLMUD = soften(.34 * FOX40 + .33 * np.roll(LIGHT40, 5, 1) + .33 * FENCE, 1.6).astype(np.float32)
VAR = [raster(lambda c, f=f, h=h: fox(c, f, h), N40) for f, h in ((.08, .9), (.45, .15), (.98, .55))]


class Muddle(Shore):
    """A tray at strength 1 and the dial. clear: the muddle clears while the ring climbs to 3."""
    base = Shore.base | dict(clear=0., s=1., blow=.9)
    def over(self, g, v, t): tray(g, -1.7, -.42, 5.6, MUD + (FOX40 - MUD) * v["clear"]); post(g, 3.6, -3.3, 6.2, v["s"], 1, t, .7)


class Away(Shore):
    """Away from the clumsier wind. a, b, c: the three trays; push: the gold arrow; weak: the first tray belongs to a weaker copy; var: three different clear foxes instead of one."""
    base = Shore.base | dict(a=0., b=0., c=0., push=0., weak=0., var=0., blow=.8, look=0.)
    def over(self, g, v, t):
        y = .15; q = .06 * math.sin(9 * t) * (1 - .0)
        if v["a"] > .01: im = ALLMUD + (soften(MUD, 1.5) - ALLMUD) * v["weak"]; tray(g, -4.75, y + .4 * (1 - v["a"]), 3.0, im, v["a"], v["look"])
        if v["b"] > .01: tray(g, -.35, y + .4 * (1 - v["b"]), 3.0, MUD, v["b"])
        for x0, f in ((-2.95, clip1(2 * v["push"])), (1.45, clip1(2 * v["push"] - 1))): f > .01 and arrow(g, x0, y, x0 + .85 * f, y, C["trace"], .16, 1, .2)
        if v["c"] > .01:
            u = v["var"]; u < .99 and tray(g, 4.35, y, 3.3, FOX40, v["c"] * (1 - u)); u > .01 and [tray(g, 4.45 + .05 * k, 2.35 - 2.12 * k, 1.68, VAR[k], u) for k in range(3)]


class ObedientScene(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Sides(l=.25); i = tag(x=.75); self.show(m, i, t=.3); self.play(m.to("l", 1, rate_func=linear), run_time=2.6); self.on("a1", "accurate", 1, d=-.1); p = plate("accurate", -4.0, 3.15, 44); self.pop(p); self.on("a1", "everything", d=-.2); self.play(m.to("s", 8), m.to("r", 1), run_time=.85); self.on("a1", "obedience", d=-.1); q = plate("obedient", 4.35, 3.15, 44, GOLDEN); self.pop(q); self.on("a1", "variety", d=-.5); self.play(m.to("l", .5), run_time=.5); self.play(m.to("l", 1), run_time=.5)
        self.until(T["b1"] - .3); m = Hill(); i = tag(); self.show(m, i); self.play(m.to("hill", 1), run_time=1.0); self.on("b1", "sharpened", d=-.3); self.play(m.to("peak", 1), run_time=1.0); self.on("b1", "2024", d=-.3); s = src("Bradley and Nakkiran, 2024 · Chidambaram et al., 2024"); self.drop(i, t=.15); i = tag(); self.play(FadeIn(s), FadeIn(i), run_time=.3); self.on("b1", "wrong", d=-.7); self.play(m.to("cross", 1, rate_func=linear), run_time=1.3); self.on("b1", "crowd", d=-.4); self.play(m.to("edge", 1), run_time=.8)
        self.until(T["c1"] - .3); m = Labels(); i = tag(OWN); self.show(m, i); self.on("c1", "wrong", d=-.2); self.play(m.to("wrong", 0, rate_func=linear), run_time=2.2)
        self.on("c1", "but", d=-.2); m = Muddle(); i = tag(); self.show(m, i); self.on("c1", "good", d=0.); self.play(m.to("clear", 1), m.to("s", 3), run_time=1.0); self.on("c1", "their", d=-.4); self.play(m.to("clear", 0), m.to("s", 1), run_time=.8); self.on("c1", "isnt", d=-.2); p = plate("not fully understood", -1.7, 3.3, 40, GOLDEN); self.pop(p)
        self.on("c1", "1", 2, d=-.3); m = Away(a=1., b=1.); i = tag(); self.show(m, i); p = plate("no words", -4.75, -2.35, 34, "#FFF0CC"); q = plate("“a fox”", -.35, -2.35, 34, "#FFB49E"); self.pop(p, q); self.on("c1", "plane", d=-.2); self.go(m, .5, look=1.); self.on("c1", "clumsier", d=.4); self.go(m, .4, look=0.); self.on("c1", "pushing", d=-.1); self.play(m.to("push", 1, rate_func=linear), run_time=1.3); self.play(m.to("c", 1), run_time=.6)
        self.on("c1", "team", d=-.2); s = src("Karras et al., 2024"); self.play(FadeIn(s), run_time=.3); self.on("c1", "weaker", d=-.4); self.drop(p, t=.2); p = plate("a weaker copy", -4.75, -2.35, 34, "#FFF0CC"); self.play(m.to("weak", 1), FadeIn(p), run_time=.6); self.on("c1", "without", d=-.2); self.play(m.to("var", 1), run_time=.8); self.hold(END)
