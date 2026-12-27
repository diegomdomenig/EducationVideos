"""7.1, scene 3: a chain of eight lamps, and a tower that is too low for it."""
from kit import *

T = dict(a1=0.4, b1=13.5, c1=26.3)
END = 44.6
MUSIC = [(0, .5), (13, .6), (26, .4), (38, .5), (44, .2)]


def build(m, c, v):
    """The large tower: hot marks the floor in question, up/down the light below it and the bars above it."""
    a = v["a"]; x = 2.0; tower(c, x, -3.6, 5.6, 5.6, 7, a, m.time, v["w"]); f = 5.6 / 7; h = -3.6 + 3.5 * f
    if v["hot"] > .01: o = v["hot"] * a; box(c, x, h, 5.75, f, .1, "#FFF0C9", .20 * o, LAMP, .07); [arrow(c, (x + s * 1.75, h - 2.35 + .1 * np.sin(3 * m.time)), (x + s * 1.75, h - .62), .16, LAMP, o * v["dn"], .5) for s in (-1, 1)]; [(dashed(c, [(x + s * 1.75, h + .6), (x + s * 1.75, h + 1.75)], .10, SOFT, o * v["up"]), cross(c, x + s * 1.75, h + 1.15, .26, o * v["up"], .12)) for s in (-1, 1)]
    if v["top"] > .01:
        for k, q in enumerate((.25, .95, .45, .15, .35)): bar(c, x - 1.6 + .8 * k, 2.68, .56, .9 * q * v["top"], INK, a)
def low(m, c, v): z = v["zm"]; x, y = enlarged(z, 0, 0, -3.78); h = z * (3 * CS + .22); tower(c, x, y, 3.3 * z, h, 6, v["a"], m.time, v["w"]); v["roof"] > .01 and [dashed(c, [(p, y + h), (q, y + h)], .05, SOFT, .8 * v["roof"] * v["a"]) for p, q in ((-6.7, -2.0 * z), (.6 * z, 6.7))]


class Floors(VoiceScene):
    T = T
    def construct(self):
        C = Climbs(grow=0., cx=-3.6); n, s, e = C.numbers(), C.steps(), C.sums(); g = tag_right(); self.play(FadeIn(C), run_time=.1); self.add(n, s, e); ex = big("(((3 × 4 − 5) × 2 − 8) × 3 − 10) × 4 − 19", 0, 0, 64); self.play(FadeIn(ex), run_time=.25); self.on("a1", 1.9); self.play(FadeOut(ex, scale=.7, shift=DOWN * .6), run_time=.4); self.play(C.to("grow", 8., rate_func=linear), FadeIn(g), run_time=1.5); self.remove(ex)
        ask = pinned("? × 2", lambda: (C.where(2)[0] + C.where(2)[2] * 1.5, C.where(2)[1], C.where(2)[2] / .41, float(ease(1.55, 1.95, C["lit"]) * (1 - ease(2.0, 2.45, C["lit"])))), 54, GOLD, edge=-1); self.play(C.to("zm", 1.7), C.to("cx", -2.2), run_time=1.0); self.on("a1", 5.1); self.play(C.to("lit", 1.), run_time=.45); self.on("a1", 6.4); self.play(C.to("lit", 1.55), run_time=.35); self.add(ask); self.on("a1", 7.8); self.play(C.to("lit", 2.), run_time=.35); self.on("a1", 9.3); self.play(C.to("lit", 3.), run_time=.45); self.on("a1", 10.35); self.play(C.to("zm", 1.), C.to("cx", -3.6), C.to("lit", 8., rate_func=linear), run_time=1.5); self.remove(ask); hi = VGroup(DoubleArrow([2.5, -3.7, 0], [2.5, 3.7, 0], buff=0, color=GOLD, stroke_width=7), big("8 lamps", 4.7, .1, 84, GOLD)); self.go(FadeIn(hi, shift=LEFT * .2), t=.3)
        # ---- the tower
        self.until(self.T["b1"] - .1); B = Painted(build, a=1., w=0., hot=0., dn=0., up=0., top=0.); self.play(FadeOut(hi), C.to("cx", -4.1), C.to("lit", 0., rate_func=lambda u: min(1., 3.5 * u)), FadeIn(B), run_time=.8); self.on("b1", 1.9); self.play(B.to("w", 1., rate_func=linear), run_time=self.left("b1", 5.0)); self.play(B.to("top", 1.), run_time=.7); self.on("b1", 7.9); self.play(B.to("hot", 1.), B.to("top", .0), run_time=.4); self.on("b1", 9.3); self.go(B.to("dn", 1.)); self.on("b1", 10.8); self.go(B.to("up", 1.))
        # ---- one climb for the whole chain
        self.until(self.T["c1"] - .1); L = Painted(low, a=1., w=0., roof=0., zm=1.); both = lambda z: (L.to("zm", z), C.to("zm", z)); self.play(FadeOut(B), FadeIn(L), C.to("cx", 0.), C.to("bare", 1.), run_time=.7); self.remove(B, e); self.on("c1", 2.7); self.play(L.to("roof", 1.), run_time=.5); self.on("c1", 4.2); self.play(*both(1.45), run_time=1.4); self.play(L.to("w", 1., rate_func=linear), C.to("lit", 3., rate_func=linear), run_time=1.5); th = big("3 steps fit", -4.7, -1.5, 66, INK); self.go(FadeIn(th), t=.3)
        # it tries again and again while we don't know the number, and then the picture draws back
        self.on("c1", 7.6); self.play(L.to("w", 0.), C.to("lit", 0.), run_time=.6); D = 3.75; my = big("(my number)", -4.7, -2.4, 42, SOFT); re = VGroup(big("a real model", 4.7, -1.3, 56), big("?", 4.7, -2.7, 130)); self.play(L.to("w", 1., rate_func=tries(D, 1, 1.0, .3)), C.to("lit", 3., rate_func=tries(D, 1, 1.0, .3)), FadeIn(my, rate_func=when(D, 0)), FadeIn(re, rate_func=when(D, 1.1)), run_time=D); self.on("c1", 12.2); self.play(*both(1.), FadeOut(re), run_time=1.5); dk = big("5 still dark", 4.2, 1.6, 78, SOFT); self.go(FadeIn(dk), t=.3)
        self.on("c1", 16.2); bad = plate("29", 3.0, -.72 + .02, 80, WRONG, WRONG); self.go(FadeIn(bad, shift=RIGHT * 1.6), t=.35); self.finish(END)
