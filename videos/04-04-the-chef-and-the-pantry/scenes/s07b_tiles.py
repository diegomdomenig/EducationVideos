"""4.4, scene 7, second half: tiles and running totals. Numbers: Dao et al. 2022, Fig. 2, left, and Table 2. The softmax with 3, 1 and 4 is our own small example."""
from kit import *

T = dict(a1=0.4, b1=12.3, c1=23.5, c2=31.4, d1=38.9, d2=45.6)
END = 55.4
MUSIC = [(0, .4), (12, .5), (23, .75), (38, .6), (44, .8), (54, .4)]


class Tiles(Canvas):
    """The table is only an outline. Tiles light up on the chip and are gone again."""
    base = dict(at=0., row=0., miss=0., keep=0., out=0., back=0., cx=-3., full=0.)
    def draw(self, g, v, t):
        h = 6.3; x0, y0 = v["cx"] - h / 2, -.15 - h / 2; g.line([(x0, y0), (x0 + h, y0), (x0 + h, y0 + h), (x0, y0 + h)], C["pale"], .03, .8, 0, True, (.14, .14)); n = 8; k = v["at"]; s = h / n
        for q in range(1, n): g.line([(x0 + q * s, y0), (x0 + q * s, y0 + h)], C["edge"], .012, .5); g.line([(x0, y0 + q * s), (x0 + h, y0 + q * s)], C["edge"], .012, .5)
        if v["full"] > .01: sheet(g, v["cx"], -.15, h, h, 50., 1., 1.5, v["full"], None, 1., t, 3.4)
        for q in range(max(0, int(k) - 5), min(n * n, int(np.ceil(k)))):
            i, j = divmod(q, n); age = k - q; a = np.clip(age * 3, 0, 1) * np.clip(1.25 - age * .22, 0, 1); i = n - 1 - i if v["back"] else i; col = np.random.default_rng(q).uniform(.25, 1, (8, 8, 1)) * (.78 + .30 * np.sin(t * 4 + 6.3 * np.random.default_rng(q + 99).random((8, 8, 1)))) * (C["hot"] if not v["back"] else C["gold"]); X, Y = x0 + j * s, y0 + h - (i + 1) * s; g.tiles(col * a + C["idle"] * (1 - a), (X + .02, Y + .02, X + s - .02, Y + s - .02), .16, a, .5)
        if v["row"] > 0:
            a = v["row"]; Y = y0 + h - s
            for j in range(1, n): X = x0 + j * s; g.rect(X + .03, Y + .03, X + s - .03, Y + s - .03, C["red"], a * v["miss"] * (.30 + .25 * np.sin(t * 5 - j * .6) ** 2), .4, .04)
            g.line([(x0, y0 + h + .16), (x0, y0 + h + .30), (x0 + h, y0 + h + .30), (x0 + h, y0 + h + .16)], C["ink"], .035, a)
        if v["keep"] > 0:                                      # a thin stream of results leaves
            K = v["keep"]; X = x0 + h + .55; done = np.clip(k / n - np.arange(n), 0, 1)
            for i in range(n): Y = y0 + h - (i + 1) * s; g.rect(X, Y + .03, X + .34, Y + s - .03, C["idle"] * (1 - done[i]) + C["pale"] * done[i], K, .3 * done[i], .04)


class Carry(Canvas):
    """Traffic as thick slabs: nine through one door, one through the other."""
    base = dict(go=0., show=1.)
    def draw(self, g, v, t):
        for y, n, col in ((1.72, 40.3 / 4.4, C["red"]), (-1.68, 1., C["gold"])):
            door(g, 0., .62, y, 1., 1.15); m = int(np.ceil(n))
            for k in range(m):
                part = min(1., n - k); u = ease(0, 1, np.clip(v["go"] * (m + 2.2) / 3.2 - k / 3.2 if m > 1 else v["go"] * 3.4, 0, 1)); x = -5.9 + (m - 1 - k) * .42 + (8.3 - .0 * k + (m - 1 - 2 * (m - 1 - k)) * .0) * u * 1.0; x = x * (1 - u) + (5.4 - k * .42) * u if False else (-5.9 + (m - 1 - k) * .42) * (1 - u) + (2.0 + (m - 1 - k) * .42) * u; f = .24 + .76 * ease(.1, 1.3, abs(x + .15)); g.rect(x, y - .9 * f * part, x + .30, y + .9 * f * part, col, .95, .25, .05)


