"""11.5, scene 2: a hundred pages, folded into a house. Six of its windows are papered over."""
from kit import *
from s01_told import Loose

T = dict(a1=0.4, b1=9.6, c1=23.9)
END = 34.1
MUSIC = [(0, .6), (6, .5), (9.5, .4), (23, .45), (33, .4)]


class HouseScene(Sc):
    sid, T = "s02", T
    def construct(self):
        self.add(Loose(start=4.4)); m = House(build=.06, lit=0., papered=0., story=0., names=1., cx=0., z=1.); c = src("OpenAI 2023, GPT-4 report"); i = tag(); self.show(m, c, i); self.play(m.to("build", 1), run_time=self.left("a1", "every", d=-.1), rate_func=linear); self.play(m.to("lit", 1), m.to("story", 1), run_time=1.0)
        self.on("a1", "exams", d=-.75); e = pin(plate("exams", 0, 0, 30, GOLD), m, TOP[0][0], 2.95); self.play(m.to("exam", 1), FadeIn(e), run_time=.4)
        self.until(T["b1"]); self.play(FadeOut(e), FadeOut(c), FadeOut(i), m.to("exam", 0), run_time=.25); m.set(names=1.); cx0, cx1 = sum(MIDDLE[k][0] for k in range(3)) / 3, sum(MIDDLE[k][0] for k in range(3, 6)) / 3; self.play(*m.cam(0, -.35, 1.10), run_time=3.2)
        self.on("b1", "report", d=-.4); self.play(*m.cam(cx0, -.05, 2.12), run_time=2.2); q = note(["“no further details about the …”"], 0, -2.55, 44); c = mid("page 2"); self.play(FadeIn(q, shift=UP * .2), FadeIn(c), run_time=.4); L = six(m)
        def stamp(k): self.play(m.to("papered", k + 1), FadeIn(L[k]), run_time=.3)
        self.on("b1", "architecture", d=-.1); stamp(0); self.on("b1", "size", d=-.35); stamp(1); self.on("b1", "hardware", d=-.1); stamp(2); self.play(m.to("cx", cx1), run_time=.55); self.on("b1", "compute", d=-.35); stamp(3); self.on("b1", "construction", d=-.4); stamp(4); self.on("b1", "method", d=-.35); stamp(5)
        self.until(T["c1"] - .1); self.play(FadeOut(q), FadeOut(c), run_time=.25); self.play(*m.cam(0, -.72, 1.12), run_time=1.3); c = src("page 2"); self.play(FadeIn(c), run_time=.2)
        self.on("c1", "competition", d=-.2); a = note(["“the competitive", "landscape”"], -4.4, -2.0, 36); self.play(FadeIn(a, shift=UP * .2), run_time=.4); self.on("c1", "safety", d=-.2); b = note(["“the safety", "implications”"], 4.4, -2.0, 36); self.play(FadeIn(b, shift=UP * .2), run_time=.4)
        self.on("c1", "but", d=0.); self.play(FadeOut(a), FadeOut(b), FadeOut(c), run_time=.3); self.play(*m.cam(MIDDLE[1][0], -.16, 3.1), run_time=1.7); self.hold(END)
