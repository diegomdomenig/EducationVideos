"""13.3, scene 3: straight lines, one spot, and the average arrow."""
from kit import *

T = dict(a1=0.5, b1=19.2, c1=40.8, d1=48.0)
END = 65.2
MUSIC = [(0, .4), (19, .55), (35, .2), (40, .6), (47, .5), (57, .75), (63.3, .4)]
L0, L1 = (-4.6, -.95), (4.6, 1.2)
ends = np.random.default_rng(12); FLOW = [(4.3 + 1.6 * math.sin(k * 2.4), 3.0 - .47 * k) for k in range(13)]; THREAD = [(-4.6 + 1.0 * a, 1.55 * b, int(ends.integers(13))) for a, b in ends.normal(0, 1, (420, 2))]


class Line1(Plain):
    """One picture, one frame of static, a thread. draw_: how far the thread reaches; bead: where on it we stand; right, guess: the two arrows."""
    base = Plain.base | dict(draw_=0., bead=0., rib=0., guess=0., right=0., blame=0., noise=0., sun=0., lit=0.)
    def wind(self, x, y, v): X, Y = self.P(x, y, v); b = v["sun"]; q = np.arctan2(L1[1] - Y, L1[0] - X) + 1.6 * np.sin(X * .7 + b * 5) * (1 - b); return np.cos(q) * .9, np.sin(q) * .9
    def over(self, g, v, t):
        (x0, y0), (x1, y1) = L0, L1; u = v["draw_"]; p = lambda f: (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f); th = math.atan2(y1 - y0, x1 - x0)
        if u > .01: g.line([p(0), p(u)], C["inkd"], .20, .3); g.line([p(0), p(u)], C["petal"], .115, 1, .2)
        pic(g, x0, y0, 3.2, np.roll(STARTS[5], int(t * 7) % 40, 0), v["noise"], stake=1.2 * (v["noise"] > .5)); pic(g, x1, y1, 3.2, LIGHT, stake=1.2, glow=v["lit"])
        b = p(v["bead"])
        if v["blame"] > .01: f = v["blame"]; [g.disc(b[0] - .2 - 2.6 * ((f * 2 + k / 6) % 1), b[1] - .9 - 1.0 * ((f * 2 + k / 6) % 1), .08, C["red"], math.sin(math.pi * min(1, f))) for k in range(6)]
        if v["guess"] > .01: q = th - .75; arrow(g, *b, b[0] + 2.0 * v["guess"] * math.cos(q), b[1] + 2.0 * v["guess"] * math.sin(q), C["red"], .20)
        if v["right"] > .01: arrow(g, *b, b[0] + 2.2 * v["right"] * math.cos(th), b[1] + 2.2 * v["right"] * math.sin(th), C["petal"], .20)
        if v["rib"] > .01: streamer(g, *b, th - .5 * (1 - v["rib"]), v["rib"], .85, t)
        if v["bead"] > .01: [g.disc(*b, r, C["trace"], k, .3) for r, k in ((.44, .25), (.25, 1))]


class LoomC(Plain):
    """Hundreds of threads at once. n: how many are there; run: beads that travel along them."""
    base = Plain.base | dict(n=0.)
    def over(self, g, v, t):
        N = int(v["n"] * len(THREAD)); c = g.c; c.new_path()
        for x, y, k in THREAD[:N]: a, b = FLOW[k]; x, y = self.Q(x, y, v); a, b = self.Q(a, b, v); c.move_to(g.X(x), g.Y(y)); c.line_to(g.X(a), g.Y(b))
        c.set_line_width(.030 * g.s); c.set_source_rgba(1, .99, .94, .62); c.stroke()
        if N: q = THREAD[:N]; f = (t * .22 + np.arange(N) * .618) % 1; x = np.array([a[0] + (FLOW[a[2]][0] - a[0]) * u for a, u in zip(q, f)]); y = np.array([a[1] + (FLOW[a[2]][1] - a[1]) * u for a, u in zip(q, f)]); seeds(g, *self.Q(x, y, v), 5., 1., 0.)
        [daisy(g, *map(float, self.Q(x, y, v)), .46 / float(self.far(y, v)), t) for x, y in FLOW]


