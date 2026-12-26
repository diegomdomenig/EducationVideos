"""1.3, scene 4b: the dot product as a shadow, then softmax. The arrows are ours; the arithmetic is in experiments/worked_numbers.py."""
from kit import *

T = dict(a1=0.4, a2=3.5, b1=6.7, c1=12.1, d1=20.1, d2=21.6, d3=22.7, e1=26.7, e2=30.3, f1=32.1, f2=34.4, f3=37.0, f4=41.1, f5=43.8, f6=48.8, f7=50.1, g1=51.6, g2=54.6, g3=56.2, g4=57.8, g5=59.8, g6=62.3, g7=64.1, h1=67.3, h2=70.5, h3=75.5, h4=79.8, h5=81.7, h6=85.2)
END = 91.3
MUSIC = [(0, .3), (6, .4), (13, .6), (18, .1), (21, .7), (29, .4), (42, .6), (47, .2), (60, .5), (72, .8), (82, .5)]
GUESS = np.array([2., 1.]); L = np.linalg.norm(GUESS); TH = np.arctan2(1, 2)
ANS = {"mouse": (.4, 1.2), "ball": (1., -1.), "parliament": (-1.2, .4)}


class Shadow(TimedScene):
    def construct(self):
        O, u = np.array([-2.5, -1.55, 0]), 1.95; R = np.linalg.norm(ANS["mouse"]); th = ValueTracker(TH + .95); lit = ValueTracker(0); at = lambda v: O + u * np.array([v[0], v[1], 0]); g1 = GUESS / L
        vec = lambda: R * np.array([np.cos(th.get_value()), np.sin(th.get_value())]); score = lambda: float(vec() @ GUESS)
        base = DashedLine(at(-1.45 * g1), at(2.75 * g1), stroke_width=1.6, color=FAINT, dash_length=.1); G = arr(at((0, 0)), at(GUESS), INK, 9, .32); gl = label("guess", *(at(GUESS) + np.array([.42, .22, 0]))[:2], 28, INK)
        A = always_redraw(lambda: arr(O, at(vec()), SOFT, 7, .27)); al = always_redraw(lambda: label("mouse", *(at(vec() * (1 + .33 / R) + .30 * np.exp(-((th.get_value() - TH) / .4) ** 2) * np.array([-.447, .894])) + np.array([.0, -.1, 0]))[:2], 28, SOFT))
        # score bar with its zero in the middle
        bx, by, bu = 5.45, -.15, .98; rail = VGroup(RoundedRectangle(width=.62, height=6 * bu + .2, corner_radius=.1, stroke_color=DIM, stroke_width=1.6).move_to([bx, by, 0]), Line([bx - .5, by, 0], [bx + .42, by, 0], stroke_width=2.5, color=INK), words("0", 23, DIM).move_to([bx - .72, by, 0]), label("score", bx, 3.12, 27, INK))
        def fill():
            s = np.clip(score(), -3, 3) * lit.get_value(); h = max(.01, abs(s) * bu); return VGroup(Rectangle(width=.46, height=h, stroke_width=0, fill_color=INK, fill_opacity=.95 if s >= 0 else .5).move_to([bx, by + np.sign(s) * h / 2, 0]), words(f"{0 if abs(s) < .05 else s:.1f}".replace("-", "−"), 27, INK, "SEMIBOLD").move_to([bx + .92, by + s * bu, 0]))
        F = always_redraw(fill); ill = tag("illustration: two dimensions, invented arrows")
        self.play(FadeIn(base), GrowArrow(G), FadeIn(gl), FadeIn(ill), run_time=.5); self.until(T["a1"] + 1.4); self.play(FadeIn(A), FadeIn(al), run_time=.5)
        self.until(T["a2"] + .3); self.play(th.animate(rate_func=there_and_back).set_value(TH + 1.5), run_time=1.9)

        # ---- a light, and the shadow it casts
        n = np.array([-g1[1], g1[0]]); top = 1.85
        def light():
            k = lit.get_value(); g = VGroup(); v = vec(); p = float(v @ g1); q = float(v @ n)
            for s in np.linspace(-1.4, 2.2, 22):
                stop = 0
                if min(0, p) < s < max(0, p) and q > 0: stop = q * s / p if abs(p) > .02 else 0
                g.add(Line(at(s * g1 + top * n), at(s * g1 + (top - (top - stop) * min(1, k * 1.2)) * n), stroke_width=2, color="#FFF3C9", stroke_opacity=.20 * k))
            bar = Line(at(-1.45 * g1 + top * n), at(2.25 * g1 + top * n), stroke_width=7, color="#FFF3C9", stroke_opacity=.75 * k); g.add(bar)
            if abs(p) > .012: g.add(Line(at(v), at(p * g1), stroke_width=2, color=GOLD, stroke_opacity=.7 * k), Line(at((0, 0)), at(p * g1), stroke_width=19, color=GOLD, stroke_opacity=(.85 if p > 0 else .42) * k))
            else: g.add(Dot(O, .09, color=GOLD, fill_opacity=k))
            return g
        S = always_redraw(light); self.until(T["b1"]); self.add(base, G, gl, S, A, al); self.play(lit.animate.set_value(1), run_time=1.4)
        sl = always_redraw(lambda: label("shadow", *(at(.5 * float(vec() @ g1) * g1 - .30 * n) + np.array([.15, -.12, 0]))[:2], 25, GOLD)); self.until(T["b1"] + 2.7); self.play(FadeIn(sl), run_time=.4)
        self.until(T["b1"] + 3.4); self.play(FadeIn(rail), FadeIn(F), run_time=.5)
        self.until(T["c1"] - .1); self.play(th.animate(rate_func=smooth).set_value(TH + .035), run_time=1.5)
        self.until(T["c1"] + 3.6); self.play(FadeOut(sl), th.animate(rate_func=linear).set_value(TH + 1.15), run_time=1.6); hold = ValueTracker(0)
        self.until(T["d1"] - .35); self.play(th.animate(rate_func=rate_functions.ease_out_quad).set_value(TH + PI / 2), run_time=.8)
        ra = VGroup(Line(at(.22 * g1), at(.22 * g1 + .22 * n), stroke_width=3, color=INK), Line(at(.22 * n), at(.22 * g1 + .22 * n), stroke_width=3, color=INK)); self.play(Create(ra), run_time=.35)
        self.until(T["d3"]); self.play(FadeOut(ra), th.animate(rate_func=smooth).set_value(TH + 2.55), run_time=1.8)

        # ---- length of the shadow, times length of the arrow
        self.until(T["e1"] - .5); self.play(th.animate(rate_func=smooth).set_value(np.arctan2(1.2, .4)), run_time=1.0); self.play(FadeOut(ill), run_time=.2)
        fy = -3.3; f1 = VGroup(label("0.89", -4.4, fy, 33, GOLD), label("×", -3.25, fy, 33, DIM), label("2.24", -2.1, fy, 33, INK), label("=", -.95, fy, 33, DIM), label("2.0", -.1, fy, 33, INK, "BOLD")); d1 = VGroup(label("shadow", -4.4, fy - .38, 20, DIM), label("guess", -2.1, fy - .38, 20, DIM))
        self.until(T["e1"] + .7); self.play(FadeIn(f1[0]), FadeIn(d1[0]), run_time=.6); self.until(T["e1"] + 1.9); self.play(FadeIn(f1[1:3]), FadeIn(d1[1]), run_time=.5); self.play(FadeIn(f1[3:]), run_time=.4)
        self.until(T["e2"] + .3); dp = label("dot product", 2.2, fy, 34, GOLD); self.play(FadeIn(dp, shift=LEFT * .2), run_time=.4)

        # ---- the same number without measuring anything
        self.until(T["f1"]); self.play(FadeOut(f1), FadeOut(d1), FadeOut(dp), run_time=.4); c1 = label("(2, 1)", *(at(GUESS) + np.array([.45, -.28, 0]))[:2], 27, INK); c2 = label("(0.4, 1.2)", *(at(vec()) + np.array([-1.05, -.05, 0]))[:2], 27, SOFT); self.play(FadeIn(c1), FadeIn(c2), run_time=.4)
        parts = [("2", -5.0, INK), ("×", -4.62, DIM), ("0.4", -3.98, SOFT), ("+", -3.3, DIM), ("1", -2.75, INK), ("×", -2.4, DIM), ("1.2", -1.78, SOFT), ("=", -1.1, DIM), ("2.0", -.4, INK)]; f2 = VGroup(*[label(s, x, fy, 34, c, "BOLD" if k == 8 else "SEMIBOLD") for k, (s, x, c) in enumerate(parts)])
        self.until(T["f2"] - .1); self.play(FadeIn(f2[:3]), run_time=.5); self.play(FadeIn(f2[3:7]), run_time=.6); self.until(T["f2"] + 1.6); self.play(FadeIn(f2[7:]), pop(f2[8], 1.3), run_time=.5); self.play(ShowPassingFlash(Line(f2[8].get_right(), [bx - .3, by + 2 * bu, 0], stroke_width=3, color=INK), time_width=.4), run_time=.7)
        # a neuron from 1.2 does exactly this
        self.until(T["f4"]); nx, ny = 2.75, -1.2; nd = node(nx, ny, .40); w1, w2 = Line([nx - .85, ny - 1.55, 0], [nx - .2, ny - .37, 0], stroke_width=2.5, color=DIM), Line([nx + .85, ny - 1.55, 0], [nx + .2, ny - .37, 0], stroke_width=2.5, color=DIM)
        pill = lambda s, p: VGroup(RoundedRectangle(width=.62, height=.38, corner_radius=.18, stroke_color=INK, stroke_width=1.6, fill_color=BG, fill_opacity=1), words(s, 20, INK, "SEMIBOLD")).move_to(p); N = VGroup(w1, w2, nd, pill("×2", w1.get_center()), pill("×1", w2.get_center()), label("0.4", nx - .95, ny - 1.90, 23, SOFT), label("1.2", nx + .95, ny - 1.90, 23, SOFT)); nv = words("2.0", 24, INK, "BOLD").move_to(nd)
        self.play(FadeIn(N, shift=LEFT * .2), run_time=.5); self.play(ShowPassingFlash(VGroup(w1, w2).copy().set_stroke(INK, 6), time_width=.5), run_time=.6); self.play(FadeIn(nv, scale=1.4), run_time=.3)
        self.until(T["f5"] + 2.0); self.play(ShowPassingFlash(Line(O, at(.894 * g1), stroke_width=24, color="#FFFFFF"), time_width=.7), run_time=1.6)

        # ---- one score for every possible next word
        self.until(T["g1"] - .3); self.play(*[FadeOut(o) for o in (N, nv, f2, c1, c2, S, rail, F, base)], run_time=.5); self.play(FadeIn(ill), run_time=.2)
        others = VGroup(*[VGroup(arr(O, at(ANS[w]), SOFT, 7, .27), label(w, *(at(np.array(ANS[w]) * 1.27) + np.array(d))[:2], 28, SOFT)) for w, d in (("ball", (.35, .55, 0)), ("parliament", (-.1, .02, 0)))]); self.play(*[AnimationGroup(GrowArrow(o[0]), FadeIn(o[1])) for o in others], gl.animate.shift(LEFT * .75 + UP * .28), run_time=.6)
        zy, su = -.55, .95; X = {"mouse": 3.0, "ball": 4.35, "parliament": 5.8}; zero = Line([2.3, zy, 0], [6.5, zy, 0], stroke_width=2, color=DIM); self.play(Create(zero), run_time=.3); sc, sn = VGroup(), VGroup()
        for w, v, t in (("mouse", 2, "g2"), ("ball", 1, "g3"), ("parliament", -2, "g4")):
            self.until(T[t]); r = Rectangle(width=.62, height=abs(v) * su, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X[w], zy + v * su / 2, 0]); nm = label(w, X[w], zy + (-.38 if v > 0 else .2), 23, SOFT); num = words(str(v).replace("-", "−"), 30, INK, "BOLD").move_to([X[w], zy + v * su + (.3 if v > 0 else -.3), 0])
            self.play(GrowFromEdge(r, DOWN if v > 0 else UP), FadeIn(nm), FadeIn(num), run_time=.5); sc.add(r); sn.add(VGroup(nm, num))
        self.until(T["g5"] + 1.0); lo = label("logits", 4.35, 2.65, 34, GOLD); self.play(FadeIn(lo), run_time=.4); self.until(T["g7"]); self.play(pop(VGroup(sc[2], sn[2][1]), 1.12), run_time=.8)

        # ---- each point multiplies the odds
        self.until(T["h1"] - .1); keep = set(VGroup(zero, sc, sn, lo, ill).get_family()); left = [o for o in self.mobjects if o not in keep]; self.play(*[FadeOut(o) for o in left], *[o.animate.shift(LEFT * 8.9) for o in (zero, sc, sn, lo)], run_time=.7); SX = -8.9
        steps = VGroup(); col = (.45, 1.95, 3.45, 4.95)
        for k in range(4): steps.add(label(f"{k}" if k else "0", col[k], 1.35, 40, INK), *( [arr([col[k - 1] + .35, 1.50, 0], [col[k] - .35, 1.50, 0], DIM, 3, .15)] if k else []))
        hd = label("score", -.8, 1.35, 24, DIM); hd2 = label("odds", -.8, -.25, 24, DIM); p2 = VGroup(*[label(str(2 ** k), col[k], -.25, 40, INK) for k in range(4)]); m2 = VGroup(*[label("×2", (col[k] + col[k + 1]) / 2, .5, 27, GOLD) for k in range(3)])
        self.play(FadeIn(steps), FadeIn(hd), run_time=.4); self.until(T["h1"] + 1.1); self.play(FadeIn(hd2), LaggedStart(*[AnimationGroup(FadeIn(p2[k]), *([FadeIn(m2[k - 1])] if k else [])) for k in range(4)], lag_ratio=.4), run_time=1.3)
        self.until(T["h2"] + 1.6); pe = VGroup(*[label(s, col[k], -.25, 40, INK) for k, s in enumerate(("1", "2.7", "7.4", "20.1"))]); me = VGroup(*[label("×2.7", (col[k] + col[k + 1]) / 2, .5, 27, GOLD) for k in range(3)]); self.play(FadeOut(p2, shift=UP * .2), FadeOut(m2), FadeIn(pe, shift=UP * .2), FadeIn(me), run_time=.6)
        self.until(T["h2"] + 3.5); en = label("e = 2.718…", 2.7, -1.45, 34, GOLD); self.play(FadeIn(en), run_time=.4)

        # ---- raise, then divide
        self.until(T["h3"]); self.play(*[FadeOut(o) for o in (steps, hd, hd2, pe, me, en)], run_time=.4); EX = {"mouse": 7.39, "ball": 2.72, "parliament": .135}; eu = .52; ex, et = VGroup(), VGroup(); by2 = zy - 1.9; cxs = {"mouse": -1.0, "ball": .3, "parliament": 1.75}
        a1 = arr([-3.35, 2.77, 0], [-1.35, 2.77, 0], DIM, 4, .18); z2 = Line([-1.55, by2, 0], [2.4, by2, 0], stroke_width=2, color=DIM); hh = label("e to the score", .35, 2.65, 30, GOLD); self.play(FadeIn(z2), FadeIn(hh), FadeIn(a1), run_time=.3)
        for i, w in enumerate(EX):
            h = max(.05, EX[w] * eu); r = Rectangle(width=.62, height=h, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([cxs[w], by2 + h / 2, 0]); ex.add(r); et.add(VGroup(words(f"{EX[w]:.1f}", 28, INK, "BOLD").move_to([cxs[w], by2 + h + .28, 0]), label(w, cxs[w], by2 - .38, 23, SOFT)))
        self.play(LaggedStart(*[TransformFromCopy(sc[i], ex[i]) for i in range(3)], lag_ratio=.25), LaggedStart(*[FadeIn(t) for t in et], lag_ratio=.35), run_time=1.6)
        self.until(T["h4"] + .25); PR = {"mouse": .721, "ball": .265, "parliament": .013}; cx = 3.85; y = by2; H = 4.55; st = VGroup(); a2 = arr([1.75, 2.77, 0], [2.75, 2.77, 0], DIM, 4, .18)
        for w, o in zip(PR, (.95, .62, .95)): h = PR[w] * H; st.add(Rectangle(width=1.15, height=max(.05, h - .03), stroke_width=0, fill_color=INK, fill_opacity=o).move_to([cx, y + h / 2, 0])); y += h
        self.play(FadeIn(a2), LaggedStart(*[TransformFromCopy(ex[i], st[i]) for i in range(3)], lag_ratio=.15), run_time=1.0)
        for i, (w, s, t) in enumerate((("mouse", "72%", 0), ("ball", "27%", .83), ("parliament", "1%", 1.57))): self.until(T["h5"] + t); self.play(FadeIn(typed([f"{s}  {w}"], cx + .75, st[i].get_center()[1] - .1 + (.06 if i == 2 else 0), 25, 0, INK)[0]), run_time=.3)
        self.until(T["h6"] + .6); so = label("softmax", cx, 2.65, 36, GOLD); self.play(FadeIn(so, scale=1.1), run_time=.5); self.until(T["h6"] + 2.2); self.play(LaggedStart(pop(sc, 1.05), pop(ex, 1.05), pop(st, 1.05), lag_ratio=.5), run_time=2.0)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
