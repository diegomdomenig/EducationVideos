"""7.1, scene 8: a row of dots gets all the climbs, and nothing to carry."""
from kit import *

T = dict(a1=0.4, b1=12.1, c1=26.2, d1=31.9)
END = 45.6
MUSIC = [(0, .5), (12, .4), (22, .2), (27, .5), (33, .5), (42, .3)]
SC = .26


def typing(m, c, v):
    n = v["n"]; paper(c, 0, -2.75, 13.2, 1.5, v["a"]); tower(c, 0, -1.65, 5.8, 5.2, 7, v["a"], m.time, n % 1 if n < 18 else 1.)
    for k in range(int(n)): disc(c, -5.75 + .67 * k, -2.75, .15, PENCIL, v["a"])
class Scores(Painted):
    X = (-5.0, -1.7, 1.6, 4.9); V = (6.5, 14.3, 6.4, 6.1)
    def __init__(self): super().__init__(Scores.paint, z=-4, a=1., b0=0., b1=0., b2=0., b3=0., ask=0.)
    def paint(self, c, v):
        a = v["a"]; glow(c, 0, -1, 7, "#5D6B8F", .18 * a); stroke(c, [(-6.7, -2.2), (6.7, -2.2)], .05, SOFT, a)
        for k, x in enumerate(self.X): v[f"b{k}"] > .01 and bar(c, x, -2.2, 2.0, SC * self.V[k] * v[f"b{k}"], INK, a)
        q = .5 + .5 * np.sin(4 * self.time); v["ask"] > .01 and dashed(c, [(.6, -2.2), (.6, 2.2), (2.6, 2.2), (2.6, -2.2)], .05, INK, (.45 + .4 * q) * v["ask"] * a)
def pair(m, c, v):
    a = v["a"]; paper(c, 0, -3.1, 13.4, .95, a); tower(c, -4.55, -2.35, TW, TH, 6, a, m.time, 1.); tower(c, 0, -2.35, TW, TH, 6, a, m.time + 1, v["w"])
    for j in range(3): y = -2.35 + IN0 + INS * j; lamp(c, -4.55, y, INR, 1., a, 0, m.time); lamp(c, 0, y, INR, clip01(v["on"] - j), a, 0, m.time)
class Two(Painted):
    """A single step on the left, a birthday on the right."""
    def __init__(self): super().__init__(Two.paint, z=-4, a=1., l=1., x=-3.0, s0=0., s1=0., r=0., n=0.)
    def paint(self, c, v):
        a = v["a"] * v["l"]
        if a > .01: tower(c, v["x"], -3.0, 3.2, 5.2, 6, a, self.time, 1.); lamp(c, v["x"], -.4, .9, 1., a, 0, self.time); stroke(c, [(-1.6, -2.4), (6.4, -2.4)], .05, SOFT, a * clip01(4 * v["s0"])); [v[k] > .01 and bar(c, x, -2.4, 2.1, .046 * 94.1 * v[k], INK, a) for k, x in (("s0", .5), ("s1", 4.2))]
        a = v["a"] * v["r"]
        if a > .01:
            for k in range(365): z = np.pi / 2 - 2 * np.pi * k / 365; r = 2.75 + .06 * np.sin(2 * self.time + k); disc(c, -3.3 + r * np.cos(z), r * np.sin(z) + .1, .042, INK, .9 * a)
            glow(c, -3.3, .1, 3.6, INK, .07 * a); n = int(np.ceil(v["n"])); r = np.random.default_rng(2)
            for k in range(n): dx, dy = r.normal(0, .10, 2); o = clip01(v["n"] - k); paper(c, 3.6 + dx, -2.6 + .135 * k + 2.2 * (1 - o), 4.6, 1.5 if k < n - 1 else 1.5, a * o, 4, .32, k)


