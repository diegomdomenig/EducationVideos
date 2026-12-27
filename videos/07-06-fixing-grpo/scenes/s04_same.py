"""7.6, scene 4: the same divisor for everybody. The wall stays put, and the real run agrees."""
from kit import *

T = dict(a1=0.5, b1=9.1, c1=24.4, d1=30.0, e1=45.1, f1=53.7, g1=63.0)
END = 69.5
MUSIC = [(0, .4), (9, .3), (23, .6), (29, .5), (44, .4), (58, .25), (66, .2)]


def two(m, c, v):
    """The short and the long answer with the same paint on every line. each: one line of each lights up"""
    a = v["a"]; l = (mixed(.5, .3, v["same"]), mixed(.02, .3, v["same"]))
    strip(c, -6.3, 1.5, 2, .254, 1.0, l[0], 1., False, a); strip(c, -6.3, -2.0, 50, .254, 1.0, l[1], 1., False, a)
    for x, y in ((-6.3 + .127, 1.5), (-6.3 + 14.5 * .254, -2.0)):
        if v["each"] > .01: arrow(c, (x, y + 1.15 * v["each"] + .55), (x, y + .55), .13, INK, a * v["each"], .30)
    if v["tot"] > .01: rounded(c, 0.05, -2.0, 12.95, 1.3, .12); ink(c, GOLD, .9 * v["tot"] * a); c.set_line_width(.06); c.stroke()


def plateau(m, c, v):
    """The plate on the fingertip. n: how many answers have been added. Each brings on average one 'stop' of 0.9 and nine 'go on' of 0.1, so the two sides weigh the same; single answers don't, hence the wobble."""
    a = v["a"]; n = v["n"]; th = .16 * np.sin(5.2 * v["t"]) * (1 - v["calm"]); y0 = -1.95; finger(c, 0, y0, a); c.save(); c.translate(0, y0); c.rotate(th)
    box(c, 0, .10, 10.6, .20, .10, "#C7CEDB", a); rows = int(np.ceil(n))
    for r in range(rows):
        f = clip01(n - r); y = .20 + .28 + r * .50 + 3.5 * (1 - sm(0, 1, f)); box(c, -2.9, y, 2.7, .44, .07, DEEP, f * a)
        for i in range(9): box(c, 2.9 + (i - 4) * .30, y, .26, .44, .04, "#FF8C97", f * a)
    c.restore()


Y0, UY = -2.75, 5.2 / 2200
def curves(m, c, v):
    """Average length of the wrong answers over training. s: how far the old run is drawn, n: the new one"""
    a = v["a"]; X = lambda s: -5.1 + 9.4 * s / 144; Y = lambda t: Y0 + t * UY
    stroke(c, [(-5.1, Y0), (4.5, Y0)], .045, SOFT, .9 * a); stroke(c, [(-5.1, Y0), (-5.1, 2.7)], .045, SOFT, .9 * a)
    for t in (1000, 2000): dashed(c, (-5.1, Y(t)), (4.5, Y(t)), .025, SOFT, .45 * a)
    for run, k, col, w in ((OLD, v["s"], DEEP, .11), (NEW, v["n"], INK, .13)):
        if k > .5: P = [(X(s), Y(real("wrong answers", run, s))) for s in np.linspace(0, k, 80)]; stroke(c, P, .34, col, .16 * a); stroke(c, P, w, col, a); light(c, *P[-1], .14, col, a)


FOUR = [("plain GRPO", .69), ("without ÷ spread", .67), ("without ÷ length", .54), ("without both", .57)]
def four(m, c, v):
    """All answers of four runs at the end, as strips. Read by eye off Figure 8, so no numbers are shown."""
    for i, (_, L) in enumerate(FOUR):
        k = clip01(v["k"] - i); y = 2.45 - 1.55 * i; n = 58 * L / .69 * sm(0, 1, k); hot = v["hot"] * (i >= 2); u = .12
        if k > .01: strip(c, -.75, y, n, u, .92, .55 if i < 2 else .22, 1., False, v["a"], stop=0.); hot > .01 and (rounded(c, -.75 + n * u / 2, y, n * u + .2, 1.12, .1), ink(c, GOLD, hot * v["a"]), c.set_line_width(.06), c.stroke())
    dashed(c, (-.75 + 58 * .12, 3.0), (-.75 + 58 * .12, -2.8), .05, INK, .6 * v["a"] * clip01(v["k"]))


def scores(m, c, v):
    """Two models: the share they get right, the same, and the length of their wrong answers, not at all the same."""
    a = v["a"]
    for k, (y, run) in enumerate(((1.45, OLD), (-1.75, NEW))):
        s = real("score", run, 144) / 100; w = 4.3; box(c, -4.35, y, w, .95, .1, "#7E2A38", a * v["g"]); rect(c, -4.35 - w / 2, y - .475, w * s * v["g"], .95, COIN, a); L = mixed(960, real("wrong answers", run, 144), v["r"]) * .0034 * v["l"]
        if v["l"] > .01: strip(c, -.75, y, round(L / .17), .17, .95, .5 if k == 0 else .3, 1., False, a)


