"""1.3, scene 7: the network guesses for the ferret. Next-word bars are invented; the perplexities are from Bengio et al. 2003, Table 1."""
from kit import *

T = dict(a1=0.4, a2=1.8, b1=4.3, b2=6.9, b3=11.6, b4=15.4, b5=16.4, b6=17.3, c1=18.4, c2=20.9, c3=26.2, c4=27.7, d1=32.2, d2=34.1, d3=38.9, d4=46.2, d5=48.6, d6=49.9)
END = 53.5
MUSIC = [(0, .3), (4, .4), (9, .8), (16, .9), (20, .4), (28, .1), (34, .4), (45, .7), (52, .4)]


class Ferret(TimedScene):
    def construct(self):
        sky = Sky(self, u=1, level=0, dust=.55, zoom=1.25, sway=.1); sky.show[:] = 0; self.add(sky); ill = tag("illustration: invented positions and chances")
        A = strip(["the", "cat", "chased", "the", ""], 0, 3.1, 24, .09, h=.62, empty=1.32); A.move_to([-3.45, 3.1, 0]); B = strip(["the", "ferret", "chased", "the", ""], 0, 3.1, 24, .09, h=.62, empty=1.32); B.move_to([3.45, 3.1, 0])
        home = B.copy(); B.scale(1.75).move_to([0, .35, 0])      # large and alone first, then up beside the cat
        self.play(sky.to("level", 1), FadeIn(B, shift=UP * .15), run_time=.5); hole = B[4][0].copy().set_stroke(GOLD, 4); self.until(T["a2"] + .9); self.play(FadeIn(hole), FadeIn(ill), run_time=.3); self.play(hole.animate.set_stroke(opacity=.2), run_time=.6); self.play(FadeOut(hole), Transform(B, home), FadeIn(A, shift=UP * .15), run_time=.7)

        # ---- eight tiles, but only four places
        P = {"the": (0, 1.78), "chased": (0, -1.62), "cat": (-.48, .30), "ferret": (.42, -.02)}; stars = {w: glow_dot([*p, 0], .12, GOLD if w == "ferret" else INK) for w, p in P.items()}
        names = {"the": label("the", 0, 2.05, 25), "chased": label("chased", 0, -2.15, 25), "cat": label("cat", -.50, .56, 25), "ferret": label("ferret", .36, -.46, 25, GOLD)}
        def thread(t, w, s): a = t.get_bottom(); b = np.array([*P[w], 0]); q = min(1.9, .75 * abs(a[0] - b[0])); return CubicBezier(a, a + DOWN * min(1.3, .55 * (a[1] - b[1])), b + RIGHT * s * q, b + RIGHT * s * .16, stroke_width=2.6, color=GOLD if w == "ferret" else INK, stroke_opacity=.75 if w in ("cat", "ferret") else .5)
        TA = [thread(A[k], w, -1) for k, w in enumerate(("the", "cat", "chased", "the"))]; TB = [thread(B[k], w, 1) for k, w in enumerate(("the", "ferret", "chased", "the"))]
        self.until(T["b1"] + .3); self.play(*[FadeIn(s, scale=.3) for s in stars.values()], *[FadeIn(n) for n in names.values()], run_time=.7)
        self.until(T["b2"]); same = [TA[0], TB[0], TA[2], TB[2], TA[3], TB[3]]; self.play(LaggedStart(*[Create(t) for t in same], lag_ratio=.12), run_time=1.8); self.until(T["b2"] + 2.6); self.play(Create(TA[1]), Create(TB[1]), run_time=.8)
        ring = Circle(1.06, color=INK, stroke_width=2.5).move_to([0, .1, 0]); self.play(Create(ring), run_time=.7)

        # ---- almost the same numbers in, almost the same guess out
        ps = (("mouse", .34, .31), ("ball", .23, .20), ("rabbit", .13, .17)); LB, RB = [bars([(w, (a, b)[j]) for w, a, b in ps], x, -1.95, 7.0, .56, 26, .34, name_w=1.35) for j, x in enumerate((-6.2, 2.2))]
        self.until(T["b3"]); self.play(*[ShowPassingFlash(t.copy().set_stroke(INK, 6, 1), time_width=.5) for t in TA + TB], run_time=1.1)
        f = [typed([s], x, -1.45, 21, 0, DIM)[0] for s, x in (("next word, after the cat", -6.2), ("next word, after the ferret", 2.2))]; self.play(*[FadeIn(x) for x in f], FadeIn(LB[0]), FadeIn(RB[0]), run_time=.5); self.play(grow(LB[1]), grow(RB[1]), run_time=1.0)
        for k, t in enumerate(("b4", "b5", "b6")): self.until(T[t] - .1); w = label(ps[k][0], *(B[4].get_center()[:2] - np.array([0, .09])), 24, INK); self.play(FadeIn(w, scale=1.2), pop(VGroup(RB[0][k], RB[1][k]), 1.12), run_time=.5); (self.remove(w) if k < 2 else self.play(FadeOut(w), run_time=.3))

        # ---- the counter needed the phrase; the network needed only to have met the ferret
        self.until(T["c1"] - .1); gone = [*TA, *TB, ring, *f, LB, RB, A, *[stars[w] for w in ("the", "chased")], *[names[w] for w in ("the", "chased")]]; card = VGroup(DashedVMobject(RoundedRectangle(width=4.2, height=1.9, corner_radius=.12, stroke_color=DIM, stroke_width=3), num_dashes=44), label("the ferret chased the", 0, .35, 25, INK), label("0 times", 0, -.45, 32, INK)).move_to([-4.0, .6, 0]); cn = label("the counter", -4.0, 1.85, 24, DIM)
        self.play(*[FadeOut(g) for g in gone], FadeIn(card, shift=RIGHT * .3), FadeIn(cn), VGroup(stars["cat"], stars["ferret"], names["cat"], names["ferret"]).animate.shift(RIGHT * 2.9 + UP * .5), run_time=.8); C = stars["ferret"].get_center(); nn = label("the network", 3.3, 1.85, 24, DIM); self.play(FadeIn(nn), run_time=.3)
        L = VGroup(*[label(s, x, y, 26, INK) for s, x, y in (("the ferret slept all day", -.7, -1.95), ("we fed the ferret", 2.1, -2.95), ("a ferret in the garden", 5.0, -1.8))]); self.until(T["c2"] + 1.4)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(s, shift=UP * .2), ShowPassingFlash(Line(s.get_top() + UP * .12, C + DOWN * .68 + RIGHT * x, stroke_width=4, color=GOLD), time_width=.6)) for s, x in zip(L, (-.35, -.05, .25))], lag_ratio=.55), run_time=2.9)
        self.until(T["c3"]); self.play(FadeOut(L), FadeOut(card), FadeOut(cn), FadeOut(nn), FadeOut(B), VGroup(stars["cat"], names["cat"]).animate.shift(LEFT * 5.4 + UP * 1.4), VGroup(stars["ferret"], names["ferret"]).animate.move_to([4.6, -2.4, 0]), sky.to("dust", .22), run_time=1.6)
        self.until(T["c4"] + 1.0); r = Circle(.18, color=GOLD, stroke_width=3).move_to(stars["ferret"]); self.play(r.animate.scale(6).set_stroke(opacity=0), run_time=1.4)

        # ---- perplexity as a number of dots
        self.until(T["d1"] - .4); self.play(*[FadeOut(o) for o in (stars["cat"], stars["ferret"], names["cat"], names["ferret"], ill)], sky.to("level", .0), run_time=.5); src = cite("Bengio et al. 2003, Table 1: Brown corpus, test text")
        hd = label("perplexity: how many equally likely words?", 0, 3.0, 32, INK); self.until(T["d2"]); self.play(FadeIn(hd), FadeIn(src), run_time=.5)
        eg = VGroup(*[VGroup(*[Dot([cx + (j % 3 - (min(n, 3) - 1) / 2) * .42, .55 - (j // 3) * .42 - (.21 if n == 1 else 0), 0], .12, color=INK) for j in range(n)], label(str(n), cx, -.85, 46, INK, "BOLD"), label(s, cx, -1.45, 25, DIM)) for n, cx, s in ((1, -2.4, "certain"), (6, 2.4, "a fair die"))])
        for g, t in zip(eg, (1.3, 2.4)): self.until(T["d2"] + t); self.play(FadeIn(g, shift=UP * .15), run_time=.4)
        self.until(T["d3"] + .8); self.play(FadeOut(eg), run_time=.4)
        def field(n, cx): return VGroup(*[Dot([cx + (k % 24 - 11.5) * .205, 1.55 - (k // 24) * .235, 0], .062, color=INK) for k in range(n)])
        for (n, cx, a, b, t0, t1) in ((312, -3.4, "best counting model", "sorts words into 500 groups", T["d3"] + 1.3, T["d3"] + 5.6), (276, 3.4, "neural network", "a place for every word", T["d4"] - .1, T["d4"] + .7)):
            self.until(t0); g = field(n, cx); cap = label(a, cx, 2.15, 28, INK); self.play(FadeIn(cap), LaggedStart(*[FadeIn(d, scale=.2) for d in g], lag_ratio=.004), run_time=.8 if n == 276 else 1.8)
            if n == 312: self.until(T["d3"] + 3.2)
            s = label(b, cx, -2.05, 23, DIM); self.play(FadeIn(s), run_time=.2); self.until(t1); num = label(str(n), cx, -3.0, 62, GOLD if n == 276 else INK, "BOLD"); self.play(FadeIn(num, scale=1.2), run_time=.4)
        self.until(T["d5"]); low = label("lower is better", 0, -3.0, 25, DIM); self.play(FadeIn(low), run_time=.4)
        self.until(T["d6"]); miss = VGroup(*[Circle(.062, color=DIM, stroke_width=1.4).move_to([3.4 + (k % 24 - 11.5) * .205, 1.55 - (k // 24) * .235, 0]) for k in range(276, 312)]); self.play(FadeIn(miss), run_time=.7)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], run_time=.5); print("animations:", self.renderer.num_plays)
