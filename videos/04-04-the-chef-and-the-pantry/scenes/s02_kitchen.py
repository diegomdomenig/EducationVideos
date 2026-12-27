"""4.4, scene 2: a thousand chops, three carrots, and the chip behind them. Two speeds: NVIDIA's data sheet for the H100 SXM, without sparsity."""
from kit import *

T = dict(a1=0.4, b1=10.6, b2=16.7, c1=22.7, d1=29.9, e1=43.6, f1=54.9)
END = 66.3
MUSIC = [(0, .35), (10, .4), (17, .4), (20.5, .1), (22.5, .4), (30, .6), (36, .8), (44, .5), (55, .6), (60, .8), (66, .4)]


class Kitchen(Canvas):
    base = dict(blur=0., strip=0., speed=1., twice=0., pulse=0.)
    def draw(self, g, v, t):
        ar = 3.35 * self.now; kitchen(g, t, dict(arrive=ar, blur=v["blur"], chop=float(np.clip(1.4 - abs((ar % 1) - .14) * 9, 0, 1)) * (1 - v["blur"]) + v["blur"] * (.5 + .5 * np.sin(t * 60))))
        s = v["strip"]
        if s > .01:
            y0, y1 = -3.42, -3.08; g.rect(-5.9, y0, 5.9, y1, C["red"] * .80, s, .15 + .5 * v["pulse"], .05)
            for q in (.14, .4385, .737): x = -5.9 + 11.8 * q; g.rect(x - .012, y0 - .08, x + .012, y1 + .08, C["ink"], s, .9, 0)
            x = -5.9 + 11.8 * (t % 1); g.line([(x, y0 - .13), (x, y1 + .13)], C["gold"], .03, s * .9, .5)


class Chip(Canvas):
    base = dict(busy=.0034, near=0., flow=1., sram=0., one=0.)
    def draw(self, g, v, t):
        f = chip(g, (-6.4, -1.55, 6.4, 3.0), t, v["busy"], v["flow"], 1., (40, 22), v["sram"], lamp=.5)
        if v["near"] > 0:
            i, j = np.mgrid[0:22, 0:40]; d = np.hypot((i - 10.5), j + .5); r = np.argsort(np.argsort(d.ravel())).reshape(d.shape); on = np.clip(v["near"] * 295 - r, 0, 1); col = C["idle"] * (1 - on[..., None]) + (C["gold"] * .35 + C["hot"] * .65) * on[..., None]; g.tiles(col, f, .22, 1.); g.lampgrid(on * (.8 + .2 * np.sin(t * 4 + i + j)), f, C["warm"], .5)
        if v["one"] > 0: x = np.interp(v["one"], [0, 1], [-2.6, f[0] - .16]); g.rect(x - .17, .555, x + .17, .895, C["gold"], 1., 1.2, .06)


class KitchenScene(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Kitchen(start=3); self.play(m.come(.3), run_time=.3); self.on("a1", "thousand", d=-.5); L, Rr = -4.35, 3.1; y = -2.42
        can = plate("the chef can do 989 chops a second", Rr, y, 27); self.play(m.to("blur", 1), FadeIn(can), run_time=.4); self.on("a1", "three", d=-.6); dr = plate("through the door: 3.35 a second", L, y, 23, CARROT); self.play(FadeIn(dr), run_time=.35)
        self.on("b1", "single", d=-.3); self.play(m.to("blur", 0), run_time=.4); self.on("b1", "three", d=-.3); does = plate("and does 3", Rr, y, 30, GOLD); self.play(FadeOut(can), FadeIn(does), run_time=.35); self.on("b1", "waits", d=-.2); one = label("one second", 0, -3.86, 20, SOFT); self.play(m.to("strip", 1), FadeIn(one), run_time=.4)
        self.on("b2", "twice", d=-.4); can2 = plate("the new chef can do 1,978", Rr, y, 27); self.play(m.to("blur", 1), FadeOut(does), FadeIn(can2), run_time=.4); self.on("b2", "dinner", d=.55); self.play(m.to("blur", 0), run_time=.4)
        self.until(T["c1"] - .1); does2 = plate("and does 3", Rr, y, 30, GOLD); self.play(FadeOut(can2), FadeIn(does2), run_time=.3); self.on("c1", "slowly", d=-.2); self.play(Indicate(dr, 1.08, CARROT), run_time=.8); self.on("c1", "waits", d=-.2); self.play(m.to("pulse", 1, rate_func=there_and_back), run_time=1.1)
        # ---- the walls straighten into a chip
        self.on("d1", "real", d=-.35); c = Chip(start=5); hd = label("NVIDIA H100", 0, 3.58, 27, SOFT); cp = plate("989 chops a second", 2.6, -2.25, 32); by = plate("3.35 carrots a second", -4.2, -2.25, 32, CARROT); self.swap(c, hd, cp, by, t=.8)
        self.on("d1", "trillion", d=-.4); tr = label("slowed down a trillion times", 0, -3.35, 30, GOLD); self.play(FadeIn(tr), run_time=.4); self.on("d1", "byte", d=-.3); by2 = plate("3.35 bytes a second", -4.2, -2.25, 32, PALE); self.play(FadeOut(by), FadeIn(by2), run_time=.35); self.on("d1", "single", d=-.2); cp2 = plate("989 operations a second", 2.6, -2.25, 32); self.play(FadeOut(cp), FadeIn(cp2), run_time=.35)
        self.on("e1", "two", d=-.2); f16 = plate("16-bit numbers: 2 bytes each", 0, -3.28, 30, GOLD); s1 = src("NVIDIA H100 SXM, without sparsity"); self.play(FadeOut(tr), FadeIn(f16), FadeIn(s1), run_time=.4); self.on("e1", "chip", d=-.1); big = plate("989 trillion operations a second", 2.75, -2.25, 32); self.play(FadeOut(cp2), FadeIn(big), c.to("busy", .5, rate_func=there_and_back), run_time=1.6); self.on("e1", "memory", d=-.2); b3 = plate("3.35 trillion bytes a second", -3.95, -2.25, 32, PALE); self.play(FadeOut(by2), FadeIn(b3), run_time=.4)
        # ---- 295
        self.on("f1", "divide", d=-.1); eq = label("989 ÷ 3.35 = 295 operations per byte", 0, -2.75, 46, INK); eq[9:12].set_color(GOLD); self.play(FadeOut(f16), FadeOut(big), FadeOut(b3), FadeIn(eq), c.to("busy", 0), c.to("flow", 0), run_time=.5)
        self.on("f1", "every", d=-.1); self.play(c.to("one", 1), run_time=1.1); self.on("f1", "find", d=-.1); self.play(c.to("near", 1), run_time=self.left("f1", "things", d=.1), rate_func=smooth); self.on("f1", "idle", d=-.5); self.play(c.to("near", .12), run_time=.6); self.close(END)
