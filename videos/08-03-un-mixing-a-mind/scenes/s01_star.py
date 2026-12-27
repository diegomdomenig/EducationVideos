"""8.3, scene 1: the star. The dots are the ones of experiments/star.py: five ideas on the wheel of 8.2, each in one text out of ten, with a random strength."""
from kit import *

T = dict(a1=0.5, b1=12.4, c1=21.6, d1=36.1)
END = 51.1
MUSIC = [(0, .4), (6, .7), (9.8, .5), (10.6, .1), (12, .7), (20, .6), (34, .5), (37, .15), (43, .7), (49, .5)]
FEW, MANY = COUNT == 1, COUNT > 1; HERE_ = .74 * SPOKES[0] + .62 * SPOKES[1]      # the text we follow at the start
def sky(m, c, v):
    """n: how many dots have come down. hot 1: those of one idea are gold, -1: those of several. lp: the dial."""
    X, Y, R = v["x"], v["y"], v["R"]; P, w = star(float(np.exp(v["lp"]))); k = np.clip((v["n"] * 1.12 - COMES) / .12, 0, 1); f = (1 - k)[:, None]; Q = np.array([X, Y]) + R * P + f * np.c_[FROM * 2.2, np.full(N5, 7.6)] ; w = w * (k > 0) * (.62 - .30 * clip((v["lp"] + 2.3) / 2.3)); h = v["hot"]
    a, b = w * FEW, w * MANY; u = w * (COUNT == 0); dim = "#77819B"; dots(m, c, [(Q, mix(rgb(INK), rgb(GOLD) if h > 0 else rgb(dim), abs(h)), a * (1 - .45 * max(0, -h))), (Q, mix(rgb(INK), rgb(GOLD) if h < 0 else rgb(dim), abs(h)), b * (1 - .45 * max(0, h))), (Q, INK, u)], r=.0095 * R, halo=.8)
def over(m, c, v):
    X, Y, R = v["x"], v["y"], v["R"]; O = np.array([X, Y]); g = v["first"]
    if g > .01 or v["page"] > .01:
        p = O + R * HERE_; q = v["fly"]; at = mix((-.0, 1.0), p, q)
        if v["push"] > .01: a = O + .74 * R * SPOKES[0]; arrow(c, O, a, .15, INK, v["push"], .42, .6); arrow(c, a, p, .15, INK, v["push"], .42, .6)
        if v["river"] > .01: arrow(c, O, mix(O, p, max(.02, v["grow"])), .20, WAVE, v["river"], .62, 1.2)
        if v["page"] > .01: slip(c, *at, float(mix(4.6, .16, q)), v["page"], lines=5)
        if g > .01: glow(c, *p, 1.0, WARM, .8 * g); disc(c, *p, .09, "#FFFFFF", g)
    if v["two5"] > .01:
        a = O + .82 * R * SPOKES[1]; p = a + .66 * R * SPOKES[0]; k = clip(v["two5"]); arrow(c, O, a, .13, GOLD, k, .4, .6); arrow(c, a, mix(a, p, clip(v["two5"] - 1) + .01), .13, INK, k * (v["two5"] > 1), .4, .6); disc(c, *p, .10, "#FFFFFF", k); glow(c, *p, .9, WARM, .8 * k)


