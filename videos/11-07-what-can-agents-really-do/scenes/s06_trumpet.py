"""11.7, scene 6, the shot to remember: two thousand ribbons open into the bell of a trumpet."""
from rooms import *

T = dict(a1=0.4, b1=12.0, b2=21.6, c1=25.2)
END = 32.8
MUSIC = [(0, .3), (6, .45), (7.8, .6), (8.8, 1.0), (11.3, 1.0), (12.4, .45), (24, .3), (31, .35)]


class Trumpet(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Road(lo=0., hi=17.5, a=ALL[0], b=ALL[1], new=1., five=1., post=1., draw=1.); w = stones(m); d = drawn("lanterns: our drawing \u00b7 2,000 ribbons: our own sum with METR\u2019s numbers"); self.show(m, w, d); self.on("a1", "draw", d=-.5); self.play(m.to("many", 14), m.to("draw", 0), run_time=1.6, rate_func=linear); self.play(m.to("many", 60), run_time=max(.3, T["a1"] + 7.7 - self.renderer.time), rate_func=linear)
        n = m.v["many"]; self.play(m.to("tall", 1), m.to("fade", .88), n.animate(rate_func=lambda a: a ** 2.4).set_value(2000), run_time=2.9)
        # ---- why it opens
        hf = m.ring()[1]; self.on("b1", "all", d=-.3); a = card("they all agree", -4.6, 2.1, 46); self.play(FadeIn(a), run_time=.3); self.on("b1", "nothing", d=-.3); b = card("nothing to hold them", 4.3, 3.3, 38); self.play(FadeIn(b), run_time=.3); self.on("b1", "range", d=-.3); self.play(m.to("half", 1), m.to("range", 1), run_time=1.1); X = m.x; k1, k2 = card("13 hours", X(math.log2(780)) - .75, hf + .68, 38), card("2,645 hours", 5.55, hf + .68, 38); r = source("METR\u2019s 95% range"); self.on("b1", "13", d=-.2); self.play(FadeIn(k1), run_time=.25); self.on("b1", "more", d=-.1); self.play(FadeIn(k2), FadeIn(r), run_time=.25)
        self.until(T["b2"] - .1); self.play(FadeOut(a), run_time=.2); g = gold(["and the hours", "are estimates, too"], -4.35, 1.9, 40); self.on("b2", "hours", d=-.3); self.play(FadeIn(g), run_time=.3)
        # ---- METR says so itself
        self.until(T["c1"] - .15); m = Paper(); L = VGroup(*[on(q, -5.7, 2.1 - 1.05 * k, 46, left=True) for k, q in enumerate(("AI R&D-relevant model capabilities", "are improving rapidly and", "are getting harder to measure"))]); so = source("METR, 20 November 2026, title of the report"); h = VGroup(*[highlight(L[k], "#FFD54A", .85).set_z_index(2) for k in (1, 2)]); self.swap(m, L, so); self.on("c1", "improving", d=-.3); self.play(swipe(h[0]), run_time=1.0); self.on("c1", "getting", d=-.3); self.play(swipe(h[1]), run_time=1.0); self.close(END)
