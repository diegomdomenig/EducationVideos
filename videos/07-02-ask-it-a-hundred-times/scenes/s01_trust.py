"""7.2, scene 1: forty answers, twenty-four of them wrong. Nine crates of pears, a model that's right forty percent of the time, and the chance that a vote gets it right."""
from kit import *

T = dict(a1=0.5, b1=9.2, c1=17.8, d1=27.7, e1=37.2, f1=42.9)
END = 49.7
MUSIC = [(0, .5), (8, .2), (11, .5), (33, .1), (37, .7), (50, .5)]
G40 = grid(40, 8, 1.62, 1.16, 1.40, .84, y=-.42); r0 = np.random.default_rng(4); LAG = r0.uniform(0, .8, 40)
ABOVE = G40 + np.array([0, 8.5, 0, 0, 0]); PART = [(.4, INK), *[(.1, WRONG)] * 6]
def ballot(m, c, v):
    """The bar: 40% white, and the rest cracks into six wrong answers. Then the box that counts, and the gauge."""
    if v["bar"] > .01:
        W, H, x, y = 12.6, 2.1, -6.3, -.75; box(c, 0, y, W + .16, H + .16, .1, "#2A2F3D", v["bar"]); w = .4 * W * v["fill"]; g = cairo.LinearGradient(0, y - H / 2, 0, y + H / 2); g.add_color_stop_rgba(0, .74, .76, .82, v["bar"]); g.add_color_stop_rgba(1, 1, 1, 1, v["bar"]); c.set_source(g); c.rectangle(x, y - H / 2, w, H); c.fill()
        for k in range(6):
            q = sm(0, 1, v["crack"] * 2.2 - .22 * k)
            if q > .01: X = x + W * (.4 + .1 * (k + .5)); Y = y - .10 * np.sin(np.pi * q) - .06 * q * np.sin(1.6 * m.time + 2 * k); box(c, X, Y, .1 * W - .10 * q, H - .10 * q, .08, "#8E2F3E", v["bar"] * q, WRONG, .035)
    if v["urn"] > .01:
        a = v["urn"]; k = .06 * np.exp(-((m.time * 6) % 1.) * 3) * v["busy"]; glow(c, -3.5, -1.5, 3.4, INK, .16 * a); box(c, -3.5, -1.5 + k, 4.6, 3.6, .22, "#262C3B", a, SOFT, .06); box(c, -3.5, .42 + k, 5.0, .42, .12, "#39405A", a, SOFT, .05); box(c, -3.5, .45 + k, 2.2, .12, .05, "#0B0D13", a)
        for j in range(7): h = v["count"] * [16, 5, 5, 4, 4, 3, 3][j] / 16; rect(c, -5.35 + .55 * j, -3.0 + k, .38, 2.5 * h * (.96 + .04 * np.sin(5 * m.time + j)), "#C6CBD8", .85 * a)
        gauge(c, 3.4, -1.5, 2.7, v["dial"] + .012 * v["shake"] * np.sin(9 * m.time), a, GOLD if v["dial"] > .9 else INK)


