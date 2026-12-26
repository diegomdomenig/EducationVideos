"""1.4, scene 3: a coin that lands heads 60% of the time, and the sky of its possible runs. Chances are exact, meteors are drawn from the real coin."""
from scipy.interpolate import PchipInterpolator
from kit import *

T = dict(a1=0.4, a2=7.0, a3=13.3, b1=19.3, b2=27.0, c1=33.8, c2=41.5, d1=48.2, d2=53.3, e1=59.4, e2=62.3, f1=68.6, f2=71.1, g1=77.4, g2=82.7, g3=86.9, h1=90.4, h2=92.4)
END = 95.9
MUSIC = [(0, .3), (12, .5), (18, .1), (22, .5), (34, .7), (44, .1), (46, 0), (48.5, 0), (51, .8), (62, .8), (75, .5), (85, .25), (92, .1)]
heads_run = np.random.default_rng(12).random(100) < .6


def coin(x, y, r, phase):
    """The silver coin of 1.1, turning."""
    c = np.cos(phase); up = c > 0; glow = VGroup(*[Circle(r * (1 + .07 * k), stroke_width=0, fill_color=INK, fill_opacity=.016) for k in range(8, 0, -1)])
    g = VGroup(Circle(r, stroke_color=INK, stroke_width=5, fill_color=["#7D8496", "#D9DDE6"] if up else ["#3C4354", "#8D95A8"], fill_opacity=1).set_sheen_direction(UR), Circle(r * .82, stroke_color="#5B6274" if up else "#2C3140", stroke_width=3), words("H" if up else "T", 92 * r, "#2C3140" if up else "#E3E6EE", "BOLD"))
    return VGroup(glow, g.stretch(max(abs(c), .03), 1)).move_to([x, y, 0])


