"""1.1, scene 6: the players are scored on pages none of them has read. All numbers are ours."""
from kit import *

T = dict(a1=0.5, b1=4.4, b2=12.5, b3=19.5)
END = 23.6
MUSIC = [(0, .5), (6, .5), (14, .7), (24, .5)]
R = LET["scores"]; P = [("none", LET["blind"]), *[(str(k), R[k]["new_text"]) for k in (0, 1, 2, 3, 5)]]


class Score(Voice):
    SID, T = "s06", T

    def construct(self):
        # ---- the held-back pages are opened
        s = "FOLLOWED BY MR BRUFF AND BETTEREDGE I WENT BACK TO MR BLAKES"; YT = .75; r1 = tiles(s[:20], YT, .56, .62); body = Rectangle(width=11.2, height=1.15, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([-6.5, YT, 0], aligned_edge=LEFT); last = Rectangle(width=1.45, height=1.15, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([6.5, YT, 0], aligned_edge=RIGHT); lk = lock([last.get_x(), YT - .04, 0], .32, BG); nb = words("The Moonstone", 36, "#2C3140", "SEMIBOLD").move_to(body)
        ring = RoundedRectangle(width=13, height=1.15, corner_radius=.14, stroke_color=GOLD, stroke_width=2.4, fill_color=GOLD, fill_opacity=.08).move_to([0, YT, 0]); lb = words("the pages we held back", 36, GOLD, "SEMIBOLD").move_to([0, YT + 1.15, 0]); note = ours("ours: average over 102,829 unseen letters")
        Y, H, X = -2.55, .74, [-5.2 + 2.08 * i for i in range(6)]; base = Line([-6.3, Y, 0], [6.3, Y, 0], color=SLATE, stroke_width=1.6); chips = VGroup(*[VGroup(RoundedRectangle(width=1.3 if n == "none" else .7, height=.54, corner_radius=.11, stroke_color=GOLD, stroke_width=2, fill_color=NIGHT, fill_opacity=1), words({"none": "blind"}.get(n, n), 32, GOLD, "SEMIBOLD")).move_to([x, Y - .42, 0]) for (n, _), x in zip(P, X)]); mm = words("letters of memory", 28, DIM).move_to([0, Y - .92, 0])
        self.play(FadeIn(body), FadeIn(last), FadeIn(lk), FadeIn(nb), Create(base), LaggedStart(*[FadeIn(c, scale=.7) for c in chips], lag_ratio=.1), FadeIn(mm), run_time=.6)
        self.until(T["a1"] + 1.0); self.play(gone(VGroup(body, nb, lk)), ReplacementTransform(last, ring), come(r1), come(lb), run_time=.9); self.play(*wave(r1, 1.6, .25), FadeOut(ring), run_time=1.6)
        # ---- blind: one of 27, then every memory
        self.until(T["b1"] - .2); st, val = [], []; self.play(FadeOut(r1), FadeOut(lb), FadeIn(note), run_time=.3); xs = [-6.37 + .49 * k for k in range(27)]; ub, uh = -1.35, 3.1
        U = VGroup(*[Rectangle(width=.36, height=uh, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, ub, 0], aligned_edge=DOWN) for x in xs]); lt = VGroup(*[glyph(c, [x, ub - .35, 0], 32, "#A4ACBE") for c, x in zip(AZ, xs)]); ln = Line([xs[0] - .3, ub - .02, 0], [xs[-1] + .3, ub - .02, 0], color=SLATE, stroke_width=1.6)
        self.play(FadeIn(lt), Create(ln), run_time=.5); self.on("b1", "choosing", d=-.4); self.play(LaggedStart(*[GrowFromEdge(u, DOWN) for u in U], lag_ratio=.05), run_time=1.5); l27 = words("27 choices", 84, INK, "SEMIBOLD").move_to([0, 2.7, 0]); self.on("b1", "twenty-seven"); self.play(FadeIn(l27, scale=1.15), run_time=.4)
        self.on("b1", "and", 1, -.55); self.play(FadeOut(lt), VGroup(U, ln).animate.scale(.62).stretch(.45, 1).move_to([1.1, 2.35, 0]), l27.animate.scale(.5).move_to([1.1, 3.4, 0]), run_time=.6)
        def show(i, rt):
            v = P[i][1]; b = bricks(v, X[i], Y + .02, 1.05, h=H * .9); w = words(f"{v:.2f}", 34, INK, "SEMIBOLD").move_to([X[i], Y + v * H * .9 + .32, 0]); self.play(drop(b, rt), FadeIn(w), run_time=rt); st.append(b); val.append(w)
        self.on("b1", "four", d=-.4); show(0, 1.0); t0 = self.t("b1", "each", 0, .1)
        for i in range(1, 5): self.until(t0 + .5 * (i - 1)); show(i, .45)
        self.on("b2", "one", d=-.35); show(5, .6); self.play(val[5].animate.set_color(GOLD).scale(1.3), run_time=.3)
        # ---- bits back into choices
        self.on("b2", "hesitating", d=-.5); eff = 2 ** P[5][1]; xk = [-4.9, -2.65, -.4, 1.85]; go = []
        for k in range(27):
            if k < 4: f = min(1, eff - k); go.append(U[k].animate.become(Rectangle(width=1.9 * f, height=2.9, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([xk[k] - .95 + .95 * f, -1.7, 0], aligned_edge=DOWN)))
            else: go.append(U[k].animate.stretch(.01, 1, about_edge=DOWN).set_opacity(0))
        self.play(*go, FadeOut(ln), FadeOut(base), gone(l27, .3), *[gone(q, .4) for q in (*st[:5], *val[:5], *chips[:5], mm)], run_time=1.2); l3 = words(f"{eff:.1f} choices", 72, INK, "SEMIBOLD").move_to([-1.95, -2.45, 0]); self.play(FadeIn(l3), run_time=.4); self.play(LaggedStart(*[U[k].animate(rate_func=there_and_back).shift(UP * .16) for k in range(4)], lag_ratio=.3), run_time=1.4)
        self.on("b3", "perplexity", d=-.15); pp = words(f"perplexity {eff:.1f}", 92, GOLD, "SEMIBOLD").move_to([-1.95, 2.35, 0]); self.play(FadeIn(pp, shift=UP * .12), run_time=.45)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
