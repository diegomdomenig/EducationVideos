from kit import *
T = dict(a1=0.5, b1=14.1, c1=19.5)
END = 28.8
MUSIC = [(0, .35), (28.3, .35)]
W4, N4, X4 = ["The", "problem", "states", "that"], ["0.76", "0.94", "0.73", "0.50"], [-4.95, -1.65, 1.65, 4.95]


class Agree(Canvas):
    """Two chances that are forced to be the same, and what it costs: the stream of tokens slows down (s is how far it has run)."""
    base = dict(lvl=0., s=0.)
    def draw(self, g, v, t):
        p, q = .5, .437 + .063 * v["lvl"]; y0, u = -2.6, 9.6; g.line([(-6.3, y0), (-.7, y0)], C["edge"], .04); g.line([(-5.9, y0), (-5.9, y0 + u * p), (-3.9, y0 + u * p), (-3.9, y0)], C["ink"], .07, 1, .2, dash=[.2, .16]); g.rect(-5.8, y0, -4.0, y0 + u * p, C["ink"], .12, 0, .02); g.rect(-3.1, y0, -1.1, y0 + u * q, C["ink"], .94, .15, .04)
        for r in range(6):
            y = 2.05 - .87 * r; g.rect(.5, y - .3, 6.35, y + .3, C["trough"], 1, 0, .08)
            for k in range(-1, 10):
                x = .5 + .65 * k + (v["s"] * (1 + .15 * np.sin(r)) + .2 * r) % .65; a, b = max(.5, x), min(6.35, x + .5)
                if b - a > .03: g.rect(a, y - .2, b, y + .2, tint(6 + r), 1, .3, .05)


class Tags(Canvas):
    """Four words, the writer's number under each, and an arrow for how much the word counts. d: numbers hung up; up: arrows; cut: the last one down to seven eighths."""
    base = dict(d=0., up=0., cut=0., hot=0., dy=0.)
    def draw(self, g, v, t):
        q = v["dy"]
        for k, x in enumerate(X4):
            tile(g, x - 1.45, x + 1.45, 2.05 + q, 3.25 + q, 1., None, v["hot"] * (k == 3), mix(C["pale"], C["gold"], v["hot"] * (k == 3))); d = float(np.clip(v["d"] * 4 - k, 0, 1)); d = d * d * (3 - 2 * d)
            if d > .01: s = .05 * np.sin(t * 1.7 + k); g.line([(x, 2.05 + q), (x + s, 2.05 + q - .4 * d)], C["edge"], .04, d); g.rect(x - .85 + s, 1.65 + q - .95 * d, x + .85 + s, 1.65 + q, C["ink"], .94 * d, .12, .12)
            u = float(np.clip(v["up"] * 2 - k / 4, 0, 1)); f = 1 - .125 * v["cut"] * (k == 3)
            if u > .02:
                if k == 3 and v["cut"] > .01: arrow(g, x, -3.1, .3, C["gold"], .26, .22 * v["cut"], 0, .7)
                arrow(g, x, -3.1, -3.1 + 3.4 * u * f, C["gold"] if k == 3 and v["cut"] > .3 else C["ink"], .26, u, .25, .7)


R0 = np.exp(.55 * np.random.default_rng(3).standard_normal((9, 78)) - .1); R1 = np.exp(.012 * np.random.default_rng(4).standard_normal((9, 78))); ODD = np.random.default_rng(8).random((9, 78)) < .016; R1[ODD] = np.where(rnd(6, ODD.sum()) < .5, .55, 1.35)


class Many(Canvas):
    """Hundreds of words, one arrow each, as long as its ratio. m: from an old page (0) to a fresh one with rounding (1). z: seen from close up (0) or from afar (1)."""
    base = dict(m=0., z=0., grow=0.)
    def draw(self, g, v, t):
        z = v["z"]; nx = 13 + (78 - 13) * z; nr = 2 + 7 * z; H = 6.0 / nr; wx = 12.9 / nx; R = R0 + (R1 - R0) * v["m"]
        for r in range(int(np.ceil(nr))):
            y0 = 2.95 - H * (r + 1) + .1 * H
            if y0 < -3.3: continue
            for k in range(min(78, int(np.ceil(nx)))):
                x = -6.45 + wx * (k + .5)
                if x > 6.5: continue
                L = min(R[r, k], 1.95) * .44 * H * float(np.clip(v["grow"] * 2.4 - k / 78 - r / 9 * .3, 0, 1)); o = ODD[r, k] * v["m"]; col = mix(tint(4 + (7 * r + 3 * k) % 5 + 4 * v["m"]), C["gold"], o)
                if L < .02: continue
                if wx > .4: arrow(g, x, y0, y0 + L, col, .16, 1, .15, .42)
                else: g.rect(x - wx * .28, y0, x + wx * .28, y0 + L, col, 1, .1 + .5 * o, .02)


