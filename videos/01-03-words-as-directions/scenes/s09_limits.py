"""1.3, scene 9: one star per word, five words at a time, and a guess that nobody has picked from yet. Positions and bars are invented."""
from kit import *

T = dict(a1=0.4, a2=4.0, a3=6.3, b1=9.2, b2=12.0, b3=13.5, b4=15.5, c1=18.0, c2=22.4, c3=24.4, c4=28.0, c5=31.6, d1=33.9, d2=35.8, d3=38.8, e1=41.2, e2=42.7, e3=45.2, f1=48.7, f2=52.9, g1=55.3)
END = 62.8
MUSIC = [(0, .4), (9, .5), (18, .3), (25, .7), (36, .3), (43, .5), (48, .9), (57, .3), (60, .05), (63, .5)]


class Limits(TimedScene):
    def construct(self):
        rng = np.random.default_rng(8); sky = Sky(self, u=1, level=0, dust=.6, sway=.1); sky.show[:] = 0; self.add(sky); ill = tag("illustration: invented positions and chances")
        # ---- the two ends that are still in use
        G = VGroup(*[cells(rng.normal(0, .8, 12), -5.95, 1.5 - .5 * k, .33, .40, 0, .05) for k in range(6)]); a = label("table of embeddings", -4.0, 2.3, 26); mid = VGroup(*[Circle(.07, stroke_width=0, fill_color=DIM, fill_opacity=1).move_to([-.4 + .4 * k, .25, 0]) for k in range(3)])
        ps = .3 * .82 ** np.arange(12); Bz = VGroup(*[Rectangle(width=.24, height=8.2 * p, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([2.2 + .34 * k, -1.0 + 4.1 * p, 0]) for k, p in enumerate(ps)]); b = label("softmax", 4.1, 2.3, 26)
        self.play(sky.to("level", 1), LaggedStart(*[FadeIn(r, shift=RIGHT * .2) for r in G], lag_ratio=.1), FadeIn(a), run_time=.9); self.until(T["a1"] + 1.7); self.play(FadeIn(mid), LaggedStart(*[GrowFromEdge(r, DOWN) for r in Bz], lag_ratio=.05), FadeIn(b), run_time=.9)

        # ---- one word, one place
        self.until(T["b1"] - .2); self.play(*[FadeOut(o) for o in (G, a, mid, Bz, b)], FadeIn(ill), run_time=.45); M = ValueTracker(-4.1); my = -1.0
        pos = lambda: np.array([M.get_value(), my + .12 * np.sin(1.5 * self.renderer.time), 0]); star = glow_dot(pos(), .14).add_updater(lambda m: m.move_to(pos())); ml = label("mouse", 0, 0, 30).add_updater(lambda m: m.move_to(pos() + UP * .42))
        pets = [("cat", -5.2, -.35), ("ferret", -4.6, -1.95), ("rabbit", -3.2, -1.75), ("weasel", -5.9, -1.35)]; tech = [("keyboard", 4.1, -.45), ("screen", 5.6, -1.0), ("printer", 4.7, -1.95), ("button", 3.0, -1.55)]
        near = lambda items: VGroup(*[VGroup(glow_dot([x, y, 0], .075, GOLD if w == "ferret" else INK), label(w, x, y + .22, 21, GOLD if w == "ferret" else INK)) for w, x, y in items]); PG, TG = near(pets), near(tech)
        self.play(FadeIn(star, scale=.3), FadeIn(ml), FadeIn(PG), run_time=.5); S1 = strip("the ferret chased the mouse".split(), 0, 2.95, 24, .09, h=.62); S1.move_to([-3.45, 2.95, 0]); S2 = strip("click the left mouse button".split(), 0, 2.95, 24, .09, h=.62); S2.move_to([3.45, 2.95, 0])
        th = lambda t, s: always_redraw(lambda: CubicBezier(t.get_bottom(), t.get_bottom() + DOWN * 1.3, pos() + UP * 1.7 + RIGHT * s, pos() + UP * .72, stroke_width=3, color=INK, stroke_opacity=.6)); t1, t2 = th(S1[4], .2), th(S2[3], .5)
        self.until(T["b2"] - .1); self.play(FadeIn(S1), run_time=.35); self.play(Create(t1), run_time=.5); self.until(T["b3"] - .1); self.play(FadeIn(S2), FadeIn(TG), run_time=.35); self.play(Create(t2), run_time=.5); self.until(T["b4"] + .8); r = Circle(.16, color=INK, stroke_width=4).move_to(pos()); self.play(r.animate.scale(6).set_stroke(opacity=0), run_time=.9)

        # ---- a compromise between two neighbourhoods
        self.until(T["c1"] - .1)
        for x, rt in ((1.6, .9), (-2.4, .8), (1.0, .7), (-1.0, .6), (.15, .6)): self.play(M.animate(rate_func=smooth).set_value(x), run_time=rt)
        q = VGroup(sheet(10.6, 1.35).move_to([0, 1.0, 0])); qs = VGroup(label("“Polysemous words are probably not well served", 0, 1.12, 27, PENCIL, "SEMIBOLD"), label("by the model presented here”", 0, .62, 27, PENCIL, "SEMIBOLD")); src = cite("Bengio et al. 2003, p. 1152"); self.until(T["c2"] - .1)
        self.play(FadeOut(t1), FadeOut(t2), S1.animate.set_opacity(.25), S2.animate.set_opacity(.25), FadeIn(q, shift=UP * .2), FadeIn(qs, shift=UP * .2), FadeIn(src), run_time=.5); h = [highlight(x) for x in qs]; self.add(q, *h, qs); self.remove(*h); [(self.add(q, *h[:k + 1], qs), self.play(swipe(h[k]), run_time=.5)) for k in (0, 1)]
        # later layers move it, depending on its company
        self.until(T["c3"] + .9); self.play(*[FadeOut(o) for o in (q, qs, src, *h)], run_time=.4); start = pos(); layers = VGroup(*[Line([-6.4, y, 0], [6.4, y, 0], stroke_width=1.5, color=DIM, stroke_opacity=.45) for y in (.05, .75, 1.45)]); lt = label("later layers", 0, 1.72, 22, DIM); self.play(Create(layers, lag_ratio=.3), FadeIn(lt), S1.animate.set_opacity(1), S2.animate.set_opacity(1), run_time=.8)
        ups = [CubicBezier(start + UP * .75, start + np.array([s * .4, 1.5, 0]), np.array([s * 3.9, .3, 0]), np.array([s * 4.1, 1.75, 0]), stroke_width=4, color=INK, stroke_opacity=.7) for s in (-1, 1)]; go = [glow_dot(start, .12) for _ in ups]; self.until(T["c4"]); self.play(*[Create(u) for u in ups], *[MoveAlongPath(g, u) for g, u in zip(go, ups)], run_time=2.0)
        e1, e2 = label("fur", -4.75, 1.62, 27), label("buttons", 5.0, 1.62, 27); self.play(FadeIn(e1), FadeIn(e2), run_time=.4); self.until(T["c5"] + .75); p2 = label("Part 2", 0, .30, 34, GOLD); self.play(FadeIn(p2, scale=1.2), run_time=.4)

        # ---- five words at a time
        self.until(T["d1"] - .3); self.play(*[FadeOut(o) for o in self.mobjects if o not in (sky, ill)], run_time=.45); ws = "Olga has a ferret and when the door is open it".split(); S = strip(ws, -6.4, .3, 23, .24, h=.70); S.move_to([0, .3, 0]); hole = tile("", 0, .3, INK, 27, .74, .9)
        def frame(i): c = VGroup(*S[i:i + 5]); return RoundedRectangle(width=c.width + .22, height=.94, corner_radius=.16, stroke_color=INK, stroke_width=4).move_to(c)
        F = frame(0); self.play(FadeIn(S), run_time=.4); self.play(Create(F), run_time=.4); lab = always_redraw(lambda: label("5 words", F.get_x(), F.get_top()[1] + .22, 26, INK)); self.play(FadeIn(lab), run_time=.2); self.until(T["d2"] + .5)
        for i in range(1, len(ws) - 4): self.play(Transform(F, frame(i)), *[S[j].animate.set_opacity(.16) for j in range(i)], run_time=.42)
        src = cite("Bengio et al. 2003: six-word model, five words of context"); self.play(FadeIn(src), run_time=.2); self.until(T["d3"] + .5); self.play(S[0].animate.set_opacity(.8), run_time=.3); self.play(S[0].animate.set_opacity(.0), run_time=.7)

        # ---- from a missing card to a machine that always has a guess
        self.until(T["e1"] - .3); self.play(*[FadeOut(o) for o in (S, F, lab, src)], run_time=.4); Q = strip(["the", "ferret", "chased", "the", ""], 0, 3.0, 32, empty=1.8); Q.move_to([0, 3.0, 0]); self.play(FadeIn(Q, shift=UP * .15), run_time=.4)
        card = VGroup(DashedVMobject(RoundedRectangle(width=5.6, height=2.6, corner_radius=.12, stroke_color=GOLD, stroke_width=3), num_dashes=54), label("0 times", 0, -.15, 44, INK)).move_to([0, .1, 0]); self.until(T["e2"] + .3); self.play(FadeIn(card, scale=1.05), run_time=.5)
        n = 150; pr = np.concatenate([[.31, .20, .17], .085 * .9 ** np.arange(12), .02 * (1 + np.arange(n - 15) / 9) ** -1.0]); X = lambda k: -5.75 + (k * 1.12 if k < 3 else 3.15 + (k - 3) * .058); fl = -2.75; y1 = lambda p: 13.2 * p
        BB = VGroup(*[Rectangle(width=.62 if k < 3 else .042, height=max(.035, y1(p)), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X(k), fl + max(.035, y1(p)) / 2, 0]) for k, p in enumerate(pr)]); BL = VGroup(*[label(w, X(k), fl - .38, 24, INK) for k, w in enumerate(("mouse", "ball", "rabbit"))])
        self.until(T["e3"] - .1); sky.show[:] = 0; amt = ValueTracker(0); sky.add_updater(lambda m, dt: m.show.fill(.5 * amt.get_value())); self.play(FadeOut(card), amt.animate.set_value(1), sky.to("dust", 1.0), run_time=.7); self.play(LaggedStart(*[GrowFromEdge(x, DOWN) for x in BB], lag_ratio=.012), FadeIn(BL), run_time=1.6)
        self.until(T["f1"] + 1.4); br = label("… and every other word it knows", 2.2, fl - .38, 24, DIM); self.play(FadeIn(br), run_time=.4); self.play(ShowPassingFlash(Line([X(0), fl - .02, 0], [X(n - 1), fl - .02, 0], stroke_width=9, color=INK), time_width=.4), run_time=1.6)
        self.until(T["f2"]); b0 = Q[4][0].copy().set_stroke(GOLD, 5); self.play(FadeIn(b0), run_time=.3); self.play(b0.animate.set_stroke(opacity=.15), run_time=.5); self.play(b0.animate.set_stroke(opacity=1), run_time=.5)
        self.until(T["g1"] - .3); lean = VGroup(BB[0], BL[0]); self.play(BB[1:].animate.set_opacity(.3), BL[1:].animate.set_opacity(.3), FadeOut(br), run_time=.4); lean.generate_target(); lean.target[0].scale(.62).move_to([Q[4].get_x(), 1.12, 0]); lean.target[1].move_to([Q[4].get_x(), lean.target[0].get_bottom()[1] - .3, 0]); self.play(MoveToTarget(lean, path_arc=-.5), run_time=1.7, rate_func=rate_functions.ease_in_out_sine)
        self.play(b0.animate.set_stroke(opacity=.15), lean.animate.shift(UP * .12), run_time=.4); self.play(b0.animate.set_stroke(opacity=1), run_time=.35); self.until(END - 2.5)
        self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", .35), run_time=.3); nx, ti = label("Next", 0, .65, 27, DIM), label("Rolling the Dice", 0, -.25, 58, INK); self.play(FadeIn(nx), FadeIn(ti), run_time=.3)
        self.until(END - .3); self.play(FadeOut(nx), FadeOut(ti), sky.to("level", 0), run_time=.3); print("animations:", self.renderer.num_plays)
