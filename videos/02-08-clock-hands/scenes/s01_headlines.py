"""2.8, scene 1: two headlines, and one answer to both."""
from kit import *

T = dict(a1=0.6, a2=5.5, b1=11.5, b2=16.1, b3=24.6, c1=34.3, c2=38.6)
END = 44.7
MUSIC = [(0, .5), (12, .4), (24, .25), (32, .6)]


class Headlines(TimedScene):
    def construct(self):
        w = cues("s01_headlines", T); h = Headline(.2); self.play(FadeIn(h.tiles[5]), run_time=.2)
        for j, word in enumerate(("dog", "bites", "man")): self.until(w("a1", word, d=-.12)); self.play(FadeIn(h.tiles[j], shift=UP * .25), run_time=.22)
        self.until(w("a1", "poor", d=-.25)); self.play(FadeIn(h.tiles[3]), FadeIn(h.tiles[4], shift=UP * .25), run_time=.25); self.until(w("a1", "filled", d=-.1)); a = h.answer("man"); back = lambda: ArcBetweenPoints(A(h.xs[5], .95), A(h.xs[2], .95), angle=1.5, stroke_color=GOLD, stroke_width=8); k1 = back(); self.play(FadeIn(a, shift=DOWN * .25), pop(h.nouns["man"], 1.1), Create(k1), run_time=.6)
        self.until(w("a2", "trade", d=-.35)); swing(self, h, 1.0, more=[FadeOut(a, shift=UP * .3), FadeOut(k1)]); self.until(w("a2", "dog", 2, d=-.25)); b = h.answer("dog"); k2 = back(); self.play(Create(k2), FadeIn(b, shift=DOWN * .25), pop(h.nouns["dog"], 1.1), run_time=.5)

        # ---- both of them, through one layer of attention
        self.until(T["b1"] - .15); k = .74; P, Q = Headline(.45, k, -2.42, last=False), Headline(-3.05, k, -2.42, ("man", "dog"), last=False); self.play(FadeOut(b), FadeOut(k2), ReplacementTransform(VGroup(*h.tiles[:5]), Q.all), FadeOut(h.tiles[5]), FadeIn(P.all, shift=DOWN * .4), run_time=.8)
        W = (.4156, .0563, .4156, .0563); rays = [VGroup(*[beam(r.xs[4], r.xs[j], r.y + .55, q, lift=.55 + .17 * abs(r.xs[4] - r.xs[j]), most=13) for j, q in enumerate(W)]) for r in (P, Q)]; lay = label("one layer of attention", -2.42, 3.4, 30, SOFT)
        self.until(w("b1", "layer", d=-.3)); self.play(FadeIn(lay), *[Create(b_[1]) for r in rays for b_ in r], run_time=1.0); self.add(*rays); self.until(w("b2", "looks", d=-.3)); self.play(*[pop(r.tiles[4][1], 1.15) for r in (P, Q)], *[r.tiles[4][0].animate.set_stroke(ORANGE) for r in (P, Q)], run_time=.6)
        self.until(w("b2", "collects", d=-.35)); run = [];
        for r, g in zip((P, Q), rays):
            for j in (0, 2): c = g[j][1].copy(); c.reverse_points(); run.append((block(r.xs[j], r.y + .5, .26), c))
        self.add(*[b_ for b_, _ in run]); self.play(*[MoveAlongPath(b_, c) for b_, c in run], run_time=1.0)
        def card(y): return VGroup(RoundedRectangle(width=3.75, height=1.75, corner_radius=.18, stroke_color=VIOLET, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([4.88, y, 0]), *[left_of(s, 3.25, y + d - .1, 30, INK) for s, d in (("dog", .38), ("man", -.38))], *[label("0.41563", 5.6, y + d - .1, 32, VIOLET, "BOLD") for d in (.38, -.38)])
        C = [card(r.y + .55) for r in (P, Q)]; self.play(*[ReplacementTransform(VGroup(run[2 * i][0], run[2 * i + 1][0]), C[i]) for i in (0, 1)], run_time=.5)
        self.until(w("b2", "same", d=-.25)); eq = label("=", 4.88, -.95, 60, GOLD, "BOLD"); self.play(FadeIn(eq, scale=1.6), run_time=.35); self.until(w("b2", "digit", d=-.5)); self.play(*[pop(VGroup(c[3], c[4]), 1.15) for c in C], run_time=.7)
        self.until(w("b3", "nothing", d=-.2)); swing(self, P, .8); swing(self, P, .7); self.until(w("b3", "who", d=-.35)); q1, q2 = (VGroup(label("?", r.xs[2], r.y + .85, 66, GOLD)) for r in (P, Q)); self.play(*[r.animate.set_stroke(opacity=.12) for r in rays], FadeOut(eq), *[t[0].animate.set_stroke(GOLD) for r in (P, Q) for t in (r.tiles[2],)], FadeIn(q1, shift=DOWN * .1), FadeIn(q2, shift=DOWN * .1), run_time=.5)

        # ---- title, over a clock that turns
        self.until(T["c1"] - 3.4); everything_out(self, t=.4)
        def big(m, c, v): face(c, 0, 0, 3.55, v["on"] * .8, 12, .4); [needle(c, 0, 0, l, m.time * s + p, "#AEB6C9", v["on"] * o, w=q) for l, s, p, o, q in ((3.2, .11, .02, .55, .05), (2.5, .03, .30, .45, .07), (1.7, .008, .62, .40, .09))]
        ck = Painted(big, True, on=1.); veil = Rectangle(width=13.6, height=2.5, stroke_width=0, fill_color=BG, fill_opacity=.78); t = words("Clock Hands", 104, INK, "SEMIBOLD").move_to([0, .35, 0]); s = words("How a Model Knows Word Order", 34, GOLD).move_to([0, -.75, 0]); self.play(FadeIn(ck), FadeIn(veil), FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.4)

        # ---- the plan
        self.until(T["c1"] - .35); self.play(*[FadeOut(o) for o in (ck, veil, t, s)], run_time=.35); g = Headline(-2.85, .8, last=False); rv = [River(x, -2.3, 4.2, gold=False, seed=j + 2, w=.36) for j, x in enumerate(g.xs)]; [r.v["top"].set_value(-2.2) for r in rv]; self.add(*rv); self.play(FadeIn(g.all), *[r.to("top", 4.2) for r in rv], run_time=.9)
        self.until(w("c1", "told", d=-.35)); pl = VGroup(*[tile(str(j + 1), x, -.9, GOLD, 48, .95, 1.25, "#12151E", 3) for j, x in enumerate(g.xs)]); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .6) for p in pl], lag_ratio=.18), run_time=1.0); self.until(w("c1", "hurried", d=-.1)); self.play(FadeOut(pl, shift=UP * .8), run_time=.5)
        self.until(T["c2"] - .25); X = (-5.1, -1.7, 1.7, 5.1); box = [RoundedRectangle(width=3.0, height=3.4, corner_radius=.2, stroke_color=EDGE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([x, 0, 0]) for x in X]
        inside = [label("1 2 3", X[0], -.25, 60, INK), VGroup(*[lamp(X[1] + (j - 1) * .82, .45 - i * .9, .27, on) for i, r in enumerate(((0, 1, 1), (1, 0, 0))) for j, on in enumerate(r)]), wave(X[2] - 1.2, X[2] + 1.2, 0, .75, 1.6, 0, INK, 7)]
        dial = Painted(lambda m, c, v: (face(c, X[3], 0, 1.2, v["on"]), needle(c, X[3], 0, 1.0, .06 + m.time * .22, GOLD, v["on"])), True, on=0.); dial.set_z_index(3)
        self.play(*[FadeOut(o, run_time=.25) for o in (*rv, g.all)], *[FadeIn(b_) for b_ in box], FadeIn(inside[0]), run_time=.4); self.add(dial)
        self.until(w("c2", "bad", d=-.1)); x0 = cross(X[0], 0, .85, 12); self.play(Create(x0), run_time=.4); t1 = w("c2", "repairing", d=-.2); self.until(t1); self.play(FadeIn(inside[1]), run_time=.35); self.play(Create(cross(X[1], 0, .85, 12)), run_time=.35); self.play(FadeIn(inside[2]), run_time=.35); self.until(w("c2", "breaks", d=-.3)); self.play(Create(cross(X[2], 0, .85, 12)), run_time=.35); self.play(dial.to("on", 1), run_time=.4); self.until(END - .4); everything_out(self, t=.35); print("animations:", self.renderer.num_plays)
