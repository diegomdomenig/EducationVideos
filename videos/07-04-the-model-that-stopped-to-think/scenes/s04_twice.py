"""7.4, scene 4: the same dots on an ordinary scale, and what doubling costs."""
from kit import *

T = dict(a1=0.4, b1=15.0, c1=28.3)
END = 37.8
MUSIC = [(0, .45), (7, .3), (11, .6), (15, .35), (24, .6), (29, .45), (37, .3)]
UNIT, FX = .392, -6.27


class Double(Painted):
    """n: how often it has doubled (0 to 5). The piece that's being added is lit. Above it, one block of ten points for every doubling. zoom: the camera steps back by one doubling at a time, so the new piece always fills the right half."""
    def __init__(self): super().__init__(Double.paint, z=-5, a=1., n=0., zoom=4., steps=1.)
    def end(self, n): k = int(min(n, 4.9999)); return FX + UNIT * 2 ** (k + self["zoom"]) * (1 + (n - k))
    def paint(self, c, v):
        a, n = v["a"], v["n"]; night(c, a); k = int(min(n, 4.9999)); U = UNIT * 2 ** v["zoom"]; tile = .12 * 2 ** v["zoom"]; before = FX + U * 2 ** k; e = self.end(n); t = self.time; y = -2.0
        tape(c, FX, before, y, .92, a, t, tile, 0, head=0.); tape(c, before, e, y, .92, a, t, tile, before - FX, color="#FFF6D8")
        if n > .01: ink(c, GOLD, .9 * a); c.set_line_width(.06); c.rectangle(before, y - .46, max(e - before, .01), .92); c.stroke()
        for q in range(6):
            x = FX + U * 2 ** q
            if x <= e + .01: stroke(c, [(x, y - .46), (x, y - .60)], .05, SOFT, a)
        for q in range(5):
            f = clip01(n - q); x = -5.02 + 2.5 * q; h = .48 * (q + 1)
            if f > .01 and v["steps"] > .01: o = a * v["steps"]; rect(c, x - 1.1, -.30, 2.2, h - .48, "#3A4052", o * min(1, 3 * f)); g0 = h - .48; glow(c, x, -.30 + g0 + .24, 1.1, GOLD, .16 * f * o); rect(c, x - 1.1, -.30 + g0, 2.2, .48 * f, GOLD, o)
    

class Twice(VoiceScene):
    T = T
    def construct(self):
        C = Chart(marks=0., r=5.999, st=6.); sc = C.scores(); G = C.gains(); tm = C.times(["× 2", "× 4", "× 8", "× 16", "× 32", ""]); src = source("OpenAI 2024; ratios read off the marks"); self.play(*[FadeIn(m) for m in (C, sc, G, tm, src)], run_time=.3); self.play(C.to("lit", 6., rate_func=linear), run_time=3.4); self.play(C.to("lit", -9.), run_time=.2); q = lead("every step equally wide"); self.go(FadeIn(q)); self.on("a1", 7.5)
        self.play(FadeOut(q), FadeOut(G), C.to("st", 0.), C.to("r", 0.), run_time=.5); od = plate("an ordinary scale", 0, -2.95, 46); self.go(FadeIn(od), C.to("link", 1.), t=.4); self.play(C.to("u", 1., rate_func=rate_functions.ease_in_out_sine), run_time=2.2); self.on("a1", 11.6); fl = plate("flatter and flatter", 2.6, .1, 54, GOLD, GOLD); self.play(FadeIn(fl), C.to("lit", 6., rate_func=linear), run_time=2.0)
        # ---- why
        D = Double(); y = plate("what you've spent so far", 0, -3.20, 48, left=-6.3); s2 = tag("illustration: ten points for every doubling"); self.on("b1", .2); self.swap([C, sc, od, fl, src], [D], .5); self.on("b1", 1.5); self.go(FadeIn(y)); hd = big("thought", -4.72, -.98, 60, SOFT); hs = big("score", -5.25, 2.85, 60, SOFT); self.go(FadeIn(hd), FadeIn(hs), FadeIn(s2.move_to([4.0, 3.76, 0])), t=.3)
        ag = big("as much again", 3.1, -.98, 60, GOLD); self.on("b1", 3.8); self.play(FadeIn(ag), D.to("n", 1.), run_time=1.2); self.on("b1", 5.6); self.play(D.to("zoom", 3.), run_time=.8); self.on("b1", 6.8); self.play(D.to("n", 2.), run_time=.8); self.play(D.to("zoom", 2.), run_time=.45); self.play(D.to("n", 3.), run_time=.7); self.play(D.to("zoom", 1.), run_time=.4); self.on("b1", 9.2); te = plate("the next 10 points", .8, 2.85, 50, GOLD, GOLD); al = plate("all of this, once more", 0, -3.20, 48, GOLD, GOLD, left=-6.3); self.play(D.to("n", 4.), FadeIn(te), run_time=1.2); self.on("b1", 10.5); self.go(FadeOut(y), t=.15); self.play(FadeIn(al), D.to("zoom", 0.), run_time=.5); self.on("b1", 11.6); self.play(D.to("n", 5.), run_time=1.0)
        # ---- logarithmic and linear
        self.on("c1", .7); lo = plate("gains: logarithmic", .8, 2.85, 50, GOLD, GOLD); li = plate("costs: linear", .8, -3.20, 50, INK); self.go(FadeOut(te), t=.15); self.go(FadeIn(lo), t=.25); self.on("c1", 2.5); self.go(FadeOut(al), FadeOut(ag), t=.15); self.go(FadeIn(li), t=.25); self.on("c1", 4.9); self.play(D.to("n", 0.), FadeOut(li), run_time=.3); pay = plate("you pay for every word", .8, -3.20, 50); self.play(FadeIn(pay), D.to("n", 5., rate_func=lambda t: np.log2(1 + 31 * t) / 5), run_time=1.7); self.on("c1", 7.0); co = plate("it counts the doublings", .8, 2.85, 50, GOLD, GOLD); self.go(FadeOut(lo), t=.15); self.go(FadeIn(co), t=.25); self.finish(END)
