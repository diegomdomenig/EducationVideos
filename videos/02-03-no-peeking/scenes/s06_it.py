"""2.3, scene 6: what can the river over "it" know? The sentence is after Levesque et al. 2012. Rivers, numbers and beams are invented."""
from kit import *

T = dict(a1=0.5, a2=5.3, b1=10.4, c1=16.5, d1=21.9, d2=25.3, e1=33.0, e2=37.4, e3=43.9, f1=49.0, f2=53.9, g1=62.6, g2=69.8)
END = 74.7
MUSIC = [(0, .3), (10, .5), (20, .45), (27, .1), (32, .5), (47, .45), (62, .6), (70, .3)]
SAY = "The trophy didn't fit in the suitcase because it was too".split(); IT, TRO, CASE = 8, 1, 6


def trophy(x, y, s=1., color=INK, width=5):
    """A two-handled trophy on a plinth."""
    cup = VMobject(stroke_color=color, stroke_width=width, fill_color="#2E3446", fill_opacity=1); cup.start_new_path(A(-.62, 1.15)); cup.add_line_to(A(.62, 1.15)); cup.add_cubic_bezier_curve_to(A(.60, .35), A(.36, .05), A(.10, -.08)); cup.add_line_to(A(.10, -.42)); cup.add_line_to(A(-.10, -.42)); cup.add_line_to(A(-.10, -.08)); cup.add_cubic_bezier_curve_to(A(-.36, .05), A(-.60, .35), A(-.62, 1.15))
    hs = VGroup(*[VMobject(stroke_color=color, stroke_width=width).set_points(CubicBezier(A(d * .60, .98), A(d * 1.18, 1.02), A(d * 1.08, .32), A(d * .46, .36)).points) for d in (-1, 1)])
    pl = VGroup(RoundedRectangle(width=.62, height=.16, corner_radius=.04).move_to(A(0, -.50)), RoundedRectangle(width=.95, height=.42, corner_radius=.05).move_to(A(0, -.80)), Rectangle(width=.46, height=.13).move_to(A(0, -.80))).set_stroke(color, width).set_fill("#2E3446", 1); pl[2].set_stroke(color, width * .5)
    return VGroup(hs, cup, pl).scale(s).move_to([x, y, 0])


def luggage(x, y, s=1., color=INK, width=5):
    """A soft upright travel case from the front, with a handle, two pockets and a tag. Nothing like the memory of 1.7."""
    k = "#3A4054"; han = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([A(-.42, 1.2), A(-.42, 1.55), A(.42, 1.55), A(.42, 1.2)]); body = RoundedRectangle(width=2.5, height=2.5, corner_radius=.38, stroke_color=color, stroke_width=width, fill_color=k, fill_opacity=1)
    pk = VGroup(RoundedRectangle(width=1.9, height=1.0, corner_radius=.18).move_to(A(0, -.55)), RoundedRectangle(width=1.9, height=.62, corner_radius=.18).move_to(A(0, .55))).set_stroke(color, width * .6).set_fill("#454C64", 1); zp = Line(A(-.75, .72), A(.75, .72), stroke_width=width * .5, color=color); wh = VGroup(*[Circle(.13).move_to(A(d * .85, -1.36)) for d in (-1, 1)]).set_stroke(color, width).set_fill("#22242C", 1)
    tg = VGroup(Line(A(.42, 1.42), A(.98, .98), stroke_width=width * .5, color=color), RoundedRectangle(width=.34, height=.56, corner_radius=.07, stroke_color=color, stroke_width=width * .6, fill_color="#B9C0D0", fill_opacity=1).rotate(.5).move_to(A(1.08, .74)))
    return VGroup(wh, han, body, pk, zp, tg).scale(s).move_to([x, y, 0])


