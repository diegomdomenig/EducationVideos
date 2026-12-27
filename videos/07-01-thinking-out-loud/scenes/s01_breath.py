"""7.1, scene 1: a calculation in one breath, then line by line."""
from kit import *

T = dict(a1=0.4, b1=7.1, c1=24.1, d1=31.9)
END = 42.8
MUSIC = [(0, .4), (5, .15), (8, .5), (27, .6), (33, .5), (42, .3)]
E = ["(((3 × 4 − 5) × 2 − 8) × 3 − 10) × 4 − 19", "(((12 − 5) × 2 − 8) × 3 − 10) × 4 − 19", "((7 × 2 − 8) × 3 − 10) × 4 − 19", "((14 − 8) × 3 − 10) × 4 − 19", "(6 × 3 − 10) × 4 − 19", "(18 − 10) × 4 − 19", "8 × 4 − 19", "32 − 19", "13"]
PART = ["3 × 4", "12 − 5", "7 × 2", "14 − 8", "6 × 3", "18 − 10", "8 × 4", "32 − 19"]; SIZE = [66, 70, 80, 88, 100, 108, 130, 150, 230]
flat = lambda s: s.replace(" ", "")


def line(k, y=1.25):
    m = big(E[k], 0, y, SIZE[k]); i = flat(E[k]).index(flat(PART[k])) if k < 8 else 0; m.part = m[i:i + len(flat(PART[k]))] if k < 8 else m; return m


class Sky(Painted):
    """A soft light behind the sum, a tile that waits, and the row of results."""
    def __init__(self, **v): super().__init__(Sky.paint, z=-6, **(dict(a=1., wait=0., n=0., row=1.) | v))
    X = staticmethod(lambda i: -5.6 + 1.6 * i)
    def paint(self, c, v):
        glow(c, 0, 1.2, 7.5, "#5D6B8F", .22 * v["a"])
        if v["wait"] > .01: q = .5 + .5 * np.sin(4.2 * self.time); box(c, 0, -1.55, 2.5, 1.7, .2, PANEL, v["wait"], INK, .05 + .03 * q); glow(c, 0, -1.55, 2.4, INK, (.08 + .14 * q) * v["wait"])
        for i in range(8):
            o = clip01(v["n"] - i) * v["row"]; o > .01 and lamp(c, self.X(i), -2.0, .64 * (.6 + .4 * o), o, o, 0., self.time)
            if i and o > .01: stroke(c, [(self.X(i - 1) + .66, -2.0), (self.X(i) - .66, -2.0)], .07, LAMP, .7 * o)


class Breath(VoiceScene):
    T = T
    def construct(self):
        S = Sky(); m = line(0); self.play(FadeIn(S), FadeIn(m, scale=.94), run_time=.3); self.on("a1", 1.9); q = big("= ?", 0, -1.55, 92); self.play(S.to("wait", 1.), FadeIn(q), run_time=.35); self.on("a1", 3.6); self.play(m.animate(rate_func=there_and_back).scale(1.04), run_time=1.4); self.play(q.animate(rate_func=there_and_back).scale(1.18), run_time=1.0)
        self.on("b1", 1.6); self.play(S.to("wait", 0.), FadeOut(q), run_time=.35)
        when = [4.4, 6.3, 7.6, 9.0, 10.6, 11.9, 13.5, 15.6]; ask = [3.4, 5.3, 6.8, 8.1, 10.0, 11.2, 12.4, 14.2]; nums = []
        for k in range(8):
            self.on("b1", ask[k]); self.go(m.part.animate.set_color(LAMP).scale(1.03), t=.25); self.on("b1", when[k], d=-.22); new = line(k + 1); n = label(str(N[k]), S.X(k), -2.0 - .29, 56, PENCIL, "BOLD").set_z_index(9); nums.append(n)
            self.play(FadeOut(m, scale=.92), FadeIn(new, scale=1.06), S.to("n", k + 1.), FadeIn(n), run_time=.38); self.remove(m); m = new
        # ---- out of reach, and now you have it
        self.on("c1", .2); self.play(LaggedStart(*[n.animate(rate_func=there_and_back).scale(1.14) for n in nums], lag_ratio=.45), run_time=3.4); self.on("c1", 3.9); full = big(E[0] + " =", -1.0, 1.25, 60); ans = plate("13", 5.75, 1.25, 62, GOLD, GOLD); self.play(m.animate.move_to(ans).scale(.3).set_opacity(0), FadeIn(full), run_time=.5); self.remove(m); self.on("c1", 6.4); self.go(FadeIn(ans, scale=1.3), t=.3)
        # ---- a model with the same trouble
        self.until(self.T["d1"] - .1); K = Painted(self.machine, w=0., pap=0., a=1., red=0.); self.play(*[FadeOut(x) for x in (*nums, full, ans)], S.to("row", 0.), FadeIn(K), run_time=.4); it = pinned("(((3 × 4 − 5) × 2 …", lambda: (-3.35, -3.12, 1., 1.), 34); self.go(FadeIn(it), t=.2); self.play(K.to("w", 1.), run_time=.8); bad = plate("29", -3.35, 3.05, 56, WRONG, WRONG); self.go(FadeIn(bad, shift=UP * .4), t=.25)
        self.on("d1", 2.4); self.play(K.to("pap", 1.), run_time=1.5); good = plate("13", 3.35, 3.05, 56, INK, INK); self.on("d1", 4.3); self.go(FadeIn(good, shift=UP * .4), t=.3); g = tag(); self.go(FadeIn(g), t=.2); self.on("d1", 5.2); ti = VGroup(big("Thinking", 0, 1.3, 165), big("Out Loud", 0, -1.3, 165)); self.play(FadeOut(K), FadeOut(it), FadeOut(bad), FadeOut(good), FadeOut(g), run_time=.35); self.remove(K); self.play(FadeIn(ti, scale=.94), run_time=.5); self.play(ti.animate.scale(1.05), run_time=max(.5, END - .5 - self.renderer.time), rate_func=linear); self.finish(END)
    @staticmethod
    def machine(m, c, v):
        tower(c, -3.35, -2.6, 3.6, 4.7, 6, v["a"], m.time, v["w"]); rect(c, -5.6, -3.45, 4.5, .66, PAPER, v["a"]); p = v["pap"]; tower(c, 3.35, -2.6, 3.6, 4.7, 6, v["a"], m.time + 3, (p * 3) % 1. if p < .999 else 1.); paper(c, 3.35, -3.12, 5.2, 1.02, v["a"], 3 * p, .28)
