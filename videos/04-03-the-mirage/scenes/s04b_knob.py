"""4.3, scene 4b: p to the power L, a knob for L, and real networks landing on the curve."""
import collections, json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
from scipy.interpolate import PchipInterpolator
import read_digits as R

T = dict(d1=0.6, d2=9.8, e1=13.4, e2=16.0, e3=17.5, e4=18.8, e5=20.2, e6=21.9, f1=28.6, f2=38.3, f3=41.4,
         f4=49.0, g1=55.0, g2=64.4)
END = 74.0
MUSIC = [(0, .5), (10, .6), (13, .4), (16, .6), (21, 1), (27, .5), (38, .2), (39, .9), (41, .4), (55, .4), (64, .5), (68, .9), (74, .9)]

NETS = json.loads((HERE.parent / "data/read_digits.json").read_text())["models"]
by = collections.defaultdict(list)
for r in NETS: by[r["params"]].append(r)
PARAMS = sorted(by); DIGIT = np.array([np.mean([r["digit"] for r in by[p]]) for p in PARAMS])
STAR = next(r for r in NETS if r["channels"] == 4 and r["seed"] == 4)          # reads 90.0% of digits
X0, X1, Y0, Y1 = -4.75, 3.05, -1.95, 2.65
lx = np.log(PARAMS); XS = X0 + .3 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - .6)
yv = lambda v: Y0 + v * (Y1 - Y0)
P0 = .6; xp = lambda p: X0 + (p - P0) / (1 - P0) * (X1 - X0)                    # second x-axis: chance per digit
# a smooth trend through the averages, for the curve without points
FIT = np.polynomial.Polynomial.fit(lx, np.log(DIGIT / (1 - DIGIT)), 3)
STOPS = [1, 5, 10, 20, 50]; angle = lambda L: np.radians(225 - 270 * np.log(L) / np.log(50))