class Dots(VoiceScene):
    T = T
    def construct(self):
        P = Painted(typing, a=1., n=0.); self.play(FadeIn(P), run_time=.3); g = tag(); self.add(g); self.play(P.to("n", 3., rate_func=linear), run_time=5.0); self.on("a1", 7.0); s = source("Wei et al. 2022, Section 3.3"); self.play(FadeIn(s), P.to("n", 18., rate_func=linear), run_time=self.left("a1", 10.9))
        # ---- four scores
        self.until(self.T["b1"] - .1); S = Scores(); s1 = source("Wei et al. 2022, Table 6 · LaMDA 137B, GSM8K"); hd = big("solved, out of 100", 0, 3.3, 50, SOFT); self.play(FadeOut(P), FadeOut(s), FadeOut(g), FadeIn(S), FadeIn(s1), FadeIn(hd), run_time=.4); self.remove(P); names = ["straight away", "with lines", "with dots", "lines afterwards"]; X, V = S.X, S.V
        def show(k, col=INK, rt=.55): t = big(names[k], X[k], -2.72, 40, SOFT); n = big(str(V[k]), X[k], -2.2 + SC * V[k] + .62, 78, col); self.play(S.to(f"b{k}", 1.), FadeIn(t), run_time=rt); self.go(FadeIn(n), t=.2); return VGroup(t, n)
        sm = big("a smaller model", 0, .5, 96); self.go(FadeIn(sm), t=.3); self.on("b1", 1.8); self.out(sm, t=.25); self.on("b1", 2.1); r = [show(0)]; self.on("b1", 5.8); r.append(show(1)); self.on("b1", 7.2); self.go(S.to("ask", 1.), t=.3); self.on("b1", 8.5); self.play(S.to("ask", 0.), run_time=.15); r.append(show(2, GOLD, .4)); self.on("b1", 11.5); r.append(show(3))
        # ---- nothing to carry
        self.until(self.T["c1"] - .1); Q = Painted(pair, a=1., w=0., on=0.); g = tag(); self.play(*[FadeOut(x) for x in (S, s1, hd, *r)], FadeIn(Q), FadeIn(g), run_time=.35); self.remove(S); nums = VGroup(*[pinned(str(N[j]), (lambda j=j: (-4.55, -2.35 + IN0 + INS * j, INR / .41, 1.)), 40) for j in range(3)]); self.go(FadeIn(nums), t=.2); roof = -2.35 + TH; way = drop((-4.55, roof + .32), (0, -3.1), -2.27, roof + .95); d = Slip(".", way, 110, 1.05); d[1].move_to(d[0]); self.on("c1", .7); self.play(FadeIn(d), run_time=.15); self.play(d.u.animate.set_value(1.), run_time=.75); self.play(Q.to("w", 1., rate_func=linear), run_time=.8); no = big("nothing to go on", 4.55, .1, 46, SOFT); self.go(FadeIn(no), t=.25)
        self.on("c1", 3.0); e = Slip("14", way, 54, 1.05); self.play(FadeOut(d), FadeOut(no), Q.to("w", 0.), FadeIn(e), run_time=.25); self.play(e.u.animate.set_value(1.), run_time=.75); more = VGroup(*[pinned(str(N[3 + j]), (lambda j=j: (0, -2.35 + IN0 + INS * j, INR / .41, clip01(Q["on"] - j))), 40) for j in range(3)]); self.add(more); self.play(Q.to("w", 1., rate_func=linear), Q.to("on", 3., rate_func=linear), run_time=.75); ok = big("a result", 4.55, .1, 64, LAMP); self.go(FadeIn(ok), t=.2)
        # ---- no chain to cut
        self.until(self.T["d1"] - .1); D = Two(); s2 = source("Wei et al. 2022, Table 3 · PaLM 540B, SingleOp"); self.play(*[FadeOut(x) for x in (Q, nums, more, e, ok, g)], FadeIn(D), run_time=.35); self.remove(Q); one = big("one step", 2.9, -.4, 120, LAMP); self.on("d1", .9); self.go(FadeIn(one)); self.on("d1", 3.7); self.play(D.to("x", -4.6), FadeOut(one), run_time=.7); one = big("one step", -4.6, 3.1, 60, LAMP); self.go(FadeIn(one), t=.2); self.on("d1", 4.6); a0, a1 = big("94", .5, 2.65, 88), big("94", 4.2, 2.65, 88); l0, l1 = big("straight away", .5, -2.92, 42, SOFT), big("with lines", 4.2, -2.92, 42, SOFT); self.play(D.to("s0", 1.), FadeIn(l0), FadeIn(s2), run_time=.55); self.go(FadeIn(a0), t=.2); self.on("d1", 6.4); self.play(D.to("s1", 1.), FadeIn(l1), run_time=.5); self.go(FadeIn(a1), t=.2)
        self.on("d1", 7.9); self.play(*[FadeOut(x) for x in (one, a0, a1, l0, l1, s2)], D.to("l", 0.), D.to("r", 1.), run_time=.4); b = big("birthday?", -3.3, .1, 74); self.go(FadeIn(b), t=.3); g = tag(); self.go(FadeIn(g), t=.2); self.on("d1", 9.6); self.play(D.to("n", 34., rate_func=linear), run_time=3.3); self.finish(END)
