from kit import *
T = dict(a1=0.4, b1=13.1, c1=27.1, d1=36.1, e1=47.5, f1=61.2)
END = 71.9
MUSIC = [(0, .35), (10, .12), (13, .35)]


class Bill(Canvas):
    """The old work as a bar across the frame, and below it what is left. f: the heads' bar shrinks; g: the scout's part grows; half: a mark on the sum."""
    base = dict(f=0., g=0., tick=0., big=1.); X, W = -6.6, 13.2
    def draw(self, g, v, t):
        X, W = self.X, self.W; y0 = .75 - 3.2 * v["big"]; g.rect(X, y0, X + W, 2.35, C["ink"], 1, .3, .06); [g.line([(X + W * k / 62.5, y0), (X + W * k / 62.5, 2.35)], C["void"], .02, .7) for k in range(1, 63) if k / 62.5 < v["tick"]]
        u = (t * .22) % 1.2; xx = X + W * min(1, u); g.rect(xx, y0, min(xx + .06, X + W), 2.35, C["hot"], .6 * (u < 1), .3, 0); w = W * (1 + (1 / 62.5 - 1) * v["f"]); g.rect(X, -2.35, X + w, -.75, C["ink"], 1 if v["f"] > 0 else 0, .4, .03); s = W / 9 * v["g"]; g.rect(X + w + .04, -2.35, X + w + .04 + s, -.75, C["gold"], 1 if s > .01 else 0, .6, .04)
        if 0 < v["f"]: floor(g, X, X + W, -2.45)


OX = lambda k: -5.6 + 11.2 * k / 128; OY = lambda d: -2.7 + 2.45 * d
class Lines(Canvas):
    """Dollars for a million written tokens against the length of the text, redrawn from Figure 3b."""
    base = dict(x=0.)
    def draw(self, g, v, t):
        floor(g, -5.6, 5.8, -2.7); [g.line([(-5.6, OY(d)), (5.8, OY(d))], C["edge"], .02, .5) for d in (1, 2)]; k = np.linspace(0, 128, 90); k = k[k <= 128 * v["x"]]
        if len(k) < 2: return
        old = .07 + (2.16 - .07) * k / 128; new = np.where(k < 3, .09 + .02 * k, .15 + .10 * (k - 3) / 125); g.poly(list(zip(OX(k), OY(old))) + list(zip(OX(k), OY(new)))[::-1], C["ink"], .07); g.line(list(zip(OX(k), OY(old))), C["ink"], .10, 1, .5); g.line(list(zip(OX(k), OY(new))), C["gold"], .10, 1, .6); [g.disc(OX(k[-1]), OY(y[-1]), .15 + .03 * np.sin(t * 5), c, 1, 1) for y, c in ((old, C["ink"]), (new, C["gold"]))]


PAIRS = [(100, 100), (95.5, 97), (79.7, 86), (66.3, 63)]; GX = lambda i: -5.0 + 3.33 * i
class Four(Canvas):
    base = dict(n=0., win=0.)
    def draw(self, g, v, t):
        floor(g, -6.7, 6.7, -1.75)
        for i, (a, b) in enumerate(PAIRS):
            u = float(ease(0, 1, np.clip(v["n"] - i, 0, 1))); column(g, GX(i) - .62, 1.2, -1.75, 3.8 * a / 100 * u, C["ink"] * .62, 1, .1, t); column(g, GX(i) + .62, 1.2, -1.75, 3.8 * b / 100 * u, C["gold"], 1, .35, t)


THREE = [(.44, "ink"), (.42, "ink"), (.47, "gold")]
class Grown(Canvas):
    base = dict(n=0.)
    def draw(self, g, v, t):
        floor(g, -6.7, 6.7, -2.2); u = [float(ease(0, 1, np.clip(v["n"] - i, 0, 1))) for i in range(3)]
        for i, (z, c) in enumerate(THREE): column(g, -4.4 + 4.4 * i, 2.7, -2.2, 10.2 * z * u[i], C[c] * (1 if i != 1 else .7), 1, .3, t)
        y = -2.2 + 10.2 * .44
        if u[0] > .02: g.line([(-6.6, y), (-6.6 + 13.2 * u[0], y)], C["pale"], .03, .8, 0, False, (.16, .12))