UX, UY = 4.7, 2.15       # one step of the small example on the screen: daisies at (1, 1) and (1, -1), the spot at (0, h)
class Two(Plain):
    """h: how high we stand. swing: where the ribbon points, on: how stiffly. a: the two white arrows, fold: they become the golden one."""
    base = Plain.base | dict(h=0., on=0., swing=0., lines=0., a=0., fold=0., many=0., bars=0., lev=0., rib=1., off=0., miss=0.)
    def share(self, h): return 1 / (1 + math.exp(-4 * h))
    def over(self, g, v, t):
        h = v["h"]; y0 = h * UY; s = self.share(h); tgt = {1: (UX, UY), -1: (UX, -UY)}
        for e in (1, -1):
            hy = (2 * h - e) * UY; k = v["lines"]
            if k > .01: a, b = (-UX, hy), tgt[e]; q = (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); g.line([a, q], C["inkd"], .20, .28); g.line([a, q], C["petal"], .115, 1, .2)
        if v["many"] > .01:
            r = np.random.default_rng(2).normal(0, 1, (100, 2)); N = int(100 * v["many"])
            for k in range(N): e = 1 if (k * 37) % 100 < 73 else -1; o = .16 * r[k, 0]; g.line([(-UX - .6, (2 * h - e) * UY + o * 2), (UX, e * UY)], C["petal"], .036, .75)
        [daisy(g, x, y, .95, t) for x, y in tgt.values()]
        if v["lev"] > .01: g.line([(.2, y0), (.2 + 5.6 * v["lev"], y0)], C["inkd"], .05, .6, 0, dash=(.2, .15))
        if v["bars"] > .01:
            for e, q in ((1, s), (-1, 1 - s)): bar(g, 6.25, e * UY - .8, .7, 2.1 * q * v["bars"])
        if v["a"] > .01:
            f = v["fold"]; ty = (2 * s - 1 + v["off"]) * UY
            tip = lambda yy: (.6 * UX, y0 + .6 * (yy - y0))
            if v["miss"] > .01:
                for e in (1, -1): p, q = tip(e * UY), tip(ty); arrow(g, 0, y0, *p, C["petal"], .16, .75 * v["miss"]); g.line([p, q], C["red"], .15, v["miss"])
                bar(g, -6.0, -1.9, .75, 1.75 * (1 + v["off"] ** 2) * v["miss"], 1, C["red"])
            for e in (1, -1): yy = e * UY + (ty - e * UY) * f; q = tip(yy); arrow(g, 0, y0, q[0] * v["a"], y0 + (q[1] - y0) * v["a"], mixc(C["petal"], C["trace"], f), .22 + .09 * f, 1, .3 * f)
        if v["rib"] > .01: streamer(g, 0, y0, v["swing"], v["on"], 1.65, t, v["rib"])
        [g.disc(0, y0, r, C["trace"], k, .3) for r, k in ((.52, .25), (.29, 1))]


class Every(Flight):
    """The averages everywhere at once, as golden arrows that turn while the time runs."""
    base = Flight.base | dict(time=.05, girl=0., dog=0., arrows=0., lean=1.)
    def extra(self, g, v, t):
        x, y = np.meshgrid(np.linspace(-2.45, 2.45, 13), np.linspace(-2.1, 1.95, 8)); x, y = x.ravel(), y.ravel(); U, V = self.wind(x, y, v); X, Y = self.P(x, y, v); m = np.hypot(U * SX, V * SY) + 1e-9; q = .18 + .62 * np.tanh(m * .35)
        for a, b, c, d in zip(X, Y, U * SX / m * q, V * SY / m * q): arrow(g, a - c / 2 * v["arrows"], b - d / 2 * v["arrows"], a + c / 2 * v["arrows"], b + d / 2 * v["arrows"], C["trace"], .065, v["arrows"])


