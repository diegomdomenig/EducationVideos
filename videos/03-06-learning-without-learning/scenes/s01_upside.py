"""3.6, scene 1: film reviews with upside-down labels, a small model that shrugs, and a large one that goes along."""
from kit import *

T = dict(a1=0.6, a2=9.5, b1=16.5, c1=24.9, d1=33.2, e1=45.6, f1=56.4)
END = 67.7
MUSIC = [(0, .45), (14, .6), (22, .2), (27, .6), (50, .7), (62, .3), (70, .8)]


class Upside(S):
    T, sid = T, "s01_upside"
    def construct(self):
        # ---- the list, and its stamps
        ys = [2.55 - 1.36 * k for k in range(7)]; R = [review(k, 0, ys[k]) for k in range(7)]; good = [n > 2 for _, n in REVIEWS]; ST = [stamp(not good[k], slot_x(), ys[k], 1.2) for k in range(6)]; ill = tag(); self.add(ill)
        def land(k, t=.32): s = ST[k]; s.save_state(); s.rotate(PI).scale(1.9).set_opacity(0); return s.animate(run_time=t, rate_func=rate_functions.ease_in_quad).restore()
        self.play(FadeIn(R[0], shift=LEFT * 1.2), run_time=.5); two = [stamp(True, -2.3, -.4, 1.5, INK, .05), stamp(False, 2.3, -.4, 1.5, INK, -.05)]
        for m, wd in zip(two, ("positive", "negative")): self.on("a1", wd, d=-.15); self.play(FadeIn(m, scale=1.35), run_time=.25)
        self.on("a1", "warm", d=-.1); self.play(LaggedStart(*[pop(s, 1.5) for s in R[0][1]], lag_ratio=.12), run_time=1.2); self.on("a1", "marked", 2, d=-.2); self.play(*[FadeOut(m, shift=DOWN * .4) for m in two], run_time=.2); self.on("a1", "negative", 2, d=-.3); self.play(land(0)); self.play(pop(R[0], 1.02), run_time=.2)
        self.on("a2", d=-.1); self.play(FadeIn(R[1], shift=LEFT * 1.2), run_time=.4); self.on("a2", "positive", d=-.3); self.play(land(1))
        self.on("a2", "goes", d=-.2); t = max(.22, self.left("a2", "round") / 8)
        for k in (2, 3): self.play(FadeIn(R[k], shift=LEFT * 1.0), run_time=t); self.play(land(k, t))
        col = VGroup(*R[:4], *ST[:4]); up = 1.36 * 2
        for k in (4, 5): R[k].shift(UP * up); ST[k].shift(UP * up)
        self.play(col.animate.shift(UP * up), FadeIn(R[4], shift=UP * 1.0), FadeIn(R[5], shift=UP * .6), run_time=t * 1.5); self.play(land(4, t), land(5, t))
        # ---- the last one waits for its label
        self.on("b1", d=-.1); more = VGroup(*R[3:6], *ST[3:6]); R[6].shift(UP * (ys[3] - ys[6])).set_stroke(GOLD, family=False); R[6][0].set_stroke(GOLD, 4)
        self.play(more.animate.shift(UP * 1.36), FadeOut(VGroup(*R[:3], *ST[:3]), shift=UP * 1.36), run_time=.45)
        y6 = R[5][0].get_center()[1] - 1.5; R[6].move_to([0, y6, 0]); hole = DashedVMobject(RoundedRectangle(width=2.82, height=.74, corner_radius=.1, stroke_color=GOLD, stroke_width=3.5), 26).move_to([slot_x(), y6, 0]).set_z_index(3); self.play(FadeIn(R[6], shift=UP * .5), FadeIn(hole), run_time=.4)
        self.on("b1", "carry", d=-.2); a, b = stamp(True, slot_x() - 2.95, y6 - 1.35, 1.15, INK, .16), stamp(False, slot_x() - .05, y6 - 1.35, 1.15, INK, -.16); self.play(FadeIn(a, shift=UP * .3), FadeIn(b, shift=UP * .3), run_time=.4); q = label("?", slot_x(), y6 - .17, 46, GOLD, "BOLD").set_z_index(4); self.on("b1", "put", d=-.2); self.play(FadeIn(q, scale=1.4), run_time=.25)
        for s, o in ((a, b), (b, a)): self.play(s.animate(rate_func=there_and_back).shift(UP * .35).set_color(GOLD), o.animate(rate_func=there_and_back).set_opacity(.35), run_time=.85)
        # ---- two models read lists like this
        self.until(self.T["c1"] - .1); mini = VGroup(*[cell(k, -4.55, 2.5 - .92 * k, 1.3, bool(k % 2)) for k in range(6)]); gone = [m for m in (R[3], R[4], R[5], R[6], ST[3], ST[4], ST[5], hole, a, b, q)]
        self.play(*[FadeOut(m, scale=.5, target_position=A(-4.55, .5)) for m in gone], FadeIn(mini, scale=1.3), run_time=.6); src = cite("Wei et al. 2023"); self.play(FadeIn(src), run_time=.2)
        sm, lg = tower(.15, -1.0, 4, 1.5, 2.6), tower(4.6, .3, 14, 3.4, 5.2); n32 = plate("32 examples", -4.55, -3.05, 32, GOLD); self.on("c1", "thirtytwo", d=-.5); self.play(FadeIn(n32), run_time=.3)
        self.on("c1", "language", d=-.2); beams = [VGroup(*[Line(A(-2.4, 2.5 - .92 * k), A(x, y), stroke_width=2, color=WARM, stroke_opacity=.35) for k in range(6)]) for x, y in ((-.62, -1.0), (2.88, .3))]; self.play(FadeIn(sm, shift=UP * .3), FadeIn(lg, shift=UP * .3), run_time=.5); self.play(*[Create(b_) for b_ in beams], run_time=.7); self.play(*[FadeOut(b_) for b_ in beams], run_time=.4)
        # ---- the small one
        self.until(self.T["d1"] - .1); self.play(FadeOut(lg), FadeOut(n32), FadeOut(ill), sm.animate.move_to([-.7, -.35, 0]), run_time=.5); honest = VGroup(*[cell(k, -4.55, 2.5 - .92 * k, 1.3, not k % 2, INK) for k in range(6)]); lh, lf = label("honest labels", -4.55, -3.2, 31, INK), label("flipped labels", -4.55, -3.2, 31, WRONG)
        ns = [label("PaLM", -.7, -2.25, 32, INK), label("8 billion weights", -.7, -2.7, 25, SOFT)]; self.on("d1", "billion", d=-.4); self.play(*[FadeIn(n) for n in ns], run_time=.3); self.on("d1", "honest", d=-.2); self.play(FadeOut(mini), FadeIn(honest), FadeIn(lh), run_time=.35)
        H = Hundred(3.55, .35, 5.0, 0); self.add(H); num = redraw(lambda: label(f"{round(H['lit'])}", 3.55, -3.15, 56, INK, "BOLD")); self.add(num); cap = label("right, of a hundred", 3.55, -3.55, 22, SOFT); self.play(H.to("lit", 84), FadeIn(cap), run_time=self.left("d1", "correctly", d=-.4, least=1.)); self.on("d1", "flipped", d=-.4); self.play(ReplacementTransform(lh, lf), FadeOut(honest), FadeIn(mini), run_time=.35)
        self.play(H.to("lit", 60), run_time=self.left("d1", "sixty", d=.25, least=.6)); self.on("d1", "common", d=-.2); self.play(pop(num, 1.2), pop(sm, 1.08), run_time=.6)
        # ---- the large one
        self.until(self.T["e1"] - .1); num.clear_updaters(); lg.stretch_to_fit_width(2.6).move_to([-.7, .33, 0]); nl = [label("PaLM", -.7, -2.78, 32, INK), label("540 billion weights", -.7, -3.2, 24, SOFT)]; self.play(FadeOut(sm), *[FadeOut(n) for n in ns], FadeOut(num), H.to("lit", 0), FadeIn(lg, scale=.8), FadeOut(mini), FadeIn(honest), ReplacementTransform(lf, lh := label("honest labels", -4.55, -3.2, 31, INK)), run_time=.5); self.play(*[FadeIn(n) for n in nl], run_time=.25)
        flip = ValueTracker(0); num = redraw(lambda: label(f"{round(H['lit'])}", 3.55, -3.15, 56, GOLD if H["lit"] < 50 and flip.get_value() else INK, "BOLD")); num.update(); self.add(num); self.play(H.to("lit", 97), run_time=self.left("e1", "ninetyseven", d=.1, least=.7)); flip.set_value(1); self.play(ReplacementTransform(lh, lf2 := label("flipped labels", -4.55, -3.2, 31, WRONG)), FadeOut(honest), FadeIn(mini), H.to("lit", 38), run_time=self.left("e1", "thirtyeight", d=.35, least=.8))
        self.on("e1", "nonsense", d=-.4); self.play(LaggedStart(*[pop(m, 1.12) for m in mini], lag_ratio=.06), run_time=.7)
        self.on("e1", "which", d=-.1); num.clear_updaters(); self.play(*[FadeOut(m) for m in (H, num, cap, mini, lf2, lg, *nl)], run_time=.35); s2, l2 = tower(-3.4, -1.45, 4, 1.7, 2.5), tower(3.0, -.1, 14, 3.4, 5.2); aa, bb = stamp(True, -3.4, .45, 1.6, INK, .05), stamp(False, 3.0, 3.1, 1.6, WRONG, -.05); rv = left_of("“The best two hours of my year.”", 0, -3.45, 30, SOFT, "MEDIUM"); rv.move_to([-.2, -3.4, 0])
        self.play(FadeIn(s2), FadeIn(l2), FadeIn(rv), run_time=.4); self.play(FadeIn(aa, shift=UP * .4), FadeIn(bb, shift=UP * .4), run_time=.4); self.on("e1", "smarter", d=-.2); self.play(pop(aa, 1.15), pop(s2, 1.05), run_time=.7); self.play(pop(bb, 1.15), pop(l2, 1.03), run_time=.7)
        # ---- not one weight
        self.until(self.T["f1"] - .1); W = Wall(0, -.15, 14.2, 6.6, .13, 4, 0.); self.add(W); self.play(*[FadeOut(m) for m in (s2, l2, aa, bb, rv, src)], W.to("level", .75), run_time=.6); st = stamp(False, -5.2, 1.8, 1.7, WRONG, 0); self.on("f1", "rule", d=-.3); self.play(FadeIn(st, scale=1.4), run_time=.3); path = through([-5.2, -2.6, 0, 2.8, 5.0], [1.8, -1.7, 1.5, -1.8, .3]); self.play(MoveAlongPath(st, path), run_time=self.left("f1", "without", d=.3, least=1.2), rate_func=smooth)
        C = counter(0, .1, 52); self.on("f1", "changing", d=-.2); self.play(FadeOut(st, scale=.5), FadeIn(C, scale=1.1), run_time=.4)
        self.on("f1", "so", d=-.1); self.play(C.animate.scale(.5).move_to([4.95, 3.42, 0]), W.to("level", .16), run_time=.5); ti = [label("Learning Without Learning", 0, .1, 62, INK, "BOLD"), label("in-context learning", 0, -.65, 32, GOLD)]; self.play(FadeIn(ti[0], shift=UP * .15), run_time=.5); self.play(FadeIn(ti[1]), run_time=.4); self.close(END)