class Trust(VoiceScene):
    T, sid = T, "s01_trust"
    def construct(self):
        tg = tag(); S = Slips(NP, GP, ABOVE, z=2, sway=1.); self.add(S, tg); self.play(S.move(G40, "fall", LAG), run_time=1.5); self.on("a1", "24", d=-.2)
        w = plate("24 of these are wrong", 0, 3.2, 44, REDDISH, WRONG); self.go(FadeIn(w, shift=DOWN * .2), t=.4); self.on("a1", "trust", d=-.1); self.play(S.to("sway", 3.), run_time=1.2); self.on("b1", d=-.5)
        C = Painted(lambda m, c, v: crates(c, m.time, v["come"], v["rot"], v["drop"], 0, v["y"], v["s"], v["a"]), z=1, come=0., rot=0., drop=0., y=.98, s=1., a=1.); self.add(C)
        self.play(S.move(ABOVE + np.array([0, -18, 0, 0, 0]), "slide", LAG * .4), FadeOut(w), C.to("come", 10., rate_func=linear), run_time=1.6); self.remove(S)
        L = VGroup(*[plate(s, 0, -2.85, 48) for s in ("9 × 14 pears", "− 17 bad", "× 3 coins", "= ?")]).arrange(RIGHT, buff=.28).move_to([0, -2.85, 0]); L[1][1].set_color(REDDISH); q = L[3]; q[1].set_color(GOLD); q[0].set_stroke(GOLD); self.on("b1", "14", d=-.1); self.go(FadeIn(L[0]), t=.35); self.on("b1", "17", d=-.2); self.play(C.to("rot", 1., rate_func=linear), FadeIn(L[1]), run_time=.9); self.play(C.to("drop", 1., rate_func=linear), run_time=1.); self.on("b1", "3", d=-.2); self.go(FadeIn(L[2]), t=.35); self.on("b1", "how", d=0.); self.go(FadeIn(q), t=.35); self.on("c1", d=-.35)
        B = Painted(ballot, z=0, bar=0., fill=0., crack=0., urn=0., busy=0., count=0., dial=0., shake=0.); self.add(B); self.play(C.to("s", .44), C.to("y", 2.25), *[FadeOut(m) for m in L], B.to("bar", 1.), run_time=.8); self.on("c1", "only", d=-.2)
        p = label("40%", -3.78, -1.07, 96, PENCIL, "BOLD").set_z_index(6); r1 = label("right", -3.78, -2.75, 52, INK, "BOLD"); self.play(B.to("fill", 1.), run_time=.8); self.go(FadeIn(p), FadeIn(r1), t=.3); self.on("c1", "slips", d=-.2); self.play(B.to("crack", 1., rate_func=linear), run_time=1.6)
        N = VGroup(*[label(s, -6.3 + 12.6 * (.4 + .1 * (k + .5)), -.9, 40, "#FFFFFF", "BOLD") for k, s in enumerate(PEARS[1:])]).set_z_index(6); r2 = label("six wrong answers", 2.5, -2.75, 52, REDDISH, "BOLD"); self.on("c1", "6", d=-.2); self.play(LaggedStart(*[FadeIn(n) for n in N], lag_ratio=.15), FadeIn(r2), run_time=.9); self.on("d1", d=-.3)
        S = Slips(NP, GP, ABOVE, z=3); self.add(S); self.play(FadeOut(C), FadeOut(p), FadeOut(r1), FadeOut(r2), FadeOut(N), B.to("bar", 0.), B.to("urn", 1.), run_time=.5); self.remove(C)
        cut = np.array([[-3.5, .05, 1.0, .58, 0]] * 40); lag = np.arange(40) / 9; S.slot = .47; self.play(S.move(np.array([[-3.5 + 2.4 * np.sin(2.4 * i), 2.1 + .16 * (i % 9), 1.1, .62, .2 * np.sin(i)] for i in range(40)]), "slide", LAG), run_time=.9)
        q = label("?", 3.4, -.1, 150, GOLD, "BOLD"); h = label("chance that the vote is right", 3.35, 2.0, 36, INK, "BOLD"); self.play(S.move(cut, "fall", lag), B.to("busy", 1.), B.to("count", 1.), run_time=2.9); S.v["a"].set_value(0.); self.play(B.to("busy", 0.), run_time=.1); self.on("d1", "chances", d=-.4); self.play(FadeIn(h), FadeIn(q), B.to("shake", 1.), run_time=.4); self.until(self.T["e1"] - .5); self.play(FadeOut(q), run_time=.25)
        self.play(B.to("dial", .99, rate_func=rate_functions.ease_out_cubic), B.to("shake", 0.), run_time=1.); n = label("99%", 3.4, -3.35, 120, GOLD, "BOLD"); self.go(FadeIn(n, scale=1.15), t=.3); self.on("e1", "even", d=-.1); w2 = plate("24 of 40 are wrong", -3.5, 2.05, 40, REDDISH, WRONG); self.go(FadeIn(w2), t=.35); self.on("f1", d=-.3)
        R = Slips(NP, GP, ABOVE, z=0, a=.42); self.add(R); D = self.left("f1", "again", 1, d=1.8, least=3.); self.play(*[FadeOut(m, run_time=.5) for m in (B, h, n, w2)], R.move(ABOVE + np.array([0, -18, 0, 0, 0]), "slide", LAG * 2, rate_func=linear, run_time=D), Succession(Wait(.8), FadeIn(title("Ask It", "a Hundred Times", y=.75, size=104), run_time=.6))); self.finish(END)
