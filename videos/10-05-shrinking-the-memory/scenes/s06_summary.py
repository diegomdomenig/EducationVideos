"""10.5, scene 6: one summary that every head reads in its own way. Sizes and Table 9: DeepSeek-V2. The dim stripes are invented."""
from kit import *

T = dict(a1=0.4, b1=7.7, c1=21.1, d1=31.0, e1=51.8)
END = 65.9
MUSIC = [(0, .5), (8, .5), (21, .6), (31, .7), (52, .5), (65, .4)]
T9 = [(37.9, 39.0, 48.7, 50.0, 51.6, 50.9, 52.3, 53.4), (46.6, 50.7, 57.5, 59.0, 57.9, 59.2, 60.7, 62.5)]; EXAMS = ("BBH", "MMLU", "C-Eval", "CMMLU")


class Used(Canvas):
    """The river as a list. The heads only light up some of it."""
    base = dict(ask=0.)
    def draw(self, g, v, t):
        n = 104; k = np.arange(n); r = np.random.default_rng(6); on = (r.random(n) < .22).astype(float); on = np.maximum(on, .7 * np.roll(on, 1) * (r.random(n) < .5)); a = v["ask"]; lit = 1 - a + a * (.16 + 1.25 * on); stream(g, -6.6, 6.6, -2.1, .3, 1., t, n, lit)
        for q, j in enumerate(np.flatnonzero(on > .9)[:18]):
            f = clip(a * 18 - q); x = -6.6 + (j + .5) * 13.2 / n; ask(g, (x + .5 * np.sin(q * 2.1), 2.75), (x, .45), .06, f, .6); g.disc(x + .5 * np.sin(q * 2.1), 2.95, .14, C["orange"], f, .5)


class Squeeze(Canvas):
    """One row slides over the river and leaves one number. Then 512 of them."""
    base = dict(sweep=0., one=0., all=0.)
    def draw(self, g, v, t):
        stream(g, -6.6, 6.6, 1.75, 2.95, 1., t, 90); s, a = v["sweep"], v["all"]; n = 1 + 15 * a; h = min(1.4, 2.5 / n); y1 = 1.35
        for q in range(int(np.ceil(n))):
            f = clip(n - q); y = y1 - q * h; c = C["table"] * (.4 + .6 * TAB[q % 64, :, None]); c = np.concatenate([c, c[::-1]])[:90]; k = np.arange(90) / 90; lit = np.exp(-((k - (s if q == 0 and a < .01 else (t * .7 + q * .13) % 1.2)) / .06) ** 2)[:, None]; c = c * (1 - .7 * lit) + C["hot"] * .8 * lit; g.tiles(c[None], (-6.6, y - h * .92, 6.6, y), .14, f)
        if v["one"] > 0 and a < .02: z = v["one"]; g.rect(-.42, -2.75, .42, -1.95, C["teal"] * .5 + C["violet"] * .5, z, .8 * z, .1); g.line([(0, -.15), (0, -1.85)], C["warm"], .05, z, .8)
        if a > .02: stripe(g, -2.6, 2.6, -2.75, -1.95, 1., t, a, 32, .6); [g.line([(x * 2.4, -1.15), (x, -1.9)], C["warm"], .035, a * .6, .5) for x in np.linspace(-2.4, 2.4, 9)]


class Unpack(Canvas):
    """One summary in the middle, eight heads round it, each with its own table and its own card."""
    base = dict(n=0.)
    def draw(self, g, v, t):
        stripe(g, -6.5, 6.5, -.42, .42, 1., t, 1., 64, .6)
        for k in range(8):
            f = clip(v["n"] - k); up = k < 4; x = -5.0 + (k % 4) * 3.33; s = 1 if up else -1
            if f <= 0: continue
            g.line([(x, s * .5), (x, s * .85)], C["warm"], .06, f, .7); y = s * 1.3; table(g, x - .85, y - .38, x + .85, y + .38, f, t + k, .3 + .3 * np.sin(t * 3 - k), 4, 9); g.line([(x, s * 1.75), (x, s * 2.0)], C["warm"], .06, f, .7)
            r = np.random.default_rng(k + 30); c = np.where((np.arange(12) < 6)[None, :, None], C["teal"], C["violet"]) * (.35 + .8 * r.random((3, 12)))[..., None]; yy = s * 2.62; g.tiles(c, (x - 1.15, yy - .5, x + 1.15, yy + .5), .12, f); g.lampgrid(np.ones((2, 2)), (x - 1.15, yy - .5, x + 1.15, yy + .5), (C["teal"] + C["violet"]) / 2, .25 * f)