def block(x, y, s, run):
    """A hundred flips, ten to a row. Heads are lit, tails are dark."""
    return VGroup(*[Circle(.38 * s, stroke_color=INK if h else "#8791A8", stroke_width=max(1.2, 4 * s), fill_color="#EDEFF5" if h else "#1B1F2B", fill_opacity=1 if h is not None else 0).move_to([x + (k % 10 - 4.5) * s, y - (k // 10 - 4.5) * s, 0]) for k, h in enumerate(run)])


class SkyOfRuns(TimedScene):
    def construct(self):
        ph = ValueTracker(0); C = redraw(lambda: coin(-3.6, .5, 1.25, ph.get_value())); self.play(FadeIn(C, scale=.8), run_time=.4); self.play(ph.animate(rate_func=linear).set_value(TAU * 3), run_time=2.4)
        hb, tb = [VGroup(typed([w], 1.0, y, 32, 0)[0], Rectangle(width=6 * v * .55, height=.34, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([2.6, y + .11, 0], aligned_edge=LEFT), typed([p], 2.6 + 3.3 * v + .18, y, 28, 0)[0]) for w, v, p, y in (("heads", .6, "60%", .75), ("tails", .4, "40%", -.15))]
        self.until(T["a1"] + 3.6); self.play(FadeIn(hb, shift=LEFT * .1), run_time=.4); self.play(FadeIn(tb, shift=LEFT * .1), run_time=.4)
        self.until(T["a2"] - .1); self.play(FadeOut(hb), FadeOut(tb), run_time=.3); s = .50; X, Y = 2.7, .1; B = block(X, Y, s, [None] * 100); B.set_stroke("#4A5268"); F = block(X, Y, s, heads_run); self.play(FadeIn(B), run_time=.3); t0 = self.renderer.time; D = self.real(T["a3"]) - .3 - t0
        n = lambda: int(100 * ease(0, 1.15, (self.renderer.time - t0) / D) ** 1.5 * 1.0 + .5); show = VGroup(); show.add_updater(lambda m: setattr(m, "submobjects", list(F[:min(100, n())]))); self.add(F.set_opacity(1)); self.remove(F); self.add(show); self.play(ph.animate(rate_func=linear).set_value(TAU * 14), run_time=D)
        # ---- which run is the likeliest?
        self.until(T["a3"] + .2); show.clear_updaters(); self.play(FadeOut(show), C.animate.set_opacity(1), run_time=.5); q = label("?", X, Y - .35, 110, GOLD); self.until(T["a3"] + 1.8); self.play(FadeIn(q, scale=1.2), run_time=.4); self.until(T["b1"] - .15); self.play(FadeOut(q), run_time=.25)
        W = block(X, Y, s, [True] * 100); self.until(T["b1"] + 2.3); self.play(LaggedStart(*[FadeIn(c, scale=.5) for c in W], lag_ratio=.012), run_time=2.0); self.remove(*W, B); self.add(W)
        self.until(T["b2"] - .1); C.clear_updaters(); w = label("100 heads", X, -2.95, 28); V = block(-3.3, Y, s, heads_run if heads_run.sum() == 60 else np.r_[heads_run]); 
        run60 = np.array([True] * 60 + [False] * 40); np.random.default_rng(5).shuffle(run60); V = block(-3.3, Y, s, run60); self.play(FadeOut(C), FadeIn(V), FadeIn(w), FadeIn(v := label("one run with 60 heads", -3.3, -2.95, 28)), run_time=.6)
        self.until(T["b2"] + 3.1); m = label("11,000,000 times likelier", X, 2.95, 30, GOLD); self.play(FadeIn(m, shift=UP * .1), run_time=.4)
        # ---- the sky
        self.until(T["c1"] - .35); R = Runs(self, cam=96.6, scale=.40, river=1, star=0, level=0, sx=1.2); goal = A(1.2, R.y(100)); self.add(R); self.bring_to_back(R); self.play(*[FadeOut(o) for o in (V, v, m, w)], run_time=.35); self.play(W.animate.scale(.02).move_to(goal), run_time=.9, rate_func=rate_functions.ease_in_cubic)
        self.play(R.to("level", 1), R.to("star", 1), FadeOut(W), run_time=.7); ill = tag("illustration: one point stands for a vast number of runs"); self.play(FadeIn(ill), run_time=.4)
        ticks = VGroup()
        for h in (100, 90, 80, 70, 60, 50, 40, 30):
            t = VGroup(Line([-6.75, 0, 0], [-6.5, 0, 0], stroke_width=2.5, color=DIM), words(f"{h} heads" if h in (100, 60) else str(h), 21, INK if h in (100, 60) else DIM).move_to([-6.38, 0, 0], aligned_edge=LEFT)); t.h = h
            t.add_updater(lambda m: m.set_y(R.y(m.h)).set_opacity(float(ease(3.75, 3.45, R.y(m.h)) * ease(-3.35, -3.05, R.y(m.h))) * lit.get_value() * (1 if m.h in (100, 60) or R["scale"] > .06 else 0))); ticks.add(t)
        for h in range(24, 104, 2):
            if h % 10:
                t = Line([-6.75, 0, 0], [-6.63, 0, 0], stroke_width=2, color=DIM); t.h = h; t.add_updater(lambda m: m.set_y(R.y(m.h)).set_stroke(opacity=float(.6 * (abs(R.y(m.h)) < 3.2) * ease(.11, .16, R["scale"])) * lit.get_value())); ticks.add(t)
        lit = ValueTracker(0); self.add(ticks); self.until(T["c1"] + 2.6); self.play(lit.animate.set_value(1), run_time=.5); self.until(T["c1"] + 4.6); self.play(R.to("star", 1.5), run_time=.5); self.play(R.to("star", 1), run_time=.7)
        # down, through the dark
        path = PchipInterpolator([0, 1.9, 3.8, 4.9, 6.4], [96.6, 89.4, 84, 74, 61]); self.until(T["c2"] + 2.4); self.play(R.v["cam"].animate(rate_func=lambda a: float((96.6 - path(a * 6.4)) / 35.6)).set_value(61), run_time=6.4)
        self.until(T["d2"] + .6); self.play(R.v["scale"].animate(rate_func=smooth).set_value(.17), R.to("cam", 59), R.to("river", 1.25), run_time=3.8)
        # ---- real runs
        self.until(T["e1"] - .4); a = self.real(T["e1"]) + .9; R.shower(a, self.real(T["f1"]) + 4.2, 900); self.play(R.to("scale", .088), R.to("cam", 64.5), R.to("river", 1.1), run_time=1.4); far = label("one streak is a hundred flips", 4.4, -3.6, 24, GOLD); self.play(FadeIn(far), run_time=.4)
        br = VGroup(*[Line(A(5.95, R.y(h)), A(6.2, R.y(h)), stroke_width=3, color=GOLD) for h in (50, 70)], Line(A(6.2, R.y(50)), A(6.2, R.y(70)), stroke_width=3, color=GOLD)); pc = label("97%", 5.5, R.y(60) - .13, 36, GOLD); pc = VGroup(*[pc.copy().set_stroke(BG, w, .35) for w in (26, 18, 10)], pc); self.until(T["e2"] + .3); self.play(Create(br), FadeIn(pc), run_time=.6)
        self.until(T["f1"] + .6); self.play(R.to("star", 1.6), run_time=.5); none = label("0", 2.35, R.y(100) - .15, 36); self.play(R.to("star", 1.1), FadeIn(none), run_time=.5); self.until(T["f2"] + 2.6); yr = label("once in half a million years", 4.55, R.y(100) - .12, 25, DIM); self.play(FadeOut(none), FadeIn(yr), run_time=.4)
        # ---- likeliest and typical
        self.until(T["g1"] - .45); R.meteors, R.fx = R.meteors, R.fx; self.play(R.to("level", 0), *[FadeOut(o) for o in (yr, br, pc, far, ill)], lit.animate.set_value(0), run_time=.5); self.remove(R, ticks)
        W, V = block(-3.3, .2, s, [True] * 100), block(3.3, .2, s, run60); l1, l2 = label("most likely", -3.3, -2.95, 30), label("typical", 3.3, -2.95, 30); self.play(FadeIn(W), FadeIn(l1), run_time=.4); self.until(T["g1"] + 1.4); self.play(FadeIn(V), FadeIn(l2), run_time=.4)
        self.until(T["g1"] + 3.2); tails = [V[k] for k in range(100) if not run60[k]]; self.play(LaggedStart(*[t.animate(rate_func=there_and_back).scale(1.3).set_stroke(GOLD, 4) for t in tails], lag_ratio=.02), run_time=1.6)
        self.until(T["g2"]); self.play(VGroup(V, l2).animate.set_opacity(.12), run_time=.5); self.until(T["g3"] + .1); self.play(FadeOut(V), FadeOut(l2), W.animate.move_to([0, .95, 0]), FadeOut(l1), run_time=.7)
        # ---- the ferret's hundred heads
        S = strip(LOOP[:-1].split(), 0, -2.9, 24, .1, (), h=.62); S.scale_to_fit_width(12.6).move_to([0, -2.9, 0]); self.until(T["h1"] - .1); pick = [W[90 - 0 + 0]] ; small = [W[k] for k in np.linspace(90, 99, 12).astype(int)]
        fly = VGroup(*[c.copy() for c in small]); self.play(*[c.animate.move_to(t).scale(1.1) for c, t in zip(fly, S)], run_time=.8); self.play(*[FadeOut(c, scale=1.5) for c in fly], FadeIn(S), run_time=.4)
        self.until(T["h2"]); H = VGroup(*[label("H", t.get_x(), -2.3, 25, INK) for t in S]); self.play(LaggedStart(*[FadeIn(h, shift=DOWN * .15) for h in H], lag_ratio=.12), run_time=1.5)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
