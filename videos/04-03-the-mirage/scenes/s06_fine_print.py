"""4.3, scene 6: reading the critique as carefully as it read the others."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.5, b1=8.5, b2=18.5, c1=22.4, c2=32.4, d1=42.1, d2=45.2)
END = 53.3

MUSIC = [(0, .3), (3, .6), (8, .4), (17, .7), (22, .3), (33, .5), (38, .7), (42, .2), (52, .5)]


class Fine(TimedScene):
    def construct(self):
        # ---- the tempting headline
        w0 = words("emergent abilities", 64, INK, "SEMIBOLD").move_to([0, .75, 0]); self.until(.2); self.play(FadeIn(w0, shift=UP * .15), run_time=.8)
        st = words("DEBUNKED", 74, GOLD, "BOLD"); st = VGroup(RoundedRectangle(width=st.width + .7, height=st.height + .6, corner_radius=.14, stroke_color=GOLD, stroke_width=8, fill_color=BG, fill_opacity=.92), st).scale(.8).rotate(.12).move_to([1.7, -.75, 0])
        self.until(T["a1"] + 2.6); self.play(FadeIn(st, scale=2.2), run_time=.28, rate_func=rush_into); self.play(st.animate(rate_func=there_and_back).scale(1.04), run_time=.25)
        self.until(T["a1"] + 4.0); self.play(Create(pen([[-1.6, -1.95], [.4, -1.15], [2.5, -.25], [4.9, .45]], 11)), run_time=.45); self.play(Create(pen([[-1.4, .2], [.6, -.45], [2.7, -1.15], [4.8, -1.8]], 11)), run_time=.45)
        self.until(T["b1"] - .7); self.play(FadeOut(Group(*self.mobjects), scale=.94), run_time=.6)

        # ---- count the points
        d = FIG["mirage_fig3_addition"]; X0, X1, Y0, Y1 = -4.6, 5.2, -2.2, 2.35; lx = np.log10(d["params"]); xs = X0 + .7 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - 1.5); acc = np.array(d["accuracy"]); yv = lambda v: Y0 + v * (Y1 - Y0)
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6); grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], color=FAINT, stroke_width=1) for k in range(1, 6)])
        names = VGroup(*[words(s, 20, DIM).move_to([x, Y0 - .48, 0]) for x, s in zip(xs, ("350M", "1.3B", "6.7B", "175B"))]); xl = words("parameters", 20, DIM).move_to([(X0 + X1) / 2, Y0 - .9, 0])
        rul = ruler(GOLD, "Whole answers right (%)", X0 - .12, Y0, Y1); src = cite("Schaeffer et al. 2023, Fig. 3 · GPT-3"); line = polyline(list(zip(xs, yv(acc))), GOLD, 5); dots = VGroup(*[glow_dot([x, yv(a), 0], .1, GOLD) for x, a in zip(xs, acc)])
        self.play(FadeIn(rul, shift=RIGHT * .4), Create(base), FadeIn(grid), FadeIn(names), FadeIn(xl), FadeIn(src), run_time=.7); self.play(Create(line), FadeIn(dots), run_time=.9)
        rings = VGroup(*[pen_circle([x, yv(a)], .27, .27) for x, a in zip(xs, acc)]); nums = VGroup(*[words(str(i + 1), 30, WRONG, "SEMIBOLD").move_to([x + (0 if i < 3 else .58), yv(a) + (.62 if i < 3 else 0), 0]) for i, (x, a) in enumerate(zip(xs, acc))])
        self.until(T["b1"] + 1.9)
        for a, b in zip(rings, nums): self.play(Create(a), FadeIn(b), run_time=.42)
        self.until(T["b1"] + 4.6); gap = Rectangle(width=xs[3] - xs[2] - .7, height=Y1 - Y0, stroke_width=0, fill_color=WRONG, fill_opacity=.10).move_to([(xs[2] + xs[3]) / 2, (Y0 + Y1) / 2, 0]); no = words("no models here", 24, INK).move_to([(xs[2] + xs[3]) / 2 + .25, yv(.13), 0])
        self.play(FadeIn(gap), line.animate.set_stroke(opacity=.18), run_time=.7); self.play(FadeIn(no), run_time=.4)
        ar = DoubleArrow([xs[2], Y1 + .28, 0], [xs[3], Y1 + .28, 0], color=INK, stroke_width=3, buff=0, tip_length=.17, max_tip_length_to_length_ratio=.1); big = words("26×", 40, INK, "SEMIBOLD").next_to(ar, UP, buff=.12)
        self.until(T["b1"] + 7.6); self.play(GrowFromCenter(ar), FadeIn(big, scale=1.3), run_time=.7)
        self.until(T["b2"]); u = np.linspace(0, 1, 90); z = lambda c, k: (1 / (1 + np.exp(-k * (u - c))) - 1 / (1 + np.exp(k * c))) / (1 / (1 + np.exp(-k * (1 - c))) - 1 / (1 + np.exp(k * c)))
        fam = VGroup(*[polyline(np.column_stack([xs[2] + u * (xs[3] - xs[2]), yv(acc[3] * z(c, k))]), INK, 3, stroke_opacity=.85) for c, k in ((.12, 11), (.3, 8), (.5, 4), (.62, 11), (.8, 16), (.93, 45))])
        self.play(FadeOut(no), LaggedStart(*[Create(f) for f in fam], lag_ratio=.22), run_time=2.0)

        # ---- the original authors, in their own words
        self.until(T["c1"] - .6); self.play(FadeOut(Group(*self.mobjects)), run_time=.5)
        w = lambda s, z_, y, wt="MEDIUM", c=PENCIL: words(s, z_, c, wt).move_to([0, y, 0])
        page = VGroup(sheet(6.0, 7.0), w("Emergent Abilities of", 27, 2.75, "SEMIBOLD"), w("Large Language Models", 27, 2.34, "SEMIBOLD"), w("Jason Wei, Yi Tay, Rishi Bommasani, and others", 16, 1.88), w("2022", 16, 1.6, c="#6B675C"), ink_lines(5.1, 24, last=.5).move_to([0, -.85, 0])).scale(.86).move_to([-3.95, -8, 0])
        s2 = cite("Wei et al. 2022"); self.play(page.animate.move_to([-3.95, 0, 0]), FadeIn(s2), run_time=.9, rate_func=rush_from)
        top = words("exact match may …", 25, DIM).move_to([-.55, 1.75, 0], aligned_edge=LEFT); ls = typed(["“disguise compounding", "incremental improvements", "as emergence”"], -.55, .85, 34, .76); mk = highlight(ls[1]); hot = ls[1].copy().set_color(PENCIL)
        self.until(T["c1"] + 4.3); self.play(FadeIn(top), run_time=.4)
        for k, t in enumerate((5.4, 6.5, 8.1)): self.until(T["c1"] + t); self.play(FadeIn(ls[k], shift=UP * .1), run_time=.5)
        self.play(swipe(mk), FadeIn(hot), run_time=.5)

        # ---- they tried a smoother ruler: improvement, and still a bend
        self.until(T["c2"] - .35); self.play(FadeOut(Group(*self.mobjects)), run_time=.45)
        q = FIG["wei_fig5_transliterate"]; s, l = np.array(q["score"]), np.array(q["loss"]); Y0, Y1 = -2.2, 2.2
        def plot(cx, data, lo, hi, col, label, marks):
            a, b = cx - 1.95, cx + 3.0; px = lambda v: a + .3 + (v - 19.5) / 4.3 * (b - a - .5); py = lambda v: Y0 + (v - lo) / (hi - lo) * (Y1 - Y0); p = [(px(x), py(v)) for x, v in data]
            g = VGroup(ruler(col, label, a - .1, Y0, Y1, marks=marks), Line([a, Y0, 0], [b, Y0, 0], color=DIM, stroke_width=1.6), words("training compute", 19, DIM).move_to([b, Y0 - .33, 0], aligned_edge=RIGHT))
            return g, p, through(*zip(*p), col, 4.5), VGroup(*[glow_dot([*x, 0], .07, col) for x in p])
        A, B = plot(-3.75, s, 0, 25, GOLD, "Exact answers (%)", ("0", "5", "10", "15", "20", "25")), plot(3.2, l, 12, 2, INK, "Loss (lower is better)", ("12", "10", "8", "6", "4", "2")); s3 = cite("Wei et al. 2022, Fig. 5 · LaMDA, phonetic transliteration")
        self.play(FadeIn(A[0]), FadeIn(A[3]), Create(A[2]), FadeIn(s3), run_time=.8); self.play(FadeIn(B[0], shift=RIGHT * .3), run_time=.5)
        self.until(T["c2"] + 2.2); quiet = through(*zip(*B[1][:10]), INK, 4.5); rest = through(*zip(*B[1][9:]), INK, 4.5)
        self.play(Create(quiet), LaggedStart(*[FadeIn(o) for o in B[3][:10]], lag_ratio=.25), run_time=2.2); self.until(T["c2"] + 5.2); self.play(Create(rest), LaggedStart(*[FadeIn(o) for o in B[3][10:]], lag_ratio=.4), run_time=.8)
        self.until(T["c2"] + 6.4); bend = words("still a bend", 27, WRONG, "SEMIBOLD").move_to([B[1][9][0] + .15, B[1][9][1] - .75, 0]); self.play(Create(pen_circle(B[1][9], .38, .34)), run_time=.6); self.play(FadeIn(bend), run_time=.4)

        # ---- the sentence worth remembering
        self.until(T["d1"] - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.5)
        body = VGroup(sheet(12.6, 9.5), ink_lines(10.6, 5, .30, 1).move_to([0, 3.0, 0]), ink_lines(10.6, 3, .30, .4).move_to([0, -2.35, 0]))
        t = typed(["Nothing in this paper should be interpreted as", "claiming that large language models", "cannot display emergent abilities."], -5.2, .85, 38, .92, PENCIL, "SEMIBOLD"); marks = VGroup(*[highlight(x, "#F2C94C", .85) for x in t])
        t[0:].set_opacity(1); all_ = VGroup(body, marks, t); body.shift(DOWN * .3); s4 = cite("Schaeffer et al. 2023, p. 9").set_color("#5E5A50").shift(LEFT * .85)
        self.play(FadeIn(body, shift=UP * .8), FadeIn(t, shift=UP * .8), run_time=.9); self.play(FadeIn(s4), run_time=.3); self.remove(t)
        self.add(t)
        for k, (st_, dur) in enumerate(((.1, 2.3), (2.6, 1.9), (4.7, 1.8))): self.until(T["d2"] + st_); m = marks[k]; self.remove(t); self.add(m, t); self.play(swipe(m), run_time=self.span(T["d2"] + st_, dur), rate_func=linear)
        self.until(END - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.5); print("animations:", self.renderer.num_plays)
