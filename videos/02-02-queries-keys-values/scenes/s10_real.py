"""2.2, scene 10: GPT-2 itself. One word changes, the answer flips, and two of its real lookups show how a word can reach another."""
from kit import *

T = dict(a1=0.4, a2=2.4, b1=7.8, b2=12.1, c1=15.7, d1=21.2, d2=23.0, d3=29.5, d4=33.9, e1=38.6, e2=40.8, e3=47.5, f1=51.4, f2=57.3, g1=61.8, g2=64.3, g3=70.5)
END = 77.1
MUSIC = [(0, .3), (8, .5), (14, .2), (17, .7), (26, .4), (42, .6), (62, .4)]
G2 = json.loads((DATA / "real_model.json").read_text()); MAIN, LOOK = G2["main"], G2["gap_b"]
SB = [*SENT[:11], "bottle", "was"]; pc = lambda p: f"{100 * p:.1f}%"


class Real(TimedScene):
    def construct(self):
        w = cues("s10_real", T); tg = tag("GPT-2 small, 2019"); X = (-1.6, 1.6); fl, sc = -2.55, 19.
        top = strip(SENT, 2.2, 23, gold=(11,)); self.play(FadeIn(tg), run_time=.3); self.until(w("a2", "gpt", d=-.3)); self.play(LaggedStart(*[FadeIn(t, shift=UP * .12) for t in top], lag_ratio=.12), run_time=1.3); self.until(w("a2", "cup", d=-.2)); self.play(pop(top[11], 1.25), run_time=.7)
        v = [ValueTracker(0.), ValueTracker(0.)]; bars = redraw(lambda: posts([a.get_value() for a in v], X, fl, sc, 1.5)); nm = VGroup(*[label(s, x, fl - .48, 34, INK) for s, x in zip(("full", "empty"), X)]); base = Line(A(-3.1, fl), A(3.1, fl), stroke_width=2, color=DIM)
        num_ = redraw(lambda: VGroup(*[label(pc(a.get_value()), x, fl + sc * a.get_value() + .22, 34, INK, "BOLD") if a.get_value() > .004 else VGroup() for a, x in zip(v, X)])); self.add(bars, num_); self.play(FadeIn(nm), Create(base), run_time=.4)
        c, b = MAIN["cup"], MAIN["bottle"]; self.until(w("b1", "12", d=-.5)); self.play(v[0].animate.set_value(c["full"]), run_time=.8); self.until(w("b1", "8", d=-.5)); self.play(v[1].animate.set_value(c["empty"]), run_time=.8)
        self.until(w("b2", "bottle", d=-.2)); new = strip(SB, 2.2, 23, gold=(11,)); self.play(*[ReplacementTransform(top[k], new[k]) for k in range(13) if k != 11], FadeOut(top[11], shift=UP * .3), FadeIn(new[11], shift=UP * .3), run_time=.5)
        self.until(w("c1", "15", d=-1.1)); self.play(v[1].animate.set_value(b["empty"]), run_time=1.1); self.until(w("c1", "9", d=-.8)); self.play(v[0].animate.set_value(.0954), run_time=.8); self.until(w("c1", "flips", d=-.15)); self.play(nm[1].animate.set_color(GOLD).scale(1.25), nm[0].animate.set_color(DIM), run_time=.4)

        # ---- the two rivers of scene 1 again
        self.until(w("d1") - .1); [m.clear_updaters() for m in (bars, num_)]; self.play(*[FadeOut(o) for o in self.mobjects if o is not tg], run_time=.4); xs, foot = (-2.6, 4.1), -3.0
        S = [strip(s.split(), foot, 27, gold=(3,)) for s in ("until the cup was", "until the bottle was")]; [s.shift(RIGHT * (x - s[3].get_x())) for s, x in zip(S, xs)]; riv = [River(x, -2.7, 1.55, seed=3) for x in xs]; [r.v["top"].set_value(-2.65) for r in riv]; self.play(*[FadeIn(s) for s in S], run_time=.4); self.add(*riv, *S); self.play(*[r.to("top", 1.55) for r in riv], run_time=1.2)
        tops = VGroup(*[VGroup(posts([p["full"], p["empty"]], [x - .55, x + .55], 1.7, 9., .8), label("full", x - .55, 1.7 + 9 * p["full"] + .12, 24, INK), label("empty", x + .55, 1.7 + 9 * p["empty"] + .12, 24, INK)) for x, p in zip(xs, (c, b))])
        self.until(w("d2", "same", d=-.2)); rings = VGroup(*[RoundedRectangle(width=1.0, height=.6, corner_radius=.12, stroke_color=GOLD, stroke_width=4).move_to([x, -2.35, 0]) for x in xs]); eq = label("the same 768 numbers", (xs[0] + xs[1]) / 2, -2.42, 25, GOLD); self.play(Create(rings), FadeIn(eq), run_time=.5)
        self.until(w("d2", "differ", d=-.2)); self.play(FadeIn(tops, shift=UP * .15), run_time=.5); self.until(w("d2", "single", d=-.2)); self.play(*[s[2][0].animate.set_stroke(GOLD, 4) for s in S], *[pop(s[2], 1.2) for s in S], run_time=.6)
        ray = lambda s, x: CubicBezier(A(s[2].get_x(), foot + .32), A(s[2].get_x(), foot + 2.9), A(x - 1.2, .35), A(x - .16, .35), stroke_color="#FFF6DA", stroke_width=11, stroke_opacity=.92); beamz = VGroup(*[VGroup(ray(s, x).set_stroke(width=26, opacity=.13), ray(s, x)) for s, x in zip(S, xs)]); at = label("attention", (xs[0] + xs[1]) / 2 - .4, 1.0, 30, "#FFF6DA")
        self.until(w("d3", "cross", d=-.4)); self.play(*[Create(g[0]) for g in beamz], *[Create(g[1]) for g in beamz], FadeIn(at), FadeOut(eq), FadeOut(rings), run_time=1.0)
        self.until(w("d4", "traveled", d=-.3)); bl = [block(*g[1].get_start()[:2], .3) for g in beamz]; self.play(*[MoveAlongPath(m, g[1].copy(), rate_func=smooth) for m, g in zip(bl, beamz)], run_time=1.6); self.play(*[FadeOut(m) for m in bl], *[r.to("bright", 1) for r in riv], run_time=.3); self.until(w("d4", "changed", d=-.1)); self.play(pop(tops[0][0], 1.12), pop(tops[1][0], 1.12), run_time=.6)

        # ---- a real lookup in block 1
        self.until(w("e1") - .1); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); y = -.95; cs, bs = strip(SENT, y, 23, gold=(11,)), strip(SB, y, 23, gold=(11,)); Y = y + .45; ct = cite("this piece and the next: Wang et al. 2022"); t1 = tag("GPT-2 small, block 1, one of 12 pieces")
        rc, rb = LOOK["cup"]["word_12"][0][1], LOOK["bottle"]["word_12"][0][1]; f = ValueTracker(0.); at_ = lambda s, k: s[k].get_x()
        def look():
            a = f.get_value(); x0 = at_(cs, 11) * (1 - a) + at_(bs, 11) * a; x1 = at_(cs, 8) * (1 - a) + at_(bs, 5) * a; return VGroup(beam(x0, x1, Y, rc[8] * (1 - a) + rb[5] * a, lift=.75 + .26 * abs(x0 - x1)), beam(x0, x0, Y, rc[11] * (1 - a) + rb[11] * a))
        self.play(FadeIn(cs), FadeIn(t1), FadeIn(ct), run_time=.4); L = look(); pct = lambda s, k, p: label(f"{100 * p:.0f}%", at_(s, k), y - .78, 32, INK)
        self.until(w("e2", "gives", d=-.4)); self.play(Create(L[0]), run_time=.8); p1 = pct(cs, 8, rc[8]); self.play(FadeIn(p1), pop(cs[8], 1.2), run_time=.5); self.until(w("e2", "itself", d=-.5)); p2 = pct(cs, 11, rc[11]); self.play(Create(L[1]), FadeIn(p2), run_time=.5); self.remove(*L, L); LB = redraw(look); self.add(LB)
        self.until(w("e3", "bottle", d=-.25)); self.play(*[ReplacementTransform(cs[k], bs[k]) for k in range(13) if k != 11], FadeOut(cs[11], shift=UP * .3), FadeIn(bs[11], shift=UP * .3), FadeOut(p1), FadeOut(p2), run_time=.45)
        self.until(w("e3", "swings", d=-.35)); self.play(f.animate(rate_func=smooth).set_value(1), run_time=1.1); q1, q2 = pct(bs, 5, rb[5]), pct(bs, 11, rb[11]); self.play(FadeIn(q1), FadeIn(q2), pop(bs[5], 1.2), run_time=.5); LB.clear_updaters()

        # ---- and one in block 5
        self.until(w("f1", "block", d=-.2)); t5 = tag("GPT-2 small, block 5, one of 12 pieces"); self.play(FadeOut(LB), FadeOut(q1), FadeOut(q2), FadeOut(t1), FadeIn(t5), bs[11][0].animate.set_stroke(INK), bs[11][1].animate.set_color(INK), bs[12][0].animate.set_stroke(GOLD), bs[12][1].animate.set_color(GOLD), run_time=.45)
        r5 = LOOK["bottle"]["word_13"][4][11]; B5 = beam(at_(bs, 12), at_(bs, 11), Y, r5[11], lift=1.1); self.until(w("f1", "looks", d=-.1)); self.play(Create(B5[1]), run_time=.6); self.add(B5); self.until(w("f1", "before", d=-.2)); p5 = pct(bs, 11, r5[11]); self.play(FadeIn(p5), pop(bs[11], 1.15), run_time=.5)
        self.until(w("f2", "two", d=-.2)); both = tag("GPT-2 small, blocks 1 and 5, one piece of each"); self.play(FadeIn(LB), FadeOut(p5), FadeOut(t5), FadeIn(both), run_time=.6); self.until(w("f2", "relatives", d=-.2)); self.play(pop(LB[0], 1.04), pop(B5, 1.08), run_time=.7)
        # ---- what is handed over stays closed
        self.until(w("g1", "handed", d=-.5)); shut = VGroup(*[VGroup(block(*m.point_from_proportion(.5)[:2], .66), label("?", *(m.point_from_proportion(.5) + A(0, -.16))[:2], 42, BG)) for m in (LB[0][1], B5[1])]); self.play(LaggedStart(*[FadeIn(m, scale=1.5) for m in shut], lag_ratio=.4), run_time=.8)

        # ---- the three lists, and the numbers behind them
        self.until(w("g2") - .1); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); card = lambda ic, n, col, q, x: VGroup(RoundedRectangle(width=3.9, height=2.2, corner_radius=.2, stroke_color=col, stroke_width=3, fill_color=PANEL, fill_opacity=.96).move_to([x, 0, 0]), ic.move_to([x - 1.05, .42, 0]), label(n, x + .55, .28, 38, col), label(q, x, -.72, 25, INK))
        cards = VGroup(card(query(A(-.5, 0), A(.5, 0), width=9), "query", ORANGE, "what am I looking for?", -4.3), card(key(A(-.5, 0), A(.5, 0), width=9), "key", TEALTEXT, "how can I be found?", 0), card(block(0, 0, .42), "value", VIOLET, "what do I hand over?", 4.3)); self.play(LaggedStart(*[FadeIn(q, shift=UP * .2) for q in cards], lag_ratio=.3), run_time=1.0)
        r = np.array(LOOK["cup"]["word_13"])**.5; s, gap = 5, 5; H, Wd = 12 * 5 * s + 11 * gap, 12 * 13 * s + 11 * gap * 2; im = np.zeros((H, Wd, 4), np.uint8); lo, hi = np.array([27, 31, 43.]), np.array([255, 246, 218.])
        for i in range(12):
            for h in range(12):
                for k in range(13): im[i * (5 * s + gap):i * (5 * s + gap) + 5 * s, h * (13 * s + 2 * gap) + k * s:h * (13 * s + 2 * gap) + k * s + s - 1] = [*(lo + (hi - lo) * r[i, h, k]), 255]
        I = ImageMobject(im); I.set_resampling_algorithm(RESAMPLING_ALGORITHMS["nearest"]); I.stretch_to_fit_width(12.8).stretch_to_fit_height(5.9).move_to([0, .35, 0]).set_z_index(-1); t6 = tag("GPT-2 small: where the last word looks, in all 144 pieces")
        self.until(w("g3", "real", d=-.4)); self.play(FadeIn(I), FadeIn(t6), cards.animate.scale(.72), run_time=.8); self.until(w("g3", "nobody", d=-.3)); self.play(*[FadeOut(q[1:]) for q in cards], *[FadeIn(label("?", q.get_x(), -.22, 60, INK)) for q in cards], run_time=.6)
        self.until(w("g3", "several", d=-.6)); self.play(*[FadeOut(o) for o in self.mobjects if o not in (I, t6)], run_time=.7); self.until(END - .45); self.play(FadeOut(I), FadeOut(t6), run_time=.4); print("animations:", self.renderer.num_plays)
