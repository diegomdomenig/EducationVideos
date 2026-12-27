"""4.3, scene 4: p to the power L, a knob for L, and real networks landing on the curve."""
from kit import *

T = dict(a1=0.3, b1=8.4, c1=21.4, d1=29.9, e1=40.8)
END = 48.8
MUSIC = [(0, .5), (8, .4), (11, .6), (17, .9), (19, .1), (20.5, .9), (28, .4), (33, .8), (40, .4), (47, .8)]

NETS = json.loads((DATA / "read_digits.json").read_text())["models"]
STAR = next(r for r in NETS if r["channels"] == 4 and r["seed"] == 4)          # reads 90.0% of digits
X0, X1, Y0, Y1 = -4.75, 3.05, -1.75, 2.75
XS = X0 + .3 + (LX - LX[0]) / (LX[-1] - LX[0]) * (X1 - X0 - .6); yv = lambda v: Y0 + v * (Y1 - Y0)
P0 = .6; xp = lambda p: X0 + (p - P0) / (1 - P0) * (X1 - X0)                    # second x-axis: chance per digit
STOPS = [1, 5, 10, 20, 50]; angle = lambda L: np.radians(225 - 270 * np.log(L) / np.log(50))


class Knob(VoiceScene):
    T, sid = T, "s04_knob"
    def construct(self):
        # ---- p, L times over
        n = 10; xs = [(k - 4.5) * 1.12 for k in range(n)]
        ps = VGroup(*[VGroup(RoundedRectangle(width=.74, height=.84, corner_radius=.1, stroke_color=GOLD, stroke_width=2), MathTex("p", color=INK).scale(1.15)).move_to([x, -.35, 0]) for x in xs])
        ten = VGroup(*[ink_shape(im, .95).move_to([x, 1.0, 0]) for im, x in zip(IMG["ten"], xs)]); fr = RoundedRectangle(width=1.0, height=1.2, corner_radius=.1, stroke_color=GOLD, stroke_width=3).move_to(ten[0])
        tm = VGroup(*[MathTex(r"\times", color=DIM).scale(.75).move_to([(a + b) / 2, -.35, 0]) for a, b in zip(xs, xs[1:])])
        cap = words("p: the chance of getting one digit right", 38, INK).move_to([0, 2.55, 0])
        self.until(.02); self.play(FadeIn(ten), FadeIn(cap), Create(fr), run_time=.45); self.on("a1", "chance", d=-.1); self.play(FadeIn(ps[0], shift=DOWN * .4), run_time=.5)
        br = Brace(VGroup(ps[0], ps[-1]), DOWN, color=DIM); lab = words("L digits", 38, INK).next_to(br, DOWN, buff=.15)
        self.on("a1", "number", d=-.5); self.play(Transform(fr, RoundedRectangle(width=11.2, height=1.2, corner_radius=.1, stroke_color=GOLD, stroke_width=3).move_to([0, 1.0, 0])), LaggedStart(*[AnimationGroup(FadeIn(t), FadeIn(p, shift=LEFT * .3)) for t, p in zip(tm, ps[1:])], lag_ratio=.16), run_time=1.2); self.play(GrowFromCenter(br), FadeIn(lab), run_time=.5)
        big = MathTex("p", "^{L}", color=INK).scale(3.7).move_to([0, -1.05, 0]); big[1].set_color(GOLD); sub = words("the chance of a perfect answer", 38, INK).move_to([0, -2.75, 0])
        self.on("a1", "then", d=.1); self.play(*[ReplacementTransform(p[1], big[0].copy() if k else big[0]) for k, p in enumerate(ps)], *[FadeOut(p[0]) for p in ps], FadeOut(tm), FadeOut(br), FadeOut(cap), ReplacementTransform(lab, big[1]), run_time=1.0)
        self.remove(*[m for m in self.mobjects if m not in (big[0], big[1], ten, fr)]); self.add(big); self.play(FadeIn(sub), run_time=.4)
        self.on("a1", "power"); self.play(big[1].animate(rate_func=there_and_back).scale(1.4, about_edge=DL), run_time=.8)

        # ---- the plot and the knob
        L = ValueTracker(1); K = np.array([5.05, .55, 0]); view = ValueTracker(0)          # 0: x is network size. 1: x is chance per digit
        heat = lambda: interpolate_color(ManimColor(INK), ManimColor(GOLD), float(np.clip(np.log(L.get_value()) / np.log(5), 0, 1)))
        rul = ruler(INK, "Perfect answers (%)", X0 - .12, Y0, Y1)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.5); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], stroke_width=1, color=FAINT) for k in range(1, 6)])
        ax1 = VGroup(words("bigger networks", 31, SOFT).move_to([X1 - .7, Y0 - .38, 0], aligned_edge=RIGHT), Arrow([X1 - .55, Y0 - .38, 0], [X1, Y0 - .38, 0], buff=0, color=DIM, stroke_width=2.5, tip_length=.13))
        def curve():
            c = VMobject(stroke_color=heat(), stroke_width=4.8); l = L.get_value()
            if view.get_value() < .5: u = np.linspace(0, 11, 150); x = PchipInterpolator(np.arange(12), XS)(u); v = PchipInterpolator(np.arange(12), DIGIT)(u) ** l
            else: p = np.linspace(P0, 1, 150); x, v = xp(p), p ** l
            return c.set_points_as_corners(np.column_stack([x, yv(v), 0 * x]))
        def under():
            c = curve(); a = VMobject(stroke_width=0); q = c.points
            a.set_points_as_corners([[q[0][0], Y0, 0], *c.get_anchors(), [q[-1][0], Y0, 0], [q[0][0], Y0, 0]])
            return a.set_fill([heat(), heat()], opacity=[.02, .02 + .13 * max(.02, (a.get_top()[1] - Y0) / (Y1 - Y0))]).set_sheen_direction(UP)
        area, line = always_redraw(under), always_redraw(curve)
        def dial():
            l = L.get_value(); a = angle(l); arc = Arc(1.02, angle(1), a - angle(1) - 1e-4, arc_center=K, stroke_color=GOLD, stroke_width=7)
            hand = Line(K + .52 * np.array([np.cos(a), np.sin(a), 0]), K + .84 * np.array([np.cos(a), np.sin(a), 0]), color=GOLD, stroke_width=6)
            return VGroup(arc, hand, words(f"{round(l)}", 40, GOLD, "SEMIBOLD").move_to(K))
        body = VGroup(Circle(1.02, stroke_color=FAINT, stroke_width=7).move_to(K), Circle(.88, stroke_color=DIM, stroke_width=1.5, fill_color=FAINT, fill_opacity=.45).move_to(K))
        for s in STOPS: a = angle(s); body.add(words(f"{s}", 28, INK).move_to(K + 1.45 * np.array([np.cos(a), np.sin(a), 0])))
        body.add(label("L, digits in", K[0], K[1] - 2.0, 32, INK), label("the number", K[0], K[1] - 2.45, 32, INK)); knob = always_redraw(dial)
        self.on("b1", d=-.2)
        self.play(FadeOut(sub), FadeOut(ten), FadeOut(fr), big.animate.scale(.41).move_to([K[0], 2.85, 0]), FadeIn(rul, shift=RIGHT * .4), FadeIn(grid), Create(base), FadeIn(ax1), FadeIn(body), run_time=.8)
        self.play(Create(c0 := curve()), FadeIn(knob), run_time=1.0); self.remove(c0); self.add(area, line, knob); trails = VGroup()
        def turn(l, rt): t = curve().set_stroke(width=1.6, opacity=.3); trails.add(t); self.add(t, line); self.play(L.animate.set_value(l), run_time=rt)
        for w, l in (("five", 5), ("10", 10), ("20", 20)): self.on("b1", w, d=-.1); turn(l, .9 if l == 5 else .3 if l == 10 else 1.0)
        q50 = words("50?", 54, GOLD, "BOLD").move_to(K + [0, -3.1, 0]); self.on("b1", "50", d=-.1); self.play(FadeIn(q50, scale=1.5), run_time=.4)

        # ---- the plot of the opening: its measured points land on the curve
        self.on("c1", d=-1.4); turn(50, 1.3)
        pts = VGroup(*[glow_dot([XS[i], yv(WHOLE[i]), 0], .062, GOLD) for i in range(12)]); meas = words("dots: the opening", 30, GOLD).move_to([X0, Y0 - .38, 0], aligned_edge=LEFT)
        self.on("c1", "plot", d=-.1); self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 1.2) for p in pts], lag_ratio=.07), FadeIn(meas), FadeOut(q50), run_time=1.2)
        self.on("c1", "50", d=-.4); strip = fifty(.46, 25, .47, .55, -2.88).set_opacity(.35); self.play(LaggedStart(*[FadeIn(d, scale=1.3) for d in strip], lag_ratio=.02), run_time=.8)
        self.on("c1", "each", d=-1.6); self.play(LaggedStart(*[d.animate.set_fill(GOLD, 1) for d in strip], lag_ratio=.08), run_time=2.3)

        # ---- real networks land on the formula
        self.on("d1", d=-.55)
        for o in (area, line): o.clear_updaters()
        self.play(*[FadeOut(o) for o in (area, line, trails, ax1, pts, strip, meas)], L.animate.set_value(10), run_time=.5); view.set_value(1)
        ax2 = VGroup(*[words(f"{p}%", 28, SOFT).move_to([xp(p / 100) + (.3 if p == 60 else 0), Y0 - .28, 0]) for p in (60, 70, 80, 90, 100)], words("single digits read correctly", 31, SOFT).move_to([(X0 + X1) / 2, Y0 - .74, 0]))
        area, line = under(), curve(); line.set_stroke(width=3, opacity=.75); self.play(FadeIn(ax2), Create(line), FadeIn(area), run_time=.6)
        p, want = STAR["digit"], STAR["digit"] ** 10
        v = DashedLine([xp(p), Y0, 0], [xp(p), yv(want), 0], color=GOLD, stroke_width=2.5, dash_length=.09); h = DashedLine([xp(p), yv(want), 0], [X0, yv(want), 0], color=GOLD, stroke_width=2.5, dash_length=.09)
        tp = words("90%", 34, GOLD, "SEMIBOLD").move_to([xp(p), Y0 - .28, 0]); tw = words("formula: 35.0%", 36, GOLD, "SEMIBOLD").move_to([X0 + .2, yv(want) + .33, 0], aligned_edge=LEFT)
        self.play(FadeOut(ax2[3]), FadeIn(tp), Create(v), run_time=.6); self.on("d1", "35", d=-.3); self.play(Create(h), FadeIn(tw), run_time=.7)
        star = glow_dot([xp(p), yv(STAR["exact"]["10"]), 0], .085, "#FFFFFF"); ring = Circle(.1, color=GOLD, stroke_width=4).move_to(star); tm2 = words("measured: 34.7%", 36, INK, "SEMIBOLD").move_to([X0 + .2, yv(want) - .35, 0], aligned_edge=LEFT)
        self.on("d1", "34", d=-.2); self.play(FadeIn(star, scale=2.5), ring.animate.scale(6).set_stroke(opacity=0), FadeIn(tm2), run_time=.8); self.remove(ring)
        inside = sorted([r for r in NETS if r["digit"] > P0 and r is not STAR], key=lambda r: r["digit"]); dots = VGroup(*[Dot([xp(r["digit"]), yv(r["exact"]["10"]), 0], .058, color=INK, fill_opacity=.9) for r in inside])
        note = words(f"{len(inside) + 1} networks; {len(NETS) - len(inside) - 1} more read under 60% of digits", 22, SOFT).move_to([6.75, -3.74, 0], aligned_edge=RIGHT)
        self.on("d1", "it", 1, d=-.1); self.play(LaggedStart(*[FadeIn(d, scale=3) for d in dots], lag_ratio=.04), FadeIn(note), run_time=.8)
        # scattered mistakes: forty digits and what this network made of them
        row = VGroup(*[ink_shape(im, .46).move_to([(k - 19.5) * .325, -3.12, 0]) for k, im in enumerate(IMG["row"])]); wrong = np.flatnonzero(IMG["row_wrong"])
        self.on("d1", "because", d=-.2); self.play(LaggedStart(*[FadeIn(d) for d in row], lag_ratio=.02), run_time=.8)
        self.play(LaggedStart(*[AnimationGroup(row[k].animate.set_fill(WRONG), Circumscribe(row[k], Circle, color=WRONG, buff=.03, run_time=.7)) for k in wrong], lag_ratio=.3), run_time=1.4)

        # ---- the score is honest
        self.on("e1", d=-.45); view.set_value(0); L.set_value(50); knob.clear_updaters()
        r50 = ruler(GOLD, "All fifty digits right (%)", X0 - .12, Y0, Y1); area2, line2 = under(), curve(); ax1.set_opacity(1)
        self.swap(r50, ax1, area2, line2, pts, keep=(base, grid), t=.5)
        everything = VGroup(r50, base, grid, ax1, area2, line2, pts); self.play(everything.animate.shift(RIGHT * 1.3 + DOWN * .35), run_time=.8)
        sh = RIGHT * 1.3 + DOWN * .35; self.on("e1", "50", d=-.2); self.play(Circumscribe(r50[-1], color=GOLD, buff=.1), run_time=.9)
        lowb = Brace(Line([XS[0], Y0, 0], [XS[2], Y0, 0]).shift(sh), UP, color=WRONG, buff=.3); lowt = words("useless here", 36, WRONG, "SEMIBOLD").next_to(lowb, UP, buff=.12).align_to(lowb, LEFT)
        self.on("e1", "small", d=-.1); self.play(GrowFromCenter(lowb), FadeIn(lowt), run_time=.6)
        hi = words("useful", 40, GOLD, "SEMIBOLD").move_to(np.array([XS[7] - 1.1, yv(DIGIT[9] ** 50), 0]) + sh)
        self.on("e1", "large"); self.play(FadeIn(hi, shift=UP * .15), LaggedStart(*[Indicate(p, 1.5, GOLD) for p in pts[6:]], lag_ratio=.1), run_time=1.1)
        self.finish(END)
