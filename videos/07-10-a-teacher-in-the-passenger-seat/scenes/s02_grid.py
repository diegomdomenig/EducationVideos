"""7.10, scene 2: who wrote the page, and how much do you hear about it? One corner is still empty."""
from kit import *

T = dict(a1=0.5, b1=6.2, b2=12.3, c1=18.6, d1=27.5)
END = 35.2
MUSIC = [(0, .5), (6, .3), (20, .3), (28, .6)]


def sheets(m, c, v):
    """What we've done so far: four pages. n: how many lie there. who: their writers. how: what the model hears about them, bricks for every line or a single coin."""
    a = v["a"]
    if a < .01: return
    for k in range(4):
        q = clip01(v["n"] - k); q = 1 - (1 - q) ** 3; x = -5.1 + 3.4 * k; mine = k % 2 == 1
        if q < .01: continue
        c.save(); c.translate(x, 1.08 - 6 * (1 - q)); c.rotate(.9 * (1 - q) + (.03, -.04, .035, -.03)[k] + .012 * np.sin(1.3 * m.time + k)); glow(c, 0, 0, 2.4, GOLD, .12 * a); page(c, 0, 0, 2.4, 2.8, 6, a, k); c.restore()
        w = clip01(v["who"] * 2.2 - .4 * k); person(c, x - .62, -2.15, (1.3 if mine else 1.55) * (.8 + .2 * w), INK if mine else GOLD, a * w); h = clip01(v["how"] * 2.2 - .4 * k)
        if mine: coin(c, x + .68, -1.72, .40 * h, a * h)
        else: [bricks(c, x + .22 + .42 * i, -2.12, n * h, .36, .24, a * h) for i, n in enumerate((2, 4, 1))]


class Grid(VoiceScene):
    T, sid = T, "s02_grid"
    def construct(self):
        A = Painted(sheets, a=1., n=0., who=0., how=0.); tg = tag(); self.add(A); q1, q2 = big("Who wrote the page?", 0, 2.95, 60), big("How much do you hear about it?", 0, -3.15, 60); self.play(A.to("n", 4., rate_func=linear), FadeIn(tg), run_time=1.7)
        self.on("a1", "who", d=-.25); self.play(FadeIn(q1), A.to("who", 1., rate_func=linear), run_time=.9); self.on("a1", "how", d=-.2); self.play(FadeIn(q2), A.to("how", 1., rate_func=linear), run_time=.9)
        Z, TL, BR = 2.25, (COLX[0], ROWY[0]), (COLX[1], ROWY[1]); P = Painted(corners, **CORNERS); cols, rows = corner_words(); stick(cols, P); at = lambda z, p: [P.to("cam", z), P.to("camx", p[0]), P.to("camy", p[1])]
        self.until(self.T["b1"] - .85); self.swap([A, q1, q2], [P], .45, [cols, rows]); self.until(self.T["b1"] - .05); self.play(P.to("w0", 1.), *at(Z, TL), FadeOut(rows, run_time=.2), run_time=.7); n1 = stick(big("fine-tuning", COLX[0], 2.45, 26, SOFT), P); self.play(FadeIn(n1), run_time=.2)
        self.on("b1", "wrote", d=-.4); self.play(P.to("good", 1., rate_func=linear), run_time=2.2)
        self.on("b2", "writes", d=-.1); self.play(P.to("own", 1., rate_func=linear), run_time=3.6)
        self.until(self.T["c1"] - .35); self.play(P.to("w0", 0.), P.to("w2", 1.), *at(Z, BR), run_time=.8); n2 = stick(big("reinforcement learning", COLX[1], -.87, 26, SOFT), P); self.play(FadeIn(n2), run_time=.2); self.play(P.to("write", 1., rate_func=linear), run_time=1.6); self.on("c1", "1", d=-.2); self.play(P.to("score", 1.), run_time=.4)
        self.on("c1", "same", d=-.3); self.play(P.to("push", 1.), run_time=1.); ok = stick(VGroup(*[big("good", COLX[1] + x, -1.80, 20, INK) for x in (-2.04, -1.20)]), P); bad = stick(big("wrong", COLX[1] + .34, -1.80, 20, WRONG), P); self.on("c1", "good", d=-.1); self.play(FadeIn(ok), run_time=.3); self.on("c1", "wrong", d=-.1); self.play(FadeIn(bad), run_time=.3)
        self.until(self.T["d1"] - .4); self.play(FadeOut(bad), FadeOut(ok), run_time=.2); self.play(P.to("w2", .0), P.to("pulse", 1.), P.to("grey", 1.), *at(1., (0, 0)), run_time=.9); cols.clear_updaters(); self.play(FadeIn(rows), run_time=.3)
        self.on("d1", "your", d=-.2); self.play(Swell(cols[1], 1.18), run_time=.8); self.on("d1", "mark", d=-.3); self.play(Swell(rows[0], 1.18), run_time=.8); hm = big("?", COLX[1], .72, 130, GOLD); self.on("d1", "who", d=-.1); self.play(FadeIn(hm, scale=1.4), run_time=.4); self.play(Swell(hm), run_time=.9); self.finish(END)
