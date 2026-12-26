"""2.3, scene 7: the honest machine looks worse on the chart. Curves and brick stacks are invented; the bars over "was" are GPT-2 small's own (2.1)."""
from kit import *

T = dict(a1=0.5, a2=3.5, b1=12.6, c1=17.1, d1=26.2, d2=30.4, e1=35.1, e2=39.9)
END = 51.9
MUSIC = [(0, .4), (4, .6), (12, .35), (20, .6), (26, .3), (35, .4), (45, .75), (50, .4)]


class Worse(TimedScene):
    def construct(self):
        w = cues("s07", T); c = Chart(); one, u = ValueTracker(1), ValueTracker(0); ill = tag("illustration: a sketch, nothing was trained"); grey = c.line("no_mask", one, DIM, 4); n1 = label("without the mask", 4.55, c.y(.1) + .28, 26, SOFT); self.play(FadeIn(c.all), FadeIn(grey), FadeIn(n1), FadeIn(ill), run_time=.5); st = c.stack("mask", u); L = c.line("mask", u, INK, 6)
        self.until(w("a1", "mask") - .2); self.add(st, L); self.play(FadeIn(L, scale=1.3), run_time=.3); self.until(w("a2", "comes") - .1); t1 = self.real(w("a2", "above")); self.play(u.animate(rate_func=linear).set_value(1), run_time=t1 - self.renderer.time); n2 = label("with the mask", 4.7, c.y(5.8) + .32, 26, INK); self.play(FadeIn(n2), run_time=.3)
        self.until(w("a2", "going")); gap = DoubleArrow(A(2.6, c.y(.3)), A(2.6, c.y(6.0)), buff=.05, stroke_width=4, color=GOLD, tip_length=.18); self.play(GrowFromCenter(gap), run_time=.5); self.until(w("a2", "worse") - .1); wo = label("worse?", 1.5, c.y(3.0), 36, GOLD); self.play(FadeIn(wo), run_time=.3)
        # ---- random words
        self.until(T["b1"] - .35); st.clear_updaters(); L.clear_updaters(); everything_out(self, t=.35); ill = tag(); h, y0 = .29, -1.95; a, b = ValueTracker(.12), ValueTracker(0); G1, G2 = gauge(-2.6, y0, a, h, 1.25), gauge(2.6, y0, b, h, 1.25); hd = label("a thousand words drawn with dice", 0, 3.2, 30, SOFT); l1, l2 = label("without the mask", -2.6, -2.65, 27, SOFT), label("with the mask", 2.6, -2.65, 27); self.play(FadeIn(G1), FadeIn(G2), FadeIn(hd), FadeIn(l1), FadeIn(l2), FadeIn(ill), run_time=.4)
        self.until(w("b1", "pays") - .1); self.play(b.animate.set_value(15.8), run_time=1.1); ok = label("an honest price", 5.0, y0 + 12 * h, 30, GOLD); self.until(w("b1", "honest") - .1); self.play(FadeIn(ok), run_time=.3)
        # ---- something to say
        self.until(T["c1"] - .35); everything_out(self, t=.35); S = strip([*SENT, None], -2.2, 23, .08, gold=(12, 13), empty=.94); self.play(LaggedStart(*[FadeIn(t, shift=UP * .1) for t in S], lag_ratio=.05), run_time=.9); fl = -1.0; ps = [.1184, .0847, .0438, .0390, .0329]; xs = [-3.6 + 1.8 * k for k in range(5)]; Bq = posts(ps, xs, fl, 26, 1.15); N = VGroup(*[label(s, x, fl - .42, 25) for s, x in zip(("full", "empty", "filled", "completely", "clear"), xs)]); Pn = VGroup(*[label(f"{100 * p:.1f}%", x, fl + 26 * p + .14, 27, SOFT) for p, x in zip(ps, xs)])
        ask = label("?", 0, .55, 90, GOLD); base = Line(A(-4.4, fl), A(4.4, fl), stroke_width=2, color="#5A6273"); self.play(Create(base), FadeIn(ask, scale=.8), run_time=.5); self.until(w("c1", "GPT")); real = tag("GPT-2 small, 2019"); self.play(FadeOut(ask, run_time=.3), FadeIn(real), LaggedStart(*[GrowFromEdge(q, DOWN) for q in Bq], lag_ratio=.12), FadeIn(N), run_time=1.0); self.play(FadeIn(Pn), run_time=.3); self.until(w("c1", "full") - .15); t = label("full", *(S[-1].get_center()[:2] + np.array([0, -.08])), 23, GOLD); self.play(Bq[0].animate.set_fill(GOLD), TransformFromCopy(N[0], t), run_time=.6)
        # ---- two games
        self.until(T["d1"] - .35); everything_out(self, t=.35); ill = tag("illustration: tables set by hand"); s = .33; g1, g2 = Grid(x=-5.55, y=1.95, s=s), Grid(x=1.25, y=1.95, s=s, att=0., night=1., may=1., quiz=0.); h1, h2 = label("reads the answer", -5.55 + 6.5 * s, 2.35, 32, SOFT), label("has to guess it", 1.25 + 6.5 * s, 2.35, 32, GOLD); self.play(FadeIn(g1), FadeIn(h1), FadeIn(ill), run_time=.4); self.until(w("d1", "different") - .4); self.play(FadeIn(g2), FadeIn(h2), run_time=.4); self.play(g2.to("quiz", 1), run_time=.4)
        self.until(w("d2", "could") - .2); self.play(*[Create(Rectangle(width=.36, height=.36, stroke_color=WRONG, stroke_width=4).move_to(g1.at(i, i + 1))) for i in range(12)], run_time=.5)
        # ---- the hole in the formula
        self.until(T["e1"] - .4); everything_out(self, t=.4); f1 = typed(["softmax("], -4.3, 1.7, 62, 0)[0]; f2 = label("Q Kᵀ", .45, 2.02, 58); bar = Line(A(-.65, 1.72), A(1.55, 1.72), stroke_width=5, color=INK); f3 = label(") V", 2.65, 1.7, 62); hole = DashedVMobject(RoundedRectangle(width=1.2, height=.72, corner_radius=.12, stroke_color=GOLD, stroke_width=4), num_dashes=22).move_to([.45, 1.17, 0]); q = label("?", .45, 1.0, 40, GOLD); f1.shift(RIGHT * (-.95 - f1.get_right()[0])); f3.shift(RIGHT * (1.85 - f3.get_left()[0]))
        self.play(FadeIn(f1), FadeIn(f2), FadeIn(f3), run_time=.4); self.until(w("e1", "divides") - .2); self.play(Create(bar), Create(hole), run_time=.5); self.play(FadeIn(q), run_time=.25); ill = tag(); self.play(FadeIn(ill), run_time=.2)
        sc = np.random.default_rng(3).normal(size=10); k = ValueTracker(.6); xs = [-4.05 + .9 * i for i in range(10)]; fl = -2.7
        def soft():
            e = np.exp(k.get_value() * sc); p = e / e.sum(); return VGroup(Line(A(-4.7, fl), A(4.7, fl), stroke_width=2, color="#5A6273"), *posts(p, xs, fl, 2.7, .62))
        bars = redraw(soft); self.until(T["e2"] - .1); self.play(FadeIn(bars), run_time=.4); self.until(w("e2", "longer") - .3); self.play(k.animate.set_value(9), run_time=self.real(w("e2", "sure", d=.7)) - self.renderer.time)
        self.until(END - 3.1); bars.clear_updaters(); everything_out(self, t=.4); nx = words("Next", 28, GOLD).move_to([0, .75, 0]); ti = words("Turning Down the Volume", 62, INK, "SEMIBOLD").move_to([0, -.05, 0]); self.play(FadeIn(nx), FadeIn(ti, shift=UP * .12), run_time=.5)
        self.until(END - .4); self.play(FadeOut(nx), FadeOut(ti), run_time=.4); print("animations:", self.renderer.num_plays)
