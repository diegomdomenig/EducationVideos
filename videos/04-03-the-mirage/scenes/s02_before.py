"""4.3, scene 2: why sudden abilities mattered. Published points are read from Wei et al. 2022, Fig. 2."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.5, a2=8.5, b1=17.7, c1=26.8, c2=37.2, c3=47.6, d1=52.7, d2=61.3)
END = 67.9

MUSIC = [(0, .4), (17, .6), (24, .3), (28, .3), (33, .8), (47, .5), (50, .9), (55, .5), (60, .2), (72, .3)]


class Before(TimedScene):
    def construct(self):
        # ---- the reassuring line: average error falls smoothly
        X0, X1, Y0, Y1 = -5.2, 5.4, -2.3, 2.5
        ax = VGroup(Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6), Line([X0, Y0, 0], [X0, Y1, 0], color=DIM, stroke_width=1.6))
        ly = words("average prediction error", 24, INK).move_to([X0 + .05, Y1 + .4, 0], aligned_edge=LEFT); lx = words("bigger models, more text", 22, DIM).move_to([X1, Y0 - .38, 0], aligned_edge=RIGHT)
        f = lambda x: Y0 + .55 + 3.9 * np.exp(-(x - X0 - .5) * .30) ; xs = np.linspace(X0 + .7, X1 - .9, 7)
        ill = illustration(); self.until(.2); self.play(Create(ax), FadeIn(ly), FadeIn(lx), FadeIn(ill), run_time=1.1)
        size = [4, 9, 18, 34, 62, 110, 190]; balls = VGroup(*[sunflower(n, .044, .021).move_to([x, f(x), 0]) for n, x in zip(size, xs)])
        grid = np.linspace(X0 + .35, xs[5], 120); line = polyline(np.column_stack([grid, f(grid)]), INK, 3.5, stroke_opacity=.55)
        self.until(3.6); self.play(LaggedStart(*[FadeIn(b, scale=.3) for b in balls[:6]], lag_ratio=.3), run_time=2.6)
        self.until(T["a2"] + .3); area = Polygon(*[[a, f(a), 0] for a in grid], [xs[5], Y0, 0], [grid[0], Y0, 0], stroke_width=0, fill_color=INK, fill_opacity=.05); self.play(Create(line), FadeIn(area), run_time=3.0)
        g2 = np.linspace(xs[5], X1 - .15, 60); ahead = DashedVMobject(polyline(np.column_stack([g2, f(g2)]), GOLD, 3.5), num_dashes=16)
        aim = DashedVMobject(Circle(.72, stroke_color=GOLD, stroke_width=3), num_dashes=30).move_to([xs[6], f(xs[6]), 0]); say = words("forecast", 22, GOLD, "SEMIBOLD").next_to(aim, UP, buff=.25)
        self.until(T["a2"] + 5.0); self.play(Create(ahead), run_time=.9); self.play(Create(aim), FadeIn(say), run_time=.7)
        ring = Circle(.3, color=GOLD, stroke_width=4).move_to(aim)
        self.play(FadeIn(balls[6], scale=.2), ring.animate.scale(4).set_stroke(opacity=0), run_time=.9); self.remove(ring)

        # ---- but that isn't what we ask of it
        self.until(T["b1"] + 2.2); old = VGroup(area, ax, ly, lx, balls, line, ahead, aim, say)
        self.play(FadeOut(old, scale=.9), FadeOut(ill), run_time=.55)
        def card(title, body, x):
            box = RoundedRectangle(width=5.3, height=2.9, corner_radius=.18, stroke_color=GOLD, stroke_width=2, fill_color=FAINT, fill_opacity=.35)
            return VGroup(box, words(title, 21, DIM).move_to([0, 1.02, 0]), body).move_to([x, .2, 0])
        sumq = words("347 + 518 = ?", 40, INK, "SEMIBOLD").move_to([0, -.15, 0])
        opts = VGroup(*[VGroup(Circle(.11, stroke_color=INK, stroke_width=2), Line(ORIGIN, RIGHT * w, stroke_width=5, color=DIM).shift(RIGHT * .32)).arrange(RIGHT, buff=.22) for w in (2.5, 1.9, 2.9, 2.2)]).arrange(DOWN, buff=.24, aligned_edge=LEFT).move_to([0, -.2, 0])
        c1, c2 = card("Can it add?", sumq, -3.0), card("Can it pass an exam?", opts, 3.0)
        self.until(T["b1"] + 3.0); self.play(FadeIn(c1, shift=UP * .25), run_time=.7); self.until(T["b1"] + 4.3); self.play(FadeIn(c2, shift=UP * .25), run_time=.7)

        # ---- the plot that started it: GPT-3 on arithmetic
        self.until(T["b1"] + 6.6); self.play(FadeOut(c1), FadeOut(c2), run_time=.5)
        P = FIG["wei_fig2"]; bx = lambda v: -4.6 + (v - 20) / 4 * 9.4; by_ = lambda v: -2.35 + max(0, v - .7) / 40 * 4.7
        rul = ruler(GOLD, "Arithmetic problems solved (%)", -4.85, -2.35, 2.35, marks=("0", "10", "20", "30", "40"))
        base = Line([-4.73, -2.35, 0], [5.1, -2.35, 0], color=DIM, stroke_width=1.6); xl = words("computing power used in training", 21, DIM).move_to([5.1, -2.68, 0], aligned_edge=RIGHT)
        gr = VGroup(*[Line([-4.73, by_(v + .7), 0], [5.1, by_(v + .7), 0], color=FAINT, stroke_width=1) for v in (10, 20, 30, 40)]); src = cite("Wei et al. 2022, Fig. 2A · GPT-3")
        self.play(FadeIn(rul, shift=RIGHT * .4), Create(base), FadeIn(gr), FadeIn(xl), FadeIn(src), run_time=.9)
        g3 = P[0]["points"]["GPT-3"]; pts = [(bx(a), by_(b)) for a, b in g3]
        dots = VGroup(*[glow_dot([*p, 0], .085, GOLD) for p in pts]); flat = through(*zip(*pts[:6]), GOLD, 4.5); rise = through(*zip(*pts[5:]), GOLD, 5.5)
        self.until(T["c1"] + .5); self.play(LaggedStart(*[FadeIn(d, scale=2.5) for d in dots[:6]], lag_ratio=.35), Create(flat), run_time=3.2)
        mark = DashedLine([pts[6][0], -2.35, 0], [pts[6][0], 1.3, 0], color=INK, stroke_width=2, dash_length=.1); tag = words("13 billion parameters", 23, INK, "SEMIBOLD").move_to([pts[6][0], 1.6, 0])
        self.until(T["c1"] + 5.2); self.play(Create(mark), FadeIn(tag), run_time=.8); self.until(T["c1"] + 7.4)
        self.play(Create(rise), LaggedStart(FadeIn(dots[6], scale=3), FadeIn(dots[7], scale=3), lag_ratio=.7), run_time=1.5)

        # ---- eight of them, and a name
        colors = {"GPT-3": GOLD, "LaMDA": INK, "Gopher": "#C39BFF", "Chinchilla": "#FF9F43", "PaLM": "#5FC8BE"}
        def small(k):
            p = P[k]; w, h = 2.75, 1.5; c = np.array([(k % 4 - 1.5) * 3.35, 1.25 - 2.6 * (k // 4), 0]); lo = 18 if k < 4 else 20
            q = lambda a, b: c + np.array([(a - lo) / (24.6 - lo) * w - w / 2, b / p["top"] * h - h / 2, 0])
            g = VGroup(Line(c + [-w / 2, -h / 2, 0], c + [w / 2, -h / 2, 0], color=DIM, stroke_width=1.4), Line(c + [-w / 2, -h / 2, 0], c + [-w / 2, h / 2, 0], color=DIM, stroke_width=1.4), words(p["name"], 19, INK).move_to(c + [0, h / 2 + .42, 0], aligned_edge=UP))
            for f_, v in p["points"].items():
                z = [q(a, b) for a, b in v]; g.add(polyline(z, colors[f_], 2.6), *[Dot(x, .034, color=colors[f_]) for x in z])
            return g
        panels = VGroup(*[small(k) for k in range(8)])
        name = words("emergent abilities", 40, GOLD, "SEMIBOLD").move_to([0, 3.3, 0]); defn = words("not present in smaller models, but present in larger ones", 23, INK).move_to([0, -3.05, 0])
        keyrow = VGroup(*[VGroup(Dot(radius=.05, color=c), words(n, 17, DIM)).arrange(RIGHT, buff=.1) for n, c in colors.items()]).arrange(RIGHT, buff=.4).move_to([-3.6, -3.72, 0])
        self.until(T["c2"] - .3); big = VGroup(rul, base, xl, gr, flat, rise, dots); self.play(FadeOut(VGroup(mark, tag, src), run_time=.3), FadeOut(big, scale=.28, target_position=panels[0].get_center()), Succession(Wait(.4), FadeIn(panels[0], run_time=.5)), run_time=.9)
        s2 = cite("Wei et al. 2022, Fig. 2"); self.play(LaggedStart(*[FadeIn(p, shift=UP * .2) for p in panels[1:]], lag_ratio=.16), FadeIn(keyrow), FadeIn(s2), run_time=1.8)
        self.until(T["c2"] + 4.0); self.play(Write(name), run_time=1.1); self.until(T["c2"] + 6.4); self.play(FadeIn(defn), run_time=.7)

        # ---- a phase transition: jostling water locks into a crystal
        self.until(T["c3"] - .35); self.play(*[FadeOut(o) for o in (panels, name, defn, keyrow, s2)], run_time=.6)
        rng = np.random.default_rng(4); site = np.array([[(i + .5 * (j % 2)) * .46 - 7.1, j * .40 - 3.9] for j in range(20) for i in range(32)])
        ph, fr, off = rng.uniform(0, TAU, (len(site), 4)), rng.uniform(1.3, 3.2, (len(site), 4)), rng.normal(0, .17, (len(site), 2)); r = np.hypot(*site.T); clock, ice = ValueTracker(0), ValueTracker(-.8)
        unit = Circle(.052).points
        def water(solid):
            t, k = clock.get_value(), 1 / (1 + np.exp((r - ice.get_value()) * 4.5)); m = VMobject(stroke_width=0, fill_color=INK if solid else "#8FB4E8", fill_opacity=.95 if solid else .6)
            move = off + .17 * np.column_stack([np.sin(fr[:, 0] * t + ph[:, 0]) + .6 * np.sin(fr[:, 1] * 1.7 * t + ph[:, 1]), np.cos(fr[:, 2] * t + ph[:, 2]) + .6 * np.sin(fr[:, 3] * 1.7 * t + ph[:, 3])])
            for i in np.flatnonzero((k > .5) == solid): m.append_points(unit + np.array([*(site[i] + (1 - k[i]) * move[i]), 0]))
            return m
        liquid, solid = always_redraw(lambda: water(False)), always_redraw(lambda: water(True))
        near = [(i, j) for i in range(len(site)) for j in range(i + 1, min(i + 34, len(site))) if np.hypot(*(site[i] - site[j])) < .52]
        def lattice():
            k = 1 / (1 + np.exp((r - ice.get_value()) * 4.5)); m = VMobject(stroke_color="#8FB4E8", stroke_width=1.6, stroke_opacity=.55)
            for i, j in near:
                if min(k[i], k[j]) > .93: m.start_new_path(np.array([*site[i], 0])); m.add_line_to(np.array([*site[j], 0]))
            return m
        bonds = always_redraw(lattice); self.add(bonds)
        self.play(FadeIn(liquid), FadeIn(solid), clock.animate(rate_func=linear).set_value(.8), run_time=.5)
        self.play(clock.animate(rate_func=linear).set_value(3.2), run_time=1.5); self.play(clock.animate(rate_func=linear).set_value(6.0), ice.animate(rate_func=rush_into).set_value(9.5), run_time=1.8)
        for o in (liquid, solid, bonds): o.clear_updaters()

        # ---- what would the next model be able to do?
        self.until(T["d1"] - .25); self.play(FadeOut(liquid), FadeOut(solid), FadeOut(bonds), run_time=.6)
        xs = [-5.7, -3.45, -.85, 2.2]; n = [6, 28, 95, 260]; know = [0, 0, 1, 3]
        fams = VGroup(*[sunflower(a, .056, .025).move_to([x, .9, 0]) for a, x in zip(n, xs)])
        def slots(x, k): return VGroup(*[RoundedRectangle(width=.34, height=.34, corner_radius=.07, stroke_width=1.6, stroke_color=GOLD if j < k else DIM, fill_color=GOLD, fill_opacity=.85 if j < k else 0).move_to([x + (j - 1.5) * .44, -1.35, 0]) for j in range(4)])
        rows = VGroup(*[slots(x, k) for x, k in zip(xs, know)]); lab = words("abilities", 21, DIM).move_to([xs[0], -1.95, 0])
        nxt = DashedVMobject(Circle(1.05, stroke_color=INK, stroke_width=2.5), num_dashes=34).move_to([5.25, .9, 0]); q = words("?", 76, INK, "SEMIBOLD").move_to(nxt); qs = VGroup(*[words("?", 25, INK, "SEMIBOLD").move_to([5.25 + (j - 1.5) * .44, -1.35, 0]) for j in range(4)])
        i2 = illustration(); self.play(FadeIn(i2), FadeIn(lab), LaggedStart(*[AnimationGroup(FadeIn(a, scale=.5), FadeIn(b)) for a, b in zip(fams, rows)], lag_ratio=.4), run_time=2.9)
        self.until(T["d1"] + 5.2); self.play(Create(nxt), FadeIn(q, scale=.6), run_time=.8); self.play(LaggedStart(*[FadeIn(x, scale=1.8) for x in qs], lag_ratio=.25), run_time=.9)
        good = words("translation?", 29, GOLD, "SEMIBOLD").move_to([5.25, -2.25, 0]); bad = words("something dangerous?", 27, WRONG, "SEMIBOLD").move_to([4.7, -2.25, 0])
        self.until(T["d2"] + 1.0); self.play(FadeIn(good, shift=UP * .15), nxt.animate.set_color(GOLD), q.animate.set_color(GOLD), run_time=.6)
        self.until(T["d2"] + 3.5); self.play(FadeOut(good, shift=UP * .15), FadeIn(bad, shift=UP * .15), nxt.animate.set_color(WRONG), q.animate.set_color(WRONG), qs.animate.set_color(WRONG), run_time=.8)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