class ArrowsScene(Sc):
    sid, T, hour = "s03", T, .65
    def construct(self):
        self.add(Plain()); m = Line1(gust=1.4, ang=1.); i = tag(); self.show(m, i, t=.3); self.on("a1", "picture", d=-.2); self.play(m.to("lit", 1), run_time=.4); self.play(m.to("lit", 0), run_time=.4); self.on("a1", "static", d=-.4); self.play(m.to("noise", 1), run_time=.4); self.on("a1", "stretch", d=-.1); self.play(m.to("draw_", 1), run_time=1.1); self.on("a1", "pick", d=-.1); self.play(m.to("bead", .5), run_time=1.0); self.on("a1", "way", d=-.1); p = plate("Which way?", 0, 1.5, 44); self.pop(p)
        self.on("a1", "also", d=-.1); self.drop(p); p = plate("halfway there", .6, -1.3, 42); self.on("a1", "far", d=-.2); self.pop(p); self.on("a1", "wind", 1, d=-.3); self.play(m.to("lean", .9), run_time=.4); self.play(m.to("sun", 1), run_time=1.3); self.on("a1", "guesses", d=-.1); self.drop(p, t=.2); self.play(m.to("guess", 1), run_time=.4); self.on("a1", "blame", d=-.2); self.play(m.to("right", 1), run_time=.4); self.play(m.to("blame", 1, rate_func=linear), run_time=2.0); self.play(m.to("guess", 0), run_time=.4)
        self.until(T["b1"] - .3); m = LoomC(z=1.1, ang=1.); i = tag(); self.show(m, i); self.play(m.to("n", 1), m.to("z", 1.0), m.to("ang", 0), run_time=2.9); self.on("b1", "heres", d=-.2); m = Two(); i = tag(); self.show(m, i); self.on("b1", "up", d=-.6); self.play(m.to("lines", 1), run_time=2.6, rate_func=linear); self.on("b1", "spot", 1, d=-.2); p = plate("one spot, one arrow", 0, -3.4, 42); self.pop(p); self.on("b1", "twice", d=-.5); self.drop(p); p = plate("twice as far off: four times the price", -.55, -3.4, 34); self.pop(p); self.on("b1", "which", d=-.3); self.drop(p); p = plate("Which one would you give?", -.9, -3.4, 40); self.pop(p)
        q = math.atan2(UY, UX); self.until(T["b1"] + 17.75); self.play(m.to("on", 1), m.to("swing", q), run_time=.9); self.wait(.3); self.play(m.to("swing", -q), run_time=.9); self.wait(.2); self.play(m.to("on", 0), m.to("swing", 0), run_time=.7); self.until(T["c1"] - .3); self.play(FadeOut(p), m.to("rib", 0), m.to("a", 1), run_time=.4); self.play(m.to("fold", 1), run_time=1.0); p = plate("the average", 4.85, 0, 40, TRACE); self.pop(p); c = plate("average cost", -5.0, -2.35, 34); self.play(m.to("miss", 1), FadeIn(c), run_time=.5); self.on("c1", "any", d=-.1); self.drop(p); self.play(m.to("off", .75), run_time=.9); self.play(m.to("off", -.75), run_time=1.0); self.play(m.to("off", 0), run_time=.6)
        self.until(T["d1"] - .25); self.play(FadeOut(c), m.to("miss", 0), run_time=.3); self.on("d1", "higher", d=-.6); self.play(m.to("h", .25), m.to("lev", 1), run_time=1.0); self.play(m.to("many", 1), run_time=2.2); a, b = plate("about 73", 2.5, 3.42, 40), plate("about 27", 2.5, -3.42, 40); self.on("d1", "73", d=-.3); self.play(m.to("bars", 1), FadeIn(a), FadeIn(b), run_time=.5); self.on("d1", "arrow", d=-.1); self.play(m.to("fold", .9), run_time=.25); self.play(m.to("fold", 1), run_time=.25)
        self.on("d1", "and", 1, d=-.25); m = Every(); i = tag(); self.show(m, i); self.play(m.to("arrows", 1), run_time=.5); self.play(m.to("time", .86, rate_func=linear), run_time=END - .5 - self.renderer.time); self.hold(END, i)
