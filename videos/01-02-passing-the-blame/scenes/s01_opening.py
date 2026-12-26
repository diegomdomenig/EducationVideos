"""1.2, scene 1: the wrong word, and a million dials."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=3.3, b1=8.3, b2=15.9, c1=22.8, d1=30.4, e1=39.2, e2=44.9, f1=48.8, f2=50.6)
END = 58.8
MUSIC = [(0, .4), (18, .6), (26, .3), (34, .5), (44, .2), (47, 1), (54, .7)]


class Opening(VoiceScene):
    T, sid = T, "s01"

    def construct(self):
        # ---- the sentence
        ts = [tile(s, 34, .82, pad=.23) for s in ("She", "was", "not", "un", "happy", ".", "So", "she")]; blank = tile("frowned", 34, .82, pad=.2); blank[1].set_opacity(0); blank[0].set_stroke(GOLD, 3)
        strip = VGroup(*ts, blank).arrange(RIGHT, buff=.14); ts[4].next_to(ts[3], RIGHT, buff=.03); [m.shift(LEFT * .11) for m in (*ts[5:], blank)]; strip.move_to([0, .3, 0]); self.add(ts[0]); ts[0].set_opacity(1)
        self.until(.1); self.play(LaggedStart(*[FadeIn(m, shift=LEFT * .35) for m in (*ts[1:], blank)], lag_ratio=.55), run_time=2.0)
        self.play(blank[0].animate.set_stroke(opacity=.25), rate_func=there_and_back, run_time=1.0)
        idea = label("smiled", blank[0].get_center()[0], ts[0][1][0].get_bottom()[1], 34, DIM, "MEDIUM"); self.on("a2", "smiled"); self.play(FadeIn(idea, shift=UP * .1), run_time=.35)
        self.on("a2", "frown"); no = label("frowned", 0, 0, 30, DIM, "MEDIUM").next_to(blank, DOWN, buff=.3); st = Line(no.get_left() + LEFT * .1, no.get_right() + RIGHT * .1, color=WRONG, stroke_width=4); self.play(FadeIn(no), run_time=.3); self.play(Create(st), run_time=.4)

        # ---- the box of dials from the last video, then a very small one
        self.until(T["b1"] - .3); rng = np.random.default_rng(4)
        def dial(r, a): return VGroup(Circle(r, stroke_color="#8890A3", stroke_width=1.6 if r < .2 else 2.6, fill_color="#232838", fill_opacity=1), Line(ORIGIN, [r * .8 * np.cos(a), r * .8 * np.sin(a), 0], color=INK, stroke_width=2 if r < .2 else 4))
        big = VGroup(*[dial(.105, rng.uniform(0, TAU)).shift([(k % 34 - 16.5) * .27, -(k // 34 - 5) * .27, 0]) for k in range(34 * 11)]).move_to([0, -1.35, 0]); box = RoundedRectangle(width=9.7, height=3.4, corner_radius=.18, stroke_color=DIM, stroke_width=2, fill_color="#171A24", fill_opacity=1).move_to(big)
        ill = illustration(); self.play(FadeOut(VGroup(idea, no, st)), strip.animate.move_to([0, 1.9, 0]), run_time=.5); self.play(FadeIn(box, big, ill), run_time=.45)
        self.on("b1", "which"); self.play(LaggedStart(*[Rotate(big[k][1], rng.choice([-1, 1]) * 1.1, about_point=big[k][0].get_center(), rate_func=there_and_back) for k in rng.choice(len(big), 40, False)], lag_ratio=.04), run_time=1.5)
        ang = rng.uniform(0, TAU, 9); small = VGroup(*[dial(.27, a).shift([(k % 3 - 1) * .72, (1 - k // 3) * .72, 0]) for k, a in enumerate(ang)]).move_to([-.6, -1.35, 0]); sb = RoundedRectangle(width=2.5, height=2.5, corner_radius=.18, stroke_color=INK, stroke_width=2.4, fill_color="#171A24", fill_opacity=1).move_to(small)
        self.on("b1", "small", d=-.7); self.play(FadeOut(big, scale=.4), FadeOut(ill), ReplacementTransform(box, sb), run_time=.5); self.play(FadeIn(small, scale=.8), run_time=.4)
        # ---- numbers in, a guess out
        ones = VGroup(*[words("1", 34, INK, "BOLD").move_to([-5.0, y, 0]) for y in (-.95, -1.75)]); src = VGroup(*[DashedLine(ts[k].get_bottom() + DOWN * .06, [-5.0, .35, 0] if False else ones[i].get_top() + UP * .12, color=DIM, stroke_width=2) for i, k in ((0, 2),)])
        self.on("b2", "numbers"); self.play(FadeIn(ones, shift=RIGHT * .3), ts[2][0].animate.set_stroke(GOLD, 3), ts[3][0].animate.set_stroke(GOLD, 3), run_time=.45)
        a, b = Arrow([-4.6, -1.35, 0], [-2.05, -1.35, 0], buff=0, color=DIM, stroke_width=4, max_tip_length_to_length_ratio=.08), Arrow([.85, -1.35, 0], [2.0, -1.35, 0], buff=0, color=DIM, stroke_width=4, max_tip_length_to_length_ratio=.16)
        self.play(GrowArrow(a), run_time=.35); self.play(ones.animate.move_to([-2.2, -1.35, 0]).scale(.3).set_opacity(0), *[Rotate(d[1], .5, about_point=d[0].get_center(), rate_func=there_and_back) for d in small], run_time=.8); self.play(GrowArrow(b), run_time=.3)
        bars = Bars(.5, 3.95, -1.05, 1.9, 28, .7, .42); self.on("b2", "guess"); self.play(FadeIn(bars), run_time=.4); self.on("b2", "frowned", d=-.4); self.play(bars.p.animate.set_value(.2), run_time=.7)
        base = ts[0][1][0].get_bottom()[1]; fr = label("frowned", blank[0].get_center()[0], base, 34, INK, "MEDIUM"); self.play(FadeIn(fr, shift=UP * .8), blank[0].animate.set_stroke(INK, 2), run_time=.5)
        # ---- the surprise
        real = label("smiled", blank[0].get_center()[0], base, 34, INK, "MEDIUM"); self.on("c1", "smiled"); self.play(FadeOut(fr, shift=DOWN * .3), run_time=.18); self.play(FadeIn(real, shift=DOWN * .3), blank[0].animate.set_stroke(GOLD, 3), ts[2][0].animate.set_stroke(INK, 2), ts[3][0].animate.set_stroke(INK, 2), run_time=.3)
        sx = -5.0; st = bricks(DATA["forward"]["not unhappy"]["surprise"], sx, -2.55, 1.25, .5, .07); cap = typed(["surprise"], sx - .62, -3.05, 25, 0, GOLD, "SEMIBOLD"); self.on("c1", "nasty"); self.play(FadeOut(a), FadeIn(cap), LaggedStart(*[FadeIn(q, shift=DOWN * .7) for q in st], lag_ratio=.6), run_time=1.1); self.add(st)
        self.on("c1", "some"); self.play(LaggedStart(*[FadeIn(Circle(.3, color=GOLD, stroke_width=5).move_to(d[0]), rate_func=there_and_back, remover=True) for d in small], lag_ratio=.25), run_time=1.9)

        # ---- a million of them
        cell, front, al = ValueTracker(np.log(.335)), ValueTracker(9.), ValueTracker(0.); field = Pixels(draw_field, lambda: dict(cell=np.exp(cell.get_value()), front=front.get_value() if front.get_value() < 8 else None, alpha=al.get_value(), time=round(self.renderer.time, 2)))
        self.until(T["d1"] - .35); st2 = bricks(DATA["forward"]["not unhappy"]["surprise"], 0, 2.12, 1.25, .42, .06); self.play(*[FadeOut(m) for m in self.mobjects if m not in (st,)], ReplacementTransform(st, st2), run_time=.55)
        self.add(field); self.bring_to_back(field); ill = illustration().shift(UP * 0); n = typed(["1,000,000 dials"], 3.3, 2.2, 30, 0, INK, "SEMIBOLD"); n.shift(RIGHT * (6.65 - n.get_right()[0])); self.play(al.animate.set_value(1), FadeIn(ill), run_time=.5)
        self.play(cell.animate.set_value(np.log(13.4 / COLS)), run_time=self.t("d1", "inside") - self.renderer.time + .5, rate_func=smooth); self.play(FadeIn(n, shift=UP * .1), run_time=.4)
        self.on("d1", "which"); self.play(st2.animate.scale(1.12), rate_func=there_and_back, run_time=.8)
        # ---- one at a time
        self.on("e1", "nudge"); pos = ValueTracker(0.); spot = lambda: [WIN[0] + .05 + pos.get_value() * 13.3 / COLS, WIN[3] - .03, 0]; sp = always_redraw(lambda: glow_dot(spot(), .1, GOLD)); run = always_redraw(lambda: typed([f"{int(pos.get_value()) + 1:,} run" + "s" * int(pos.get_value() >= 1)], -6.65, 2.2, 30, 0, GOLD, "SEMIBOLD"))
        self.add(sp); self.play(Flash(spot(), color=GOLD, flash_radius=.35, line_length=.15), run_time=.4); pulse = Line(spot(), [0, 2.05, 0]); self.on("e1", "run", d=0); self.play(ShowPassingFlash(pulse.set_stroke(INK, 5), time_width=.4), run_time=.5); self.add(run); self.play(st2.animate.scale(.97), rate_func=there_and_back, run_time=.4)
        self.on("e1", "then"); self.play(pos.animate.set_value(1.0), run_time=.3); self.play(pos.animate.set_value(6.), run_time=.8, rate_func=linear); self.play(pos.animate.set_value(1240.), run_time=T["e2"] + 3.2 - self.renderer.time, rate_func=lambda x: x ** 2.2)
        # ---- all at once
        self.until(T["f1"] + .55); self.play(FadeOut(sp), FadeOut(run), st2.animate.set_fill("#FFF6C8"), run_time=.3); front.set_value(2.0); self.play(front.animate.set_value(-5.2), run_time=2.5, rate_func=linear); front.set_value(-6)
        self.until(T["f2"] + 3.3); self.play(FadeOut(VGroup(st2, n, ill)), al.animate.set_value(.16), run_time=.6)
        ti = VGroup(words("Passing the Blame", 72, INK, "SEMIBOLD"), words("Neural networks and backpropagation", 30, GOLD, "MEDIUM")).arrange(DOWN, buff=.35).move_to([0, 0, 0]); ti[0].set_stroke(BG, 0); self.play(FadeIn(ti, shift=UP * .15), run_time=.7)
        self.until(END - .6); self.play(FadeOut(ti), al.animate.set_value(0), run_time=.5); print("animations:", self.renderer.num_plays)
