"""2.2, scene 9: every word asks at once, written as one line of algebra."""
from kit import *

T = dict(a1=0.4, a2=6.7, a3=8.9, b1=15.2, b2=22.8, c1=25.9, c2=31.3, c3=36.1, c4=41.2, d1=43.2, d2=47.2, d3=52.3, d4=56.5, d5=61.7, e1=65.5, e2=69.5)
END = 75.2
MUSIC = [(0, .4), (14, .6), (26, .7), (40, .4), (58, .5)]
C, GX, GY = .66, -2.2, .25         # size of a cell, and the left and top edges of the 5 x 5 grid


class Grid(TimedScene):
    def construct(self):
        w = cues("s09_grid", T); ill = tag(); X = np.linspace(-5.2, 5.2, 5); tl = VGroup(*[tile(s, x, .6, GOLD if k == 4 else INK, 46, 1.05) for k, (s, x) in enumerate(zip(FIVE, X))]); self.play(FadeIn(tl), FadeIn(ill), run_time=.45)
        mk = lambda v, col, x, y, on=False: VGroup(*[VGroup(Rectangle(width=C, height=C, stroke_color=col, stroke_width=1.6, fill_color=mixc(PANEL, col, .42 if on else .16), fill_opacity=1), words(num(a), 22, INK, "SEMIBOLD")).move_to([x + (j + .5) * C, y, 0]) for j, a in enumerate(v)])
        qs, ks, vs = (VGroup(*[mk(v, col, x - C, y, k == 4) for k, (v, x) in enumerate(zip(CUP[n], X))]) for n, col, y in (("q", ORANGE, -.75), ("k", TEAL, -.6), ("v", VIOLET, -1.4)))
        [q.scale(1.5) for q in qs]
        self.until(w("a1", "every", d=-.3)); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .3) for q in qs], lag_ratio=.12), run_time=.8); self.until(w("a1", "same", d=-.2)); self.play(*[pop(q, 1.12) for q in qs], run_time=.6)
        self.until(w("a2", "stacking", d=-.5)); ry = lambda k: GY - (k + .5) * C; NX = GX - 2 * C - .35; nm = VGroup(*[typed([s], 0, ry(k) - .1, 25, 0, GOLD if k == 4 else INK)[0] for k, s in enumerate(FIVE)]); [t.shift(RIGHT * (NX - .25 - t.get_right()[0])) for t in nm]
        Q = VGroup(*[mk(v, ORANGE, NX, ry(k), k == 4) for k, v in enumerate(CUP["q"])]); K = VGroup(*[mk(v, TEAL, 1.0, ry(k), k == 4) for k, v in enumerate(CUP["k"])]); V = VGroup(*[mk(v, VIOLET, 3.6, ry(k), k == 4) for k, v in enumerate(CUP["v"])]); nq, nk, nv = label("Q", NX + C, GY + .2, 40, ORANGE), label("K", 1.0 + C, GY + .2, 40, TEALTEXT), label("V", 3.6 + C, GY + .2, 40, VIOLET)
        self.until(w("a3", "queries", d=-.3)); self.play(ReplacementTransform(qs, Q), FadeOut(tl), FadeIn(nm), run_time=1.0); self.until(w("a3", "q", d=-.2)); self.play(FadeIn(nq), run_time=.3);
        self.until(w("a3", "keys", d=-.4)); self.play(FadeIn(K, shift=UP * .3), FadeIn(nk), run_time=.5); self.until(w("a3", "values", d=-.3)); self.play(FadeIn(V, shift=UP * .3), FadeIn(nv), run_time=.5)

        # ---- K on its side, above the grid
        KT = VGroup(*[VGroup(*[VGroup(Rectangle(width=C, height=C, stroke_color=TEAL, stroke_width=1.6, fill_color=mixc(PANEL, TEAL, .42 if k == 4 else .16), fill_opacity=1), words(num(a), 22, INK, "SEMIBOLD")).move_to([GX + (k + .5) * C, GY + .22 + (1.5 - j) * C, 0]) for j, a in enumerate(v)]) for k, v in enumerate(CUP["k"])])
        self.until(w("b1", "side", d=-1.1)); nkt = label("K on its side", GX + 5 * C + 1.15, GY + .22 + C - .1, 25, TEALTEXT); self.play(FadeOut(V), FadeOut(nv), FadeOut(nk), run_time=.25); self.play(ReplacementTransform(K, KT), run_time=1.0); self.play(FadeIn(nkt), run_time=.25)
        def square(i, j, v, share=False, text=False):
            f = min(1, v) if share else np.clip((v + 5) / 9, 0, 1); return VGroup(Rectangle(width=C, height=C, stroke_color="#4A5268", stroke_width=1.2, fill_color=mixc(PANEL, "#FFF6DA", .04 + (.86 if share else .55) * f), fill_opacity=1), *([words(f"{100 * v:.0f}%" if share else num(v), 18 if share else 23, "#14161E" if share and v > .45 else INK, "BOLD")] if text else [])).move_to([GX + (j + .5) * C, ry(i), 0])
        sc = [[square(i, j, CUP["scores"][i][j], False, i == 4) for j in range(5)] for i in range(5)]; frame = Rectangle(width=5 * C, height=5 * C, stroke_color="#4A5268", stroke_width=2).move_to([GX + 2.5 * C, GY - 2.5 * C, 0]); self.play(Create(frame), run_time=.3)
        self.until(w("b1", "every", d=-.3)); hot = SurroundingRectangle(Q[4], color=GOLD, buff=.03, stroke_width=4); self.play(Create(hot), run_time=.3)
        for j in range(5): self.play(FadeIn(sc[4][j]), pop(KT[j], 1.06), run_time=.32)
        self.until(w("b1", "25", d=-.3)); self.play(LaggedStart(*[AnimationGroup(*[FadeIn(sc[i][j]) for j in range(5)]) for i in (3, 2, 1, 0)], lag_ratio=.3), run_time=1.0)
        self.until(w("b2", "bottom", d=-.2)); rw = SurroundingRectangle(VGroup(*sc[4]), color=GOLD, buff=.03, stroke_width=4); self.play(ReplacementTransform(hot, rw), run_time=.5)

        # ---- shares, then the weighted sums
        sh = [[square(i, j, CUP["weights"][i][j], True, i == 4) for j in range(5)] for i in range(5)]; self.until(w("c1", "softmax", d=-.1)); sm = label("softmax, row by row", GX + 2.5 * C, ry(4) - .82, 25, SOFT); self.play(FadeIn(sm), LaggedStart(*[AnimationGroup(*[FadeIn(sh[i][j]) for j in range(5)]) for i in range(5)], lag_ratio=.35), run_time=1.3); [self.remove(s) for r in sc for s in r]; self.bring_to_front(rw)
        VX = GX + 5 * C + .55; V2 = VGroup(*[mk(v, VIOLET, VX, ry(k), k == 4) for k, v in enumerate(CUP["v"])]); nv = label("V", VX + C, GY + .2, 36, VIOLET); eq = label("=", VX + 2 * C + .35, ry(2) - .12, 40, DIM); OX = VX + 2 * C + .70; out = VGroup(*[VGroup(*[VGroup(Rectangle(width=C * 1.15, height=C, stroke_color=VIOLET, stroke_width=1.6, fill_color=mixc(PANEL, VIOLET, .10 + .5 * a), fill_opacity=1), *([words(f"{a:.2f}", 21, INK, "BOLD")] if k == 4 else [])).move_to([OX + (j + .5) * C * 1.15, ry(k), 0]) for j, a in enumerate(v)]) for k, v in enumerate(CUP["out"])])
        self.until(w("c1", "v", d=-.4)); self.play(FadeOut(nkt), FadeIn(V2), FadeIn(nv), run_time=.5); self.play(FadeIn(eq), FadeIn(out[4]), run_time=.4); self.play(LaggedStart(*[FadeIn(out[k]) for k in (3, 2, 1, 0)], lag_ratio=.2), run_time=.6)
        every = VGroup(nm, Q, nq, KT, frame, VGroup(*[s for r in sh for s in r]), rw, sm, V2, nv, eq, out); fx = VGroup(*[label(s, x, y, z, c) for s, x, y, z, c in (("softmax", -2.25, 2.45, 58, INK), ("(", -.42, 2.45, 58, INK), ("Q", .12, 2.45, 58, ORANGE), ("K", .85, 2.45, 58, TEALTEXT), ("T", 1.25, 2.80, 30, TEALTEXT), (")", 1.62, 2.45, 58, INK), ("V", 2.25, 2.45, 58, VIOLET))])
        self.until(w("c2", "famous", d=-.6)); self.play(every.animate.scale(.90).move_to([0, -1.12, 0]), FadeOut(ill), run_time=.8); self.play(FadeIn(fx), run_time=.5); ct = cite("Vaswani et al. 2017, equation 1"); sa = label("self-attention", 4.9, 2.55, 28, SOFT); self.play(FadeIn(ct), FadeIn(sa), run_time=.4)
        self.until(w("c3", "division", d=-.3)); dv = VGroup(Line(A(.0, 2.22), A(1.35, 2.22), stroke_width=3, color=DIM), label("a division", .68, 1.86, 23, SOFT)); self.play(Create(dv[0]), FadeIn(dv[1]), run_time=.5); self.until(w("c4", "two", d=-.2)); n4 = label("video 2.4", 2.2, 1.86, 23, GOLD); self.play(FadeIn(n4), run_time=.35)

        # ---- one river, three views
        self.until(w("d1", "look", d=-.4)); self.play(*[FadeOut(o) for o in (every, dv, n4, ct, sa)], run_time=.45); self.play(pop(fx[2], 1.3), pop(VGroup(fx[3], fx[4]), 1.3), pop(fx[6], 1.3), run_time=.7)
        self.until(w("d1", "different", d=-.3)); rv = River(-4.7, -3.3, 1.7, gold=False, w=.42); self.play(FadeIn(rv), run_time=.4); yy = (.95, -.75, -2.45); fan = VGroup(); names = ("query", "key", "value"); cols = (ORANGE, TEAL, VIOLET); lit = (ORANGE, TEALTEXT, VIOLET)
        big = lambda x, y, c, n=9, m=5, seed=0, f=1.: VGroup(*[Rectangle(width=.17, height=.13, stroke_width=.6, stroke_color=c, fill_color=mixc(PANEL, c, a), fill_opacity=f).move_to([x + (j - (m - 1) / 2) * .17, y + (i - (n - 1) / 2) * .13, 0]) for (i, j), a in zip([(i, j) for i in range(n) for j in range(m)], np.random.default_rng(seed).uniform(.05, .95, n * m))])
        for k, (y, c, l, n) in enumerate(zip(yy, cols, lit, names)): fan.add(VGroup(CubicBezier(A(-4.45, y * .5 - .4), A(-3.6, y * .5 - .4), A(-3.5, y), A(-2.75, y), stroke_color="#9CC4FF", stroke_width=4), big(-2.2, y, c, seed=k), Arrow(A(-1.65, y), A(-.85, y), buff=0, color=c, stroke_width=4, tip_length=.17), label(n, .05, y - .1, 31, l)))
        for k, word in enumerate(("q", "k", "v")): self.until(w("d2", word, d=-.25)); self.play(FadeIn(fan[k], shift=RIGHT * .2), run_time=.4)
        self.until(w("d3", "64", d=-.2)); sz = VGroup(*[label("768 → 64", 1.75, y - .09, 25, SOFT) for y in yy]); self.play(FadeIn(sz), run_time=.4)
        self.until(w("d4", "fourth", d=-.2)); f4 = VGroup(big(4.2, -2.45, "#A9B0C4", seed=7), label("a fourth table", 4.2, -1.55, 24, INK), label("64 → 768", 4.2, -3.38, 25, SOFT), Arrow(A(2.65, -2.45), A(3.6, -2.45), buff=0, color=VIOLET, stroke_width=4, tip_length=.17), Arrow(A(4.8, -2.45), A(5.7, -2.45), buff=0, color=BLUE, stroke_width=5, tip_length=.2)); self.play(FadeIn(f4, shift=RIGHT * .2), run_time=.5)
        self.until(w("d4", "river", d=-.3)); r2 = River(6.1, -3.3, 1.7, gold=False, w=.42, seed=5); self.play(FadeIn(r2), run_time=.4)

        # ---- nobody chooses the tables
        self.until(w("e1", "real", d=-.3)); self.play(*[FadeOut(o) for o in (fx, rv, r2, fan, sz, f4)], run_time=.45); n, m, z = 16, 9, .24; cx = (-4.3, 0, 4.3)
        rng = np.random.default_rng(3); noise = rng.uniform(0, 1, (3, n, m)); from_ = lambda k: np.abs(sum(np.outer(np.sin(np.linspace(0, 2 + 3 * a, n) + k + a), np.cos(np.linspace(0, 4 + a, m) * (1 + .3 * k) + 2 * a)) for a in range(3))) / 2.0; goal = np.array([np.clip(from_(k), 0, 1) for k in range(3)]); u = ValueTracker(0)
        def three():
            a = u.get_value(); return VGroup(*[Rectangle(width=z, height=z, stroke_width=0, fill_color=mixc(PANEL, cols[k], .06 + .9 * ((1 - a) * noise[k, i, j] + a * goal[k, i, j])), fill_opacity=1).move_to([cx[k] + (j - (m - 1) / 2) * z, -.55 + ((n - 1) / 2 - i) * z, 0]) for k in range(3) for i in range(n) for j in range(m)])
        G = redraw(three); tn = VGroup(*[label(s, x, -3.05, 30, c) for s, x, c in zip(names, cx, lit)]); self.play(FadeIn(G), FadeIn(tn), run_time=.4); ls = label("the blame", 0, 3.15, 30, INK)
        self.until(w("e2", "tuned", d=-.3)); down = lambda: VGroup(*[Arrow(A(x * .55, 2.95), A(x, 1.55), buff=0, color=INK, stroke_width=4, tip_length=.2) for x in cx]); self.play(FadeIn(ls), run_time=.3)
        ar = down(); self.play(*[GrowArrow(a) for a in ar], u.animate(rate_func=linear).set_value(.4), run_time=1.0); self.play(*[ShowPassingFlash(Line(A(x * .55, 2.95), A(x, 1.55), stroke_width=9, color="#FFFFFF"), time_width=.5) for x in cx], u.animate(rate_func=linear).set_value(.8), run_time=1.0); self.play(*[ShowPassingFlash(Line(A(x * .55, 2.95), A(x, 1.55), stroke_width=9, color="#FFFFFF"), time_width=.5) for x in cx], u.animate(rate_func=linear).set_value(1), run_time=1.0); G.update().clear_updaters()
        self.until(END - .45); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
