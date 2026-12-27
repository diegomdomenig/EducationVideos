"""7.4, scene 1: a chart whose lower axis has no numbers."""
from kit import *

T = dict(a1=0.4, a2=11.6, b1=14.0, c1=23.2, d1=35.2)
END = 42.4
MUSIC = [(0, .3), (8, .5), (13, .15), (24, .4), (38, .5), (44, .7), (48, .4)]


class Missing(VoiceScene):
    T = T
    def construct(self):
        P = Chart(n=0., H=1., axis=1., marks=0., side=1.); sc = P.scores(); src = source("OpenAI, September 2024: the maker's own scores"); self.play(FadeIn(P), FadeIn(sc), run_time=.3); self.play(P.to("n", 7., rate_func=linear), FadeIn(src), run_time=self.left("a1", 5.0, least=3.5)); nm = lead("a maths exam: % right", 2.6, 54); self.go(FadeIn(nm))
        self.on("a1", 7.0); self.play(P.to("lit", 0.), run_time=.3); lo = pinned("21%", lambda: (*P.scr(P.wx(0) + .85, P.wy(20.6) + 1.38), 1, 1), 88); hi = pinned("75%", lambda: (*P.scr(P.wx(P.d[-1]) - .02, P.wy(75) + 1.0), 1, 1), 88); self.go(FadeIn(lo), t=.3); self.play(P.to("lit", 6.), P.to("link", 1.), run_time=2.0); self.go(FadeIn(hi), t=.3)
        # ---- the camera goes down to the axis
        self.on("a2", .3); self.play(P.to("lit", -9.), run_time=.2); self.play(FadeOut(nm), FadeOut(lo), FadeOut(hi), FadeOut(sc), P.to("link", 0.), P.to("H", 0.), P.to("X", -.1), P.to("Y", -1.), P.to("Z", 1.1), P.to("marks", 1.), run_time=1.5); ax = plate("test-time compute (log scale)", 0, -3.0, 40); self.play(P.to("scan", 1., rate_func=linear), run_time=self.left("b1", .5, least=1.)); P.set(scan=-1.); self.on("b1", .6); self.play(FadeIn(ax), run_time=.35); P.set(scan=0.); self.play(P.to("scan", 1., rate_func=linear), run_time=self.left("b1", 4.5)); P.set(scan=-1.)
        qs = VGroup(*[label("?", P.scr(P.wx(d), 0)[0], -2.10, 48, GOLD, "BOLD") for d in (.7, 2.1, 3.5, 4.9)]).set_z_index(8); self.on("b1", 4.6); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .3) for q in qs], lag_ratio=.3), run_time=1.2)
        for s, w, x, yy in (("seconds", 6.2, -4.1, 3.05), ("words", 7.1, .1, 3.05), ("dollars", 7.9, -4.1, 1.6)):
            self.on("b1", w); p = plate(s, x, yy, 64); w_ = p.width / 2 - .22; no = Line([x - w_, yy - .2, 0], [x + w_, yy + .2, 0], color=WRONG, stroke_width=11).set_z_index(13); self.play(FadeIn(p, shift=DOWN * .2), Create(no), run_time=.4); setattr(self, s, VGroup(p, no))
        # ---- longer thinking, better score
        self.on("c1", .2); self.play(FadeOut(self.seconds), FadeOut(self.words), FadeOut(self.dollars), FadeOut(qs), FadeOut(ax), FadeIn(sc), P.to("X", 0.), P.to("Y", 0.), P.to("Z", 1.), run_time=1.0); self.play(P.to("roll", 1.), run_time=1.6); self.on("c1", 3.2); more = plate("longer thinking", 0, -3.0, 42); self.play(FadeIn(more), P.to("lit", 6., rate_func=linear), run_time=3.4)
        self.on("c1", 7.8); self.play(P.to("lit", -9.), run_time=.2); buy = lead("a better score, for sale", 2.68, 54); self.go(FadeIn(buy)); self.on("c1", 9.9); pr = plate("price: ?", 0, 1.10, 84, GOLD, GOLD, left=-5.45); self.go(FadeIn(pr, scale=1.2)); self.on("d1", .1)
        self.play(FadeOut(buy), FadeOut(pr), FadeOut(more), P.to("roll", 0.), P.to("flick", 1.), P.to("X", -.1), P.to("Y", -1.), P.to("Z", 1.1), FadeOut(sc), run_time=1.0); left = plate("left behind", 0, -2.7, 54, GOLD, GOLD); self.go(FadeIn(left)); self.until(self.T["d1"] + 4.3)
        self.play(FadeOut(left), FadeOut(src), P.to("Y", -5.0), run_time=.9); ti = VGroup(label("The Model That", 0, 1.35, 96, INK, "BOLD"), label("Stopped to Think", 0, -.05, 96, INK, "BOLD")).set_z_index(20); self.go(FadeIn(ti), t=.4); self.finish(END)
