"""6.7, scene 5: when does guessing pay? The hinge, under three rules."""
from kit import *

T = dict(a1=0.4, b1=9.0, c1=19.8, d1=27.7, d2=34.9, e1=41.6, f1=49.6, f2=63.2)
END = 71.7
MUSIC = [(0, .5), (10, .6), (30, .2), (33, .7), (42, .5), (52, .7), (62, .4)]
X0, X1, Y0, U = -5.75, 1.15, -.25, 2.55          # the chart: how sure, 0 to 100; points, one point is U high
px = lambda p: X0 + (X1 - X0) * p


class Hinge(Painted):
    """k: what a wrong answer costs. zone: how much of the "I don't know" zone you see. dot: the 60% case. sheets: ten papers, `n` marked"""
    def __init__(self, **v): super().__init__(Hinge.paint, **(dict(a=1., ln=0., k=0., zone=1., dot=0., sh=0., n=0., idk=0.) | v))
    def py(self, p): return Y0 + U * (p - self["k"] * (1 - p))
    def edge(self): return self["k"] / (1 + self["k"])
    def paint(self, c, v):
        a = v["a"]; bot = -3.05; e = self.edge(); top = Y0 + U + .35
        if e > .002: g = cairo.LinearGradient(0, bot, 0, top); g.add_color_stop_rgba(0, *rgb("#7F6BB0"), .20 * a * v["zone"]); g.add_color_stop_rgba(1, *rgb("#A983F0"), .55 * a * v["zone"]); c.set_source(g); c.rectangle(X0, bot, px(e) - X0, top - bot); c.fill(); stroke(c, [(px(e), bot), (px(e), top)], .05, "#D9C8FF", .9 * a)
        stroke(c, [(X0, bot), (X0, top)], .05, SOFT, a); stroke(c, [(X0, bot), (X1, bot)], .05, SOFT, a); [stroke(c, [(px(q), bot), (px(q), bot + .14)], .04, SOFT, a) for q in (0, .25, .5, .75, 1)]
        dashed(c, [(X0, Y0), (X1, Y0)], .07, "#D9C8FF", v["idk"] * a, (.22, .16))
        if v["ln"] > .01:
            c.save(); c.rectangle(X0 - .02, bot, X1 - X0 + .4, 9); c.clip(); P = [(px(1), self.py(1)), (px(1 - v["ln"]), self.py(1 - v["ln"]))]; [stroke(c, P, w, INK, o * a) for w, o in ((.62, .07), (.34, .12), (.13, 1))]; c.restore(); disc(c, px(1), Y0 + U, .20, "#59617A", a); disc(c, px(1), Y0 + U, .13, INK, a)
        if v["dot"] > .01: x, y = px(.6), max(self.py(.6), bot + .1); dashed(c, [(x, bot), (x, y)], .05, INK, .8 * v["dot"] * a); neg = self.py(.6) < Y0 - .01; light(c, x, y, .21, WRONG if neg else GOLD, v["dot"] * a)
        for i in range(10):
            f = sm(clip(v["sh"] * 1.6 - .6 * i / 10)); x, y = 3.05 + (i % 5) * .84, 1.08 - (i // 5) * 1.16
            if f < .01: continue
            box(c, x, y, .72, 1.02, .05, "#D8D1C0", f * a); [rect(c, x - .25, y + .36 - .13 * q, .50, .05, "#9A9484", f * a) for q in range(2)]; m_ = clip(v["n"] - i)
            if m_ > .01: tick(c, x, y - .17, .19 * m_, a, .09, "#2E8B57") if i < 6 else cross(c, x, y - .17, .17 * m_, a, .09)


NAMES_ = ["GPQA", "MMLU-Pro", "IFEval", "Omni-MATH", "WildBench", "BBH", "MATH", "MuSR", "SWE-bench", "HLE"]
def tests(m, c, v):
    for i in range(10):
        f = sm(clip(v["n"] * 1.5 - .5 * i / 10)); x, y = (i % 5 - 2) * 2.62, 1.30 - (i // 5) * 3.05
        if f > .01: rect(c, x - 1.10, y - 1.30 + .3 * (1 - f), 2.34, 2.64, "#000000", .35 * f * v["a"]); rect(c, x - 1.17, y - 1.32 + .3 * (1 - f), 2.34, 2.64, "#D8D1C0", f * v["a"]); [rect(c, x - .85, y + .48 - .20 * q, 1.7 * (.6 if q == 2 else 1), .07, "#A9A292", f * v["a"]) for q in range(3)]
def guess(m, c, v):
    """An exam question about a birthday, magnified: a wild guess is worth 1/365 of a point."""
    a = v["a"]; x = (-3.3, 3.3); stroke(c, [(-6.3, -1.9), (6.3, -1.9)], .07, SOFT, a); h = .42 * v["g"]; bar(c, x[0], -1.9, 3.0, h, GOLD, a * min(1, 3 * v["g"])); dashed(c, [(x[1] - 1.5, -1.86), (x[1] + 1.5, -1.86)], .10, "#D9C8FF", a * v["i"], (.24, .18))
def blanks(m, c, v):
    """A long exam paper. n: lines filled in; w: marks appear."""
    a = v["a"]
    for i in range(24):
        x, y = -3.45 + (i // 8) * 3.45, 2.75 - (i % 8) * .80; f = clip(v["n"] - i); box(c, x, y, 3.1, .62, .08, "#D8D1C0", a); stroke(c, [(x - 1.35, y - .17), (x + .75, y - .17)], .035, "#9A9484", a)
        if f > .01: r = np.random.default_rng(i); u = np.linspace(0, f, max(2, int(40 * f))); stroke(c, [(x - 1.3 + 1.9 * q, y + .02 + .11 * np.sin(q * 34 + i) * (.5 + .5 * np.sin(9 * q + i))) for q in u], .045, PENCIL, a)
        w = clip(v["w"] - i)
        if w > .01: tick(c, x + 1.12, y, .17 * w, a, .08, "#2E8B57") if (i * 7) % 24 < 7 else cross(c, x + 1.12, y, .15 * w, a, .08)


class Exams(VoiceScene):
    T, sid = T, "s05_exams"
    def rule(self, s, col=INK): return VGroup(tile(s[0], 4.73, 3.20, 48, INK, w=3.9, h=.86), big(s[1], 4.73, 2.19, 42, col))
    def construct(self):
        paper_ = VGroup(sheet(12.4, 3.5), typed(["Question 7"], -5.6, .75, 54, .5, PENCIL, "BOLD"), ink_lines(8.4, 3, .42).move_to([-1.4, -.55, 0])).shift(UP * 1.55); Z = Painted(lambda m, c, v: (box(c, 0, -1.35, 12.4, .9, .14, "#232A3B", v["a"], SOFT, .04), box(c, -6.2 + 6.2 * v["p"], -1.35, 12.4 * v["p"], .9, .14, INK, v["a"])), a=1., p=.02); self.play(FadeIn(paper_), FadeIn(Z), run_time=.4)
        self.on("a1", "60", d=-.4); pc = big("60% sure", 0, -1.35, 60, PENCIL).move_to([-2.5, -1.35, 0]); self.play(Z.to("p", .6), run_time=.7); self.go(FadeIn(pc), t=.25); A1, A2 = tile("answer", -3.2, -2.95, 62, w=5.4, h=1.2), tile("I don’t know", 3.2, -2.95, 62, "#D9C8FF", True, 5.4, 1.2); self.on("a1", "answer", d=-.2); self.go(FadeIn(A1), t=.3); self.on("a1", "know", d=-.4); self.go(FadeIn(A2), t=.3); self.on("a1", "nothing", d=-.2); self.play(A2.animate(rate_func=there_and_back).scale(1.06), run_time=.7)
        # ---- first exam
        self.until(self.T["b1"] - .1); H = Hinge(); ax = VGroup(label("how sure you are", -2.3, -3.62, 34, SOFT), label("points on average", -4.05, 3.28, 34, SOFT)); R1 = self.rule(("right +1", "wrong 0")); self.play(*[FadeOut(m) for m in (paper_, Z, pc, A1, A2)], FadeIn(H), FadeIn(ax), run_time=.5); self.remove(Z); self.on("b1", "right", d=-.2); self.go(FadeIn(R1[0]), t=.3); self.on("b1", "wrong", d=-.2); self.go(FadeIn(R1[1]), t=.3); self.on("b1", "nothing", d=-.2); self.play(H.to("ln", 1.), run_time=.9); self.on("b1", "10", d=-.4); self.play(H.to("sh", 1.), H.to("dot", 1.), run_time=.7); self.on("b1", "6", d=-.5); self.play(H.to("n", 10.), run_time=.8); s1 = big("6 points", 4.73, -1.55, 66, GOLD); self.go(FadeIn(s1), t=.3); self.on("b1", "always", d=-.3); aw = big("always answer", 4.73, -2.75, 40); self.go(FadeIn(aw), t=.3)
        # ---- second
        self.until(self.T["c1"] - .05); R2 = big("wrong −1", 4.73, 2.19, 42, PINK); self.play(FadeOut(aw), FadeOut(s1), FadeOut(R1[1]), H.to("n", 0.), run_time=.35); self.on("c1", "costs", d=-.2); self.play(FadeIn(R2), H.to("k", 1.), H.to("idk", 1.), run_time=1.2); self.on("c1", "still", d=-.2); self.play(H.to("n", 10.), run_time=.6); s2 = big("6 − 4 = 2", 4.73, -1.55, 62, GOLD); self.on("c1", "two", d=-.2); self.go(FadeIn(s2), t=.3); z = big("I don’t know", px(.25), .75, 36, "#E9DDFF"); self.on("c1", "50", d=-.4); p5 = big("below 50%: blank", 4.73, -2.75, 34, "#D9C8FF"); self.play(FadeIn(z), FadeIn(p5), run_time=.4); self.play(H.to("zone", 1.7), run_time=.4); self.play(H.to("zone", 1.), run_time=.4)
        # ---- third
        self.until(self.T["d1"] - .05); R3 = big("wrong −3", 4.73, 2.19, 42, PINK); self.play(FadeOut(s2), FadeOut(p5), FadeOut(z), FadeOut(R2), H.to("n", 0.), H.to("dot", 0.), run_time=.35); self.on("d1", "three", d=-.3); self.go(FadeIn(R3), t=.3); self.on("d1", "60", d=-.2); q = big("60% sure: answer?", 4.73, -1.55, 34); self.go(FadeIn(q), t=.3); [self.play(q.animate(rate_func=there_and_back).scale(1.07), run_time=.8) for _ in range(3)]
        self.until(self.T["d2"] - .1); self.play(FadeOut(q), H.to("k", 3.), H.to("n", 10.), H.to("dot", 1.), run_time=1.1); s3 = big("6 − 12 = −6", 4.73, -1.55, 54, PINK); self.go(FadeIn(s3), t=.3); self.on("d2", "quiet", d=-.3); z = big("I don’t know", px(.375), .75, 54, "#E9DDFF"); self.go(FadeIn(z), t=.3); self.on("d2", "75", d=-.4); p7 = big("below 75%: blank", 4.73, -2.75, 34, "#D9C8FF"); self.go(FadeIn(p7), t=.3)
        # ---- ten tests
        self.until(self.T["e1"] - .1); K = Painted(tests, a=1., n=0.); self.add(K); so = source("Kalai et al. 2025, Table 2"); self.play(*[FadeOut(m) for m in (H, ax, R1[0], R3, s3, z, p7)], K.to("n", 1.), FadeIn(so), run_time=.9); self.remove(H); nm = VGroup(*[label(s, (i % 5 - 2) * 2.62, 2.05 - (i // 5) * 3.05, 26, PENCIL, "BOLD") for i, s in enumerate(NAMES_)]).set_z_index(4); self.play(LaggedStart(*[FadeIn(n) for n in nm], lag_ratio=.1), run_time=.9)
        hk = big("“I don’t know” scores", 0, 3.18, 60); St = VGroup(*[label("0" if i != 4 else "partly", (i % 5 - 2) * 2.62, (.20 if i != 4 else .42) - (i // 5) * 3.05, 92 if i != 4 else 48, "#B3263A" if i != 4 else "#4B5162", "BOLD") for i in range(10)]).set_z_index(5); self.on("e1", "nine", d=-.7); self.go(FadeIn(hk), t=.3); self.play(LaggedStart(*[FadeIn(s, scale=1.8) for s in St], lag_ratio=.25), run_time=2.2)
        # ---- a wild guess
        self.until(self.T["f1"] - .1); G = Painted(guess, a=0., g=0., i=0.); self.add(G); bq = VGroup(sheet(9.6, 1.35), label("“What is his birthday?”", 0, -.17, 56, PENCIL, "BOLD")).shift(UP * 2.7); self.play(*[FadeOut(m) for m in (K, nm, St, hk)], G.to("a", 1.), FadeIn(bq), run_time=.45); self.remove(K); lb = VGroup(big("a wild guess", -3.3, -2.55, 52), big("I don’t know", 3.3, -2.55, 52, "#D9C8FF")); self.on("f1", "guess", d=-.2); g1 = big("1 in 365", -3.3, -.75, 84, GOLD); self.play(FadeIn(lb[0]), G.to("g", 1.), FadeIn(g1), run_time=.5); self.on("f1", "truth", d=-.4); g2 = big("0", 3.3, -.75, 84, "#D9C8FF"); self.play(FadeIn(lb[1]), G.to("i", 1.), FadeIn(g2), run_time=.4)
        self.on("f1", "authors", d=-.3); D = Painted(lambda m, c, v: [tower(c, x, .75 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k))), 2.3, m.time + k, v["a"], 4, .28) or box(c, x, -1.15 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k))), 3.0, .22, .05, "#B98A55", v["a"]) or stroke(c, [(x - 1.2, -1.26 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k)))), (x - 1.2, -2.3 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k))))], .12, "#8A6237", v["a"]) or stroke(c, [(x + 1.2, -1.26 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k)))), (x + 1.2, -2.3 - 5 * (1 - sm(clip(v["n"] * 1.6 - .3 * k))))], .12, "#8A6237", v["a"]) for k, x in enumerate((-4.4, 0, 4.4))], a=1., n=0.); s4 = source("Kalai et al. 2025, section 4"); self.play(*[FadeOut(m) for m in (G, bq, lb, g1, g2, so)], run_time=.3); self.remove(G); so = s4; self.add(D); self.play(D.to("n", 1.), FadeIn(so), run_time=.9); arg = big("the authors’ argument", 0, 3.0, 62); self.go(FadeIn(arg), t=.3); self.on("f1", "raising", d=-.2); et = big("exam-takers", 0, -3.05, 84, GOLD); self.go(FadeIn(et), t=.35)
        # ---- not tested
        self.until(self.T["f2"] - .1); nt = big("not tested by training", 0, 3.0, 62, PINK); self.play(FadeOut(arg), FadeIn(nt), run_time=.35); self.on("f2", "trouble", d=-.3); B = Painted(blanks, a=0., n=0., w=0.); self.add(B); self.play(*[FadeOut(m) for m in (nt, et, D, so)], B.to("a", 1.), run_time=.4); self.remove(D); self.play(B.to("n", 24.), run_time=max(1.2, self.left("f2", "blank", d=-.3)), rate_func=linear); self.play(B.to("w", 24.), run_time=.8, rate_func=linear); self.finish(END)
