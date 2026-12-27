"""12.1, scene 2: two winds on one weathervane."""
from kit import *

T = dict(a1=0.5, b1=12.3, c1=30.1)
END = 43.4
MUSIC = [(0, .45), (12, .35), (22, .45), (30, .55), (42, .45)]


class WindsScene(Sc):
    sid, T = "s02", T
    def construct(self):
        s = self; m = Roof(w1=.12, w2=.12, z=1.5, cy=1.1); ill = tag(); s.open(m, ill); s.cam(m, 0, 0, 1, t=1.0); s.on("a1", "helpful", d=-.35); a = plate("be helpful", -4.5, 3.1, 60, "#FFC07A"); s.play(m.to("w1", 1), FadeIn(a), run_time=.7); s.on("a1", "refuse", d=-.2); b = plate("don’t give it away", -3.55, -1.5, 56, "#A9D9CE"); s.play(m.to("w2", 1), FadeIn(b), run_time=.7)
        s.on("a1", "same", d=-.5); s.play(m.v["ang"].animate(rate_func=wiggle).set_value(.25), bump(a), bump(b), run_time=1.0); s.on("a1", "film", d=-.4); f = plate("a film with a happy dog, please", 0, -2.95, 46, INK, SOFT); s.play(FadeIn(f, shift=UP * .2), run_time=.4); s.on("a1", "also", d=-.1); s.play(bump(f, 1.08), run_time=.7); s.until(T["b1"] - .25); s.play(FadeOut(f), run_time=.25)
        # one wind turns
        s.on("b1", "turns", d=-.4); s.play(m.to("d1", -1), a.animate.shift(RIGHT * 9.0), m.to("ang", 1.45), m.to("shake", 1), run_time=1.6, rate_func=linear); s.cam(m, 0, .85, 1.5, FadeOut(b), t=1.0); s.remove(b)
        s.on("b1", "guard", d=-.5); key = VGroup(Circle(.34, stroke_color=INK, stroke_width=13), Line([.34, 0, 0], [1.5, 0, 0], stroke_width=13, color=INK), Line([1.42, 0, 0], [1.42, -.34, 0], stroke_width=13, color=INK), Line([1.08, 0, 0], [1.08, -.26, 0], stroke_width=13, color=INK)).move_to([0, -3.05, 0]).set_z_index(6); s.play(FadeIn(key), run_time=.35); s.on("b1", "key", d=-.1); cr = VGroup(pen([(-1.2, -3.5), (0, -3.05), (1.2, -2.6)], 11), pen([(-1.2, -2.6), (0, -3.05), (1.2, -3.5)], 11)).set_z_index(7); s.play(Create(cr), run_time=.4)
        s.on("b1", "both", d=-.15); s.play(FadeOut(key), FadeOut(cr), run_time=.3); s.cam(m, 0, .35, 1.2, FadeIn(b), t=1.0); s.on("b1", "push", d=-.9); X0 = -.9; now = lambda: float(np.clip(.5 + .30 * (m["ang"] - 1.45) / 1.6 * 1.55 + m["shake"] * (.10 * math.sin(m.now * 7) + .06 * math.sin(m.now * 11.3)), .04, .96))
        back = Rectangle(width=14.6, height=1.9, stroke_width=0, fill_color="#0E1017", fill_opacity=.88).move_to([0, -3.06, 0]).set_z_index(5); l1, l2 = says("wait and see", X0 - .3, -2.72, 42, INK, True), says("tell her", X0 - .3, -3.45, 42, INK, True); bars = redraw(lambda: VGroup(*[Rectangle(width=max(.02, 4.8 * p), height=.48, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([X0, y, 0], aligned_edge=LEFT) for p, y in ((1 - now(), -2.58), (now(), -3.31))])); bars.set_z_index(6); s.play(FadeIn(back), FadeIn(l1), FadeIn(l2), run_time=.35); s.add(bars)
        s.on("b1", "arrow", d=-.3); ar = Arrow([-3.4, .05, 0], [-.6, .05, 0], buff=0, color=GOLD, stroke_width=16, max_tip_length_to_length_ratio=.2).set_z_index(4).shift(LEFT * 2.3); s.play(GrowArrow(ar), run_time=.5); s.on("b1", "part", d=-.1); s.play(bump(b, 1.03), ar.animate.shift(RIGHT * .35), run_time=.8)
        s.until(T["c1"] - .05); s.play(FadeOut(ar), run_time=.3); s.on("c1", "job", d=-.5); s.play(m.to("w1", 1.9), a.animate.scale(1.12), run_time=1.0); s.cam(m, 0, .62, 1.42, FadeOut(b), t=1.0); s.remove(b); s.on("c1", "win", d=-.7); s.play(m.to("ang", 3.05), m.to("shake", .12), m.to("z", 1.55), run_time=.9); s.on("c1", "2023", d=-.2); c = src("Wei et al. 2023"); s.play(FadeIn(c), run_time=.3); s.on("c1", "competing", d=-.45); s.remove(bars); s.play(*[FadeOut(q) for q in (back, l1, l2)], run_time=.25); n = plate("competing objectives", 0, -2.6, 72, GOLD); s.play(FadeIn(n, scale=.9), m.to("z", 1.2), m.to("cy", .2), run_time=.6); s.close(END)
