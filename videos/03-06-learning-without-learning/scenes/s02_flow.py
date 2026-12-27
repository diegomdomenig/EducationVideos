"""3.6, scene 2: training sends blame down and nudges the weights; reading only sends something up. What changes is what flows."""
from kit import *

T = dict(a1=0.6, b1=12.5, c1=21.2, d1=34.4)
END = 41.7
MUSIC = [(0, .5), (12, .3), (20, .7), (36, .5), (46, .3)]


class Flow(S):
    T, sid = T, "s02_flow"
    def construct(self):
        # ---- training: up, pay, down, nudge
        ys = [-1.75 + .92 * k for k in range(5)]; W = [Wall(0, y, 6.6, .74, .1235, 10 + k, .8) for k, y in enumerate(ys)]; F = VGroup(*[RoundedRectangle(width=6.95, height=.84, corner_radius=.1, stroke_color="#7C8496", stroke_width=2.6).move_to([0, y, 0]) for y in ys]); Tk = tokens("the cup was".split(), -3.05, 32); self.play(*[FadeIn(w) for w in W], FadeIn(F), FadeIn(Tk), run_time=.5)
        ill = tag(); self.add(ill); a = left_of("training", -6.55, 2.9, 36, GOLD); self.on("a1", "trains", d=-.2); self.play(FadeIn(a), run_time=.3)
        def up(t): b = Rectangle(width=6.9, height=.5, stroke_width=0, fill_color=WARM, fill_opacity=.5).move_to([0, -2.4, 0]).set_z_index(3); return Succession(FadeIn(b, run_time=.1), b.animate(run_time=t, rate_func=linear).move_to([0, 2.5, 0]), FadeOut(b, run_time=.12)), b
        self.on("a1", "guesses", d=-.7); an, b = up(.8); self.play(an); self.remove(b); g = token("empty", 0, 2.85, 32, WRONG); self.play(FadeIn(g, shift=UP * .2), run_time=.25)
        self.on("a1", "surprise", d=-.35); br = VGroup(*[Rectangle(width=.62, height=.24, stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([1.65 + .0 * k, 2.52 + .28 * k, 0]) for k in range(4)]); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .5) for q in br], lag_ratio=.2), run_time=.5)
        self.on("a1", "blame", d=-.2); ar = [arrow(A(x, 2.35), A(x, -2.25), INK, 6, .3) for x in (-2.6, -1.3, 0, 1.3, 2.6)]; self.play(LaggedStart(*[GrowFromPoint(q.set_z_index(3), A(q.get_center()[0], 2.35)) for q in ar], lag_ratio=.08), run_time=.8)
        self.on("a1", "nudge", d=-.7); self.play(*[w.to("nudge", 1) for w in W[::-1]], F.animate(rate_func=there_and_back).set_stroke(GOLD), run_time=.8); self.play(*[FadeOut(q) for q in ar], run_time=.3)
        # ---- using it: only up
        self.until(self.T["b1"] - .1); a2 = left_of("your prompt", -6.55, 2.9, 36, GOLD); self.play(FadeOut(a), FadeIn(a2), FadeOut(g), FadeOut(br), run_time=.35); an, b = up(1.0); self.on("b1", "first", d=-.5); self.play(an); self.remove(b); g2 = token("full", 0, 2.85, 32, GOLD); self.play(FadeIn(g2, shift=UP * .2), run_time=.25)
        st = [arrow(A(x, 2.35), A(x, 1.72), INK, 6, .26).set_z_index(3) for x in (-2.6, -1.3, 1.3, 2.6)]; self.play(*[GrowFromPoint(q, A(q.get_center()[0], 2.35)) for q in st], run_time=.3); self.play(*[FadeOut(q, scale=.3) for q in st], run_time=.35)
        self.on("b1", "every", d=-.2); W2 = [Wall(0, y, 6.6, .74, .1235, 10 + k, 0., 1.) for k, y in enumerate(ys)]; self.add(*W2); lb, lf = label("before", -3.5, -3.1, 30, SOFT), label("after", 3.5, -3.1, 30, SOFT)
        self.play(FadeOut(Tk), FadeOut(g2), FadeOut(a2), FadeOut(F), *[w.animate.stretch_to_fit_width(6.2).move_to([-3.5, y, 0]) for w, y in zip(W, ys)], *[w.animate.stretch_to_fit_width(6.2).move_to([3.5, y, 0]) for w, y in zip(W2, ys)], *[w.to("level", .8) for w in W2], FadeIn(lb), FadeIn(lf), run_time=.8)
        self.on("b1", "wont", d=-.2)
        self.play(*[w.animate.move_to([0, y, 0]) for w, y in zip(W, ys)], *[w.animate.move_to([0, y, 0]) for w, y in zip(W2, ys)], FadeOut(lb), FadeOut(lf), run_time=.8); C = counter(0, -3.1, 40); self.play(FadeIn(C, scale=1.15), run_time=.3); self.wait(.2); self.play(pop(C, 1.1), run_time=.5)
        # ---- what flows
        self.until(self.T["c1"] - .1); m = M.Machine(cam=M.floor(1) + 1.55, foot=-9, top=99, water=0.); self.add(m); self.play(*[FadeOut(w) for w in (*W, *W2, ill)], C.animate.scale(27 / 40).move_to([4.95, 3.42, 0]), run_time=.5)
        self.on("c1", "river", d=-.5); self.play(m.to("water", 1), run_time=1.0); self.on("c1", "block", d=-.3); self.play(m.to("att1", 1), run_time=.3); self.play(*[m.to(f"a{k}", 1) for k in range(13)], run_time=1.0)
        self.on("c1", "notes", d=-.3); hy = m.at(0, M.floor(1) + M.G0 + .30)[1]; note = VGroup(*[VGroup(RoundedRectangle(width=.15, height=.42, corner_radius=.03, stroke_width=0, fill_color="#2CC4B6", fill_opacity=1), RoundedRectangle(width=.19, height=.19, corner_radius=.03, stroke_width=0, fill_color=VIOLET, fill_opacity=1).move_to([.20, -.11, 0])).move_to([m.at(x, 0)[0] + .33, hy + .05, 0]) for x in M.XS]).set_z_index(3); self.play(LaggedStart(*[FadeIn(n, scale=1.6) for n in note], lag_ratio=.06), run_time=1.1)
        self.on("c1", "fresh", d=-.4); self.play(m.to("bright", .7), *[pop(n, 1.35) for n in note], run_time=.7); self.on("c1", "activations", d=-.3); ac = plate("activations", 0, -3.1, 42, GOLD); self.play(FadeIn(ac, scale=1.1), run_time=.35)
        # ---- somewhere in there
        self.until(self.T["d1"] - .1); self.play(FadeOut(ac), *[m.to(f"r{k}", .28) for k in range(12)], *[m.to(f"a{k}", .12) for k in range(12)], run_time=.6); x12 = m.at(M.XS[12], 0)[0]
        self.on("d1", "examples", d=-.4); ex = VGroup(*[plate(f"example {k + 1}", -4.6 + 2.9 * k, -3.2, 26, GOLD) for k in range(3)]); self.play(FadeIn(ex, shift=UP * .2), *[note[k].animate.set_opacity(1) for k in range(12)], run_time=.4)
        q = VGroup(Circle(.36, stroke_color=GOLD, stroke_width=4, fill_color="#0E1017", fill_opacity=1), label("?", 0, -.17, 44, GOLD, "BOLD")).move_to([-4.6, -2.6, 0]).set_z_index(7); self.play(FadeIn(q), run_time=.2); self.play(q.animate(path_arc=-.5).move_to([x12, hy, 0]), m.to("a12", 1), run_time=self.left("d1", "river", d=.1, least=.8)); self.play(q.animate.move_to([x12, 4.6, 0]), m.to("cam", M.floor(1) + 4.4), FadeOut(note), FadeOut(ex), run_time=self.left("d1", "off", d=.5, least=1.2), rate_func=rate_functions.ease_in_sine); self.close(END)
