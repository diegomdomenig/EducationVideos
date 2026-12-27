"""1.1, scene 7: a world where the truth is known. Eight letters in a bag, exact arithmetic."""
from kit import *

T = dict(a1=0.5, b1=7.2, c1=14.5, c2=19.8, c3=28.3, d1=30.3, e1=33.5, e2=41.0)
END = 45.2
MUSIC = [(0, .3), (6, .2), (14, .5), (27, .5), (32, .4), (42, .7)]
TRUE, WRONGP = [.5, .25, .125, .125], [.125, .125, .25, .5]; LTR = "TSLN"; DRAWS = "TSTLTNST"
assert abs(sum(-np.log2(TRUE[LTR.index(c)]) for c in DRAWS) / 8 - 1.75) < 1e-9 and abs(sum(-np.log2(WRONGP[LTR.index(c)]) for c in DRAWS) / 8 - 2.625) < 1e-9


class Bag(Voice):
    SID, T = "s07", T

    def construct(self):
        # ---- how far down?
        R = LET["scores"]; v = [LET["blind"], *[R[k]["new_text"] for k in (0, 1, 2, 3, 5)]]; H, Y0 = .95, -2.3; X = [-5.5 + 1.2 * i for i in range(10)]
        st = VGroup(*[bricks(b, x, Y0, .85, h=H) for b, x in zip(v, X)]); base = Line([-6.3, Y0 - .02, 0], [6.3, Y0 - .02, 0], color=SLATE, stroke_width=1.6); zero = words("0 bits", 26, DIM).move_to([-5.8, Y0 - .35, 0]); fut = VGroup(*[DashedVMobject(Rectangle(width=.85, height=b * H, color=GOLD, stroke_width=2.2).move_to([x, Y0, 0], aligned_edge=DOWN), num_dashes=int(14 + 12 * b)) for b, x in zip((1.35, .9, .5, .12), X[6:])]); q = words("?", 80, GOLD, "SEMIBOLD").move_to([X[8] + .1, Y0 + 2.0, 0])
        self.play(FadeIn(st), FadeIn(base), FadeIn(zero), run_time=.5); self.on("a1", "expect"); self.play(LaggedStart(*[Create(f) for f in fut], lag_ratio=.4), run_time=1.5); self.play(FadeIn(q, scale=1.4), run_time=.4)

        # ---- the bag
        self.on("a1", "so", d=-.3); self.clear_all(.4); at = [-4.75, -.55, 0]; sk = sack(at, 1.12); mouth = A([at[0], at[1] + 1.4, 0]); row = tiles("THE BU ", 3.05, open=6, x0=-6.2); lamp = halo(.62, .7, row[6].at, GOLD, .34, .11, 10, .1); note = illustration(); self.play(FadeIn(note), FadeIn(sk, shift=UP * .2), FadeIn(lamp), *[FadeIn(t) for t in row], run_time=.8); self.add(lamp, *row)
        W = [wood(c, [-2.0 + 1.13 * k, .4, 0], .98) for k, c in enumerate("TTTTSSLN")]; self.play(LaggedStart(*[FadeIn(w, shift=UP * .3) for w in W], lag_ratio=.12), run_time=1.3)
        tb = self.renderer.time; when = [max(.05, self.t("b1", w, n, d) - tb) for w, n, d in (("t's", 0, -.3), ("t's", 0, -.15), ("t's", 0, 0), ("t's", 0, .15), ("s's", 0, -.2), ("s's", 0, 0), ("l", 0, -.1), ("n", 0, -.1))]; tot = max(when) + .8
        self.play(*[Succession(Wait(w_), MoveAlongPath(w, ArcBetweenPoints(w.get_center(), mouth, angle=.9), run_time=.7)) for w_, w in zip(when, W)], run_time=tot); self.play(*[FadeOut(w, scale=.3, shift=DOWN * .3) for w in W], sk.animate(rate_func=there_and_back).stretch(1.05, 0), run_time=.35)
        self.on("b1", "drawn", d=-.2); d0 = wood("S", mouth, .6); self.play(d0.animate(path_arc=-.5).move_to(row[6].at), run_time=.6); self.play(Wiggle(d0), run_time=.6); self.play(d0.animate(path_arc=.5).move_to(mouth), run_time=.45); self.play(FadeOut(d0, scale=.3), run_time=.15)

        # ---- beads that match the bag
        BY, HP = -2.2, 8.2; bx = [-2.05 + .98 * k for k in range(4)]; p = [ValueTracker(0) for _ in range(4)]
        bars = always_redraw(lambda: VGroup(*[Rectangle(width=.62, height=max(.01, HP * t.get_value()), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x, BY, 0], aligned_edge=DOWN) for x, t in zip(bx, p)])); lt = VGroup(*[glyph(c, [x, BY - .35, 0], 30, INK) for c, x in zip(LTR, bx)]); ln = Line([bx[0] - .5, BY, 0], [bx[3] + .5, BY, 0], color=SLATE, stroke_width=1.6)
        dash = VGroup(*[DashedVMobject(Rectangle(width=.8, height=HP * t, color=INK, stroke_width=2).move_to([x, BY, 0], aligned_edge=DOWN), num_dashes=int(16 + 26 * t)) for x, t in zip(bx, TRUE)]); nb = words("your beads", 34, INK, "SEMIBOLD").move_to([-.58, BY - .85, 0]); nd = words("dashed: the bag", 30, "#A4ACBE").move_to([.75, .75, 0])
        self.until(T["c1"] - .2); self.add(bars); self.play(FadeIn(lt), FadeIn(ln), LaggedStart(*[Create(d) for d in dash], lag_ratio=.15), FadeIn(nd), run_time=.9); self.on("c1", "beads"); self.play(*[t.animate.set_value(a) for t, a in zip(p, TRUE)], FadeIn(nb), run_time=1.1); self.on("c1", "better", d=-.4); self.play(Indicate(dash, 1.04, GOLD), run_time=.7)

        # ---- eight draws, in exactly the bag's proportions
        SX, PITCH, h = 2.65, .56, 1.38; sx = [SX + k * PITCH for k in range(8)]; sl = Line([sx[0] - .4, BY, 0], [sx[-1] + .4, BY, 0], color=SLATE, stroke_width=1.6); need = lambda P_: [-np.log2(P_[LTR.index(c)]) for c in DRAWS]; S1 = [bricks(b, x, BY + .02, .46, h=h) for b, x in zip(need(TRUE), sx)]; self.until(T["c2"] - .1); self.play(FadeIn(sl), run_time=.15)
        tm = [self.t("c2", "one", 0, -.35), self.t("c2", "two", 0, -.35), self.t("c2", "two", 0, .3), self.t("c2", "three", 0, -.3), *[self.t("c2", "three", 0, .42 + .32 * k) for k in range(4)]]
        for k, c in enumerate(DRAWS): w = wood(c, mouth, .46); self.until(tm[k]); fast = k > 3; self.play(w.animate(path_arc=-.8).move_to([sx[k], BY - .33, 0]), run_time=.17 if fast else .3); self.play(FadeIn(S1[k], shift=DOWN * .2), run_time=.1 if fast else .15)
        SW = sx[-1] - sx[0] + .56; cx = (sx[0] + sx[-1]) / 2; stone = slab(SW, 1.75 * h, [cx, BY]); sv = words("1.75", 72, INK, "SEMIBOLD").move_to([cx, BY + 1.2, 0])
        self.on("c2", "comes", d=-.1); self.play(*[Transform(s, VGroup(*[Rectangle(width=PITCH, height=1.75 * h / len(s), stroke_width=0, fill_color=GOLD, fill_opacity=.9).move_to([x, BY + 1.75 * h * (i + .5) / len(s), 0]) for i in range(len(s))])) for s, x in zip(S1, sx)], run_time=.8); self.play(FadeIn(stone), FadeIn(sv), *[FadeOut(s) for s in S1], run_time=.5)
        self.until(T["c3"]); gl = halo(2.2, 2.4, [at[0], at[1] - .2, 0], GOLD, .8, .05, 12, .8); self.play(FadeIn(gl), run_time=.5); self.add(sk); self.play(FadeOut(gl), run_time=.6); self.add(sk)
        l1 = words("the floor", 58, INK, "SEMIBOLD").move_to([cx, BY + 1.5, 0]); n1 = words("entropy", 44, "#E4E7EE").move_to([cx, BY + .75, 0]); self.on("d1", "floor", d=-.2); self.play(gone(sv), come(l1, .4), Indicate(stone, 1.04, "#A9AFBE"), run_time=.6); self.on("d1", "entropy", d=-.1); self.play(FadeIn(n1, shift=UP * .08), run_time=.4)

        # ---- the wrong beads
        self.on("e1", "expected", d=-.1); self.play(gone(nd, .3), *[t.animate.set_value(a) for t, a in zip(p, WRONGP)], run_time=1.2); gh = VGroup(*[bricks(b, x, BY + .02, .46, h=h) for b, x in zip(need(WRONGP), sx)]); self.on("e1", "same"); self.play(FadeOut(VGroup(l1, n1)), stone.animate.set_opacity(.25), LaggedStart(*[FadeIn(s, shift=DOWN * .2) for s in gh], lag_ratio=.16), run_time=1.2)
        red = hatch(SW, .875 * h, [cx, BY + 1.75 * h, 0]); tv = words("2.63", 60, GOLD, "SEMIBOLD").move_to([cx, BY + 2.625 * h + .42, 0]); self.on("e1", "two", d=-.3); self.play(FadeOut(gh), stone.animate.set_opacity(1), FadeIn(red, shift=DOWN * .15), FadeIn(tv, scale=1.2), FadeIn(l1), FadeIn(n1), run_time=.7)
        def lab_(s, x, c): return label(s, x, 3.1, 42, c, "SEMIBOLD")
        eq = VGroup(*[lab_(s_, 0, c_) for s_, c_ in (("average surprise", GOLD), ("=", INK), ("floor", "#C3C9D6"), ("+", INK), ("how wrong you are", WRONG))]); xx = 0
        for m in eq: m.shift(RIGHT * (xx - m.get_left()[0])); xx += m.width + .22
        eq.shift(LEFT * eq.get_center()[0]); self.on("e1", "extra", d=-.2); self.play(gone(VGroup(lamp, *row), .4), come(eq, .4), run_time=.6); k1 = words("KL divergence", 32, WRONG, "SEMIBOLD").move_to([eq[4].get_center()[0], 2.62, 0]); self.on("e1", "wrong", d=-.1); self.play(FadeIn(k1, shift=UP * .08), Indicate(red, 1.03, WRONG), run_time=.6)

        # ---- learning melts the red, never the stone
        self.until(T["e2"] - .15); m = ValueTracker(1); self.play(FadeOut(tv), run_time=.2); self.remove(red); live = refresh(lambda: hatch(SW, max(.02, .875 * h * m.get_value()), [cx, BY + 1.75 * h, 0])); self.add(live)
        kl = lambda: sum(a * np.log2(a / max(1e-6, t.get_value())) for a, t in zip(TRUE, p)) / .875; m.add_updater(lambda q: q.set_value(max(0, kl()))); self.add(m); self.play(*[t.animate.set_value(a) for t, a in zip(p, TRUE)], run_time=1.6); m.clear_updaters(); live.clear_updaters(); self.remove(live, m)
        self.on("e2", "stone", d=-.1); self.play(Indicate(stone, 1.04, "#A9AFBE"), run_time=.8); self.play(*[t.animate(rate_func=there_and_back).set_value(a) for t, a in zip(p, (.42, .30, .16, .12))], run_time=1.0)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
