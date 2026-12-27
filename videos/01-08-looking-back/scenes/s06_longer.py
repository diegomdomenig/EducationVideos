"""1.8, scene 6: score against sentence length. Both pairs of lines are the paper's own, read from the vectors of Figure 2."""
from kit import *

T = dict(a1=0.5, a2=2.8, a3=9.2, b1=16.3, b2=21.0, c1=28.2, c2=30.6, c3=34.7, c4=42.0)
END = 48.0
MUSIC = [(0, .3), (8, .4), (17, .15), (20, .7), (34, .4), (48, .3)]
X, Y = lambda v: -5.6 + v * .17, lambda v: -2.75 + v * .185
B = PAPERS["bleu_by_length_0_to_59"]


def line(name, color, width=6):
    n = np.arange(60); return polyline([(X(a), Y(b)) for a, b in zip(n, B[name])], color, width).set_z_index(2)


def bag(x, y, s=1.):
    """A doctor's bag."""
    g = VGroup(ArcBetweenPoints(A(-.17, .2), A(.17, .2), angle=-PI, stroke_color=INK, stroke_width=4), RoundedRectangle(width=.78, height=.5, corner_radius=.1, stroke_color=INK, stroke_width=2.5, fill_color=SHELL, fill_opacity=1), Rectangle(width=.26, height=.08, stroke_width=0, fill_color=INK, fill_opacity=1), Rectangle(width=.08, height=.26, stroke_width=0, fill_color=INK, fill_opacity=1)); return g.scale(s).move_to([x, y, 0])


