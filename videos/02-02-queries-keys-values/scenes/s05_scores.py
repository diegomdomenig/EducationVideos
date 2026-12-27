"""2.2, scene 5: five scores by hand, then the softmax."""
from kit import *

T = dict(a1=0.4, a2=3.3, b1=11.5, b2=16.0, b3=17.8, c1=24.6, c2=27.2, d1=31.8, d2=34.3, d3=44.6, d4=46.4, e1=54.0, e2=60.3, e3=62.4)
END = 69.0
MUSIC = [(0, .4), (12, .5), (22, .15), (28, .5), (36, .6), (58, .5)]


class Scores(TimedScene):
    def construct(self):
        w = cues("s05_scores", T); q, K, sc, W = CUP["q"][4], CUP["k"], CUP["scores"][4], CUP["weights"][4]; P = Plane(-4.25, -1.0, 1.08, (-2.25, 2.2, -1.4, 2.95)); ill = tag(); arrows = VGroup(*[P.k(k, width=8) for k in K]); self.play(FadeIn(P.all), FadeIn(arrows), FadeIn(ill), run_time=.45)
        # the query sweeps round like a clock hand, and each key lights as it passes
        th = ValueTracker(-.9); R = np.hypot(*q); goal = np.arctan2(2, 1); hand = redraw(lambda: P.q((R * np.cos(th.get_value()), R * np.sin(th.get_value())), width=10)); angs = [np.arctan2(k[1], k[0]) for k in K]
        for m, a in zip(arrows, angs): m.add_updater(lambda g, a=a: g.set_opacity(.30 + .70 * np.exp(-((((th.get_value() - a + PI) % TAU) - PI) / .32) ** 2)))
        self.until(w("a2", "query", d=-.6)); self.play(FadeIn(hand), run_time=.3); self.play(th.animate(rate_func=smooth).set_value(goal + 1.6), run_time=1.5); self.play(th.animate(rate_func=smooth).set_value(goal), run_time=.6); ql = label("query (1, 2)", *(P.at((1, 2)) + A(.95, .12))[:2], 25, ORANGE); self.play(FadeIn(ql), run_time=.3); [m.clear_updaters() for m in arrows]; hand.update().clear_updaters(); self.play(arrows.animate.set_opacity(.25), run_time=.3)
        # ---- the sums
        ys = [2.0, 1.2, .4, -.4, -1.2]; hd = VGroup(*[label(s, x, 2.72, 22, DIM) for s, x in (("word", -.55), ("key", 1.0), ("query times key", 3.6), ("score", 5.95))]); nm = VGroup(*[typed([s], -1.0, y - .1, 27, 0, GOLD if j == 4 else INK)[0] for j, (s, y) in enumerate(zip(["bottle", "into", "cup", "until", "itself"], ys))]); kp = VGroup(*[pair(k, 1.0, y, TEAL, .5, .42, 21) for k, y in zip(K, ys)])
        self.until(w("a2", "five", d=-.3)); self.play(FadeIn(hd[:2]), LaggedStart(*[FadeIn(VGroup(a, b)) for a, b in zip(nm, kp)], lag_ratio=.2), run_time=1.0); lit = {"m": None}
        def show(j, run=.45):
            sh = P.shadow(K[j], q); a = P.k(K[j], width=10); l = label(FIVE[j] if j < 4 else "itself", *(P.at(K[j]) + A(*[(-.45, -.45), (-.05, .22), (-.6, -.15), (.05, -.42), (-.42, .15)][j]))[:2], 24, TEALTEXT); g = VGroup(sh, a, l); self.play(*([FadeOut(lit["m"])] if lit["m"] else []), FadeIn(g), nm[j].animate.set_color(TEALTEXT), run_time=run); self.bring_to_front(hand); lit["m"] = g
        def total(j): return VGroup(*[label(s, 3.6 + dx, ys[j] - .1, 25, c) for s, dx, c in ((num(q[0]), -1.45, ORANGE), ("×", -1.13, DIM), (num(K[j][0]), -.75, TEALTEXT), ("+", -.2, DIM), (num(q[1]), .3, ORANGE), ("×", .62, DIM), (num(K[j][1]), 1.0, TEALTEXT))])
        score = [label(num(s), 5.95, y - .11, 32, GOLD if j == 2 else INK, "BOLD") for j, (s, y) in enumerate(zip(sc, ys))]
        self.until(w("a2", "longer", d=-.3)); show(2); self.play(ShowPassingFlash(Line(P.O, P.at((.8, 1.6)), stroke_width=22, color="#FFFFFF"), time_width=.6), run_time=.8); self.until(w("a2", "higher", d=-.2)); self.play(FadeIn(hd[2:]), run_time=.3)
        self.until(w("b1", "bottle", d=-.3)); show(0); t = total(0); self.until(w("b1", "one", d=-.1)); self.play(FadeIn(t[:3]), run_time=.4); self.until(w("b1", "plus", d=-.1)); self.play(FadeIn(t[3:]), run_time=.4); self.until(w("b1", "makes")); self.play(FadeIn(score[0], scale=1.3), run_time=.35)
        self.until(w("b2", "yourself", d=-.5)); show(2); t2 = total(2); self.until(w("b3", "key", d=-.2)); self.play(FadeIn(t2), run_time=.5); qm = label("?", 5.95, ys[2] - .11, 34, GOLD); self.play(FadeIn(qm), run_time=.3)
        self.until(w("c1", "four", d=-.15)); self.play(FadeOut(qm), FadeIn(score[2], scale=1.6), run_time=.4)
        self.until(w("c2", "itself", d=-.3)); show(4); self.play(FadeIn(total(4)), FadeIn(score[4], scale=1.3), run_time=.45); self.until(w("c2", "small", d=-.4)); show(1, .3); self.play(FadeIn(total(1)), FadeIn(score[1], scale=1.3), run_time=.35); show(3, .3); self.play(FadeIn(total(3)), FadeIn(score[3], scale=1.3), run_time=.35)

        # ---- e to the score, then shares
        self.until(w("d1") - .1); keep = [ill, *nm, *score]; self.play(*[FadeOut(o) for o in self.mobjects if o not in keep], run_time=.4); xs = (-3.9, -1.2, 1.7); self.play(*[m.animate.shift(LEFT * 5.0) for m in nm], *[s.animate.shift(RIGHT * (xs[0] - 5.95)) for s in score], run_time=.6)
        hd = VGroup(*[label(s, x, 2.75, 24, DIM) for s, x in (("score", xs[0]), ("e to the score", xs[1]), ("share", 3.7))]); self.play(FadeIn(hd[0]), run_time=.2); E = [np.exp(s) for s in sc]; en = [label(f"{e:.1f}" if e > .1 else f"{e:.2f}", xs[1], y - .1, 29, INK) for e, y in zip(E, ys)]
        BX = -.35; wide = [max(.03, 6.3 * e / 54.6) for e in E]; tower = VGroup(*[Rectangle(width=a, height=.46, stroke_width=0, fill_color=GOLD if k == 2 else INK, fill_opacity=.95).move_to([BX, y, 0], aligned_edge=LEFT) for k, (a, y) in enumerate(zip(wide, ys))])
        self.until(w("d2", "raise")); self.play(FadeIn(hd[1]), run_time=.3); arr = lambda j: Arrow(A(xs[0] + .45, ys[j]), A(xs[1] - .75, ys[j]), buff=0, stroke_width=3, color=DIM, tip_length=.15, max_tip_length_to_length_ratio=.4)
        for j, word in ((2, "55"), (0, "seven"), (4, "three")): self.until(w("d2", word, d=-.25)); self.play(GrowArrow(arr(j)), FadeIn(en[j]), GrowFromEdge(tower[j], LEFT), run_time=1.0 if j == 2 else .45)
        self.until(w("d2", "hardly", d=-.4)); self.play(*[GrowArrow(arr(j)) for j in (1, 3)], FadeIn(tower[1]), FadeIn(tower[3]), FadeIn(en[1]), FadeIn(en[3]), run_time=.4)
        self.until(w("d3") - .1); ln = Line(A(xs[1] - .7, -1.65), A(xs[1] + .7, -1.65), stroke_width=3, color=INK); tot = label("65.1", xs[1], -2.15, 32, GOLD); self.play(Create(ln), FadeIn(tot), run_time=.45)
        full = 3.6; bars = VGroup(*[Rectangle(width=max(.02, full * p), height=.42, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([1.3, y, 0], aligned_edge=LEFT) for p, y in zip(W, ys)]); pc = VGroup(*[label(f"{100 * p:.0f}%", 1.3 + full * p + .5, y - .1, 29, GOLD if j == 2 else INK) for j, (p, y) in enumerate(zip(W, ys))])
        self.until(w("d4", "roughly", d=-.2)); fr = label("54.6 of 65.1", 3.7, -2.15, 28, SOFT); self.play(FadeIn(hd[2]), FadeIn(fr), run_time=.35); self.until(w("d4", "unrounded", d=.1)); self.play(*[ReplacementTransform(tower[j], bars[j]) for j in range(5)], run_time=.8); self.until(w("d4", "84") - .1); self.play(FadeIn(pc[2], scale=1.3), run_time=.4)
        self.until(w("e1") - .55); self.play(*[FadeIn(pc[j]) for j in (0, 1, 3, 4)], run_time=.5)
        self.until(w("e1", "because", d=-.6)); self.play(*[FadeOut(o) for o in self.mobjects if o is not ill], run_time=.4); r = Row(CUP); self.play(FadeIn(r.tiles), FadeIn(r.cols), FadeIn(r.names), FadeIn(r.pct), run_time=.4); self.play(*[Create(b[1]) for b in r.beams if len(b)], run_time=.8); [self.remove(b[1]) for b in r.beams if len(b)]; self.add(r.beams)
        self.until(w("e1", "home", d=-.6)); self.play(pop(r.pct[4], 1.4), run_time=.6); ray = lambda: ShowPassingFlash(r.path(2).set_stroke(GOLD, 9, 1), time_width=.45, run_time=1.1); self.until(w("e2")); self.play(ray()); self.until(w("e3", "share", d=-.3)); self.play(pop(r.pct, 1.08), run_time=.7)
        self.until(w("e3", "blame", d=-.2)); back = VGroup(*[r.beams[j][1].copy().set_stroke(INK, 4, 1) for j in (0, 1, 2, 4)]); self.play(*[ShowPassingFlash(b, time_width=.5) for b in back], run_time=1.3); self.play(ray())
        self.until(END - .05); print("animations:", self.renderer.num_plays)

