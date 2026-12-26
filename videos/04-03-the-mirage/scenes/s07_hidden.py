"""4.3, scene 7: an average can hide a jump. Curves come from data/trace.json and Du et al. 2024, Fig. 4."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.5, a2=6.0, a3=14.9, b1=25.4, b2=34.6, b3=43.6, b4=56.9, b5=61.1, c1=66.6, c2=72.8, c3=86.4)
END = 98.7

MUSIC = [(0, .4), (6, .3), (15, .5), (24, .3), (26, .8), (35, .4), (45, .4), (56, .7), (57, 1), (61, .6), (67, .7), (73, .3), (80, .5), (88, .6), (97, .4)]
LOG = json.loads((HERE.parent / "data/trace.json").read_text())["runs"][0]["log"]
SEEDS = json.loads((HERE.parent / "data/trace_seeds.json").read_text())["logs"]["64"]
STEP = np.array([e["step"] for e in LOG]); PROB = np.array([e["prob"] for e in LOG]); EXACT = np.array([e["exact"] for e in LOG]); MEAN = PROB.mean(1)
SHADE = ["#F5F5F5", "#D5D9E2", "#B4BAC8", WRONG, "#949CAF"]; PLACE = ("ten-thousands", "thousands", "hundreds", "tens", "units")


class Hidden(TimedScene):
    def construct(self):
        # ---- can a ruler hide a cliff?
        u = np.linspace(0, 1, 120); jump = 1 / (1 + np.exp(-(u - .62) * 34)); calm = .12 + .74 * (1 - np.exp(-u * 3.2)); P = lambda v, c, w=5.0, h=2.9: np.column_stack([c[0] + (u - .5) * w, c[1] + (v - .5) * h])
        def frame(c, w=5.0, h=2.9): return VGroup(Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] + w / 2, c[1] - h / 2, 0], color=DIM, stroke_width=1.6), Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] - w / 2, c[1] + h / 2, 0], color=DIM, stroke_width=1.6))
        L, R_ = np.array([-3.4, .2]), np.array([3.4, .2]); ill = illustration(); m = ValueTracker(0); mix_ = lambda a, b: a + (b - a) * m.get_value()
        self.until(.2); self.play(Create(frame(L)), FadeIn(ill), run_time=.5); inv = always_redraw(lambda: polyline(P(mix_(calm, jump), L), interpolate_color(ManimColor(INK), ManimColor(GOLD), m.get_value()), 5)); self.play(FadeIn(inv), run_time=.3)
        self.until(T["a1"] + 1.4); t1 = label("invent a jump", L[0], -1.95, 28, GOLD); self.play(m.animate.set_value(1), FadeIn(t1), run_time=1.0); inv.clear_updaters()
        self.until(T["a1"] + 2.9); n = ValueTracker(0); hid = always_redraw(lambda: polyline(P(jump + (calm - jump) * n.get_value(), R_), interpolate_color(ManimColor(GOLD), ManimColor(INK), n.get_value()), 5)); t2 = label("hide one?", R_[0], -1.95, 28)
        self.play(Create(frame(R_)), FadeIn(hid), run_time=.45); g = DashedVMobject(polyline(P(jump, R_), GOLD, 2.5, stroke_opacity=.45), num_dashes=44); self.add(g, hid); self.play(n.animate.set_value(1), FadeIn(t2), run_time=1.1); hid.clear_updaters()

        # ---- a tiny model that adds
        self.until(T["a2"] - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.45)
        def tile(ch, x, y, s=1.0, col=INK): return VGroup(RoundedRectangle(width=.95 * s, height=1.15 * s, corner_radius=.12 * s, stroke_color=DIM, stroke_width=2, fill_color=FAINT, fill_opacity=.5), words(ch, 48 * s, col, "SEMIBOLD")).move_to([x, y, 0])
        q = words("4738 + 2586 =", 50, INK, "SEMIBOLD").move_to([-2.75, .3, 0]); ans = VGroup(*[tile(c, 1.0 + 1.1 * k, .3) for k, c in enumerate("07324")]); cap = words("a tiny model, learning to add", 24, DIM).move_to([0, -1.2, 0])
        self.play(FadeIn(q, shift=UP * .1), FadeIn(cap), run_time=.6); self.play(LaggedStart(*[FadeIn(a, shift=UP * .2) for a in ans], lag_ratio=.2), run_time=1.1)
        X0, X1, Y0, Y1 = -4.7, 5.0, -2.5, 1.75; px = lambda s: X0 + .1 + np.asarray(s) / 2500 * (X1 - X0 - .3); py = lambda v: Y0 + np.asarray(v) * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, py(k / 5), 0], [X1, py(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)]); ticks = VGroup(*[words(f"{s:,}", 18, DIM).move_to([px(s), Y0 - .28, 0]) for s in (500, 1000, 1500, 2000, 2500)]); xl = words("training steps", 20, DIM).move_to([px(2500) + .15, Y0 - .63, 0], aligned_edge=RIGHT)
        rul = ruler(INK, "Average chance given to the correct digit (%)", X0 - .12, Y0, Y1); tiny = VGroup(q.copy().scale(.44), *[a.copy().scale(.52) for a in ans]); tiny[0].move_to([1.35, 3.25, 0]); [tiny[k + 1].move_to([2.95 + .56 * k, 3.25, 0]) for k in range(5)]
        note = words("tiny models, over training time: a demonstration, not evidence about large models", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.until(T["a2"] + 4.6); self.play(ReplacementTransform(q, tiny[0]), *[ReplacementTransform(a, b) for a, b in zip(ans, tiny[1:])], FadeOut(cap), FadeIn(rul, shift=RIGHT * .4), Create(base), FadeIn(grid), FadeIn(ticks), FadeIn(xl), FadeIn(note), run_time=1.1); ans = VGroup(*tiny[1:])
        now = ValueTracker(1); fine = np.linspace(0, 2500, 501)
        def grow(v, col, w=5, op=1): 
            y = np.interp(fine, STEP, v)
            def draw():
                k = np.append(fine[fine < now.get_value()], now.get_value()); return polyline(np.column_stack([px(k), py(np.interp(k, fine, y))]), col, w, stroke_opacity=op)
            return always_redraw(draw)
        def tip(v, col): return always_redraw(lambda: glow_dot([px(now.get_value()), py(np.interp(now.get_value(), STEP, v)), 0], .085, col))
        avg, at = grow(MEAN, INK), tip(MEAN, INK); self.add(avg, at); self.play(now.animate.set_value(560), run_time=2.0, rate_func=linear)
        self.until(T["a3"]); self.play(now.animate.set_value(1400), run_time=3.0, rate_func=linear)
        gold, gt = grow(EXACT, GOLD), tip(EXACT, GOLD); gl = words("whole answers right: 10%", 23, GOLD, "SEMIBOLD").move_to([px(1400) + .3, py(.10) + .0, 0], aligned_edge=LEFT)
        hold = now.get_value(); self.until(T["a3"] + 3.7); now.set_value(1); s_avg, s_at = avg, at
        for o in (avg, at): o.suspend_updating()
        self.add(gold, gt); self.play(now.animate.set_value(hold), run_time=2.0, rate_func=linear); self.play(FadeIn(gl), run_time=.4)
        for o in (avg, at): o.resume_updating()

        # ---- split the average, as a prism splits light
        self.until(T["b1"] - .2); k0 = STEP <= 1400; still = lambda v, c, w=4: polyline(np.column_stack([px(STEP[k0]), py(v[k0])]), c, w); five = VGroup(*[still(MEAN, INK) for _ in range(5)]); self.add(five); flash = Circle(.1, color=INK, stroke_width=5).move_to(at)
        for o in (gold, gt): o.suspend_updating()
        self.remove(avg, at); new = ruler(INK, "Chance given to each correct digit (%)", X0 - .12, Y0, Y1)
        self.play(*[five[i].animate(path_arc=0).become(still(PROB[:, i], SHADE[i])) for i in range(5)], VGroup(gold, gt, gl).animate.set_opacity(0), FadeTransform(rul, new), flash.animate.scale(9).set_stroke(opacity=0), run_time=1.9)
        self.remove(gold, gt, gl, flash)
        def lit(i, col, op): return ans[i][0].animate.set_fill(col, op).set_stroke(col, 2.5)
        def focus(i, t, col): self.until(t); self.play(*[five[j].animate.set_stroke(opacity=1 if j == i else .22, width=6 if j == i else 3) for j in range(5)], lit(i, col, .30), run_time=.5)
        focus(0, T["b1"] + 2.6, INK); focus(4, T["b1"] + 4.0, INK); focus(3, T["b1"] + 5.4, WRONG); tl = words("tens digit: 10%", 25, WRONG, "SEMIBOLD").move_to([px(1400) + .3, py(.10), 0], aligned_edge=LEFT); self.play(FadeIn(tl), run_time=.4)

        # ---- ten guesses
        self.until(T["b2"] - .25); plot = VGroup(base, grid, ticks, xl, new, five, tl, note); self.play(plot.animate.set_opacity(.0), *[a.animate.set_opacity(0) for a in (tiny[0], *ans)], run_time=.5); plot_items = plot; self.remove(plot, tiny)
        cards = VGroup()
        for k in range(10):
            c = np.array([(k % 5 - 2) * 2.55, .95 - 1.75 * (k // 5), 0]); s = f"073{k}4"; ch = VGroup(*[words(x, 41, INK, "SEMIBOLD").move_to(c + [(j - 2) * .37, 0, 0]) for j, x in enumerate(s)]); ch[3].set_color(WRONG)
            cards.add(VGroup(RoundedRectangle(width=2.25, height=1.25, corner_radius=.16, stroke_color=DIM, stroke_width=2, fill_color=FAINT, fill_opacity=.4).move_to(c), ch))
        self.play(LaggedStart(*[FadeIn(c, scale=.8) for c in cards], lag_ratio=.1), run_time=1.5)
        self.until(T["b2"] + 2.6); scan = SurroundingRectangle(cards[7], color=INK, stroke_width=4, buff=.06, corner_radius=.18); self.play(FadeIn(scan), run_time=.2)
        for k in (3, 9, 0, 5, 8, 2): self.play(scan.animate.move_to(cards[k]), run_time=.22)
        one = words("one guess in ten is right", 30, GOLD, "SEMIBOLD").move_to([0, -2.6, 0]); self.until(T["b2"] + 4.9); self.play(cards[2][0].animate.set_stroke(GOLD, 4).set_fill(GOLD, .16), cards[2][1].animate.set_color(GOLD), FadeOut(scan), *[cards[k].animate.set_opacity(.28) for k in range(10) if k != 2], FadeIn(one), run_time=.7)

        # ---- the flat stretch, and then the whole answer climbs
        self.until(T["b3"] - .45); self.play(FadeOut(cards), FadeOut(one), run_time=.4)
        q2 = words("4738 + 2586 =", 22, INK, "SEMIBOLD").move_to([1.35, 3.25, 0]); ans = VGroup(*[tile(c, 2.95 + .56 * k, 3.25, .52, WRONG if k == 3 else INK) for k, c in enumerate("07324")]); new = ruler(INK, "Chance given to each correct digit (%)", X0 - .12, Y0, Y1)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, py(k / 5), 0], [X1, py(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)]); ticks = VGroup(*[words(f"{s:,}", 18, DIM).move_to([px(s), Y0 - .28, 0]) for s in (500, 1000, 1500, 2000, 2500)]); xl = words("training steps", 20, DIM).move_to([px(2500) + .15, Y0 - .63, 0], aligned_edge=RIGHT); note = words("tiny models, over training time: a demonstration, not evidence about large models", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.play(*[FadeIn(o) for o in (q2, ans, new, base, grid, ticks, xl, note)], run_time=.5); now.set_value(1); four = [grow(PROB[:, i], SHADE[i], 2.6, .4) for i in (0, 1, 2, 4)]; tens, tt = grow(PROB[:, 3], WRONG, 6), tip(PROB[:, 3], WRONG); self.add(*four, tens, tt)
        self.until(T["b3"] + 1.0); self.play(now.animate.set_value(1480), run_time=self.span(T["b3"] + 1.0, 6.5), rate_func=linear)
        br = BraceBetweenPoints([px(0), py(.13), 0], [px(1480), py(.13), 0], UP, color=WRONG, sharpness=1.4); bt = words("flat for 1,500 steps", 27, WRONG, "SEMIBOLD").next_to(br, UP, buff=.14); bt = VGroup(BackgroundRectangle(bt, color=BG, fill_opacity=.85, buff=.08), bt)
        self.until(T["b3"] + 8.0); self.play(GrowFromCenter(br), FadeIn(bt), run_time=.8)
        self.until(T["b4"] - .2); gold, gt = grow(EXACT, GOLD, 6), tip(EXACT, GOLD); self.play(FadeOut(br), FadeOut(bt), FadeIn(gold), FadeIn(gt), run_time=.4); self.play(now.animate.set_value(2500), run_time=3.0, rate_func=linear)
        e1 = words("whole answers", 24, GOLD, "SEMIBOLD").move_to([px(1950), py(.70), 0], aligned_edge=RIGHT); e2 = words("tens digit", 24, WRONG, "SEMIBOLD").move_to([px(2110), py(.30), 0], aligned_edge=LEFT); self.play(FadeIn(e1), FadeIn(e2), run_time=.4)

        # ---- six more
        self.until(T["b5"] - .5)
        for o in (*four, tens, tt, gold, gt): o.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=.45); grid6 = VGroup(); red = VGroup()
        for k in range(6):
            c = np.array([(k % 3 - 1) * 4.3, 1.45 - 2.9 * (k // 3)]); st = np.array([e["step"] for e in SEEDS]); pr = np.array([e["prob"][k] for e in SEEDS]); w, h = 3.6, 2.0; f = lambda i: polyline(np.column_stack([c[0] - w / 2 + st / st[-1] * w, c[1] - h / 2 + pr[:, i] * h]), SHADE[i], 5 if i == 3 else 2.4, stroke_opacity=1 if i == 3 else .45)
            grid6.add(VGroup(frame(c, w, h), *[f(i) for i in (0, 1, 2, 4)])); red.add(f(3))
        lab = words("tens digit, in six new models", 24, WRONG, "SEMIBOLD").move_to([0, -3.35, 0]); self.play(LaggedStart(*[FadeIn(g_) for g_ in grid6], lag_ratio=.12), run_time=.9); self.play(LaggedStart(*[Create(r) for r in red], lag_ratio=.1), FadeIn(lab), run_time=1.8, rate_func=linear)

        # ---- both directions
        self.until(T["c1"] - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.45); a = polyline(P(calm, L), INK, 5); b = polyline(P(jump, R_), GOLD, 5); h1 = label("a harsh ruler", L[0], 2.2, 28, GOLD); h2 = label("an average", R_[0], 2.2, 28); i2 = illustration()
        self.play(FadeIn(frame(L)), FadeIn(frame(R_)), FadeIn(a), FadeIn(b), FadeIn(h1), FadeIn(h2), FadeIn(i2), run_time=.5); s1 = label("creates a jump", L[0], -1.95, 26, GOLD, "MEDIUM"); s2 = label("hides a jump", R_[0], -1.95, 26, INK, "MEDIUM")
        self.add(polyline(P(calm, L), INK, 2, stroke_opacity=.3), polyline(P(jump, R_), GOLD, 2, stroke_opacity=.35)); self.until(T["c1"] + .8); self.play(Transform(a, polyline(P(jump, L), GOLD, 5)), FadeIn(s1), run_time=1.2); self.until(T["c1"] + 3.3); self.play(Transform(b, polyline(P(calm, R_), INK, 5)), FadeIn(s2), run_time=1.2)

        # ---- from a toy to thirty language models
        self.until(T["c2"] - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.45)
        toy = sunflower(7, .05, .024).move_to([-4.6, .5, 0]); giant = sunflower(1500, .064, .023, GOLD).move_to([2.7, .3, 0]); tn = words("our toy", 24, INK).move_to([-4.6, -.2, 0]); gn = words("GPT-3", 24, GOLD, "SEMIBOLD").move_to([2.7, -2.65, 0]); i3 = words("not to scale", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT)
        self.play(FadeIn(toy), FadeIn(tn), FadeIn(i3), run_time=.5); self.until(T["c2"] + 1.6); self.play(FadeIn(giant, scale=.7), FadeIn(gn), run_time=1.0)
        self.until(T["c2"] + 4.1); self.play(FadeOut(VGroup(toy, tn, giant, gn, i3)), run_time=.45); rng = np.random.default_rng(3); fam = VGroup()
        for k in range(33): n_ = [60, 130, 260][k % 3 if k % 11 else 2]; fam.add(sunflower(n_, .031, .0135, [INK, "#C39BFF", "#5FC8BE"][k // 11]).move_to([(k % 11 - 5) * 1.17, 1.75 - 1.65 * (k // 11), 0]))
        ft = words("30+ language models, each saved many times during training", 25, INK).move_to([0, -2.95, 0]); s5 = cite("Du et al. 2024 · Tsinghua University, Zhipu AI")
        self.until(T["c2"] + 5.2); self.play(LaggedStart(*[FadeIn(f_, scale=.4) for f_ in fam], lag_ratio=.05), FadeIn(s5), run_time=3.2); self.until(T["c2"] + 9.6); self.play(FadeIn(ft), run_time=.6)

        # ---- scores against training loss
        self.until(T["c3"] - .45); self.play(FadeOut(VGroup(fam, ft)), run_time=.4); D = FIG["du_fig4_mmlu"]; rngs = [(20, 70), (.2, .6), (1.0, .4)]; tags = ("Exam accuracy", "Chance given to the answer", "Brier score (lower is better)")
        def panel(k, c, w, h, r):
            lo, hi = rngs[k]; X = lambda l: c[0] + w / 2 - (l - 1.72) / 1.08 * w; Y = lambda v: c[1] - h / 2 + (v - lo) / (hi - lo) * h
            pts = D[k]["points"]; flat, up = VMobject(stroke_width=0, fill_color=DIM, fill_opacity=.85), VMobject(stroke_width=0, fill_color=GOLD if k == 0 else INK, fill_opacity=.9)
            for l, v, _ in pts: (up if l < 2.2 else flat).append_points(Circle(r).shift([X(l), Y(v), 0]).points)
            ch = DashedLine([c[0] - w / 2, Y(D[k]["chance"]), 0], [c[0] + w / 2, Y(D[k]["chance"]), 0], color=INK, stroke_width=1.6, dash_length=.08, stroke_opacity=.6); th = DashedLine([X(2.2), c[1] - h / 2, 0], [X(2.2), c[1] + h / 2, 0], color=WRONG, stroke_width=2.5, dash_length=.1)
            t = label(tags[k], c[0], c[1] + h / 2 + .32, 21 if w < 5 else 26, GOLD if k == 0 else INK); return VGroup(frame(c, w, h), t, ch, flat, th, up), X, Y
        big, X, Y = panel(0, np.array([0, .15]), 9.6, 4.7, .055); cl = words("chance", 20, INK).move_to([X(1.8), Y(25) - .24, 0]); xl = words("training loss, falling", 21, DIM).move_to([4.8, -2.55, 0], aligned_edge=RIGHT); s6 = cite("Du et al. 2024, Fig. 4 · MMLU"); self.remove(s5)
        self.play(FadeIn(big[0]), FadeIn(big[1]), FadeIn(big[2]), FadeIn(cl), FadeIn(xl), FadeIn(s6), run_time=.5); self.play(FadeIn(big[3]), run_time=.9); self.until(T["c3"] + 3.6); self.play(Create(big[4]), run_time=.5); self.until(T["c3"] + 5.3); self.play(FadeIn(big[5], shift=UP * .3), run_time=.8)
        W, H = 3.75, 3.1; trio = [panel(k, np.array([(k - 1) * 4.55, .2]), W, H, .034)[0] for k in range(3)]; self.until(T["c3"] + 6.9); self.play(ReplacementTransform(big, trio[0]), FadeOut(cl), xl.animate.move_to([(1) * 4.55 + W / 2, -1.7, 0], aligned_edge=RIGHT), run_time=.9); self.play(LaggedStart(FadeIn(trio[1], shift=LEFT * .4), FadeIn(trio[2], shift=LEFT * .4), lag_ratio=.4), run_time=1.0)
        fl = words("still flat, then a climb", 28, WRONG, "SEMIBOLD").move_to([0, -2.55, 0]); self.until(T["c3"] + 9.4); self.play(FadeIn(fl), *[Create(RoundedRectangle(width=W * .53, height=.62, corner_radius=.08, color=WRONG, stroke_width=3).move_to([(k - 1) * 4.55 - W * .215, .2 - H / 2 + H * (.11, .125, .39)[k], 0])) for k in range(3)], run_time=.8)
        self.until(END - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.5); print("animations:", self.renderer.num_plays)