class Longer(VoiceScene):
    T, sid = T, "s06_longer"

    def draw(self, pairs, t):
        """Lines run out together, each led by a point of light. pairs: (name, colour, line)."""
        ms = []
        for name, c, l in pairs:
            full = B[name]; d = glow_dot(A(X(0), Y(full[0])), .09, c).set_z_index(4); self.add(l, d)
            def step(q, a, full=full, c=c, d=d):
                v = 59 * a; n = np.r_[np.arange(int(v) + 1), v]; ys = np.interp(n, np.arange(60), full); q.become(polyline([(X(i), Y(j)) for i, j in zip(n, ys)], c, 6).set_z_index(2)); d.move_to(A(X(v), Y(ys[-1])))
            ms.append((UpdateFromAlphaFunc(l, step, rate_func=linear), d))
        self.play(*[m for m, _ in ms], run_time=t); self.play(*[FadeOut(d) for _, d in ms], run_time=.15)

    def construct(self):
        ax = VGroup(Line(A(X(0), Y(0)), A(X(60) + .1, Y(0)), stroke_width=2.5, color=SOFT), Line(A(X(0), Y(0)), A(X(0), Y(30) + .1), stroke_width=2.5, color=DIM)); xt = VGroup(*[label(str(v), X(v), Y(0) - .38, 24, DIM) for v in range(0, 61, 10)]); yt = VGroup(*[label(str(v), X(0) - .38, Y(v) - .09, 24, DIM) for v in (10, 20, 30)])
        gr = VGroup(*[Line(A(X(0), Y(v)), A(X(60), Y(v)), stroke_width=1.4, color="#363D50") for v in (10, 20, 30)]); xn, yn = label("words in the sentence", X(30), Y(0) - .87, 26, SOFT), typed(["translation score (BLEU)"], X(0) - .1, Y(30) + .35, 26, 0, SOFT)
        src = cite("Bahdanau et al. 2014, Figure 2"); self.play(FadeIn(ax, gr, xt, xn, yt, yn, src), run_time=.4); bl = VGroup(*[RoundedRectangle(width=.125, height=.2, corner_radius=.035, stroke_width=0, fill_color=SOFT, fill_opacity=1).move_to([X(v + .5), Y(0) + .24, 0]) for v in range(60)]); self.play(LaggedStart(*[FadeIn(b, shift=LEFT * .1) for b in bl], lag_ratio=.12), run_time=self.left("a2", "length", d=.2, least=1.5)); self.play(xn.animate(rate_func=there_and_back).set_color(GOLD), run_time=.9); self.on("a2", "translation", d=-.2)
        up = Rectangle(width=.2, height=Y(30) - Y(0), stroke_width=0, fill_color=[GOLD, BG], fill_opacity=.8, sheen_direction=DOWN).move_to([X(0) + .14, Y(15), 0]); self.play(GrowFromEdge(up, DOWN), yn.animate(rate_func=there_and_back).set_color(GOLD), run_time=1.1); self.play(FadeOut(up), run_time=.4); self.until(self.T["a3"] - .4); self.play(LaggedStart(*[FadeOut(b, shift=DOWN * .15) for b in bl], lag_ratio=.03), run_time=.6)
        one, two = line("RNNenc-50", INK), line("RNNsearch-50", GOLD); self.on("a3", "1", d=-.5); L1 = label("one suitcase", X(60) + 1.2, Y(6.4) - .09, 26, INK); self.draw([("RNNenc-50", INK, one)], self.left("a3", "gone", least=2.)); self.play(FadeIn(L1), run_time=.3)
        k = 20; dot = glow_dot(A(X(k), Y(B["RNNsearch-50"][k])), .1, GOLD); q = label("?", X(k) + .55, Y(27) + .0, 44, GOLD); self.play(FadeIn(dot, q), run_time=.3); self.play(Indicate(dot, color=GOLD, scale_factor=1.35), run_time=.7)
        # ---- looking back
        self.until(self.T["b1"] - .2); self.play(FadeOut(q, dot), run_time=.2); self.draw([("RNNsearch-50", GOLD, two)], self.left("b1", None, 0, 4.0, 2.)); L2 = label("looking back", X(60) + 1.2, Y(26.4) - .09, 26, GOLD); self.play(FadeIn(L2), run_time=.3)
        self.on("b2", "40", d=-.2); v = DashedLine(A(X(40), Y(0)), A(X(40), Y(26.8)), dash_length=.1, stroke_width=2.5, color=SOFT); bg = bag(X(40), Y(3.6)); self.play(Create(v), FadeIn(bg, shift=UP * .15), run_time=.5); f = [(glow_dot(A(X(40), Y(B[n][40])), .1, c), label(f"{B[n][40]:.0f}", X(40) + .5, Y(B[n][40]) + dy, 40, c)) for n, c, dy in (("RNNenc-50", INK, .12), ("RNNsearch-50", GOLD, .25))]
        self.on("b2", "14", d=-.1); self.play(FadeIn(*f[0]), run_time=.3); self.on("b2", "27", d=-.1); self.play(FadeIn(*f[1]), run_time=.3)
        # ---- the second pair
        self.until(self.T["c1"] + .3); self.play(*[FadeOut(m) for p in f for m in p], one.animate.set_stroke("#4C5366", 4), two.animate.set_stroke("#6B6748", 4), L1.animate.set_opacity(.0), L2.animate.set_opacity(.0), v.animate.set_opacity(.35), run_time=.5)
        h = label("trained on up to 50 words", X(60) - 2.2, Y(26.4) + .42, 24, SOFT); self.on("c2", "50", d=-.4); self.play(FadeIn(h), run_time=.35)
        three, four = line("RNNsearch-30", GOLD), line("RNNenc-30", INK); self.on("c3", "30", d=-.4); h2 = label("trained on up to 30 words", X(54), Y(20.6), 26, INK); self.play(FadeIn(h2), run_time=.35)
        self.draw([("RNNsearch-30", GOLD, three), ("RNNenc-30", INK, four)], self.left("c3", "though", least=1.8))
        e = [label(s, X(60) + 1.2, Y(y) - .09, 26, c) for s, y, c in (("looking back", 8.6, GOLD), ("one suitcase", 1.8, INK))]; self.play(FadeIn(*e), bg.animate.shift(DOWN * 0), run_time=.3); self.on("c3", "40", d=-.2); self.play(bg.animate.set_opacity(0), v.animate.set_opacity(1), run_time=.25); f = [(glow_dot(A(X(40), Y(B[n][40])), .1, c), label(f"{B[n][40]:.0f}", X(40) + .5, Y(B[n][40]) + .16, 40, c)) for n, c in (("RNNsearch-30", GOLD), ("RNNenc-30", INK))]; self.play(FadeIn(*f[0], *f[1]), run_time=.4)
        self.on("c4", "helps", d=-.3); self.play(*[m.animate(rate_func=there_and_back).set_stroke(width=11) for m in (two, three)], run_time=1.0); self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
