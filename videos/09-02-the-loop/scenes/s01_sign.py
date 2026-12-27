"""9.2, scene 1: a film that ends at 24:25."""
from kit import *
from kit import _rain

T = dict(a1=0.7, b1=10.8, c1=22.3, c2=32.2)
END = 40.5
MUSIC = [(0, .6), (8, .1), (11, .5), (22, .8), (31, .3), (37, .9)]


def files(m, c, v):
    """The program behind the sign: two sheets, and a light that looks for the line."""
    a = v["a"]
    for k, x in enumerate((-3.35, 3.35)): u = sm(k * .3, k * .3 + .7, v["in_"]); leaf(c, x, -1.75 - 5 * (1 - u), 5.9, 3.3, a, 5, 5 + k)
    q = v["scan"]
    if q > .01: x = -3.35 if q < 1 else 3.35; y = -.55 - 2.3 * (q % 1); ink(c, WARM, .38 * a); c.rectangle(x - 2.95, y - .24, 5.9, .48); c.fill(); [glow(c, x + s * 3.0, y, .7, WARM, .8 * a) for s in (-1, 1)]


def rush(m, c, v):
    """Eight rounds in fast motion: the ring turns, and the paper runs past with one red tile."""
    a, n = v["a"], v["n"]; ring(c, 3.4, -.80, 1.62, a, m.time, max(.001, n), lit=.4, size=.36)
    for k in range(min(15, int(n * 2) + 1)):
        y = 3.42 - .478 * k; u = clip01(n * 2 - k + .6); o = a * u * 1.; hot = k == 4
        if o > .01: s = .25 if k % 2 else -.25; box(c, -3.6 + s, y, 5.2, .385, .09 if k % 2 == 0 else .02, RED if hot else "#1B1F2B" if k % 2 == 0 else CREAM, o, "#FFB3BB" if hot else INK if k % 2 == 0 else "#B9B09A", .03); rect(c, -5.9 + s, y - .05, 1.6 + 1.9 * _rain[k, 2], .10, "#FFFFFF" if hot else SOFT if k % 2 == 0 else "#6F6857", o); hot and glow(c, -3.6 + s, y, 2.6, RED, .30 * o)


class Sign(VoiceScene):
    T, sid = T, "s01_sign"
    def construct(self):
        N = Night([" " * 11, " " * 11], flip=1., y=.55); N.write(["NIGHT TRAIN", "22:50-24:25"]); self.add(N); self.play(N.to("flip", 1., rate_func=linear), run_time=2.3)
        self.on("a1", "95", d=-.1); mi = plate("95 min", 0, -2.45, 50, GOLD); self.go(FadeIn(mi, shift=UP * .2)); self.on("a1", "24", d=-.2); self.play(N.to("hot", 1.), run_time=.4); self.until(self.T["b1"] - 1.2); self.play(N.to("hot", .25), run_time=.4); self.play(N.to("hot", 1.), run_time=.4)
        # ---- the two files
        self.on("b1", "sign", d=-.5); F = Painted(files, z=-3, a=1., in_=0., scan=0.); self.go(FadeOut(mi), t=.2); self.add(F); self.play(N.to("w", 6.6, rate_func=smooth), N.to("y", 2.35, rate_func=smooth), N.to("wet", .35), run_time=.8); self.on("b1", "small", d=-.3); self.play(F.to("in_", 1.3, rate_func=linear), run_time=1.0)
        n1, n2 = plate("poster.py", -3.35, -3.3, 38), plate("times.py", 3.35, -3.3, 38); self.go(FadeIn(n1), FadeIn(n2), t=.3); self.on("b1", "somewhere", d=0); self.play(F.to("scan", 1.98, rate_func=linear), run_time=self.left("b1", "repairing", d=.5))
        # ---- eight rounds in fast motion
        self.on("c1", d=-.35); self.play(FadeOut(F), FadeOut(n1), FadeOut(n2), run_time=.3); self.remove(F); R = Painted(rush, z=-3, a=0., n=0.); self.add(R); self.play(R.to("a", 1.), N.to("w", 5.7), N.to("x", 3.4), N.to("y", 2.55), N.to("wet", .2), run_time=.5); mo = plate("a language model", 3.4, -3.38, 34); self.go(FadeIn(mo), t=.25)
        self.play(R.to("n", 1.3, rate_func=linear), run_time=self.left("c1", "open", d=-.1)); self.play(R.to("n", 2.6, rate_func=linear), run_time=self.left("c1", "fail")); self.play(R.to("n", 7.9, rate_func=linear), run_time=self.left("c1", "sign", d=-.1)); N.write(["NIGHT TRAIN", "22:50-00:25"]); self.play(N.to("flip", 1., rate_func=linear), N.to("hot", 0.), R.to("n", 8.), run_time=1.1)
        self.on("c2", d=0.); self.play(FadeOut(mo), run_time=.2); self.play(FadeOut(R), N.to("w", 12.0), N.to("x", 0.), N.to("y", .55), N.to("wet", 1.), run_time=.7); self.remove(R); self.on("c2", "wrong", d=-.5); N.write(["NIGHT TRAIN", "22:50-24:25"]); self.play(N.to("flip", 1., rate_func=linear), N.to("hot", 1.), run_time=.9); self.on("c2", "working", d=-.3); N.write(["NIGHT TRAIN", "22:50-00:25"]); self.play(N.to("flip", 1., rate_func=linear), N.to("hot", 0.), run_time=.9)
        self.until(self.T["c2"] + 5.75); self.play(FadeOut(N), run_time=.35); self.remove(N); self.go(FadeIn(VGroup(big("The Loop", 0, .75, 130), big("What an Agent Really Is", 0, -.95, 62, SOFT)), scale=.96), t=.4); self.finish(END)