class It(TimedScene):
    def construct(self):
        w = cues("s06", T); xs0 = [-5.1, -3.4, -1.7, 0]; R = [stream(x, -2.2, 2.8, self, .42, GOLD and 1.) for x in xs0]; W = VGroup(*[tile(s, x, -2.6, INK, 28, .74, 1.45) for s, x in zip(("She", "poured", "water", "from"), xs0)]); self.play(*[FadeIn(r) for r in R], FadeIn(W), run_time=.45)
        self.until(w("a1", "earlier")); dk = Rectangle(width=3.4, height=6.2, stroke_width=0, fill_color=BG, fill_opacity=.8).move_to([-.82, 0, 0]); ln = Line(A(-2.55, -3.1), A(-2.55, 3.1), stroke_width=4, color=WRONG); self.play(FadeIn(dk), Create(ln), W[1][0].animate.set_stroke(GOLD, 4), run_time=.5); q = label("What does it give up?", 3.7, .1, 38, GOLD); self.until(w("a1", "something")); self.play(FadeIn(q), run_time=.35)
        # ---- the drawing
        self.until(T["a2"] - .35); everything_out(self, t=.35); case, cup = luggage(1.9, -1.55, .92), trophy(-2.4, -1.35, 1.35); self.play(FadeIn(case, shift=UP * .15), FadeIn(cup, shift=UP * .15), run_time=.5); self.until(w("a2", "suitcase") - .1); self.play(case.animate(rate_func=there_and_back).scale(1.07), run_time=.6)
        def sent(last): return strip([*SAY, last], 2.55, 26, .10)
        S = sent("big"); cit = cite("after Levesque, Davis and Morgenstern 2012"); self.until(T["b1"] - .1); self.play(LaggedStart(*[FadeIn(t, shift=UP * .1) for t in S], lag_ratio=.5), FadeIn(cit), run_time=2.0)
        self.remove(case, cup); self.add(case[0], case[1], cup, *case[2:]); self.play(cup.animate(path_arc=-.9).move_to([0, .62, 0]), *[q.animate.shift(LEFT * 1.9) for q in case], run_time=.6); self.play(cup.animate.move_to([0, .28, 0]), rate_func=rate_functions.ease_out_bounce, run_time=.6)
        r1 = S[IT][0].copy().set_fill(opacity=0).set_stroke(GOLD, 6); self.until(w("c1", "trophy") - .1); self.play(Create(r1), cup.animate.set_stroke(GOLD), run_time=.4)
        self.until(w("c1", "last")); S2 = sent("small"); self.play(FadeOut(S[-1], shift=UP * .25), S[:-1].animate.move_to(S2[:-1]), r1.animate.move_to(S2[IT][0]), FadeIn(S2[-1], shift=UP * .25), run_time=.5); self.until(w("c1", "suitcase") - .2); self.play(cup.animate.set_stroke(INK), *[q.animate.set_stroke(GOLD) for q in case], run_time=.4)
        # ---- the machine reads it
        self.until(T["d1"] - .45); everything_out(self, t=.4); ill = tag(); S = sent("big"); S.shift(DOWN * 5.1); X = [t.get_center()[0] for t in S]; lo = ValueTracker(1); R = [stream(x, -2.2, 2.75, self, .34, 1. if k == IT else lo) for k, x in enumerate(X)]; self.play(FadeIn(S), *[FadeIn(r) for r in R], FadeIn(ill), run_time=.6)
        ex = S[IT].get_right()[0] + .05; ed = X[-1] + .85; night = Rectangle(width=ed - ex, height=6.0, stroke_width=0, fill_color=BG, fill_opacity=.84).move_to([(ex + ed) / 2, .05, 0]); ln = Line(A(ex, -2.95), A(ex, 2.95), stroke_width=4, color=WRONG); self.until(w("d1", "mask") - .2); self.play(FadeIn(night), Create(ln), run_time=.6)
        self.until(T["d2"]); self.play(lo.animate.set_value(.35), S[IT][0].animate.set_stroke(GOLD, 5), run_time=.4); q = label("?", X[IT], 2.95, 52, GOLD); self.until(w("d2", "which")); self.play(FadeIn(q, scale=.8), run_time=.35)
        # it searches to the left, and stays undecided
        look = lambda k, s=.7: beam(X[IT], X[k], -2.15, s, WARM, .9 + .33 * (X[IT] - X[k])); self.until(w("d2", "meant") + .1); last = None
        for k in (7, 5, 3, 2): bm = look(k, .4); self.play(Create(bm), *([FadeOut(last)] if last else []), run_time=.5); last = bm
        b1, b2 = look(TRO), look(CASE); self.play(FadeOut(last), Create(b1), S[TRO][0].animate.set_stroke(WARM, 4), run_time=.5); self.play(Create(b2), S[CASE][0].animate.set_stroke(WARM, 4), run_time=.5)
        self.until(w("e1", "last") - .1); ring = S[-1][0].copy().set_fill(opacity=0).set_stroke(GOLD, 6); self.play(Create(ring), run_time=.5); self.until(w("e1", "dark") - .75)
        # and to the right it only meets the wall
        way = CubicBezier(A(X[IT], -2.15), A(X[IT] + .1, .9), A(X[-1], .9), A(X[-1], -2.15)); ts = np.linspace(0, 1, 400); cutoff = float(ts[np.argmax([way.point_from_proportion(t)[0] >= ex - .03 for t in ts])]); go = way.copy().pointwise_become_partial(way, 0, cutoff).set_stroke(WARM, 7); hit = way.point_from_proportion(cutoff); self.play(Create(go), run_time=.4); self.play(Flash(hit, color=WRONG, line_length=.28, num_lines=12, flash_radius=.12), ln.animate(rate_func=there_and_back).set_stroke(width=11), FadeOut(ring), run_time=.5)
        # ---- two sentences, one river
        self.until(T["e2"] - .3); everything_out(self, ill, t=.3); U, D = sent("big"), sent("small"); U.shift(DOWN * 2.35).scale(.9); D.shift(DOWN * 5.75).scale(.9); D.shift(RIGHT * (U.get_left()[0] - D.get_left()[0])); x = U[IT].get_center()[0]; e2 = U[IT].get_right()[0] + .05; Rs = [stream(U[k].get_center()[0], y0, y0 + 1.75, self, .30, 1. if k == IT else .35) for y0 in (.52, -2.87) for k in range(IT + 1)]
        self.play(FadeIn(U), FadeIn(D), *[FadeIn(r) for r in Rs], run_time=.4); hide = VGroup(*[g[IT + 1:] for g in (U, D)]); self.until(w("e2", "two") - .1); self.play(hide.animate.set_opacity(.16), *[g[IT][0].animate.set_stroke(GOLD, 5) for g in (U, D)], run_time=.5)
        val = ["0.42", "−1.07", "0.88", "0.13", "−0.56"]; cx = 5.25
        def col(y): return VGroup(*[VGroup(RoundedRectangle(width=1.25, height=.36, corner_radius=.06, stroke_color=BLUE, stroke_width=2, fill_color=mixc(PANEL, BLUE, .35 + .1 * (k % 3)), fill_opacity=1).move_to([cx, y - .40 * k, 0]), label(v, cx, y - .40 * k - .08, 22)) for k, v in enumerate(val)])
        c1, c2 = col(2.47), col(-.90); self.until(w("e2", "rivers") - .1); self.play(TransformFromCopy(U[IT], c1), TransformFromCopy(D[IT], c2), run_time=.7); self.until(w("e2", "digit") - .15)
        for k in range(5): self.play(*[c[k][0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for c in (c1, c2)], run_time=.26)
        # ---- the same lean
        self.until(T["e3"] - .3); everything_out(self, ill, t=.3); th = [ValueTracker(0), ValueTracker(0)]
        def scale(cx, t, last):
            O = A(cx, .1); arm = redraw(lambda: (lambda a: VGroup(Line(O - 1.9 * a, O + 1.9 * a, stroke_width=7, color=INK), glow_dot(O, .09), trophy(*(O - 1.65 * a + A(0, .62))[:2], .48, INK, 3.5), luggage(*(O + 1.65 * a + A(0, .58))[:2], .36, INK, 3.5)))(A(np.cos(t.get_value()), np.sin(t.get_value())))); return VGroup(Polygon(O, O + A(-.42, -1.1), O + A(.42, -1.1), stroke_color=SOFT, stroke_width=4, fill_color=PANEL, fill_opacity=1), label(f"… it was too {last}", cx, -2.2, 30, SOFT)), arm
        (f1, a1), (f2, a2) = scale(-3.4, th[0], "big"), scale(3.4, th[1], "small"); self.play(FadeIn(f1), FadeIn(f2), FadeIn(a1), FadeIn(a2), run_time=.35); self.until(w("e3", "lean")); self.play(th[0].animate.set_value(.2), th[1].animate.set_value(.2), run_time=.8); self.until(w("e3", "same") - .1); eq = label("=", 0, 0, 70, GOLD); self.play(FadeIn(eq, scale=1.3), run_time=.35)
        # ---- further on
        self.until(T["f1"] - .35); everything_out(self, ill, t=.35); S = sent("big"); S.shift(DOWN * 4.6); X = [t.get_center()[0] for t in S]; self.play(FadeIn(S), run_time=.35); self.until(w("f1", "go") - .1); y = -1.72; back = CubicBezier(A(X[-1], y), A(X[-1], y + 1.5), A(X[IT], y + 1.5), A(X[IT], y + .14), stroke_color=INK, stroke_width=6); hd = Polygon(A(X[IT], y + .02), A(X[IT] - .13, y + .27), A(X[IT] + .13, y + .27), stroke_width=0, fill_color=INK, fill_opacity=1); you = label("you and I", (X[-1] + X[IT]) / 2, .0, 30, INK)
        self.play(Create(back), FadeIn(you), run_time=.6); self.play(FadeIn(hd), S[IT][0].animate.set_stroke(GOLD, 5), run_time=.25); self.until(w("f1", "never") - .15); cr = VGroup(Line(A(-.22, -.22), A(.22, .22)), Line(A(-.22, .22), A(.22, -.22))).set_stroke(WRONG, 9).move_to([(X[-1] + X[IT]) / 2, y + 1.13, 0]); mac = label("the machine", (X[-1] + X[IT]) / 2, .0, 30, SOFT); self.play(FadeOut(you), FadeIn(mac), FadeIn(cr, scale=1.5), run_time=.35)
        self.until(T["f2"] - .1); self.play(FadeOut(VGroup(back, hd, cr, mac)), S[IT][0].animate.set_stroke(INK, 2), run_time=.4); self.until(w("f2", "river") - .1); big = stream(X[-1], y, 3.0, self, .40, 1., GOLD); self.play(FadeIn(big), S[-1][0].animate.set_stroke(GOLD, 5), run_time=.45)
        for k, wd in ((TRO, "trophy"), (CASE, "suitcase"), (IT, "it")): self.until(w("f2", wd, 4 if wd == "it" else 1) - .15); self.play(Create(beam(X[-1], X[k], y, .8, WARM, {TRO: 4.6, CASE: 2.7, IT: 1.5}[k])), S[k][0].animate.set_stroke(WARM, 4), run_time=.4)
        # ---- nothing that's there has to change
        self.until(T["g1"] - .3); everything_out(self, ill, t=.3); r = np.random.default_rng(12); att = np.zeros((12, 12))
        for i in range(12): att[i, :i + 1] = r.dirichlet(np.ones(i + 1) * .5)
        g = Grid(x=-3.9, y=2.75, s=.48, n=12, m=12, att=att, night=1., f11=0., cols=11., dx=1.6); ws = [*SAY, "big"]; L = rowlabels(g, ws, 22); L[11].set_opacity(0); self.play(FadeIn(g), FadeIn(L), run_time=.45); self.until(w("g1", "never")); self.play(*g.rows("f", .35, (IT, 11)), *[t.animate.set_opacity(.35) for k, t in enumerate(L) if k not in (IT, 11)], L[IT].animate.set_color(GOLD), run_time=.4); self.until(w("g1", "after") - .1); self.play(g.to("dx", 0), run_time=.5); self.until(w("g1", "text") - .2); self.play(*g.rows("f", 1, (11,)), *[t.animate.set_opacity(1) for k, t in enumerate(L) if k != 11], run_time=.35)
        self.until(w("g1", "grows") - .1); self.play(g.to("cols", 12), g.to("f11", 1), L[11].animate.set_opacity(1).set_color(GOLD), run_time=.45); same = label("unchanged", 4.4, .35, 38, INK); nw = label("new", 4.4, g.at(11, 0)[1] - .12, 38, GOLD); br = Brace(Rectangle(width=.1, height=11 * .48 - .08).move_to([2.05, g.y0 - 5.5 * .48, 0]), RIGHT, color=SOFT); self.play(FadeIn(nw), run_time=.2); self.until(w("g1", "nothing") - .1); self.play(FadeIn(br), FadeIn(same), run_time=.4)
        self.until(w("g2", "because") - .2); self.play(*g.rows("f", .4, (11,)), *[t.animate.set_opacity(.4) for t in L[:11]], run_time=.5); ring = Square(.5, stroke_color=GOLD, stroke_width=5).move_to(g.at(11, 0)); self.play(FadeIn(ring), run_time=.15); self.play(ring.animate.move_to(g.at(11, 11)), rate_func=linear, run_time=max(.6, self.real(w("g2", "work")) + .5 - self.renderer.time)); self.play(FadeOut(ring), run_time=.2)
        self.until(END - .4); [t.clear_updaters() for t in L]; everything_out(self, t=.35); self.until(END); print("animations:", self.renderer.num_plays)
