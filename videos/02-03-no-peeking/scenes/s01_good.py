"""2.3, scene 1: every guess gets scored, and the loss falls off a cliff. The bars and the curve are invented; "full" at 12% is GPT-2 small's."""
from kit import *
from machine import Machine, XS

T = dict(a1=0.5, a2=6.3, a3=11.2, b1=19.9, b2=24.4, b3=30.3, b4=34.4, c1=38.9, d1=43.4, d2=51.4, e1=57.8, e2=60.9)
END = 67.4
MUSIC = [(0, .35), (12, .45), (26, .6), (33, .75), (38, .15), (45, .35), (56, .2), (62, .75), (66, .4)]


class Good(TimedScene):
    def construct(self):
        w = cues("s01", T); Z, CAM = .90, 5.60; X = [x * Z for x in XS]; sy = lambda y: (y - CAM) * Z; fl = 2.18; SY = sy(1.75)
        m = Machine(cam=CAM, zoom=Z, foot=2.05, top=7.95, fold=1., gold=0., att1=.25, mlp1=.25, water=0., shell=0.); self.add(m)
        row = VGroup(*[tile(s, x, SY, INK, 15, .46, .84) for s, x in zip(SENT, X)]); end = tile("full", X[-1] + .855, SY, INK, 15, .46, .84)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * .12) for t in [*row, end]], lag_ratio=.05), m.to("water", 1), m.to("shell", 1), run_time=.9)
        f = label("softmax( Q Kᵀ ) V", 0, 3.05, 40); self.until(w("a1", "last")); self.play(FadeIn(f, shift=DOWN * .15), m.to("att1", 1), run_time=.5)
        rng = np.random.default_rng(4); P = rng.dirichlet([1.3] * 4, 13) * .85; B = VGroup(*[posts(p, [x + .15 * (k - 1.5) for k in range(4)], fl, .80, .12) for p, x in zip(P, X)])
        self.until(T["a2"]); self.play(FadeOut(f), LaggedStart(*[LaggedStart(*[GrowFromEdge(b, DOWN) for b in g], lag_ratio=.1) for g in B], lag_ratio=.03), run_time=.8)
        self.until(w("a2", "threw")); self.play(*[g.animate.set_opacity(.10) for g in B[:-1]], *[m.to(f"r{k}", .25) for k in range(12)], m.to("gold", 1), run_time=.6)
        self.until(T["a3"]); self.play(*[g.animate.set_opacity(.95) for g in B], *[m.to(f"r{k}", 1) for k in range(12)], m.to("gold", 0), end[0].animate.set_stroke(GOLD), run_time=.6)
        ans = VGroup(*[label(s, x, 3.22, 15, GOLD) for s, x in zip(SENT[1:] + ["full"], X)]); src = [*row[1:], end]; self.until(w("a3", "know"))
        self.play(LaggedStart(*[TransformFromCopy(t[1], a, path_arc=.3) for t, a in zip(src, ans)], lag_ratio=.05), run_time=1.5)
        self.until(w("a3", "score")); rim = VGroup(*[RoundedRectangle(width=.84, height=1.50, corner_radius=.08, stroke_color=GOLD, stroke_width=2).move_to([x, 2.83, 0]) for x in X]); self.play(LaggedStart(*[Create(r) for r in rim], lag_ratio=.05), run_time=1.1)
        self.until(w("a3", "blame")); down = VGroup(*[Arrow(A(x + .22, 1.95), A(x + .22, -3.0), buff=0, stroke_width=3.5, color=INK, max_tip_length_to_length_ratio=.05) for x in X]); self.play(LaggedStart(*[GrowArrow(a) for a in down], lag_ratio=.03), run_time=1.0); self.wait(.2)
                # ---- the chart
        c, u = Chart(), ValueTracker(0); ill = tag("illustration: a sketch, nothing was trained"); pale = VGroup(*[bricks(1, -5.4, c.Y0 + c.H * k, .9, c.H, .05, INK, .55) for k in range(13)])
        self.until(T["b1"] - .3); out = [FadeOut(o, run_time=.5) for o in self.mobjects if o not in (B, m) and o not in B]; gone = lambda k: m.v[k].animate(run_time=.5).set_value(0); self.play(*out, gone("shell"), gone("water"), FadeIn(c.axes, run_time=.6), FadeIn(c.marks, run_time=.6), FadeIn(c.slots, run_time=.6), FadeIn(ill, run_time=.6), LaggedStart(*[ReplacementTransform(b, p, path_arc=.5) for b, p in zip(B, pale)], lag_ratio=.12, run_time=1.7)); self.remove(m)
        hope = polyline([(c.X0 + (c.X1 - c.X0) * a, c.y(b)) for a, b in zip(CURVES["x"], CURVES["mask"])], SOFT, 3, stroke_opacity=.42); hn = label("what we'd hope for", 4.55, c.y(5.8) + .34, 24, DIM); self.play(Create(hope), run_time=1.7); self.play(FadeIn(hn), run_time=.3); st = c.stack("no_mask", u)
        self.until(w("b2", "time") - .1); self.play(FadeIn(c.names[1]), ShowPassingFlash(Line(A(c.X0, c.Y0), A(c.X1, c.Y0), color=GOLD, stroke_width=6), time_width=.5), run_time=.8); self.until(w("b2", "going")); self.play(FadeIn(c.names[0]), run_time=.5)
        self.until(w("b2", "one")); one = bricks(1, -5.4, c.Y0, .9, c.H, .05); bit = label("1 brick = 1 bit", -3.35, c.Y0 + .10, 25, GOLD); self.play(FadeOut(pale, shift=DOWN * .3), FadeIn(one, shift=UP * .15), FadeIn(bit), run_time=.4)
        self.until(w("b3", "machine")); up = ValueTracker(1); g = redraw(lambda: bricks(up.get_value(), -5.4, c.Y0, .9, c.H, .05)); self.remove(one); self.add(g); self.play(up.animate.set_value(15.6), FadeOut(bit), run_time=1.1); L = c.line("no_mask", u); self.remove(g); self.add(st, L); self.play(FadeIn(L, scale=1.3), run_time=.3)
        self.until(T["b4"]); self.play(u.animate(rate_func=linear).set_value(.395), run_time=self.span(T["b4"], w("c1", "falls") - T["b4"] - .1)); self.play(u.animate(rate_func=rate_functions.ease_in_quad).set_value(.46), run_time=.55)
        self.play(Flash(c.p("no_mask", .46), color=GOLD, line_length=.25, num_lines=14, flash_radius=.25), run_time=.4); self.play(u.animate(rate_func=linear).set_value(1), run_time=max(.5, self.real(w("c1", "brick")) + .5 - self.renderer.time))
        # ---- what a tenth of a bit means
        self.until(T["d1"] + .1); self.play(FadeOut(hope), FadeOut(hn), run_time=.35); f0, sc = -.95, 3.0; b93 = posts([.933], [1.35], f0, sc, .9); n1 = label("our machine", 1.35, f0 - .42, 25, SOFT); r1 = VGroup(label("0.1 bricks", 2.7, f0 + .02, 22, GOLD), bricks(.1, 2.7, f0 + .42, .8, .3)); self.play(FadeIn(n1), run_time=.3)
        self.until(w("d1", "right")); p1 = label("93%", 1.35, f0 + sc * .933 + .14, 32); self.play(GrowFromEdge(b93, DOWN), run_time=.6); self.play(FadeIn(p1), run_time=.25); self.until(w("d1", "again")); self.play(FadeIn(r1), run_time=.3)
        self.until(T["d2"]); b12 = posts([.1184], [4.1], f0, sc, .9); n2 = label("GPT-2, “full”", 4.1, f0 - .42, 25, SOFT); p2 = label("12%", 4.1, f0 + sc * .1184 + .14, 32); self.play(FadeIn(n2), run_time=.3); self.until(w("d2", "only")); self.play(GrowFromEdge(b12, DOWN), FadeIn(p2), run_time=.5)
        self.until(w("d2", "three")); three = bricks(3.08, 5.35, f0 + .42, .8, .3); t3 = label("3 bricks", 5.35, f0 + .02, 24, GOLD); self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .2) for b in three], lag_ratio=.25), FadeIn(t3), run_time=.7)
        self.until(T["e1"] - .1); side = VGroup(b93, n1, r1, p1, b12, n2, p2, three, t3); self.play(FadeOut(side), run_time=.4); q = label("What would you check?", 1.6, 1.0, 44); self.until(w("e1", "what")); self.play(FadeIn(q, shift=UP * .1), run_time=.4)
        self.until(END - 3.5); st.clear_updaters(); L.clear_updaters(); everything_out(self, t=.4); t = words("No Peeking", 78, INK, "SEMIBOLD").move_to([0, .25, 0]); s = words("The causal mask", 28, GOLD).move_to([0, -.75, 0]); self.play(FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.3)
        self.until(END - .4); self.play(FadeOut(t), FadeOut(s), run_time=.4); print("animations:", self.renderer.num_plays)
