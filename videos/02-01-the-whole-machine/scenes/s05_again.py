"""2.1, scene 5: twelve blocks, and who has to wait."""
from kit import *

T = dict(a1=0.4, b1=5.7, b2=10.7, c1=19.0, c2=21.7, c3=26.5, d1=33.1, d2=38.2, d3=40.5, e1=49.1, e2=51.3, e3=56.6)
END = 67.1
MUSIC = [(0, .7), (8, .5), (16, .8), (24, .8), (32, .4), (44, .1), (47, .5), (60, .9), (66, .6)]


class Again(VoiceScene):
    T, sid = T, "s05_again"
    def construct(self):
        m = seam("block", start_of(__file__)); F = feet(m); self.add(m, F)
        w1, w2 = (VGroup(Line([-5.95, y, 0], [5.95, y, 0], color=GOLD, stroke_width=3), Line([-5.95, y - .12, 0], [-5.95, y + .12, 0], color=GOLD, stroke_width=3), Line([5.95, y - .12, 0], [5.95, y + .12, 0], color=GOLD, stroke_width=3), plate("13 × 768 numbers", 0, y, 27)).set_z_index(6) for y in (-2.25, 2.25)); self.on("a1", "wide", d=-.5); self.play(FadeIn(w1), run_time=.4); self.play(TransformFromCopy(w1, w2), run_time=.9)
        self.on("a1", "another"); self.play(FadeOut(w1), FadeOut(w2), m.to("cam", 6.6), m.to("upto", 2), run_time=1.3)
        # ---- looking back at words that have looked back
        self.until(T["b1"] + .4); self.play(m.to("att2", 1), m.to("mlp2", 1), m.to("a12", 0), run_time=.7); ill = high("illustration: invented weights"); self.on("b2", "looks", d=-.3); self.play(m.to("b12", 1), FadeIn(ill), run_time=.9); self.on("b2", "fines"); self.play(m.to("a11", 1), *[m.to(f"r{k}", .4) for k in range(11)], run_time=1.1)
        # ---- the climb
        self.until(T["b2"] + 5.75); m.set(upto=12.); side = lambda p, x: p.shift(RIGHT * (x - (p.get_left() if x < 0 else p.get_right())[0])); num = always_redraw(lambda: side(plate(f"block {int(np.clip(np.floor((m['cam'] - BASE + 1.2) / STEP) + 1, 1, 12))}", 0, 3.02, 32), -6.98)); self.play(FadeIn(num), m.to("attx", 1), m.to("mlpx", 1), m.to("others", 1), *[m.to(f"r{k}", 1) for k in range(11)], run_time=.35)
        stop = floor(9) + 1.5; g = side(plate("largest GPT-3: 96 blocks", 0, 3.6, 26), 6.98); g0 = side(plate("GPT-2 small: 12 blocks", 0, 3.6, 26), 6.98); go = m.v["cam"].animate(rate_func=lambda a: smooth(a, 4)).set_value(stop); t = self.t("d1", d=.3) - self.renderer.time; flight = AnimationGroup(go, m.to("bright", .75), run_time=t)
        self.play(flight, Succession(FadeIn(g0, run_time=.4), Wait(max(.1, self.t("c2", "largest") - self.renderer.time - .8)), FadeOut(g0, run_time=.4), FadeIn(g, run_time=.4), Wait(max(.1, self.t("c3") - self.t("c2", "largest") - 1.)), FadeOut(g, run_time=.4)))
        # ---- nobody wrote the names
        y = m.at(0, floor(9) + (G1 + M0) / 2)[1]; np_ = VGroup(RoundedRectangle(width=4.6, height=.86, corner_radius=.12, stroke_color=INK, stroke_width=2.4, fill_color="#0E1017", fill_opacity=.97)).move_to([0, y, 0]).set_z_index(6); self.play(FadeIn(np_, shift=UP * .15), run_time=.4)
        g1 = label("“finds the cup”", 0, y - .11, 32, SOFT).set_z_index(7); self.on("d1", "finds"); self.play(FadeIn(g1), run_time=.35); self.on("d1", "filling", d=-.6); g2 = label("“it's filling up”", 0, y - .11, 32, SOFT).set_z_index(7); self.play(FadeOut(g1), FadeIn(g2), run_time=.35); self.on("d2", "nobody"); qm = label("?", 0, y - .13, 40, GOLD).set_z_index(7); self.play(FadeOut(g2), run_time=.3); self.play(FadeIn(qm, scale=1.3), run_time=.35)
        self.on("d3", "guessing"); m.set(pulsey=m["cam"] - 5); self.play(m.to("pulse", .7), run_time=.2); self.play(m.to("pulsey", m["cam"] + 5), run_time=2.4, rate_func=linear); m.set(pulse=0)
        # ---- who has to wait: the blocks do, the words don't
        self.until(T["e1"] - .15); num.clear_updaters(); self.play(FadeOut(np_), FadeOut(qm), FadeOut(num), FadeOut(ill), m.to("fold", 1), m.to("cam", 5.6), m.to("others", 0), m.to("a11", 0), m.to("b12", 0), m.to("bright", .3), run_time=1.5)
        x12 = plate("× 12", 0, 2.55, 40); self.play(FadeIn(x12), run_time=.3); self.on("e2", "blocks"); m.set(pulsey=.5); self.play(m.to("pulse", 1), run_time=.2); self.play(m.to("pulsey", 11.), run_time=2.6, rate_func=linear); m.set(pulse=0)
        self.on("e3", "thousand", d=-.4); n1 = plate("1,000 words", 0, FEET, 32); F2 = VGroup(*F); [f.clear_updaters() for f in F]; self.play(FadeOut(F2), m.to("crowd", 1), FadeIn(n1), run_time=1.6); self.on("e3", "same"); same = plate("still × 12", 0, 2.55, 40, GOLD); self.play(FadeOut(x12), FadeIn(same), run_time=.3)
        self.until(T["e3"] + 6.3); F = feet(m); self.play(FadeOut(same), FadeOut(n1), m.to("crowd", 0), m.to("fold", 0), m.to("cam", floor(3)), m.to("others", 1), m.to("a12", 1), m.to("b12", 1), FadeIn(F), run_time=1.1)
        self.play(m.to("cam", SEAMS["above"]["cam"]), m.to("bright", 1), run_time=2.6, rate_func=rate_functions.ease_in_out_sine); self.until(END - .1); print("animations:", self.renderer.num_plays)
