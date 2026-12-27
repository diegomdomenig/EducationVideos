"""8.6, scene 4: one half of the thought at a time. Lindsey et al. 2025, figure of the interventions on the Dallas sentence."""
from kit import *

T = dict(a1=0.5, b1=8.2, c1=25.9, d1=31.6, e1=44.3)
END = 51.5
MUSIC = [(0, .5), (20, .2), (24, .6), (47, .4)]
SETS = dict(aus=[("Austin", 98)], tex=[("Texas", 76), ("Austin", 1)], alb=[("Albany", 34), ("another capital", 33)], non=[("the top word", 11), ("Austin", 6)])


def right(m, c, v):
    """What goes on beside the map: arrows into the river and out of it, and the question."""
    for k, y, d in (("add", 1.3, 1), ("minus", -1.3, -1)):
        z = v[k]
        if z > .01: col = GOLD if d > 0 else INK; p, q = ((6.35, y), (6.35 - 3.4 * z, y)) if d > 0 else ((3.0, y), (3.0 + 3.4 * z, y)); arrow(c, p, q, .42, col, 1., 1.15, 1.); stamp(c, T_("add" if d > 0 else "take away", 54, col), CX, y + .95, z)
    if v["ask"] > .01: p = .5 + .5 * np.sin(3.4 * m.time); glow(c, CX, .1, 3.0, GOLD, (.25 + .3 * p) * v["ask"]); stamp(c, T_("?", 330, GOLD), CX, .1, v["ask"], 1 + .06 * p)


class Halves(VoiceScene):
    T, sid = T, "s04_halves"
    def climb(self, M, end):
        """The light runs up again and again until `end`, and never arrives."""
        n = max(1, round((end - self.renderer.time) / 1.9)); d = (end - self.renderer.time) / n
        for _ in range(n): M.set(run=.001); self.play(M.to("run", .999), run_time=d, rate_func=linear)
        M.set(run=0.)
    def construct(self):
        T_("?", 330, GOLD); T_("add", 54, GOLD); T_("take away", 54, INK); M = Map(sets=SETS, extra=right, **{**Map.ALL, "minus": 0., "ask": 0., "add": 0.})
        self.go(FadeIn(M), t=.35); so = credit("Lindsey et al. 2025", -3.38, 26); self.on("a1", "test", d=-.3); self.play(M.to("test", 1.), *[M.to(k, x) for k, x in Map.SMALL.items()], run_time=.9); self.on("a1", "add", d=-.3); self.play(M.to("add", 1.), run_time=.5); self.on("a1", "take", d=-.2); self.play(M.to("minus", 1.), run_time=.5); self.until(self.T["b1"] - .1)
        self.play(M.to("add", 0.), M.to("minus", 0.), M.to("next", 1.), run_time=.35); self.play(M.to("b_aus", 1.), FadeIn(so), run_time=.7)
        # ---- one half: say a capital
        self.on("b1", "1", 1, d=-.2); self.play(*[M.to(k, .2) for k in ("s_say", "s_cap", "s_sta")], run_time=.4); self.on("b1", "other", d=-.2); self.play(*[M.to(k, 1.) for k in ("s_say", "s_cap", "s_sta")], *[M.to(k, .2) for k in ("s_tex", "s_dal")], run_time=.4); self.on("b1", "so", d=-.1); self.play(*[M.to(k, 1.) for k in ("s_tex", "s_dal")], run_time=.35)
        self.on("b1", "turn", d=.0); self.play(M.to("d_say", 1.), M.to("s_say", 0.), M.to("b_aus", 0.), run_time=.9); self.play(M.to("s_aus", .18), run_time=.4); self.climb(M, self.t("b1", "what", d=-.2)); self.play(M.to("ask", 1.), run_time=.4); self.climb(M, self.T["c1"] - .15); self.play(M.to("ask", 0.), run_time=.15); self.play(M.to("b_tex", 1.), run_time=.8); self.on("c1", "knows", d=-.2); self.play(M.v["s_tex"].animate(rate_func=there_and_back).set_value(.45), run_time=.8); self.climb(M, self.t("c1", "lost", d=-.1)); self.play(M.v["d_say"].animate(rate_func=there_and_back).set_value(.4), run_time=.8)
        # ---- the other half: Dallas
        self.until(self.T["d1"] - .1); self.play(M.to("b_tex", 0.), M.to("d_say", 0.), M.to("s_say", 1.), M.to("s_aus", 1.), run_time=.6); self.on("d1", "turn", d=-.1); self.play(M.to("d_dal", 1.), M.to("s_dal", 0.), run_time=.8); self.on("d1", "texas", d=-.1); self.play(M.to("s_tex", 0.), run_time=.6); self.play(M.to("s_aus", 0.), run_time=.4); self.on("d1", "names", d=-.2); self.play(M.to("b_alb", 1.), run_time=.9)
        self.on("d1", "capital", 1, d=-.4); self.play(M.v["s_say"].animate(rate_func=there_and_back).set_value(.4), run_time=.8)
        # ---- only Texas
        self.until(self.T["e1"] - .15); self.play(M.to("b_alb", 0.), M.to("d_dal", 0.), M.to("s_dal", 1.), M.to("s_tex", 1.), M.to("s_aus", 1.), run_time=.45); self.on("e1", "texas", d=-.4); self.play(M.to("d_tex", 1.), M.to("s_tex", 0.), run_time=.5); self.play(M.to("s_aus", .21), M.to("b_non", 1.), run_time=.7); self.on("e1", "shortcut", d=-.2); self.play(M.to("halo", 1.), run_time=.5); self.on("e1", "itself", d=-.2); self.play(M.v["halo"].animate(rate_func=there_and_back).set_value(.2), run_time=.9); self.finish(END)
