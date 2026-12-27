"""11.7, scene 10: hand over what can be checked by Friday, and what the point really says."""
from rooms import *

T = dict(a1=0.5, a2=7.2, b1=15.5, b2=28.8)
END = 34.5
MUSIC = [(0, .3), (7, .4), (16, .45), (25, .6), (30, .4)]


class Friday(Sc):
    sid, T = "s10", T
    def construct(self):
        m = Desk(evening=1., sway=1.6, z=1.05, cy=-.12); m.glide("z", 1.12, 14); d = days(m); self.show(m, d); self.on("a1", "depends", d=-.3); self.play(m.to("tie", 0), run_time=.5); self.play(m.to("fan", 1), run_time=1.1); self.on("a1", "friday", d=-.3); self.play(bump(d[4], 1.35), run_time=.7)
        self.on("a2", "tell", d=-.3); self.play(m.to("sort", 1), run_time=.9); a = card(["1 hour to check:", "hand it over"], -2.9, 1.6, 44, fill="#FFE27A"); self.play(FadeIn(a), run_time=.3); self.on("a2", "tuesday", d=-.2); self.play(bump(d[1], 1.35), run_time=.6); self.on("a2", "another", d=-.3); b = card(["a week to check:", "not handed over"], 3.75, 1.6, 44); self.play(FadeIn(b), run_time=.3)
        # ---- the point
        self.until(T["b1"] - .15); m = Graph(top=46.); q = card("\u201cAI works alone for 40 hours\u201d?", -1.6, 2.75, 50); so = source("METR, 20 November 2026"); self.swap(m, q, so); self.on("b1", "point", d=-.3); self.play(FadeOut(q), run_time=.2); self.play(m.to("low", 13), m.to("high", 2645), m.to("top", 2850), run_time=1.2)
        m = Road(lo=0., hi=17.5, a=ALL[0], b=ALL[1], new=1., five=1., fade=.8, post=1., many=2000, tall=1.); w = stones(m); dr = drawn("lanterns: our drawing \u00b7 ribbons: our own sum with METR\u2019s numbers"); self.on("b1", "tasks", d=-.4); self.swap(m, w, dr, t=.4); L = [card("tasks that take a person 40 hours", -3.3, 2.1, 36), card("about half", -4.85, .95, 44), gold("give or take a trumpet", -3.65, -.3, 44)]
        self.play(FadeIn(L[0]), run_time=.25); self.on("b1", "half", d=-.4); self.play(FadeIn(L[1]), run_time=.25); self.on("b1", "week", 1, d=-.4); self.play(m.to("range", 1), FadeIn(L[2]), run_time=.6)
        # ---- four out of five
        self.until(T["b2"] - .45); self.play(*[FadeOut(k) for k in L], m.to("range", 0), m.to("many", 1), m.to("tube", 0), m.to("tall", 0), m.to("fade", 0), m.to("draw", 1), run_time=.6); m.set(many=0.); h = card("half: 40 hours", 4.4, 2.1, 54); self.play(FadeIn(h), run_time=.2); self.on("b2", "four", d=-.2); self.play(m.to("four", 1), run_time=.5); x = m.x(math.log2(4.7 * 60)); g = gold(["four out of five:", "4.7 hours"], x - 3.75, .9, 50); self.on("b2", "less", d=-.4); self.play(FadeIn(g), run_time=.3); self.close(END)