class Star(VoiceScene):
    T, sid = T, "s01_star"
    def construct(self):
        W = Wheel(z=-5, extra=sky, over=over, x=0., y=-.42, R=3.15, wide=1., known=0., n=0., hot=0., lp=float(np.log(.1)), first=0., page=1., fly=0., push=0., river=0., grow=0., two5=0., **{f"o{i}": 0. for i in range(5)}, **{f"l{i}": .02 for i in range(5)}); self.add(W); tg = tag("illustration: texts I made up")
        self.play(W.to("n", .16, rate_func=linear), run_time=1.0); self.on("a1", "text", d=.1); self.play(W.to("fly", 1.), W.to("n", .30, rate_func=linear), run_time=.75); W.set(page=0., first=1.); self.play(FadeIn(tg), W.to("n", .36, rate_func=linear), run_time=.3); self.on("a1", "place", d=-.25); W.set(river=1.); self.play(W.to("grow", 1.), W.to("n", .52, rate_func=linear), run_time=.8); self.on("a1", "arrows", d=-.35); self.play(W.to("push", 1.), W.to("river", 0.), W.to("n", .62, rate_func=linear), run_time=.5); self.on("a1", "gone", d=-.15); self.play(W.to("push", 0.), W.to("n", .74, rate_func=linear), run_time=.6); self.play(W.to("first", 0.), W.to("n", 1., rate_func=linear), run_time=self.left("a1", "ideas"))
        q = big("how many ideas?", 0, 3.28, 62, GOLD); self.go(FadeIn(q)); self.until(self.T["b1"] - .15); self.play(FadeOut(q), W.to("shock", .99, rate_func=linear), run_time=.5); W.set(shock=0.)
        # ---- five arrows without names
        self.play(*W.lay(L=[1.] * 5, on=[1.] * 5), run_time=.7, rate_func=rate_functions.ease_out_back); self.on("b1", "points", d=-.5)
        for i in range(5): self.play(W.to(f"lit{i}", 1.), run_time=.13)
        self.play(*[W.to(f"lit{i}", 0.) for i in range(5)], run_time=.4); at = [W.tip(i, 1.19) for i in range(5)]; Q = [big("?", *(p + [0, .05]), 72, SOFT) for p in at]; self.on("b1", "wont", d=-.2); self.go(*[FadeIn(q, scale=.6) for q in Q]); self.on("b1", "names", d=-.2); N = [W.called(i, 46, .42 if i in (2, 3) else .50, .9) for i in range(5)]; self.go(*[FadeOut(q) for q in Q], t=.2); self.play(*[FadeIn(n) for n in N], W.to("known", 1.), run_time=.4); self.on("b1", "i", 1, d=-.1)
        for i in range(5): self.play(W.to(f"lit{i}", 1.), run_time=.1)
        self.play(*[W.to(f"lit{i}", 0.) for i in range(5)], run_time=.4); self.until(self.T["c1"] - .05)
        # ---- why it works
        self.on("c1", "rare", d=-.2); p1 = corner("each: 1 text in 10", 42, INK, EDGE); self.on("c1", "1" if False else "one", d=-.3); self.go(FadeIn(p1)); self.on("c1", "most", d=-.1); self.play(W.to("hot", 1.), *[W.to(f"o{i}", .45) for i in range(5)], FadeOut(p1), run_time=.7); self.on("c1", "single", d=-.3); p1 = corner("80%: a single idea", 42, GOLD, GOLD); self.go(FadeIn(p1)); self.on("c1", "push", d=-.3); W.set(b=1., bx=.02, by=0.)
        e = .93 * SPOKES[1]; self.play(W.to("bx", float(e[0])), W.to("by", float(e[1])), W.to("o1", 1.), W.to("lit1", .7), run_time=.9); self.on("c1", "between", d=-.6); self.play(W.to("b", 0.), W.to("lit1", 0.), W.to("hot", -1.), *[W.to(f"o{i}", .3) for i in range(5)], FadeOut(p1), run_time=.5); self.play(W.to("two5", 1.), run_time=.4); self.on("c1", "2" if False else "two", d=-.3); p1 = corner("two ideas or more", 42, GOLD, GOLD); self.play(W.to("two5", 2.), FadeIn(p1), run_time=.6); self.until(self.T["d1"] - .5)
        # ---- the dial
        self.play(FadeOut(p1), *[FadeOut(n) for n in N], W.to("two5", 0.), W.to("hot", 0.), run_time=.3); D = Painted(dial, z=-4, lp=float(np.log(.1))); hd = VGroup(big("how often", DX, 3.42, 44, SOFT), big("each idea comes up", DX, 2.78, 44, SOFT)); self.play(W.to("wide", 0.), W.to("x", 3.4), W.to("y", DY), W.to("R", 2.25), *[W.to(f"o{i}", .7) for i in range(5)], FadeIn(D), FadeIn(hd), run_time=.6); now = live(lambda: said(np.exp(D["lp"])), DX, DY - .16, 52, GOLD, all=[q[1] for q in SAID]); self.add(now)
        self.play(D.to("lp", 0.), W.to("lp", 0.), *[W.to(f"o{i}", 0.) for i in range(5)], run_time=self.left("d1", "spokesdrown", d=.5), rate_func=smooth); self.on("d1", "same", d=-.1); self.play(*[W.to(f"o{i}", .95) for i in range(5)], run_time=.4); self.on("d1", "cant", d=-.3); self.play(*[W.to(f"o{i}", 0.) for i in range(5)], run_time=.5); self.on("d1", "rarity", d=-.4); self.play(D.to("lp", float(np.log(.1))), W.to("lp", float(np.log(.1))), run_time=1.5); self.play(*[W.to(f"o{i}", 1.) for i in range(5)], run_time=.4)
        self.on("d1", "also", d=-.3); self.go(FadeOut(now), FadeOut(D), FadeOut(hd), FadeOut(tg), W.to("wide", 1.), W.to("x", 0.), W.to("y", -.42), W.to("R", 3.15), t=.5)
        n = VGroup(RoundedRectangle(width=12.6, height=2.9, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, -.2, 0]), big("Un-mixing a Mind", 0, .38, 84), big("sparse autoencoders", 0, -.98, 48, GOLD)).set_z_index(24); self.go(FadeIn(n, scale=1.05), t=.5); self.finish(END)
