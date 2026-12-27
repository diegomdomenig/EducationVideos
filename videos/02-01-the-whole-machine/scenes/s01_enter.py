"""2.1, scene 1: press enter, and the answer appears above the last word. The bars are GPT-2 small's own."""
from kit import *

T = dict(a1=0.6, a2=4.2, a3=7.4, b1=17.5, b2=21.0, b3=23.5, b4=30.7, c1=35.3, c2=42.5)
END = 50.3
MUSIC = [(0, .35), (12, .6), (20, .4), (32, .55), (40, .7), (48, .6)]


class Enter(VoiceScene):
    T, sid = T, "s01_enter"
    def construct(self):
        L = typed(["She poured water from the bottle", "into the cup until the cup was"], -5.9, 2.35, 46, .92); hole = tile("", 0, 0, INK, 46, .8, 1.7).move_to([L[1].get_right()[0] + 1.12, 1.56, 0]); cur = Line([0, -.24, 0], [0, .24, 0], color=GOLD, stroke_width=5).move_to([hole.get_left()[0] + .32, 1.56, 0])
        blink = ValueTracker(1); cur.add_updater(lambda c: c.set_stroke(opacity=1 if int(self.renderer.time * 2.2) % 2 == 0 else .15)); self.play(FadeIn(L[0]), run_time=.35); self.play(FadeIn(L[1]), FadeIn(hole), FadeIn(cur), run_time=.4)
        self.on("a2", "stop"); key = VGroup(RoundedRectangle(width=2.3, height=.86, corner_radius=.14, stroke_color=INK, stroke_width=2.4, fill_color="#262B3A", fill_opacity=1), label("enter", -.32, -.1, 28), polyline([[.84, .16], [.84, -.06], [.54, -.06]], INK, 3), Triangle(stroke_width=0, fill_color=INK, fill_opacity=1).scale(.08).rotate(PI / 2).move_to([.52, -.06, 0])).move_to([4.9, -.1, 0]); self.play(FadeIn(key, shift=UP * .1), run_time=.35)
        self.until(self.t("a2", "enter") + .1); self.play(key.animate(rate_func=there_and_back).scale(.9).set_stroke(GOLD), run_time=.35)
        C = chart(TOP5, -1.9, -2.55, 2.5, 1.85, 1.05, 29, 26); rest = [(1 + k / 6) ** -1.1 * .0205 for k in range(46)]; R = VGroup(*[Rectangle(width=.05, height=2.5 / .1184 * p, stroke_width=0, fill_color=INK, fill_opacity=.75).move_to([2.95 + .08 * k, -2.55 + 1.25 / .1184 * p, 0]) for k, p in enumerate(rest)]); src = tag("GPT-2 small, 2019")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in (*C[0], *R)], lag_ratio=.02), FadeIn(C[1]), FadeIn(src), FadeOut(key), run_time=.7); self.play(FadeIn(C[2]), run_time=.25)
        self.on("a3", "full"); self.play(C[0][0].animate.set_fill(GOLD), C[1][0].animate.set_color(GOLD), run_time=.3); self.on("a3", "empty"); self.play(C[0][1].animate.set_fill(GOLD), C[1][1].animate.set_color(GOLD), run_time=.3); self.on("a3", "rest"); self.play(*[C[0][k].animate.set_fill(INK) for k in (0, 1)], *[C[1][k].animate.set_color(INK) for k in (0, 1)], Indicate(R, 1.05, INK), run_time=.8)
        # ---- the sentence sinks to the ground, the bars rise to the top right, and there's nothing in between
        self.until(T["b1"] - .15); S = row(); cur.clear_updaters(); small = chart(TOP5, 3.75, 1.75, 1.35, 1.27, .72, 19, 20)
        self.play(FadeOut(L, shift=DOWN * 1.2), FadeOut(hole, shift=DOWN * 1.2), FadeOut(cur), FadeOut(R), FadeIn(S, shift=DOWN * .8), *[ReplacementTransform(a, b) for a, b in zip(C, small)], run_time=1.1)
        self.on("b2", "out"); th = VGroup(*[Line([XS[12], GROUND + .3, 0], [XS[12], 1.05, 0], color=GOLD, stroke_width=w, stroke_opacity=o) for w, o in ((14, .10), (3, 1))]); self.play(Create(th), run_time=1.1); u = Line([small[0].get_left()[0] - .1, 1.12, 0], [XS[12] + .55, 1.12, 0], color=GOLD, stroke_width=3); self.play(Create(u), run_time=.4)
        self.on("b3", "was"); self.play(S[12].animate(rate_func=there_and_back).scale(1.25), run_time=.8); self.on("b3", "water"); self.play(*gild([S[k] for k in (2, 5, 8, 11)], rate_func=there_and_back), run_time=1.3)
        self.on("b4", "matters"); self.play(LaggedStart(*[Succession(ShowPassingFlash(ArcBetweenPoints([XS[k], GROUND + .32, 0], [XS[12], GROUND + 1.0 + .16 * (12 - k), 0], angle=-1.0, color=GOLD, stroke_width=4), time_width=.6)) for k in (2, 5, 8, 11)], lag_ratio=.15), run_time=2.0)
        # ---- title, in the dark between question and answer
        self.until(T["c1"] - .25); t = words("The Whole Machine", 66, INK, "SEMIBOLD").move_to([-.9, -.12, 0]); s = words("in under ten minutes", 28, GOLD).move_to([-.9, -.98, 0]); self.play(FadeOut(u), FadeOut(src), FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.3)
        self.on("c2", "through"); self.play(FadeOut(t), FadeOut(s), run_time=.4); ghost = VGroup(*[VGroup(RoundedRectangle(width=12.5, height=.78, corner_radius=.1, stroke_color="#59617A", stroke_width=2, fill_color="#1B1F2B", fill_opacity=.6), Line([-6.25, .06, 0], [6.25, .06, 0], color="#3A4154", stroke_width=2)).move_to([.2, GROUND + .85 + .94 * k, 0]) for k in range(3)]); up = VGroup(*[Line([x, GROUND + .3, 0], [x, .72, 0], color="#59617A", stroke_width=2.4) for x in XS[:12]]); self.bring_to_back(ghost); self.play(LaggedStart(*[FadeIn(g, shift=UP * .15) for g in ghost], lag_ratio=.4), run_time=1.0); self.play(LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(INK, 4), time_width=.6) for l in up], lag_ratio=.05), run_time=1.6)
        self.until(END - 1.0); self.play(FadeOut(small, shift=UP * .6), FadeOut(th, shift=UP * .6), FadeOut(ghost), run_time=.6); self.until(END - .1); print("animations:", self.renderer.num_plays)
