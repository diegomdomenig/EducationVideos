"""2.1, scene 2: tokens, the table, all words at once, and places."""
from kit import *

T = dict(a1=0.4, a2=4.9, b1=10.2, b2=17.6, c1=25.4, c2=27.7, d1=37.9, d2=38.9, e1=45.6, e2=48.2, e3=55.2, f1=59.5, g1=66.5, g2=73.4)
END = 80.4
MUSIC = [(0, .6), (10, .5), (24, .35), (34, .1), (37, .7), (52, .5), (60, .4), (76, .6)]


class AtOnce(VoiceScene):
    T, sid = T, "s02_at_once"
    def construct(self):
        S = row(); self.add(S); S.save_state(); big, yc = 1.1, .15; mids = [(XS[k] + XS[k + 1]) / 2 * big for k in range(12)]; self.play(S.animate.scale(big).move_to([S.get_x() * big, yc, 0]), run_time=.8)
        self.on("a1", "cut"); self.play(LaggedStart(*[ShowPassingFlash(Line([x, yc + .8, 0], [x, yc - .8, 0], color=GOLD, stroke_width=4), time_width=.6) for x in mids], lag_ratio=.08), run_time=1.5)
        ids = VGroup(*[label(str(i), XS[k] * big, yc - .72, 22, SOFT, "MEDIUM") for k, (_, i) in enumerate(BARS["tokens"])]); self.on("a1", "words"); self.play(LaggedStart(*[FadeIn(i, shift=UP * .1) for i in ids], lag_ratio=.07), run_time=1.2)
        self.on("a2", "every"); self.play(LaggedStart(*[t.animate(rate_func=there_and_back).shift(UP * .14) for t in S], lag_ratio=.12), run_time=1.6); self.until(T["a2"] + 3.5); n = label("13 tokens", 0, 1.5, 58); self.play(FadeIn(n, scale=.95), run_time=.35)
        # ---- the table
        self.until(T["b1"] - .3); B = Band(0, -1.42); bn = label("the table: one row for each of 50,257 tokens", 0, -.62, 24, SOFT); self.play(FadeOut(n), Restore(S), *[i.animate.scale(20 / 22).move_to([XS[k], i.get_y() + GROUND - .62 - (yc - .72), 0]) for k, i in enumerate(ids)], FadeIn(B, shift=DOWN * .5), FadeIn(bn, shift=DOWN * .5), run_time=.9); base = -.62; V = [cells(sum(map(ord, w))) for w in WORDS]; C = VGroup(*[column(v, XS[k], base) for k, v in enumerate(V)])
        self.on("b1", "gets"); self.play(LaggedStart(*[lift([x, GROUND + .3, 0], [x, base, 0], GOLD) for x in XS], lag_ratio=.05), FadeOut(bn), run_time=.8); self.play(LaggedStart(*[FadeIn(c, shift=UP * .35) for c in C], lag_ratio=.05), run_time=.8)
        seven = label("768 numbers each", 0, 1.75, 34); self.on("b1", "768"); self.play(FadeIn(seven, shift=UP * .1), run_time=.35)
        self.on("b2", "cup"); dim = [c.animate.set_opacity(.18) for k, c in enumerate(C) if k not in (8, 11)] + [S[k].animate.set_opacity(.3) for k in range(13) if k not in (8, 11)]; frame = lambda k: SurroundingRectangle(C[k], color=GOLD, buff=.07, corner_radius=.08, stroke_width=3); hl = Rectangle(width=10.6, height=B.rowh, stroke_color=GOLD, stroke_width=3).move_to([0, -1.42, 0]); f = VGroup(frame(8), frame(11)); self.play(*dim, *gild([S[8], S[11]]), run_time=.4)
        self.on("b2", "same"); self.play(Create(hl), run_time=.5); self.play(*[lift([XS[k], -1.4, 0], [XS[k], base + .5, 0], GOLD, 5) for k in (8, 11)], FadeIn(f), FadeOut(seven), run_time=.5); eq = label("identical", (XS[8] + XS[11]) / 2, 1.65, 30, GOLD); self.play(FadeIn(eq), run_time=.3)
        # ---- how will it go through them?
        self.until(T["c1"] - .25); self.play(FadeOut(f), FadeOut(eq), FadeOut(hl), FadeOut(B), FadeOut(ids), *[S[k].animate.set_opacity(1) for k in range(13) if k not in (8, 11)], *gild([S[8], S[11]], INK), *[c.animate.set_opacity(.30) for c in C], run_time=.5)
        l = glow_dot([XS[0], 1.75, 0], .1, INK); self.play(FadeIn(l), run_time=.3); self.on("c2", "start"); self.play(l.animate.move_to([XS[4], 1.75, 0]), LaggedStart(*[C[k].animate(rate_func=there_and_back).set_opacity(.75) for k in range(5)], lag_ratio=.5), run_time=2.4); self.play(l.animate.move_to([XS[0], 1.75, 0]), run_time=.7)
        q = label("one after another?", 0, 2.45, 40); self.on("c2", "natural"); self.play(FadeIn(q), run_time=.4); self.until(T["d1"] - .05); self.play(FadeOut(l), FadeOut(q), run_time=.2)
        self.until(T["d1"] + .65); self.play(*[c.animate.set_opacity(1).shift(UP * .2) for c in C], run_time=.45); q = label("all at once", 0, 2.3, 48, GOLD); self.play(FadeIn(q), run_time=.3); self.on("d2", "was"); self.play(S[12].animate(rate_func=there_and_back).shift(UP * .18), run_time=.6); self.on("d2", "she"); self.play(S[0].animate(rate_func=there_and_back).shift(UP * .18), run_time=.6)
        # ---- the suitcase, for comparison
        self.until(T["e1"] - .2); ci = cite("Vaswani et al. 2017, Attention Is All You Need"); self.play(FadeOut(q), FadeIn(ci), run_time=.35); K = suitcase(XS[0], 2.15, 1.25); wire = Line([XS[0], 2.0, 0], [XS[12], 2.0, 0], color="#48506A", stroke_width=3); self.on("e2", "suitcase"); self.play(FadeIn(K), FadeIn(wire), *[c.animate.set_opacity(.22) for c in C[1:]], run_time=.35); self.bring_to_front(K); rt = max(.25, (self.t("e3") - self.renderer.time - .3) / 12)
        for k in range(1, 13): self.play(K.animate.move_to([XS[k], 2.15, 0]), C[k].animate.set_opacity(1), run_time=rt)
        self.on("e3", "without"); [c.set_opacity(.3) for c in C]; self.play(FadeOut(K, shift=UP * .8), FadeOut(wire), *[c.animate.set_opacity(1) for c in C], run_time=.45); nm = label("the transformer", 0, 2.1, 56); self.on("e3", "call"); self.play(FadeIn(nm, shift=UP * .1), run_time=.45)
        # ---- who came first?
        self.until(T["f1"] - .1); self.play(FadeOut(nm), FadeOut(ci), run_time=.35)
        def swap(t):
            d = XS[8] - XS[5]; hop = lambda m, s: m.animate(path_arc=s * .9).shift(RIGHT * d * (1 if s < 0 else -1)); a, b = VGroup(S[5], C[5]), VGroup(S[8], C[8]); self.play(a.animate(path_arc=-.5).shift(RIGHT * d), b.animate(path_arc=-.5).shift(LEFT * d), run_time=t); S.submobjects[5], S.submobjects[8] = S[8], S[5]; C.submobjects[5], C.submobjects[8] = C[8], C[5]
        self.on("f1", "bottle"); self.play(*[S[k][0].animate.set_stroke(GOLD) for k in (5, 8)], run_time=.3); self.until(T["f1"] + 4.0); swap(.9); self.until(T["f1"] + 6.2); swap(.8); self.play(*[S[k][0].animate.set_stroke(INK) for k in (5, 8)], run_time=.2)
        # ---- places
        self.until(T["g1"] + .9); P = VGroup(*[VGroup(tile(str(k + 1), XS[k], 2.95, INK, 22, .5, .6), column(cells(900 + k, 8) * .8, XS[k], 0).scale(.36).move_to([XS[k], 2.28, 0])) for k in range(13)]); pn = label("a second table: one row for each place", 0, 3.42, 24, SOFT); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .15) for p in P], lag_ratio=.07), FadeIn(pn), run_time=1.3)
        self.on("g2", "adds"); D = columns().shift(UP * .2); plus = VGroup(*[label("+", XS[k], 1.52, 30, GOLD) for k in range(13)]); self.play(FadeIn(plus), run_time=.2); self.play(*[p[1].animate.move_to(C[k]).set_opacity(0) for k, p in enumerate(P)], *[Transform(a, b) for a, b in zip(C, D)], run_time=.9)
        self.on("g2", "cups"); g = VGroup(*[VGroup(SurroundingRectangle(D[k], color=GOLD, buff=.07, corner_radius=.08, stroke_width=3), tile(f"cup + {k + 1}", XS[k], 1.98, GOLD, 24, .54)) for k in (8, 11)]); self.play(FadeOut(plus), FadeOut(pn), FadeOut(P), FadeIn(g), *[C[k].animate.set_opacity(.25) for k in range(13) if k not in (8, 11)], run_time=.4)
        self.until(END - 1.35); E = columns(); self.play(FadeOut(g), *[Transform(a, b) for a, b in zip(C, E)], FadeIn(edge()), run_time=.6); self.until(END - .1); print("animations:", self.renderer.num_plays)
