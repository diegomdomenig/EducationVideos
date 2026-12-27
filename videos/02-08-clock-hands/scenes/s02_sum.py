"""2.8, scene 2: scores, shares, and a sum that doesn't care about order."""
from kit import *

T = dict(a1=0.5, a2=3.7, a3=10.6, b1=16.2, b2=22.0, b3=26.9, c1=30.0)
END = 38.8
MUSIC = [(0, .45), (20, .5), (30, .4)]
W = (.4156, .0563, .4156, .0563, .0563)


class Sum(TimedScene):
    def construct(self):
        w = cues("s02_sum", T); h = Headline(.1, .92, last=False); ill = tag("illustration: numbers chosen by hand"); self.play(*[FadeIn(t, shift=UP * .2) for t in h.tiles], FadeIn(ill), run_time=.45); self.until(w("a1", "order", d=-.3)); swing(self, h, .8); self.until(T["a2"] - .35); swing(self, h, .7); self.play(h.all.animate.shift(DOWN * 2.85), run_time=.4); h.y = -2.75
        foot = -1.85; K = {n: key(A(t.get_x(), foot), A(t.get_x(), foot + 1.25), TEALHAND, 10, .32) for n, t in h.nouns.items()}; u = hand(-1 / 6, 1.25); q = query(A(h.xs[4], foot), A(h.xs[4] + u[0], foot + u[1]), ORANGE, 10, .32)
        self.until(w("a2", "poor", d=-.1)); self.play(GrowFromPoint(q, A(h.xs[4], foot)), h.tiles[4][0].animate.set_stroke(ORANGE), run_time=.45); self.until(w("a2", "nouns", d=-.25)); self.play(*[GrowFromPoint(a, A(h.nouns[n].get_x(), foot)) for n, a in K.items()], run_time=.45)
        ys = -.15; S = {n: label("2", h.nouns[n].get_x(), ys, 54, INK, "BOLD") for n in K}; small = VGroup(*[label("0", h.xs[j], ys, 40, DIM, "BOLD") for j in (1, 3, 4)]); sc = left_of("score", -6.75, ys + .65, 24, DIM); self.until(w("a2", "score", d=-.5)); self.play(*[FadeIn(s, scale=1.4) for s in S.values()], FadeIn(small), FadeIn(sc), run_time=.4)
        base, tall = .95, 4.6; B = {n: VGroup(Rectangle(width=1.5, height=tall * .4156, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([h.nouns[n].get_x(), base, 0], aligned_edge=DOWN), label("42%", h.nouns[n].get_x(), base + tall * .4156 + .16, 36, INK)) for n in K}; b0 = VGroup(*[VGroup(Rectangle(width=1.5 if j != 3 else .7, height=tall * .0563, stroke_width=0, fill_color=SOFT, fill_opacity=.7).move_to([h.xs[j], base, 0], aligned_edge=DOWN), label("6%", h.xs[j], base + tall * .0563 + .14, 26, DIM)) for j in (1, 3, 4)])
        self.until(w("a3", "softmax", d=-.2)); self.play(*[GrowFromEdge(b[0], DOWN) for b in (*B.values(), *b0)], FadeOut(sc), run_time=.7); self.until(w("a3", "42", d=-.2)); self.play(*[FadeIn(b[1], shift=UP * .1) for b in B.values()], run_time=.35); self.until(w("a3", "small", d=-.1)); self.play(*[FadeIn(b[1]) for b in b0], run_time=.35)

        # ---- everything that belongs to a noun goes with it
        self.until(w("b1", "swap", d=-.2)); a, b = h.names[0], h.names[2]; things = lambda n: [K[n], S[n], B[n]]
        swing(self, h, 1.5, (things(a), things(b)), arc=.32); self.until(w("b1", "key", d=-.1)); [self.play(*[pop(d[n], 1.15) for n in K], run_time=.38) for d in (K, S)]; V = {n: block(h.nouns[n].get_x(), base + .95, .42) for n in K}; self.play(*[FadeIn(v, scale=1.6) for v in V.values()], run_time=.3)
        self.until(w("b2", "adds", d=-.35)); top = 2.55; self.play(*[FadeOut(x) for x in (small, b0, *K.values(), q, *S.values(), *B.values())], *[V[n].animate.move_to([x, .35, 0]) for n, x in zip(K, (-3.9, -.9))], run_time=.6)
        cards = lambda order, y: VGroup(*[VGroup(RoundedRectangle(width=2.35, height=.95, corner_radius=.14, stroke_color=VIOLET, stroke_width=3, fill_color=mixc(PANEL, VIOLET, .16), fill_opacity=1).move_to([x, y, 0]), label(f"0.42 {n}", x, y - .12, 36, INK)) for n, x in zip(order, (-4.4, -1.1))], label("+", -2.75, y - .16, 50, INK), label("=", .8, y - .16, 50, INK)); L1, L2 = cards(("dog", "man"), 1.75), cards(("man", "dog"), -.05)
        res = lambda y: VGroup(RoundedRectangle(width=5.0, height=.95, corner_radius=.14, stroke_color=VIOLET, stroke_width=4, fill_color=mixc(PANEL, VIOLET, .30), fill_opacity=1).move_to([4.05, y, 0]), label("0.42 dog, 0.42 man", 4.05, y - .12, 36, INK)); r1, r2 = res(1.75), res(-.05)
        self.play(*[ReplacementTransform(V[n], L1[i]) for i, n in enumerate(("dog", "man"))], FadeIn(L1[2:]), run_time=.45); self.play(FadeIn(r1, shift=RIGHT * .2), run_time=.3); self.until(w("b2", "care", d=-.3)); self.play(TransformFromCopy(L1[0], L2[1], path_arc=1.2), TransformFromCopy(L1[1], L2[0], path_arc=1.2), FadeIn(L2[2:]), run_time=.7); self.play(TransformFromCopy(r1, r2), run_time=.4)

        # ---- the bag, and back on the line
        self.until(T["b3"] - .2); sack = bag(0, -1.4, 1.35); sack[1:].set_z_index(4); sack[0].set_z_index(1); [t.set_z_index(2) for t in h.tiles]; self.play(*[FadeOut(o) for o in (L1, L2, r1, r2, ill)], FadeIn(sack), *[t.animate.move_to([x, 2.6 - .25 * (k % 2), 0]).scale(.72).rotate(r) for k, (t, x, r) in enumerate(zip(h.tiles, (-1.5, .9, -.2, 1.5, .2), (.3, -.4, .2, .5, -.2)))], run_time=.55)
        self.until(w("b3", "thrown", d=-.1)); self.play(LaggedStart(*[t.animate.move_to([x, -1.35, 0]).rotate(r) for t, x, r in zip(h.tiles, (-.7, .7, 0, .9, -.1), (-.8, .7, 1.1, -.4, -.9))], lag_ratio=.12), run_time=1.0)
        self.until(T["c1"] - .1); g = Headline(-2.85, .8, last=False); rv = [River(x, -2.3, 4.2, gold=False, seed=j + 2, w=.36) for j, x in enumerate(g.xs)]; [r.v["top"].set_value(-2.2) for r in rv]; self.play(*[FadeOut(t) for t in h.tiles], FadeOut(sack), LaggedStart(*[FadeIn(t, shift=DOWN * .8) for t in g.tiles], lag_ratio=.1), run_time=.7)
        self.until(w("c1", "says", d=-.4)); slot = VGroup(*[tile("?", x, -1.35, GOLD, 44, .9, 1.25, "#12151E", 4) for x in g.xs]); self.add(*rv); self.play(*[r.to("top", 4.2) for r in rv], run_time=1.0); self.until(w("c1", "bottom", d=-.4)); self.play(LaggedStart(*[FadeIn(s, shift=RIGHT * .1) for s in slot], lag_ratio=.12), run_time=.7)
        self.until(w("c1", "question", d=-.1)); self.play(LaggedStart(*[pop(s, 1.2) for s in slot], lag_ratio=.12), run_time=1.1); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
