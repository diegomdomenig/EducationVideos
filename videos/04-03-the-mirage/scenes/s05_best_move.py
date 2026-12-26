"""4.3, scene 5: the paper's evidence, and an ability made to order."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.6, a2=6.1, b1=14.6, c1=25.8, c2=34.6, c3=43.6)
END = 46.1

import read_digits as R
MUSIC = [(0, .4), (8, .8), (13, .5), (26, .6), (36, .4), (39, 1), (45, .8)]
NETS = json.loads((HERE.parent / "data/read_digits.json").read_text())["models"]


class BestMove(TimedScene):
    def construct(self):
        # ---- GPT-3's sums under two rulers
        d = FIG["mirage_fig3_addition"]; X0, X1, Y0, Y1 = -4.4, 5.0, -2.2, 2.35
        lx = np.log10(d["params"]); xs = X0 + .6 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - 1.3); acc = np.array(d["accuracy"]); ed = 1 - np.array(d["edits"]) / 6; yv = lambda v: Y0 + v * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)])
        names = VGroup(*[words(s, 20, DIM).move_to([x, Y0 - .33, 0]) for x, s in zip(xs, ("350M", "1.3B", "6.7B", "175B"))]); xl = words("parameters", 20, DIM).move_to([(X0 + X1) / 2, Y0 - .72, 0])
        r1 = ruler(GOLD, "Whole answers right (%)", X0 - .12, Y0, Y1); r2 = ruler(INK, "Tokens wrong (fewer is better)", X0 - .12, Y0, Y1, marks=("6", "5", "4", "3", "2", "1", "0"))
        sumt = words("4,821 + 3,597 = ?", 27, INK, "SEMIBOLD").move_to([X1, Y1 + .52, 0], aligned_edge=RIGHT); src = cite("Schaeffer et al. 2023, Fig. 3 · four-digit addition")
        m = ValueTracker(0); tint = lambda: interpolate_color(ManimColor(GOLD), ManimColor(INK), m.get_value()); val = lambda: acc + (ed - acc) * m.get_value()
        self.until(.2); self.play(FadeIn(r1, shift=RIGHT * .4), Create(base), FadeIn(grid), FadeIn(names), FadeIn(xl), FadeIn(src), run_time=1.0)
        line = always_redraw(lambda: polyline(list(zip(xs, yv(val()))), tint(), 5)); dots = VGroup(*[glow_dot([x, yv(a), 0], .1, GOLD) for x, a in zip(xs, acc)])
        for i, o in enumerate(dots): o.add_updater(lambda o, i=i: o.move_to([xs[i], yv(val()[i]), 0]).set_fill(color=tint()))
        self.until(T["a1"] + .9); c = line.copy().clear_updaters(); self.play(Create(c), LaggedStart(*[FadeIn(o, scale=2.5) for o in dots], lag_ratio=.3), run_time=1.6); self.remove(c); self.add(line, dots)
        self.until(T["a1"] + 2.7); self.play(FadeIn(sumt), run_time=.5)
        self.until(T["a2"] + 2.3); ghost = polyline(list(zip(xs, yv(acc))), GOLD, 2, stroke_opacity=.35)
        self.play(FadeOut(r1, shift=LEFT * .5), run_time=.5); self.play(FadeIn(r2, shift=RIGHT * .5), run_time=.6); self.add(ghost, line, dots)
        self.until(T["a2"] + 5.0); self.play(m.animate.set_value(1), run_time=2.0)

        # ---- the benchmark: more than 92 in 100
        self.until(T["b1"] - .5)
        for o in (line, *dots): o.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=.5)
        cell = lambda k: np.array([-5.4 + .52 * (k % 10), 2.3 - .52 * (k // 10), 0]); tiles = VGroup(*[RoundedRectangle(width=.4, height=.4, corner_radius=.08, stroke_width=0, fill_color=DIM, fill_opacity=.5).move_to(cell(k)) for k in range(100)])
        head = words("abilities labelled “emergent” on BIG-Bench", 22, DIM).move_to([-5.62, -3.1, 0], aligned_edge=LEFT); s2 = cite("Schaeffer et al. 2023, Fig. 5")
        self.play(LaggedStart(*[FadeIn(t, scale=.4) for t in tiles], lag_ratio=.012), FadeIn(head), FadeIn(s2), run_time=1.8)
        big = words("> 92%", 82, GOLD, "SEMIBOLD").move_to([3.5, 1.35, 0]); sub = words("scored all-or-nothing", 27, INK).next_to(big, DOWN, buff=.3); two = VGroup(words("Multiple choice grade", 22, DIM), words("Exact string match", 22, DIM)).arrange(DOWN, buff=.2).next_to(sub, DOWN, buff=.5)
        self.until(T["b1"] + 5.0); self.play(LaggedStart(*[t.animate.set_fill(GOLD, .95) for t in tiles[:92]], lag_ratio=.012), run_time=1.6); self.play(FadeIn(big, scale=1.2), run_time=.5)
        self.until(T["b1"] + 8.2); self.play(FadeIn(sub), FadeIn(two), run_time=.7)

        # ---- made to order
        self.until(T["c1"] - .1); self.play(FadeOut(Group(*self.mobjects)), run_time=.5)
        img = R.load("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28); rng = np.random.default_rng(12); wall = VGroup(*[ink_shape(img[i], .78).move_to([(k % 12 - 5.5) * 1.08, 1.7 - 1.12 * (k // 12), 0]) for k, i in enumerate(rng.choice(10000, 48, replace=False))])
        self.play(LaggedStart(*[FadeIn(o, scale=.6) for o in wall], lag_ratio=.03), run_time=2.0); none = words("sudden abilities reported here: none", 27, INK, "SEMIBOLD").move_to([0, -3.05, 0]); self.until(T["c1"] + 3.6); self.play(FadeIn(none), run_time=.6)
        self.until(T["c2"] - .4); self.play(FadeOut(wall), FadeOut(none), run_time=.5)
        par = sorted({r["params"] for r in NETS}); D = np.array([np.mean([r["digit"] for r in NETS if r["params"] == p]) for p in par]); l = np.log(par); fit = np.polynomial.Polynomial.fit(l, np.log(D / (1 - D)), 3)
        X0, X1 = -4.4, 5.4; Y0, Y1 = -2.35, 2.4; u = np.linspace(l[0], l[-1], 170); x = X0 + .3 + (u - l[0]) / (l[-1] - l[0]) * (X1 - X0 - .6); p = 1 / (1 + np.exp(-fit(u))); L = ValueTracker(1)
        heat = lambda: interpolate_color(ManimColor(INK), ManimColor(GOLD), float(np.clip(np.log(L.get_value()) / np.log(6), 0, 1))); cur = lambda: polyline(np.column_stack([x, yv2(p ** L.get_value())]), heat(), 5.5); yv2 = lambda v: Y0 + v * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv2(k / 5), 0], [X1, yv2(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)]); lab = words("bigger networks", 21, DIM).move_to([X1, Y0 - .35, 0], aligned_edge=RIGHT)
        r1 = ruler(INK, "A gentle ruler: each digit counts (%)", X0 - .12, Y0, Y1); r2 = ruler(GOLD, "A harsh ruler: all fifty, or nothing (%)", X0 - .12, Y0, Y1); note = cite("the paper’s idea, redone with our own networks")
        self.play(FadeIn(r1), Create(base), FadeIn(grid), FadeIn(lab), FadeIn(note), run_time=.6); k = cur(); self.play(Create(k), run_time=1.5); self.remove(k); line = always_redraw(cur); self.add(line)
        self.until(T["c2"] + 3.2); g = cur().set_stroke(width=2, opacity=.3); self.add(g, line); self.play(FadeOut(r1, shift=LEFT * .5), run_time=.45); self.play(FadeIn(r2, shift=RIGHT * .5), run_time=.5)
        self.play(L.animate.set_value(50), run_time=2.0); stamp = words("made to order", 36, GOLD, "SEMIBOLD").move_to([3.1, yv2(.78), 0]); self.until(T["c2"] + 6.6); self.play(FadeIn(stamp, scale=1.5), run_time=.4)
        self.until(T["c3"] - .1); line.clear_updaters(); self.play(ShowPassingFlash(cur().set_stroke("#FFFFFF", 9), time_width=.35), run_time=1.5)
        self.until(END - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.5); print("animations:", self.renderer.num_plays)
