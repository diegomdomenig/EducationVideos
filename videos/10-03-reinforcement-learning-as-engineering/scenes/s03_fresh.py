from kit import *
T = dict(a1=0.5, b1=18.4, c1=29.8, d1=48.1, e1=58.9)
END = 64.0
MUSIC = [(0, .35), (18, .4), (48, .45), (59, .55), (64.0, .5)]
DONE, EMPTY = LEARN[2][0][1], LOADS[2][0]


class Stale(Canvas):
    """A page travels to the learner, and the learner has moved on."""
    base = dict(x=-4.3, fill=0., old=0., up=-1., new=0.)
    def draw(self, g, v, t):
        o = v["old"]; tower(g, (2.7, -3.0, 6.3, 2.75), t, v["up"], 6, hot=.35 * v["new"]); page(g, v["x"], -.12, 3.9, 5.7, 5, 1 - .25 * o, mix(tint(5), C["slate"], o), 0., v["fill"], lines=9)


class Shared(Wall):
    """The seats, and at their left the one set of weights they all share."""
    base = Wall.base | dict(x0=-4.3, m=2., head=0., tb=32., slab=1., new=0., try_=0., wait=0.)
    def more(self, g, v, t):
        s = v["slab"]
        if s < .01: return
        y0, y1 = v["y0"], v["y1"]; n = v["new"]; tw = order(26, 9); kn = np.exp(-(((t % 1.7) - .25) / .09) ** 2) + np.exp(-(((t % 1.7) - .62) / .09) ** 2); q = v["wait"]; g.rect(-6.45, y0, -4.9, y1, C["panel"], s, 0, .1, mix(C["edge"], C["ember"], q * kn), .035 + .03 * q * kn, s); g.tiles(mix(C["slate"] * (.55 + .4 * tw[..., None]), C["ember"], n * (.75 + .25 * np.sin(t * 5 + tw[..., None] * 20))), (-6.36, y0 + .1, -4.99, y1 - .1), .2, s, .5 * n)
        if q > .01: b = y0 - .5 + .42 * kn - .25 * (1 - q); g.rect(-6.45, b - .72, -4.9, b, C["amber"] * .6, q * s, .6 + .5 * kn, .1, C["ember"], .05, q * s); tw = order(4, 9); g.tiles(mix(C["ember"], C["cream"], .5) * (.7 + .3 * np.sin(t * 5 + tw[..., None] * 20)), (-6.36, b - .64, -4.99, b - .08), .2, q * s, .5)
        for r in range(32):
            y = y1 - (r + .43) * (y1 - y0) / 32; p = (t * .8 + r * .13) % 1; g.line([(-4.9, y), (v["x0"], y)], C["edge"], .02, s); g.dots([-4.9 + .6 * p], [y], C["ember"], s, 4, .6)
        if v["try_"] > .01: y = y1 - 9.43 * (y1 - y0) / 32; a = v["try_"] * s; g.line([(-4.9, y), (v["x0"], y)], C["red"], .06, a, .5); mark(g, -4.6, y, .8, False, a)


class S03Fresh(Sc):
    T, sid = T, "s03_fresh"
    def construct(self):
        w0 = Wall(tb=21, ghost=1.); self.play(w0.come(.3), run_time=.3); self.until(self.t("a1", "goes", 0, -.25))
        c = Stale(); by = label("written by model 1", -4.0, 3.15, 44); sign = label("model 1", 4.5, 3.15, 44); tg = tag(); self.swap(c, by, sign, tg, t=.5); self.play(c.to("fill", 1, rate_func=linear), run_time=self.left("a1", "written", 0, .5)); self.play(c.to("x", -2.5), by.animate.shift(RIGHT * 1.8), run_time=self.left("a1", "time", 0, 0))
        c.set(up=0.); self.play(c.to("up", 2, rate_func=linear), FadeOut(sign), run_time=self.left("a1", "new", 0, 0)); s2 = label("model 2", 4.5, 3.15, 44, GOLD); self.play(FadeIn(s2), c.to("new", 1), run_time=.35); self.play(c.to("old", 1), run_time=self.left("a1", "date", 0, .2))
        self.on("a1", "so", 1, -.35); w = Wall(grey=.6); ct = counter(w); self.swap(w, ct, keep=(tg,), t=.5); p = plate("the price of fresh pages", 0, .5, 62, INK, DIM); self.on("a1", "price"); self.play(FadeIn(p, scale=.93), w.to("grey", 1), run_time=.5)
        self.until(self.t("b1", d=-.3)); s = says("in step", -6.45, 3.32, 38, GREY); self.play(FadeOut(p), w.to("grey", 0), FadeIn(s), run_time=.4); self.on("b1", "then"); s1 = says("one step behind", -6.45, 3.32, 38); self.play(FadeOut(s), run_time=.25); self.play(w.to("m", 1), FadeIn(s1), run_time=self.left("b1", "one", 1, .4)); self.on("b1", "ragged"); self.play(w.to("grey", 1), run_time=.6)
        self.until(self.t("c1", d=-.35)); z = Shared(); fill = says("fill the seats", -2.6, 3.28, 46); wt = says("weights", -6.6, 3.28, 42, GREY); self.swap(z, fill, wt, keep=(tg,), t=.5); self.play(z.to("head", DONE, rate_func=linear), run_time=self.left("c1", "new", 0, .1)); m2 = label("model 2 is ready", -2.3, -3.5, 46, GOLD); self.play(FadeIn(m2), z.to("wait", 1), run_time=.4)
        self.on("c1", "everybody"); self.play(z.to("new", .8, rate_func=there_and_back), run_time=1.8); self.on("c1", "change"); self.play(z.to("try_", 1), run_time=.4); self.until(self.t("c1", "alone", 0, .5)); self.play(z.to("try_", 0), run_time=.4)
        self.until(self.t("d1", d=.4)); no = says("nobody gets on", -2.6, 3.28, 46); self.play(FadeOut(fill), run_time=.25); self.play(FadeIn(no), z.to("head", EMPTY + .05, rate_func=linear), run_time=self.left("d1", "there", 0, -.1)); self.play(z.to("gold", 1), run_time=.6); self.play(z.to("new", 1), z.to("wait", 0), FadeOut(m2), run_time=.4)
        self.on("d1", "weve", 0, -.3); self.play(FadeOut(no), FadeOut(wt), z.to("slab", 0), z.to("gold", 0), run_time=.3); self.play(z.to("x0", -6.45), z.to("tb", 120), z.to("head", 120), run_time=1.3); ct = counter(z); rf = says("refill", -6.45, 3.32, 38); self.play(FadeIn(ct), FadeIn(rf), run_time=.35); self.on("d1", "third"); self.play(z.to("grey", 1), run_time=.6); self.close(END, .4)
