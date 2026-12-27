"""4.2, scene 1: one budget, two answers."""
from kit import *

T = dict(a1=0.5, b1=14.4, c1=24.6)
END = 32.0
MUSIC = [(0, .5), (12.6, .1), (14.4, .45), (23, .2), (24.6, .5), (29.3, .8)]
G = np.random.default_rng(4); N = 1400; LX, LY = G.uniform(-7, 7, N), G.uniform(-3.9, 3.9, N); PH = G.uniform(0, 6.3, N); SX, SY = (np.arange(N) % 56 + .5) / 56, (np.arange(N) // 56 + .5) / 25
U = 6.3 / 804; H1, H2 = 804 * U, 70 * U; W2 = 6.2; W1 = W2 * H2 / H1; Y0 = -3.0; MW = MH = (W2 * H2) ** .5
Z0 = 2.3; CL = G.normal(0, 1, (2, 170)); CX = G.uniform(0, 1, (2, 170))


def budget(m, c, v):
    g, a = v["gather"], v["a"]
    if g < .995:
        k = ease(0, 1, g); x = mix(LX, MW * Z0 * (SX - .5), k); y = mix(LY, -.6 + MH * Z0 * (SY - .5), k); o = (.35 + .5 * np.sin(1.7 * m.time + PH) ** 2) * v["in"]
        for i in range(N): ink(c, "#F7E9C4" if i % 5 else "#FFFFFF", o[i] * a); c.rectangle(x[i] - .035, y[i] - .022, .07, .044); c.fill()
    if g > .6:
        o = ease(.6, 1, g) * a; p, q = v["one"], v["two"]; z = mix(Z0, 1, ease(0, .7, p))          # the camera steps back while the budget is copied
        h = z * MH * (H1 / MH) ** p; w = z * z * MW * MH / h; slab(c, mix(0, -4.35, p) - w / 2, mix(-.6 - z * MH / 2, Y0, p), w, h, m.time, OA if p > .5 else DM, o * min(1, p * 9))
        h = z * MH * (H2 / MH) ** q; w = z * z * MW * MH / h; slab(c, mix(0, 2.35, max(p * .8, q)) - w / 2, mix(-.6 - z * MH / 2, Y0, q), w, h, m.time + 2, DM, o)


def scissors(m, c, v):
    """Two clouds of runs with their lines, which meet at the small end and part at the large one."""
    a = v["a"]; x0, x1 = -5.6, 3.6
    for j, (k, col, f) in enumerate(((.62, OA, v["l"]), (.33, DM, v["r"]))):
        y = lambda x: -2.6 + (k * (x - x0)); n = int(170 * f)
        for i in range(n): x = x0 + (x1 - x0) * CX[j, i]; disc(c, x, y(x) + .36 * CL[j, i], .045, col, .55 * a)
        beam(c, (x0, y(x0)), (mix(x0, x1 + .6, f), y(mix(x0, x1 + .6, f))), col, a, .06)
    s = v["gap"]
    if s > .01: X = 4.45; lo, hi = -2.6 + .33 * 9.8, -2.6 + .62 * 9.8; arrow(c, (X, (lo + hi) / 2), (X, mix((lo + hi) / 2, hi - .1, s)), .06, INK, a, .28); arrow(c, (X, (lo + hi) / 2), (X, mix((lo + hi) / 2, lo + .1, s)), .06, INK, a, .28)


def shelf(m, c, v):
    a = v["a"]; rect(c, -7, -3.05, 14, .05, EDGE, a)
    for i, k in enumerate(("cool", "count", "warm", "text")): suspect(c, k, -4.8 + 3.2 * i, -1.9, .92, .10 * a + v["lit"] * .55 * ease(i * .2, i * .2 + .4, v["lit"]), 0., .8)


class Answers(Clocked):
    T = T
    def construct(self):
        B = Painted(budget, a=1., gather=0., one=0., two=0., **{"in": 0.}); self.add(B); self.go(B.to("in", 1.), t=.4); self.at("a1", .2); self.go(B.to("gather", 1.), t=1.9, rate_func=rate_functions.ease_in_out_cubic)
        n = label("one budget: Gopher, DeepMind 2021", 0, 2.6, 36); self.at("a1", 2.4); self.go(FadeIn(n), t=.4)
        self.at("a1", 4.6); self.go(FadeOut(n), t=.3); self.go(B.to("one", 1.), t=2.6, rate_func=rate_functions.ease_in_out_cubic); q = VGroup(label("OpenAI's rule", -1.95, 2.65, 34, OA), label("800 billion", -1.95, 2.0, 46, INK, "BOLD")); self.at("a1", 7.7); self.go(FadeIn(q), t=.4)
        s = VGroup(label("DeepMind's rule", 2.35, -1.2, 34, DM), label("70 billion", 2.35, -1.85, 46, INK, "BOLD")); self.at("a1", 9.4); self.go(B.to("two", 1.), t=2.0, rate_func=rate_functions.ease_in_out_cubic); self.go(FadeIn(s), t=.4); ax = VGroup(label("height: parameters. Width: text. Area: the bill.", 2.35, -3.5, 24, SOFT)); self.go(FadeIn(ax), t=.4)
        self.at("b1", -.2); S = Painted(scissors, a=1., l=0., r=0., gap=0.); il = tag(); self.play(FadeOut(B), FadeOut(q), FadeOut(s), FadeOut(ax), FadeIn(S), FadeIn(il), run_time=.45); self.go(S.to("l", 1., rate_func=linear), S.to("r", 1., rate_func=linear), t=3.2)
        e = VGroup(label("800 billion", 5.75, 3.2, 28, OA), label("70 billion", 5.55, .15, 28, DM), label("OpenAI, 2020", -1.6, 1.6, 30, OA), label("DeepMind, 2022", 1.6, -2.1, 30, DM)); self.go(FadeIn(e[2]), FadeIn(e[3]), t=.4); self.at("b1", 6.9); self.go(FadeIn(e[0]), FadeIn(e[1]), S.to("gap", 1.), t=.6); x = label("× 12", 5.45, 1.85, 40, INK, "BOLD"); self.go(FadeIn(x), t=.3)
        self.at("c1", -.25); K = Painted(shelf, a=1., lit=0.); self.play(FadeOut(S), FadeOut(e), FadeOut(x), FadeOut(il), FadeIn(K), run_time=.4); t = title("Two Labs, One Curve", y=1.3, size=82); u = label("Kaplan vs Chinchilla", 0, .55, 38, SOFT); self.at("c1", .4); self.go(FadeIn(t, shift=.15 * UP), FadeIn(u), t=.6); self.at("c1", 1.7); self.go(K.to("lit", 1.), t=1.8); self.finish(END)