class Fold(Canvas):
    """128 cards, 32,768 numbers, and what's kept: 512 and 64, on the same scale. zoom: a closer look at it."""
    base = dict(cards=0., keep=0., zoom=0., clock=0., tall=1.); W = 13.2; X = -6.6
    def draw(self, g, v, t):
        band(g, self.X, self.X + self.W * v["cards"], mix(1.25, -2.7, v["tall"]), 2.85, max(1, int(128 * v["cards"])), 1., t); w = self.W * 512 / 32768; k = v["keep"]
        if k > .01:
            g.rect(self.X, .55, self.X + w, 1.05, C["gold"], k, .9, .02); z = v["zoom"]
            if z > .01:
                x1 = mix(self.X + w, 3.4, z); g.poly([(self.X, .5), (self.X + w, .5), (x1, -.75), (self.X, -.75)], C["gold"], .13 * z); stripe(g, self.X, x1, -2.05, -.8, z, t, 1., 40, .6); c = v["clock"]
                if c > .01: stripe(g, 3.65, 4.9, -2.05, -.8, c, t, 1., 5, .5, C["teal"]); clockface(g, 5.9, -1.42, .68, t, c)


class Pairs(Canvas):
    base = dict(a=0., b=0., hot=0.); Y, K = -2.1, 4.2 / 62.5
    def xs(self, q, j): return -6.0 + q * 7.0 + j * 1.66
    def draw(self, g, v, t):
        for q, k in ((0, "a"), (1, "b")):
            g.line([(-6.85 + q * 7.0, self.Y), (-.17 + q * 7.0, self.Y)], C["edge"], .04, 1)
            for j in range(4):
                x = self.xs(q, j); u, w = T9[q][2 * j], T9[q][2 * j + 1]; f = clip(v[k] * 2 - j * .25); bar(g, x - .36, .70, self.Y, self.Y + u * self.K * f, 1, t, C["slate"] * 1.25); lose = w < u; bar(g, x + .36, .70, self.Y, self.Y + w * self.K * f, 1, t, C["ink"] * (1 - v["hot"] * lose) + C["red"] * v["hot"] * lose)


