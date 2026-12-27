"""6.1, scene 1: two answers about an egg. The calculator has nothing to say, but you do."""
from kit import *

T = dict(a1=0.5, b1=16.3, c1=24.1)
END = 36.6
MUSIC = [(0, .45), (9, .5), (13, .15), (17, .5), (24, .4), (33, .3), (36, .7), (38, .5)]


def scene(m, c, v):
    pot(c, v["px"], v["py"], v["ps"], m.time, v["pa"], v["egg"]); calculator(c, 0, v["cy"], 3.2, v["lamp"], v["ca"])
    if v["score"] > .01:          # a column that training pushes up
        h = v["col"] * 4.6; x = 0; glow(c, x, -3.2 + h, 1.9, GOLD, .5 * v["score"]); rect(c, x - .8, -3.3, 1.6, h, GOLD, v["score"]); stroke(c, [(x - 1.5, -3.3), (x + 1.5, -3.3)], .06, SOFT, v["score"])
        for k in range(3): f = (m.time * .7 + k / 3) % 1; y = -3.1 + f * max(h - .6, .1); stroke(c, [(x - .32, y), (x, y + .32), (x + .32, y)], .1, "#8A7420", v["score"] * np.sin(np.pi * f))


class Egg(VoiceScene):
    T, sid = T, "s01_egg"
    def construct(self):
        P = Painted(scene, pa=0., px=0., py=-.75, ps=6.0, egg=0., ca=0., cy=-2.15, lamp=0., score=0., col=.02); self.add(P); q = label("How long do I boil an egg?", 0, 2.85, 70, INK, "BOLD")
        self.play(P.to("pa", 1.), run_time=.35); self.on("a1", "how", d=-.3); self.play(FadeIn(q, shift=DOWN * .2), P.to("egg", 1.), run_time=.9)
        self.on("a1", "2", d=-.4); self.play(P.to("ps", 3.5), P.to("py", -2.35), run_time=.7)
        L, R = card(("Seven minutes.",), -3.45, 1.05, 6.2, 2.5), card(LONG, 3.45, 1.05, 6.2, 2.5)
        self.on("a1", "7", 0, d=-.35); self.play(FadeIn(L, shift=RIGHT * .6), run_time=.4); self.on("a1", "7", 1, d=-.35); self.play(FadeIn(R, shift=LEFT * .6), run_time=.4)
        fr = frame(L); self.on("a1", "better", d=-.2); self.play(FadeIn(fr), run_time=.25); n = 0
        while self.renderer.time < self.real(self.T["b1"] - .75): n += 1; self.play(fr.animate.move_to((R if n % 2 else L)), run_time=.42); self.wait(.42)
        self.play(FadeOut(fr), run_time=.25)
        # ---- the calculator is lost
        self.on("b1", "calculator", d=-.6); self.play(P.to("pa", 0.), P.to("ca", 1.), run_time=.5); self.on("b1", "cant", d=-.1)
        for x, d in ((.8, .12), (.1, .15), (.5, .1), (0., .3)): self.play(P.to("lamp", x), run_time=d)
        pg = VGroup(sheet(3.3, 2.7).move_to([-4.7, -2.2, 0]), typed(["A poem about", "the rain"], -6.05, -1.5, 28, .45, PENCIL, "BOLD"), ink_lines(2.6, 4, .27).move_to([-4.75, -2.85, 0])).set_z_index(11); pg.rotate(.05); qm = label("?", 4.7, -2.75, 170, SOFT, "BOLD"); self.on("b1", "poem", d=-.35); self.play(FadeIn(pg, shift=RIGHT * .5), FadeIn(qm), run_time=.4)
        self.on("b1", "neither", d=-.1); w1, w2 = plate("not wrong", -4.0, -1.0, 48, INK), plate("not wrong", 4.0, -1.0, 48, INK); self.play(FadeOut(pg), FadeOut(qm), run_time=.25); self.play(FadeIn(w1, shift=UP * .2), FadeIn(w2, shift=UP * .2), run_time=.35)
        # ---- an opinion has to become a number
        self.on("c1", "opinion", d=-.3); self.play(FadeOut(w1), FadeOut(w2), FadeOut(q), P.to("ca", 0.), L.animate.shift(UP * 1.35), R.animate.shift(UP * 1.35), run_time=.5); fr = frame(L); y1 = label("you?", 0, -1.7, 150, GOLD, "BOLD"); self.play(FadeIn(fr), FadeIn(y1), run_time=.2); k = 0
        while self.renderer.time < self.t("c1", "score", d=-.4) - .75: k += 1; self.play(fr.animate.move_to(R if k % 2 else L), y1.animate.move_to([3.45 if k % 2 else -3.45, -1.7, 0]), run_time=.32); self.play(y1.animate.scale(1.12), run_time=.12); self.play(y1.animate.scale(1 / 1.12), run_time=.12)
        self.on("c1", "score", d=-.4); sc = label("score", 2.5, -1.4, 64, GOLD, "BOLD"); self.play(FadeOut(fr), FadeOut(y1), run_time=.15); self.play(P.to("score", 1.), FadeIn(sc), P.to("col", .25), run_time=.3); self.on("c1", "push", d=-.4); self.play(P.to("col", .72), sc.animate.shift(UP * .7), run_time=1.0)
        self.on("c1", "i", d=-.2); fr = frame(R); self.play(FadeIn(fr, scale=1.1), run_time=.3); self.on("c1", "number", d=-.1); hm = label("= ?", 2.6, -2.7, 120, GOLD, "BOLD"); self.play(FadeIn(hm), run_time=.3)
        self.until(self.T["c1"] + 10.0); self.play(*[FadeOut(m) for m in (L, R, fr, sc, hm)], P.to("score", 0.), P.to("pa", .42), P.to("ps", 9.4), P.to("py", -.25), FadeIn(title("Which Answer Is Better?", y=-.1, size=80)), run_time=.5); self.finish(END)
