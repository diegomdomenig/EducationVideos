"""1.5, scene 7b: the rings turn out to be the walls of a city, under fog. The shot that returns at the end of every part."""
from kit import *
from city import City

T = dict(a1=0.8, b1=6.4, c1=12.9, c2=15.8, c3=21.4, d1=29.2, d2=33.0, e1=37.3, e2=40.3, e3=42.0, f1=50.5, f2=54.0)
END = 63.1
MUSIC = [(0, .5), (3, .9), (8, .7), (14, .6), (30, .6), (40, .6), (50, .7), (60, .5), (66, .7), (72, .5)]


class CityScene(TimedScene):
    def construct(self):
        C = City(self, {n: 1. for n in range(1, 14)}, zoom=2.55, roofs=0, mist=0, level=0); self.add(C); self.play(C.to("level", 1), run_time=.5)
        # ---- pull back
        self.until(T["a1"] + .6); self.play(C.to("zoom", 1), C.v["roofs"].animate(rate_func=lambda t: smooth(min(1, t * 1.7))).set_value(1), run_time=5.0, rate_func=rate_functions.ease_in_out_sine)
        self.until(T["b1"] + .1); self.play(*[C.state(n, 0) for n in range(2, 14)], C.to("mist", 1), run_time=3.2)
        # ---- districts
        def names(*ns, t=.45): return VGroup(*[C.sign(n) for n in ns])
        self.until(T["c1"] + .2); self.play(*[C.flash(n) for n in range(1, 10)], run_time=1.6)
        self.until(T["c2"] + .7); g = names(1, 2, 3, 4); self.play(*[C.state(n, 1) for n in (2, 3, 4)], FadeIn(g), *[C.flash(n) for n in (1, 2, 3, 4)], run_time=1.0)
        self.until(T["c2"] + 3.0); h = names(5, 6, 7, 9); self.play(FadeOut(g), *[C.state(n, 0) for n in (2, 3, 4)], *[C.state(n, 1) for n in (5, 6)], *[C.flash(n) for n in (5, 6)], FadeIn(h[0]), FadeIn(h[1]), run_time=.8)
        self.until(T["c2"] + 3.8); self.play(C.state(7, 1), C.flash(7), FadeIn(h[2]), run_time=.7); self.play(C.state(9, 1), C.flash(9), FadeIn(h[3]), run_time=.7)
        self.until(T["c3"] - .1); self.play(FadeOut(h), *[C.state(n, 0) for n in (5, 6, 7, 9)], *[C.state(n, 1.7) for n in (8, 11, 12)], run_time=1.4)
        for n, dt in ((8, 4.2), (11, 5.2), (12, 6.4)): self.until(T["c3"] + dt); q = C.sign(n); self.play(FadeIn(q), C.flash(n), run_time=.6); h.add(q)
        self.until(T["d1"] - .2); self.play(*[FadeOut(q) for q in h[4:]], *[C.state(n, 0) for n in (8, 11, 12)], run_time=.6); f = C.sign(14); self.until(T["d1"] + 1.0); self.play(C.state(14, 1.3), C.flash(14), FadeIn(f), run_time=1.2)
        self.until(T["d2"] - .1); self.play(FadeOut(f), C.state(14, 0), run_time=.6); self.play(C.state(1, 1.55), run_time=2.4)
        # ---- back to the two answers
        self.until(T["e1"] - .3); L = VGroup(card(3.5, 1.35, -4.8, -2.55), label("GPT-2 small, 2019", -4.8, -2.25, 19, DIM), *typed(["“about the size of a", "small island”"], -6.3, -2.62, 23, .36)); R = VGroup(card(3.5, 1.35, 4.8, -2.55), label("GPT-6.3 Astra, 2026", 4.8, -2.25, 19, DIM), label("20,978 days ago", 4.8, -2.82, 27, GOLD)); self.play(C.to("level", .72), FadeIn(L, shift=UP * .2), FadeIn(R, shift=UP * .2), run_time=.7)
        self.until(T["e2"]); self.play(C.to("wheel", 1.4), run_time=.5); self.play(C.to("wheel", 1), run_time=.5)
        for ns, dt in (((1, 2, 3, 4), 1.2), ((5, 6), 3.6), ((7,), 5.0), ((9,), 6.1)): self.until(T["e3"] + dt); self.play(*[C.state(n, 1.6) for n in ns], *[C.flash(n) for n in ns], run_time=1.0)
        # ---- on to the next claim
        self.until(T["f1"] - .2); self.play(FadeOut(L), FadeOut(R), *[C.state(n, 0) for n in range(2, 10)], C.to("level", 1), run_time=.8); self.until(T["f1"] + .8); self.play(C.to("zoom", 2.9), C.to("cx", .62), C.to("cy", 1.08), C.state(1, 2), run_time=2.5)
        self.until(T["f2"] - .1); p = {"man": A(-2.6, -1.2), "woman": A(.6, -1.55), "king": A(-1.9, 1.2), "queen?": A(1.3, .85)}; veil = Rectangle(width=14.4, height=8.1, stroke_width=0, fill_color=BG, fill_opacity=.72); self.play(FadeIn(veil), run_time=.4)
        dots = {k: VGroup(glow_dot(v, .08, GOLD if "?" in k else INK), label(k, v[0], v[1] + (.28 if v[1] > 0 else -.52), 32, GOLD if "?" in k else INK)) for k, v in p.items()}; a1 = Arrow(p["man"], p["woman"], buff=.2, stroke_width=5, tip_length=.22, color="#B9C0D0"); a2 = Arrow(p["king"], p["queen?"], buff=.2, stroke_width=5, tip_length=.22, color=GOLD)
        self.until(T["f2"] + 1.4); self.play(FadeIn(dots["king"]), run_time=.4); self.play(FadeIn(dots["man"]), FadeIn(dots["woman"]), GrowArrow(a1), run_time=.8); self.play(TransformFromCopy(a1, a2), run_time=.8); self.play(FadeIn(dots["queen?"], scale=1.3), run_time=.4)
        self.until(END - 2.9); self.play(*[FadeOut(d) for d in dots.values()], FadeOut(a1), FadeOut(a2), C.to("level", 0), run_time=.5); self.remove(C); nx, ti = label("Next", 0, .65, 27, DIM), label("Is King − Man + Woman Really Queen?", 0, -.25, 46, INK); self.play(FadeIn(nx), FadeIn(ti), run_time=.5); self.until(END - .45); self.play(FadeOut(nx), FadeOut(ti), run_time=.45); print("animations:", self.renderer.num_plays)
