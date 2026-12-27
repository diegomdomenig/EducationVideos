"""4.4, scene 3: twenty years. Trend lines from Gholami et al. 2024, Fig. 1 and Section IV."""
from kit import *

T = dict(a1=0.4, b1=12.4)
END = 23.4
MUSIC = [(0, .4), (5, .5), (9, .85), (12, .5), (23, .4)]


class Gap(Canvas):
    base = dict(yr=0., axes=1.)
    X0, X1, Y0, Y1 = -5.6, 4.9, -2.75, 3.05
    def y(self, val, yr=None): yr = self["yr"] if yr is None else yr; return self.Y0 + (self.Y1 - self.Y0) * np.log10(val) / max(.7, np.log10(60000) * yr / 20 * 1.04)
    def x(self, yr): return self.X0 + (self.X1 - self.X0) * yr / 20
    def draw(self, g, v, t):
        yr = max(v["yr"], .001); s = np.linspace(0, yr, 60); f = lambda big: [(self.x(q), self.y(big ** (q / 20), yr)) for q in s]; up, lo = f(60000.), f(100.)
        for d in range(0, 6):
            yy = self.y(10. ** d, yr)
            if yy < self.Y1 + .1: g.line([(self.X0, yy), (self.X1, yy)], C["edge"], .012, .5)
        g.line([(self.X0, self.Y1), (self.X0, self.Y0), (self.X1, self.Y0)], C["pale"], .03, .85)
        g.shade(up + lo[::-1], 0, self.Y1, 0, self.Y0, C["red"], .30, .06); gx, gy = np.meshgrid(np.arange(self.X0, self.X1, .125), np.arange(self.Y0, self.Y1, .125)); U, Lw = np.interp(gx, *zip(*up)), np.interp(gx, *zip(*lo)); ok = (gx < self.x(yr)) & (gy < U - .06) & (gy > Lw + .06); n = np.sin(gx * 91 + gy * 57) * .5 + .5; g.dots(gx[ok], gy[ok], C["red"] * .6 + C["pale"] * .4, (.16 + .20 * np.sin(t * 1.6 + n * 9) ** 2)[ok], 2.1, .1)
        g.line(lo, C["pale"], .08, 1., .5); g.line(up, C["hot"], .09, 1., .9); g.disc(*up[-1], .13, C["hot"], 1, 1.2); g.disc(*lo[-1], .11, C["pale"], 1, .8)


class Grow(Canvas):
    base = dict(size=0., work=0.)
    def draw(self, g, v, t):
        s = v["size"]; nx, ny = int(round(10 + 46 * s)), int(round(6 + 26 * s)); w, h = 3.2 + 5.7 * s, 2.1 + 3.3 * s; x0 = -2.1; box = (x0, .35 - h / 2, x0 + w, .35 + h / 2); stacks(g, (-6.95, -2.35, -4.2, 3.05), 1., 1., t)
        wires(g, -4.25, x0 - .3, -1.9, 2.6, t, 1., 7, 1., 1.6, None, .10 + .08 * s, 5, .022 + .02 * s); g.rect(x0 - .26, .35 - .45 - .3 * s, x0 - .12, .35 + .45 + .3 * s, C["gold"] * .5, 1., .2, .03)
        i, j = np.mgrid[0:ny, 0:nx]; d = np.hypot(i - ny / 2 + .5, j + .5); r = np.argsort(np.argsort(d.ravel())).reshape(d.shape); lit = 40 + 30 * s + 1250 * v["work"] * (1 + .05 * np.sin(t * 5)); on = np.clip(lit - r, 0, 1) * (.8 + .2 * np.sin(t * 6 + r)); g.rect(box[0] - .1, box[1] - .1, box[2] + .1, box[3] + .1, C["dark"], 1., 0, .08, C["edge"], .02, .8); g.tiles(C["idle"] * (1 - on[..., None]) + C["hot"] * on[..., None], box, .22, 1.); g.lampgrid(on, box, C["warm"], .5)


class GapScene(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Gap(yr=.4); self.play(m.come(.35), run_time=.35); ax = VGroup(label("20 years of hardware", (m.X0 + m.X1) / 2, -3.3, 28, SOFT)); s = src("trend lines: Gholami et al. 2024, Fig. 1 and Section IV"); lg = says("growth, log scale", -5.42, 3.28, 22, SOFT); st = says("start = 1", -6.75, -3.3, 24, SOFT); self.play(FadeIn(ax), FadeIn(s), FadeIn(st), FadeIn(lg), run_time=.4)
        self.play(m.to("yr", 3), run_time=self.left("a1", "20", d=-.1), rate_func=rate_functions.ease_in_sine); self.play(m.to("yr", 20), run_time=self.left("a1", "speed", d=-.2), rate_func=rate_functions.ease_out_sine)
        a = VGroup(says("arithmetic", 5.1, m.y(60000) - .02, 25, INK), says("× 60,000", 5.1, m.y(60000) - .48, 30, GOLD)); b = VGroup(says("memory", 5.1, m.y(100) - .02, 25, INK), says("× 100", 5.1, m.y(100) - .48, 30, GOLD)); a[0].shift(UP * .1); b[0].shift(UP * .1); self.play(FadeIn(a), run_time=.3); self.on("a1", "speed", d=.35); self.play(FadeIn(b), run_time=.3); q = plate("waiting", 3.45, .5, 28, WRONG); self.play(FadeIn(q), run_time=.4)
        self.until(T["b1"] - .3); g = Grow(); t1 = tag(); self.swap(g, t1, t=.45); self.on("b1", "more", d=-.2); u = label("more operations per second", 2.3, 3.52, 32, INK); self.play(FadeIn(u), g.to("size", 1), run_time=self.left("b1", "chef", d=.3), rate_func=smooth); self.on("b1", "program", d=-.2); p = VGroup(label("what your program gets", 2.3, -2.84, 32, GOLD), label("depends on the work it finds for each byte", 2.3, -3.34, 26, SOFT)); self.play(FadeIn(p[0]), run_time=.35); self.on("b1", "depends", d=-.1); self.play(FadeIn(p[1]), g.to("work", 1), run_time=self.left("b1", "byte", d=.2), rate_func=smooth); self.play(g.to("work", .06), run_time=1.1); self.close(END)
