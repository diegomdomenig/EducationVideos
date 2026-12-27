"""4.3, scene 8: an average can hide a sudden start. Curves come from data/trace.json, data/trace_seeds.json and Du et al. 2024, Fig. 4."""
from kit import *

T = dict(a1=0.3, b1=6.5, c1=15.2, d1=24.6, e1=32.1, f1=38.5, g1=48.0, i1=57.5, j1=67.3, k1=81.9)
END = 88.5
MUSIC = [(0, .4), (6, .3), (15, .6), (22, .1), (24.5, .8), (32, .4), (39, .5), (47, .3), (49, 1), (56, .6), (62, .4), (69, .9), (73, .5), (86, .7), (93, .5)]
LOG = json.loads((DATA / "trace.json").read_text())["runs"][0]["log"]; SEEDS = json.loads((DATA / "trace_seeds.json").read_text())["logs"]["64"]
STEP = np.array([e["step"] for e in LOG]); PROB = np.array([e["prob"] for e in LOG]); EXACT = np.array([e["exact"] for e in LOG]); MEAN = PROB.mean(1)
SHADE = ["#F5F5F5", "#D5D9E2", "#B4BAC8", WRONG, "#949CAF"]; MODEL = {"1.5B": INK, "6B": "#C39BFF", "32B": "#5FC8BE"}
U = np.linspace(0, 1, 120); JUMP = 1 / (1 + np.exp(-(U - .62) * 34)); CALM = .12 + .74 * (1 - np.exp(-U * 3.2))


