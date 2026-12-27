from kit import *
T = dict(a1=0.4, b1=5.8, c1=19.9)
END = 32.2
MUSIC = [(0, .35), (28.8, .15)]
D = [(460, 85.8), (920, 80.35), (1380, 79.15), (1840, 75.3), (2300, 0.)]; BX = lambda d: 4.9 - d / 460 * 2.12


class Reach(Canvas):
    """How often it answers a question about something that far back. n: how many distances have been tried."""
    base = dict(n=0.)
    def draw(self, g, v, t):
        xe = BX(2048); g.rect(-7.2, -2.55, xe, 3.05, C["void"] * .45, 1, 0, 0); q = (t * .12) % .5
        for k in range(-12, 8): a = -7.2 + (k + 2 * q) * .5; g.line([(max(-7.2, a), -2.5 + max(0, -7.2 - a)), (min(xe, a + 5.4), min(2.9, -2.5 + min(xe, a + 5.4) - a))], C["edge"], .02, .22) if min(xe, a + 5.4) > max(-7.2, a) else None
        floor(g, -6.8, 6.8, -2.55); g.line([(xe, -2.55), (xe, 3.05)], C["pale"], .05, 1, .5)
        for i, (d, z) in enumerate(D): column(g, BX(d), 1.35, -2.55, 4.7 * z / 100 * float(ease(0, 1, np.clip(v["n"] - i, 0, 1))), None, 1, .25, t)
        n = v["n"]; x = max(BX(460 * max(n, .3)), xe); g.rect(5.75, -2.4, 6.75, -1.4, C["panel"], 1, .3, .1, C["orange"], .06, 1); p = (np.arange(9) / 9 + t * .5) % 1; g.line([(6.25, -1.4), (6.25, 2.85), (x, 2.85)], C["orange"], .045, .6, .6); g.dots(6.2 + (x - 6.2) * p, np.full(9, 2.85), C["orange"], np.sin(np.pi * p), 4, .8)


class S05Memory(Look):
    T, sid = T, "s05"
    def construct(self):
        g = Pages(); ws = ride(g, FOUR, g.word, 50, GOLD); self.play(g.come(.2), FadeIn(ws), FadeIn(tag("words from Moby-Dick, to show the idea")), run_time=.2); self.until(self.t("b1", d=-.35))
        w = Window(); w1 = lambda: [label("the first four", -4.45, -3.0, 52, GOLD), label("the last thousand", 4.1, -3.0, 52)]; q = label("?", 6.15, 2.45, 100, ORANGE, "BOLD"); self.next(w, *w1()); self.on("b1", "ask"); self.play(FadeIn(q), w.to("ask", 1), run_time=.4); self.on("b1", "gone", 0, -.2); self.play(FadeIn(label("gone", 0, .1, 84, WRONG)), run_time=.3); self.on("b1", "in", 0, -.35)
        c = Reach(); self.next(c, *[label(f"{d:,}", BX(d), -3.0, 34, SOFT) for d, _ in D], label("how many tokens back the answer stands", -1.2, -3.55, 32, SOFT), src("Xiao et al., Table 7")); q = label("?", 6.25, -2.15, 44, ORANGE, "BOLD"); ti = label("right answers, in %", 3.9, 3.25, 46); self.play(FadeIn(q), FadeIn(ti), run_time=.15)
        for i, (d, z) in enumerate(D[:4]): self.play(c.to("n", i + 1), run_time=.2); self.play(FadeIn(label(f"{z:.0f}", BX(d), -2.55 + 4.7 * z / 100 + .16, 54)), run_time=.12)
        self.on("b1", "zero"); z = label("0", BX(2300), -2.3, 100, WRONG); self.play(c.to("n", 5), FadeIn(z), run_time=.5); self.on("b1", "slipped"); e = says("edge of the window", -6.7, 3.25, 50); self.play(FadeIn(e), run_time=.3); self.on("b1", "so", 0, -.1); w = Window(h=40.); gap = label("gone", 0, .1, 84, WRONG); self.next(w, *w1()); self.on("b1", "but", 1, 0.); self.play(FadeIn(gap), run_time=.3); self.until(self.t("c1", d=-.35))
        g = BigGrid(band=1., edge=1., s=20.); self.next(g, tag()); self.play(g.to("s", 23, rate_func=linear), run_time=self.left("c1", "choose", 0, -.2)); g.set(cur=-1., picks=1.); d = END - .3 - self.renderer.time; self.play(g.to("cur", 47, rate_func=linear), run_time=d * .8); self.play(g.to("s", g["s"] + 1.5, rate_func=linear), run_time=d * .2); self.close(END, .16)
