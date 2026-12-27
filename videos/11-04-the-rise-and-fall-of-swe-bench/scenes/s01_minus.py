"""11.4, scene 1: a ticket booth with minus three seats left, and a repair that passes its test."""
from kit import *

T = dict(a1=0.5, a2=7.6, b1=14.0, c1=24.7, d1=32.0, d2=38.2)
END = 47.6
MUSIC = [(0, .4), (8, .3), (13, .45), (23, .15), (27, .5), (34, .55), (40, .7), (47, .5)]


class Booth(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Fair(); s, num, sold = signs(m); self.play(m.start(), *[FadeIn(q) for q in s.values()], FadeIn(own()), run_time=.35)
        self.on("a1", "wrong", d=-.2); self.play(m.to("shake", 1), run_time=.2); self.play(m.to("shake", 0), run_time=.5); self.on("a1", "because", d=-.2); self.play(view(m, -1.5, 1.05, 1.5), run_time=1.3); self.until(T["a2"] - .5)
        self.play(view(m, 0, 0, 1), run_time=.7); bug = card(["bug: the board shows", "a negative number"], -1.7, -2.6, 36, tilt=.03); self.play(FadeIn(bug, shift=UP * .8), run_time=.4)
        self.on("a2", "ai", d=-.2); fix = card("abs(100 \u2212 sold)", -2.1, -2.75, 50, fill="#FFF3D6", tilt=-.02); self.play(FadeOut(bug, shift=LEFT * 2), run_time=.25); self.play(FadeIn(fix, shift=UP * .8), run_time=.35)
        self.on("a2", "simply", d=-.5); self.play(FadeOut(fix), view(m, -1.6, 1.1, 1.6), run_time=.6); self.on("a2", "minus", d=-.3); three = num("3"); bar, digit = s["num"][0], s["num"][1]; s["num"].clear_updaters(); self.play(bar.animate.shift(DOWN * 6.5 + LEFT * 1.2).rotate(2.5), digit.animate.move_to(three), run_time=.9, rate_func=rush_into); self.remove(s["num"], bar, digit); self.add(three)
        # ---- the test
        self.on("b1", "checks", d=-.2); self.play(view(m, -.9, .15, 1.12), run_time=.7); test = card("the test: never below 0", -2.1, -2.75, 46, fill="#D9A441"); self.play(m.to("gauge", 1), FadeIn(test, shift=UP * .6), run_time=.8)
        self.on("b1", "happy", d=-.1); self.play(view(m, 0, 0, 1), m.to("lamp", 1), run_time=.35); self.on("b1", "would", d=-.1); self.play(bump(test, 1.05), run_time=.8)
        # ---- one more seat with every ticket
        self.on("c1", "hope", d=-.1); self.play(FadeOut(test), m.to("queue", 1), view(m, 1.9, -.45, 1.28), run_time=2.6)
        self.on("c1", "every", d=-.2); f, a = num("4"), sold("104"); self.play(m.to("sell", 1), FadeOut(three), FadeIn(f), FadeOut(s["sold"]), FadeIn(a), run_time=.4)
        self.on("c1", "one", d=-.1); f2, a2 = num("5"), sold("105"); self.play(m.to("sell", 2), FadeOut(f), FadeIn(f2), FadeOut(a), FadeIn(a2), run_time=.4); self.play(bump(f2, 1.2), run_time=.5)
        # ---- how people kept score
        self.until(T["d1"] - .25); w = Towers(xl=-4.6, right=0.); self.show(w); self.on("d1", "lamps", d=-.2); self.play(w.to("l", 2), run_time=.5); lit = card(["every repair that passes", "lights a lamp"], 1.6, 1.9, 46); self.play(FadeIn(lit), run_time=.3); self.on("d1", "score", d=-.4); self.play(w.to("l", 30), run_time=2.0)
        self.on("d2", "exam", d=-.2); n = card("SWE-bench", 1.6, 1.9, 84); self.play(FadeOut(lit), FadeIn(n, scale=.9), run_time=.35); self.on("d2", "impossible", d=-.2); self.play(w.to("l", 97), w.to("ring", 1), run_time=1.0); self.on("d2", "retired", d=-.1); self.play(w.to("l", 0), w.to("ring", 0), w.to("night", .8), run_time=1.1)
        self.until(T["d2"] + 7.0); t = VGroup(label("The Rise and Fall", 1.6, 2.1, 78, INK, "BOLD"), label("of SWE-bench", 1.6, .9, 78, GOLD, "BOLD")).set_z_index(9); self.play(FadeOut(n), FadeIn(t, scale=1.05), run_time=.45); self.play(w.to("l", 40), run_time=1.5); self.close(END, .35)
