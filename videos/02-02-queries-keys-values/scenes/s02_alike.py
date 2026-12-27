"""2.2, scene 2: scoring words by how alike they are. The second "cup" finds itself."""
from kit import *

T = dict(a1=0.4, a2=4.0, a3=7.9, a4=13.6, b1=16.3, b2=23.1, b3=27.5, c1=35.9, c2=42.1, c3=45.5, d1=48.2, d2=50.1, d3=57.2, d4=61.2, e1=65.6, e2=68.2, e3=74.5, f1=79.1, f2=82.7, g1=89.0, g2=92.3)
END = 99.1
MUSIC = [(0, .3), (14, .5), (34, .4), (50, .6), (66, .1), (70, .6), (80, .4)]
XS = [-2.95, -.95, 1.05, 3.05, 5.05]; TOP = .35; FOOT = -2.75


class Alike(TimedScene):
    def construct(self):
        w = cues("s02_alike", T); S = two(SENT, .5, (12,)); low = S[8].get_bottom()[1] - .14; self.play(FadeIn(S), run_time=.4)
        self.until(w("a1", "second", d=-.3)); self.play(S[12][0].animate.set_stroke(INK), S[12][1].animate.set_color(INK), S[11][0].animate.set_stroke(GOLD, 3.5), S[11][1].animate.set_color(GOLD), run_time=.4)
        self.until(w("a2", "learn", d=-.2)); x = lambda k: S[k].get_x(); hop = beam(x(12), x(11), low, .3, lift=-1.0)[1]; self.play(Create(hop), run_time=.5); self.until(w("a3", "further", d=-.4)); self.play(FadeOut(hop), run_time=.3)
        und = Line(A(S[6].get_left()[0], low), A(S[8].get_right()[0], low), stroke_width=6, color=GOLD); self.play(GrowFromEdge(und, LEFT), run_time=.6)
        self.until(w("a4", "find", d=-.4)); far = beam(x(11), x(8), low - .1, .4, lift=-1.7)[1]; self.play(Create(far), run_time=.8); self.until(w("a4", "one", d=.3))

        # ---- five words, six cells each
        self.until(w("b1", "drop", d=-.2)); pick = [5, 6, 8, 9, 11]; at0, at1 = A(.2, -.92), A(-.05, .15); big = lambda m: m.scale(1.18, about_point=at0).shift(at1 - at0); five = big(VGroup(*[tile(s, X, FOOT, GOLD if k == 4 else INK, 28) for k, (s, X) in enumerate(zip(FIVE, XS))]))
        self.play(FadeOut(far), FadeOut(und), *[FadeOut(t, shift=DOWN * .4) for k, t in enumerate(S) if k not in pick], run_time=.5); self.play(*[ReplacementTransform(S[k], five[j]) for j, k in enumerate(pick)], run_time=.8); ill = tag(); self.play(FadeIn(ill), run_time=.2)
        dark = [big(column([0] * 6, X, TOP)) for X in XS]; cols = [big(column(v, X, TOP)) for v, X in zip(CUP["river"], XS)]
        self.until(w("b1", "river", d=-.3)); self.play(LaggedStart(*[FadeIn(d, shift=UP * .4) for d in dark], lag_ratio=.15), run_time=1.0); names = big(cellnames(-3.65, TOP))
        self.until(w("b2", "names", d=-.4)); self.play(LaggedStart(*[FadeIn(n) for n in names], lag_ratio=.15), run_time=.8)
        for word, idx in (("bottle", 0), ("cup", 1), ("small", 2), ("late", 3), ("fuller", 4), ("emptier", 5)): self.until(w("b3", word, d=-.15)); self.play(names[idx].animate.set_color(GOLD), run_time=.2)
        self.until(w("c1") - .1); self.play(names.animate.set_color(SOFT), run_time=.3); lit = lambda j: AnimationGroup(FadeOut(dark[j]), FadeIn(cols[j]))
        self.play(lit(1), lit(3), run_time=.4)
        for k, word, j in (("c1", "cup", 2), ("c1", "bottle", 0), ("c2", "cup", 4)): self.until(w(k, word, d=-.2)); self.play(lit(j), run_time=.4)
        gap = SurroundingRectangle(VGroup(cols[4][4], cols[4][5]), color=GOLD, buff=.06, corner_radius=.06, stroke_width=3); self.until(w("c3", "fill", d=-.2)); self.play(Create(gap), run_time=.5); self.play(pop(gap, 1.12), run_time=.8)

        # ---- the dot product, word by word
        self.until(w("d1", "score", d=-.3)); yS = 1.12; sl = label("score", -4.05, yS - .08, 23, SOFT); slots = VGroup(*[RoundedRectangle(width=.7, height=.5, corner_radius=.08, stroke_color="#4A5268", stroke_width=1.6).move_to([X, yS, 0]) for X in XS]); self.play(VGroup(five, *cols, names).animate.scale(1 / 1.18, about_point=at1).shift(at0 - at1), FadeOut(gap), run_time=.7); self.play(FadeIn(sl), FadeIn(slots), run_time=.35)
        net = VGroup(*[Line(A(-.6, 2.1 + .42 * i), A(.6, 2.1 + .42 * j), stroke_width=2, color=DIM) for i in range(4) for j in range(3)], *[Line(A(.6, 2.1 + .42 * j), A(1.7, 2.52), stroke_width=2, color=DIM) for j in range(3)], *[Dot(A(px, py), .11, color=INK) for px, py in [(-.6, 2.1 + .42 * i) for i in range(4)] + [(.6, 2.1 + .42 * j) for j in range(3)] + [(1.7, 2.52)]]).shift(RIGHT * .5); self.until(w("d2", "small", d=-.3)); self.play(FadeIn(net), run_time=.5)
        th = ValueTracker(1.5); O = A(-.3, 2.05); two_ = redraw(lambda: VGroup(key(O, O + 1.9 * A(np.cos(.12), np.sin(.12)), INK, 7), key(O, O + 1.55 * A(np.cos(.12 + th.get_value()), np.sin(.12 + th.get_value())), GOLD, 7))); self.until(w("d2", "simpler", d=-.3)); self.play(FadeOut(net), FadeIn(two_), run_time=.5); self.until(w("d2", "agree", d=-1.0)); self.play(th.animate.set_value(.18), run_time=1.2); two_.update().clear_updaters()
        me = CUP["river"][4]; ghost = column(me, XS[4], TOP, color=GOLD, zero=False); self.until(w("d3", "multiply", d=-.7)); ex = label("multiply the matching numbers, add them up", .6, 2.5, 36, INK); self.play(FadeOut(two_), FadeIn(ex), run_time=.35)
        def compare(j, at, quick=.5):
            v = CUP["river"][j]; self.until(at - .15 - quick); self.play(ghost.animate.move_to(cols[j].get_center() + RIGHT * .78), run_time=quick); hot = [k for k in range(6) if me[k] * v[k]]; n = words(str(len(hot)), 30, GOLD if hot else SOFT, "BOLD").move_to([XS[j], yS, 0])
            self.play(*[pop(VGroup(cols[j][k], ghost[k]), 1.2) for k in hot], FadeIn(n, scale=1.3), run_time=.45 if hot else .3); return n
        self.until(w("d4", "compare", d=-.3)); self.play(FadeOut(ex), FadeIn(ghost), run_time=.3); n = [compare(0, w("e1", "zero")), compare(1, w("e1", "into")), compare(2, w("e2", "one"), .6), compare(3, w("e2", "until"), .6)]
        self.until(w("e3", "one", d=-.3)); self.play(FadeOut(ghost), slots[4].animate.set_stroke(GOLD, 3), run_time=.5); qm = label("?", XS[4], yS - .12, 30, GOLD); self.play(FadeIn(qm), run_time=.3)
        self.until(w("f1", "itself", d=-.85)); ghost = column(me, XS[4] + 1.0, TOP, color=GOLD, zero=False); self.play(FadeIn(ghost), run_time=.25); self.play(ghost.animate.move_to(cols[4].get_center()), run_time=.4)
        n.append(words("2", 30, GOLD, "BOLD").move_to([XS[4], yS, 0])); self.play(FadeOut(qm), *[pop(ghost[k], 1.25) for k in (1, 3)], FadeIn(n[4], scale=1.4), run_time=.5); self.play(FadeOut(ghost), run_time=.2)
        self.until(w("f2", "softmax", d=-.1)); W = CUP["raw_weights"]; pc = VGroup(*[label(f"{100 * p:.0f}%", X, yS - .10, 27, INK) for p, X in zip(W, XS)]); sm = label("softmax", -4.15, yS - .08, 23, SOFT); B = beams(XS, W, 1.5)
        self.play(*[FadeOut(m, shift=UP * .15) for m in n], FadeIn(pc, shift=UP * .15), FadeOut(sl), FadeIn(sm), FadeOut(slots), run_time=.5); self.play(*[Create(b[1]) for b in B], run_time=.8); [self.remove(b[1]) for b in B]; self.add(B)
        self.until(w("f2", "itself", d=-.2)); self.play(B[4].animate.set_color(GOLD), pc[4].animate.set_color(GOLD), run_time=.4)
        for word, j, d in (("cup", 2, -.2), ("than", 3, .25)): self.until(w("f2", word, d=d)); self.play(pop(pc[j], 1.35), run_time=.5)
        self.until(w("g1") - .1); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5)
        q1 = label("Who looks like me?", 0, 2.75, 54); C1 = column(CUP["river"][4], -3.3, .45); t1 = tile("cup", -3.3, -2.45, GOLD, 30); L1 = beam(-3.3, -3.3, .82, .5, own=.36); self.play(FadeIn(q1), FadeIn(C1), FadeIn(t1), run_time=.4); self.play(Create(L1[1]), run_time=.8); self.play(pop(C1, 1.06), run_time=.7)
        self.until(w("g2", "what", d=-.2)); a, b = label("what you are", -3.3, -3.45, 36, BLUE), label("what you're looking for", 3.2, -3.45, 36, ORANGE); ne = label("≠", 0, -.95, 90, INK); self.play(FadeIn(a), run_time=.35)
        self.until(w("g2", "looking", d=-.3)); m, f = grow(lambda f: query(A(2.2, -2.0), A(2.2 + 1.7 * f, -2.0 + 2.9 * f), width=13, tip=.42)); self.add(m); self.play(FadeIn(b), f.animate.set_value(1), run_time=.6); self.until(w("g2", "different", d=-.2)); self.play(FadeIn(ne, scale=1.4), run_time=.3)
        self.until(END - .45); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
