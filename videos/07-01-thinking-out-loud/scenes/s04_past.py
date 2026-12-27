"""7.1, scene 4: no two floors are the same, and a river doesn't flow down."""
from kit import *

T = dict(a1=0.3, b1=8.7, c1=17.2)
END = 26.4
MUSIC = [(0, .4), (9, .5), (17, .4), (22, .1)]
H, Y0 = 7.5, -3.75; at = lambda n: Y0 + H * n / 118


def tall(m, c, v):
    a = v["a"]; x = v["x"]; tower(c, x, Y0, v["wd"], H, 118, a, m.time, v["w"])
    if v["kinds"] > .01:
        r = np.random.default_rng(8)
        for k in range(0, 118): q = r.random(); rect(c, x - v["wd"] / 2, at(k), v["wd"] * .36, H / 118 * .9, ("#7C6FA8", "#B08B5A", "#6FA08C", "#8792AB")[int(q * 4)], .55 * a * v["kinds"]); rect(c, x + v["wd"] * .14, at(k), v["wd"] * .36, H / 118 * .9, ("#7C6FA8", "#B08B5A", "#6FA08C", "#8792AB")[int(q * 4)], .55 * a * v["kinds"])
    if v["span"] > .01: s = v["span"]; y, h = at(47), H * 34 / 118 * s; box(c, x, y, v["wd"] + .3, h, .16, "#FFF0C9", .22 * a * s, LAMP, .07); stroke(c, [(x + v["wd"] / 2 + .35, y - h / 2), (x + v["wd"] / 2 + .6, y - h / 2), (x + v["wd"] / 2 + .6, y + h / 2), (x + v["wd"] / 2 + .35, y + h / 2)], .07, LAMP, a * s)


def two(m, c, v):
    """The tenth and the fiftieth floor of a tower whose river has gone past the first of them."""
    a = v["a"]; n = 58; tower(c, -1.6, -3.8, 4.4, 7.6, n, a, m.time, v["w"]); f = 7.6 / n; y10, y50 = -3.8 + 9.5 * f, -3.8 + 49.5 * f
    for y, o in ((y10, v["ten"]), (y50, v["fifty"])): box(c, -1.6, y, 4.8, .42, .1, "#FFF0C9", .35 * o * a, LAMP, .07)
    lamp(c, -1.6, y50, .62, v["fifty"], a * v["fifty"], 0, m.time)
    if v["back"] > .01: q = v["back"]; P = [(-4.4, y50), (-5.2, y50), (-5.2, mix(y50, y10, q))] + ([(-4.4, y10)] if q > .98 else []); dashed(c, P, .12, SOFT, a); cross(c, -5.2, (y10 + y50) / 2, .55 * v["no"], a * v["no"], .20)
def small_(m, c, v): z = v["zm"]; x, y = enlarged(z, -2.6, -2.6, -3.78); tower(c, x, y, 3.3 * z, z * (3 * CS + .22), 6, v["a"], m.time, v["w"])


class Past(VoiceScene):
    T = T
    def construct(self):
        B = Painted(tall, a=1., x=-3.3, wd=3.2, w=0., kinds=0., span=0.); self.play(FadeIn(B), run_time=.3); g = tag(); self.add(g); n = big("118 blocks", 2.9, 1.9, 104); p = big("PaLM, 540 billion weights", 2.9, .75, 44, SOFT); self.play(B.to("w", 1., rate_func=linear), run_time=1.6); self.on("a1", 3.0); self.go(FadeIn(n), FadeIn(p)); self.on("a1", 4.8); one = big("one step?", 2.0, -.75, 84, LAMP); self.play(B.to("span", 1.), FadeIn(one), run_time=.8); self.on("a1", 6.8); self.play(B.to("kinds", 1.), run_time=.6)
        # ---- too late
        self.until(self.T["b1"] - .1); D = Painted(two, a=1., w=0., ten=0., fifty=0., back=0., no=0.); self.play(FadeOut(B), FadeOut(n), FadeOut(p), FadeOut(one), FadeIn(D), run_time=.4); self.remove(B); f = 7.6 / 58; y10, y50 = -3.8 + 9.5 * f, -3.8 + 49.5 * f; self.on("b1", 1.0); d10 = VGroup(plate("× 2", 1.95, y10, 60, LAMP, LAMP), big("floor 10", 5.0, y10, 54)); self.play(D.to("ten", 1.), FadeIn(d10), run_time=.4); self.play(D.to("w", .845, rate_func=linear), run_time=self.left("b1", 4.6)); num = pinned("7", lambda: (-1.6, y50, 1., D["fifty"]), 72); self.add(num); d50 = big("floor 50", 5.0, y50, 54); self.play(D.to("fifty", 1.), FadeIn(d50), run_time=.35); self.on("b1", 5.6); self.play(D.to("back", 1.), run_time=.8); self.on("b1", 7.0); self.go(D.to("no", 1.), t=.3)
        # ---- stuck under the roof
        self.until(self.T["c1"] - .1); C = Climbs(lit=0., cx=-2.6, bare=1., zm=1.9); nn, ss = C.numbers(), C.steps(); S = Painted(small_, a=1., w=0., zm=1.9); self.play(FadeOut(D), FadeOut(num), FadeOut(d10), FadeOut(d50), FadeIn(S), FadeIn(C), run_time=.4); self.remove(D); self.add(nn, ss)
        # the river tries again and again, while the picture draws back and five dark lamps rise above it
        d = END - .52 - self.renderer.time; t = lambda s: self.T["c1"] + s - self.renderer.time; go = tries(d, 3); a, b, q = big("no more floors", 3.9, 2.9, 66), big("no way back", 3.9, -2.9, 66), big("?", 3.9, 0, 330, GOLD)
        self.play(S.to("w", .97, rate_func=go), C.to("lit", 3., rate_func=go), S.to("zm", 1., rate_func=smooth), C.to("zm", 1., rate_func=smooth), FadeIn(a, rate_func=when(d, t(.55))), FadeIn(b, rate_func=when(d, t(1.9))), FadeIn(q, rate_func=when(d, t(3.2), .5)), run_time=d)
        self.finish(END)
