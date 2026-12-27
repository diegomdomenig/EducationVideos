"""4.2, scene 6: DeepMind's own suspect, then the text in each step."""
from kit import *

T = dict(a1=0.5, b1=10.3, c1=19.7, d1=30.4, e1=38.6)
END = 52.2
MUSIC = [(0, .35), (6.8, 0), (10.2, .7), (15, .35), (30.4, .5), (33, .85), (38.6, .35)]
M = Map()
def chart(m, c, v):
    a = v["a"]; M.grid(c, v, a); M.rule(c, v, CHIN, 15.9, 19.6, DM, .75 * a * v["dm"], .03, [.05, .11])
    if v["k"] > 0: M.rule(c, v, lambda l: KAPLAN(l, .88, 1.6e9), 15.9, 19.6, OA, a * v["k"], .05); M.rule(c, v, lambda l: KAPLAN(l), 15.9, 19.6, OA, a * v["k2"], .06)
    if v["was"] > 0: _, _, k, far = state(2., 0.); M.rule(c, v, lambda l: far + k * (l - TARGET), 15.95, 19.6, GOLD, .45 * a * v["was"], .03, [.14, .12])
    if v["dots"] > 0: dots(c, M, v, v["s"], v["e"], a * v["dots"], shake=.012 * v["shake"] * np.sin(7 * m.time))
def dial(m, c, v): suspect(c, "cool", 4.75, -1.42 - v["dy"], 1.05, v["lit"], m.time, 1 - v["turn"])


def steps(m, c, v):
    """Every stroke is one step of half a million tokens: 317 for the smallest budget, 15,200 for the largest."""
    a = v["a"]; w = 11.6; suspect(c, "text", 0, 2.0, .85, a, m.time)
    for y, n, p in ((-.45, 317, v["p"]), (-2.35, 15200, v["q"])):
        L = w * n / 15200 * p
        if p > 0: slab(c, -5.8, y, max(L, .05), .8, m.time, OA if n < 1000 else DM, a, 0 if n < 1000 else 1)


def two(m, c, v):
    rect(c, -7.2, -2.6, 14.4, .05, EDGE, 1)
    for i, k in enumerate(("cool", "count", "warm", "text")):
        on = mix(.8, .10 if k in ("cool", "text") else 1., v["f"]); x = (-4.95, -1.65, 1.65, 4.95)[i]
        if k in ("count", "warm"): cone(c, x, -2.6, 3.4, 1.5, v["f"])
        suspect(c, k, x, -1.25, mix(.95, 1.12 if on > .5 else .85, v["f"]), on, m.time)


class Cool(Clocked):
    T = T
    def construct(self):
        C = Painted(chart, a=1., s=2., e=0., dots=1., dm=1., k=0., k2=0., was=0., shake=0., **VIEW); D = Painted(dial, z=-3, dy=0., lit=1., turn=0.); fr, nx = M.frame(), M.names(C); src = source("Porian et al. 2024, Figure 1"); r = reading("0.60"); d = label("DeepMind 0.50", 4.75, 1.05, 26, DM); cd = plate("suspected by DeepMind", 4.55, .28, 22, GOLD, GOLD); self.add(C); self.play(*[FadeIn(x) for x in (C, D, fr, nx, src, r, d, cd)], run_time=.4)
        self.at("a1", 2.6); self.go(D.to("turn", 1.), t=2.4); q = label("how far?", -3.0, 1.35, 40); self.at("a1", 5.2); self.go(FadeIn(q), C.to("shake", 1.), t=.4)
        self.at("b1", -.15); self.play(FadeOut(q), FadeOut(r), C.to("shake", 0.), C.to("was", 1.), run_time=.25); self.go(C.to("s", 3.), t=.8); r2 = reading("0.57"); self.go(FadeIn(r2, scale=1.15), t=.3); self.at("b1", 2.4); self.play(cd.animate.shift(4.6 * DOWN).rotate(-.7), D.to("lit", .25), run_time=.9, rate_func=rate_functions.ease_in_quad); self.remove(cd); bt = VGroup(label("better models,", 1.7, -1.05, 30), label("but the same", 1.7, -1.5, 30), label("sizes win", 1.7, -1.95, 30)); self.at("b1", 4.0); self.go(FadeIn(bt), t=.4)
        self.at("c1", .3); r3 = reading("0.60"); self.play(FadeOut(bt), C.to("s", 2.), C.to("was", 0.), FadeOut(r2), FadeOut(D), run_time=.8); self.go(FadeIn(r3), t=.3)
        self.at("c1", 2.2); S = Painted(steps, a=1., p=0., q=0.); s2 = source("steps: our sums from Porian et al. 2024, Figure 1"); self.play(*[FadeOut(x) for x in (C, fr, nx, r3, d, src)], FadeIn(S), FadeIn(s2), run_time=.4); hf = label("half a million tokens in every step", 0, .45, 34); self.at("c1", 4.2); self.go(FadeIn(hf), t=.3); self.at("c1", 5.9); self.go(S.to("p", 1.), t=.7); a_ = label("small run: 317 steps", -3.3, -.17, 32, OA); self.go(FadeIn(a_), t=.3); self.at("c1", 8.0); self.go(S.to("q", 1.), t=.9); b_ = label("large run: 15,200 steps", 0, -2.95, 32, DM); self.go(FadeIn(b_), t=.3)
        self.at("d1", -.15); r3 = reading("0.60"); fr, nx = M.frame(), M.names(C); src = source("Porian et al. 2024, Figure 1"); C.set(s=2.); self.play(*[FadeOut(x) for x in (S, hf, a_, b_, s2)], *[FadeIn(x) for x in (C, fr, nx, src, r3, d)], run_time=.4); self.remove(S); self.at("d1", 1.6); self.go(C.to("e", 1.), FadeOut(r3), t=1.9, rate_func=rate_functions.ease_in_out_cubic); r4 = reading("0.50"); self.go(FadeIn(r4, scale=1.25), t=.4)
        # ---- fairness
        self.at("e1", .3); s3 = source("Kaplan et al. 2020, Figure 14"); self.play(C.to("dots", 0.), C.to("dm", 0.), C.to("k", 1.), FadeOut(r4), FadeOut(d), FadeOut(src), FadeIn(s3), run_time=.6); r5 = VGroup(label("OpenAI, as measured", 3.6, -1.45, 28, OA), label("0.88", 3.6, -2.35, 58, OA, "BOLD")); self.go(FadeIn(r5), t=.4); self.at("e1", 5.4); self.go(C.to("k2", 1.), t=.9); r6 = VGroup(label("corrected by OpenAI", -2.4, 1.5, 28, OA), label("0.73", -2.4, 2.1, 58, OA, "BOLD")); self.go(FadeIn(r6), t=.4)
        self.at("e1", 8.9); W = Painted(two, f=0.); self.play(*[FadeOut(x) for x in (C, fr, nx, r5, r6, s3)], FadeIn(W), run_time=.4); self.go(W.to("f", 1.), t=.8); n = VGroup(label("counting", -1.65, -3.2, 36, INK, "BOLD"), label("warm-up", 1.65, -3.2, 36, INK, "BOLD")); self.at("e1", 10.6); self.go(FadeIn(n), t=.4); self.finish(END)
