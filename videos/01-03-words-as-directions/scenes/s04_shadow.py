"""1.3, scene 4: the dot product as a shadow, then softmax. The arrows are ours; the arithmetic is in experiments/worked_numbers.py."""
from kit import *

T = dict(a1=0.4, a2=5.3, b1=10.5, b2=15.6, c1=19.2, d1=25.5, d2=30.7, d3=32.9, d4=38.5, d5=41.9, d6=44.1, e1=47.5, e2=53.4, e3=56.2, e4=63.4, e5=70.7)
END = 74.3
MUSIC = [(0, .3), (6, .5), (15, .1), (18, .6), (28, .4), (45, .6), (52, .4), (66, .7)]
GUESS = np.array([2., 1.]); L = np.linalg.norm(GUESS); TH = np.arctan2(1, 2)
ANS = {"mouse": (.4, 1.2), "ball": (1., -1.), "parliament": (-1.2, .4)}


class Shadow(TimedScene):
    def construct(self):
        O, u = np.array([-2.5, -1.55, 0]), 1.95; R = np.linalg.norm(ANS["mouse"]); th = ValueTracker(TH + .95); lit = ValueTracker(0); at = lambda v: O + u * np.array([v[0], v[1], 0]); g1 = GUESS / L
        vec = lambda: R * np.array([np.cos(th.get_value()), np.sin(th.get_value())]); score = lambda: float(vec() @ GUESS)
        base = DashedLine(at(-1.45 * g1), at(2.75 * g1), stroke_width=1.6, color=FAINT, dash_length=.1); G = arr(at((0, 0)), at(GUESS), INK, 13, .42); gl = label("guess", *(at(GUESS) + np.array([.55, .28, 0]))[:2], 38, INK)
        A = always_redraw(lambda: arr(O, at(vec()), SOFT, 11, .36)); al = always_redraw(lambda: label("mouse", *(at(vec() * (1 + .33 / R) + .30 * np.exp(-((th.get_value() - TH) / .4) ** 2) * np.array([-.447, .894])) + np.array([.0, -.02, 0]))[:2], 38, SOFT))
        # score bar with its zero in the middle
        bx, by, bu = 5.0, .42, .8; rail = VGroup(RoundedRectangle(width=.88, height=6 * bu + .2, corner_radius=.1, stroke_color=DIM, stroke_width=1.6).move_to([bx, by, 0]), Line([bx - .62, by, 0], [bx + .5, by, 0], stroke_width=2.5, color=INK), words("0", 32, DIM).move_to([bx - .85, by, 0]), label("score", bx, 3.15, 40, INK))
        def fill():
            s = np.clip(score(), -3, 3) * lit.get_value(); h = max(.01, abs(s) * bu); return VGroup(Rectangle(width=.70, height=h, stroke_width=0, fill_color=INK, fill_opacity=.95 if s >= 0 else .5).move_to([bx, by + np.sign(s) * h / 2, 0]), words(f"{0 if abs(s) < .05 else s:.1f}".replace("-", "−"), 38, INK, "SEMIBOLD").move_to([bx + 1.12, by + s * bu, 0]))
        F = always_redraw(fill); ill = tag("illustration: two dimensions, invented arrows")
        self.play(FadeIn(base), GrowArrow(G), FadeIn(gl), FadeIn(ill), run_time=.5); self.until(T["a1"] + .8); self.play(FadeIn(A), FadeIn(al), run_time=.5)
        self.until(T["a1"] + 2.2); self.play(th.animate(rate_func=there_and_back).set_value(TH + 1.5), run_time=1.9)

        # ---- a light, and the shadow it casts
        n = np.array([-g1[1], g1[0]]); top = 1.85
        def light():
            k = lit.get_value(); g = VGroup(); v = vec(); p = float(v @ g1); q = float(v @ n)
            for s in np.linspace(-1.4, 2.2, 22):
                stop = 0
                if min(0, p) < s < max(0, p) and q > 0: stop = q * s / p if abs(p) > .02 else 0
                g.add(Line(at(s * g1 + top * n), at(s * g1 + (top - (top - stop) * min(1, k * 1.2)) * n), stroke_width=2, color="#FFF3C9", stroke_opacity=.20 * k))
            bar = Line(at(-1.45 * g1 + top * n), at(2.25 * g1 + top * n), stroke_width=7, color="#FFF3C9", stroke_opacity=.75 * k); g.add(bar)
            if abs(p) > .012: g.add(Line(at(v), at(p * g1), stroke_width=2, color=GOLD, stroke_opacity=.7 * k), Line(at((0, 0)), at(p * g1), stroke_width=26, color=GOLD, stroke_opacity=(.85 if p > 0 else .42) * k))
            else: g.add(Dot(O, .09, color=GOLD, fill_opacity=k))
            return g
        S = always_redraw(light); self.until(T["a2"]); self.add(base, G, gl, S, A, al); self.play(lit.animate.set_value(1), run_time=1.4)
        sl = always_redraw(lambda: label("shadow", *(at(.5 * float(vec() @ g1) * g1 - .30 * n) + np.array([.25, -.3, 0]))[:2], 36, GOLD)); self.until(T["a2"] + 2.6); self.play(FadeIn(sl), run_time=.4)
        self.until(T["a2"] + 3.6); self.play(FadeIn(rail), FadeIn(F), run_time=.5)
        self.until(T["b1"] - .3); self.play(th.animate(rate_func=smooth).set_value(TH + .035), run_time=1.5)
        self.until(T["b1"] + 2.9); self.play(FadeOut(sl), th.animate(rate_func=linear).set_value(TH + 1.15), run_time=1.6); hold = ValueTracker(0)
        self.until(T["c1"] - .35); self.play(th.animate(rate_func=rate_functions.ease_out_quad).set_value(TH + PI / 2), run_time=.8)
        ra = VGroup(Line(at(.22 * g1), at(.22 * g1 + .22 * n), stroke_width=3, color=INK), Line(at(.22 * n), at(.22 * g1 + .22 * n), stroke_width=3, color=INK)); self.play(Create(ra), run_time=.35)
        self.until(T["c1"] + 2.2); self.play(FadeOut(ra), th.animate(rate_func=smooth).set_value(TH + 2.55), run_time=1.8)

        # ---- length of the shadow, times length of the arrow
        self.until(T["d1"] - .5); self.play(th.animate(rate_func=smooth).set_value(np.arctan2(1.2, .4)), run_time=1.0); self.play(FadeOut(ill), run_time=.2)
        fy = -3.15; f1 = VGroup(label("0.89", -5.5, fy, 50, GOLD), label("×", -4.15, fy, 50, DIM), label("2.24", -2.8, fy, 50, INK), label("=", -1.45, fy, 50, DIM), label("2.0", -.3, fy, 50, INK, "BOLD")); d1 = VGroup(label("shadow", -5.5, fy - .46, 26, SOFT), label("guess", -2.8, fy - .46, 26, SOFT))
        self.until(T["d1"] + .9); self.play(FadeIn(f1[0]), FadeIn(d1[0]), run_time=.6); self.until(T["d1"] + 1.8); self.play(FadeIn(f1[1:3]), FadeIn(d1[1]), run_time=.5); self.play(FadeIn(f1[3:]), run_time=.4)
        self.until(T["d1"] + 3.7); dp = label("dot product", 3.3, fy, 50, GOLD); self.play(FadeIn(dp, shift=LEFT * .2), run_time=.4)

        # ---- the same number without measuring anything
        self.until(T["d2"] + .5); self.play(FadeOut(f1), FadeOut(d1), FadeOut(dp), run_time=.4); self.until(T["d3"] + .2); c1 = label("(2, 1)", *(at(GUESS) + np.array([.60, -.36, 0]))[:2], 36, INK); c2 = label("(0.4, 1.2)", *(at(vec()) + np.array([-1.2, -.05, 0]))[:2], 36, SOFT); self.play(FadeIn(c1, scale=1.3), run_time=.4); self.until(T["d3"] + 2.0); self.play(FadeIn(c2, scale=1.3), run_time=.4)
        def product(p, q, r, x, c="SEMIBOLD"): return VGroup(*[label(s, x + 1.24 * d, fy, 46, col, w) for s, d, col, w in ((p, 0, INK, c), ("×", .38, DIM, c), (q, 1.02, SOFT, c), ("=", 1.68, DIM, c), (r, 2.35, INK, "BOLD"))])
        m1, m2 = product("2", "0.4", "0.8", -6.4), product("1", "1.2", "1.2", -2.15); self.until(T["d4"]); self.play(TransformFromCopy(c1, m1[0]), TransformFromCopy(c2, m1[2]), FadeIn(m1[1]), run_time=.8); self.until(T["d4"] + 1.9); self.play(FadeIn(m1[3:], shift=LEFT * .2), run_time=.4)
        self.until(T["d5"]); self.play(TransformFromCopy(c1, m2[0]), TransformFromCopy(c2, m2[2]), FadeIn(m2[1]), run_time=.6); self.play(FadeIn(m2[3:], shift=LEFT * .2), run_time=.4)
        self.until(T["d6"] - .1); tot = VGroup(label("0.8", 2.6, fy, 46, INK, "BOLD"), label("+", 3.42, fy, 46, DIM), label("1.2", 4.24, fy, 46, INK, "BOLD"), label("=", 5.06, fy, 46, DIM), label("2", 5.75, fy, 60, GOLD, "BOLD")); self.play(TransformFromCopy(m1[4], tot[0]), TransformFromCopy(m2[4], tot[2]), FadeIn(tot[1]), FadeIn(tot[3:]), run_time=.6); f2 = VGroup(m1, m2, tot)
        self.play(ShowPassingFlash(Line(tot[4].get_top(), [bx + .2, by + 2 * bu, 0], stroke_width=4, color=GOLD), time_width=.5), run_time=.7); self.until(T["d6"] + 1.25); self.play(ShowPassingFlash(Line(O, at(.894 * g1), stroke_width=24, color="#FFFFFF"), time_width=.7), run_time=.9)

        # ---- one score for every possible next word
        self.until(T["e1"] - 1.15); self.play(*[FadeOut(o) for o in (f2, c1, c2, S, rail, F, base)], run_time=.5); self.play(FadeIn(ill), run_time=.2)
        others = VGroup(*[VGroup(arr(O, at(ANS[w]), SOFT, 11, .36), label(w, *(at(np.array(ANS[w]) * 1.27) + np.array(d))[:2], 36, SOFT)) for w, d in (("ball", (.35, .55, 0)), ("parliament", (-.1, .02, 0)))]); self.play(*[AnimationGroup(GrowArrow(o[0]), FadeIn(o[1])) for o in others], gl.animate.shift(LEFT * 1.0 + UP * .35), run_time=.6)
        zy, su = -.35, 1.22; X = {"mouse": 2.8, "ball": 4.1, "parliament": 5.65}; zero = Line([2.1, zy, 0], [6.6, zy, 0], stroke_width=3, color=DIM); self.play(Create(zero), run_time=.3); sc, sn = VGroup(), VGroup()
        for w, v, t in (("mouse", 2, .45), ("ball", 1, 1.95), ("parliament", -2, 4.4)):
            self.until(T["e1"] + t); r = Rectangle(width=.92, height=abs(v) * su, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X[w], zy + v * su / 2, 0]); nm = label(w, X[w], zy + (-.45 if v > 0 else .22), 26, SOFT); num = words(str(v).replace("-", "−"), 42, INK, "BOLD").move_to([X[w], zy + v * su + (.38 if v > 0 else -.38), 0])
            self.play(GrowFromEdge(r, DOWN if v > 0 else UP), FadeIn(nm), FadeIn(num), run_time=.5); sc.add(r); sn.add(VGroup(nm, num))
        lo = label("logits", 4.2, 3.1, 42, GOLD); self.play(FadeIn(lo), run_time=.3)

        # ---- each point multiplies the odds
        self.until(T["e2"] - .25); keep = set(VGroup(zero, sc, sn, lo, ill).get_family()); left = [o for o in self.mobjects if o not in keep]; self.play(*[FadeOut(o) for o in left], *[o.animate.shift(LEFT * 8.7) for o in (zero, sc, sn, lo)], run_time=.7); SX = -8.9
        steps = VGroup(); col = (.5, 2.3, 4.1, 5.85)
        for k in range(4): steps.add(label(f"{k}" if k else "0", col[k], 1.45, 60, INK), *( [arr([col[k - 1] + .45, 1.68, 0], [col[k] - .45, 1.68, 0], DIM, 5, .22)] if k else []))
        hd = label("score", -.95, 1.5, 34, DIM); hd2 = label("odds", -.95, -.75, 34, DIM); p2 = VGroup(*[label(str(2 ** k), col[k], -.8, 54, INK) for k in range(4)]); m2 = VGroup(*[label("×2", (col[k] + col[k + 1]) / 2, .35, 42, GOLD) for k in range(3)])
        self.play(FadeIn(steps), FadeIn(hd), run_time=.4); self.play(FadeIn(hd2), LaggedStart(*[AnimationGroup(FadeIn(p2[k]), *([FadeIn(m2[k - 1])] if k else [])) for k in range(4)], lag_ratio=.4), run_time=1.3)
        self.until(T["e3"] + 1.1); pe = VGroup(*[label(s, col[k], -.8, 54, INK) for k, s in enumerate(("1", "2.7", "7.4", "20.1"))]); me = VGroup(*[label("×2.7", (col[k] + col[k + 1]) / 2, .35, 42, GOLD) for k in range(3)]); self.play(FadeOut(p2, shift=UP * .2), FadeOut(m2), FadeIn(pe, shift=UP * .2), FadeIn(me), run_time=.6)
        self.until(T["e3"] + 2.6); en = label("e = 2.718…", 3.1, -2.6, 58, GOLD); self.play(FadeIn(en), run_time=.4)

        # ---- raise, then divide
        self.until(T["e3"] + 4.6); self.play(*[FadeOut(o) for o in (steps, hd, hd2, pe, me, en)], run_time=.4); EX = {"mouse": 7.39, "ball": 2.72, "parliament": .135}; eu = .64; ex, et = VGroup(), VGroup(); by2 = zy - 2.5; cxs = {"mouse": -1.15, "ball": .05, "parliament": 1.6}
        a1 = arr([-3.45, 3.25, 0], [-1.6, 3.25, 0], DIM, 6, .24); z2 = Line([-1.7, by2, 0], [2.6, by2, 0], stroke_width=2, color=DIM); hh = label("e to the score", .15, 3.1, 34, GOLD); self.play(FadeIn(z2), FadeIn(hh), FadeIn(a1), run_time=.3)
        for i, w in enumerate(EX):
            h = max(.05, EX[w] * eu); r = Rectangle(width=.88, height=h, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([cxs[w], by2 + h / 2, 0]); ex.add(r); et.add(VGroup(words(f"{EX[w]:.1f}", 38, INK, "BOLD").move_to([cxs[w], by2 + h + .34, 0]), label(w, cxs[w], by2 - .44, 25, SOFT)))
        self.play(LaggedStart(*[TransformFromCopy(sc[i], ex[i]) for i in range(3)], lag_ratio=.25), LaggedStart(*[FadeIn(t) for t in et], lag_ratio=.35), run_time=1.6)
        self.until(T["e4"] + .1); PR = {"mouse": .721, "ball": .265, "parliament": .013}; cx = 3.55; y = by2; H = 5.1; st = VGroup(); a2 = arr([1.7, 3.25, 0], [2.4, 3.25, 0], DIM, 6, .24)
        for w, o in zip(PR, (.95, .62, .95)): h = PR[w] * H; st.add(Rectangle(width=1.3, height=max(.05, h - .03), stroke_width=0, fill_color=INK, fill_opacity=o).move_to([cx, y + h / 2, 0])); y += h
        self.play(FadeIn(a2), LaggedStart(*[TransformFromCopy(ex[i], st[i]) for i in range(3)], lag_ratio=.15), run_time=1.0)
        for i, (w, s, t) in enumerate((("mouse", "72%", 2.6), ("ball", "27%", 4.3), ("parliament", "1%", 5.7))): self.until(T["e4"] + t); self.play(FadeIn(typed([f"{s}  {w}"], cx + .82, st[i].get_center()[1] - .1 + (.06 if i == 2 else 0), 27, 0, INK)[0]), run_time=.3)
        self.until(T["e5"] + .7); so = label("softmax", cx + .2, 3.1, 42, GOLD); self.play(FadeIn(so, scale=1.1), run_time=.5); self.play(LaggedStart(pop(sc, 1.05), pop(ex, 1.05), pop(st, 1.05), lag_ratio=.5), run_time=1.4)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
