"""7.2, scene 5: 128 real questions as a skyline. Where the model is right about forty percent of the time, the vote wins two and loses two."""
from kit import *

T = dict(a1=0.6, b1=15.0, c1=22.9, d1=36.1)
END = 48.7
MUSIC = [(0, .3), (14, .5), (24, .4), (34, .7), (46, .4)]


class Neighbours(VoiceScene):
    T, sid = T, "s05_neighbours"
    def construct(self):
        K = Skyline(); self.add(K); self.play(K.to("rain", .8), run_time=.4); q = plate("does this really happen?", 0, 2.6, 66, INK, SOFT); self.play(FadeIn(q), run_time=.4); self.on("a1", "in", 1, d=-.2); src = source("Brown et al. 2024, read off Figure 8"); self.play(FadeOut(q), FadeIn(src), run_time=.4)
        self.on("a1", "128", d=-.2); n1 = plate("128 questions", -3.7, 2.85, 56, INK, SOFT); n2 = plate("× 10,000 tries", 2.6, 2.85, 56, INK, SOFT); self.go(FadeIn(n1), t=.4); self.on("a1", "asked", d=-.1); self.play(K.to("rain", 1.), run_time=.5); self.on("a1", "10", d=-.3); self.go(FadeIn(n2), t=.4); self.on("b1", d=-.6); self.play(FadeOut(n1), FadeOut(n2), K.to("rain", 0.), K.to("grow", 1., rate_func=linear), run_time=1.9)
        o = label("one question", self.of(K, 70), K.y(SKY[70][0]) + .55, 54, INK, "BOLD"); self.play(K.to("one", 1.), FadeIn(o), run_time=.35); self.on("b1", "height", d=-.2); h = label("height = how often it’s right", -1.8, 2.95, 50, INK, "BOLD"); self.play(FadeOut(o), K.to("one", 0.), FadeIn(h), run_time=.4); self.on("b1", "almost", d=-.2); l = label("almost never", -4.6, -2.2, 46, SOFT); self.go(FadeIn(l), t=.3); self.on("b1", "almost", 1, d=-.2); r = label("almost always", 2.3, 1.6, 46, SOFT); self.go(FadeIn(r), t=.3)
        self.on("c1", d=-.1); k = VGroup(plate("the vote finds it", -4.3, 3.0, 42, GOLD, GOLD), plate("the vote misses it", -4.05, 1.8, 42, REDDISH, WRONG)); self.play(FadeOut(h), FadeOut(l), FadeOut(r), run_time=.4); self.on("c1", "gold", d=-.2); self.go(FadeIn(k[0]), t=.3); self.on("c1", "red", d=-.2); self.go(FadeIn(k[1]), t=.3); self.play(K.to("scan", 1., rate_func=linear), run_time=2.1); self.on("c1", "half", d=-.6); hf = label("half", -6.2, K.y(50) + .14, 44, INK); self.play(K.to("half", 1.), FadeIn(hf), run_time=.7); self.on("c1", "middle", d=-.3); self.play(FadeOut(hf), K.to("half", 0.), run_time=.3); z = Rectangle(width=4.4, height=2.75, stroke_color=INK, stroke_width=5).move_to([self.of(K, 82), K.FOOT + 1.2, 0]).set_z_index(6); self.play(Create(z), run_time=.7); self.on("d1", d=-.1)
        self.play(FadeOut(z), FadeOut(k), K.to("zoom", 1.), run_time=.95); self.on("d1", "4", d=0.); self.play(K.to("only", 1.), run_time=.4); self.on("d1", "40", d=-.4); f = label("40%", -5.9, K.y(40) + .16, 64, INK, "BOLD"); self.play(K.to("forty", 1.), FadeIn(f), run_time=.7)
        ys = K.y(40) + .55; M = Painted(lambda m, c, v: [tick(c, K.x(i)[0], ys + .2, .34, v["w"], .12) if SKY[i][1] else cross(c, K.x(i)[0], ys + .2, .30, v["l"], .12) for i in FOUR], z=3, w=0., l=0.); self.add(M); xw, xl = (np.mean([K.x(i, 1.)[0] for i in FOUR if SKY[i][1] == s]) for s in (1, 0)); self.on("d1", "wins", d=-.2); a = label("2 won", xw - .35, ys + .85, 50, GOLD, "BOLD"); self.play(M.to("w", 1.), FadeIn(a), run_time=.4); self.on("d1", "loses", d=-.2); b = label("2 lost", xl + .35, ys + .85, 50, REDDISH, "BOLD"); self.play(M.to("l", 1.), FadeIn(b), run_time=.4)
        self.on("d1", "how", d=-.1); e = label("same 40%, different fate", 0, 3.0, 60, INK, "BOLD"); self.go(FadeIn(e), t=.4); self.on("d1", "which", d=-.1); self.play(Indicate(a, color=GOLD), Indicate(b, color=REDDISH), run_time=1.); self.finish(END)
    def of(self, K, i): return K.x(i)[0]
