"""7.1, scene 9: the magic words."""
from kit import *

T = dict(a1=0.4, b1=11.3, c1=18.8)
END = 28.5
MUSIC = [(0, .4), (12, .4), (17, .1), (18.5, 1.), (22, .5), (26, .4)]
BX, B0 = 4.75, -3.0; TX = [-5.65, -3.4, -1.15, 1.1, 3.35]; SC = .050; MID = -2.27
ADAM = ["Adam bought 2 boxes of chocolate candy", "and 5 boxes of caramel candy. If each box", "has 4 pieces inside it, how much candy", "did he have total?"]


def opening(m, c, v):
    """Eight worked examples that drop out of the picture, and then a wall of small problems."""
    a = v["a"]; glow(c, 0, 0, 8, "#5D6B8F", .20 * a)
    for i in range(8):
        o = clip01(v["n"] - i) * a; u = clip01(v["gone"] * 2 - .13 * i); x, y = -4.95 + 3.3 * (i % 4), 1.15 - 3.05 * (i // 4) - 9 * u * u
        if o > .01 and y > -6: box(c, x, y, 2.8, 2.75, .12, PAPER, o); [rect(c, x - 1.1, y + 1.0 - .28 * q, 2.2 * w, .12, "#8D8675", o) for q, w in enumerate((1, .92, .6))]; [rect(c, x - 1.1, y + .05 - .27 * q, 2.2 * w, .13, "#A9822C", o) for q, w in enumerate((.95, .8, .9))]; rect(c, x - 1.1, y - 1.05, 1.0, .20, PENCIL, o)
    for i in range(84):
        o = clip01(v["wall"] * 10 - i / 9.5) * a; x, y = -6.15 + 1.118 * (i % 12), 2.05 - .87 * (i // 12)
        if o > .01: box(c, x, y, .98, .72, .07, PAPER, o); [rect(c, x - .37, y + .17 - .17 * q, .74 * w, .07, "#8D8675", o) for q, w in enumerate((1, .85, .5))]


class Spell(Painted):
    """w0..w3: four climbs in a row, each appears as its river starts; b: the score; dust; own: a model that starts by itself"""
    def __init__(self): super().__init__(Spell.paint, z=-4, a=1., b=0., line=0., one=1., ax=1., **{f"w{k}": 0. for k in range(5)})
    def paint(self, c, v):
        a = v["a"]; glow(c, -1.5, 0, 6, "#5D6B8F", .16 * a); X = [x + 1.15 * (1 - v["ax"]) for x in TX]; one = v["one"]; paper(c, mix(0, MID, v["ax"]), -2.4, mix(13.3, 8.9, v["ax"]), 2.0, a, 4 * v["line"], .42, 6)
        for k, x in enumerate(X): o = 1. if k == 0 else clip01(8 * v[f"w{k}"]); tower(c, mix(x, MID, one) if k == 0 else x, -1.25, mix(2.0, 4.8, one) if k == 0 else 2.0, 3.15, 6, a * o, self.time + k, v[f"w{k}"])
        for k in range(4): o = clip01(8 * v[f"w{k + 1}"]); o > .01 and arrow(c, (X[k] + .48, 2.2), (X[k + 1] - .48, 2.2), .10, LAMP, a * o, .3)
        v["b"] > .01 and bar(c, BX, B0, 2.5, SC * v["b"], INK, a); stroke(c, [(BX - 1.7, B0), (BX + 1.7, B0)], .05, SOFT, a * v["ax"])


class Words(VoiceScene):
    T = T
    def construct(self):
        Q = Painted(opening, a=1., n=0., gone=0., wall=0.); s = source("Kojima et al. 2022, Table 4 · MultiArith"); ex = big("8 examples, with lines", 0, 3.2, 72, GOLD); self.play(FadeIn(Q), FadeIn(ex), FadeIn(s), run_time=.3); self.play(Q.to("n", 8., rate_func=linear), run_time=1.6); self.on("a1", 3.2); no = big("no examples", 0, .2, 150); self.play(Q.to("gone", 1., rate_func=linear), FadeOut(ex), FadeIn(no, rate_func=when(1.0, .5, .4)), run_time=1.0); self.on("a1", 4.9); m = big("another model, easier problems", 0, 3.2, 72); self.play(FadeOut(no, rate_func=when(1.5, 0, .3)), FadeIn(m, rate_func=when(1.5, .1, .3)), Q.to("wall", 1., rate_func=linear), run_time=1.5)
        # one of them, on the sheet at the foot of the tower
        S = Spell(); g = tag("towers: illustration"); hd = VGroup(big("solved,", BX, 3.3, 52, SOFT), big("out of 100", BX, 2.6, 52, SOFT)); qu = typed(ADAM, MID - 4.1, -1.86, 30, .42, PENCIL).set_z_index(5); self.on("a1", 6.7); self.play(FadeOut(Q), FadeOut(m), FadeIn(S), FadeIn(g), FadeIn(hd), run_time=.4); self.remove(Q); self.play(LaggedStart(*[FadeIn(x) for x in qu], lag_ratio=.6), run_time=.8); self.on("a1", 7.9); self.play(S.to("w0", 1., rate_func=linear), run_time=.8); n = big("17.7", BX, B0 + SC * 17.7 + .7, 100); self.play(S.to("b", 17.7), run_time=.4); self.go(FadeIn(n), t=.2)
        # ---- one sentence or another
        self.until(self.T["b1"]); self.play(S.to("w0", 0.), S.to("b", 0.), FadeOut(n), run_time=.4); self.on("b1", 1.8); a = plate("Abrakadabra!", MID, 3.05, 72); self.go(FadeIn(a, scale=1.15), t=.3); self.play(a.animate.move_to([MID, -2.4, 0]), FadeOut(qu), run_time=.45); n = big("15.5", BX, B0 + SC * 15.5 + .7, 100); self.play(S.to("w0", 1., rate_func=linear), S.to("b", 15.5), run_time=.7); self.go(FadeIn(n), t=.2); self.on("b1", 4.1); L = plate("Let’s think step by step.", MID, 3.05, 62, GOLD, GOLD); self.play(FadeOut(a), FadeOut(n), S.to("w0", 0.), S.to("b", 0.), FadeIn(L, scale=.94), run_time=.4)
        self.until(self.T["b1"] + 5.8); self.play(L.animate.move_to([MID, -2.4, 0]), S.to("one", 0.), run_time=.6); t0 = self.T["c1"] - .05; d = max(.25, (t0 - self.renderer.time) / 4); [self.play(S.to(f"w{k}", 1., rate_func=linear), run_time=d) for k in range(4)]; self.play(S.to("b", 78.7), run_time=.6); n = big("78.7", BX, B0 + SC * 78.7 + .64, 96, GOLD); self.go(FadeIn(n, scale=1.3), t=.25)
        self.on("c1", 1.9); self.play(L.animate(rate_func=there_and_back).scale(1.08), run_time=1.6); self.on("c1", 4.2); self.play(L.animate.set_opacity(.0).shift(DOWN * .5), FadeOut(n), S.to("b", 0.), *[S.to(f"w{k}", 0.) for k in range(4)], S.to("ax", 0.), FadeOut(hd), run_time=.8); self.remove(L); o = big("today: without being asked", 0, 3.2, 74); self.go(FadeIn(o), t=.35); self.play(LaggedStart(*[S.to(f"w{k}", 1., rate_func=linear) for k in range(5)], lag_ratio=.7), S.to("line", 1., rate_func=linear), run_time=max(1., END - .6 - self.renderer.time)); self.finish(END)
