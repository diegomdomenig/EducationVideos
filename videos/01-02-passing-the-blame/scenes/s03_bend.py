"""1.2, scene 3: why the bend matters. A flat sheet cannot lift two opposite corners; a folded one can."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=6.7, b1=14.0, b2=18.9, c1=25.9, c2=32.9, d1=36.1, d2=43.2, e1=51.3, f1=59.7, f2=64.8, g1=68.7, h1=74.9, i1=82.3, i2=87.7, j1=93.9, j2=98.9)
END = 102.4
MUSIC = [(0, .3), (22, .4), (45, .2), (54, .6), (62, .4), (75, .9), (86, .4)]
ZW = dict(size=.94, cx=0., cy=.05, lift=.57)


class Bend(VoiceScene):
    T, sid = T, "s03"

    def construct(self):
        n = Net(); bars = Bars(.2); s = surprise(2.3219); net = VGroup(n.all(), s); self.add(net, bars)
        # ---- a layer, and the rule
        band = DashedVMobject(RoundedRectangle(width=7.5, height=1.72, corner_radius=.3, color=GOLD, stroke_width=3).move_to([-2.2, -.12, 0]), num_dashes=64); la = words("a layer", 27, GOLD, "SEMIBOLD").move_to([3.0, .95, 0]); la = label("a layer", 2.3, 1.05, 27, GOLD); self.on("a1", "row"); self.bring_to_back(band); self.play(Create(band), FadeIn(la), run_time=.8)
        self.on("a1", "blame"); self.play(FadeOut(la), run_time=.3); O = np.array([4.75, -1.1, 0]); ax = VGroup(Line(O + LEFT * 1.75, O + RIGHT * 1.75, color=DIM, stroke_width=2), Line(O + DOWN * .5, O + UP * 1.75, color=DIM, stroke_width=2)); cap = typed(["total in"], O[0] + .85, O[1] - .42, 21, 0, "#A7AEBD"); capo = typed(["passed on"], O[0] - 1.65, O[1] + 1.55, 21, 0, "#A7AEBD")
        self.on("a2", "after"); self.play(FadeIn(ax, cap, capo), run_time=.5); flat, rise = Line(O + LEFT * 1.6, O, color=GOLD, stroke_width=7), Line(O, O + UR * 1.55, color=GOLD, stroke_width=7); self.on("a2", "zero"); self.play(Create(flat), run_time=.8); self.on("a2", "otherwise"); self.play(Create(rise), run_time=.8)
        bend = VGroup(*[polyline([[-.13, 0], [0, 0], [.12, .12]], GOLD, 3.5).scale(.9).move_to(P[k] + np.array([0, -.37, 0])) for k in "hk"]); self.play(FadeIn(bend, scale=1.5), run_time=.4)
        nm = typed(["rectified linear unit"], 0, 1.25, 25, 0, "#A7AEBD"); nm.shift(RIGHT * (4.75 - nm.get_center()[0])); re = label("ReLU", 4.75, .85, 25, "#A7AEBD"); self.on("b1", "rectified"); self.play(FadeIn(nm), run_time=.4); self.on("b1", "or"); self.play(FadeIn(re), run_time=.3); bn = label("the bend", 4.75, -2.2, 36, GOLD); self.on("b1", "bend"); self.play(FadeIn(bn, shift=UP * .1), run_time=.4)
        self.on("b2", "without"); st = polyline([[-1.55, -.55], [1.55, 1.55]], INK, 6).shift(O); self.play(FadeOut(flat, rise), FadeIn(st), *[Transform(b, polyline([[-.12, -.06], [.12, .06]], INK, 4).move_to(b)) for b in bend], bn.animate.set_opacity(.25), run_time=.5)
        q = VGroup(*[typed([a], 2.95, -2.75 - .0, 24, 0) for a in ("all four right?",)]); q.shift(RIGHT * .3); self.on("b2", "all"); self.play(FadeIn(q), run_time=.3); self.on("b2", "no"); self.play(FadeIn(mark(False, np.array([5.75, -2.65, 0]), .2)), run_time=.3)

        # ---- the sheet
        self.until(T["c1"] - .35); self.clear_all(.5); x = [ValueTracker(v) for v in (0., 0., 0.)]; al, cr, mix = ValueTracker(0.), ValueTracker(0.), ValueTracker(0.); mode = dict(f=lambda: ("flat", *[v.get_value() for v in x])); val = lambda c: float(heights_of(mode["f"]())(*map(float, CORNER[c])))
        sheet_ = Pixels(draw_sheet, lambda: dict(heights=mode["f"](), alpha=al.get_value(), crease=cr.get_value(), **ZW)); self.add(sheet_); at = lambda c, h=None: np.array([*place(*CORNER[c], val(c) if h is None else h, **ZW), 0])
        def tagc(c, extra=""):
            m = label(c, 0, 0, 27, INK, "SEMIBOLD").set_stroke(BG, 9, 1, background=True).set_z_index(5); base = m.copy(); return always_redraw(lambda: beside(base.copy(), c, at(c)))
        labs = {c: tagc(c) for c in CORNER}; self.play(al.animate.set_value(1), run_time=.5); self.on("c1", "sentences"); self.play(LaggedStart(*[FadeIn(labs[c]) for c in CORNER], lag_ratio=.3), run_time=1.2)
        self.on("c1", "above", d=0); self.play(x[2].animate.set_value(1.6), run_time=1.0); sc = VGroup(Arrow([-6.3, -1.6, 0], [-6.3, 1.9, 0], buff=0, color=INK, stroke_width=4, max_tip_length_to_length_ratio=.07)); hl = typed(["score"], -6.6, 2.65, 23, 0, "#A7AEBD"); self.on("c1", "height"); self.play(GrowArrow(sc[0]), FadeIn(hl), run_time=.5)
        hi = typed(["smiled"], -6.6, 2.15, 27, 0, GOLD, "SEMIBOLD"); lo = typed(["frowned"], -6.6, -2.05, 27, 0, "#A7AEBD", "SEMIBOLD"); self.on("c2", "high"); self.play(FadeIn(hi), x[2].animate.set_value(2.2), run_time=.5); self.on("c2", "low"); self.play(FadeIn(lo), x[2].animate.set_value(-1.8), run_time=.8)
        def go(a, b, c, t): self.play(x[0].animate.set_value(a), x[1].animate.set_value(b), x[2].animate.set_value(c), run_time=t)
        self.on("d1", "tilt"); go(3.6, -1, -1.3, 1.1); self.on("d1", "raise"); go(3.6, -1, .2, .7); self.on("d1", "always"); go(-2.8, -2.0, 2.4, 1.6)
        lm = typed(["a linear model"], -6.6, 3.3, 34, 0, GOLD, "SEMIBOLD"); lg = typed(["= logistic regression"], -3.35, 3.25, 28, 0, "#A7AEBD"); lg.next_to(lm, RIGHT, buff=.25, aligned_edge=UP); lg = typed(["= logistic regression"], lm.get_right()[0] + .25, 3.3, 30, 0, "#A7AEBD", "MEDIUM"); self.on("d2", "linear"); self.play(FadeIn(lm), run_time=.35); self.on("d2", "logistic"); self.play(FadeIn(lg), run_time=.35)
        self.on("d2", "layer"); mini = VGroup(polyline([[-.6, -.1], [0, -.1], [.55, .45]], GOLD, 6), label("new: a layer with bends", 0, -.62, 26, GOLD)).move_to([4.6, 3.1, 0]); self.play(FadeIn(mini), run_time=.45)

        # ---- the task
        self.until(T["e1"] - .3); self.play(FadeOut(lm, lg, mini, sc, hl), FadeOut(hi, lo), x[0].animate.set_value(0), x[1].animate.set_value(0), x[2].animate.set_value(0), run_time=.6); want = {"happy": 1, "not unhappy": 1, "not happy": -1, "unhappy": -1}; ZL = 1.5
        def arr(c):
            b = np.array([*place(*CORNER[c], 0, **ZW), 0]); d = want[c]; return Arrow(b + UP * .12 * d, b + UP * 1.25 * d, buff=0, color=GOLD if d > 0 else INK, stroke_width=8, max_tip_length_to_length_ratio=.28)
        arrows = {c: arr(c) for c in want}; self.on("e1", "opposite"); self.play(GrowArrow(arrows["happy"]), GrowArrow(arrows["not unhappy"]), run_time=.5); self.on("e1", "other"); self.play(GrowArrow(arrows["not happy"]), GrowArrow(arrows["unhappy"]), run_time=.5)
        def judge(): return always_redraw(lambda: VGroup(*[mark(val(c) * want[c] > .15, at(c) + {"happy": np.array([-.75, .56, 0]), "not unhappy": np.array([1.2, .56, 0]), "not happy": np.array([2.3, -.35, 0]), "unhappy": np.array([-2.2, .32, 0])}[c], .2) for c in want]))
        self.on("e1", "tilt"); j = judge(); self.add(j); go(2.6, 2.6, -.8, 1.3); go(-2.6, -2.6, 2.8, 1.5); go(3.4, -3.0, .9, 1.4); self.until(T["f1"] - .55); go(0, 0, 0, .5)

        # ---- the pin
        self.remove(j); self.on("f1", "middle"); C = lambda h: np.array([*place(.5, .5, h, **ZW), 0]); go(0, 0, .02, .1); pin = Line(C(-3.6), C(4.6), color=INK, stroke_width=3); self.play(FadeOut(*arrows.values()), Create(pin), al.animate.set_value(.38), run_time=.6)
        def diag(a, b, h, col):
            u, v = np.array([*place(*CORNER[a], h, **ZW), 0]), np.array([*place(*CORNER[b], h, **ZW), 0]); return VGroup(Line(u, v, color=col, stroke_width=5), glow_dot(u, .08, col), glow_dot(v, .08, col), glow_dot((u + v) / 2, .13, col))
        self.remove(*labs.values()); H1, H2 = 2.6, -2.6; still = VGroup(*[beside(label(c, 0, 0, 27), c, place(*CORNER[c], (H1 if want[c] > 0 else H2), **ZW)) for c in CORNER]); q_ = place(0, 1, H2, **ZW); still[2].move_to([q_[0] - .25 - still[2].width / 2, q_[1] - .5, 0]); d1, d2 = diag("happy", "not unhappy", H1, GOLD), diag("not happy", "unhappy", H2, "#C9CDD6"); posts = VGroup(*[DashedLine([*place(*CORNER[c], 0, **ZW), 0], [*place(*CORNER[c], H1 if want[c] > 0 else H2, **ZW), 0], color=DIM, stroke_width=2.5) for c in CORNER])
        self.on("f1", "both"); self.play(FadeIn(still, posts), run_time=.4); self.on("f2", "one"); self.play(Create(d1[0]), FadeIn(d1[1], d1[2]), run_time=.5); self.play(FadeIn(d1[3], scale=2.5), run_time=.35); m1 = label("the middle is high", -2.75, C(H1)[1] + .35, 28, GOLD); self.on("f2", "high"); self.play(FadeIn(m1), run_time=.3)
        self.on("f2", "other"); self.play(Create(d2[0]), FadeIn(d2[1], d2[2]), run_time=.5); self.play(FadeIn(d2[3], scale=2.5), run_time=.35); m2 = label("the middle is low", 3.0, C(H2)[1] - .5, 28, "#C9CDD6"); self.on("f2", "low"); self.play(FadeIn(m2), run_time=.3); gap = DoubleArrow(C(H2) + UP * .12 , C(H1) + DOWN * .12, buff=0, color=WRONG, stroke_width=7, tip_length=.22); self.play(GrowFromCenter(gap), run_time=.4)

        # ---- the shrug
        self.until(T["g1"] - .3); self.play(FadeOut(VGroup(pin, still, posts, d1, d2, m1, m2, gap)), al.animate.set_value(1), run_time=.4); self.add(*labs.values()); self.play(*[FadeIn(labs[c]) for c in CORNER], run_time=.3)
        self.on("g1", "fifty-fifty"); pc = VGroup(*[words("50%", 34, GOLD, "BOLD").move_to(beside(label(c, 0, 0, 27), c, at(c)).get_center() + UP * (-.5 if c != "unhappy" else .5)) for c in CORNER]); self.play(LaggedStart(*[FadeIn(p, scale=1.3) for p in pc], lag_ratio=.15), run_time=.7); self.on("g1", "one", 0); br = VGroup(bricks(1, 5.4, 2.35, 1.25, .45), typed(["1 bit each"], 4.72, 1.9, 27, 0, GOLD, "SEMIBOLD")); self.play(FadeIn(br, shift=DOWN * .3), run_time=.5)

        # ---- flat plus flat
        self.on("h1", "more", d=-.3); self.play(FadeOut(pc, br), run_time=.3); poly = lambda a, b, c: Polygon(*[[*place(u, v, a * u + b * v + c, **ZW), 0] for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))], stroke_color=INK, stroke_width=3, fill_color="#A4A7B0", fill_opacity=.28)
        alg = MathTex(r"3\,(2x+1)+4", r"\;=\;", r"6x+7", color=INK).scale(.95).move_to([-3.95, -2.75, 0]); al2 = label("still a straight line", -3.95, -3.4, 25, "#A7AEBD"); self.on("h1", "add"); tot = np.zeros(3); r_ = np.random.default_rng(3)
        for k in range(6):
            d = r_.uniform(-1.3, 1.3, 3); d[2] = -(d[0] + d[1]) / 2 + r_.uniform(-.25, .25); g = poly(*(tot + d * .4)).shift(UP * 4.2); tot = tot * .75 + d
            self.play(g.animate.shift(DOWN * 4.2).set_opacity(0), *[t_.animate.set_value(v_) for t_, v_ in zip(x, tot)], *([FadeIn(alg)] if k == 1 else []), run_time=.52); self.remove(g)
        self.play(FadeIn(al2), run_time=.3); self.on("h1", "one", 0); go(1.4, .8, -1.2, .7)

        # ---- one fold
        self.until(T["i1"] - .3); self.play(FadeOut(alg, al2), run_time=.3); fin = STEPS["200"]["weights"]; base = (-3.0, -3.0, 1.6); go(*base, .6); folded = ("net", 1, 1, 0, 1, 1, -1, -4.2, 9.6, 1.9)
        mode["f"] = lambda: ("blend", ("flat", *base), folded, mix.get_value()); self.on("i1", "fold"); self.play(cr.animate.set_value(1), run_time=.4); self.play(mix.animate.set_value(1), run_time=self.t("i1", "itself") - self.renderer.time + .4, rate_func=smooth); self.play(Flash(at("not unhappy"), color=GOLD, flash_radius=.4, line_length=.18), run_time=.5)
        nm2 = label("the bend", 0, 3.2, 36, GOLD); self.on("i1", "bend"); self.play(FadeIn(nm2), run_time=.3)
        self.on("i2", "add"); two = ("many",); m2_ = ValueTracker(0.); ill = illustration(); mode["f"] = lambda: ("blend", folded, two, m2_.get_value()); self.remove(*labs.values()); self.play(FadeOut(nm2), FadeIn(ill), cr.animate.set_value(0), m2_.animate.set_value(1), run_time=2.0)
        # ---- ours
        self.until(T["j1"] - .3); ours = ("net", *START); m3 = ValueTracker(0.); mode["f"] = lambda: ("blend", two, ours, m3.get_value()); self.play(FadeOut(ill), m3.animate.set_value(1), run_time=.9); self.add(*labs.values()); mode["f"] = lambda: ours; self.play(cr.animate.set_value(1), *[FadeIn(labs[c]) for c in CORNER], run_time=.4)
        self.on("j1", "strong"); self.play(Indicate(labs["not unhappy"], color=WRONG, scale_factor=1.1), FadeIn(mark(False, at("not unhappy") + np.array([.35, -.4, 0]), .17)), run_time=.6)
        self.until(T["j2"] - .1); self.clear_all(.3); self.play(FadeIn(net, bars), run_time=.4); self.on("j2", "which"); self.play(LaggedStart(*[n.pills[k].animate(rate_func=there_and_back).set_stroke(GOLD).scale(1.15) for k in ORDER], lag_ratio=.12), run_time=1.3); self.until(END - .05); print("animations:", self.renderer.num_plays)
