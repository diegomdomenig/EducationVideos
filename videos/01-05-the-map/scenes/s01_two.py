"""1.5, scene 1: two machines, one question. Both answers are real."""
from kit import *

T = dict(a1=0.6, a2=2.8, a3=7.2, a4=14.8, b1=19.9, b2=23.2, b3=29.1, c1=33.2, c2=38.6, d1=43.9, d2=46.1, e1=58.2, e2=64.7, e3=70.0)
END = 74.1
MUSIC = [(0, .4), (8, .6), (18, .5), (30, .4), (36, .5), (48, .7), (56, .6), (62, .5)]
ROLLS = ["This is a question you'd like answered …", "Or days ago do you remember saying …", "The moon seems to have stayed on for …", "Th. I'm going to need to be around …", "30 years? And of course on those …", "Then many years ago, they will land …"]


class Two(TimedScene):
    def construct(self):
        z = 1.55; W1, W2 = Wheel(self, -3.4, -.35, 1.12), Wheel(self, 3.4, -.35, 1.12); [W.scale(z, about_point=W.rim.get_center()) for W in (W1, W2)]
        self.add(W1, W2); self.play(FadeIn(W1), FadeIn(W2), run_time=.4)
        self.until(T["a2"] + .25)
        for k, dt in enumerate((.25, 1.35, 2.35)): self.until(T["a2"] + dt); self.play(*[W.steps[k].animate(rate_func=there_and_back).scale(1.18) for W in (W1, W2)], run_time=.6)
        n1, n2 = label("GPT-2 small, 2019", -3.4, 2.45, 30), label("GPT-6.3 Astra, December 2026", 3.4, 2.45, 30); self.until(T["a3"] + .3); self.play(FadeIn(n1, shift=UP * .1), run_time=.4); self.until(T["a3"] + 3.2); self.play(FadeIn(n2, shift=UP * .1), run_time=.4)
        q = strip(QUESTION.split(), 0, 3.45, 22, .09, .52, center=True); self.until(T["a4"] + .5); self.play(*[W.animate.scale(1 / z).move_to([x, .72 + (W.get_center()[1] + .35) / z, 0]) for W, x in ((W1, -3.4), (W2, 3.4))], *[n.animate.scale(26 / 30).shift(DOWN * .12) for n in (n1, n2)], run_time=1.0); self.until(T["a4"] + 1.9); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .2) for t in q], lag_ratio=.5), run_time=2.9)
        # ---- GPT-2
        c1 = card(6.3, 2.85, -3.4, -2.02); self.until(T["b1"]); veil = lambda x: Rectangle(width=6.75, height=6.6, stroke_width=0, fill_color="#12151D", fill_opacity=.74).move_to([x, -.35, 0]).set_z_index(3); v2, v1 = veil(3.4), veil(-3.4); self.play(FadeIn(c1), FadeIn(v2), run_time=.4)
        p = passage(OLD, -6.25, -1.12, 5.75, 25, .50); k = len(p) - 10; reveal(self, p, spoken("s01_two", T, ["b2"], k) + list(np.linspace(T["b3"] + .5, T["b3"] + 3.2, 10))); self.add(p)
        # ---- always the top word, then six rolls
        self.until(T["c1"] + .4); p.clear_updaters(); t1 = label("always the top word", -3.4, -3.28, 21, DIM); self.play(p[k:].animate.set_opacity(.45), FadeIn(t1), run_time=.5)
        rows = VGroup(*[VGroup(glow_dot([.75, -.95 - .46 * k, 0], .075, GOLD), typed([s], 1.05, -1.04 - .46 * k, 22)[0]) for k, s in enumerate(ROLLS)]); self.until(T["c2"] + .5); rows.set_z_index(4); self.play(LaggedStart(*[AnimationGroup(FadeIn(r[0], shift=DOWN * .8), FadeIn(r[1])) for r in rows], lag_ratio=.55), run_time=2.6)
        # ---- today's model
        c2 = card(6.3, 2.85, 3.4, -2.02); self.until(T["d1"] - .2); self.play(FadeOut(rows), FadeOut(v2), FadeIn(v1), run_time=.4); self.play(FadeIn(c2), run_time=.3)
        g = passage(NEW, .55, -1.12, 5.75, 25, .50, gold=("20,978",)); reveal(self, g, spoken("s01_two", T, ["d2"], len(g))); self.add(g); t2 = label("asked 26 December 2026, with a clock as its tool", 3.4, -3.28, 19, DIM); self.until(T["d2"] + 2.0); self.play(FadeIn(t2), run_time=.4)
        # ---- title
        self.until(T["e1"] - .1); g.clear_updaters(); self.play(FadeOut(v1), run_time=.4); self.play(*[W.rim.animate(rate_func=there_and_back).set_stroke(GOLD, 7) for W in (W1, W2)], run_time=1.2)
        qm = label("?", 0, .55, 90, GOLD); self.until(T["e1"] + 1.9); self.play(FadeIn(qm, scale=1.3), run_time=.4); self.until(T["e2"] - 2.7)
        out(self, t=.4); ti, su = label("Where Are We Now?", 0, .1, 66), label("a map of the field, December 2026", 0, -.8, 28, DIM); self.play(FadeIn(ti), FadeIn(su), run_time=.5); self.until(T["e2"] - .3); self.play(FadeOut(ti), FadeOut(su), run_time=.35)
        u = 1.0; W = Wheel(self, 0, 0, .36 * u, True); R = [ring(k, 0, 0, u) for k in range(4)]; self.add(W); self.play(FadeIn(W), run_time=.3)
        L = [label(s, 4.0, [2.35, 1.1, -.15, -1.4][3 - k], 32) for k, s in enumerate(STAGES)]
        def lead(k): a = [-.12, .05, .2, .45][k]; r = RINGS[k][1] - .15; p = A(r * np.cos(a), r * np.sin(a)); y = L[k].get_center()[1]; L[k].shift(RIGHT * (4.3 - L[k].get_left()[0])); return VGroup(Line(A(4.15, y), p, stroke_width=2, color=DIM), Dot(p, .045, color=INK))
        ls = [lead(k) for k in range(4)]; self.until(T["e2"] + .7); self.play(LaggedStart(*[AnimationGroup(FadeIn(R[k], scale=.92), FadeIn(ls[k]), FadeIn(L[k])) for k in range(4)], lag_ratio=.45), run_time=2.2)
        self.until(END - .5); out(self, t=.5); print("animations:", self.renderer.num_plays)
