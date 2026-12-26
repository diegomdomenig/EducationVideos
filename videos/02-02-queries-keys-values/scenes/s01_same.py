"""2.2, scene 1: the same last word twice, with the same numbers going in, and opposite answers on top."""
from kit import *

T = dict(a1=0.5, a2=7.4, b1=9.3, b2=14.2, c1=17.0, c2=20.9, c3=28.4, d1=36.1, d2=41.2, d3=46.2, e1=48.7, e2=57.9)
END = 63.4
MUSIC = [(0, .3), (9, .5), (17, .25), (28, .5), (36, .7), (47, .4), (56, .6)]


class Same(TimedScene):
    def construct(self):
        w = cues("s01_same", T)
        def two(ws, y, gold=()):
            """The sentence on two lines, with the empty tile at its end."""
            return VGroup(*strip(ws[:6], y + .42, 36, .12, h=.76), *strip([*ws[6:], ""], y - .50, 36, .12, gold=[k - 6 for k in gold], h=.76, empty=1.75))
        def answer(s, t):
            """The guess drops into the empty tile, on a little bar of its own."""
            g = VGroup(label(s, t.get_x(), t.get_y() - .13, 36, "#14161E")); r = RoundedRectangle(width=t.width, height=.76, corner_radius=.12, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to(t); return VGroup(r, g)
        top = two(SENT, 0); self.play(LaggedStart(*[FadeIn(t, shift=UP * .12) for t in top[:4]], lag_ratio=.2), run_time=.4)
        t0 = self.renderer.time; self.play(LaggedStart(*[FadeIn(t, shift=UP * .12) for t in top[4:]], lag_ratio=.35), run_time=max(.5, w("a1", "you've") - t0 - .4)); self.play(pop(top[13], 1.12), run_time=.7)
        self.until(w("a2", "full", d=-.15)); full = answer("full", top[13]); self.play(FadeIn(full, shift=DOWN * .2), run_time=.35)
        self.until(w("b1", "now", d=-.2)); up = VGroup(top, full); self.play(up.animate.shift(UP * 1.75), run_time=.55); bot = two(SENT, -1.75); self.play(TransformFromCopy(top, bot), run_time=.7)
        self.until(w("b1", "bottle", d=-.35)); new = two([*SENT[:11], "bottle", "was"], -1.75, gold=(11,)); self.play(FadeOut(bot[11], shift=UP * .3), *[ReplacementTransform(bot[k], new[k]) for k in range(14) if k != 11], FadeIn(new[11], shift=UP * .3), run_time=.45)
        self.until(w("b2", "empty", d=-.15)); emp = answer("empty", new[13]); self.play(FadeIn(emp, shift=DOWN * .2), run_time=.35)

        # ---- two rivers over two equal words
        self.until(w("c1") - .15); xs, base = (-3.3, 3.3), -3.05
        L = strip("until the cup was".split(), base, 26, gold=(3,)); R = strip("until the bottle was".split(), base, 26, gold=(3,)); L.shift(RIGHT * (xs[0] - L[3].get_x())); R.shift(RIGHT * (xs[1] - R[3].get_x()))
        self.play(*[FadeOut(o) for o in self.mobjects], FadeIn(L), FadeIn(R), run_time=.6)
        riv = [River(x, -2.75, 1.7, seed=3) for x in xs]; [r.v["top"].set_value(-2.7) for r in riv]; self.add(*riv, L, R); self.play(*[r.to("top", 1.7) for r in riv], run_time=1.5)
        slots = VGroup(*[VGroup(*[VGroup(Line(A(x + d - .42, 1.83), A(x + d + .42, 1.83), stroke_color=DIM, stroke_width=2), label(s, x + d, 3.12, 24, SOFT)) for s, d in (("full", -.6), ("empty", .6))]) for x in xs])
        self.until(w("c2", "guess", d=-.2)); self.play(FadeIn(slots), run_time=.4)
        self.until(w("c2", "last", 2)); self.play(pop(L[3], 1.25), pop(R[3], 1.25), run_time=.8)
        self.until(w("c2", "13th", d=-.1)); p13 = VGroup(*[label("place 13", x, -3.68, 21, GOLD) for x in xs]); self.play(FadeIn(p13), run_time=.3)
        vals = np.array([-.52, -.14, 1.33, .53, -1.31, .21, -.50]); col = lambda x: VGroup(*[cell(v, x, -.35 - k * .30, .84, .27, BLUE, 16, 2) for k, v in enumerate(vals)], label("…", x, -2.55, 24, SOFT))
        C = VGroup(col(xs[0] + 1.0), col(xs[1] - 1.0)); self.until(w("c3", "768", d=-.1)); n768 = label("768 numbers", 0, .15, 26, INK); self.play(FadeIn(C[0], shift=RIGHT * .5), FadeIn(C[1], shift=LEFT * .5), FadeIn(n768), run_time=.6)
        self.until(w("c3", "bottom", d=.1)); self.play(C[0].animate.shift(RIGHT * (-.62 - xs[0] - 1.0)), C[1].animate.shift(RIGHT * (.62 - xs[1] + 1.0)), run_time=.8)
        same = VGroup(*[label("=", 0, -.35 - k * .30 - .07, 20, GOLD) for k in range(7)]); self.play(LaggedStart(*[FadeIn(s) for s in same], lag_ratio=.25), run_time=.9)
        self.until(w("c3", "answers", d=-.2)); bars = VGroup(*[posts([a, b], [x - .6, x + .6], 1.84, 1, .81) for x, a, b in ((xs[0], 1., .2), (xs[1], .2, 1.))]); q = VGroup(*[label("?", x + d, 2.2, 40, DIM) for x in xs for d in (-.6, .6)]); self.play(FadeIn(q), run_time=.4)
        self.until(w("c3", "opposites", d=-.2)); self.play(FadeOut(q), *[GrowFromEdge(b, DOWN) for g in bars for b in g], run_time=.5)

        # ---- something has to cross over
        self.until(w("d1") - .1); self.play(FadeOut(C), FadeOut(same), FadeOut(n768), run_time=.35)
        fog = VGroup(*[VGroup(*[Rectangle(width=1.5, height=2.2 * k, stroke_width=0, fill_color=BG, fill_opacity=.36).move_to([x, .05, 0]) for k in (1.25, 1.1, 1, .88, .75)], label("?", x, -.12, 60, GOLD)) for x in xs]); self.play(FadeIn(fog), run_time=.5)
        self.until(w("d1", "reach", d=-.3)); rays = VGroup(*[VGroup(*[CubicBezier(A(t.get_x(), base + .35), A(t.get_x(), base + 1.9 + .3 * (2 - j)), A(x - 1.6, .55 - .3 * j), A(x - .55, .45 - .3 * j), stroke_color="#FFF6DA", stroke_width=5, stroke_opacity=.75) for j, t in enumerate(S[:3])]) for x, S in zip(xs, (L, R))])
        self.play(*[Create(r) for g in rays for r in g], run_time=1.3)
        self.until(w("d2", "weighted", d=-.2)); wt = VGroup(*[VGroup(RoundedRectangle(width=.62, height=.36, corner_radius=.1, stroke_width=0, fill_color=BG, fill_opacity=.9).move_to([t.get_x(), base + .78, 0]), label("? %", t.get_x(), base + .71, 21, "#FFF6DA")) for S in (L, R) for t in S[:3]]); self.play(FadeIn(wt), run_time=.4)
        self.until(w("d3") - .05); who = label("Who decides the weights?", 0, 0, 50); self.play(*[FadeOut(o) for o in (fog, bars, slots, p13, wt)], *[r.to("level", .12) for r in riv], rays.animate.set_stroke(opacity=.12), L.animate.set_opacity(.25), R.animate.set_opacity(.25), FadeIn(who), run_time=.45)
        self.until(w("e1") + .1); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4)
        t = words("Queries, Keys and Values", 74, INK, "SEMIBOLD").move_to([0, .25, 0]); s = words("The heart of the transformer", 28, GOLD).move_to([0, -.75, 0]); self.play(FadeIn(t, shift=UP * .15), run_time=.6); self.play(FadeIn(s), run_time=.4)
        self.until(w("e1", "obvious", d=-.6)); self.play(FadeOut(t), FadeOut(s), run_time=.3)
        rv = River(-3.4, -3.1, 3.1, seed=3, w=.36); q3 = VGroup(*[Rectangle(width=1.7, height=2.2 * a, stroke_width=0, fill_color=BG, fill_opacity=.36).move_to([-3.4, .05, 0]) for a in (1.25, 1.1, 1, .88, .75)], label("?", -3.4, -.2, 72, GOLD)); ry = VGroup(*[CubicBezier(A(-6.3, -2.5 + 1.1 * j), A(-5.3, -2.4 + 1.1 * j), A(-5.0, .55 - .3 * j), A(-3.95, .45 - .3 * j), stroke_color="#FFF6DA", stroke_width=6, stroke_opacity=.75) for j in range(3)])
        steps = VGroup(*[typed([a], -1.3, y, 42, 0, c)[0] for a, y, c in (("try the obvious thing", 1.1, INK), ("watch it break", 0, WRONG), ("repair it", -1.1, GOLD))]); self.play(FadeIn(rv), FadeIn(q3), run_time=.3); self.play(FadeIn(steps[0], shift=UP * .1), *[Create(r) for r in ry], run_time=.6)
        self.until(w("e1", "repairing", d=-.2)); self.play(FadeIn(steps[2], shift=UP * .1), pop(q3[-1], 1.4), run_time=.4); self.until(w("e1", "breaks", d=-.25)); self.play(FadeIn(steps[1], shift=UP * .1), ry[1].animate.set_stroke(WRONG, opacity=.25), run_time=.4)
        self.until(w("e1", "nothing", d=-.3)); self.play(ry[1].animate.set_stroke(GOLD, opacity=1), run_time=.3); self.play(FadeOut(q3), rv.to("bright", 1), run_time=.6)
        self.until(w("e2") - .1); self.play(FadeOut(steps), FadeOut(rv), FadeOut(ry), run_time=.35); two = VGroup(two(SENT, 1.3)[:13], two([*SENT[:11], "bottle", "was"], -1.3, gold=(11,))[:13]); self.play(FadeIn(two), run_time=.5)
        self.until(END - .45); self.play(FadeOut(two), run_time=.4); print("animations:", self.renderer.num_plays)