class Bars(Canvas):
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        L = 9.3
        for y, col in ((1.35, C["red"]), (.05, C["gold"])):
            x = -4.65; w = L * (1. if y > 1 else 7.3 / 41.7) * v["a"]; g.rect(x, y - .3, x + w, y + .3, col, 1., .4, .06)
        for y, col, w in ((-1.55, C["red"], 1.), (-2.55, C["gold"], 1 / 1.7)): g.rect(-4.65, y - .25, -4.65 + L * w * v["b"], y + .25, col * .85, float(v["b"] > 0), .3, .06)


class TilesScene(Sc):
    sid, T = "s07b", T
    def construct(self):
        m = Tiles(full=1.); self.play(m.come(.35), run_time=.35); X = 2.0; s = VGroup(says("1,024 × 1,024", X, 2.3, 36, SOFT), says("scores", X, 1.7, 36, SOFT)); self.on("a1", "tile", d=-.6); self.play(m.to("at", 1), m.to("full", 0), FadeIn(s), run_time=1.3); self.on("a1", "softmax", d=-.5); self.play(m.to("row", 1), run_time=.4); q = VGroup(says("score", X, .2, 40, INK), Line(A(X, -.1), A(X + 3.6, -.1), stroke_width=4, color=INK), says("total of the row", X, -.7, 40, INK)); self.on("a1", "divides", d=-.2); self.play(FadeIn(q), run_time=.4); self.on("a1", "havent", d=-.2); w = says("not seen yet", X, -1.75, 40, WRONG); self.play(m.to("miss", 1), q[2].animate.set_color(WRONG), FadeIn(w), run_time=.5)
        # ---- 3, 1 and then 4
        self.until(T["b1"] - .2); tt = tag(); base, H = -1.75, 4.1; tot = ValueTracker(4.); new = ValueTracker(0.); V = (3, 1, 4); xs = (-4.6, -2.7, -.8)
        def bars():
            z = VGroup()
            for k, (v_, x) in enumerate(zip(V, xs)):
                h = H * v_ / tot.get_value() * (new.get_value() if k == 2 else 1); z.add(Rectangle(width=1.35, height=max(h, .001), stroke_width=0, fill_color=INK if k < 2 else GOLD, fill_opacity=.95).move_to([x, base + h / 2, 0]))
            return z.add(Line(A(-5.6, base), A(.3, base), stroke_width=4, color=SOFT))
        B = redraw(bars); sc = VGroup(label("3", xs[0], -2.35, 40, INK), label("1", xs[1], -2.35, 40, INK)); sl = label("scores, after the exponential", -2.7, -2.95, 23, SOFT); t1 = VGroup(label("first tile", (xs[0] + xs[1]) / 2, 3.1, 28, SOFT)); note = RoundedRectangle(width=4.1, height=2.3, corner_radius=.15, stroke_color=GOLD, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([4.1, .7, 0]); nl = label("total so far", 4.1, 1.25, 28, SOFT); nv = label("4", 4.1, .1, 72, GOLD); self.swap(B, sc, sl, t1, tt, t=.45); fr = lambda s_, x, y: label(s_, x, y, 34, INK); f1 = VGroup(fr("3/4", xs[0], base + H * .75 + .2), fr("1/4", xs[1], base + H * .25 + .2)); self.on("b1", "divide", d=-.1); self.play(FadeIn(f1), run_time=.35); self.on("b1", "note", d=-.3); self.play(FadeIn(note), FadeIn(nl), FadeIn(nv), run_time=.4)
        self.on("b1", "next", d=-.2); s4 = label("4", xs[2], -2.35, 40, GOLD); t2 = label("next tile", xs[2], 3.1, 28, GOLD); self.play(FadeIn(s4, shift=LEFT * .4), FadeIn(t2), run_time=.4); self.on("b1", "twice", d=-.3); n8 = label("8", 4.1, .1, 72, GOLD); self.play(FadeOut(nv, shift=UP * .3), FadeIn(n8, shift=UP * .3), run_time=.4); self.on("b1", "cut", d=-.2); self.play(FadeOut(f1), run_time=.2); self.play(tot.animate.set_value(8.), run_time=.8); self.play(new.animate.set_value(1.), run_time=.5); f2 = VGroup(fr("3/8", xs[0], base + H * .375 + .2), fr("1/8", xs[1], base + H * .125 + .2), fr("4/8", xs[2], base + H * .5 + .2)); self.play(FadeIn(f2), run_time=.3); half = label("÷ 2", 4.1, -1.25, 40, INK); self.play(FadeIn(half), run_time=.3)
        # ---- the whole table, never there
        self.until(T["c1"] - .3); B.clear_updaters(); m = Tiles(keep=1.); s1 = src("Dao, Fu, Ermon, Rudra and Ré 2022"); self.swap(m, s1, t=.45); nm = says("FlashAttention", X, 2.1, 50, INK); X2 = X; o = label("results", .87, -3.66, 24, SOFT); self.play(FadeIn(nm), FadeIn(o), run_time=.35); go = self.left("c1", "piece", d=.1); self.play(m.to("at", 32), run_time=go * .5, rate_func=linear); ne = says("never in memory", X, 1.1, 38, GOLD); self.play(m.to("at", 64), FadeIn(ne, run_time=.35), run_time=max(.5, self.left("c1", "piece", d=.1)), rate_func=linear)
        self.on("c2", "blame", d=-.3); ar = VGroup(*[Arrow(A(-5.5 + 1.25 * k, 3.95), A(-5.5 + 1.25 * k, 3.1), buff=0, stroke_width=5, color=INK, tip_length=.2) for k in range(5)]); self.play(LaggedStart(*[GrowArrow(a) for a in ar], lag_ratio=.1), run_time=.6); m.set(back=1., at=0.); wo = says("worked out again", X, .35, 38, GOLD); self.on("c2", "needs", d=-.2); self.play(m.to("at", 64), FadeIn(wo, run_time=.35), run_time=max(1.2, self.t("d1", d=-.6) - self.renderer.time), rate_func=linear)
        # ---- how it wins
        self.until(T["d1"] - .3); c = Carry(); L = VGroup(says("the usual way: 40.3 GB", -6.5, 3.22, 29, INK), says("FlashAttention: 4.4 GB, and 13% more arithmetic", -6.5, -.02, 29, INK)); s2 = src("GPT-2 medium, attention, forward + backward, A100. Dao et al. 2022, Fig. 2"); self.swap(c, L, s2, t=.45); self.play(c.to("go", 1), run_time=self.left("d1", "race", d=.3), rate_func=linear)
        self.until(T["d2"] - .25); b = Bars(); self.swap(b, t=.4); la = VGroup(label("the attention step", 0, 2.35, 30, INK), says("41.7 ms", 4.85, 1.25, 28, INK), says("7.3 ms", -4.65 + 9.3 * 7.3 / 41.7 + .2, -.05, 28, INK), says("5.7 × faster", -1.2, -.05, 34, GOLD)); s3 = src("Dao et al. 2022, Fig. 2 and Table 2"); self.play(b.to("a", 1), FadeIn(la[0]), FadeIn(s3), run_time=.8); self.play(FadeIn(la[1:]), run_time=.25); self.on("d2", "training", d=-.2); lb = VGroup(label("training a whole GPT-2", 0, -1.05, 30, INK), says("up to 1.7 × faster", -4.65 + 9.3 / 1.7 + .25, -2.66, 34, GOLD)); self.play(b.to("b", 1), FadeIn(lb[0]), run_time=.8); self.on("d2", "1", d=-.3); self.play(FadeIn(lb[1]), run_time=.35); self.close(END)