class Knob(TimedScene):
    def construct(self):
        # ---- p, L times over
        n = 10; xs = [(k - 4.5) * 1.12 for k in range(n)]
        ps = VGroup(*[VGroup(RoundedRectangle(width=.74, height=.84, corner_radius=.1, stroke_color=GOLD, stroke_width=2), MathTex("p", color=INK).scale(1.15)).move_to([x, .45, 0]) for x in xs])
        tm = VGroup(*[MathTex(r"\times", color=DIM).scale(.75).move_to([(a + b) / 2, .45, 0]) for a, b in zip(xs, xs[1:])])
        cap = words("p: the chance of getting one digit right", 25, INK).move_to([0, 1.75, 0])
        self.until(T["d1"]); self.play(FadeIn(ps[0], scale=.8), FadeIn(cap), run_time=.8)
        br = Brace(VGroup(ps[0], ps[-1]), DOWN, color=DIM); lab = words("L digits", 25, INK).next_to(br, DOWN, buff=.15)
        self.until(T["d1"] + 2.7)
        self.play(LaggedStart(*[AnimationGroup(FadeIn(t), FadeIn(p, shift=LEFT * .3)) for t, p in zip(tm, ps[1:])], lag_ratio=.16), run_time=1.8)
        self.play(GrowFromCenter(br), FadeIn(lab), run_time=.7)
        big = MathTex("p", "^{L}", color=INK).scale(4.2).move_to([0, -.2, 0]); big[1].set_color(GOLD)
        sub = words("the chance of a perfect answer", 25, INK).move_to([0, -2.1, 0])
        self.until(T["d1"] + 6.0)
        self.play(*[ReplacementTransform(p[1], big[0].copy() if k else big[0]) for k, p in enumerate(ps)], *[FadeOut(p[0]) for p in ps],
                  FadeOut(tm), FadeOut(br), FadeOut(cap), ReplacementTransform(lab, big[1]), run_time=1.5)
        self.remove(*[m for m in self.mobjects if m not in (big[0], big[1])]); self.add(big); self.play(FadeIn(sub), run_time=.5)
        self.until(T["d2"]); self.play(big[1].animate.scale(1.45, about_edge=DL), run_time=.45); self.play(big[1].animate.scale(1 / 1.45, about_edge=DL), run_time=.45)

        # ---- the plot and the knob
        L = ValueTracker(1); K = np.array([5.25, .45, 0])
        heat = lambda: interpolate_color(ManimColor(INK), ManimColor(GOLD), float(np.clip(np.log(L.get_value()) / np.log(5), 0, 1)))
        rul = ruler(INK, "Perfect answers (%)", X0 - .12, Y0, Y1)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.5); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], stroke_width=1, color=FAINT) for k in range(1, 6)])
        ax1 = VGroup(words("bigger networks", 21, DIM).move_to([X1 - .7, Y0 - .32, 0], aligned_edge=RIGHT), Arrow([X1 - .55, Y0 - .32, 0], [X1, Y0 - .32, 0], buff=0, color=DIM, stroke_width=2.5, tip_length=.13))
        view = ValueTracker(-1)                      # -1: smooth trend against network size. 0: through every point. 1: x is chance per digit
        def curve():
            c = VMobject(stroke_color=heat(), stroke_width=4.8); l = L.get_value()
            if view.get_value() < 0:
                x = np.linspace(XS[0], XS[-1], 160); q = lx[0] + (x - XS[0]) / (XS[-1] - XS[0]) * (lx[-1] - lx[0]); v = (1 / (1 + np.exp(-FIT(q)))) ** l
            elif view.get_value() < .5:
                u = np.linspace(0, 11, 150); x = PchipInterpolator(np.arange(12), XS)(u); v = PchipInterpolator(np.arange(12), DIGIT)(u) ** l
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
        for s in STOPS: a = angle(s); body.add(words(f"{s}", 18, DIM).move_to(K + 1.36 * np.array([np.cos(a), np.sin(a), 0])))
        body.add(words("digits in the answer, L", 20, DIM).move_to([K[0], K[1] - 1.72, 0])); knob = always_redraw(dial)
        self.until(11.7)
        self.play(FadeOut(sub), big.animate.scale(.36).move_to([K[0], 2.85, 0]), FadeIn(rul, shift=RIGHT * .4), FadeIn(grid), Create(base), FadeIn(ax1), FadeIn(body), run_time=1.0)
        self.play(Create(c0 := curve()), FadeIn(knob), run_time=1.1); self.remove(c0); self.add(area, line, knob)
        trails = VGroup()
        for key, l in zip(("e2", "e3", "e4", "e5"), STOPS[1:]):
            self.until(T[key] - .1); t = curve().set_stroke(width=1.6, opacity=.3); trails.add(t); self.add(t, line)
            self.play(L.animate.set_value(l), run_time=.9)
        # "just more things to go right": run the knob back and forth once
        self.until(T["e6"] + 1.9); self.play(L.animate.set_value(1), run_time=1.4); self.play(L.animate.set_value(50), run_time=1.6)

        # ---- real networks land on the formula
        self.until(T["f1"] - .7)
        gone = [area, line, trails, ax1]
        for o in (area, line): o.clear_updaters()
        self.play(*[FadeOut(o) for o in gone], L.animate.set_value(10), run_time=.7); view.set_value(1)
        ax2 = VGroup(*[words(f"{p}%", 18, DIM).move_to([xp(p / 100) + (.3 if p == 60 else 0), Y0 - .25, 0]) for p in (60, 70, 80, 90, 100)], words("single digits read correctly", 21, DIM).move_to([(X0 + X1) / 2, Y0 - .66, 0]))
        area, line = under(), curve(); line.set_stroke(width=3, opacity=.75)
        self.play(FadeIn(ax2), Create(line), FadeIn(area), run_time=.9)
        inside = [r for r in NETS if r["digit"] > P0 and r is not STAR]
        dots = VGroup(*[Dot([xp(r["digit"]), yv(r["exact"]["10"]), 0], .058, color=INK, fill_opacity=.9) for r in sorted(inside, key=lambda r: r["digit"])])
        note = words(f"{len(inside) + 1} networks. {len(NETS) - len(inside) - 1} more read under 60% of digits and are off the chart.", 17, DIM).move_to([X0, Y0 - 1.08, 0], aligned_edge=LEFT)
        self.play(LaggedStart(*[FadeIn(d, scale=3) for d in dots], lag_ratio=.04), FadeIn(note), run_time=1.5)
        p, want = STAR["digit"], STAR["digit"] ** 10
        v = DashedLine([xp(p), Y0, 0], [xp(p), yv(want), 0], color=GOLD, stroke_width=2.5, dash_length=.09); h = DashedLine([xp(p), yv(want), 0], [X0, yv(want), 0], color=GOLD, stroke_width=2.5, dash_length=.09)
        tp = words("90%", 24, GOLD, "SEMIBOLD").move_to([xp(p), Y0 - .25, 0]); tw = words("formula: 35.0%", 24, GOLD, "SEMIBOLD").move_to([X0 + .2, yv(want) + .24, 0], aligned_edge=LEFT)
        self.until(T["f1"] + 3.0); self.play(dots.animate.set_opacity(.35), FadeOut(ax2[3]), FadeIn(tp), run_time=.4); self.play(Create(v), run_time=.8)
        self.until(T["f1"] + 6.2); self.play(Create(h), run_time=.9); self.play(FadeIn(tw), run_time=.4)
        star = glow_dot([xp(p), yv(STAR["exact"]["10"]), 0], .085, "#FFFFFF"); ring = Circle(.1, color=GOLD, stroke_width=4).move_to(star)
        tm2 = words("measured: 34.7%", 24, INK, "SEMIBOLD").move_to([X0 + .2, yv(want) - .27, 0], aligned_edge=LEFT)
        self.until(T["f2"] + .9); self.play(FadeIn(star, scale=2.5), ring.animate.scale(6).set_stroke(opacity=0), FadeIn(tm2), run_time=.9); self.remove(ring)

        # ---- why it fits: scattered mistakes, not clusters
        self.until(T["f3"]); plot = Group(*[o for o in self.mobjects if o is not knob]); knob.clear_updaters()
        self.play(FadeOut(plot), FadeOut(knob), run_time=.7)
        ans = np.load(HERE.parent / "data/answers_4_s4.npy"); lab_ = R.load("t10k-labels-idx1-ubyte.gz", 8); img = R.load("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28)
        idx = next(i for s in range(9999) for i in [np.random.default_rng(s).permutation(10000)[:40]] if (ans[i] != lab_[i]).sum() == 4 and np.diff(np.flatnonzero(ans[i] != lab_[i])).min() > 4)
        cell = lambda k, y: np.array([(k % 20 - 9.5) * .58, y - .68 * (k // 20), 0]); bad = ans[idx] != lab_[idx]
        A = VGroup(*[ink_shape(img[i], .55, WRONG if b else INK).move_to(cell(k, 1.75)) for k, (i, b) in enumerate(zip(idx, bad))])
        ta = words("our networks: separate images, scattered mistakes", 24, INK).move_to([-5.8, 2.6, 0], aligned_edge=LEFT)
        self.play(FadeIn(ta), LaggedStart(*[FadeIn(a) for a in A], lag_ratio=.03), run_time=1.6)
        self.until(T["f3"] + 4.6); self.play(LaggedStart(*[Indicate(A[k], 1.6, WRONG) for k in np.flatnonzero(bad)], lag_ratio=.35), run_time=1.9)
        clump = {24, 25, 26, 27}
        B = VGroup(*[RoundedRectangle(width=.44, height=.46, corner_radius=.08, stroke_width=0, fill_color=WRONG if k in clump else INK, fill_opacity=.95 if k in clump else .30).move_to(cell(k, -1.25)) for k in range(40)])
        tb = words("a language model: one slip leads to the next", 24, INK).move_to([-5.8, -.4, 0], aligned_edge=LEFT); ill = words("illustration", 18, DIM).move_to([5.8, -.4, 0], aligned_edge=RIGHT)
        self.until(T["f4"]); self.play(FadeIn(tb), FadeIn(ill), LaggedStart(*[FadeIn(b, scale=.6) for b in B], lag_ratio=.03), run_time=1.7)
        self.until(T["f4"] + 2.2); self.play(LaggedStart(*[Indicate(B[k], 1.35, WRONG) for k in sorted(clump)], lag_ratio=.2), run_time=1.3)

        # ---- the score is honest; the conclusion isn't
        self.until(T["g1"] - .7); self.play(*[FadeOut(o) for o in (A, ta, B, tb, ill)], run_time=.6)
        view.set_value(0); L.set_value(50)
        r50, r1 = ruler(GOLD, "All fifty digits right (%)", X0 - .12, Y0, Y1), ruler(INK, "Digits read correctly (%)", X0 - .12, Y0, Y1); base.set_opacity(1); grid.set_opacity(1); ax1.set_opacity(1)
        shift = RIGHT * 1.3; mid = VGroup(); area, line = always_redraw(lambda: under().shift(shift)), always_redraw(lambda: curve().shift(shift))
        pts = VGroup(*[glow_dot([XS[i], 0, 0], .062, GOLD).add_updater(lambda d, i=i: d.move_to(np.array([XS[i], yv(DIGIT[i] ** L.get_value()), 0]) + shift).set_fill(color=heat())) for i in range(12)])
        self.play(FadeIn(r50.shift(shift)), FadeIn(base.shift(shift)), FadeIn(grid.shift(shift)), FadeIn(ax1.shift(shift)), FadeIn(area), FadeIn(line), FadeIn(pts), run_time=.8)
        lowb = Brace(Line([XS[0], Y0, 0], [XS[2], Y0, 0]).shift(shift), UP, color=WRONG, buff=.3); lowt = words("useless for this job", 23, WRONG, "SEMIBOLD").next_to(lowb, UP, buff=.12).align_to(lowb, LEFT)
        self.until(T["g1"] + 4.4); self.play(GrowFromCenter(lowb), FadeIn(lowt), run_time=.7)
        hi = words("useful", 23, GOLD, "SEMIBOLD").move_to(np.array([XS[9], yv(DIGIT[9] ** 50) + .55, 0]) + shift)
        self.until(T["g1"] + 7.1); self.play(FadeIn(hi, shift=UP * .15), LaggedStart(*[Indicate(p, 1.5, GOLD) for p in pts[6:]], lag_ratio=.1), run_time=1.1)
        self.until(T["g2"] + 1.3); ghost = curve().shift(shift).set_stroke(GOLD, 2, .3)
        self.play(FadeOut(lowb), FadeOut(lowt), FadeOut(hi), FadeOut(r50, shift=LEFT * .5), run_time=.6); self.add(ghost, area, line, pts)
        self.play(FadeIn(r1.shift(shift), shift=RIGHT * .5), run_time=.5)
        self.play(L.animate(rate_func=smooth).set_value(1), run_time=2.8)
        self.until(END - .6)
        for o in (area, line, *pts): o.clear_updaters()
        self.play(*[FadeOut(o) for o in self.mobjects], run_time=.6); print("animations:", self.renderer.num_plays)
