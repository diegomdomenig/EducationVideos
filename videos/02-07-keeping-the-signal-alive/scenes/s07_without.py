"""2.7, scene 7: every normaliser swapped for an S-shaped curve, and the same score."""
from kit import *

T = dict(a1=0.5, a2=4.8, a3=17.4, a4=22.1, a5=26.5)
END = 30.6
MUSIC = [(0, .4), (15, .5), (30, .4)]


class Dots(Painted):
    """7,000 dots, one for every ten million weights. on: how many are lit."""
    def __init__(self, x, y, wide, cols=100, lines=70):
        self.at = x, y, wide, cols, lines; super().__init__(on=0., show=1.)
    def draw(self):
        x, y, wide, cols, lines = self.at; p = wide / cols; px = self.px; out = np.zeros((self.H, self.W, 4), np.float32); u = ((np.arange(self.W) + .5 - self.W / 2) / px - x) / p + cols / 2; v = ((np.arange(self.H) + .5 - self.H / 2) / px + y) / p + lines / 2; c, l = np.flatnonzero((u > 0) & (u < cols)), np.flatnonzero((v > 0) & (v < lines)); U, V = np.meshgrid(u[c], v[l]); d = np.hypot(U % 1 - .5, V % 1 - .5); number = np.floor(U) * lines + (lines - 1 - np.floor(V)); lit = np.clip((self["on"] - number) / 60, 0, 1); r = np.random.default_rng(3).uniform(.7, 1, cols * lines)[number.astype(int)]
        col = rgb("#2A3040") + (rgb(WARM) - rgb("#2A3040")) * (lit * r)[..., None]; sl = np.ix_(l, c); out[sl] = np.dstack([col, np.clip((.36 - d) * p * px + .5, 0, 1) * self["show"]]); return out


