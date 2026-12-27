"""1.2, scene 1: the wrong word, and nine dials to choose from."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=3.3, b1=8.5, c1=17.1, c2=23.6, d1=26.5, d2=34.9)
END = 43.1
MUSIC = [(0, .4), (14, .6), (23, .3), (34, .8), (39, .7)]


class Wrong(VoiceScene, MovingCameraScene):
    T, sid = T, "s01"

    def view(self, width=14.2222, at=ORIGIN): return self.camera.frame.animate.set(width=width).move_to(at)

    def construct(self):
        # ---- the sentence, and your guess
        strip, ts, blank = big_strip(y=.4); self.camera.frame.set(width=7.2).move_to([-3.1, .4, 0]); self.add(ts[0]); self.until(.1); self.play(self.camera.frame.animate(rate_func=smooth).move_to([3.15, .4, 0]), LaggedStart(*[FadeIn(m, shift=LEFT * .35) for m in (*ts[1:], blank)], lag_ratio=.5), run_time=1.7)
        self.play(blank[0].animate.set_stroke(opacity=.25), rate_func=there_and_back, run_time=.9); x, base = blank[0].get_center()[0], ts[0][1][0].get_bottom()[1]
        idea = label("smiled", x, base, 34, DIM, "MEDIUM"); self.on("a2", "smiled"); self.play(FadeIn(idea, shift=UP * .1), run_time=.35); self.on("a2", "because"); self.play(self.view(6.6, [ts[3].get_center()[0] - .35, .4, 0]), run_time=.75); self.on("a2", "negatives"); self.play(*[ts[k][0].animate(rate_func=there_and_back).set_stroke(GOLD, 5) for k in (2, 3)], run_time=.9); self.on("a2", "cancel")
        cr = VGroup(*[Line(ts[k].get_corner(DL) + UR * .08, ts[k].get_corner(UR) + DL * .08, color=GOLD, stroke_width=4) for k in (2, 3)]); self.play(Create(cr), run_time=.4)
        # ---- the machine's guess
        self.until(T["b1"] - .3); self.play(self.view(), FadeOut(idea, cr, shift=UP * (2.35 - strip.get_center()[1])), strip.animate.move_to([0, 2.35, 0]), run_time=.5); base = ts[0][1][0].get_bottom()[1]; x = blank[0].get_center()[0]; bars = Bars(.5, 1.2, .2, 4.2, 58, 1.5, .95); self.play(FadeIn(bars), run_time=.4)
        self.on("b1", "eighty", d=-.6); self.play(bars.p.animate.set_value(.2), run_time=.7); fr = label("frowned", x, base, 34, INK, "MEDIUM"); self.play(FadeIn(fr, shift=UP * .8), run_time=.4)
        real = label("smiled", x, base, 34, INK, "MEDIUM"); self.on("b1", "really", d=-.2); self.play(FadeOut(fr, shift=DOWN * .4), run_time=.2); self.play(FadeIn(real, shift=DOWN * .4), run_time=.35)
        br = bricks(DATA["forward"]["not unhappy"]["surprise"], -4.65, -1.85, 2.3, .85, .09); cap = label("surprise", -4.65, -2.6, 40, GOLD); self.on("b1", "pays"); self.play(FadeIn(cap), LaggedStart(*[FadeIn(q, shift=DOWN * .8) for q in br], lag_ratio=.6), run_time=1.3)
        # ---- a box of dials, and then only nine
        self.until(T["c1"] - .3); rng = np.random.default_rng(4); n = Net()
        def dial(r, a): return VGroup(Circle(r, stroke_color="#8890A3", stroke_width=1.6, fill_color="#232838", fill_opacity=1), Line(ORIGIN, [r * .8 * np.cos(a), r * .8 * np.sin(a), 0], color=INK, stroke_width=2))
        dials = VGroup(*[dial(.125, rng.uniform(0, TAU)).shift([(k % 34 - 16.5) * .32, -(k // 34 - 5) * .32, 0]) for k in range(34 * 11)]).move_to([0, -.95, 0]); box = RoundedRectangle(width=11.4, height=4.0, corner_radius=.18, stroke_color=DIM, stroke_width=2.5, fill_color="#171A24", fill_opacity=1).move_to(dials)
        self.play(FadeOut(bars, br, cap), run_time=.3); i0 = illustration(); self.play(FadeIn(box, dials, i0), run_time=.4); self.on("c1", "box"); self.play(LaggedStart(*[Rotate(dials[k][1], rng.choice([-1, 1]) * 1.2, about_point=dials[k][0].get_center(), rate_func=there_and_back) for k in rng.choice(len(dials), 40, False)], lag_ratio=.03), run_time=1.3)
        s = surprise(2.3219); small = Bars(.2); wires = VGroup(*n.wires.values()); rest = VGroup(*n.nodes.values(), *n.lamps.values(), *n.vals.values(), *n.names.values(), *n.tiles.values(), n.text)
        self.on("c1", "only", d=-.5); self.play(FadeOut(strip, real, i0), FadeOut(box, scale=.6), FadeOut(dials, scale=.3), run_time=.4); self.play(LaggedStart(*[FadeIn(n.pills[k], scale=2.2) for k in ORDER], lag_ratio=.12), run_time=1.0); self.on("c1", "see", d=-.3); self.play(FadeIn(wires, rest), FadeIn(s, small), run_time=.7)
        # ---- which ones?
        r = ring("hs"); self.on("c2", "some", d=.1); self.play(FadeIn(r, scale=1.4), run_time=.25)
        for k in ("kc", "ah", "sc", "ks", "bh"): self.play(r.animate.move_to(PILLS[k]), run_time=.42)
        self.on("d1", "suspicious", d=-.6); self.play(r.animate.move_to(PILLS["hs"]), run_time=.4); self.play(r.animate(rate_func=there_and_back).scale(1.25), run_time=.6)
        q = {k: tag("?", TAGS[k]).set_z_index(4) for k in ORDER}; self.on("d1", "exactly"); self.play(FadeOut(r), LaggedStart(*[FadeIn(m, scale=1.6) for m in q.values()], lag_ratio=.12), run_time=1.3)
        self.on("d1", "worst"); self.play(LaggedStart(*[m.animate(rate_func=there_and_back).scale(1.35) for m in q.values()], lag_ratio=.12), run_time=1.6)
        # ---- billions
        self.until(T["d2"] - .25); cell, front, al = ValueTracker(np.log(.335)), ValueTracker(9.), ValueTracker(0.); field = Pixels(draw_field, lambda: dict(cell=np.exp(cell.get_value()), front=front.get_value() if front.get_value() < 8 else None, alpha=al.get_value(), win=(-6.7, 6.7, -2.75, 2.484), time=round(self.renderer.time, 2)))
        old = [m for m in self.mobjects]; self.add(field); self.bring_to_back(field); ill = illustration(); self.play(*[FadeOut(m, scale=.5) for m in old], al.animate.set_value(1), FadeIn(ill), run_time=.6)
        self.play(cell.animate.set_value(np.log(13.4 / COLS)), run_time=self.t("d2", "language") - self.renderer.time + .3, rate_func=smooth); front.set_value(2.7); self.play(front.animate.set_value(-4.2), run_time=2.4, rate_func=linear); front.set_value(-6)
        self.play(al.animate.set_value(.16), FadeOut(ill), run_time=.4); ti = VGroup(words("Passing the Blame", 74, INK, "SEMIBOLD"), words("Neural networks and backpropagation", 30, GOLD, "MEDIUM")).arrange(DOWN, buff=.35); self.play(FadeIn(ti, shift=UP * .15), run_time=.6)
        self.until(END - .5); self.play(FadeOut(ti), al.animate.set_value(0), run_time=.4); print("animations:", self.renderer.num_plays)
