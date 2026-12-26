"""2.7, scene 7: every normaliser swapped for an S-shaped curve, and the same score."""
from kit import *

T = dict(a1=0.5, a2=4.8, a3=17.4, a4=22.1, a5=26.5)
END = 30.6
MUSIC = [(0, .4), (15, .5), (30, .4)]


class Without(TimedScene):
    def construct(self):
        w = cues("s07_without", T); rv = River(x=-3.6, zoom=.72, cam=8., seat=1., beads=1., gold=1.); self.add(rv); q = label("without a normaliser?", 2.6, .3, 38, INK); self.until(.3); self.play(FadeIn(q), run_time=.35); self.until(w("a1", "without", d=-.5)); self.play(rv.to("beads", 0), run_time=.7)
        self.until(T["a2"]); c = cite("Zhu et al. 2025, Figure 6, redrawn"); self.play(FadeOut(q), rv.to("beads", 1), FadeIn(c), run_time=.5); who = VGroup(label("Meta, New York University, MIT, Princeton", 2.6, 2.9, 26, DIM)); self.play(FadeIn(who), run_time=.35); self.until(w("a2", "billion", d=-.7)); b = label("70 billion weights", 2.6, 2.1, 38, INK); self.play(FadeIn(b), run_time=.35)
        self.until(w("a2", "replaced", d=-.3)); self.play(rv.to("curve", 1), run_time=1.2); X, Y = 2.6, -.75; ax = VGroup(Line(A(X - 2, Y), A(X + 2, Y), stroke_width=2.5, color=EDGE), Line(A(X, Y - 1.5), A(X, Y + 1.5), stroke_width=2.5, color=EDGE)); u = np.linspace(-1.95, 1.95, 80); s = polyline(np.column_stack([X + u, Y + 1.15 * np.tanh(1.9 * u)]), GOLD, 7); self.play(FadeIn(ax), Create(s), run_time=.9)
        self.until(w("a2", "squashes", d=-.2)); lab = label("one number in, one number out", X, -2.85, 26, DIM); xs = ValueTracker(-1.7); d = redraw(lambda: VGroup(glow_dot(A(X + xs.get_value(), Y), .07, INK), Line(A(X + xs.get_value(), Y), A(X + xs.get_value(), Y + 1.15 * np.tanh(1.9 * xs.get_value())), stroke_width=2.5, color=SOFT), glow_dot(A(X + xs.get_value(), Y + 1.15 * np.tanh(1.9 * xs.get_value())), .09, GOLD))); self.play(FadeIn(d), FadeIn(lab), run_time=.25); self.play(xs.animate.set_value(1.8), run_time=1.0)
        # the two loss curves
        self.until(T["a3"] - .3); d.clear_updaters(); self.play(*[FadeOut(m) for m in (d, ax, s, lab, who)], b.animate.scale(.72).move_to([2.6, 3.1, 0]), run_time=.35); x0, y0, sx, sy = -.1, -2.35, .0285, 5.6; X = lambda t: x0 + t * sx; Yv = lambda v: y0 + (v - 1.4) * sy; ax = VGroup(Line(A(x0, y0), A(X(205), y0), stroke_width=2.5, color=EDGE), Line(A(x0, y0), A(x0, Yv(2.2)), stroke_width=2.5, color=EDGE), label("training", X(100), y0 - .5, 26, DIM), typed(["loss"], x0 + .02, Yv(2.2) + .16, 26, 0, DIM)[0]); self.play(FadeIn(ax), run_time=.25)
        tt = np.linspace(9.5, 200, 260); r = np.random.default_rng(4); at = lambda k, v: np.interp(tt, k, v); K = [9.5, 13, 18, 25, 35, 50, 75, 100, 130, 160, 200]; A1 = at(K, [2.17, 2.02, 1.91, 1.82, 1.735, 1.655, 1.575, 1.53, 1.495, 1.472, 1.447]); A2 = at(K, [2.13, 1.96, 1.85, 1.77, 1.70, 1.64, 1.57, 1.53, 1.495, 1.472, 1.447]); from_ = lambda a: a + gauss(r.normal(size=260)) * .006
        from scipy.ndimage import gaussian_filter1d; gauss = lambda q: gaussian_filter1d(q, 1.2) * 2; c1, c2 = polyline(np.column_stack([X(tt), Yv(from_(A1))]), INK, 5), polyline(np.column_stack([X(tt), Yv(from_(A2))]), GOLD, 4); l1, l2 = typed(["normaliser"], X(78), Yv(1.86), 28, 0, INK)[0], typed(["S-shaped curve"], X(78), Yv(1.75), 28, 0, GOLD)[0]; self.play(Create(c1, rate_func=linear), Create(c2, rate_func=linear), FadeIn(l1), FadeIn(l2), run_time=1.2)
        self.until(w("a3", "strength", d=.1)); self.play(rv.v["curve"].animate(rate_func=there_and_back).set_value(.55), run_time=1.3)
        self.until(T["a4"] + .1); k = label("something keeps the size in check", 2.75, -3.42, 27, INK); self.play(c.animate.set_opacity(0), FadeIn(k), run_time=.35); self.until(T["a5"] - .1); self.play(rv.to("curve", 0), FadeOut(k), c.animate.set_opacity(1), run_time=.9); self.until(END - .4); everything_out(self, t=.3); self.until(END - .05); print("animations:", self.renderer.num_plays)