class Desk(Canvas):
    """Two answers on the learner's desk, with two rows of numbers under each line, the writer's and the learner's. bad: they differ too much; out: thrown away; go: goes through."""
    base = dict(read=0., ok=0., bad=0., out=0.)
    def draw(self, g, v, t):
        for s, seed in ((-1, 3), (1, 12)):
            f = v["out"] if s > 0 else 0; x, y, a = s * 3.3, .1 - 6.5 * f * f, 1 - ease(.6, 1, f); g.rect(x - 2.75, y - 3.0, x + 2.75, y + 3.0, C["panel"], a, .12 * (v["bad"] if s > 0 else v["ok"]), .14, mix(C["edge"], C["red"] if s > 0 else C["gold"], v["bad"] if s > 0 else v["ok"]), .05, a); r = rnd(seed, 60)
            for j in range(6):
                for k in range(5):
                    i = 5 * j + k; on = float(np.clip(v["read"] * 32 - i, 0, 1)); xx, yy = x - 2.05 + 1.02 * k, y + 2.45 - .96 * j; w = .26 + .18 * r[i]; b = s > 0 and i in (3, 7, 11, 12, 18, 21, 24, 28); p = .3 + .6 * r[i + 30]; q = p * (.35 if b else 1.); hot = v["bad"] * b * (.7 + .3 * np.sin(t * 7 + i))
                    g.rect(xx - w, yy, xx + w, yy + .26, tint(7 if s < 0 else 5), a, .05, .05); g.rect(xx - .42, yy - .22, xx - .42 + .84 * p * on, yy - .12, C["pale"], a, .05, .02); g.rect(xx - .42, yy - .38, xx - .42 + .84 * q * on, yy - .28, mix(C["ink"], C["red"], hot), a, .1 + .5 * hot, .02)


class S07Number(Sc):
    T, sid = T, "s07_number"
    def construct(self):
        c = Agree(); a = VGroup(label("writer", -4.9, -3.05, 34), label("learner", -2.1, -3.05, 34)); b = label("words a second", 3.42, 3.0, 46, GREY); tg = tag(); self.play(c.come(.3), FadeIn(a), FadeIn(b), FadeIn(tg), run_time=.3); self.play(c.to("lvl", 1), c.to("s", 5.2, rate_func=linear), run_time=self.left("a1", "agree", 0, .3)); self.play(c.to("s", 6.0, rate_func=rate_functions.ease_out_sine), run_time=self.left("a1", "or", 0, -.45))
        g = Tags(); so = src("Zhong et al. 2026, Table 1"); wd = VGroup(*[label(s, x, 2.49, 46) for s, x in zip(W4, X4)]); self.swap(g, so, wd, t=.45); self.play(g.to("up", 1), run_time=.6); self.on("a1", "under"); self.play(g.to("d", 1), run_time=self.left("a1", "chance", 0, 0)); nu = VGroup(*[label(s, x, 1.03, 42, "#11141C", "BOLD") for s, x in zip(N4, X4)]); self.play(FadeIn(nu), run_time=.35);
        dv = plate("0.44 ÷ 0.50", 3.3, -1.35, 32, INK, DIM); self.on("a1", "divides"); self.play(FadeIn(dv), g.to("hot", 1), run_time=.4); self.on("a1", "counts"); self.play(g.to("cut", 1), run_time=.6); sv = plate("= 7/8", 3.3, -2.5, 48, GOLD, GOLD); self.play(FadeIn(sv, scale=.9), run_time=.35)
        self.until(self.t("b1", d=-.35)); m = Many(grow=.8); tg = tag(); o = label("an old page", 0, 3.2, 46); self.swap(m, tg, o, t=.4); self.play(m.to("grow", 1), run_time=.9); self.on("b1", "but", 0, -.1); self.play(FadeOut(o), m.to("m", 1), m.to("z", 1), run_time=1.1); f = label("a fresh page, only rounding", 0, 3.2, 46); self.play(FadeIn(f), run_time=.35)
        self.until(self.t("c1", d=-.35)); d = Desk(); so = src("He et al. 2025 · Zhong et al. 2026"); self.swap(d, so, keep=(tg,), t=.45); self.play(d.to("read", 1, rate_func=linear), run_time=self.left("c1", "alive", 0, -.1)); self.play(d.to("ok", 1), run_time=.5); self.on("c1", "wasnt"); self.play(d.to("bad", 1), run_time=.5); self.on("c1", "throw"); self.play(d.to("out", 1, rate_func=linear), run_time=.9); x = VGroup(label("disagreed", 3.45, .45, 76, WRONG), label("too much", 3.45, -.85, 76, WRONG)); self.on("c1", "disagreed"); self.play(FadeIn(x), run_time=.35); self.close(END)
