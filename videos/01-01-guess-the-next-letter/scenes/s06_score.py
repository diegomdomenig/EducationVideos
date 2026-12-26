"""1.1, scene 6: the players are scored on pages none of them has read. All numbers are ours."""
from kit import *

T = dict(a1=0.7, b1=7.4, b2=13.4, b3=16.2, c1=18.6, c2=21.5, d1=25.4, d2=33.2)
END = 37.4
MUSIC = [(0, .4), (7, .3), (14, .7), (22, .4), (38, .5)]
R = LET["scores"]; P = [("none", LET["blind"], "YJXPVLVUCOXF JGHRQ"), ("0", R[0]["new_text"], "AETEAH SOTW V SWN"), ("1", R[1]["new_text"], "WATTHEDAKNGENTAL"), ("2", R[2]["new_text"], "TROOKE THELY HADIN"), ("3", R[3]["new_text"], "SUDDENTER LUXURY"), ("5", R[5]["new_text"], "ME THAT MR FRANKLIN")]


class Score(TimedScene):
    def construct(self):
        # ---- the hidden pages are opened
        rng = np.random.default_rng(8); s = "FOLLOWED BY MR BRUFF AND BETTEREDGE I WENT BACK TO MR BLAKES"; YT = .75; r1 = tiles(s[:20], YT, .56, .62); lock_ = VGroup(RoundedRectangle(width=13, height=1.15, corner_radius=.14, stroke_color=GOLD, stroke_width=2.4, fill_color=GOLD, fill_opacity=.08).move_to([0, YT, 0])); lb = words("the hidden pages", 34, GOLD, "SEMIBOLD").move_to([0, YT + 1.1, 0])
        from s04_novel import lock
        body = Rectangle(width=11.2, height=1.15, stroke_width=0, fill_color=INK, fill_opacity=.92).move_to([-6.5, YT, 0], aligned_edge=LEFT); last = Rectangle(width=1.45, height=1.15, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([6.5, YT, 0], aligned_edge=RIGHT); lk = lock([last.get_x(), YT - .04, 0], .32, BG); nb = words("The Moonstone", 34, "#2C3140", "SEMIBOLD").move_to(body)
        note = ours("ours: average over 102,829 unseen letters")
        Y, H, X = -2.55, .74, [-5.2 + 2.08 * i for i in range(6)]; base = Line([-6.3, Y, 0], [6.3, Y, 0], color=SLATE, stroke_width=1.6); chips = VGroup(*[VGroup(RoundedRectangle(width=1.3 if n == "none" else .7, height=.54, corner_radius=.11, stroke_color=GOLD, stroke_width=2, fill_color=NIGHT, fill_opacity=1), words(n, 24, GOLD, "SEMIBOLD")).move_to([x, Y - .42, 0]) for (n, _, _), x in zip(P, X)]); mm = words("memory", 20, DIM).move_to([0, Y - .9, 0])
        self.play(FadeIn(body), FadeIn(last), FadeIn(lk), FadeIn(nb), Create(base), run_time=.5); self.until(T["a1"] + .7); self.play(LaggedStart(*[FadeIn(c, scale=.7) for c in chips], lag_ratio=.1), FadeIn(mm), run_time=1.0)
        self.until(T["a1"] + 2.4); self.play(gone(VGroup(body, nb, lk)), ReplacementTransform(last, lock_[0]), come(r1), come(lb), run_time=1.0)
        self.until(T["a1"] + 3.6); self.play(*wave(r1, 1.7, .25), FadeOut(lock_), run_time=1.7)
        # quick guesses pile up as gold sparks before the averages settle
        self.until(T["b1"] - .35); self.play(FadeOut(r1), FadeOut(lb), FadeIn(note), run_time=.3); st, val = [], []
        def show(i, rt, scrap=True):
            n, v, t = P[i]; b = bricks(v, X[i], Y + .02, 1.05, h=H); w = words(f"{v:.2f}", 32, INK, "SEMIBOLD").move_to([X[i], Y + v * H + .32, 0]); t_ = typed([t], 1.0, 3.05, 32, 0, INK)[0]; a = [drop(b, rt), FadeIn(w), FadeIn(t_, rate_func=squish_rate_func(smooth, .5, 1))]
            if st: a += [gone(val[-1][1], .45)]
            self.play(*a, run_time=rt); st.append(b); val.append((w, t_))
        show(0, 1.2); self.until(T["b1"] + 2.5); one = VGroup(*[Rectangle(width=.1, height=.26, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([1.2 + k * .19, 1.75, 0]) for k in range(27)]); ev = words("27 equal chances", 24, DIM).move_to([3.65, 1.2, 0]); self.play(FadeIn(one, lag_ratio=.03), FadeIn(ev), run_time=.8)
        self.until(T["b2"] - .6); self.play(FadeOut(one), FadeOut(ev), run_time=.3)
        for i, t0 in ((1, -.25), (2, .35), (3, .95), (4, 1.5)): self.until(T["b2"] + t0); show(i, .5)
        self.until(T["b3"] - .1); show(5, .8); self.play(val[5][0].animate.set_color(GOLD).scale(1.25), run_time=.4)

        # ---- better guesser, better writer
        self.until(T["c1"] + .1); scr = VGroup(*[typed([t], 1.0, 3.3 - .46 * i, 24, 0, INK)[0].set_opacity(.35 + .13 * i) for i, (_, _, t) in enumerate(P)]); self.play(FadeOut(val[5][1]), run_time=.3); self.play(LaggedStart(*[FadeIn(x, shift=LEFT * .2) for x in scr], lag_ratio=.12), run_time=1.0)
        self.until(T["c2"] + .8); g = Arrow([.55, 3.4, 0], [.55, .85, 0], buff=0, color=GOLD, stroke_width=5, tip_length=.2); self.play(GrowArrow(g), run_time=.9); self.play(scr[5].animate.set_opacity(1).set_color(GOLD), st[5].animate(rate_func=there_and_back).shift(UP * .1), run_time=.6)

        # ---- bits back into choices
        self.until(T["d1"] - .4); self.play(*[FadeOut(m) for m in self.mobjects if m is not note], run_time=.4); b = bricks(P[5][1], -4.6, -1.9, 1.3, h=.95); w = words("1.79 bits", 32, GOLD, "SEMIBOLD").move_to([-4.6, -2.35, 0]); self.play(drop(b, .5), FadeIn(w), run_time=.6)
        N, x0, gap = 27, -2.6, .335; xs = [x0 + k * gap for k in range(N)]; U = VGroup(*[Rectangle(width=.23, height=.5, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, -1.9, 0], aligned_edge=DOWN) for x in xs]); ln = Line([x0 - .3, -1.92, 0], [xs[-1] + .3, -1.92, 0], color=SLATE, stroke_width=1.6)
        lab = words("27 equal choices", 28, DIM).move_to([1.75, -2.4, 0]); self.play(FadeIn(U, lag_ratio=.03), Create(ln), FadeIn(lab), run_time=.9)
        self.until(T["d1"] + 3.4); eff = 2 ** P[5][1]; hh = min(3.4, .5 * 27 / eff); xk = [-.9, .75, 2.4, 4.05]; go = []
        for k in range(N):
            if k < 4: f = min(1, eff - k); go.append(U[k].animate.become(Rectangle(width=1.2 * f, height=hh, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([xk[k] - .6 + .6 * f, -1.9, 0], aligned_edge=DOWN)))
            else: go.append(U[k].animate.stretch(.01, 1, about_edge=DOWN).set_opacity(0))
        l2 = words(f"like {eff:.1f} equal choices", 28, INK, "SEMIBOLD").move_to([1.75, -2.4, 0]); self.play(*go, gone(lab, .35), come(l2, .45), run_time=1.4)
        self.until(T["d2"] + 1.3); pp = words(f"perplexity: {eff:.1f}", 46, GOLD, "SEMIBOLD").move_to([1.6, 2.75, 0]); self.play(FadeIn(pp, shift=UP * .12), run_time=.5)
        self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
