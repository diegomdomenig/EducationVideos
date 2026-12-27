"""1.1, scene 13: reciting, or following the plot. Everything here is an illustration."""
from kit import *

T = dict(a1=0.5, a2=6.5, b1=16.5, c1=24.0)
END = 36.2
MUSIC = [(0, .4), (6, .2), (13.8, .1), (14.4, 0), (16.2, 0), (17, .4), (24, .5), (31, .6)]


class Diamond(Voice):
    SID, T = "s13", T

    def construct(self):
        # ---- what you know about butlers
        ill = illustration(); C = "#7A849C"; me = VGroup(person(0, -1.0, 2.0, C), Polygon([-.3, .05, 0], [-.3, .33, 0], [0, .19, 0], stroke_width=0, fill_color=GOLD, fill_opacity=1), Polygon([.3, .05, 0], [.3, .33, 0], [0, .19, 0], stroke_width=0, fill_color=GOLD, fill_opacity=1)); gl = halo(2.4, 3.0, [0, .1, 0], GOLD, 1.4, .02, 14, 1.0); row = tiles("THE BUTLER DID IT", 3.05, .5, .56, 17)
        self.play(FadeIn(gl), FadeIn(me), FadeIn(row), FadeIn(ill), run_time=.5); kn = [("pours the wine", -4.3, 1.55), ("runs the house", 4.3, 1.55), ("has all the keys", -4.35, -.1), ("hears everything", 4.3, -.1), ("nobody notices him", -4.0, -1.75), ("always the suspect", 4.1, -1.75)]; ws = [words(s, 32, INK, "SEMIBOLD").move_to([x, y, 0]) for s, x, y in kn]; ls = [Line([np.sign(x) * 1.45, .1 + (y - .1) * .45, 0], [m.get_left()[0] - .15 if x > 0 else m.get_right()[0] + .15, y, 0], color=GOLD, stroke_width=2.2, stroke_opacity=.7) for m, (_, x, y) in zip(ws, kn)]
        self.on("a1", "you", 1, -.4); self.play(LaggedStart(*[AnimationGroup(Create(l), FadeIn(w, shift=RIGHT * .12 * np.sign(k[1]))) for l, w, k in zip(ls, ws, kn)], lag_ratio=.35), run_time=2.6)

        # ---- the last question of the book
        self.until(T["a2"] - .35); self.play(*[FadeOut(m) for m in self.mobjects if m is not ill], run_time=.35); xs, sz = [-4.8, -2.4, 0, 2.4, 4.8], (1.25, 1.1, 1.4, 1.15, 1.3); fl = -.35; cone = Polygon([-.5, 4.2, 0], [.5, 4.2, 0], [6.6, fl - .2, 0], [-6.6, fl - .2, 0], stroke_width=0, fill_color=[BG, "#C9A24A"], fill_opacity=[.0, .20]).set_sheen_direction(UP); floor = Line([-6.4, fl, 0], [6.4, fl, 0], color=SLATE, stroke_width=2)
        crew = VGroup(*[person(x_, fl, s_, c_) for x_, s_, c_ in zip(xs, sz, ("#59627A", "#4F586E", "#626B84", "#4F586E", "#59627A"))]); g = gem([0, 2.55, 0], .75); self.play(FadeIn(cone), Create(floor), LaggedStart(*[FadeIn(p, shift=UP * .15) for p in crew], lag_ratio=.2), run_time=1.0); self.on("a2", "diamond", d=-.2); self.play(FadeIn(g, scale=1.4), run_time=.35)
        s = line("THE DIAMOND WAS STOLEN BY", -5.25, -2.0, 40); self.on("a2", "the", 2, -.1); self.play(LaggedStart(*[FadeIn(q, run_time=.1) for q in s], lag_ratio=1), run_time=1.3); at = [s.get_right()[0] + .8, s.get_center()[1], 0]; hole = back(at, .66); lamp = halo(.62, .72, at, GOLD, .36, .12, 10, .1); self.on("a2", "next", d=-.1); self.play(FadeIn(lamp), FadeIn(hole), run_time=.35)
        self.on("a2", "closed", d=-.1); eyes = VGroup(*[words("?", 50, GOLD, "SEMIBOLD").move_to([x_, fl + 2.15 * s_ / 1.25 + .3 if x_ else fl + 2.95, 0]) for x_, s_ in zip(xs, sz)]); self.play(FadeOut(g, shift=UP * .3), LaggedStart(*[FadeIn(e, shift=UP * .1) for e in eyes], lag_ratio=.2), run_time=1.1); self.play(lamp.animate(rate_func=there_and_back).scale(1.35), run_time=1.0)

        # ---- the whole story
        self.until(T["b1"] - .15); self.play(FadeOut(VGroup(cone, floor)), FadeOut(crew), FadeOut(eyes), run_time=.35); rng = np.random.default_rng(6); PW, PH = 2.35, 2.95; pages, spots = VGroup(), []
        for i in range(5):
            px = -5.35 + 2.675 * i; pages.add(VGroup(Rectangle(width=PW, height=PH, stroke_width=0, fill_color=PAPER, fill_opacity=.93).move_to([px, 1.2, 0]), ink_lines(PW - .5, 13, gap=.2).move_to([px, 1.2, 0])))
            for k in range(2): spots.append([px + rng.uniform(-.55, .55), 1.2 + 1.2 - .2 * int(rng.integers(1, 6) + 6 * k), 0])
        self.play(LaggedStart(*[FadeIn(p, shift=UP * .3) for p in pages], lag_ratio=.15), run_time=1.6); marks = [RoundedRectangle(width=.8, height=.17, corner_radius=.05, stroke_width=0, fill_color="#E0AE22", fill_opacity=.95).move_to(p) for p in spots]; top = A([at[0], at[1] + .42, 0]); th_ = [CubicBezier(A(p), A(p) + DOWN * 1.8, top + UP * 1.5, top, stroke_color=GOLD, stroke_width=2.8, stroke_opacity=.85) for p in spots]; tg = None
        for g_, w, t in zip([(0, 3, 4, 7), (1, 5, 8), (2, 6, 9)], ["who was where", "who lied", "who had something to hide"], [self.t("b1", "who", k, -.2) for k in range(3)]):
            self.until(t); m = words(w, 40, GOLD, "SEMIBOLD").move_to([0, -3.1, 0]); a = [gone(tg)] if tg else []; tg = m; self.play(*[FadeIn(marks[i]) for i in g_], *[Create(th_[i]) for i in g_], come(m, .3), *a, run_time=.65)
        self.play(LaggedStart(*[ShowPassingFlash(t_.copy().set_stroke("#FFFFFF", 5, 1), time_width=.5) for t_ in th_], lag_ratio=.08), lamp.animate(rate_func=there_and_back).scale(1.4), run_time=1.4)

        # ---- only autocomplete?
        self.until(T["c1"] - .35); self.play(*[FadeOut(m) for m in self.mobjects if m is not ill], run_time=.35); r2 = tiles("NEXT LETTER ", 1.2, .86, .98, 11); lp = halo(.82, .95, r2[11].at, GOLD, .4, .12, 12, .12); self.add(lp); ac = words("“only autocomplete”", 54, INK, "SEMIBOLD").move_to([0, -.8, 0]); self.play(LaggedStart(*[FadeIn(t) for t in r2], lag_ratio=.05), FadeIn(lp), run_time=.6); self.add(lp, *r2); self.on("c1", "only", d=-.1); self.play(FadeIn(ac, scale=1.1), run_time=.4); self.on("c1", "game", d=-.2); self.play(lp.animate(rate_func=there_and_back).scale(1.4), run_time=.7)
        self.on("c1", "you", 0, -.3); self.play(FadeOut(r2), FadeOut(lp), FadeOut(ac), run_time=.3); Y = -.9
        # left: a table of tallies; right: a small web of people and clues
        tab = VGroup(*[VGroup(words(w, 42, "#C9CEDA").move_to([-6.5, 2.85 - .82 * k, 0], aligned_edge=LEFT), VGroup(*[Line([-3.75 + .22 * j + .35 * (j // 5), 2.56 - .82 * k, 0], [-3.65 + .22 * j + .35 * (j // 5), 3.14 - .82 * k, 0], color=INK, stroke_width=6) for j in range(n)])) for k, (w, n) in enumerate((("BY THE", 8), ("BY A", 8), ("BY MY", 4), ("BY HIM", 2)))]); e1 = words("reciting", 50, INK, "SEMIBOLD").move_to([-4.2, -.85, 0])
        pt = [A(p) for p in ([1.5, 2.6, 0], [3.85, 3.05, 0], [6.1, 2.15, 0], [2.3, .55, 0], [4.95, .4, 0])]; ed = [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 4), (1, 3)]; web = VGroup(*[Line(pt[a], pt[b], color=GOLD, stroke_width=3, stroke_opacity=.75) for a, b in ed]); ppl = VGroup(*[VGroup(Circle(.58, stroke_color=GOLD, stroke_width=2.5, fill_color=NIGHT, fill_opacity=1).move_to(p), person(p[0], p[1] - .31, .5, "#A4ACBE")) for p in pt]); e2 = words("following the plot", 50, GOLD, "SEMIBOLD").move_to([3.65, -.85, 0])
        self.on("c1", "reciting", d=-.35); self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * .15) for t in tab], lag_ratio=.15), FadeIn(e1), run_time=.65); self.on("c1", "following", d=-.2); self.play(FadeIn(ppl), LaggedStart(*[Create(l) for l in web], lag_ratio=.1), FadeIn(e2), run_time=.8); self.add(web, ppl)
        bar = Rectangle(width=10.4, height=.09, stroke_width=0, fill_color=[SLATE, GOLD], fill_opacity=1).set_sheen_direction(RIGHT).move_to([0, -2.0, 0]); w = ValueTracker(0); lt = always_redraw(lambda: VGroup(*[Ellipse(width=2.8 * k / 14, height=1.1 * k / 14, stroke_width=0, fill_color="#FFF3C4", fill_opacity=.05).move_to([3.6 * np.sin(w.get_value()), -2.0, 0]) for k in range(14, 0, -1)])); mod = words("today’s models?", 38, INK, "SEMIBOLD").move_to([0, -3.0, 0])
        self.on("c1", "how", d=-.1); self.play(GrowFromEdge(bar, LEFT), run_time=.4); self.play(FadeIn(lt), run_time=.25); self.play(w.animate(rate_func=linear).set_value(1.2), come(mod, .4), run_time=1.3); self.play(w.animate(rate_func=linear).set_value(TAU), run_time=max(.5, END - .55 - self.renderer.time))
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