class SummaryScene(Sc):
    sid, T = "s06", T
    def construct(self):
        u = Used(); l = label("the river of one word: 4,096 numbers", 0, -2.95, 38, "#8FB8FF"); self.play(u.come(.3), FadeIn(l), run_time=.35); self.on("a1", "everything", d=-.4); g_ = tag(); self.play(u.to("ask", 1), FadeIn(g_), run_time=2.0); self.on("a1", "shorter", d=-.2); q = label("something even shorter?", 0, -2.95, 42, GOLD); self.play(FadeOut(l), run_time=.2); self.play(FadeIn(q), run_time=.3)
        # ---- 5.3's row
        self.until(T["b1"] - .3); bye(self); s = Squeeze(); h = label("squeezing a list, as in the video on LoRA", 0, 3.25, 34, SOFT); self.play(s.come(.3), FadeIn(h), run_time=.35); self.on("b1", "one", d=-.1); r = label("one row", 0, -.55, 34, INK); self.play(FadeIn(r), run_time=.25); self.play(s.to("sweep", 1), run_time=self.left("b1", "single", d=.2)); self.play(s.to("one", 1), FadeOut(r), run_time=.4); n = label("one number", 0, -3.35, 38, INK); self.play(FadeIn(n), run_time=.3)
        self.on("b1", "512", d=-.2); self.play(FadeOut(n), run_time=.2); self.play(s.to("all", 1), run_time=1.6); n = label("512 rows, 512 numbers: a summary", 0, -3.4, 40, GOLD); self.play(FadeIn(n), run_time=.35)
        # ---- each head's own table
        self.until(T["c1"] - .3); bye(self); U = Unpack(); self.play(U.come(.3), run_time=.3); self.on("c1", "table", d=-.4); self.play(U.to("n", 8), run_time=2.8, rate_func=linear); m = plate("one summary, eight different cards", 0, 0, 42, INK); self.on("c1", "different", d=-.5); self.play(FadeIn(m), run_time=.35)
        # ---- DeepSeek
        self.on("d1", "deepseek", d=-.1); c = src("DeepSeek-V2 (2024), sections 2.1 and 3.1.2"); self.play(FadeIn(c), run_time=.3); self.on("d1", "their", d=-.45); bye(self); F = Fold(cards=.04); c = src("DeepSeek-V2 (2024), sections 2.1 and 3.1.2"); self.play(F.come(.25), FadeIn(c), run_time=.3); self.on("d1", "128", d=-.3); a = label("128 cards", -4.9, 3.2, 38, INK); self.play(F.to("cards", 1), FadeIn(a), run_time=2.0); self.on("d1", "33", d=-.2); b = label("32,768 numbers", 4.4, 3.2, 42, INK); self.play(FadeIn(b), run_time=.35)
        self.on("d1", "keep", d=-.5); self.play(F.to("tall", 0), run_time=.5); k = label("kept, to the same scale", -3.2, .62, 34, GOLD); self.play(F.to("keep", 1), FadeIn(k), run_time=.3); self.on("d1", "512", d=-.3); self.play(F.to("zoom", 1), run_time=.7); d = label("512", -1.6, -2.75, 46, INK); self.play(FadeIn(d), run_time=.3); self.on("d1", "64", d=-.2); e = label("+ 64", 4.3, -2.75, 46, INK); self.play(F.to("clock", 1), FadeIn(e), run_time=.4); self.on("d1", "57", d=-.2); z = label("57 times smaller", 4.2, .5, 44, GOLD); self.play(FadeIn(z), run_time=.35); self.on("d1", "multi", d=-.1); f = label("multi-head latent attention, MLA", -1.6, -3.42, 32, SOFT); self.play(FadeIn(f), run_time=.35)
        # ---- the test
        self.until(T["e1"] - .3); bye(self); P = Pairs(); c = src("DeepSeek-V2, Table 9: percent right"); ls = VGroup(*[label(w, P.xs(q, j), -2.65, 31, INK) for q in (0, 1) for j, w in enumerate(EXAMS)]); lg = VGroup(label("grey: full cards", -3.6, -3.4, 38, SOFT), label("white: summaries", 1.6, -3.4, 38, INK)); self.play(P.come(.3), FadeIn(ls), FadeIn(lg), FadeIn(c), run_time=.35); self.play(P.to("a", 1), P.to("b", 1), run_time=1.4)
        self.on("e1", "seven", d=-.2); h1 = label("notes 7 times smaller", -3.5, 3.15, 42, GOLD); self.play(FadeIn(h1), run_time=.3); self.on("e1", "25", d=-.2); h2 = label("25 times smaller", 3.5, 3.15, 42, GOLD); self.play(FadeIn(h2), run_time=.3); self.on("e1", "better", d=-.4); ds = VGroup(*[label(f"{T9[q][2 * j + 1] - T9[q][2 * j]:+.1f}".replace("-", "−"), P.xs(q, j) + .1, P.Y + max(T9[q][2 * j:2 * j + 2]) * P.K + .2, 40, WRONG if T9[q][2 * j + 1] < T9[q][2 * j] else INK) for q in (0, 1) for j in range(4)]); self.play(P.to("hot", 1), FadeIn(ds), run_time=.4); self.on("e1", "lab", d=-.1); self.play(FadeOut(lg), run_time=.2); m = label("tested by the lab itself", -.6, -3.45, 44, GOLD); self.play(FadeIn(m), run_time=.3); self.close(END, .3)