class Without(TimedScene):
    def construct(self):
        w = cues("s07_without", T); C = 2.8; rv = River(x=-1.75, zoom=.9, cam=8., seat=1., beads=1., gold=1.); self.add(rv); q = label("without a normaliser?", C, .3, 44, INK); self.until(.7); self.play(rv.to("fall", 4), run_time=2.6, rate_func=linear); self.play(FadeIn(q), run_time=.35)
        # seventy billion weights
        self.until(T["a2"] - .1); c = cite("Zhu et al. 2025, Figure 6, redrawn"); rv.set(beads=0., fall=0.); self.play(FadeOut(q), rv.to("beads", 1), FadeIn(c), run_time=.4); who = label("Meta, New York University, MIT, Princeton", C, 3.3, 28, DIM); self.until(w("a2", "researchers", d=-.2)); dots = Dots(C, -.75, 6.4); dots.set(show=0.); self.add(dots); self.play(FadeIn(who), dots.to("show", 1), run_time=.4)
        num = redraw(lambda: label(f"{min(70, max(1, round(dots['on'] / 100)))} billion weights", C, 2.25, 48, INK)); self.until(w("a2", "train", d=-.2)); self.play(FadeIn(num), run_time=.2); self.play(dots.to("on", 7060), run_time=w("a2", "billion", d=.1) - self.renderer.time, rate_func=lambda a: a ** 1.6); num.clear_updaters()
        self.until(w("a2", "replaced", d=-.5)); self.play(rv.to("curve", 1), dots.to("show", 0), FadeOut(num), FadeOut(who), run_time=.9); self.remove(dots)
        # the curve, large: every number goes through it alone
        Y = .1; S = 2.9; hi = 2.1; f = lambda x: hi * np.tanh(1.15 * x); ax = VGroup(Line(A(C - S - .15, Y), A(C + S + .15, Y), stroke_width=3, color=EDGE), Line(A(C, Y - 2.6), A(C, Y + 2.6), stroke_width=3, color=EDGE)); u = np.linspace(-S, S, 120); s = polyline(np.column_stack([C + u, Y + f(u)]), GOLD, 10); self.play(FadeIn(ax), Create(s), run_time=.9)
        xs = (-2.6, -1.1, -.35, .7, 1.8, 2.75); p = ValueTracker(0.); lab = label("every number on its own", C, -3.1, 32, INK)
        def drops():
            g = VGroup()
            for k, x in enumerate(xs):
                a = float(ease(k * .6, k * .6 + 1, p.get_value())); g.add(Line(A(C + x, Y), A(C + x, Y + f(x) * a + 1e-3), stroke_width=4, color=SOFT), glow_dot(A(C + x, Y + f(x) * a), .11, INK))
            return g
        d = redraw(drops); self.until(w("a2", "squashes", d=-.35)); self.play(FadeIn(d), FadeIn(lab), run_time=.25); self.play(p.animate.set_value(4.), run_time=1.6, rate_func=linear)
        # the two loss curves, drawn while the voice talks about them
        self.until(T["a3"] - .3); d.clear_updaters(); x0, y0, sx, sy = -.35, -2.3, .0318, 6.3; X = lambda t: x0 + t * sx; Yv = lambda v: y0 + (v - 1.4) * sy; ti = label("70 billion weights", C, 3.35, 30, INK); ax2 = VGroup(Line(A(x0, y0), A(X(205), y0), stroke_width=2.5, color=EDGE), Line(A(x0, y0), A(x0, Yv(2.2)), stroke_width=2.5, color=EDGE), label("training", X(100), y0 - .5, 28, DIM), typed(["loss"], x0 + .05, Yv(2.2) + .12, 28, 0, DIM)[0]); self.play(*[FadeOut(m) for m in (d, ax, s, lab)], run_time=.2); self.play(FadeIn(ax2), FadeIn(ti), run_time=.2)
        from scipy.ndimage import gaussian_filter1d
        tt = np.linspace(9.5, 200, 260); r = np.random.default_rng(4); K = [9.5, 13, 18, 25, 35, 50, 75, 100, 130, 160, 200]; noisy = lambda v: np.column_stack([X(tt), Yv(np.interp(tt, K, v) + gaussian_filter1d(r.normal(size=260), 1.2) * .012)]); A1 = noisy([2.17, 2.02, 1.91, 1.82, 1.735, 1.655, 1.575, 1.53, 1.495, 1.472, 1.447]); A2 = noisy([2.13, 1.96, 1.85, 1.77, 1.70, 1.64, 1.57, 1.53, 1.495, 1.472, 1.447]); k = ValueTracker(2.); put = lambda P, i, col: glow_dot(A(*P[int(i)]), .10, col)
        lines = redraw(lambda: VGroup(polyline(A1[:int(k.get_value()) + 1], INK, 6), polyline(A2[:int(k.get_value()) + 1], GOLD, 4.5), put(A1, k.get_value(), INK), put(A2, k.get_value(), GOLD))); l1, l2 = typed(["normaliser"], X(80), Yv(1.93), 34, 0, INK)[0], typed(["S-shaped curve"], X(80), Yv(1.83), 34, 0, GOLD)[0]
        self.add(lines); self.play(FadeIn(l1), FadeIn(l2), run_time=.25); self.play(k.animate(rate_func=lambda a: a ** 1.35).set_value(259), rv.v["curve"].animate(rate_func=lambda a: float(ease(.38, .5, a) * (1 - ease(.7, .85, a)))).set_value(.5), run_time=T["a4"] - self.renderer.time)
        lines.clear_updaters(); go = ValueTracker(0.); run = redraw(lambda: put(A2, go.get_value() % 259, INK)); note = label("something keeps the size in check", C, -3.35, 30, INK); self.add(run); self.play(FadeIn(note, run_time=.35), FadeOut(c, run_time=.3), go.animate(rate_func=linear).set_value(250), run_time=T["a5"] - .1 - self.renderer.time)
        go.set_value(0); self.play(rv.v["curve"].animate(rate_func=lambda a: smooth(min(1, a * 3))).set_value(0), FadeOut(note, run_time=.3), FadeIn(c, run_time=.4), go.animate(rate_func=linear).set_value(250), run_time=END - .45 - self.renderer.time); everything_out(self, t=.3); self.until(END - .05); print("animations:", self.renderer.num_plays)
