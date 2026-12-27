"""3.3, scene 1: the same four numbers after Adam and after Muon. Two of them go missing."""
from kit import *

T = dict(a1=0.5, a2=6.0, a3=9.7, b1=16.2, b2=20.2, c1=24.7, c2=26.3, d1=35.9)
END = 41.1
MUSIC = [(0, .35), (12, .5), (17, .3), (22, .6), (33, .45)]


class Missing(S):
    T, sid = T, "s01_missing"
    def construct(self):
        c = 2.9; Y = .35; blank = VGroup(*[Square(c * .94, stroke_color=EDGE, stroke_width=2.4, fill_color="#141722", fill_opacity=1).move_to([(k % 2 - .5) * c, Y + (.5 - k // 2) * c, 0]) for k in range(4)]); g = table(G4, 0, Y, c); self.add(blank)
        tr = ValueTracker(0); r = np.random.default_rng(6); drops = [(x, r.uniform(0, 1), r.uniform(.8, 1.3)) for x in np.linspace(-2.6, 2.6, 14)]
        def rain():
            g_ = VGroup()
            for x, a, sp in drops: u = (a + sp * tr.get_value()) % 1; y = 4.3 - 5.2 * u; g_.add(Line(A(x, y + .55), A(x, y), stroke_width=5, color=INK, stroke_opacity=.55 * np.sin(PI * u)), Polygon(A(x - .11, y), A(x + .11, y), A(x, y - .22), stroke_width=0, fill_color=INK, fill_opacity=.55 * np.sin(PI * u)))
            return g_.set_z_index(3)
        ra = redraw(rain).set_z_index(3); self.add(ra); self.play(tr.animate(rate_func=linear).set_value(2.4), LaggedStart(*[b.animate(rate_func=there_and_back).set_stroke(INK) for b in blank], lag_ratio=.3), run_time=T["a1"] + 2.4 - self.renderer.time); self.remove(ra)
        for k, dt in enumerate((2.67, 3.25, 4.03, 4.75)):
            x, y = blank[k].get_center()[:2]; ar = Arrow(A(x, y + 1.55), A(x, y + .35), buff=0, stroke_width=7, tip_length=.26, color=INK); self.until(T["a1"] + dt - .2); self.play(FadeIn(ar, shift=DOWN * .5), run_time=.2); self.play(FadeOut(ar, shift=DOWN * .3), FadeIn(g[k]), run_time=.28)
        self.remove(blank, *blank); la = label("gradient", 0, -3.45, 42, SOFT); self.on("a2", "how"); self.play(FadeIn(la), LaggedStart(*[q.animate(rate_func=there_and_back).scale(1.12) for q in g], lag_ratio=.18), run_time=1.5)
        # Adam
        self.until(T["a3"] - .1); y = .1; g2 = table(G4, -4.65, y, 2.05); self.play(ReplacementTransform(g, g2), la.animate.move_to([-4.65, -2.65, 0]), run_time=.7); g = g2; ad = table(G4, 0, y, 2.05); n1 = label("Adam", 0, 2.6, 52, INK); f1 = label("first step", 0, -2.8, 38, SOFT); self.on("a3", "gives"); self.play(TransformFromCopy(g, ad), FadeIn(n1), run_time=.7); self.on("a3", "very"); self.play(FadeIn(f1), run_time=.3)
        self.on("a3", "all"); a1 = table(A4, 0, y, 2.05); self.play(LaggedStart(*[AnimationGroup(FadeOut(p), FadeIn(q)) for p, q in zip(ad, a1)], lag_ratio=.2), run_time=1.0)
        # the other one
        self.on("b1", "another"); mu = table(G4, 4.65, y, 2.05); n2 = label("?", 4.65, 2.55, 62, GOLD); self.play(TransformFromCopy(g, mu), FadeIn(n2), run_time=.7); m = table(M4, 4.65, y, 2.05)
        for k, dt in enumerate((2.13, 2.42, 2.75, 3.1)): self.until(T["b1"] + dt - .12); self.play(FadeOut(mu[k]), FadeIn(m[k]), run_time=.22)
        self.on("b2", "pushes"); self.play(*[g[k].animate(rate_func=there_and_back).scale(1.18) for k in (1, 2)], run_time=.8); holes = table(M4, 4.65, y, 2.05, gold=(1, 2)); fall = [label("0.9", m[k].get_center()[0], m[k].get_center()[1] - .22, 60, GOLD) for k in (1, 2)]; self.on("b2", "thrown", d=-.3); self.play(FadeOut(m[1]), FadeOut(m[2]), *[FadeIn(f) for f in fall], run_time=.25); self.play(FadeIn(holes[1]), FadeIn(holes[2]), *[f.animate(rate_func=rush_into).shift(DOWN * 6 + RIGHT * (.8 - 1.9 * k)).rotate(1.2 * (k - .5)) for k, f in enumerate(fall)], run_time=.9); self.remove(*fall, m[0], m[3], *holes); h = holes; self.add(h)
        # mistake? the race
        self.until(T["c1"] - .1); self.play(*[FadeOut(q) for q in (g, a1, la, n1, f1, n2)], h.animate.move_to([-4.65, .1, 0]), run_time=.6); q = label("a mistake?", 2.3, -.15, 92, WRONG); self.on("c1", "mistake", d=-.3); self.play(FadeIn(q, scale=1.15), run_time=.35)
        self.on("c2", "October", d=-.2); X, W = -1.95, 8.5; ti = typed(["October 2024: time to train a small model"], X, 2.35, 32, 0, SOFT)[0]; self.play(FadeOut(q), FadeIn(ti), run_time=.4); src = cite("Jordan et al. 2024, modded-nanogpt records")
        rows = []
        for yy, v, s, col in ((1.25, 31.4, "record before: 31.4 minutes", INK), (-1.15, 24.9, "with this: 24.9 minutes", GOLD)): rows.append((Rectangle(width=W * v / 31.4, height=1.15, stroke_width=0, fill_color=col, fill_opacity=.95).move_to([X + W * v / 31.4 / 2, yy, 0]), typed([s], X, yy - 1.12, 38, 0, col)[0]))
        self.play(GrowFromEdge(rows[0][0], LEFT), FadeIn(rows[0][1]), FadeIn(src), run_time=.8); self.on("c2", "record", d=-.5); self.play(GrowFromEdge(rows[1][0], LEFT), FadeIn(rows[1][1], run_time=.5), run_time=max(.9, min(2.2, self.left("c2", "summer", d=-.6))))
        self.on("c2", "summer", d=-.35); fd = Field(z=.9, show=0.); self.add(fd); self.play(*[FadeOut(z) for z in (ti, src, h, *[a for b in rows for a in b])], fd.to(show=1.), run_time=.5); s2 = cite("Kimi Team 2025"); sp = plate(s2); self.play(fd.to(z=60.), FadeIn(sp), FadeIn(s2), run_time=self.left("c2", "trillion", d=-.1), rate_func=lambda a: a ** 3)
        n = label("1,000,000,000,000 weights", 0, -.2, 56, INK); pl = RoundedRectangle(width=n.width + .9, height=1.35, corner_radius=.2, stroke_width=0, fill_color=BG, fill_opacity=.88).move_to(n); self.play(FadeIn(pl), FadeIn(n), run_time=.35)
        # title
        self.until(T["d1"] - .3); everything_out(self, t=.35); h = table(M4, 0, 1.35, 1.8, gold=(1, 2)); t1 = label("Muon", 0, -1.85, 84, INK); t2 = label("Treating a Matrix Like a Matrix", 0, -2.85, 36, SOFT); self.play(FadeIn(h), FadeIn(t1), run_time=.5); self.play(FadeIn(t2), run_time=.4); self.on("d1", "two"); self.play(h[1].animate(rate_func=there_and_back).scale(1.2), h[2].animate(rate_func=there_and_back).scale(1.2), run_time=1.0); self.close(END)
