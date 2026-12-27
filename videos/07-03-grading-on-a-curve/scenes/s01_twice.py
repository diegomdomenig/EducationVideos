"""7.3, scene 1: the same right answer, twice. One is worth seven times as much as the other."""
from kit import *

T = dict(a1=0.5, b1=18.8, c1=33.9)
END = 40.9
MUSIC = [(0, .6), (17, .4), (22, .5), (28, .15), (32, .8), (38, .5)]
LINE = "5 × 3 + 7 = 22"; PX = lambda s, i: (-3.52 if s == 0 else 3.52) + (i % 4 - 1.5) * 1.56; PY = lambda i: 1.02 - 1.62 * (i // 4)


def twice(m, c, v):
    """Two tiles with their pushes. up: the arrows. n: the other tiles arrive. q: how nervous they are. m: the answers move to their place in the group. y: how high the two answers hang"""
    a = v["a"]
    for s, h in ((0, 4.6), (1, .665)):
        o = a * v[f"o{s}"]; x = -3.52 if s == 0 else 3.52; f = v[f"u{s}"] * (1 - v["m"]); q = v["m"]
        if f > .01: y0 = -1.15 + .05 * np.sin(3.2 * m.time + s); pulse = .75 + .25 * np.sin(4 * m.time + 2 * s); glow(c, x, y0 + h * f * .7, 1.0 + .45 * h, COIN, .28 * o * pulse); spike(c, x, y0, 1.35, h * f, COIN, o); [s and v["st"] > k and spike(c, x, y0 + h * (k + 1) + .5 * (1 - clip01(v["st"] - k)), 1.35, h - .06, COIN, .5 * o * clip01(v["st"] - k) * f) for k in range(6)]
        for i in range(8):
            if i == ODD: continue
            f = clip01(v["n"] * 1.6 - .6 * i / 8); w = .05 * v["q"] * np.sin(9 * m.time + 1.7 * i + s); tile(c, PX(s, i) + w, PY(i) + .06 * v["q"] * np.sin(7 * m.time + 2.3 * i) - .5 * (1 - f), 1.36, 1.42, o * f, 0.)
        b = v["big"]; X, Y = mix(mix((x, v["y"]), (0, 1.8 - 3.6 * s), b), (PX(s, ODD), PY(ODD)), q); ww, hh = mix(mix((6.3, 1.5), (12.7, 2.9), b), (1.36, 1.42), q); glow(c, X, Y, min(3.6, .55 * ww), COIN, .25 * o); tile(c, X, Y, ww, hh, o, 1., True)


class Twice(VoiceScene):
    T, sid = T, "s01_twice"
    def construct(self):
        M = Painted(twice, a=1., o0=0., o1=0., u0=0., u1=0., n=0., q=0., m=0., y=-2.2, big=1., st=0.); self.add(M); L = [num(LINE, 0, y, 124, COIN) for y in (1.36, -2.24)]; L2 = [num(LINE, x, -2.42, 62, COIN).get_center() for x in (-3.52, 3.52)]; self.play(M.to("o0", 1.), FadeIn(L[0]), run_time=.35); self.on("a1", "twice", d=-.25); self.play(M.to("o1", 1.), TransformFromCopy(L[0], L[1]), run_time=.6)
        self.on("a1", "same", 1, d=-.1); eq = num("=", 0, -.2, 60); self.go(FadeIn(eq), t=.3); self.on("a1", "down", d=-.1); self.play(*[LaggedStart(*[Indicate(g, scale_factor=1.3) for g in q], lag_ratio=.35) for q in L], run_time=1.0); self.on("a1", "right", d=-.2); self.go(Indicate(L[0], scale_factor=1.06), Indicate(L[1], scale_factor=1.06), t=.7); self.on("a1", "learn", d=-.2); self.play(FadeOut(eq), M.to("big", 0.), *[q.animate.scale(.5).move_to(p) for q, p in zip(L, L2)], run_time=.8)
        self.on("a1", "left", d=-.1); self.play(M.to("u0", 1.), run_time=1.0); self.on("a1", "two", d=-.2); n0 = num("+2.65", -.95, .15, 88, COIN); self.go(FadeIn(n0, shift=UP * .3), t=.35); self.on("a1", "right", 1, d=-.2); self.play(M.to("u1", 1.), run_time=.5); self.on("a1", "nought", d=-.2); n1 = num("+0.38", 5.45, -.95, 66, COIN); self.go(FadeIn(n1, shift=UP * .2), t=.35); self.on("a1", "hardly", d=-.1); self.play(M.to("u1", 1.45, rate_func=there_and_back), run_time=.7); self.play(M.to("u1", 1.45, rate_func=there_and_back), run_time=.7); self.on("a1", "nudge", d=.35); self.play(M.to("st", 6.), run_time=self.left("b1", "seven", d=-.25, least=1.), rate_func=linear)
        self.on("b1", "seven", d=-.2); x7 = num("7 ×", -.95, 1.9, 120); self.go(FadeIn(x7, scale=.8), t=.35); self.on("b1", "mistake", d=-.2); self.go(Indicate(x7), t=.6); self.play(M.to("st", 0.), run_time=.4)
        # ---- the hidden groups
        self.on("b1", "hiding", d=-.3); s22 = [num("22", PX(s, ODD), PY(ODD) - .22, 60, COIN) for s in (0, 1)]; self.go(FadeOut(x7), *[FadeOut(q) for q in L], t=.2); self.play(M.to("m", 1.), *[q.animate.move_to([x, 2.72, 0]) for q, x in ((n0, -3.52), (n1, 3.52))], run_time=.8); self.play(*[FadeIn(q) for q in s22], M.to("n", 1.), run_time=.9)
        self.on("b1", "seven", 1, d=-.1); self.play(M.to("q", .6), run_time=.6); self.on("b1", "what", 1, d=-.1); qm = [num("?", x, -2.95, 120) for x in (-3.52, 3.52)]; self.play(*[FadeIn(q, scale=.7) for q in qm], M.to("q", 1.), run_time=.5); self.until(self.T["c1"] - 1.6); self.go(*[Indicate(q, scale_factor=1.2) for q in qm], t=.9)
        # ---- title
        self.until(self.T["c1"] - .15); ti = title("GRPO", "Grading on a Curve", y=.35, size=96); self.swap([M.to("a", 0.), *[FadeOut(q) for q in (*qm, *s22, n0, n1)]], [FadeIn(ti)]); self.on("c1", "both", d=-.2); b = [num("+2.65", -3.52, -2.9, 96, COIN), num("+0.38", 3.52, -2.9, 96, COIN)]; self.go(*[FadeIn(q) for q in b], t=.4); self.on("c1", "method", d=-.2); self.go(Indicate(ti[0]), t=.8); self.finish(END)