def ceiling(m, c, v):
    """The score, and the empty room above it."""
    a = v["a"]; X = lambda s: -5.2 + 11.4 * s / 144; Y = lambda p: -2.9 + 6.0 * p / 100; P = [(X(s), Y(real("score", OLD, s))) for s in np.linspace(0, max(1, v["s"]), 80)]
    g = cairo.LinearGradient(0, Y(100), 0, Y(24)); g.add_color_stop_rgba(0, *rgb(GOLD), .20 * a * v["room"]); g.add_color_stop_rgba(1, *rgb(GOLD), .02 * a * v["room"]); c.set_source(g); c.rectangle(-5.2, Y(24), 11.4, Y(100) - Y(24)); c.fill()
    stroke(c, [(-5.2, Y(0)), (6.2, Y(0))], .045, SOFT, .9 * a); stroke(c, [(-5.2, Y(0)), (-5.2, Y(100))], .045, SOFT, .9 * a); dashed(c, (-5.2, Y(100)), (6.2, Y(100)), .05, GOLD, .9 * v["room"] * a); stroke(c, P, .32, INK, .13 * a); stroke(c, P, .11, INK, a); light(c, *P[-1], .14, INK, a)


class Same(VoiceScene):
    T, sid = T, "s04_same"
    def construct(self):
        P = Painted(two, live=False, a=1., same=0., each=0., tot=0.); tg = tag(); l1, l2 = typed(["2 lines"], -5.45, 1.32, 54, .5, INK, "BOLD"), typed(["50 lines"], -6.3, -1.1, 54, .5, INK, "BOLD"); d1, d2 = plate("÷ 2", 2.6, 1.5, 54, SOFT, EDGE), plate("÷ 50", 2.6, -.65, 54, SOFT, EDGE); self.play(*[FadeIn(m) for m in (P, tg, l1, l2, d1, d2)], run_time=.4)
        self.on("a1", "divide", d=-.1); e1, e2 = plate("÷ the same number", 2.6, 1.5, 54, GOLD, GOLD), plate("÷ the same number", 2.6, -.65, 54, GOLD, GOLD); self.play(FadeOut(d1), FadeOut(d2), FadeIn(e1), FadeIn(e2), P.to("same", 1.), run_time=.6); self.on("a1", "line", d=-.2); self.play(P.to("each", 1.), run_time=.5)
        self.on("b1", "long", d=-.2); self.play(P.to("tot", 1.), P.to("each", 0.), run_time=.4); self.on("b1", "more", d=-.2); m = plate("25 times as much in total", 2.6, -3.3, 46, INK, EDGE); self.go(FadeIn(m), t=.35)
        self.on("b1", "but", d=-.2); F = Painted(plateau, live=False, a=0., n=1., t=0., calm=0.); self.add(F); s1 = label("stop", -2.9, 2.42, 58, REDDISH, "BOLD"); s2 = label("go on", 2.9, 2.42, 58, REDDISH, "BOLD"); self.play(P.to("a", 0.), *[FadeOut(q) for q in (l1, l2, e1, e2, m)], F.to("a", 1.), run_time=.4); self.remove(P); w1 = label("pushed down", -2.9, 1.78, 38, SOFT); w2 = label("pushed down", 2.9, 1.78, 38, SOFT)
        self.on("b1", "stop", d=-.1); self.play(FadeIn(s1), FadeIn(w1), F.to("t", .9, rate_func=linear), run_time=1.2); self.on("b1", "go", d=-.3); self.play(FadeIn(s2), FadeIn(w2), F.to("t", 1.7, rate_func=linear), run_time=.9)
        self.on("b1", "add", d=-.2); self.play(F.to("n", 6., rate_func=linear), F.to("t", 4.0, rate_func=linear), F.to("calm", 1.), run_time=2.1); zz = plate("they cancel", 0, -3.1, 60, GOLD, GOLD); self.on("b1", "cancel", d=-.15); self.go(FadeIn(zz, scale=1.1), t=.4); self.on("b1", "10", d=-.3); t10 = label("+10 for everybody", 0, 3.42, 40, INK, "BOLD"); self.go(FadeIn(t10), t=.35)
        # ---- the wall stays
        self.on("c1", d=-.2); W = Wall(a=0., paint=1., even=1., up=0., top=3.3, low=-2.62); r = W.ruler(); self.add(W); self.play(F.to("a", 0.), *[FadeOut(q) for q in (s1, s2, w1, w2, zz, t10)], W.to("a", 1.), run_time=.4); self.remove(F); self.add(r); cl = plate("400 groups later", 3.6, 2.55, 56, INK, EDGE); self.play(W.to("drift", 9., rate_func=linear), FadeIn(cl), run_time=self.left("c1", "still", d=.1)); t = plate("still 10 lines", 3.6, -1.0, 72, INK, GOLD); self.play(FadeIn(t, scale=.95), W.to("drift", 11., rate_func=linear), run_time=.6); self.play(W.to("drift", 15., rate_func=linear), run_time=self.left("d1", d=-.3))
        # ---- the real run
        self.on("d1", d=-.2); R = Painted(curves, live=False, a=0., s=0., n=0.); self.add(R); src = source("Liu et al. 2025, Figure 5"); ax = VGroup(label("2,000", -5.98, Y0 + 2000 * UY - .12, 40, SOFT), label("1,000", -5.98, Y0 + 1000 * UY - .12, 40, SOFT)); hd = typed(["length of the wrong answers, in tokens"], -5.1, 3.05, 42, .5, INK, "BOLD")
        self.play(W.to("a", 0.), *[FadeOut(q) for q in (r, cl, t, tg)], R.to("a", 1.), FadeIn(src), FadeIn(ax), FadeIn(hd), run_time=.45); self.remove(W); self.play(R.to("s", 144., rate_func=linear), run_time=self.left("d1", "chart", d=.2)); o = label("GRPO", 5.65, 1.80, 52, REDDISH, "BOLD"); self.go(FadeIn(o), t=.3)
        self.on("d1", "again", d=-.2); self.play(R.to("n", 144., rate_func=linear), run_time=self.left("d1", "wrong", d=0.)); nn = typed(["without", "both"], 4.7, -.38, 42, .58, INK, "BOLD"); self.go(FadeIn(nn), t=.35)
        self.on("d1", "when", d=-.2); B = Painted(four, live=False, a=0., k=0., hot=0.); self.add(B); s8 = label("Liu et al. 2025, Figure 8, read by eye", 2.0, -3.62, 36, INK); self.play(R.to("a", 0.), *[FadeOut(q) for q in (src, ax, hd, o, nn)], B.to("a", 1.), FadeIn(s8), run_time=.35); self.remove(R); N = VGroup(*[typed([s], -6.4, 2.30 - 1.55 * i, 43, .5, INK if i != 2 else GOLD, "BOLD") for i, (s, _) in enumerate(FOUR)]); self.play(B.to("k", 4., rate_func=linear), LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.5), run_time=1.5); self.on("d1", "this", 2, d=-.1); self.play(B.to("hot", 1.), swell(N[2], 1.08), run_time=.5)
        # ---- the first suspect is cleared
        self.on("e1", d=-.2); S = Painted(scores, live=False, a=0., g=0., l=0., r=0.); self.add(S); s5 = source("Liu et al. 2025, Figure 5"); h = VGroup(label("problems right", -4.35, 3.0, 48, COIN, "BOLD"), label("length of the wrong answers", 2.85, 3.0, 42, REDDISH, "BOLD")); n1, n2 = typed(["GRPO"], -6.5, .25, 46, .5, SOFT, "BOLD"), typed(["without both divisions"], -6.5, -2.95, 46, .5, SOFT, "BOLD"); self.play(B.to("a", 0.), FadeOut(N), FadeOut(s8), S.to("a", 1.), FadeIn(s5), FadeIn(n1), FadeIn(n2), run_time=.4); self.remove(B); self.play(S.to("g", 1.), FadeIn(h[0]), run_time=.6)
        pc = VGroup(label("23%", -3.75, 1.28, 54, INK, "BOLD"), label("23%", -3.75, -1.92, 54, INK, "BOLD")); self.go(FadeIn(pc), t=.3); self.on("e1", "but", d=-.2); self.play(S.to("l", 1.), FadeIn(h[1]), run_time=.5); self.on("e1", "started", d=-.2); self.play(S.to("r", 1.), run_time=.8); self.on("e1", "that", d=-.1); su = plate("hard problems", 2.6, -.15, 60, INK, EDGE); self.go(FadeIn(su), t=.35); X = Painted(lambda m, c, v: stroke(c, [(.45, -.55), (.45 + 4.3 * v["k"], -.55 + .8 * v["k"])], .14, WRONG, clip01(5 * v["k"])), live=False, z=24, k=0.); self.add(X); self.on("e1", "first", d=-.1); self.play(X.to("k", 1.), run_time=.4)
        # ---- little gain
        self.on("f1", "repair", d=-.3); self.play(FadeOut(su), FadeOut(X), run_time=.3); q = plate("three repeats: a small gain", -3.2, -.55, 38, COIN, COIN); self.on("f1", "3", d=-.2); self.go(FadeIn(q), t=.4); self.on("f1", "nothing", d=-.2); q2 = plate("half as long", 4.1, -.15, 46, INK, REDDISH); self.go(FadeIn(q2), t=.4); self.on("f1", "length", d=0.); self.go(swell(q2), t=.45)
        self.on("g1", d=-.2); C = Painted(ceiling, live=False, a=0., s=1., room=0.); self.add(C); self.play(S.to("a", 0.), *[FadeOut(m) for m in (h, n1, n2, pc, q, q2)], C.to("a", 1.), run_time=.4); self.remove(S); self.play(C.to("s", 144., rate_func=linear), run_time=1.3); ends = VGroup(label("100%", -6.05, 2.96, 36, GOLD), label("score", -6.05, -1.6, 36, INK)); self.play(C.to("room", 1.), FadeIn(ends), run_time=.5); qq = label("?", .6, .0, 210, GOLD, "BOLD"); self.on("g1", "what", d=-.1); self.play(FadeIn(qq, scale=1.3), run_time=.4); self.finish(END)
