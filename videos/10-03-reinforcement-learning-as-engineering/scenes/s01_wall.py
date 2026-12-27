from kit import *
T = dict(a1=0.5, b1=15.6, c1=32.5)
END = 36.6
MUSIC = [(0, .5), (30.3, .75), (32.6, .45), (36.6, .3)]


class S01Wall(Sc):
    T, sid = T, "s01_wall"
    def construct(self):
        w = Wall(head=7.); self.play(w.come(.3), run_time=.3); seats, tg = says("32 seats", -6.45, 3.28, 52), tag()
        self.play(w.to("head", 60, rate_func=linear), FadeIn(tg), run_time=self.left("a1", "32")); hours = label("two hours", 0, -3.5, 48, INK)
        self.play(w.to("head", 96, rate_func=linear), FadeIn(seats), run_time=self.left("a1", "wherever")); self.play(w.to("head", 120, rate_func=linear), FadeIn(hours), run_time=self.left("a1", "answer", 0, .3))
        self.on("a1", "gray"); self.play(w.to("grey", 1), run_time=.6); self.on("a1", "more"); p = plate("55% empty", 0, .5, 76, INK, DIM); self.play(FadeIn(p, scale=.9), run_time=.5); self.until(self.t("b1", d=-.35)); self.play(FadeOut(p), FadeOut(hours), w.to("grey", 0), run_time=.35)
        self.play(w.to("tb", 21), run_time=self.left("b1", "round", 0, .2)); one = label("one round", 0, -3.5, 48, INK); self.play(w.to("gold", 1), FadeIn(one), run_time=.7)
        self.on("b1", "let"); self.play(w.to("ghost", 1), w.to("gold", .35), FadeOut(one), run_time=1.1); nx = label("the next ones would like to get on", 0, -3.48, 42, INK); self.play(FadeIn(nx), run_time=.4)
        self.on("b1", "leave"); self.play(w.to("ghost", 0), w.to("grey", 1), w.to("gold", 0), FadeOut(nx), run_time=.9)
        self.until(self.t("b1", "empty", 0, .5)); self.play(w.to("tb", 120), run_time=1.1); self.until(self.t("c1", d=-.75)); self.play(w.to("dim", .86), w.to("grey", 0), FadeOut(seats), run_time=.45)
        ti = VGroup(label("Why Reinforcement Learning Became", 0, .35, 50, INK, "BOLD"), label("an Engineering Problem", 0, -.65, 50, INK, "BOLD")).set_z_index(8); self.play(FadeIn(ti), run_time=.5); self.close(END)
