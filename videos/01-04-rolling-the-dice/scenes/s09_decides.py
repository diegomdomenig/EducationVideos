"""1.4, scene 9: where the model ends and our choices begin, the sky once more, and the wheel that has not changed since 2019."""
from kit import *

T = dict(a1=0.5, a2=3.3, a3=5.8, a4=13.2, b1=16.8, b2=25.2, c1=30.6, c2=33.6, c3=44.5)
END = 51.1
MUSIC = [(0, .4), (6, .6), (14, .5), (17, .3), (25, .8), (31, .5), (40, .8), (44, .2), (47, .6), (52, .5)]


class Decides(TimedScene):
    def construct(self):
        # ---- the model | a few lines of code
        S = strip(START, 0, 2.95, 25, .10); S.shift(RIGHT * (-6.45 - S.get_left()[0])); box = RoundedRectangle(width=3.0, height=1.15, corner_radius=.22, stroke_color=INK, stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([-4.2, 1.3, 0]); bn = label("GPT-2", -4.2, 1.18, 32); a = Arrow(A(-4.2, 2.5), A(-4.2, 1.95), buff=0, stroke_width=4, tip_length=.18, color=DIM); a2 = Arrow(A(-4.2, .65), A(-4.2, .1), buff=0, stroke_width=4, tip_length=.18, color=DIM)
        self.play(FadeIn(S), FadeIn(box), FadeIn(bn), GrowArrow(a), run_time=.6); self.until(T["a1"] + 1.4); w = label("who decides?", 3.4, .2, 44); self.play(FadeIn(w), run_time=.4)
        n = 34; q = spread(); xs = [-6.1 + .115 * k for k in range(n)]; bars = posts(q[:n], xs, -2.3, 2.0 / q[0], .085); self.until(T["a2"] - .1); self.play(GrowArrow(a2), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=.02), run_time=.9); line = DashedLine(A(-.95, 3.4), A(-.95, -3.3), dash_length=.16, color=DIM, stroke_width=3); mo, us = label("the model", -4.2, -2.95, 28, DIM), label("our settings", 2.8, -3.4, 28, GOLD); self.play(FadeOut(w), Create(line), FadeIn(mo), run_time=.6)
        t = ValueTracker(1.); d, hand = dial(.95, 1.75, .78, t, 3); B = Band(1.55, x0=2.75, x1=6.45, h=.5); self.until(T["a3"] + 1.55); self.play(FadeIn(d), FadeIn(hand), run_time=.35); xc = B.x(.9); bl = Line(A(xc, 2.15), A(xc, .95), stroke_width=4, color="#FFFFFF"); self.until(T["a3"] + 2.2); self.play(FadeIn(B), FadeIn(bl, shift=DOWN * .5), run_time=.3); self.play(B.to("cut", .9), run_time=.2); b = ball(B.x(.35), 3.4, .12); self.play(FadeIn(b), run_time=.1); self.play(drop(b, B.x(.35), 3.4, 1.93), run_time=.6); self.until(T["a3"] + 5.4); self.play(FadeIn(us), run_time=.4)
        self.until(T["a4"] - .2); kinds = (("always the tallest", "… taken to the hospital"), ("roll", "… stationary and aggressive beetles"), ("cut, then roll", "… the attention of his captain")); g = VGroup()
        for k, (u, v) in enumerate(kinds): y = -.35 - .95 * k; h, r = label(u, 0, y, 23, GOLD), label(v, 0, y, 26); h.shift(RIGHT * (-.6 - h.get_left()[0])); r.shift(RIGHT * (6.55 - r.get_right()[0])); g.add(VGroup(h, r))
        self.play(LaggedStart(*[FadeIn(x, shift=RIGHT * .2) for x in g], lag_ratio=.4), t.animate(rate_func=there_and_back).set_value(2), run_time=1.9)
        # ---- the sky
        self.until(T["b1"] - .45); R = Runs(self, cam=64.5, scale=.088, river=1.1, star=1, level=0, sx=1.2); everything_out(self, t=.4); self.add(R); ill = tag(); self.play(R.to("level", 1), FadeIn(ill), run_time=.8); st = label("the most likely text", 4.0, R.y(100) - .12, 30); st = VGroup(*[st.copy().set_stroke(BG, w, .35) for w in (24, 16, 9)], st); self.until(T["b1"] + 1.0); self.play(FadeIn(st), run_time=.4); self.until(T["b1"] + 5.2); self.play(R.to("star", 1.6), run_time=.5); self.play(R.to("star", 1), run_time=.6)
        R.shower(self.real(T["b2"]) + .2, self.real(T["c1"]) - .6, 260, 9); self.until(T["b2"] + .5); pe = label("what people write", 0, -2.5, 34, GOLD); self.play(FadeIn(pe), run_time=.4); self.until(T["c1"] - .4); self.play(R.to("level", 0), FadeOut(st), FadeOut(pe), FadeOut(ill), run_time=.4); self.remove(R)
        # ---- the same wheel
        turn = ValueTracker(0); r = 1.75; steps = ("predict", "choose", "add"); th = lambda k: PI / 2 - TAU * k / 3
        def wheel(x, y=.35):
            g = VGroup(Circle(r, stroke_color="#4A5268", stroke_width=4).move_to([x, y, 0]))
            for k, s in enumerate(steps): g.add(tile(s, x + r * np.cos(th(k)), y + r * np.sin(th(k)), INK, 25, .62))
            [q.set_z_index(3) for q in g[1:]]; return g
        cx, kx, mid = ValueTracker(0), ValueTracker(1.35), A(0, .35); W1 = wheel(0).scale(1.35, about_point=mid); y1 = label("2019", 0, .2, 44).scale(1.35, about_point=mid); lite = lambda c, k=lambda: 1.: (lambda m, dt=0: m.move_to([c() + k() * r * np.cos(PI / 2 - turn.get_value()), .35 + k() * r * np.sin(PI / 2 - turn.get_value()), 0])); l1 = ball(0, .35 + r, .13).set_z_index(2); l1.add_updater(lite(cx.get_value, kx.get_value)); turn.add_updater(lambda m, dt: m.increment_value(1.9 * dt)); self.add(turn); self.play(FadeIn(W1[0]), FadeIn(l1), run_time=.3); self.play(FadeIn(W1[1:]), run_time=.3); self.bring_to_front(l1); self.until(T["c1"] + 1.4)
        self.until(T["c2"] + .2); self.play(FadeIn(y1), run_time=.4); self.until(T["c2"] + 1.6); story = label("one sentence", -3.5, -2.55, 28, DIM); self.play(VGroup(W1, y1).animate.scale(1 / 1.35, about_point=mid).shift(LEFT * 3.5), cx.animate.set_value(-3.5), kx.animate.set_value(1), run_time=.9); self.bring_to_front(l1); self.play(FadeIn(story), run_time=.3)
        self.until(T["c2"] + 4.2); W2 = wheel(3.5); y2 = label("today", 3.5, .2, 44); l2 = ball(3.5, .35 + r, .13).set_z_index(2); l2.add_updater(lite(lambda: 3.5)); self.play(FadeIn(W2), FadeIn(y2), FadeIn(l2), run_time=.6)
        code = VGroup(); x = 0
        for s in ("def", "area", "(", "r", ")", ":", "return", "3.14", "*", "r", "*", "r"): c = VGroup(RoundedRectangle(width=max(.30, .135 * len(s) + .2), height=.44, corner_radius=.08, stroke_color=DIM, stroke_width=1.5, fill_color="#1B1F2B", fill_opacity=1), Text(s, font="Menlo", font_size=17, color=INK)); c.shift(RIGHT * (x - c.get_left()[0])); x = c.get_right()[0] + .06; code.add(c)
        code.scale_to_fit_width(6.0).move_to([3.5, -2.45, 0]); self.until(T["c2"] + 6.4)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * .15) for c in code], lag_ratio=1), run_time=3.2)
        self.until(T["c3"]); qm = label("?", 0, -.05, 100, GOLD); self.play(FadeIn(qm, scale=1.2), run_time=.4); self.until(T["c3"] + 1.7); turn.clear_updaters(); l1.clear_updaters(); l2.clear_updaters(); self.remove(turn); self.play(*[FadeOut(o, shift=DOWN * .5) for o in (W1, y1, W2, y2, l1, l2, story, code, qm)], run_time=.7)
        nx, ti = label("Next", 0, .65, 27, DIM), label("Where Are We Now?", 0, -.25, 58, INK); self.play(FadeIn(nx), FadeIn(ti), run_time=.5); self.until(END - .5); self.play(FadeOut(nx), FadeOut(ti), run_time=.5); print("animations:", self.renderer.num_plays)
