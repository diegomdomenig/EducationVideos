"""1.2, scene 6: what the trip down costs, against a million reruns."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=4.9, b1=10.5, c1=17.9, d1=25.4, e1=32.4)
END = 39.3
MUSIC = [(0, .4), (10, .6), (24, .4), (32, .7)]


class Price(VoiceScene):
    T, sid = T, "s06"

    def construct(self):
        # ---- one wire
        X = -3.2; nd = lambda y, r=.55: Circle(r, stroke_color=INK, stroke_width=3.5, fill_color=NODE, fill_opacity=1).move_to([X, y, 0]).set_z_index(2); w = Line([X, -2.5, 0], [X, 2.5, 0], color="#59617A", stroke_width=6); a, b = nd(-2.75), nd(2.75); p = pill("weight", [X, 0, 0]).scale(1.6).set_z_index(3)
        self.add(w, a, b, p); lv = label("value", X, -3.75 + .02, 25, "#A7AEBD"); lv = typed(["value"], X + .75, -2.85, 27, 0, "#A7AEBD"); lb = typed(["blame"], X + .75, 2.65, 27, 0, "#A7AEBD")
        self.on("a1", "way"); self.play(FadeIn(lv), up([w], .9), run_time=.9); m1 = VGroup(words("↑", 44, INK, "BOLD") if False else Arrow([0, -.35, 0], [0, .35, 0], buff=0, color=INK, stroke_width=6, max_tip_length_to_length_ratio=.35).move_to([1.1, 1.6, 0]), typed(["weight × value"], 1.6, 1.47, 33, 0)); self.on("a1", "one"); self.play(FadeIn(m1, shift=RIGHT * .1), run_time=.4)
        self.on("a2", "down"); dn = lambda y0, y1, x: VGroup(Line([x, y0, 0], [x, y1 + .1, 0], stroke_width=5, color="#FFFFFF"), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.15).rotate(PI).move_to([x, y1 + .04, 0]))
        d1 = dn(2.05, .5, X + .28); self.play(FadeIn(lb), grow(d1, .5), run_time=.5); da = lambda y: Arrow([0, .35, 0], [0, -.35, 0], buff=0, color="#FFFFFF", stroke_width=6, max_tip_length_to_length_ratio=.35).move_to([1.1, y, 0])
        d2 = dn(-.45, -2.05, X + .28); m2 = VGroup(da(0), typed(["weight × blame"], 1.6, -.03, 33, 0), typed(["passed on"], 1.6, -.5, 24, 0, "#A7AEBD")); self.on("a2", "pass"); self.play(grow(d2, .5), FadeIn(m2, shift=RIGHT * .1), run_time=.5)
        m3 = VGroup(da(-1.6), typed(["value × blame"], 1.6, -1.63, 33, 0), typed(["the weight’s own share"], 1.6, -2.1, 24, 0, "#A7AEBD")); self.on("a2", "work"); self.play(p[0].animate.set_stroke(GOLD, 4), p[1].animate.set_color(GOLD), Flash(p, color=GOLD, flash_radius=1.0, line_length=.2), FadeIn(m3, shift=RIGHT * .1), run_time=.6)

        # ---- a million wires, twice
        self.until(T["b1"] - .35); self.clear_all(.4); WL, WR = (-6.7, -.4, -.55, 1.91), (.4, 6.7, -.55, 1.91); c = 6.3 / COLS; al, fr = ValueTracker(0.), ValueTracker(9.); L, R_ = Pixels(draw_field, lambda: dict(cell=c, front=None, alpha=al.get_value(), win=WL, time=round(self.renderer.time, 2))), Pixels(draw_field, lambda: dict(cell=c, front=fr.get_value() if fr.get_value() < 8 else None, alpha=al.get_value(), win=WR, time=round(self.renderer.time, 2))); self.add(L, R_)
        h = [typed(["nudging"], -6.7, 2.75, 34, 0, INK, "SEMIBOLD"), typed(["passing the blame"], .4, 2.75, 34, 0, GOLD, "SEMIBOLD")]; ill = illustration(); self.play(al.animate.set_value(1), FadeIn(*h, ill), run_time=.5)
        pos = ValueTracker(0.); sp = always_redraw(lambda: glow_dot([WL[0] + .05 + pos.get_value() * 6.2 / COLS, WL[3] - .03, 0], .09, INK)); self.add(sp); rows = VGroup(); goer = lambda t, v: pos.animate(rate_func=linear, run_time=t).set_value(v)
        run_u = typed(["1 run up"], .4, -1.2, 30, 0); self.on("b1", "one"); sweep = VGroup(*[Rectangle(width=6.3, height=.03 + .035 * q_, stroke_width=0, fill_opacity=.07, fill_color="#FFFFFF") for q_ in range(12)], Rectangle(width=6.3, height=.03, stroke_width=0, fill_opacity=1, fill_color="#FFFFFF")).move_to([3.55, -.35, 0]); self.play(sweep.animate.move_to([3.55, 1.75, 0]), FadeIn(run_u), goer(.9, 130), run_time=.9); self.remove(sweep)
        fr.set_value(2.2); run_d = typed(["+ 1 trip down, about 2 more"], .4, -1.75, 30, 0); self.on("b1", "trip", d=-.2); self.play(fr.animate(rate_func=linear).set_value(-2.6), FadeIn(run_d), goer(2.0, 430), run_time=2.0); fr.set_value(-3); mil = typed(["needs 1,000,000 runs"], -6.7, -1.2, 30, 0); self.play(goer(max(.1, self.t("b1", "against") - self.renderer.time - .1), 640)); self.play(FadeIn(mil, shift=UP * .1), goer(.4, 700), run_time=.4)

        # ---- the clocks
        ms = typed(["one run = 1 millisecond"], -5.45, -3.78, 18, 0, DIM); self.on("c1", "thousandth"); self.play(FadeIn(ms), goer(.4, 760), run_time=.4); t2 = typed(["0.003 seconds"], .4, -2.75, 46, 0, GOLD, "SEMIBOLD"); self.play(goer(max(.1, self.t("c1", "three") - self.renderer.time - .1), 900)); self.play(FadeIn(t2, shift=UP * .1), goer(.4, 940), run_time=.4)
        t1 = typed(["almost 17 minutes"], -6.7, -2.75, 46, 0, INK, "SEMIBOLD"); self.play(goer(max(.1, self.t("c1", "seventeen") - self.renderer.time - .3), 1200)); self.play(FadeIn(t1, shift=UP * .1), goer(.4, 1240), run_time=.4)

        # ---- ten thousand steps
        self.until(T["d1"] - .3); self.play(FadeOut(sp), FadeOut(VGroup(*h, run_u, run_d, mil, t1, t2)), al.animate.set_value(0), run_time=.4); self.remove(L, R_); hd = label("10,000 steps", 0, 3.05, 38, INK); C = np.array([3.55, .15, 0]); face = VGroup(Circle(1.55, stroke_color=INK, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to(C), *[Line(C + 1.38 * np.array([np.cos(q), np.sin(q), 0]), C + 1.5 * np.array([np.cos(q), np.sin(q), 0]), color=INK, stroke_width=3) for q in np.arange(12) * PI / 6]); hand = Line(C, C + UP * 1.2, color=GOLD, stroke_width=6)
        days = VGroup(*[RoundedRectangle(width=.3, height=.3, corner_radius=.05, stroke_width=0, fill_color=FAINT, fill_opacity=1).move_to([-5.95 + (k // 7 % 4.5) * 0 + ((k // 30) % 2) * 2.75 + (k % 30 % 7) * .36, 1.55 - (k // 60) * 2.15 - (k % 30 // 7) * .36, 0]) for k in range(116)]); self.play(FadeIn(face, hand), FadeIn(days), run_time=.45); self.on("d1", "ten"); self.play(FadeIn(hd), run_time=.3)
        arc = ValueTracker(.001); wedge = always_redraw(lambda: AnnularSector(0, 1.3, angle=-arc.get_value(), start_angle=PI / 2, fill_color=GOLD, fill_opacity=.22, stroke_width=0).shift(C)); self.add(wedge)
        end = self.t("d1", "four") + .5; self.play(LaggedStart(*[x_.animate.set_fill(INK) for x_ in days], lag_ratio=.6), Rotate(hand, -PI, about_point=C), arc.animate.set_value(PI), run_time=max(1, end - self.renderer.time), rate_func=linear) if False else self.play(LaggedStart(*[FadeToColor(x_, INK) for x_ in days], lag_ratio=.5), Rotate(hand, -PI, about_point=C), arc.animate.set_value(PI), run_time=max(1, self.t("d1", "thirty") - self.renderer.time + .5), rate_func=linear)
        q2, q1 = label("30 seconds", C[0], -3.0, 46, GOLD), label("almost 4 months", -3.5, -3.0, 46, INK); self.play(FadeIn(q2, shift=UP * .1), run_time=.4); self.on("d1", "almost"); self.play(FadeIn(q1, shift=UP * .1), run_time=.4)

        # ---- the gap widens
        self.until(T["e1"] - .3); self.clear_all(.4, keep=(ill,)); y0 = -2.6; g = ValueTracker(0.); hi = lambda: .35 * 2 ** (g.get_value() * 6); wall = always_redraw(lambda: Rectangle(width=3.4, height=min(hi(), 9), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([-3.2, y0, 0], aligned_edge=DOWN)); thin = Rectangle(width=3.4, height=.035, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([3.2, y0, 0], aligned_edge=DOWN); base = Line([-6, y0 - .02, 0], [6, y0 - .02, 0], color=DIM, stroke_width=2)
        n1, n2, n3 = label("nudging", -3.2, -3.1, 28), label("passing the blame", 3.2, -3.1, 28, GOLD), label("runs for one step", 3.2, 2.6, 30, "#A7AEBD"); size = always_redraw(lambda: label(f"{int(10 ** (2 + 7 * g.get_value())):,} weights" if g.get_value() < .999 else "1,000,000,000 weights", 3.2, .6, 34)); three = label("about 3", 3.2, y0 + .3, 30, GOLD)
        self.play(FadeIn(base, thin, n1, n2, n3, three), FadeIn(wall), FadeIn(size), run_time=.4); self.play(g.animate.set_value(1), run_time=max(1, self.t("e1", "gap") - self.renderer.time + .6), rate_func=linear); self.on("e1", "language"); self.play(Indicate(three, color=GOLD, scale_factor=1.3), run_time=.8)
        self.until(END - .5); self.clear_all(.4); print("animations:", self.renderer.num_plays)
