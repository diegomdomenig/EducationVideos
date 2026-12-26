"""2.4, scene 5: one real head of GPT-2, and then all twelve, for the single word "was"."""
from kit import *

T = dict(a1=0.4, a2=2.0, a3=6.0, a4=9.9, b1=15.5, b2=19.4, c1=24.8, c2=29.4, d1=33.8, d2=36.3, d3=40.5, e1=45.3, e2=46.7)
END = 49.9
MUSIC = [(0, .3), (6, .5), (28, .5), (40, .3), (55, .3)]
P5 = HEADS[4]


class TwelveHeads(TimedScene):
    def construct(self):
        w = cues("s05_twelve", T); s = .43; H = Heat(P5[11], s, 1.0, -.55); src = tag("GPT-2 small, block 5, head 12"); at = H.at
        left = VGroup(*[(lambda t: t.shift(RIGHT * (at(i, 0)[0] - s / 2 - .16 - t.get_right()[0])))(label(x, 0, at(i, 0)[1] - .075, 22, SOFT, "MEDIUM")) for i, x in enumerate(SENT)]); top = VGroup(*[label(x, 0, 0, 20, SOFT, "MEDIUM") for j, x in enumerate(SENT)])
        for j, t in enumerate(top): t.rotate(PI / 2); t.move_to([at(0, j)[0], at(0, 0)[1] + s / 2 + .14 + t.height / 2, 0])
        self.add(H, left, top); self.play(FadeIn(src), run_time=.3); a1, a2 = label("asks", -3.75, at(1, 0)[1] - .1, 30, GOLD), label("looks at", -3.0, 2.55, 30, GOLD); rim = lambda i: RoundedRectangle(width=13 * s + .06, height=s + .02, corner_radius=.08, stroke_color=GOLD, stroke_width=3).move_to([1.0, at(i, 0)[1], 0])
        r = rim(1); self.until(w("a3", "row", d=-.2)); self.play(FadeIn(r), left[1].animate.set_color(GOLD), FadeIn(a1), run_time=.35); self.until(w("a3", "bright", d=-.1)); self.play(FadeIn(a2), top[0].animate.set_color(GOLD), run_time=.35); self.until(w("a4", "every", d=-.3)); self.play(FadeOut(a1), FadeOut(a2), run_time=.2)
        for i in range(2, 13): self.play(r.animate.move_to([1.0, at(i, 0)[1], 0]), left[i].animate.set_color(GOLD), top[i - 1].animate.set_color(GOLD), left[i - 1].animate.set_color(SOFT), top[i - 2].animate.set_color(SOFT), run_time=.21)
        self.until(w("b1", "was", d=-.2)); self.play(left[12].animate(rate_func=there_and_back).scale(1.35), run_time=.7); self.until(w("b1", "cup", d=-.2)); self.play(top[11].animate(rate_func=there_and_back).scale(1.35), run_time=.6); f = label("100%", at(12, 12)[0] + 1.0, at(12, 0)[1] - .1, 32, GOLD); self.until(w("b2", "sure", d=-.2)); self.play(FadeIn(f), run_time=.35); ln = label("learned", at(12, 12)[0] + 1.25, at(12, 0)[1] + .40, 26, INK); self.until(w("b2", "learned", d=-.2)); self.play(FadeIn(ln), run_time=.3)
        # ---- its eleven neighbours
        self.until(T["c1"] - .1); small = .137; pos = lambda k: A(-4.75 + 1.9 * (k % 6), 1.05 - 2.1 * (k // 6)); many = [Heat(P5[k], small, *pos(k)[:2]) for k in range(12)]; g2 = tag("GPT-2 small, block 5"); self.play(FadeOut(left), FadeOut(top), FadeOut(r), FadeOut(f), FadeOut(ln), FadeOut(src), FadeIn(g2), run_time=.3); self.play(H.animate.scale(small / s).move_to(pos(11)), run_time=.7); self.play(LaggedStart(*[FadeIn(m, scale=.8) for m in many[:11]], lag_ratio=.06), run_time=.8)
        rims = VGroup(*[RoundedRectangle(width=13 * small + .04, height=small + .05, corner_radius=.03, stroke_color=GOLD, stroke_width=2.5).move_to([pos(k)[0], pos(k)[1] - 6 * small, 0]) for k in range(12)]); self.until(w("c2", "word", d=-.2)); self.play(FadeIn(rims), run_time=.35)
        # ---- twelve rows for one word
        cw, ch, x0, y0 = .69, .40, -3.95, 3.05; X, Y = lambda j: x0 + j * cw, lambda k: y0 - k * .425
        def row(k): return VGroup(*[RoundedRectangle(width=cw * .93, height=ch * .92, corner_radius=.06, stroke_width=0, fill_color=mixc("#2B3142", WARM, v ** .6), fill_opacity=1).move_to([X(j), Y(k), 0]) for j, v in enumerate(P5[k][12])])
        rows = [row(k) for k in range(12)]; nums = VGroup(*[label(str(k + 1), x0 - .62, Y(k) - .075, 21, DIM) for k in range(12)]); ft = VGroup(); 
        for j, x in enumerate(SENT): t = label(x, 0, 0, 22, GOLD if j == 12 else INK).rotate(40 * DEGREES); t.move_to([X(j), 0, 0]); t.shift(A(X(j) + .14 - t.get_right()[0], Y(11) - .36 - t.get_top()[1])); ft.add(t)
        self.until(w("c2", "see", d=-.1)); self.play(*[FadeOut(m) for m in many[:11]], FadeOut(H), *[ReplacementTransform(rims[k], rows[k]) for k in range(12)], run_time=.9); self.play(FadeIn(ft), FadeIn(nums), run_time=.35)
        def lit(k, j): v = P5[k][12][j]; return VGroup(RoundedRectangle(width=cw * .93, height=ch * .92, corner_radius=.06, stroke_color=GOLD, stroke_width=3).move_to([X(j), Y(k), 0]), label(pct(v), X(j), Y(k) - .07, 16.5 if v > .995 else 19, PENCIL if v > .3 else INK))
        L = {q: lit(*q) for q in ((11, 11), (3, 11), (1, 9), (7, 12))}
        here = RoundedRectangle(width=13 * cw + .08, height=ch + .05, corner_radius=.08, stroke_color=GOLD, stroke_width=3); named = []
        def go(q, cue):
            self.until(cue); k = q[0]; first = not named; named.append(k)
            move = [FadeIn(here.move_to([X(6), Y(k), 0]))] + [rows[i].animate.set_opacity(.4) for i in range(12) if i != k] if first else [here.animate.move_to([X(6), Y(k), 0]), rows[k].animate.set_opacity(1)]
            self.play(FadeIn(L[q]), nums[k].animate.set_color(GOLD), *move, run_time=.3)
        go((11, 11), w("d1", "cup", d=-.2)); go((3, 11), w("d1", "fourth", d=-.3)); go((1, 9), w("d2", "until", d=-.3)); go((7, 12), w("d2", "was", d=-.3))
        she = [k for k in range(12) if k not in (11, 3, 1, 7)]; S = VGroup(*[lit(k, 0) for k in she]); self.until(w("d3", "others", d=-.1)); self.play(FadeOut(here), *[m.animate.set_opacity(1) for m in rows], LaggedStart(*[FadeIn(q) for q in S], lag_ratio=.12), ft[0].animate.set_color(GOLD), run_time=1.1)
        pl = VGroup(*[plate("", 5.1, Y(k), 2.7, .34) for k in range(12)]); self.until(T["e1"] - .75); self.play(VGroup(*rows, nums, ft, S, *L.values()).animate.shift(LEFT * 1.6), run_time=.6); self.play(LaggedStart(*[FadeIn(q, shift=LEFT * .1) for q in pl], lag_ratio=.05), run_time=.7); self.until(w("e2", "name", d=-.4)); n12 = plate("the word before", 5.1, Y(11), 2.7, .34, 19, GOLD); self.play(FadeIn(n12), run_time=.35); qs = VGroup(*[label("?", 5.1, Y(k) - .08, 22, DIM) for k in range(11)]); self.until(w("e2", "can't", d=-.2)); self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=.05), run_time=.6)
        self.until(END - .4); everything_out(self, t=.4); print("animations:", self.renderer.num_plays)
