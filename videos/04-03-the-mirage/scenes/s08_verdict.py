"""4.3, scene 8: the verdict, the open question, and the end card."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.5, b1=2.5, b2=6.3, b3=14.2, b4=21.5, c1=28.4, c2=38.1)
END = 54.0

MUSIC = [(0, .5), (3, .6), (14, .4), (21, .6), (28, .3), (31, .6), (38, .4), (46, .7), (49, 1), (53, .5)]


class Verdict(TimedScene):
    def construct(self):
        # ---- verdict card
        head = words("The verdict", 42, INK, "SEMIBOLD").move_to([-6.1, 3.05, 0], aligned_edge=LEFT); rule = Line([-6.1, 2.6, 0], [6.1, 2.6, 0], color=GOLD, stroke_width=2.5); self.until(.25); self.play(FadeIn(head, shift=UP * .1), Create(rule), run_time=.9)
        Y = [1.75, .3, -1.15, -2.6]; u = np.linspace(-1, 1, 70)
        def ax(y): return VGroup(Line([4.35, y - .48, 0], [6.1, y - .48, 0], color=DIM, stroke_width=1.6), Line([4.35, y - .48, 0], [4.35, y + .5, 0], color=DIM, stroke_width=1.6))
        ic = [VGroup(ax(Y[0]), polyline(np.column_stack([5.25 + u * .8, Y[0] - .42 + .82 / (1 + np.exp(-(u - .2) * 16))]), GOLD, 4)),
              VGroup(ax(Y[1]), polyline(np.column_stack([5.25 + u * .8, Y[1] - .42 + .82 / (1 + np.exp(-(u - .35) * 14))]), GOLD, 2, stroke_opacity=.45), polyline(np.column_stack([5.25 + u * .8, Y[1] - .30 + .66 * ((u + 1) / 2) ** .8]), INK, 4)),
              VGroup(words("DEBUNKED", 24, DIM, "BOLD"), pen([[-.85, -.32], [-.3, -.1], [.3, .12], [.85, .34]], 6)).rotate(.1).move_to([5.25, Y[2], 0])]
        r = ruler(GOLD, "", 0, -1.2, 1.2, width=.62)[:-1].rotate(-PI / 2).scale(.68).move_to([5.25, Y[3], 0]); [o.rotate(PI / 2).scale(.8) for o in r[52:]]; ic.append(r)
        rows = [("Claimed", ["Many sudden abilities come", "from the choice of metric."], GOLD), ("Shown", ["For GPT-3’s arithmetic, and in networks built", "to order. The benchmark points the same way."], GOLD), ("Over-read as", ["“Emergence isn’t real.” The authors never said so,", "and some thresholds survive a change of ruler."], WRONG), ("Still in use", ["Before you believe a jump, or a smooth line,", "ask what the ruler rewards."], GOLD)]
        for k, (a, b, c) in enumerate(rows):
            t = typed([a], -6.1, Y[k] + .1, 29, .4, c, "SEMIBOLD"); v = typed(b, -3.4, Y[k] + .1, 24, .43); self.until(T[f"b{k + 1}"]); self.play(FadeIn(t, shift=RIGHT * .2), run_time=.45); self.play(FadeIn(v, shift=UP * .08), FadeIn(ic[k], scale=.85), run_time=.7)

        # ---- the open question
        self.until(T["c1"] - .6); self.play(FadeOut(Group(*self.mobjects)), run_time=.5); X0, X1, Y0, Y1 = -6.2, -.5, -1.9, 1.9; f = lambda x: Y0 + .5 + 3.2 * np.exp(-(x - X0) * .55); ill = illustration()
        axs = VGroup(Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.6), Line([X0, Y0, 0], [X0, Y1, 0], color=DIM, stroke_width=1.6)); h1 = typed(["average error"], X0, 2.25, 27, 0, INK, "SEMIBOLD"); g = np.linspace(X0 + .15, -2.2, 80); g2 = np.linspace(-2.2, X1 - .1, 40)
        self.play(FadeIn(axs), FadeIn(h1), FadeIn(ill), run_time=.5); self.until(T["c1"] + .5); self.play(Create(polyline(np.column_stack([g, f(g)]), INK, 5)), run_time=2.2); self.play(Create(DashedVMobject(polyline(np.column_stack([g2, f(g2)]), GOLD, 4.5), num_dashes=16)), run_time=.7); d = glow_dot([X1 - .1, f(X1 - .1), 0], .1, GOLD); ok = words("predictable", 25, GOLD, "SEMIBOLD").move_to([(X0 + X1) / 2, -2.4, 0]); self.play(FadeIn(d, scale=2), FadeIn(ok), run_time=.5)
        h2 = typed(["which skill comes next"], .95, 2.25, 27, 0, INK, "SEMIBOLD"); sk = ["add", "translate", "rhyme", "?", "?", "?", "?", "?", "?"]; tiles = VGroup()
        for k, s in enumerate(sk): on = k < 3; tiles.add(VGroup(RoundedRectangle(width=1.6, height=1.12, corner_radius=.14, stroke_color=GOLD if on else DIM, stroke_width=2, fill_color=GOLD if on else FAINT, fill_opacity=.14 if on else .4), label(s, 0, -.08 if on else -.16, 24 if on else 38, GOLD if on else DIM)).shift([1.75 + 1.8 * (k % 3), 1.3 - 1.34 * (k // 3), 0]))
        self.until(T["c1"] + 5.2); self.play(FadeIn(h2), LaggedStart(*[FadeIn(t, scale=.8) for t in tiles], lag_ratio=.08), run_time=1.0); hard = words("still hard", 25, INK, "SEMIBOLD").move_to([3.55, -2.4, 0]); self.until(T["c1"] + 7.0); self.play(FadeIn(hard), LaggedStart(*[Indicate(t[1], color=INK, scale_factor=1.25) for t in tiles[3:]], lag_ratio=.12), run_time=1.5)

        # ---- one page to read yourself
        self.until(T["c2"] - .5); self.play(FadeOut(Group(*self.mobjects)), run_time=.45); pg = sheet(8.4, 7.3); no = words("5", 17, PENCIL).move_to([0, -3.45, 0]); body = ink_lines(7.2, 4, .17, .5).move_to([0, -2.85, 0]); plots = VGroup(); xx = np.linspace(-1, 1, 50); rows_ = [VGroup(), VGroup()]
        for k in range(6):
            c = np.array([(k % 3 - 1) * 2.45, 2.35 - 2.0 * (k // 3), 0]); y = 1 / (1 + np.exp(-(xx - .45 + .1 * (k % 3)) * 12)) if k < 3 else .12 + .4 * (xx + 1) + .04 * np.sin(4 * xx + k)
            rows_[k // 3].add(VGroup(Rectangle(width=2.15, height=1.6, stroke_color="#8B8576", stroke_width=1.8, fill_color="#E6DFCE", fill_opacity=1).move_to(c), polyline(np.column_stack([c[0] + xx * .92, c[1] - .66 + y * 1.3]), PENCIL, 3.5)))
        capt = ink_lines(7.2, 4, .2, .7).move_to([0, -1.75, 0]); page = VGroup(pg, no, body, *rows_, capt).shift(LEFT * 2.0 + DOWN * 8); s = cite("Schaeffer et al. 2023, p. 5"); self.play(page.animate.shift(UP * 8), FadeIn(s), run_time=.9, rate_func=rush_from)
        side = typed(["Page five."], 2.75, 1.6, 34, .5, GOLD, "SEMIBOLD"); st = typed(["Cover the caption.", "Compare the rows.", "What changed?"], 2.75, .75, 27, .72); self.until(T["c2"] + 2.6); self.play(FadeIn(side), run_time=.4); cover = RoundedRectangle(width=7.7, height=.95, corner_radius=.1, stroke_color=GOLD, stroke_width=2, fill_color=BG, fill_opacity=1).move_to([-2.0, -1.75, 0])
        self.until(T["c2"] + 3.6); self.play(FadeIn(cover, shift=RIGHT * 1.2), FadeIn(st[0]), run_time=.6); self.until(T["c2"] + 4.7); fr = [Rectangle(width=7.3, height=1.82, color=WRONG, stroke_width=5).move_to([-2.0, y, 0]) for y in (2.35, .35)]; self.play(Create(fr[0]), FadeIn(st[1]), run_time=.6); self.play(ReplacementTransform(fr[0], fr[1]), run_time=.7); self.until(T["c2"] + 6.8); self.play(FadeIn(st[2]), run_time=.5)

        # ---- end card
        self.until(T["c2"] + 9.2); self.play(FadeOut(Group(*self.mobjects)), run_time=.5); v = np.linspace(0, 1, 140); hi = polyline(np.column_stack([-5.6 + v * 11.2, 1.15 + 1.9 * (1 - np.exp(-v * 5))]), INK, 4); lo = polyline(np.column_stack([-5.6 + v * 11.2, 1.0 + 1.35 / (1 + np.exp(-(v - .6) * 18))]), GOLD, 4)
        ti = words("The Mirage", 66, INK, "SEMIBOLD").move_to([0, .05, 0]); cr = VGroup(words("Emergent Abilities of Large Language Models · Wei et al. 2022", 21, DIM), words("Are Emergent Abilities of Large Language Models a Mirage? · Schaeffer et al. 2023", 21, DIM), words("Understanding Emergent Abilities from the Loss Perspective · Du et al. 2024", 21, DIM)); [c.move_to([0, -1.45 - .48 * k, 0]) for k, c in enumerate(cr)]
        self.play(Create(hi), Create(lo), FadeIn(ti, shift=UP * .15), run_time=1.5); self.play(FadeIn(cr), run_time=.7); self.until(END - 1.0); self.play(FadeOut(Group(*self.mobjects)), run_time=.9); print("animations:", self.renderer.num_plays)
