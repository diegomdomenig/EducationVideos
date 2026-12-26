"""1.6, scene 1: the famous sum, and the page it comes from. Star positions are invented."""
from kit import *

T = dict(a1=0.5, a2=3.8, a3=9.2, b1=15.4, b2=23.5)
END = 33.1
MUSIC = [(0, .5), (5, .7), (13, .4), (22, .3), (30, .6), (36, .7)]


class Sum(Spoken):
    NO, TT = "s01", T
    def construct(self):
        sky = Sky(self, {"man": M, "woman": M + STEP, "king": K, "queen": Q}); self.add(sky); N = {"man": sky.called("man", dy=-.68), "woman": sky.called("woman"), "king": sky.called("king", dy=-.68), "queen": sky.called("queen", .85, -.11)}; self.add(*N.values()); note = corner("as it's usually drawn: illustration")
        self.play(sky.level(1), *show(*N.values()), FadeIn(note), run_time=.5)
        s = STEP / np.linalg.norm(STEP); a = arr(M + .22 * s, M + STEP - .22 * s, GOLD, 8, .32); self.on("a2", "arrow"); self.play(GrowArrow(a), run_time=1.2)
        self.on("a2", "carry"); b = a.copy(); self.play(b.animate(rate_func=smooth, path_arc=-.5).shift(K - M), a.animate.set_opacity(.35), run_time=1.3); self.on("a2", "follow"); r = ring(K + STEP); dot = Dot(K, .09, color=GOLD); self.play(MoveAlongPath(dot, Line(K, K + STEP)), run_time=.8); self.play(FadeOut(dot, run_time=.15), FadeIn(r, scale=.3), run_time=.4)
        self.on("a3", "queen"); self.play(*sky.gold(1, "queen"), run_time=.4); g = Circle(.2, color=GOLD, stroke_width=4).move_to(Q); self.play(g.animate.scale(6).set_stroke(opacity=0), run_time=1.2); self.remove(g)

        # ---- the page
        self.until(T["b1"] - .15); pg = sheet(9.4, 6.5).move_to([-.4, .1, 0]); x = -.4; R = VGroup(ink("Linguistic Regularities in Continuous Space", x, 2.55, 30, "SEMIBOLD"), ink("Word Representations", x, 2.08, 30, "SEMIBOLD"), ink("Tomas Mikolov    Wen-tau Yih    Geoffrey Zweig", x, 1.45, 23), ink("Microsoft Research", x, 1.05, 20, col=GREY), ink_lines(7.8, 4).move_to([x, .45, 0]), ink("“King - Man + Woman” results in a vector", x, -.62, 31, "SEMIBOLD"), ink("very close to “Queen.”", x, -1.2, 31, "SEMIBOLD"), ink_lines(7.8, 6).move_to([x, -2.25, 0]))
        P = VGroup(pg, R); src = cite("Mikolov, Yih & Zweig 2013, p. 746, redrawn"); self.play(FadeIn(P, shift=UP * .5), sky.level(.3), *sky.light(0, *sky.s), *show(*N.values(), v=0), *[FadeOut(o) for o in (a, b, r, note)], FadeIn(src), run_time=.7)
        self.on("b1", "Micheloff"); h = highlight(R[2], opacity=.55); self.add(pg, h, R); self.play(swipe(h), run_time=.8); self.on("b1", "here", d=.1); h1, h2 = highlight(R[5]), highlight(R[6]); self.add(pg, h, h1, R); self.play(swipe(h1), run_time=.8); self.add(pg, h, h1, h2, R); self.play(swipe(h2), run_time=.5)
        G = VGroup(pg, h, h1, h2, R); self.on("b2", "true"); self.play(G.animate.shift(LEFT * 1.15), run_time=.6); C = VGroup(*[VGroup(pen_circle([5.15, 2 - 2 * k, 0], .55, .55), label(str(k + 1), 5.15, 1.82 - 2 * k, 52, WRONG, "BOLD")) for k in range(3)])
        self.on("b2", "three"); [self.play(Create(c[0]), FadeIn(c[1]), run_time=.45) for c in C]
        self.until(END - 3.2); self.play(*[FadeOut(o) for o in (G, C, src)], sky.level(0), run_time=.4); self.remove(sky, *N.values()); t = words("How to Read a Paper", 74, INK, "SEMIBOLD").move_to([0, .3, 0]); s = words("Is king − man + woman really queen?", 30, GOLD).move_to([0, -.75, 0]); self.play(FadeIn(t, shift=UP * .15), run_time=.5); self.play(FadeIn(s), run_time=.3)
        self.until(END - .4); self.play(FadeOut(t), FadeOut(s), run_time=.4); print("animations:", self.renderer.num_plays)
