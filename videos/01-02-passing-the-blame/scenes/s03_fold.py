"""1.2, scene 3: the bend. A flat sheet cannot lift two opposite corners; a folded one can."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, a2=12.2, b1=19.3, b2=24.6, c1=34.8, d1=47.1, e1=62.8, e2=74.1)
END = 77.8
MUSIC = [(0, .3), (12, .5), (24, .4), (44, .1), (47, .5), (62, .9), (74, .5)]
ZW = dict(size=.94, cx=0., cy=.05, lift=.57)


class Fold(VoiceScene):
    T, sid = T, "s03"

    def construct(self):
        # ---- something doesn't add up
        n = Net("happy"); bars = Bars(DATA["forward"]["happy"]["p_smiled"]); big = lambda s, k, c=INK: words(s, 36, c, "BOLD").move_to(P[k]).set_z_index(3); n.vals["k"] = big("?", "k", GOLD); self.add(n.all(), bars); right = lambda s, y, c=INK, z=34: words(s, z, c, "SEMIBOLD").move_to([4.8, y, 0])
        self.on("a1", "happy"); self.play(Circumscribe(n.text, color=GOLD, buff=.12), run_time=.7); self.on("a1", "lamp"); self.play(*[n.lamps[k].animate(rate_func=there_and_back).scale(1.25) for k in "ab"], run_time=.7); self.on("a1", "second", d=-.3); self.focus(n, "k", "ak", "bk", "kc", "a", "b", "text", low=.3)
        r1 = right("0  +  0  −  1  =  −1", .75); self.on("a1", "takes"); self.play(FadeIn(r1), n.pills["kc"].animate(rate_func=there_and_back).scale(1.3), run_time=.6); self.on("a1", "minus", d=-.1); m1 = big("−1", "k"); self.play(FadeOut(n.vals["k"]), run_time=.12); self.play(FadeIn(m1, scale=1.4), *flare("k"), run_time=.4)
        self.on("a1", "three", d=-.2); self.focus(n, "k", "ks", "s", "sc", "text", low=.3); r2 = right("3 × −1  +  3  =  0", 0); self.play(up([wire("k", "s")], .7), FadeIn(r2), run_time=.7); self.on("a1", "down", d=-.4); z0 = big("0", "s", WRONG); self.play(FadeOut(n.vals["s"]), run_time=.12); self.play(FadeIn(z0, scale=1.4), bars.p.animate.set_value(.5), run_time=.6)
        # ---- the rule
        self.until(T["a2"] - .05); O = np.array([4.85, -2.35, 0]); ax = VGroup(Line(O + LEFT * 1.75, O + RIGHT * 1.75, color=DIM, stroke_width=2), Line(O + DOWN * .4, O + UP * 1.75, color=DIM, stroke_width=2)); self.play(FadeOut(r1, r2), ax.animate.shift(UP * .0), run_time=.3); cap, capo = typed(["adds up to"], O[0] + .55, O[1] - .42, 21, 0, "#A7AEBD"), typed(["passes on"], O[0] - 1.6, O[1] + 1.5, 21, 0, "#A7AEBD"); rise, flat = Line(O, O + UR * 1.55, color=GOLD, stroke_width=7), Line(O + LEFT * 1.6, O, color=GOLD, stroke_width=7)
        self.on("a2", "rule"); self.play(FadeIn(cap, capo), Create(rise), run_time=.6); self.on("a2", "below"); d = glow_dot(O + LEFT * .8, .11, INK); self.play(Create(flat), run_time=.5); self.play(FadeIn(d), run_time=.3); self.on("a2", "pass", d=-.2); m2 = big("0", "k"); self.play(FadeOut(m1), run_time=.12); self.play(FadeIn(m2, scale=1.4), *flare("k"), run_time=.4); ok = big("3", "s"); self.play(up([wire("k", "s")], .4), FadeOut(z0), run_time=.4); self.play(FadeIn(ok, scale=1.4), bars.p.animate.set_value(DATA["forward"]["happy"]["p_smiled"]), run_time=.5)
        self.on("b1", "patch", d=-.4); self.focus(n, low=.3); sym = lambda k: polyline([[-.13, 0], [0, 0], [.12, .12]], GOLD, 4).move_to(P[k] + np.array([0, -.36, 0])).set_z_index(4); b = VGroup(sym("h"), sym("k")); self.play(FadeIn(b, scale=2), run_time=.4); self.on("b1", "without"); self.play(b.animate.set_opacity(.15), FadeOut(flat, d), rise.animate.put_start_and_end_on(O + DL * .55, O + UR * 1.55), run_time=.5); q = right("all four right?", .42, z=32).shift(LEFT * .25); self.on("b1", "four"); self.play(FadeIn(q), run_time=.3); self.play(FadeIn(mark(False, np.array([6.35, .42, 0]), .19), scale=1.6), run_time=.3)

        # ---- the sheet
        self.until(T["b2"] - .15); self.clear_all(.4); x = [ValueTracker(v) for v in (0., 0., 0.)]; al, cr, mix = ValueTracker(0.), ValueTracker(0.), ValueTracker(0.); mode = dict(f=lambda: ("flat", *[v.get_value() for v in x])); val = lambda c: float(heights_of(mode["f"]())(*map(float, CORNER[c])))
        sheet_ = Pixels(draw_sheet, lambda: dict(heights=mode["f"](), alpha=al.get_value(), crease=cr.get_value(), **ZW)); self.add(sheet_); at = lambda c, h=None: np.array([*place(*CORNER[c], val(c) if h is None else h, **ZW), 0])
        def tagc(c):
            m = label(c, 0, 0, 28, INK, "SEMIBOLD").set_stroke(BG, 9, 1, background=True).set_z_index(5); base = m.copy(); return always_redraw(lambda: beside(base.copy(), c, at(c)))
        labs = {c: tagc(c) for c in CORNER}; self.play(al.animate.set_value(1), run_time=.4); self.on("b2", "corners", d=-.4); self.play(LaggedStart(*[FadeIn(labs[c]) for c in CORNER], lag_ratio=.3), run_time=1.0)
        self.on("b2", "over"); self.play(x[2].animate.set_value(1.9), run_time=.9); arrow = Arrow([-6.3, -1.7, 0], [-6.3, 2.2, 0], buff=0, color=INK, stroke_width=4, max_tip_length_to_length_ratio=.07); hl = typed(["score"], -6.6, 2.45, 27, 0); self.on("b2", "height"); self.play(GrowArrow(arrow), FadeIn(hl), run_time=.5)
        want = {"happy": 1, "not unhappy": 1, "not happy": -1, "unhappy": -1}
        def arr(c):
            b_ = np.array([*place(*CORNER[c], 0, **ZW), 0]); d_ = want[c]; return Arrow(b_ + UP * .12 * d_, b_ + UP * 1.25 * d_, buff=0, color=GOLD if d_ > 0 else INK, stroke_width=8, max_tip_length_to_length_ratio=.28)
        self.on("b2", "need", d=-.4); self.play(x[2].animate.set_value(0), run_time=.5); arrows = {c: arr(c) for c in want}; self.on("b2", "happy"); self.play(GrowArrow(arrows["happy"]), run_time=.4); self.on("b2", "unhappy"); self.play(GrowArrow(arrows["not unhappy"]), run_time=.4); self.on("b2", "other"); self.play(GrowArrow(arrows["not happy"]), GrowArrow(arrows["unhappy"]), run_time=.5)
        # ---- tilt it any way you like
        def go(a, b_, c, t): self.play(x[0].animate.set_value(a), x[1].animate.set_value(b_), x[2].animate.set_value(c), run_time=t)
        self.on("c1", "flat"); go(1.6, .8, -1.2, .8); self.on("c1", "tilt"); go(3.6, -1, -1.3, .9); self.on("c1", "lift"); go(3.6, -1, .2, .8)
        def judge(): return always_redraw(lambda: VGroup(*[mark(val(c) * want[c] > .15, at(c) + {"happy": np.array([-.75, .56, 0]), "not unhappy": np.array([1.2, .56, 0]), "not happy": np.array([2.3, -.35, 0]), "unhappy": np.array([-2.2, .32, 0])}[c], .2) for c in want]))
        self.on("c1", "corners", d=-.6); j = judge(); self.add(j); go(2.6, 2.6, -.8, 1.2); go(-2.6, -2.6, 2.8, 1.3); go(3.4, -3.0, .9, 1.3); go(1.8, 3.2, -1.6, 1.2); self.until(T["d1"] - .55); go(0, 0, 0, .5)
        # ---- the middle
        self.remove(j); self.on("d1", "middle", d=-.5); C = lambda h: np.array([*place(.5, .5, h, **ZW), 0]); pin = Line(C(-3.6), C(4.6), color=INK, stroke_width=3); self.play(FadeOut(*arrows.values(), arrow, hl), Create(pin), al.animate.set_value(.38), run_time=.6)
        def diag(a, b_, h, col):
            u, v = np.array([*place(*CORNER[a], h, **ZW), 0]), np.array([*place(*CORNER[b_], h, **ZW), 0]); return VGroup(Line(u, v, color=col, stroke_width=5), glow_dot(u, .08, col), glow_dot(v, .08, col), glow_dot((u + v) / 2, .13, col))
        self.remove(*labs.values()); H1, H2 = 2.6, -2.6; still = VGroup(*[beside(label(c, 0, 0, 28), c, place(*CORNER[c], (H1 if want[c] > 0 else H2), **ZW)) for c in CORNER]); q_ = place(0, 1, H2, **ZW); still[2].move_to([q_[0] - .25 - still[2].width / 2, q_[1] - .5, 0]); d1, d2 = diag("happy", "not unhappy", H1, GOLD), diag("not happy", "unhappy", H2, "#C9CDD6"); posts = VGroup(*[DashedLine([*place(*CORNER[c], 0, **ZW), 0], [*place(*CORNER[c], H1 if want[c] > 0 else H2, **ZW), 0], color=DIM, stroke_width=2.5) for c in CORNER])
        self.play(FadeIn(still, posts), run_time=.4); self.on("d1", "halfway", d=-.2); self.play(Create(d1[0]), FadeIn(d1[1], d1[2]), run_time=.6); self.play(FadeIn(d1[3], scale=2.5), run_time=.35); m1 = label("the middle is high", -2.75, C(H1)[1] + .35, 30, GOLD); self.on("d1", "high", 1, d=-.3); self.play(FadeIn(m1), run_time=.3)
        self.on("d1", "halfway", 1, d=-.2); self.play(Create(d2[0]), FadeIn(d2[1], d2[2]), run_time=.6); self.play(FadeIn(d2[3], scale=2.5), run_time=.35); m2 = label("the middle is low", 3.0, C(H2)[1] - .5, 30, "#C9CDD6"); self.on("d1", "low", 1, d=-.3); self.play(FadeIn(m2), run_time=.3); gap = DoubleArrow(C(H2) + UP * .12, C(H1) + DOWN * .12, buff=0, color=WRONG, stroke_width=7, tip_length=.22); self.play(GrowFromCenter(gap), run_time=.4)
        # ---- flat plus flat
        self.on("d1", "more", d=-.3); self.play(FadeOut(VGroup(pin, still, posts, d1, d2, m1, m2, gap)), al.animate.set_value(1), run_time=.35); self.add(*labs.values()); poly = lambda a, b_, c: Polygon(*[[*place(u, v, a * u + b_ * v + c, **ZW), 0] for u, v in ((0, 0), (1, 0), (1, 1), (0, 1))], stroke_color=INK, stroke_width=3, fill_color="#A4A7B0", fill_opacity=.28); tot = np.zeros(3); r_ = np.random.default_rng(3); room = (T["e1"] - .55 - self.renderer.time) / 6
        for k in range(6):
            e = r_.uniform(-1.3, 1.3, 3); e[2] = -(e[0] + e[1]) / 2 + r_.uniform(-.25, .25); g = poly(*(tot + e * .4)).shift(UP * 4.2); tot = tot * .75 + e; self.play(g.animate.shift(DOWN * 4.2).set_opacity(0), *[t_.animate.set_value(v_) for t_, v_ in zip(x, tot)], run_time=room); self.remove(g)
        # ---- one fold
        base = (-3.0, -3.0, 1.6); folded = ("net", 1, 1, 0, 1, 1, -1, -4.2, 9.6, 1.9); go(*base, .5); mode["f"] = lambda: ("blend", ("flat", *base), folded, mix.get_value()); self.on("e1", "leaves"); self.play(cr.animate.set_value(1), *[Indicate(labs[c], color=INK, scale_factor=1.0) for c in ()], run_time=.6); self.on("e1", "pulls"); self.play(mix.animate.set_value(1), run_time=1.5, rate_func=smooth); self.play(Flash(at("not unhappy"), color=GOLD, flash_radius=.45, line_length=.2), run_time=.5); self.on("e1", "fold"); self.play(cr.animate(rate_func=there_and_back).set_value(.2), run_time=.9)
        ru = label("rectified linear unit (ReLU)", 0, 3.2, 28, "#A7AEBD"); self.on("e1", "rectified"); self.play(FadeIn(ru), run_time=.3); bn = VGroup(label("the bend", .35, 2.95, 46, GOLD), polyline([[-.32, 0], [0, 0], [.3, .3]], GOLD, 7).move_to([-1.5, 3.1, 0])); self.on("e1", "bend", d=-.35); self.play(FadeOut(ru), run_time=.15); self.play(FadeIn(bn, scale=1.1), run_time=.35)
        ticks = VGroup(*[mark(True, at(c) + {"happy": np.array([-.75, .6, 0]), "not unhappy": np.array([.95, .55, 0]), "not happy": np.array([2.3, -.35, 0]), "unhappy": np.array([-2.2, .32, 0])}[c], .2) for c in want]); self.on("e2", "right"); self.play(LaggedStart(*[FadeIn(m, scale=1.6) for m in ticks], lag_ratio=.25), run_time=.9)
        self.until(END - .4); self.clear_all(.35); print("animations:", self.renderer.num_plays)
