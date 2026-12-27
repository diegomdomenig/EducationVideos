"""4.2, scene 5: the warm-up that small runs never got out of."""
from kit import *

T = dict(a1=0.5, b1=9.7)
END = 21.2
MUSIC = [(0, .35), (9.5, .35), (16, .7), (19, .4)]
X = lambda t: -5.7 + 1.72 * t; WARM = 1.573; SMALL, LARGE = .72, 6.71


def ramp(m, c, v):
    a = v["a"]; y = .1; top = 2.5; f = lambda t: y + (top - y) * min(1, t / WARM); g = v["draw"]; e = 7.0 * g
    ink(c, GOLD, .10 * a); c.move_to(X(0), y); c.line_to(X(min(WARM, e)), f(e)); c.line_to(X(e), f(e)); c.line_to(X(e), y); c.close_path(); c.fill(); stroke(c, [(X(0), y), (X(min(WARM, e)), f(e)), (X(e), f(e))], .07, GOLD, a); stroke(c, [(X(0), y), (X(7), y)], .03, EDGE, a); stroke(c, [(X(WARM), -2.7), (X(WARM), 2.9)], .035, INK, .7 * a * v["mark"], [.12, .12])
    for L, yy, p, col in ((LARGE, -2.2, v["big"], DM), (SMALL, -1.1, v["small"], OA)):
        if p > 0: w = 1.72 * L * p; slab(c, X(0), yy, w, .62, m.time, col, a, 0); t = L * p; gdot(c, X(t), f(t), .13, INK if col == DM else OA, a)


def trade(m, c, v):
    """One budget: more text, less height. The slab keeps its area."""
    w = mix(1.7, 7.6, v["k"]); h = 1.7 * 4.2 / w; slab(c, -5.2, -2.6, w, h, m.time, OA, v["a"]); stroke(c, [(-5.2, 1.6), (-3.5, 1.6), (-3.5, -2.6)], .035, INK, .55 * v["a"] * ease(.05, .3, v["k"]), [.1, .1])


M = Map()
def chart(m, c, v): a = v["a"]; M.grid(c, v, a); M.rule(c, v, CHIN, 15.9, 19.6, DM, .75 * a, .03, [.05, .11]); dots(c, M, v, v["s"], 0., a)


class Warm(Clocked):
    T = T
    def construct(self):
        R = Painted(ramp, a=1., draw=0., mark=0., big=0., small=0.); self.add(R); il = source("small and large run: our sums from Porian et al. 2024, Figure 1"); n = label("step size", -5.0, 2.95, 28, GOLD); self.play(R.to("draw", 1.), FadeIn(n), run_time=1.5); self.at("a1", 2.2); w = label("warm-up: 1.6 billion tokens", .1, 2.85, 32); self.go(R.to("mark", 1.), FadeIn(w), t=.4)
        self.at("a1", 4.2); b = label("large run: 6.7 billion", 0, -3.0, 28, DM); self.go(R.to("big", 1.), t=1.3); self.go(FadeIn(b), FadeIn(il), t=.3); self.at("a1", 6.6); self.go(R.to("small", 1.), t=.8); s = label("best small run: 0.7 billion", -.3, -.95, 28, OA); self.go(FadeIn(s), t=.3)
        self.at("b1", .1); D = Painted(trade, a=1., k=0.); ax = VGroup(label("size", -5.85, -.5, 34), label("reading", -1.4, -3.2, 34)); self.play(*[FadeOut(x) for x in (R, n, w, b, s, il)], FadeIn(D), FadeIn(ax), run_time=.4); self.remove(R); self.at("b1", 1.5); self.go(D.to("k", 1.), t=3.3); k = label("same bill, smaller model", 1.0, .5, 38, INK); self.go(FadeIn(k), t=.3)
        self.at("b1", 5.35); C = Painted(chart, a=1., s=1., **VIEW); fr, nx = M.frame(), M.names(C); src = source("Porian et al. 2024, Figure 1"); r = reading("0.71"); d = label("DeepMind 0.50", 4.75, 1.05, 26, DM); self.play(*[FadeOut(x) for x in (D, ax, k)], *[FadeIn(x) for x in (C, fr, nx, src, r, d)], run_time=.4); self.remove(D); self.at("b1", 6.3); self.go(C.to("s", 2.), FadeOut(r), t=1.4); r2 = reading("0.60"); self.go(FadeIn(r2, scale=1.15), t=.35); self.finish(END)
