"""2.3, scene 5: the squares that used to be the cheat become the questions. The shot to remember is between a3 and b1. Bars are invented."""
from kit import *

T = dict(a1=0.4, a2=6.1, a3=9.8, b1=18.8, c1=23.5, c2=31.2, d1=33.8, e1=42.2, f1=52.1, f2=58.3)
END = 64.0
MUSIC = [(0, .3), (10, .5), (13, .85), (18, .9), (23, .4), (34, .3), (45, .65), (54, .35), (63, .2)]
NEXT = SENT[1:] + ["full"]


class Exercises(TimedScene):
    def construct(self):
        w = cues("s05", T); g = Grid(x=-4.75, y=2.60, s=.40, m=14, att=0., night=1., may=1.); L = rowlabels(g, size=20); ill = tag(); self.play(FadeIn(g), FadeIn(L), FadeIn(ill), run_time=.45); px = 3.9
        gold = VGroup(*[Square(.36, stroke_color=GOLD, stroke_width=3.5) for _ in range(13)]); [q.add_updater(lambda m, i=i: m.move_to(g.at(i, i + 1))) for i, q in enumerate(gold)]
        def ask(i): return strip([*SENT[:i + 1], None], .3, 32, .14, x=px - .95 - .62 * i, gold=(i + 1,), h=.78, empty=1.35)
        self.until(w("a1", "first") - .15); self.play(*g.rows("f", .3, (0,)), *[t.animate.set_opacity(.3) for t in L[1:]], run_time=.35); S = ask(0); self.until(w("a1", "She") - .15); self.play(FadeIn(S[0]), run_time=.25); self.play(FadeIn(S[1]), Create(gold[0]), run_time=.35); a = label("poured", *(S[1].get_center()[:2] + np.array([0, -.11])), 32, GOLD); self.until(w("a1", "poured") - .05); self.play(FadeIn(a, shift=DOWN * .15), run_time=.3)
        self.until(T["a2"] - .15); S2 = ask(1); self.play(FadeOut(S), FadeOut(a), g.to("f1", 1), g.to("f0", .5), L[1].animate.set_opacity(1), FadeIn(S2[:2]), run_time=.35); self.until(w("a2", "guess") - .3); self.play(FadeIn(S2[2]), Create(gold[1]), run_time=.35); a = label("water", *(S2[2].get_center()[:2] + np.array([0, -.11])), 32, GOLD); self.until(w("a2", "water")); self.play(FadeIn(a, shift=DOWN * .15), run_time=.3)
        self.until(T["a3"]); self.play(FadeOut(S2), FadeOut(a), run_time=.3); self.play(LaggedStart(*[AnimationGroup(g.to(f"f{i}", 1), L[i].animate.set_opacity(1)) for i in range(13)], lag_ratio=.13), run_time=1.7); self.play(LaggedStart(*[Create(gold[i]) for i in range(2, 13)], lag_ratio=.08), run_time=.8)
        # ---- the shot to remember
        self.until(T["a3"] + 3.75); self.play(g.to("gap", .115), run_time=1.3); rng = np.random.default_rng(6); P = np.sort(rng.dirichlet([.8] * 3, 13), 1)[:, ::-1]; bars = VGroup()
        for i in range(13): c = g.at(i, i + 1); bars.add(VGroup(*[Rectangle(width=max(.05, 1.25 * p), height=.085, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to(c + A(.27, .13 - .13 * k), aligned_edge=LEFT) for k, p in enumerate(P[i])]))
        self.play(*[LaggedStart(*[GrowFromEdge(b, LEFT) for b in r], lag_ratio=.15) for r in bars], run_time=.9); self.wait(.35)
        ans = VGroup(*[(lambda t: t.shift(RIGHT * (g.at(i, i + 1)[0] - .17 - t.get_left()[0])))(label(s, 0, g.at(i, i + 1)[1] - .09, 27, GOLD)) for i, s in enumerate(NEXT)])
        self.play(bars.animate.set_opacity(0), g.to("fill", .0), *[FadeIn(t, shift=DOWN * .9) for t in ans], *[q.animate.set_stroke(opacity=0) for q in gold], run_time=.75, rate_func=rate_functions.ease_in_cubic); self.play(*[Flash(g.at(i, i + 1), color=GOLD, line_length=.12, num_lines=8, flash_radius=.22) for i in range(13)], run_time=.45)
        self.until(w("b1", "squares")); self.play(ans.animate.set_opacity(.12), g.to("fill", 1), run_time=.5); old = label("the cheat", 4.6, 1.3, 38, DIM); self.until(w("b1", "machine")); self.play(FadeIn(old), run_time=.3); self.until(w("b1", "now")); new = label("the exam", 4.6, .55, 46, GOLD); self.play(g.to("fill", 0), ans.animate.set_opacity(1), FadeIn(new, shift=UP * .1), run_time=.5)
        # ---- thirteen trips, or one
        self.until(T["c1"] - .4); [q.clear_updaters() for q in gold]; [t.clear_updaters() for t in L]; everything_out(self, t=.4)
        def box(x): return VGroup(RoundedRectangle(width=3.3, height=2.5, corner_radius=.15, stroke_color=SOFT, stroke_width=3, fill_color=PANEL, fill_opacity=1), Rectangle(width=3.0, height=1.05, stroke_width=0, fill_color="#2C3242", fill_opacity=1).shift(DOWN * .55), Rectangle(width=3.0, height=1.05, stroke_width=0, fill_color="#5A6273", fill_opacity=1).shift(UP * .62), label("attention", 0, -.63, 24, SOFT), label("MLP", 0, .54, 24, INK)).move_to([x, .55, 0])
        M = box(0); lab = label("trips through the machine", -4.35, 1.4, 25, SOFT); n = label("0", -4.35, .3, 84, GOLD); self.play(FadeIn(M), FadeIn(lab), FadeIn(n), run_time=.4); self.until(w("c1", "cutting") - .1); t_end = self.real(w("c1", "trips")) ; full = strip(SENT, -2.6, 23, .08)
        for i in range(13):
            s = full[:i + 1].copy(); rt = (t_end - self.renderer.time) / (13 - i); n2 = label(str(i + 1), -4.35, .3, 84, GOLD); target = s.copy().scale(min(.5, 2.6 / s.width)).move_to([0, -.4, 0]).set_opacity(0)
            self.play(FadeIn(s, run_time=max(.04, rt * .3))); self.remove(n); n = n2; self.add(n); self.play(Transform(s, target), M[0].animate(rate_func=there_and_back).set_stroke(GOLD), run_time=max(.08, rt * .6)); self.remove(s)
        self.until(T["c2"] - .1); n2 = label("1", -4.35, .3, 84, GOLD); self.play(FadeOut(n), FadeIn(full), run_time=.25); B = VGroup(*[bars[i].copy().set_opacity(.95).scale(.68).move_to([full[i].get_center()[0], 2.75, 0]) for i in range(13)]); go = [ReplacementTransform(t.copy(), b) for t, b in zip(full, B)]; self.play(FadeIn(n2, scale=1.3), M[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6), *go, run_time=.9)
        # ---- why one is enough
        self.until(T["d1"] - .35); everything_out(self, t=.35); y = -2.3; dx = 1.32; a0, b0 = -5.9, .15; one = VGroup(*[tile(s, a0 + dx * k, y, INK, 22, .66, 1.24) for k, s in enumerate(SENT[:3])]); two = VGroup(*[tile(s, b0 + dx * k, y, INK, 22, .66, 1.24) for k, s in enumerate(SENT[:5])]); lo = ValueTracker(1); lt = ValueTracker(1); top = 1.35
        R = [stream(a0 + dx * k, y + .36, top, self, .36, 1. if k == 2 else lo) for k in range(3)] + [stream(b0 + dx * k, y + .36, top, self, .36, 1. if k == 2 else lo if k < 2 else lt) for k in range(5)]; hd = VGroup(label("the text stops", a0 + dx, -3.2, 26, SOFT), label("the text goes on", b0 + 2 * dx, -3.2, 26, SOFT)); self.play(*[FadeIn(r) for r in R], FadeIn(one), FadeIn(two), run_time=.45)
        self.until(w("d1", "water") - .1); self.play(lo.animate.set_value(.3), one[2][0].animate.set_stroke(GOLD, 4), two[2][0].animate.set_stroke(GOLD, 4), run_time=.4); self.until(w("d1", "goes") - .2); self.play(FadeIn(hd[1]), lt.animate.set_value(.10), two[3:].animate.set_opacity(.25), run_time=.4); self.until(w("d1", "stops") - .1); self.play(FadeIn(hd[0]), run_time=.3)
        self.until(w("d1", "works") - .2); val = [.8, .35, .95, .15, .6, .45]; col = lambda x: VGroup(*[RoundedRectangle(width=.62, height=.27, corner_radius=.05, stroke_color=BLUE, stroke_width=2, fill_color=mixc(PANEL, BLUE, v), fill_opacity=1).move_to([x, 1.62 + .31 * k, 0]) for k, v in enumerate(val)]); c1, c2 = col(a0 + 2 * dx), col(b0 + 2 * dx); self.play(LaggedStart(*[FadeIn(q, shift=UP * .1) for q in c1], lag_ratio=.1), LaggedStart(*[FadeIn(q, shift=UP * .1) for q in c2], lag_ratio=.1), run_time=.8)
        self.until(w("d1", "exactly", d=.2)); cp = c1.copy(); self.play(cp.animate.move_to(c2), run_time=1.1); eq = label("the same", (a0 + b0) / 2 + 2 * dx, 2.35, 32, GOLD); self.play(FadeOut(cp), Circumscribe(c2, color=GOLD, buff=.08, time_width=.6), FadeIn(eq), run_time=.6)
        # ---- a thousand steps
        self.until(T["e1"] - .4); everything_out(self, t=.4); k = ValueTracker(13); X0, Y1, Z = -5.6, 2.85, 5.8
        def stairs():
            m = int(round(k.get_value())); m = min(m, 260); d = Z / m; e = [(X0, Y1)]
            for i in range(m): e += [(X0 + (i + 1) * d, Y1 - i * d), (X0 + (i + 1) * d, Y1 - (i + 1) * d)]
            return VGroup(Polygon(*[A(*p) for p in e], A(X0, Y1 - Z), stroke_width=0, fill_color="#7F88A0", fill_opacity=.85), polyline(e, GOLD, 4.5))
        st = redraw(stairs); fr = Rectangle(width=Z, height=Z, stroke_color="#3A4154", stroke_width=2, fill_color="#161822", fill_opacity=1).move_to([X0 + Z / 2, Y1 - Z / 2, 0]); self.play(FadeIn(fr), FadeIn(st), run_time=.45); nn = redraw(lambda: label(f"{int(round(k.get_value())):,}", 3.75, .95, 84, GOLD)); l1 = label("exercises", 3.75, .3, 32); self.play(FadeIn(nn), FadeIn(l1), run_time=.4)
        self.until(w("e1", "scales") - .1); self.play(k.animate(rate_func=lambda t: (np.exp(4.34 * smooth(t)) - 1) / (np.exp(4.34) - 1)).set_value(1000), run_time=3.2); self.until(w("e1", "single") - .1); l2 = label("in one pass", 3.75, -.45, 32, SOFT); self.play(FadeIn(l2), run_time=.35)
        # ---- writing and training
        self.until(T["f1"] - .35); st.clear_updaters(); nn.clear_updaters(); everything_out(self, t=.35); a = strip(SENT, .75, 25, .10); a.scale_to_fit_width(12.9).move_to([0, 1.25, 0]); h1 = label("when it writes", 0, 2.25, 30, SOFT); self.play(FadeIn(h1), run_time=.25); self.play(LaggedStart(*[FadeIn(t, shift=LEFT * .2) for t in a], lag_ratio=.7), run_time=self.real(w("f1", "writes")) - self.renderer.time)
        self.until(T["f2"] - .1); h2 = label("when it trains", 0, -.75, 30, SOFT); b = a.copy().move_to([0, -1.75, 0]); self.play(FadeIn(h2), run_time=.25); self.until(w("f2", "all") - .1); self.play(FadeIn(b), run_time=.25); self.play(*[t[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for t in b], run_time=.7)
        self.until(w("f2", "mask") - .1); xs = [t.get_center()[0] for t in b]; self.play(*[Create(beam(xs[j], xs[i], -2.12, .35, WARM, -(.22 + .085 * abs(xs[j] - xs[i])))) for j, i in ((3, 1), (5, 2), (8, 6), (8, 2), (11, 8), (12, 11), (12, 6), (6, 5))], run_time=1.0)
        self.until(END - .4); everything_out(self, t=.35); self.until(END); print("animations:", self.renderer.num_plays)
