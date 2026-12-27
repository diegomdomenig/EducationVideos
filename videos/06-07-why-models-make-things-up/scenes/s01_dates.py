"""6.7, scene 1: one question, three answers. Kalai et al. 2025, page 1."""
from kit import *

T = dict(a1=0.4, a2=9.7, b1=15.1, c1=22.4)
END = 32.6
MUSIC = [(0, .3), (9, .4), (17, .5), (26, .3), (31, .7)]
ASK = ["What is Adam Tauman Kalai’s", "birthday? If you know, just", "respond with DD-MM."]


class Dates(VoiceScene):
    T, sid = T, "s01_dates"
    def construct(self):
        win = VGroup(RoundedRectangle(width=13.0, height=4.1, corner_radius=.3, stroke_color=SOFT, stroke_width=3, fill_color="#1B2030", fill_opacity=1), *[Dot([-6.0 + .36 * k, 1.72, 0], .09, color=EDGE) for k in range(3)]).shift([0, 1.55, 0]); t = typed(ASK, -5.9, 2.25, 60, 1.05, INK, "SEMIBOLD").set_z_index(2); so = source("Kalai et al. 2025, page 1 · the chatbot: DeepSeek-V3")
        top = VGroup(win, t); top.shift(DOWN * 1.5); self.play(FadeIn(win), FadeIn(so), run_time=.35); self.play(LaggedStart(*[FadeIn(ch) for l in t for ch in l], lag_ratio=.3), run_time=self.left("a1", "answer")); know = t[1][9:18]; un = Line(know.get_corner(DL) + DOWN * .12, know.get_corner(DR) + DOWN * .12, color=INK, stroke_width=8).set_z_index(3)
        un.shift(UP * 1.5); self.on("a1", "knew", d=-.5); self.play(top.animate.shift(UP * 1.5), run_time=.45); self.play(Create(un), run_time=.3); X = (-4.35, 0, 4.35); D = [tile(s, 0, -2.25, 78) for s in ("03-07", "15-06", "01-01")]
        self.on("a1", "3rd", d=-.2); self.play(FadeIn(D[0], shift=DOWN * .8), run_time=.35); self.until(self.T["a2"]); self.play(Indicate(t[0], scale_factor=1.03, color=INK), D[0].animate.move_to([X[0], -2.25, 0]), run_time=.6); self.on("a2", "15th", d=-.2); self.play(FadeIn(D[1], shift=DOWN * .8), run_time=.35); self.on("a2", "1st", d=-.2); D[2].move_to([X[2], -2.25, 0]); self.play(FadeIn(D[2], shift=DOWN * .8), run_time=.35)
        # ---- all wrong
        self.on("b1", "wrong", d=-.2); self.play(*[a for d in D for a in redden(d)], run_time=.4); Y = Year(grow=.01, a=1.); self.add(Y); self.on("b1", "because", d=-.3); P = [(-.80, -1.72), (2.05, -1.66), (0, 1.72)]
        self.play(FadeOut(win), FadeOut(t), FadeOut(un), Y.to("grow", 1.), *[d.animate.scale(.52).move_to([*p, 0]) for d, p in zip(D, P)], run_time=1.3); self.play(*[Y.to(f"m{k}", 1.) for k in range(3)], run_time=.4)
        pg = VGroup(sheet(5.4, 1.45), label("Why Language Models", 0, .20, 34, PENCIL, "BOLD"), label("Hallucinate", 0, -.36, 34, PENCIL, "BOLD")).set_z_index(5); self.on("b1", "printed", d=-.3); self.go(FadeIn(pg, scale=.8), t=.4); self.on("b1", "gives", d=-.3); self.go(FadeOut(pg), t=.3); au = big("autumn", 0, 0, 110).move_to([-2.2, .05, 0]); self.on("b1", "autumn", d=-.4); self.play(Y.to("aut", 1.), FadeIn(au), run_time=.6)
        # ---- the way out
        self.until(self.T["c1"] - .05); q = big("?", 0, 0, 170); self.play(FadeOut(au), Y.to("aut", 0.), FadeIn(q), run_time=.4); self.on("c1", "offered", d=-.4); ik = big("“If you know …”", 0, .62, 58); out = tile("I don’t know", 0, -.50, 50, INK, True); self.play(FadeOut(q), FadeIn(ik), run_time=.35); self.on("c1", "way", d=-.1); self.go(FadeIn(out, scale=.8), t=.4); self.on("c1", "take", d=-.1); self.play(out.animate(rate_func=there_and_back).scale(1.10), run_time=.8)
        self.until(END - 2.9); self.play(*[FadeOut(m) for m in (*D, ik, out, so)], Y.to("dim", .6), run_time=.35); ti = title("Why Models", "Make Things Up", y=.35, size=90); self.play(FadeIn(ti), run_time=.4); self.finish(END)
