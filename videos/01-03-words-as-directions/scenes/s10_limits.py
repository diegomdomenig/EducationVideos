"""1.3, scene 10: one star per word, five words at a time, and a guess that nobody has picked from yet. Positions and bars are invented."""
from kit import *

T = dict(a1=0.4, a2=2.8, b1=11.8, b2=14.2, b3=21.7, c1=24.9, c2=28.8, c3=30.9, d1=40.9, d2=43.7)
END = 51.0
MUSIC = [(0, .4), (7, .6), (12, .3), (20, .4), (28, .4), (34, .9), (43, .4), (46, .1), (49, .5)]


class Limits(TimedScene):
    def construct(self):
        rng = np.random.default_rng(8); sky = Sky(self, u=1, level=0, dust=.6, sway=.1); sky.show[:] = 0; self.add(sky); ill = tag("illustration: invented positions and chances")
        # ---- one word, one place
        self.play(sky.to("level", 1), FadeIn(ill), run_time=.35); M = ValueTracker(-4.1); my = -1.25
        pos = lambda: np.array([M.get_value(), my + .12 * np.sin(1.5 * self.renderer.time), 0]); star = glow_dot(pos(), .21).add_updater(lambda m: m.move_to(pos())); ml = label("mouse", 0, 0, 44).add_updater(lambda m: m.move_to(pos() + UP * .55))
        pets = [("cat", -5.3, -.25), ("ferret", -4.7, -2.75), ("rabbit", -2.9, -2.35), ("weasel", -5.9, -1.65)]; tech = [("keyboard", 4.3, -.2), ("screen", 5.9, -1.35), ("printer", 4.9, -2.6), ("button", 2.9, -2.1)]
        near = lambda items: VGroup(*[VGroup(glow_dot([x, y, 0], .12, GOLD if w == "ferret" else INK), label(w, x, y + .28, 29, GOLD if w == "ferret" else INK)) for w, x, y in items]); PG, TG = near(pets), near(tech)
        self.play(FadeIn(star, scale=.3), FadeIn(ml), FadeIn(PG), run_time=.5); S1 = strip("the ferret chased the mouse".split(), 0, 2.95, 24, .09, h=.62); S1.move_to([-3.45, 2.95, 0]); S2 = strip("click the left mouse button".split(), 0, 2.95, 24, .09, h=.62); S2.move_to([3.45, 2.95, 0])
        th = lambda t, s: always_redraw(lambda: CubicBezier(t.get_bottom(), t.get_bottom() + DOWN * 1.3, pos() + UP * 1.7 + RIGHT * s, pos() + UP * .95, stroke_width=3, color=INK, stroke_opacity=.6)); t1, t2 = th(S1[4], .2), th(S2[3], .5)
        self.until(T["a2"] - .2); self.play(FadeIn(S1), run_time=.35); self.play(Create(t1), run_time=.5); self.until(T["a2"] + 1.4); self.play(FadeIn(S2), FadeIn(TG), run_time=.35); self.play(Create(t2), run_time=.5); self.until(T["a2"] + 3.2); r = Circle(.16, color=INK, stroke_width=4).move_to(pos()); self.play(r.animate.scale(6).set_stroke(opacity=0), run_time=.9)

        # ---- a compromise between two neighbourhoods
        self.until(T["a2"] + 4.6)
        for x, rt in ((1.6, .9), (-2.4, .8), (1.0, .7), (-1.0, .6), (.15, .6)): self.play(M.animate(rate_func=smooth).set_value(x), run_time=rt)
        # ---- five words at a time
        self.until(T["b1"] - .3); self.play(*[FadeOut(o) for o in self.mobjects if o not in (sky, ill)], run_time=.45); ws = "we have a ferret and when the door is open it".split(); S = strip(ws, 0, 1.55, 44, .2, h=1.15); rng2 = np.random.default_rng(3)
        rows = VGroup(*[VGroup(*[RoundedRectangle(width=.82, height=.40, corner_radius=.07, stroke_width=0, fill_color=GOLD if w == "ferret" else INK, fill_opacity=float(o)).move_to([t.get_x(), .55 - .48 * j, 0]) for j, o in enumerate(rng2.uniform(.12, .95, 6))]) for w, t in zip(ws, S)]); film = VGroup(*[VGroup(t, r) for t, r in zip(S, rows)])
        i0 = ValueTracker(0); ctr = [(S[i].get_left()[0] + S[i + 4].get_right()[0]) / 2 for i in range(len(ws) - 4)]; wid = [S[i + 4].get_right()[0] - S[i].get_left()[0] + .34 for i in range(len(ws) - 4)]; home = [m.get_center().copy() for m in film]; full = [m.copy() for m in film]
        inside = lambda j: ease(-.75, 0, j - i0.get_value()) * ease(5, 4.25, j - i0.get_value()); shift = lambda: -float(np.interp(i0.get_value(), range(len(ctr)), ctr)); on = ValueTracker(0)
        def reel():
            g = VGroup()
            for j, m in enumerate(full):
                x = home[j][0] + shift()
                if abs(x) < 9: k = (.13 + .87 * inside(j)) * on.get_value(); c = m.copy().shift(RIGHT * shift()); [o.set_opacity(o.get_fill_opacity() * k) if o in c[1] else o.set_opacity(k) for o in (*c[0].family_members_with_points(), *c[1])]; c[0][0].set_fill(opacity=k); g.add(c)
            return g
        R = always_redraw(reel); F = always_redraw(lambda: RoundedRectangle(width=float(np.interp(i0.get_value(), range(len(wid)), wid)), height=4.55, corner_radius=.24, stroke_color=INK, stroke_width=6, stroke_opacity=on.get_value()).move_to([0, .03, 0])); lab = label("5 words", 0, 2.75, 44, INK); self.add(R, F); self.play(on.animate.set_value(1), run_time=.5); self.play(FadeIn(lab), run_time=.3)
        self.until(T["b1"] + 1.2); self.play(LaggedStart(*[ShowPassingFlash(Line([S[j].get_x() + shift(), .85, 0], [S[j].get_x() + shift(), -2.1, 0], stroke_width=26, color=GOLD if j == 3 else INK, stroke_opacity=.5), time_width=.5) for j in range(5)], lag_ratio=.25), run_time=1.4)
        self.until(T["b2"] + 1.0); src = cite("Bengio et al. 2003: six-word model, five words of context"); self.play(FadeIn(src), run_time=.2); self.until(T["b2"] + 2.6)
        for i in range(1, len(ws) - 4): self.play(i0.animate(rate_func=smooth).set_value(i), run_time=.52)
        gone = label("no ferret in here", 0, -3.15, 40, GOLD); self.until(T["b2"] + 6.1); self.play(FadeIn(gone, shift=UP * .15), run_time=.4)

        # ---- from a missing card to a machine that always has a guess
        self.until(T["c1"] - .4); self.play(on.animate.set_value(0), *[FadeOut(o) for o in (lab, src, gone)], run_time=.4); self.remove(R, F); Q = strip(["the", "ferret", "chased", "the", ""], 0, 3.0, 32, empty=1.8); Q.move_to([0, 3.0, 0]); self.play(FadeIn(Q, shift=UP * .15), run_time=.4)
        card = VGroup(DashedVMobject(RoundedRectangle(width=5.6, height=2.6, corner_radius=.12, stroke_color=GOLD, stroke_width=3), num_dashes=54), label("0 times", 0, -.15, 44, INK)).move_to([0, .1, 0]); self.until(T["c1"] + 1.7); self.play(FadeIn(card, scale=1.05), run_time=.5)
        n = 150; pr = np.concatenate([[.31, .20, .17], .085 * .9 ** np.arange(12), .02 * (1 + np.arange(n - 15) / 9) ** -1.0]); X = lambda k: -5.75 + (k * 1.35 if k < 3 else 3.75 + (k - 3) * .058); fl = -2.75; y1 = lambda p: 15.2 * p
        BB = VGroup(*[Rectangle(width=1.0 if k < 3 else .042, height=max(.035, y1(p)), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X(k), fl + max(.035, y1(p)) / 2, 0]) for k, p in enumerate(pr)]); BL = VGroup(*[label(w, X(k), fl - .47, 34, INK) for k, w in enumerate(("mouse", "ball", "rabbit"))])
        self.until(T["c3"] + 1.0); sky.show[:] = 0; amt = ValueTracker(0); sky.add_updater(lambda m, dt: m.show.fill(.5 * amt.get_value())); self.play(FadeOut(card), amt.animate.set_value(1), sky.to("dust", 1.0), run_time=.7); self.play(LaggedStart(*[GrowFromEdge(x, DOWN) for x in BB], lag_ratio=.012), FadeIn(BL), run_time=1.6)
        self.until(T["c3"] + 5.6); br = label("… and every other word it knows", 2.4, fl - .47, 32, SOFT); self.play(FadeIn(br), run_time=.4); self.play(ShowPassingFlash(Line([X(0), fl - .02, 0], [X(n - 1), fl - .02, 0], stroke_width=9, color=INK), time_width=.4), run_time=1.6)
        self.until(T["d1"] - .1); b0 = Q[4][0].copy().set_stroke(GOLD, 5); self.play(FadeIn(b0), run_time=.3); self.play(b0.animate.set_stroke(opacity=.15), run_time=.5); self.play(b0.animate.set_stroke(opacity=1), run_time=.5)
        self.until(T["d2"] - .5); lean = BB[0]; ml2 = BL[0]; self.play(BB[1:].animate.set_opacity(.3), BL[1:].animate.set_opacity(.3), FadeOut(br), run_time=.4); keep = lean.copy(); p0 = lean.get_center(); p1 = np.array([Q[4].get_x(), .98, 0])
        def move(m, a): m.become(keep.copy().scale(1 - .45 * a).move_to(p0 + (p1 - p0) * a + UP * .9 * np.sin(PI * a) * (1 - a))); ml2.move_to([m.get_x(), m.get_bottom()[1] - .36, 0])
        self.play(UpdateFromAlphaFunc(lean, move), run_time=1.7, rate_func=rate_functions.ease_in_out_sine); lean = VGroup(BB[0], BL[0])
        self.play(b0.animate.set_stroke(opacity=.15), lean.animate.shift(UP * .12), run_time=.4); self.play(b0.animate.set_stroke(opacity=1), run_time=.35); self.until(END - 2.5)
        self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", .35), run_time=.3); nx, ti = label("Next", 0, .65, 27, DIM), label("Rolling the Dice", 0, -.25, 58, INK); self.play(FadeIn(nx), FadeIn(ti), run_time=.3)
        self.until(END - .3); self.play(FadeOut(nx), FadeOut(ti), sky.to("level", 0), run_time=.3); print("animations:", self.renderer.num_plays)
