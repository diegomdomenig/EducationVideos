"""Scene 6: the test that was missing. The old kind with the new tricks wins, and is slower."""
from kit import *
T = dict(a1=0.3, a2=4.2, a3=14.4, a4=20.5, b1=23.6, b2=25.9, c1=32.0, c2=33.7, d1=44.0, d2=47.0, d3=50.4, d4=52.9, d5=62.1, e1=65.8)
END = 70.2
MUSIC = [(0, .5), (20, .4), (22, .1), (23.7, .8), (32, .4), (47, .5), (62, .75), (70, .4)]
class Wires(Talk):
    T, sid = T, "s06_wires"
    def construct(self):
        on, t = self.on, self.t; O = Old(-1.75, cs=1.18); src = cite("Chen et al. 2018"); yl = VGroup(Line(A(-3.2, 1.4), A(3.2, 1.4), stroke_width=5, color=SOFT), Dot(A(-3.2, 1.4), .14, color=INK), Dot(A(3.2, 1.4), .14, color=INK), label("2017", -3.2, 1.85, 46), label("2018", 3.2, 1.85, 46)); yl[4].set_opacity(.2); self.play(FadeIn(yl), run_time=.3); d = Dot(A(-3.2, 1.4), .2, color=GOLD); self.play(d.animate.move_to([3.2, 1.4, 0]), yl[4].animate.set_opacity(1), run_time=.8); self.play(FadeIn(O, shift=UP * .4), FadeIn(src), run_time=.5); self.wave(O, 1.1)
        # ---- a bag of tricks
        self.until(t("a2") - .05); self.play(FadeOut(yl, d), run_time=.3); N = New(y=.55, tall=1.9, start=30.); ar = N.arcs(ALLARCS[:8], ang=.3); self.play(FadeIn(N, ar), dim(O, .4), run_time=.5); on("a2", "machine", d=-.2); self.play(*N.flash(1.2), run_time=.6); on("a2", "bag", d=-.2); self.play(*N.flash(0), FadeOut(N, ar), run_time=.5)
        xs = (-4.2, 0, 4.2); ic = [ic_heads(xs[0], 1.95, 1.9), ic_bead(xs[1], 1.95, 2.), ic_recipe(xs[2], 1.95, 1.9)]; cp = [label(s, x, .35, 34) for s, x in zip(("the heads", "the normalizer", "the recipe"), xs)]
        for k, w in enumerate(("heads", "normalizer", "better")): on("a2", w, d=-.3); self.play(FadeIn(ic[k], shift=UP * .4), FadeIn(cp[k]), run_time=.45)
        ms = VGroup(*[Dot([x, 1.95, 0], .07, color=SOFT) for x in (6.1, 6.35, 6.6)]); self.play(FadeIn(ms), run_time=.2)
        on("a3", "rebuilt", d=-.3); self.play(Restore(O), run_time=.3); fly = [i.animate.scale(.35).move_to([x, -1.75, 0]).set_opacity(0) for i, x in zip(ic, (-3.6, 0, 3.6))]; self.play(*fly, FadeOut(*cp, ms), run_time=.9); rim = VGroup(*[SurroundingRectangle(c, buff=.05, stroke_color=INK, stroke_width=4, corner_radius=.1) for c in O.cases]); self.play(FadeIn(rim, lag_ratio=.1), run_time=.4); ob = label("the old kind, with the new tricks", 0, .2, 38, SOFT); self.play(FadeIn(ob), run_time=.3); W = VGroup(*O.wires, O.bridge); on("a3", "wires", 1, d=-.2); self.play(W.animate.set_stroke(GOLD, 18), run_time=.4)
        q = label("?", 0, 1.75, 130, GOLD); on("a4", d=0); self.play(FadeIn(q, scale=1.3), run_time=.4); self.wave(O, .95)
        # ---- the race
        self.until(t("b1") - 1.35); self.clear_but(src, t=.25); R = Ruler(24, 29, y=-2.5, step=.5); Y = (2.35, .75, -.85); nm = ("the old kind, 2016", "the big transformer", "the old kind, rebuilt, with its wires"); V = ((24.67, 0), (27.94, .18), (28.49, .05)); C = (SOFT, INK, GOLD); n = [left_of(s, -6.1, y + .5, 32, c) for s, y, c in zip(nm, Y, C)]; self.play(FadeIn(R, *n), run_time=.35); B = []
        for (v, s), y, c in zip(V, Y, C): B.append(Rectangle(width=R.x(v) - R.x0, height=.62, stroke_width=0, fill_color=c, fill_opacity=.9).move_to([R.x0, y, 0], aligned_edge=LEFT))
        clk = [B[k].copy().stretch_to_fit_width(.05, about_edge=LEFT) for k in range(3)]; self.add(*clk); [m.set_z_index(1) for m in clk]
        on("b1", "won", d=-1.); self.play(*[Transform(clk[k], B[k], rate_func=r) for k, r in enumerate((rate_functions.ease_out_quad, rate_functions.ease_out_quad, rate_functions.ease_in_out_quad))], run_time=1.2); wl = Line(A(R.x0 + .4, Y[2]), A(R.x(28.49) - .4, Y[2]), stroke_width=7, color=PENCIL).set_z_index(3); wc = front(VGroup(*[RoundedRectangle(width=.7, height=.36, corner_radius=.07, stroke_width=0, fill_color=PENCIL, fill_opacity=1).move_to([x, Y[2], 0]) for x in np.linspace(R.x0 + .7, R.x(28.49) - .7, 8)]), 3)
        ht = VGroup(*[VGroup(Line(A(R.x(v - s), y), A(R.x(v + s), y), stroke_width=5, color=WRONG), *[Line(A(R.x(v + e * s), y - .16), A(R.x(v + e * s), y + .16), stroke_width=5, color=WRONG) for e in (-1, 1)]) for (v, s), y in zip(V[1:], Y[1:])]).set_z_index(4); gd = VGroup(*[DashedLine(A(R.x(v), y), A(R.x(v), -2.5), dash_length=.1, stroke_width=3, color=c) for (v, _), y, c in zip(V[1:], Y[1:], C[1:])]); self.play(FadeIn(gd, ht), Create(wl), FadeIn(wc, lag_ratio=.1), run_time=.5); nt = left_of("red: spread within one run. Both scored without the finishing touches of the 2017 paper.", -6.1, -3.42, 22, SOFT); self.play(FadeIn(nt), run_time=.3); self.play(nudge(n[2], 1.08), run_time=.6)
        # ---- better doesn't need them gone
        on("b2", "better", d=-.3); self.play(FadeOut(R, *n, *clk, wl, wc, ht, gd, nt), run_time=.3); O = Old(-.6); W = VGroup(*O.wires, O.bridge); bt = label("better", 0, 1.7, 84, INK); self.play(FadeIn(O, bt), run_time=.4); on("b2", "whole", d=-.2); self.wave(O, 1.); on("b2", "keep", d=-.2); self.play(W.animate.set_stroke(GOLD, 18), run_time=.4); self.play(nudge(bt, 1.06), run_time=.5)
        # ---- faster
        self.until(t("c1") - .1); fs = label("faster?", 0, 1.7, 84, GOLD); self.play(FadeOut(bt), FadeIn(fs, shift=UP * .3), W.animate.set_stroke("#D7DCE8", 9), run_time=.35); self.wave(O, .7)
        self.until(t("c2") - .1); self.play(FadeOut(fs, O), run_time=.3); HX = (-3.45, 3.45); hd = [label("the old kind, rebuilt", HX[0], 3.2, 36), label("the big transformer", HX[1], 3.2, 36)]; dv = Line(A(0, 3.5), A(0, -3.4), stroke_width=2, color=FAINT); self.play(FadeIn(*hd, dv), run_time=.3)
        ops = [Rectangle(width=v * .165, height=.55, stroke_width=0, fill_color=INK, fill_opacity=.85).move_to([x - 2.6, 2.05, 0], aligned_edge=LEFT) for v, x in zip((28.1, 31.2), HX)]; ol = [left_of(f"{v} billion operations", x - 2.6, 1.28, 28, SOFT) for v, x in zip((28.1, 31.2), HX)]; on("c2", "network", d=-.1); self.play(*[GrowFromEdge(o, LEFT) for o in ops], FadeIn(*ol), run_time=1.3); less = Rectangle(width=3.1 * .165, height=.55, stroke_color=GOLD, stroke_width=4, fill_opacity=0).next_to(ops[0], RIGHT, buff=0); on("c2", "less", d=-.2); self.play(FadeIn(less), run_time=.3); self.play(nudge(less, 1.25), run_time=.7)
        def pile(x, n): return VGroup(*[leaf(x - 2.6 + .578 * (k % 10), -2.55 + .62 * (k // 10), .42, .5) for k in range(n)])
        PA, PB = pile(HX[0], 30), pile(HX[1], 50); pr = [label("one processor, one second", x, -3.4, 27, SOFT) for x in HX]; on("c2", "single", d=-.2); self.play(FadeIn(*pr), run_time=.3); on("c2", "30", d=-.4); self.play(LaggedStart(*[FadeIn(p, shift=UP * .3) for p in PA], lag_ratio=.05), run_time=1.); a3 = front(plate("30", HX[0], -1.95, 64, INK, INK), 9); self.play(FadeIn(a3), run_time=.25); on("c2", "50", d=-.4); self.play(LaggedStart(*[FadeIn(p, shift=UP * .3) for p in PB], lag_ratio=.03), run_time=1.); a5 = front(plate("50", HX[1], -1.35, 64, GOLD, GOLD), 9); self.play(FadeIn(a5), run_time=.25)
        gap = VGroup(*[Rectangle(width=.42, height=.5, stroke_color=GOLD, stroke_width=3, fill_opacity=0).move_to([HX[0] - 2.6 + .578 * (k % 10), -2.55 + .62 * (3 + k // 10), 0]) for k in range(20)]); on("d1", "gap", d=-.3); self.play(FadeIn(gap, lag_ratio=.05), run_time=.7); ga = VGroup(*[Line(A(HX[0] - 2.35 + .578 * k, y), A(HX[0] - 2.35 + .578 * k + .14, y), stroke_width=7, color=GOLD) for k in range(9) for y in (-.69, -.07)]); on("d1", "wires", d=-.3); self.play(FadeIn(ga, lag_ratio=.05), run_time=.5)
        self.until(t("d2") - .1); self.clear_but(src, t=.25); O = Old(-.4); self.play(FadeIn(O), run_time=.3); nn = VGroup(*[label(str(k + 1), PX[k], .55, 50, GOLD) for k in range(8)]); on("d2", "force", d=-.3); p = O.pulse(); self.add(p); self.play(MoveAlongPath(p, polyline(O.path)), LaggedStart(*[FadeIn(m, shift=UP * .2) for m in nn], lag_ratio=.9), run_time=1.3, rate_func=linear)
        # ---- the shot to remember
        self.until(t("d3") - .1); self.clear_but(t=.25); NR, NC, CW, CH = 9, 12, .46, .40; r = np.random.default_rng(3); long = [NC - int(v) for v in r.integers(0, 3, NR)]; PXs = (-3.5, 3.5); pages, grids = [], []
        for x in PXs:
            s = RoundedRectangle(width=6.3, height=4.35, corner_radius=.15, stroke_color=EDGE, stroke_width=2.4, fill_color=NODE, fill_opacity=1).move_to([x, .85, 0]); g = VGroup()
            for i in range(NR):
                for j in range(NC): c = RoundedRectangle(width=CW - .07, height=CH - .1, corner_radius=.06, stroke_width=0, fill_color=INK, fill_opacity=.13 if j < long[i] else 0).move_to([x + (j - (NC - 1) / 2) * CW * 1.07, .85 + ((NR - 1) / 2 - i) * CH * 1.12, 0]); c.ij = (i, j); c.on_ = j < long[i]; g.add(c)
            pages.append(s); grids.append(g)
        hh = [label("with the wires", PXs[0], 3.35, 36), label("without them", PXs[1], 3.35, 36)]; CH2 = [VGroup(*[Rectangle(width=.2, height=.2, stroke_width=0, fill_color=GOLD, fill_opacity=.1).move_to([x + (k % 24 - 11.5) * .25, -2.05 - .25 * (k // 24), 0]) for k in range(96)]) for x in PXs]; cl = [label("the processor", x, -3.3, 26, SOFT) for x in PXs]; self.play(FadeIn(*pages, *hh), run_time=.35); self.play(*[LaggedStart(*[FadeIn(c) for c in g], lag_ratio=.02) for g in grids], run_time=1.1); wv = VGroup(*[Line(c.get_right(), c.get_right() + RIGHT * .09, stroke_width=5, color="#D7DCE8") for c in grids[0] if c.on_ and c.ij[1] < long[c.ij[0]] - 1]); self.play(FadeIn(wv, *CH2, *cl, tag()), run_time=.5)
        S = dict(a=None, b=None); T0, SW = NC, 12.; pick = r.permutation(96)
        def left(m, dt):
            if S["a"] is None: return
            z = (self.renderer.time - S["a"]) * 6.0; col = z % (NC + 1.5)
            for c in m: d = col - c.ij[1]; v = .13 if d < 0 else .13 + .87 * np.exp(-max(d - .5, 0) / .5) + .22 * (d > 0); c.on_ and c.set_fill(GOLD if v > .4 else INK, opacity=min(v, 1))
        def right(m, dt):
            if S["b"] is None: return
            z = (self.renderer.time - S["b"]) * .74 % 1; v = .3 + .7 * np.exp(-z / .3)
            for c in m: c.on_ and c.set_fill(GOLD, opacity=v)
        def chipA(m, dt):
            if S["a"] is None: return
            k = int((self.renderer.time - S["a"]) * 6); on_ = set(pick[(k * 9 + i) % 96] for i in range(9)); [c.set_fill(opacity=1 if i in on_ else .1) for i, c in enumerate(m)]
        def chipB(m, dt):
            if S["b"] is None: return
            z = (self.renderer.time - S["b"]) * .74 % 1; v = .55 + .45 * np.exp(-z / .3); [c.set_fill(opacity=v) for c in m]
        [self.remove(*g) for g in grids]; self.add(*grids, wv); grids[0].add_updater(left); grids[1].add_updater(right); CH2[0].add_updater(chipA); CH2[1].add_updater(chipB)
        on("d4", "no", d=-.2); S["a"] = self.renderer.time; on("d4", "waiting", d=-.6); wt = front(plate("waiting", PXs[0], -2.42, 40, INK, INK), 9); self.play(FadeIn(wt), run_time=.3); on("d5", "whole", d=-.25); S["b"] = self.renderer.time; self.play(pages[1].animate.set_stroke(GOLD, 7), run_time=.4); self.until(t("e1") - .4)
        [m.clear_updaters() for m in (*grids, *CH2)]; self.clear_but(t=.3)
        # ---- processors times hours
        u = .083; ra = Rectangle(width=40 * u * 1.25, height=32 * u * 1.35, stroke_width=0, fill_color=GOLD, fill_opacity=.92).move_to([-3.5, -1.6, 0], aligned_edge=DOWN); rb = Rectangle(width=48 * u * 1.25, height=16 * u * 1.35, stroke_width=0, fill_color=INK, fill_opacity=.9).move_to([3.3, -1.6, 0], aligned_edge=DOWN); src = cite("Chen et al. 2018, Table 2"); la = [label("the old kind, rebuilt", -3.5, 2.75, 36, GOLD), label("the big transformer", 3.3, 2.75, 36)]; lb = [label("32 processors × 40 hours", -3.5, -2.2, 32), label("16 processors × 48 hours", 3.3, -2.2, 32)]
        self.play(FadeIn(*la, src), run_time=.3); on("e1", "old", d=-.3); self.play(GrowFromPoint(ra, ra.get_corner(DL)), FadeIn(lb[0]), run_time=.7); self.play(GrowFromPoint(rb, rb.get_corner(DL)), FadeIn(lb[1]), run_time=.6); on("e1", "more", d=-.3); lx = plate("about ⅔ more", -3.5, .15, 40, GOLD, GOLD); self.play(FadeIn(lx, scale=.9), run_time=.3); self.close(END)

    def wave(self, O, s):
        p = O.pulse(); self.add(p); self.play(MoveAlongPath(p, polyline(O.path)), run_time=s, rate_func=linear); self.play(FadeOut(p), run_time=.15)
