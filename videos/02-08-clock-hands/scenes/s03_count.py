"""2.8, scene 3: counting, and the place that shouts."""
from kit import *

T = dict(a1=0.5, a2=7.8, b1=11.7, b2=18.0, b3=24.8, c1=28.4, c2=34.5)
END = 43.6
MUSIC = [(0, .45), (12, .15), (15, .5), (30, .45)]


class Count(TimedScene):
    def construct(self):
        w = cues("s03_count", T); g = Headline(-2.85, .8, last=False); rv = [River(x, -2.3, 4.2, gold=False, seed=j + 2, w=.36) for j, x in enumerate(g.xs)]; slot = VGroup(*[tile("", x, -1.35, GOLD, 44, .9, 1.25, "#12151E", 4) for x in g.xs]); self.add(*rv, g.all); self.play(FadeIn(slot), run_time=.3)
        self.until(w("a1", "numbers", d=-.2)); self.play(LaggedStart(*[pop(s, 1.15) for s in slot], lag_ratio=.1), run_time=.8); num = [label(str(j + 1), x, -1.51, 48, GOLD, "BOLD") for j, x in enumerate(g.xs)]
        for j, (word, nth) in enumerate((("first", 1), ("two", 1), ("so", 1))):
            self.until(w("a1", word, nth, d=-.3)); self.play(*[FadeIn(n, scale=1.6) for n in (num[2:] if j == 2 else [num[j]])], run_time=.3)
        self.until(T["a2"] - .1); q = label("What goes wrong?", 0, 1.55, 60, INK); bk = RoundedRectangle(width=q.width + .8, height=1.2, corner_radius=.2, stroke_width=0, fill_color=BG, fill_opacity=.86).move_to([0, 1.75, 0]); self.play(FadeIn(bk), FadeIn(q), run_time=.4)
        # the text runs on, and the count with it
        self.until(T["a2"] + 1.6); n = ValueTracker(5); self.play(*[FadeOut(o) for o in (q, bk, g.all, slot, *num)], *[r.to("level", .0) for r in rv], run_time=.4); [self.remove(r) for r in rv]
        rr = np.random.default_rng(4); vals = rr.normal(size=17); vals = np.clip(vals, -1.9, 1.9); X = np.linspace(-5.9, 4.3, 17); y0, u = -1.2, .62; mid = Line(A(-6.4, y0), A(6.5, y0), stroke_width=3, color=EDGE); live = ValueTracker(1.); size = ValueTracker(5.)
        bars = redraw(lambda: VGroup(*[Rectangle(width=.42, height=max(.03, abs(v) * u * live.get_value()), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, y0, 0], aligned_edge=DOWN if v > 0 else UP) for x, v in zip(X, vals)])); H = lambda: min(5.6, size.get_value() * u * live.get_value()); shout = redraw(lambda: Rectangle(width=.95, height=max(.05, H()), stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([5.7, y0, 0], aligned_edge=DOWN))
        place = counter(lambda: size.get_value(), 5.7, y0 - .75, 46, GOLD, None); name = label("place", 5.7, y0 - 1.25, 26, DIM); word = label("the word: numbers around one", -.8, y0 - 1.95, 30, SOFT); self.play(FadeIn(mid), FadeIn(bars), FadeIn(shout), FadeIn(place), FadeIn(name), run_time=.4)
        self.until(w("b1", "thousandth", d=-.6)); self.play(size.animate(rate_func=rate_functions.ease_in_quad).set_value(1000), run_time=1.6); self.until(w("b1", "other", d=-.1)); self.play(FadeIn(word), run_time=.3); self.until(w("b1", "thousand", d=-.4)); up = VGroup(*[Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1 - .3 * k).scale(.22).move_to([4.75, 1.2 + .5 * k, 0]) for k in range(3)]); self.play(LaggedStart(*[FadeIn(a, shift=UP * .2) for a in up], lag_ratio=.3), pop(place, 1.2), run_time=.8)
        # the bead measures, and turns everything down
        self.until(T["b2"]); bead = VGroup(*[Circle(r, stroke_width=0, fill_color=INK, fill_opacity=o) for r, o in ((.62, .07), (.46, .13))], Circle(.30, stroke_color=INK, stroke_width=4, fill_color="#A9B0C4", fill_opacity=1)).move_to([-6.4, 2.0, 0]); ln = Line(A(-6.4, 2.0), A(6.5, 2.0), stroke_width=3, color=DIM); self.play(FadeIn(ln), FadeIn(bead), run_time=.35); self.play(bead.animate.move_to([5.7, 2.0, 0]), run_time=max(.8, w("b2", "finds", d=.2) - self.renderer.time))
        self.until(w("b2", "turns", d=-.2)); dv = label("÷ 36", -.8, 2.35, 84, INK, "BOLD"); self.play(FadeIn(dv, scale=1.4), run_time=.3); self.play(live.animate.set_value(1 / 36), run_time=1.6); self.until(w("b3", "shouts", d=-.25)); self.play(pop(place, 1.5), Flash(A(5.7, 3.2), color=GOLD, line_length=.5, num_lines=14, flash_radius=.6), run_time=.6)
        self.until(w("b3", "hardly", d=-.1)); self.play(pop(word, 1.12), run_time=.6)

        # ---- a ruler that means something else in every text
        self.until(T["c1"] - .15); everything_out(self, t=.35); L, R = -5.6, 6.2
        def rule(y, k, s): return VGroup(Line(A(L, y), A(R, y), stroke_width=5, color=INK), *[Line(A(x, y - .28), A(x, y + .28), stroke_width=4 if k < 20 else 1.6, color=INK) for x in np.linspace(L, R, k + 1)], label("0", L, y - .85, 32, SOFT), label("1", R, y - .85, 32, SOFT), left_of(s, L, y + .55, 32, SOFT))
        r1, r2 = rule(1.6, 3, "a text of three words"), rule(-1.7, 180, "a text of a thousand words"); self.play(Create(r1[0]), FadeIn(r1[1:]), run_time=.5); self.until(w("c1", "step", d=-.4)); st = (R - L) / 3; a1 = Arrow(A(L, 1.95), A(L + st, 1.95), buff=0, stroke_width=9, color=GOLD, tip_length=.32); g1 = label("one step", L + st * 1.42, 1.85, 34, GOLD); self.play(GrowArrow(a1), FadeIn(g1), run_time=.4); self.until(w("c1", "something", d=-.2)); self.play(Create(r2[0]), FadeIn(r2[1:]), run_time=.35); a2 = Rectangle(width=.09, height=.8, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([L + .035, -1.7, 0]); g2 = label("one step", L + 3.9, -2.9, 34, GOLD); l2 = Line(A(L + 2.8, -2.75), A(L + .15, -2.05), stroke_width=4, color=GOLD); self.play(FadeIn(a2), Create(l2), FadeIn(g2), run_time=.45)

        # ---- one number becomes several
        self.until(T["c2"] - .1); everything_out(self, t=.35); G = [tile(s, 0, 0, GOLD, z, z / 44, w_, "#12151E", 6) for s, z, w_ in (("1", 50, 1.3), ("10", 66, 1.9), ("100", 88, 3.2), ("1,000", 114, 5.6), ("10,000", 144, 8.6))]; one = G[0]; self.play(FadeIn(one, scale=.9), run_time=.3)
        for q in G[1:]: self.play(FadeOut(one, scale=1.25), FadeIn(q, scale=.75), run_time=.42); one = q
        self.until(w("c2", "hard", d=-.2)); self.play(Wiggle(one, scale_value=1.05), run_time=.8)
        many = VGroup(*[tile("", -5.4 + 1.2 * k, 0, GOLD, 60, 1.05, 1.05, "#12151E", 4) for k in range(10)]); self.until(w("c2", "hundreds", d=-.5)); band = River(0, -7.0, 7.0, gold=False, seed=5, w=1.75); band.rotate(PI / 2); self.play(FadeIn(band), one.animate.scale(.45), run_time=.7); self.until(w("c2", "spread", d=-.2)); self.play(ReplacementTransform(VGroup(one[0]), many), FadeOut(one[1]), run_time=.8); self.play(LaggedStart(*[pop(m, 1.12) for m in many], lag_ratio=.08), run_time=.8); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
