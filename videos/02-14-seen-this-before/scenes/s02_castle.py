"""2.14, scene 2: a search and a step. One head finds the castle, and stops one place short."""
from kit import *

T = dict(a1=0.5, a2=7.8, b1=12.9, b2=16.3, c1=24.3, c2=28.1, d1=35.1, e1=40.4, e2=46.9, f1=52.5, f2=57.5, f3=62.9, g1=70.7)
END = 80.7
MUSIC = [(0, .5), (12, .25), (18, .55), (60, .45), (78, .2)]
CX = (-5.75, -3.65, -1.55, .55, 3.75, 5.85); CW = "crown castle feather apple castle".split(); TY, TS = -2.75, 1.5      # the close view: tiles below, rivers rising from them


def close_view(empty=True):
    t = [card(n, x, TY, TS) for n, x in zip(CW, CX)]; t.append(card(None, CX[5], TY, TS, GOLD)); return t


def close_rivers(level=.9, top=4.2): return [River(x, -1.83, top, gold=False, seed=k + 2, w=.34, level=level) for k, x in enumerate(CX[:5])]
def dots(): return VGroup(*[Dot(A(2.15 + .28 * (k - 1), TY), .07, color=SOFT) for k in range(3)])


class Castle(S):
    T, sid = T, "s02_castle"
    def construct(self):
        F = Folded(1.75, -2.35, 1.0); [c.shift(DOWN * 1.75) for c in F.A]; self.play(LaggedStart(*[FadeIn(c, shift=DOWN * .5) for c in F.A], lag_ratio=.18), run_time=min(self.left("a1", "started", least=2.), 6.0)); l1 = left_of("first reading", -6.55, 2.65, 26, SOFT); l2 = left_of("second reading", -6.55, -3.45, 26, SOFT); self.until(self.T["a2"] - 1.0); self.play(*[c.animate.shift(UP * 1.75) for c in F.A], FadeIn(l1), run_time=.6)
        self.play(LaggedStart(*[TransformFromCopy(a, b) for a, b in zip(F.A[:7], F.B[:7])], lag_ratio=.35), FadeIn(l2), run_time=self.left("a2", "castle", d=-.5, least=1.2)); self.play(TransformFromCopy(F.A[7], F.B[7]), run_time=.4); hole = card("", X12[8], -2.35, 1.0, GOLD); q = label("?", X12[8], -2.6, 60, GOLD, "BOLD"); self.play(FadeIn(hole), F.B[7][0].animate.set_stroke(GOLD, 5), run_time=.3)
        self.on("a2", "think", d=-.2); self.play(FadeIn(q, scale=1.4), run_time=.3); self.play(q.animate(rate_func=there_and_back).scale(1.25), run_time=1.3); self.until(self.T["b1"] - .15); self.play(FadeOut(q), FadeIn(F.B[8], shift=DOWN * .4), run_time=.4)

        # ---- how you did it
        self.on("b2", "back", d=-.2); spot = RoundedRectangle(width=1.14, height=1.4, corner_radius=.14, stroke_color=GOLD, stroke_width=8).move_to([X12[7], -2.35, 0]).set_z_index(5); trail = Line(A(X12[7], F.head + .05), A(X12[7], F.foot - .05), stroke_color=GOLD, stroke_width=7); self.play(FadeIn(spot), run_time=.2); self.play(spot.animate.move_to([X12[7], 1.75, 0]), Create(trail), run_time=.9)
        self.on("b2", "moved", d=-.1); step = hop(X12[7], X12[8], 2.42, color=GOLD, w=7); self.play(spot.animate.move_to([X12[8], 1.75, 0]), Create(step), run_time=.7); a, b = plate("search", X12[7] - 1.05, -.15, 36, GOLD), plate("step", X12[8] + .75, 3.25, 36, GOLD)
        self.on("b2", "search", d=-.1); self.play(FadeIn(a, shift=UP * .1), run_time=.3); self.on("b2", "step", d=-.1); self.play(FadeIn(b, shift=UP * .1), run_time=.3)

        # ---- one head tries it
        self.until(self.T["c1"] - .1); self.play(*[FadeOut(m) for m in (a, b, step, trail, spot, F.B[8])], *[c.animate.set_opacity(.35) for k, c in enumerate(F.A) if k not in (7, 8)], *[c.animate.set_opacity(.35) for c in F.B[:7]], run_time=.5); ill = tag(); self.add(ill); self.play(pop(F.B[7], 1.12), pop(F.A[7], 1.12), run_time=.9)
        self.on("c2", "query", d=-.3); Q = query(A(X12[7], F.head + .06), A(X12[7], -.30), ORANGE, 12, .36); qt = left_of("castle?", X12[7] + .5, -.85, 34, ORANGE); self.play(GrowFromPoint(Q, A(X12[7], F.head)), FadeIn(qt), run_time=.45); self.on("c2", "key", d=-.3); K = key(A(X12[7], F.foot - .06), A(X12[7], .10), "#2CC4B6", 12, .36); kt = left_of("castle", X12[7] + .5, .55, 34, TEALTEXT); self.play(GrowFromPoint(K, A(X12[7], F.foot)), FadeIn(kt), run_time=.45)
        self.on("c2", "beam", d=-.2); R = ray(A(X12[7], F.head), A(X12[7], F.foot), 1., most=13); self.play(FadeOut(Q), FadeOut(K), FadeOut(qt), FadeOut(kt), Create(R), F.A[7][0].animate.set_stroke(GOLD, 6), run_time=.6)
        self.until(self.T["d1"] - .1); V = pack("castle", X12[7], F.foot - .35, .78); self.play(FadeIn(V, scale=1.4), run_time=.3); self.play(V.animate.move_to([X12[7], F.head + .5, 0]), run_time=.9, rate_func=linear); wrong = card("castle", X12[8], -2.35, 1.0, WRONG); self.play(V.animate.move_to([X12[8], -2.2, 0]).scale(.8), run_time=.35); self.play(FadeOut(V), FadeIn(wrong), run_time=.3)
        self.on("d1", "short", d=-.7); st = hop(X12[7], X12[8], 2.42, color=WRONG, w=7); st[1].set_stroke(WRONG, 7); dsh = DashedVMobject(st[1].copy(), 9); pl = plate("one place short", X12[8] + .2, 3.35, 34, WRONG); self.play(Create(dsh), FadeIn(pl), F.A[8][0].animate.set_stroke(WRONG, 5), run_time=.5)

        # ---- GPT-2's own
        self.until(self.T["e1"] - .1); self.play(*[FadeOut(m) for m in (pl, dsh, wrong, hole, ill, R)], F.A[8][0].animate.set_stroke(INK, 3), run_time=.4); src = tag("GPT-2 small, block 1, head 2"); c2 = strip("into the cup until the cup".split(), -.75, 32, .12, h=.74); bg = Rectangle(width=14.3, height=2.2, stroke_width=0, fill_color=BG, fill_opacity=.9).move_to([0, -.02, 0]); self.add(src)
        self.on("e1", "went", d=-.5); self.play(FadeIn(c2), run_time=.3); z = [t.get_center()[0] for t in c2]; cc = hop(z[5], z[2], -.34, w=9); self.on("e1", "cup", 1, d=-.4); self.play(Create(cc), run_time=.6); self.until(self.T["e2"] - .1); self.play(FadeOut(c2), FadeOut(cc), run_time=.3)
        lo = VGroup(*[CubicBezier(A(X12[7] - .3, F.head), A(X12[7] - 1.0, F.head + 1.25), A(X12[7] + 1.0, F.head + 1.25), A(X12[7] + .3, F.head), stroke_color=WARM, stroke_width=w_, stroke_opacity=o) for w_, o in ((16, .11), (6, .75))]); R2 = ray(A(X12[7], F.head), A(X12[7], F.foot), .55, most=13); p1, p2 = plate("47%", X12[7] - 1.0, .55, 40, WARM), plate("53% on itself", X12[7] - 2.15, -.95, 30, SOFT)
        self.play(Create(R2), Create(lo), run_time=.6); self.on("e2", "half", d=-.2); self.play(FadeIn(p1), run_time=.25); self.play(FadeIn(p2), run_time=.25); p3 = plate("0%", X12[8] + .1, .55, 40, WRONG); self.on("e2", "none", d=-.2); self.play(FadeIn(p3), F.A[8].animate(rate_func=there_and_back).scale(1.18), run_time=.6)

        # ---- the feather's own river
        self.until(self.T["f1"] - .1); self.play(*[FadeOut(m) for m in (R2, lo, p1, p2, p3, src)], run_time=.3); miss = ray(A(X12[7], F.head), A(X12[8], F.foot), .8, most=13); self.play(Create(miss), run_time=.7); self.play(miss.animate.set_stroke(WRONG), run_time=.25); self.play(FadeOut(miss), run_time=.35); qq = label("feather??", X12[7], -.75, 40, ORANGE); self.on("f1", "ask", 2, d=-.3); self.play(FadeIn(qq, shift=UP * .15), run_time=.3)
        self.until(self.T["f2"] - .1); C = close_view(); R = close_rivers(); d = dots(); keep = {6: 0, 7: 1, 8: 2, 9: 3}; self.play(FadeOut(qq), FadeOut(l1), FadeOut(l2), *[FadeOut(c) for k, c in enumerate(F.A) if k not in keep], *[FadeOut(c) for c in F.B[:7]], *[ReplacementTransform(F.A[k], C[i]) for k, i in keep.items()], ReplacementTransform(F.B[7], C[4]), FadeIn(C[5]), FadeIn(d), run_time=.8); self.play(*[FadeIn(r) for r in R], run_time=.4)
        ky = [key(A(x + .25, .9), A(x + .95, 2.0), "#2CC4B6", 11, .32) for x in CX[:4]]; self.on("f2", "key", d=-.3); self.play(LaggedStart(*[GrowFromPoint(k, A(x, .8)) for k, x in zip(ky, CX)], lag_ratio=.15), run_time=.7); self.on("f2", "river", d=-.3); self.play(*[r.to("bright", 1.4) for r in R[:4]], run_time=.35); self.play(*[r.to("bright", 0) for r in R[:4]], run_time=.45)
        self.until(self.T["f3"] - .1); self.play(*[FadeOut(k) for k in ky], *[R[k].to("level", .22) for k in (0, 1, 3, 4)], *[C[k].animate.set_opacity(.3) for k in (0, 1, 3, 4, 5)], run_time=.4); x = CX[2]; box = lambda s, y, c=INK, e="#3B82F6": VGroup(RoundedRectangle(width=3.7, height=.92, corner_radius=.13, stroke_color=e, stroke_width=4, fill_color="#16294F", fill_opacity=.96).move_to([x + 2.55, y, 0]), label(s, x + 2.55, y - .13, 38, c), Line(A(x + .2, y), A(x + .7, y), color=e, stroke_width=4))
        b1, b2, b3 = box("feather", -.95), box("place 9", .2), box("castle", 1.35, WRONG, WRONG); self.on("f3", "feather", 1, d=-.25); self.play(FadeIn(b1, shift=RIGHT * .2), run_time=.3); self.on("f3", "place", d=-.25); self.play(FadeIn(b2, shift=RIGHT * .2), run_time=.3); self.on("f3", "castle", d=-.7); cross = VGroup(*[Line(A(x + 2.55 - 1.5, 1.35 - s * .33), A(x + 2.55 + 1.5, 1.35 + s * .33), color=WRONG, stroke_width=8) for s in (1, -1)]); self.play(FadeIn(b3), run_time=.3); self.play(Create(cross), run_time=.4)

        # ---- if you could write one note
        self.until(self.T["g1"] - .1); big = card("feather", -2.3, -.55, 3.4); R2 = River(1.6, -4.1, 4.1, gold=False, seed=4, w=.9); self.play(*[FadeOut(m) for m in (b1, b2, b3, cross, d, *R, *[C[k] for k in (0, 1, 3, 4, 5)])], ReplacementTransform(C[2], big), FadeIn(R2), run_time=.8)
        s = ValueTracker(0.); N = note(None, 0, 0, 2.0, GOLD); tick = lambda q: q; hang = redraw(lambda: VGroup(N.copy().rotate(.10 * np.sin(1.9 * self.renderer.time), about_point=A(-.84, 0)).shift(A(3.75, .3)), Line(A(1.6, .55), A(2.85, .3), color=GOLD, stroke_width=5))); self.on("g1", "note", d=-.3); self.play(FadeIn(hang, shift=LEFT * .4), run_time=.5); hang.suspend_updating(); hang.resume_updating()
        self.on("g1", "say", d=-.2); w8 = label("?", 3.95, -.25, 110, GOLD, "BOLD").set_z_index(6); self.play(FadeIn(w8, scale=1.3), run_time=.4); self.play(w8.animate(rate_func=there_and_back).scale(1.15), run_time=2.2); self.until(END - .1); print("animations:", self.renderer.num_plays)