class Hidden(VoiceScene):
    T, sid = T, "s08_hidden"
    def construct(self):
        # ---- can a gentle ruler hide a cliff?
        P = lambda v, c, w=5.9, h=3.8: np.column_stack([c[0] + (U - .5) * w, c[1] + (v - .5) * h]); mix = lambda a, b: interpolate_color(ManimColor(a), ManimColor(b), 1)
        def frame(c, w=5.9, h=3.8): return VGroup(Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] + w / 2, c[1] - h / 2, 0], color=DIM, stroke_width=1.6), Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] - w / 2, c[1] + h / 2, 0], color=DIM, stroke_width=1.6))
        L, R_ = np.array([-3.45, .7]), np.array([3.45, .7]); a = polyline(P(CALM, L), INK, 5); b = polyline(P(JUMP, R_), GOLD, 5); self.until(.02); self.play(FadeIn(frame(L)), FadeIn(frame(R_)), FadeIn(a), FadeIn(b), FadeIn(tag()), run_time=.4)
        self.on("a1", "make", d=-.2); self.add(polyline(P(CALM, L), INK, 2, stroke_opacity=.3), a); self.play(Transform(a, polyline(P(JUMP, L), GOLD, 5)), FadeIn(label("harsh: makes a jump", L[0], -2.2, 44, GOLD)), run_time=1.0)
        self.on("a1", "hide", d=-.2); self.add(DashedVMobject(polyline(P(JUMP, R_), GOLD, 2.5, stroke_opacity=.45), num_dashes=44), b); self.play(Transform(b, polyline(P(CALM, R_), INK, 5)), FadeIn(label("gentle: hides one?", R_[0], -2.2, 44)), run_time=1.0)

        # ---- a tiny model that adds
        def tile(ch, x, y, s=1.0, col=INK): return VGroup(RoundedRectangle(width=.95 * s, height=1.15 * s, corner_radius=.12 * s, stroke_color=DIM, stroke_width=2, fill_color=FAINT, fill_opacity=.5), words(ch, 48 * s, col, "SEMIBOLD")).move_to([x, y, 0])
        q = words("4738 + 2586 =", 58, INK, "SEMIBOLD").move_to([-3.2, .4, 0]); ans = VGroup(*[tile(c, 1.0 + 1.25 * k, .4, 1.15) for k, c in enumerate("07324")]); cap = words("a tiny model, learning to add", 40, SOFT).move_to([0, -1.4, 0])
        self.on("b1", d=-.35); self.swap(q, cap, t=.5); self.play(LaggedStart(*[FadeIn(a, shift=UP * .2) for a in ans], lag_ratio=.2), run_time=1.0)
        X0, X1, Y0, Y1 = -4.9, 5.0, -2.3, 1.75; px = lambda s: X0 + .1 + np.asarray(s) / 2500 * (X1 - X0 - .3); py = lambda v: Y0 + np.asarray(v) * (Y1 - Y0)
        def stage():
            return VGroup(Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6), VGroup(*[Line([X0, py(k / 5), 0], [X1, py(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)]), VGroup(*[words(f"{s:,}", 28, SOFT).move_to([px(s), Y0 - .35, 0]) for s in (500, 1000, 1500, 2000, 2500)]),
                          words("training steps", 30, SOFT).move_to([px(250), Y0 - .82, 0]), words("tiny models: a demonstration, not evidence about large ones", 21, SOFT).move_to([-6.75, -3.74, 0], aligned_edge=LEFT))
        st = stage(); rul = ruler(INK, "Average chance given to the correct digit (%)", X0 - .12, Y0, Y1); tiny = VGroup(words("4738 + 2586 =", 34, INK, "SEMIBOLD").move_to([.75, 3.4, 0]), *[tile(c, 2.85 + .72 * k, 3.4, .68) for k, c in enumerate("07324")])
        self.on("b1", "curve", d=-.35); self.play(ReplacementTransform(q, tiny[0]), *[ReplacementTransform(a, b) for a, b in zip(ans, tiny[1:])], FadeOut(cap), FadeIn(rul, shift=RIGHT * .4), FadeIn(st), run_time=.8); ans = VGroup(*tiny[1:])
        now = ValueTracker(1); fine = np.linspace(0, 2500, 501)
        def grow(v, col, w=5, op=1):
            y = np.interp(fine, STEP, v)
            def draw(): k = np.append(fine[fine < now.get_value()], now.get_value()); return polyline(np.column_stack([px(k), py(np.interp(k, fine, y))]), col, w, stroke_opacity=op)
            return always_redraw(draw)
        def tip(v, col): return glow_dot([0, 0, 0], .085, col).add_updater(lambda m: m.move_to([px(now.get_value()), py(np.interp(now.get_value(), STEP, v)), 0]))
        avg, at = grow(MEAN, INK), tip(MEAN, INK); self.add(avg, at); self.play(now.animate.set_value(120), run_time=max(.6, self.left("b1", "averaged", d=-.1)), rate_func=linear); self.play(now.animate.set_value(230), LaggedStart(*[Indicate(a, 1.25, GOLD) for a in ans], lag_ratio=.2), run_time=1.6, rate_func=linear)
        self.on("c1", d=-.1); self.play(now.animate.set_value(1400), run_time=2.3, rate_func=rush_from); hold = 1400.
        for o in (avg, at): o.suspend_updating()
        gold, gt = grow(EXACT, GOLD), tip(EXACT, GOLD); gl = words("whole answers right: 10%", 33, GOLD, "SEMIBOLD").move_to([px(1400) + .3, py(.10), 0], aligned_edge=LEFT)
        self.on("c1", "yet"); now.set_value(1); self.add(gold, gt); self.play(now.animate.set_value(hold), run_time=1.6, rate_func=linear); self.play(FadeIn(gl), run_time=.4)
        self.on("c1", "what", d=-.1); wh = words("stuck on what?", 42, INK, "SEMIBOLD").move_to([px(1400) + .3, py(.80), 0], aligned_edge=LEFT); self.play(FadeIn(wh, shift=RIGHT * .15), run_time=.4); self.play(LaggedStart(*[Indicate(a, 1.25, GOLD) for a in ans], lag_ratio=.35), run_time=1.9)

        # ---- split the average, as a prism splits light
        self.on("d1", d=-.05); k0 = STEP <= 1400; still = lambda v, c, w=4: polyline(np.column_stack([px(STEP[k0]), py(v[k0])]), c, w); five = VGroup(*[still(MEAN, INK) for _ in range(5)]); self.add(five); flash = Circle(.1, color=INK, stroke_width=5).move_to(at)
        for o in (gold, gt): o.clear_updaters()
        self.remove(avg, at); new = ruler(INK, "Chance given to each correct digit (%)", X0 - .12, Y0, Y1)
        self.play(*[five[i].animate.become(still(PROB[:, i], SHADE[i])) for i in range(5)], FadeOut(VGroup(gold, gt, gl, wh), run_time=.6), FadeOut(rul, run_time=.4), Succession(Wait(.4), FadeIn(new, run_time=.5)), flash.animate.scale(9).set_stroke(opacity=0), run_time=1.7); self.remove(flash)
        def focus(i, col): self.play(*[five[j].animate.set_stroke(opacity=1 if j == i else .22, width=6 if j == i else 3) for j in range(5)], ans[i][0].animate.set_fill(col, .30).set_stroke(col, 2.5), run_time=.45)
        self.on("d1", "first"); focus(0, INK); self.on("d1", "last"); focus(4, INK); self.on("d1", "tens"); focus(3, WRONG); tl = words("tens digit: 10%", 38, WRONG, "SEMIBOLD").move_to([px(1400) + .3, py(.10), 0], aligned_edge=LEFT); self.on("d1", "10", d=-.3); self.play(FadeIn(tl), run_time=.35)

        # ---- ten guesses
        cards = VGroup()
        for k in range(10):
            c = np.array([(k % 5 - 2) * 2.6, 1.25 - 1.85 * (k // 5), 0]); ch = VGroup(*[words(x, 46, INK, "SEMIBOLD").move_to(c + [(j - 2) * .39, 0, 0]) for j, x in enumerate(f"073{k}4")]); ch[3].set_color(WRONG); cards.add(VGroup(RoundedRectangle(width=2.35, height=1.35, corner_radius=.16, stroke_color=DIM, stroke_width=2, fill_color=FAINT, fill_opacity=.4).move_to(c), ch))
        self.on("e1", d=-.35); self.swap(cards, t=.6); scan = RoundedRectangle(width=2.5, height=1.5, corner_radius=.18, color=INK, stroke_width=4).move_to(cards[7]); self.on("e1", "guess", d=-.5); self.play(FadeIn(scan), run_time=.15)
        for k in (3, 9, 0, 5, 8, 2): self.play(scan.animate.move_to(cards[k]), run_time=.18)
        one = words("one guess in ten is right", 36, GOLD, "SEMIBOLD").move_to([0, -2.6, 0]); self.on("e1", "right", d=-.3); self.play(cards[2][0].animate.set_stroke(GOLD, 4).set_fill(GOLD, .16), cards[2][1].animate.set_color(GOLD), FadeOut(scan), *[cards[k].animate.set_opacity(.28) for k in range(10) if k != 2], FadeIn(one), run_time=.6)

        # ---- the flat stretch, and then the whole answer climbs
        self.on("f1", d=-.5); st = stage(); new = ruler(INK, "Chance given to each correct digit (%)", X0 - .12, Y0, Y1); tiny = VGroup(words("4738 + 2586 =", 34, INK, "SEMIBOLD").move_to([.75, 3.4, 0]), *[tile(c, 2.85 + .72 * k, 3.4, .68, WRONG if k == 3 else INK) for k, c in enumerate("07324")])
        self.swap(st, new, tiny, t=.5); now.set_value(1); four = [grow(PROB[:, i], SHADE[i], 2.6, .4) for i in (0, 1, 2, 4)]; tens, tt = grow(PROB[:, 3], WRONG, 6), tip(PROB[:, 3], WRONG); self.add(*four, tens, tt)
        self.play(now.animate.set_value(1480), run_time=2.9, rate_func=linear); br = BraceBetweenPoints([px(0), py(.13), 0], [px(1480), py(.13), 0], UP, color=WRONG, sharpness=1.4); bt = words("flat for 1,500 steps", 42, WRONG, "SEMIBOLD").next_to(br, UP, buff=.14); bt = VGroup(BackgroundRectangle(bt, color=BG, fill_opacity=.85, buff=.08), bt)
        self.on("f1", "hardly"); self.play(GrowFromCenter(br), FadeIn(bt), run_time=.6); self.on("f1", "ruler", d=-.2); self.play(Indicate(new[-1], 1.12, INK), run_time=.9); self.on("f1", "single"); nb = words("not all or nothing", 40, INK, "SEMIBOLD").move_to([px(1480) + .5, py(.42), 0], aligned_edge=LEFT); self.play(FadeIn(nb), run_time=.4)
        self.on("g1", d=-.45); gold, gt = grow(EXACT, GOLD, 6), tip(EXACT, GOLD); self.play(FadeOut(br), FadeOut(bt), FadeOut(nb), FadeIn(gold), FadeIn(gt), run_time=.35); self.play(now.animate.set_value(2500), run_time=self.left("g1", "while", d=-.35), rate_func=linear)
        e1 = words("whole answers", 36, GOLD, "SEMIBOLD").move_to([px(1930), py(.60), 0], aligned_edge=RIGHT); e2 = words("tens digit", 36, WRONG, "SEMIBOLD").move_to([px(1990), py(.27), 0], aligned_edge=LEFT); self.play(FadeIn(e1), FadeIn(e2), run_time=.35)
        m0 = polyline(np.column_stack([px(fine), py(np.interp(fine, STEP, MEAN))]), INK, 7); la = VGroup(label("average", px(2500) + 1.05, py(.92), 27, INK), label("80 → 90%", px(2500) + 1.05, py(.92) - .42, 27, INK)); self.on("g1", "average", d=-.2); self.play(Create(m0), *[o.animate.set_stroke(opacity=.12) for o in ()], FadeIn(la), run_time=1.6)

        # ---- six more, and a language model's line
        self.on("i1", d=-1.9)
        for o in (*four, tens, tt, gold, gt): o.clear_updaters()
        grid6, red = VGroup(), VGroup()
        for k in range(6):
            c = np.array([(k % 3 - 1) * 4.55, 2.1 - 2.8 * (k // 3)]); s_ = np.array([e["step"] for e in SEEDS]); pr = np.array([e["prob"][k] for e in SEEDS]); w, h = 4.1, 2.35; f = lambda i: polyline(np.column_stack([c[0] - w / 2 + s_ / s_[-1] * w, c[1] - h / 2 + pr[:, i] * h]), SHADE[i], 6 if i == 3 else 2.4, stroke_opacity=1 if i == 3 else .4)
            grid6.add(VGroup(frame(c, w, h), *[f(i) for i in (0, 1, 2, 4)])); red.add(f(3))
        lab = words("tens digit: always last, once never", 46, WRONG, "SEMIBOLD").move_to([0, -3.0, 0]); self.swap(grid6, lab, t=.5); self.play(*[Create(r) for r in red], run_time=1.5, rate_func=linear)
        W = Painted(road, n=8., ring=0., steps=0.); ly = plate("average surprise", 3.5, 2.85, 40, GOLD, GOLD); lx = label("bigger models, more text", 0, -3.5, 36, SOFT); i2 = tag(); self.on("i1", "smooth", d=-.15); self.swap(W, ly, lx, i2, t=.5)
        self.on("i1", "hiding", d=-.1); self.play(W.to("steps", 1.), run_time=.9)

        # ---- three language models, followed through their training
        fam = VGroup(); bars = VGroup(); xs = {"1.5B": 90, "6B": 360, "32B": 1500}; prog = ValueTracker(0.02)
        for k, (n, c) in enumerate(MODEL.items()):
            y = (2.35, .55, -1.85)[k]; fam.add(sunflower(xs[n], .038, .0165, c).move_to([-4.6, y, 0]), words(n.replace("B", " billion"), 40, c, "SEMIBOLD").move_to([-2.75, y, 0], aligned_edge=LEFT)); fam.add(Line([.4, y, 0], [6.1, y, 0], color=FAINT, stroke_width=9)); bars.add(Line([.4, y, 0], [6.1, y, 0], color=c, stroke_width=9).add_updater(lambda m, y=y: m.put_start_and_end_on([.4, y, 0], [.4 + 5.7 * prog.get_value(), y, 0])))
        ft = words("training", 38, SOFT).move_to([.4, 3.05, 0], aligned_edge=LEFT); s5 = cite("Du et al. 2024 · Tsinghua University, Zhipu AI"); self.on("j1", d=-.2); self.swap(fam, bars, ft, s5, t=.5); self.play(prog.animate.set_value(.3), run_time=self.left("j1", "through", d=-.1), rate_func=linear); self.play(prog.animate.set_value(1), run_time=1.3)

        # ---- scores against their average surprise
        D = FIG["du_fig4_mmlu"]; rngs = [(20, 70), (.2, .6)]; tags = ("Exam accuracy", "Chance of the right answer")
        def panel(k, c, w, h, r):
            lo, hi = rngs[k]; X = lambda l: c[0] + w / 2 - (l - 1.72) / 1.08 * w; Y = lambda v: c[1] - h / 2 + (v - lo) / (hi - lo) * h; before, after = [VMobject(stroke_width=0, fill_color=c_, fill_opacity=.9) for c_ in MODEL.values()], [VMobject(stroke_width=0, fill_color=c_, fill_opacity=.9) for c_ in MODEL.values()]
            for l, v, n in D[k]["points"]: (after if l < 2.2 else before)[list(MODEL).index(n)].append_points(Circle(r).shift([X(l), Y(v), 0]).points)
            ch = DashedLine([c[0] - w / 2, Y(D[k]["chance"]), 0], [c[0] + w / 2, Y(D[k]["chance"]), 0], color=INK, stroke_width=1.6, dash_length=.08, stroke_opacity=.6); th = DashedLine([X(2.2), c[1] - h / 2, 0], [X(2.2), c[1] + h / 2, 0], color=GOLD, stroke_width=3, dash_length=.1)
            t = label(tags[k], c[0], c[1] + h / 2 + .28, 38 if w < 7 else 44, INK); return VGroup(frame(c, w, h), t, ch, VGroup(*before), th, VGroup(*after)), X, Y
        big, X, Y = panel(0, np.array([0, .4]), 11.6, 4.8, .07); cl = words("guessing", 38, INK, "SEMIBOLD").move_to([X(1.90), Y(25) + .32, 0]); xl = words("average surprise, falling", 34, SOFT).move_to([5.8, -2.4, 0], aligned_edge=RIGHT); s6 = cite("Du et al. 2024, Fig. 4 · MMLU exam questions")
        key = VGroup(*[VGroup(Dot(radius=.12, color=c), words(n.replace("B", " billion"), 34, c)).arrange(RIGHT, buff=.12) for n, c in MODEL.items()]).arrange(RIGHT, buff=.7).move_to([0, -3.1, 0])
        self.on("j1", "on", d=-.2)
        for o in bars: o.clear_updaters()
        self.swap(big[0], big[1], xl, s6, key, t=.5); self.on("j1", "all", d=-.1); self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * .3) for q in big[3]], lag_ratio=.4), run_time=1.0); self.on("j1", "guessing", d=-.05); self.play(Create(big[2]), FadeIn(cl), run_time=.5)
        self.on("j1", "dropped", d=-.3); self.play(Create(big[4]), run_time=.6); self.play(LaggedStart(*[FadeIn(q, shift=UP * .3) for q in big[5]], lag_ratio=.4), run_time=1.0); self.on("j1", "same", d=-.2); self.play(Indicate(big[4], 1.03, INK), LaggedStart(*[Indicate(k, 1.2, INK) for k in key], lag_ratio=.3), run_time=1.2)
        self.on("k1", d=-.2); w, h = 6.1, 4.2; duo = [panel(k, np.array([(2 * k - 1) * 3.4, .6]), w, h, .05) for k in range(2)]; self.play(ReplacementTransform(big, duo[0][0]), FadeOut(cl), xl.animate.move_to([3.4 + w / 2, -1.95, 0], aligned_edge=RIGHT), FadeIn(duo[1][0][0]), FadeIn(duo[1][0][1]), FadeIn(duo[1][0][2]), run_time=.9)
        self.on("k1", "chance", d=-.2); self.play(LaggedStart(*[FadeIn(q) for q in duo[1][0][3]], lag_ratio=.3), Create(duo[1][0][4]), run_time=.9); self.play(LaggedStart(*[FadeIn(q, shift=UP * .2) for q in duo[1][0][5]], lag_ratio=.3), run_time=.6)
        bx = VGroup(*[RoundedRectangle(width=X_(2.21) - X_(2.76), height=.62, corner_radius=.08, color=WRONG, stroke_width=3.5).move_to([(X_(2.21) + X_(2.76)) / 2, Y_(D[k]["chance"]) + .06, 0]) for k, (_, X_, Y_) in enumerate(duo)]); fl = VGroup(*[words("flat", 42, WRONG, "SEMIBOLD").next_to(o, UP, buff=.12) for o in bx]); self.on("k1", "flat", d=-.2); self.play(*[Create(o) for o in bx], FadeIn(fl), run_time=.7)
        self.finish(END)
