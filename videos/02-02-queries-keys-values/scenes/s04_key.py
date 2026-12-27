"""2.2, scene 4: the second list, a short label that lets a word be found."""
from kit import *

T = dict(a1=0.4, a2=2.9, b1=7.9, b2=11.6, b3=18.1, c1=23.2, c2=26.4, c3=31.4, c4=36.1, d1=39.9, d2=44.5, e1=53.5, e2=56.8, e3=57.8, e4=64.8)
END = 71.5
MUSIC = [(0, .3), (8, .5), (22, .6), (38, .4), (50, .3), (56, .6)]


class Key(TimedScene):
    def construct(self):
        w = cues("s04_key", T); q = CUP["q"][4]; ill = tag()
        c = column(CUP["river"][2], 1.6, 1.35); t = tile("cup", 1.6, -1.6, INK, 28); qp = pair(q, -2.6, .2, ORANGE, .78, .52, 28); ql = label("query", -2.6, .75, 28, ORANGE); self.play(FadeIn(c), FadeIn(t), FadeIn(qp), FadeIn(ql), FadeIn(ill), run_time=.45)
        self.until(w("a2", "two", d=-.2)); n2 = label("2 numbers", -2.6, -.55, 26, SOFT); self.play(FadeIn(n2), run_time=.3); self.until(w("a2", "six", d=-.2)); n6 = label("6 numbers", 3.2, .1, 26, SOFT); self.play(FadeIn(n6), run_time=.3)
        self.until(w("a2", "dont", d=-.6)); v = VGroup(*[p.copy() for p in qp]); self.play(FadeOut(qp), v[0].animate.move_to([.65, 1.38, 0]), v[1].animate.move_to([.65, .84, 0]), run_time=.5); self.play(v.animate(rate_func=there_and_back).shift(DOWN * 1.3), run_time=1.0)

        # ---- a question as long as a river
        self.until(w("b1", "long", d=-.6)); self.play(*[FadeOut(o) for o in (c, t, v, ql, n2, n6)], run_time=.3); rng = np.random.default_rng(2); long = lambda x, col, s: VGroup(*[Rectangle(width=.5, height=.062, stroke_width=0, fill_color=mixc(PANEL, col, a), fill_opacity=1).move_to([x, 2.55 - k * .076, 0]) for k, a in enumerate(rng.uniform(.15, 1, 70))], label(s, x, -3.15, 25, col))
        la, lb = long(-4.6, ORANGE, "query"), long(-3.6, BLUE, "river"); br = label("768 numbers", -4.1, 2.95, 25, SOFT); self.play(FadeIn(la, shift=DOWN * .3), FadeIn(lb), run_time=.6); self.until(w("b2", "768", d=-.2)); self.play(FadeIn(br), run_time=.3)
        f = VGroup(*[Line(A(1.0 + .36 * i, 2.2 - .36 * j - .09), A(1.0 + .36 * i, 2.2 - .36 * j + .09), stroke_width=5, color=INK) for j in range(13) for i in range(13)]); fl = label("every pair of words", 3.16, -3.15, 25, SOFT); x = label("×", -1.2, -.15, 60, DIM)
        self.until(w("b2", "every", d=-.5)); self.play(FadeIn(x), FadeIn(fl), LaggedStart(*[FadeIn(VGroup(*f[13 * k:13 * k + 13])) for k in range(13)], lag_ratio=.3), run_time=1.2)
        self.until(w("b3", "short", d=-.6)); self.play(*[FadeOut(o) for o in (la, lb, br, f, fl, x)], run_time=.4); lab = VGroup(RoundedRectangle(width=3.5, height=1.1, corner_radius=.16, stroke_color=TEAL, stroke_width=5, fill_color=mixc(PANEL, TEAL, .2), fill_opacity=1), Circle(.09, stroke_color=TEAL, stroke_width=4).move_to([-1.45, 0, 0]), label("a short label", .14, -.12, 34, INK)).move_to([0, .1, 0]); self.play(FadeIn(lab, scale=.9), run_time=.4)

        # ---- the second table
        self.until(w("c1") - .15); kl = label("key", 0, -1.25, 46, TEALTEXT); self.until(w("c1", "key", d=-.25)); self.play(FadeIn(kl, shift=UP * .1), run_time=.35)
        self.until(w("c2") - .1); X = [-3.05, -2.13, -1.21, -.29, .63]; top, h, foot, low = .85, .36, -1.85, -2.5; cols = VGroup(*[column(v, x, top, w=.62, h=h, size=18) for v, x in zip(CUP["river"], X)]); tiles = VGroup(*[tile(s, x, foot, GOLD if k == 4 else INK, 19, .5, .86) for k, (s, x) in enumerate(zip(FIVE, X))]); nm = cellnames(-4.85, top, h, size=20); W = table(TOY["W_K"], -4.25, top, TEAL, .48, h, size=18); kn = label("key table", -4.25, top + .42, 21, TEALTEXT)
        self.play(FadeOut(lab), FadeOut(kl), FadeIn(cols), FadeIn(tiles), FadeIn(nm), run_time=.45); self.until(w("c2", "second", d=-.3)); self.play(FadeIn(W, shift=RIGHT * .2), FadeIn(kn), run_time=.45); keys = CUP["k"]; pr = VGroup(*[pair(v, x, low, TEAL, .40, .36, 17) for v, x in zip(keys, X)])
        self.play(LaggedStart(*[FadeIn(p, shift=DOWN * .3) for p in pr], lag_ratio=.25), run_time=.9); P = Plane(3.85, -.75, 1.0, (-2.35, 2.2, -1.3, 2.9)); self.until(w("c2", "plane", d=-.4)); self.play(FadeIn(P.all), run_time=.5); qa = P.q(q, width=8); qn = label("query", *(P.at((1, 2)) + A(.55, .1))[:2], 24, ORANGE); self.play(FadeIn(qa), FadeIn(qn), run_time=.4)
        def arrow(j, word, dx, dy, at):
            self.until(at - .3); f = ValueTracker(.05); m = redraw(lambda: P.k(np.array(keys[j]) * f.get_value(), width=9)); self.add(m); l = label(word, *(P.at(keys[j]) + A(dx, dy))[:2], 24, TEALTEXT); self.play(f.animate.set_value(1), pop(pr[j], 1.25), FadeIn(l), run_time=.55); m.update().clear_updaters(); return VGroup(m, l)
        a0 = arrow(0, "bottle", -.15, .22, w("c3", "right")); a2 = arrow(2, "cup", -.55, -.15, w("c3", "straight")); a1 = arrow(1, "into", -.1, .22, w("c4", "small", d=.3)); a3 = arrow(3, "until", .1, -.42, w("c4", "away", d=.4))
        # ---- the second cup is pulled back
        self.until(w("d1", "second", d=-.2)); self.play(*[a.animate.set_opacity(.22) for a in (a0, a1, a3)], pop(tiles[4], 1.2), run_time=.6); lit = table(TOY["W_K"], -4.25, top, TEAL, .48, h, size=18, lit=(1, 3)); self.until(w("d1", "late", d=-.4)); self.play(Transform(W, lit), nm[3].animate.set_color(GOLD), run_time=.4)
        k = ValueTracker(0); mv = redraw(lambda: P.k((-k.get_value(), 2 - k.get_value()), width=9)); self.until(w("d2", "minus", d=-.2)); self.play(pop(W[3], 1.25), run_time=.7); push = DashedLine(P.at((0, 2)), P.at((-1, 1)), color=GOLD, stroke_width=3); self.until(w("d2", "pulled", d=-.3)); self.add(mv); self.play(k.animate.set_value(1), Create(push), run_time=1.1); mv.update().clear_updaters()
        l4 = label("second cup", *(P.at((-1, 1)) + A(-.62, .22))[:2], 22, TEALTEXT); self.play(FadeIn(l4), pop(pr[4], 1.25), run_time=.5)

        # ---- why not one arrow for both jobs?
        self.until(w("e1") - .1); self.play(*[FadeOut(o) for o in (W, nm, kn, push, l4, a0, a1, a2, a3, mv, pr)], run_time=.45); one = label("one arrow for both jobs?", -1.3, 2.9, 30, INK); self.play(FadeIn(one), run_time=.35)
        O = TOY["one_arrow"]; self.until(w("e3", "same", d=-.4)); c1, c2 = P.q((1, 2), width=17, opacity=.35), P.q((1, 2), width=8); both = label("both cups", *(P.at((1, 2)) + A(.75, .1))[:2], 24, ORANGE); self.play(FadeOut(qa), FadeOut(qn), FadeIn(c1), FadeIn(c2), FadeIn(both), pop(tiles[2], 1.2), pop(tiles[4], 1.2), run_time=.7)
        B = beams(X, [0, 0, O["weights"][2], 0, O["weights"][4]], 1.42); S = VGroup(*[label(str(O["scores"][j]), X[j], 1.17, 24, GOLD) for j in (2, 4)]); self.until(w("e3", "match", d=-.2)); self.play(FadeIn(S[1]), FadeIn(B[4]), run_time=.45); self.until(w("e3", "looking", d=-.2)); self.play(FadeIn(S[0]), FadeIn(B[2]), run_time=.45)
        pc = VGroup(*[label("38%", X[j] + dx, y, 24, INK) for j, dx, y in ((2, -.05, 2.2), (4, .75, 1.75))]); self.until(w("e3", "back", d=-.2)); self.play(FadeIn(pc), run_time=.35)
        self.until(w("e4", "asking", d=-.3)); two = label("one to ask, one to be found", -1.3, 2.9, 30, INK); k2 = P.k((-1, 1), width=9); self.play(FadeOut(c1), FadeOut(both), FadeOut(one), FadeIn(two), FadeIn(qn), run_time=.4); self.until(w("e4", "found", d=-.3)); k1 = P.k((0, 2), width=9); N = beams(X, [0, 0, CUP["weights"][4][2], 0, CUP["weights"][4][4]], 1.42); n84 = VGroup(label("84%", X[2] - .05, 2.2, 24, INK), label("4%", X[4] + .72, 1.75, 24, INK))
        self.play(FadeIn(k1), FadeIn(k2), FadeOut(S), FadeOut(pc), FadeOut(B), FadeIn(N), FadeIn(n84), run_time=.8)
        self.until(END - .45); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