class S07Bill(Look):
    T, sid = T, "s07"
    def construct(self):
        b = Bill(); a = says("the heads, before", -6.6, 2.7, 50); self.play(b.come(.3), FadeIn(a), run_time=.3); self.on("a1", "one", 0, -.3); self.play(b.to("tick", 1), run_time=1.); self.play(b.to("big", 0), run_time=.6); b.set(f=.0001); self.play(b.to("f", 1), run_time=1.4); n = says("the heads now: one part in 62", -6.6, -.4, 50); self.play(FadeIn(n), run_time=.4)
        self.on("b1", "scout"); self.play(FadeOut(n), run_time=.3); self.on("b1", "but"); self.play(b.to("g", 1), run_time=self.left("b1", "if", 0, -.2)); t2 = tag("our count, multiplications for the scores only"); self.play(FadeIn(t2), run_time=.4); self.on("b1", "heads"); p = says("heads 1/62", -6.6, -3.2, 60); self.play(FadeIn(p), run_time=.4); self.on("b1", "ninth", 0, -.5); q = says("scout 1/9", -4.65, -1.7, 60, GOLD); self.play(FadeIn(q), run_time=.4); self.until(self.t("c1", d=-.5))
        c = Lines(); ax = [label(s, OX(k), -3.2, 34, SOFT) for k, s in ((1, "0"), (64, "64,000"), (114, "128,000 tokens"))] + [label(s, -6.2, OY(d) - .12, 40, SOFT) for d, s in ((1, "$1"), (2, "$2"))]; self.next(c, *ax, src("read off the chart: DeepSeek's own estimate, writing, per million tokens"), says("what it costs, by the length of the text", -6.6, 3.3, 36)); self.play(c.to("x", 1, rate_func=linear), run_time=self.left("c1", "2", 0, -.1)); self.play(FadeIn(plate("$2.16", 3.9, 2.95, 54)), run_time=.35); self.on("c1", "about", 0, -.1); self.play(FadeIn(plate("$0.25", 4.2, -1.4, 54, GOLD)), FadeIn(says("short texts: nothing saved", -5.3, .6, 36, SOFT)), run_time=.4); self.until(self.t("d1", d=-.5))
        c = Four(); keys = [says("reads everything", -6.6, 3.2, 46, "#A7AEBD"), says("with the scout", -1.3, 3.2, 46, GOLD)]; self.next(c, *keys, *[label(s, GX(i), -2.4, 42) for i, s in enumerate(("MQ-NIAH", "MV-NIAH", "SQuAD", "HotpotQA"))], src("GLM-5, 2026, Table 3")); fm = lambda z: f"{z:g}"
        self.play(c.to("n", 4, rate_func=linear), run_time=self.left("d1", "tied", 0, -.5)); num = [VGroup(label(fm(a), GX(i) - .62, -1.6 + 3.8 * a / 100, 40), label(fm(d), GX(i) + .62, -1.6 + 3.8 * d / 100, 40, GOLD)) for i, (a, d) in enumerate(PAIRS)]; self.play(*[FadeIn(x) for x in num], run_time=.4)
        for i, (wd, k, s) in enumerate((("tied", 0, "tied"), ("two", 0, "won"), ("two", 0, "won"), ("lost", 0, "lost"))): self.on("d1", wd, k, -.1); self.play(FadeIn(label(s, GX(i), -3.2, 50, GOLD if s == "won" else INK)), run_time=.25)
        self.until(self.t("e1", d=-.5)); c = Grown(); self.next(c, src("Yuan et al., 2025, Table 2"), says("tests on long texts", -6.6, 3.2, 44)); L = [label(s, -4.4 + 4.4 * i, -2.8, 32, GOLD if i == 2 else INK) for i, s in enumerate(("reads everything", "chooses afterwards", "grew up choosing"))]; V = [label(f"{z:.2f}", -4.4 + 4.4 * i, -3.35 + 10.2 * z, 64, BG, "BOLD") for i, (z, _) in enumerate(THREE)]
        for i, (w, k) in enumerate((("it", 0), ("finished", 0), ("another", 0))): self.on("e1", w, k); self.play(c.to("n", i + 1), FadeIn(L[i]), run_time=.9); self.play(FadeIn(V[i]), run_time=.3)
        self.until(self.t("f1", d=-.5)); g = BigGrid(band=1., blocks=1., s=60.); self.next(g, tag()); self.play(g.to("s", 60 + 1.5 * self.left("f1", "64"), rate_func=linear), run_time=self.left("f1", "64")); p = says("the first 64 words, always", 6.6, 2.9, 38, GOLD, True); s0 = g["s"]; self.play(g.to("edge", 1), FadeIn(p), g.to("s", s0 + 1.2, rate_func=linear), run_time=.8); d = END - .4 - self.renderer.time; self.play(g.to("s", s0 + 1.2 + 1.5 * d, rate_func=linear), run_time=d); self.close(END, .3)
