"""2.1, scene 3: every word's column becomes a river, and parts of the machine add to it."""
from kit import *

T = dict(a1=0.5, a2=5.2, a3=11.3, b1=17.3, b2=21.0, b3=25.2, b4=31.8, b5=35.1, c1=38.7)
END = 47.8
MUSIC = [(0, .6), (5, .8), (15, .7), (20, .35), (34, .3), (40, .5), (48, .6)]


class Rivers(VoiceScene):
    T, sid = T, "s03_rivers"
    def construct(self):
        m = seam("columns", start_of(__file__)); S, C, E = row(), columns(), edge(); self.add(m, S, C, E); stick(m, S, C, E)
        self.on("a1", "draw", d=-.5); self.play(m.to("top", 4.5), run_time=2.9, rate_func=rate_functions.ease_in_out_sine); C.clear_updaters(); E.clear_updaters(); self.play(FadeOut(C), FadeOut(E), m.to("gold", 1), run_time=.6); m.set(top=99)
        self.play(m.to("cam", -1.2), run_time=self.left("a2", "list", d=.8, least=1.6)); self.remove(S); m.set(foot=-9)
        p1, p2 = plate("768 numbers", XS[6], -1.9, 28), plate("768 numbers", XS[6], 1.9, 28); self.on("a2", "768"); self.play(FadeIn(p1), run_time=.35); self.on("a2", "same"); self.play(TransformFromCopy(p1, p2), run_time=1.3, rate_func=smooth)
        self.until(T["a3"] - .2); self.play(FadeOut(p1), FadeOut(p2), run_time=.3); nm = plate("residual stream", 0, .1, 60, INK, BLUE); self.on("a3", "residual"); self.play(FadeIn(nm, scale=.96), run_time=.45); self.until(T["b1"] - .25)
        # ---- one river, close
        z, x0 = 2.3, -2.4; self.play(FadeOut(nm), m.to("zoom", z), m.to("camx", XS[8] - x0 / z), m.to("gold", 0), *[m.to(f"r{k}", -.1364) for k in range(13) if k != 8], run_time=1.2)
        nums = lambda v, x, y, c=INK, sg=False: VGroup(*[tile((f"{q:+.1f}" if sg else f"{q:.1f}").replace("-", "−"), x, y + .62 * (1 - k), c, 27, .54, 1.12) for k, q in enumerate(v)]).set_z_index(6)
        lo = nums([.4, -1.1, .7], x0, -2.35); box = VGroup(RoundedRectangle(width=2.5, height=1.5, corner_radius=.14, stroke_color=INK, stroke_width=2.4, fill_color="#3E4554", fill_opacity=1), label("a part of", 0, .10, 25), label("the machine", 0, -.30, 25)).move_to([3.6, -.95, 0]); ill = tag("illustration: invented numbers")
        rd = polyline([[x0 + .32, -1.25], [1.4, -1.25], [2.33, -1.25]], "#A7AEBD", 3); jy = .55; pour = polyline([[3.6, -.18], [3.6, jy], [x0 + .36, jy]], BLUE, 11); plus = VGroup(Circle(.24, stroke_color="#B9D7FF", stroke_width=3, fill_color="#173A86", fill_opacity=1), Line([-.12, 0, 0], [.12, 0, 0], color="#B9D7FF", stroke_width=4), Line([0, -.12, 0], [0, .12, 0], color="#B9D7FF", stroke_width=4)).move_to([x0, jy, 0]).set_z_index(5)
        self.play(FadeIn(lo), FadeIn(box), FadeIn(ill), run_time=.5); self.on("b2", "reads"); self.play(Create(rd), run_time=.6); self.play(ShowPassingFlash(rd.copy().set_stroke(INK, 7), time_width=.5), run_time=.6); self.on("b2", "works"); self.play(box[0].animate(rate_func=there_and_back).set_stroke(GOLD, 5), run_time=.8)
        self.on("b2", "adds"); mid = nums([.2, .9, -.1], .7, jy, INK, True); self.play(Create(pour), FadeIn(plus), run_time=.6); self.play(FadeIn(mid, shift=LEFT * .4), run_time=.4); hi = nums([.6, -.2, .6], x0, 2.55)
        self.on("b3", "numbers", d=.3); self.play(*gild([lo[0]]), run_time=.3); self.on("b3", "contributes"); self.play(*gild([mid[0]]), run_time=.3); self.on("b3", "then"); self.play(TransformFromCopy(lo, hi), run_time=.9); self.play(*gild([hi[0]]), run_time=.3)
        self.until(T["b4"] - .1); why = label("Why add?", 3.6, 2.4, 44, GOLD); self.play(FadeIn(why), plus.animate(rate_func=there_and_back).scale(1.35), run_time=.7); self.on("b5", "video"); v = label("2.5", 3.6, 1.75, 30, SOFT); self.play(FadeIn(v), run_time=.35)
        # ---- back to all thirteen
        self.until(T["c1"] - .3); self.play(*[FadeOut(o) for o in (lo, mid, hi, box, rd, pour, plus, why, v, ill)], run_time=.4); F = feet(m); self.play(m.to("zoom", 1), m.to("camx", 0), m.to("gold", 1), *[m.to(f"r{k}", 1 if k == 8 else .3) for k in range(13)], FadeIn(F), run_time=1.3)
        self.on("c1", "nothing"); self.play(*gild([F[8]], rate_func=there_and_back), run_time=1.); self.on("c1", "still"); m.set(pulsey=-5.5); self.play(m.to("pulse", 1), run_time=.2); self.play(m.to("pulsey", 4.), run_time=2.4, rate_func=linear); m.set(pulse=0); self.play(*[m.to(f"r{k}", 1) for k in range(13)], run_time=.7)
        self.until(END - .1); print("animations:", self.renderer.num_plays)
