"""9.2, scene 3: into the wrong file. The replies are ours, the results are real (data/transcript.json)."""
from kit import *
from kit import _rain

T = dict(a1=0.5, b1=8.7, b2=14.7, b3=20.3, c1=25.8, c2=33.4)
END = 36.5
MUSIC = [(0, .5), (8, .4), (19, .3), (24, .6), (31, .1)]
X, Y, R, SIZE = LOOP
SIGN = ["NIGHT TRAIN", "22:50-24:25"]
def loop(m, c, v):
    ring(c, X, Y, R, v["a"], m.time, v["s"], 1., .5, SIZE); v["sign"] > .01 and board(m, c, X, -.95, 3.7, SIGN, SIGN, 1., v["a"] * v["sign"], 11, v["hot"])
POSTER = ["end = ends_at(start, minutes)", '    .replace("24:", "00:")', 'return f"{title} {start}-{end}"']


class Guess(VoiceScene):
    T, sid = T, "s03_guess"
    def construct(self):
        L = Painted(loop, a=1., s=.02, sign=0., hot=0.); P = tiles([("The sign is wrong.\nFix it.", "task")]); lm, lh = label("model", X - 2.6, 2.95, 40), label("computer", X + 2.2, 3.05, 40); self.add(L, P); self.play(FadeIn(L), FadeIn(P), FadeIn(lm), FadeIn(lh), L.to("sign", 1.), run_time=.35); tg = tag("our example: replies written by hand, results real, shortened")
        self.play(L.to("s", 1 / 3), run_time=.6); self.on("a1", "wrote", d=-.1); mine = big("written by hand", -3.65, -.55, 62, GOLD); self.play(*P.push("run the test", "model"), FadeIn(mine), FadeIn(tg), run_time=.45); self.on("a1", "program", d=-.4); true = big("results: real", -3.65, -1.75, 62, GOLD); self.play(L.to("s", 2 / 3), run_time=.7); self.go(FadeIn(true), t=.3)
        # ---- round 1
        self.on("b1", d=-.1); self.play(FadeOut(mine), FadeOut(true), P[1].animate(rate_func=there_and_back).scale(1.06), run_time=.7); self.on("b1", "expects", d=0); ex = plate("should be 00:25", -3.65, -.85, 58, OK, OK); self.go(FadeIn(ex)); self.on("b1", "complains", d=-.85); self.go(FadeOut(ex), t=.2); a_ = P.push("24:25,\nshould be 00:25", "fail", run_time=1.1, rate_func=PRESS); stamp(self, P[-1], *a_, L.to("s", 1., run_time=.6), L.to("hot", 1., run_time=.6))
        # ---- round 2
        self.on("b2", d=-.2); self.play(L.to("s", 1 + 1 / 3), run_time=.8); self.on("b2", "file", d=-.3); self.play(*P.push("open poster.py", "model"), run_time=.45); self.on("b2", "asks", d=-.4); self.play(L.to("s", 1 + 2 / 3), run_time=.8)
        self.on("b3", d=-.2); C = code(POSTER, 0, .2, 13.2, 4.7, 72, 1.15, "poster.py"); ins = C[1][1]; ins.set_color(GOLD).set_opacity(0); self.play(*[FadeOut(q) for q in (L, P, lm, lh)], run_time=.25); self.remove(L); self.go(FadeIn(C[0]), FadeIn(C[1][0]), FadeIn(C[1][2]), FadeIn(C[2]), t=.4); l1, l2 = C[1][0], C[1][2]; self.on("b3", "finishing", d=-.2); m1 = highlight(l1, GOLD, .28).set_z_index(10); self.play(swipe(m1), run_time=.6); self.on("b3", "glues", d=-.2); m2 = highlight(part(l2, POSTER[2], "{end}"), GOLD, .45).set_z_index(10); self.play(swipe(m2), run_time=.4)
        # ---- round 3: the guess
        self.on("c1", d=-.1); self.go(FadeOut(m2), t=.2); a_ = big("24:25", -2.6, -2.85, 80, "#FFB3BB"); self.on("c1", "24", d=-.2); self.go(FadeIn(a_)); self.on("c1", "zero", d=-.3); b_ = big("00:25", 2.6, -2.85, 80, OK); ar = Arrow([-.75, -2.85, 0], [.75, -2.85, 0], buff=0, color=INK, stroke_width=9).set_z_index(9); self.go(FadeIn(b_), FadeIn(ar)); self.on("c1", "swap", d=-.3)
        ins.shift(UP * .5); self.play(FadeOut(m1), ins.animate.shift(DOWN * .5).set_opacity(1), run_time=.6); self.on("c2", d=-.1); q = big("Would you?", 0, 3.25, 62, GOLD); self.go(FadeIn(q), t=.3); self.play(q.animate(rate_func=there_and_back).scale(1.06), run_time=1.6); self.finish(END)
