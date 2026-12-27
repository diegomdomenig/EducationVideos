"""10.1, scene 1: a third of a second to read 2,048 tokens, almost two to write 64. Times: Pope et al. 2022, Table 2, p. 10. The chat is a drawing without words."""
from kit import *

T = dict(a1=0.5, a2=10.9, b1=18.2, c1=29.7)
END = 45.8
MUSIC = [(0, .5), (9, .7), (11, .5), (18, .4), (30, .5), (42, .8), (45, .5)]


READ, WRITE = .29, 1.82          # seconds, shown in real time


class Race(Canvas):
    """come: tiles arriving. A light runs over the wall as long as nothing is read. read: share of them read. split: the wall makes room. wrote: tokens written."""
    base = dict(come=0., read=0., split=0., wrote=0., slots=0.)
    def draw(self, g, v, t):
        z = v["split"]; b0, b1 = np.array([-6.75, -2.45, 6.75, 3.65]), np.array([-6.75, .55, 2.75, 3.6]); b = b0 + (b1 - b0) * z; n, m = 32, 64; i, j = np.mgrid[0:n, 0:m]; k = (i * m + j) / (n * m); r = order(n, m)
        here = np.clip((v["come"] * 1.3 - r) * 8, 0, 1); lit = np.clip((v["read"] * 1.02 - k) * 60, 0, 1); front = np.exp(-((v["read"] - k) / .05) ** 2) * (0 < v["read"] < 1); col = C["idle"] * (.55 + .85 * here * (.8 + .3 * np.sin(t * 2 + r * 40)))[..., None]; col = col + (C["pale"] * (.62 + .30 * r[..., None]) - col) * lit[..., None]; col = col + (C["hot"] - col) * front[..., None]; run = np.exp(-(((t * .55) % 1.25 - .1 - (i / n * .25 + j / m * .75) - .03 * r) / .07) ** 2) * here * (1 - lit) * (z < .01); col = col + (C["pale"] * .95 - col) * (.75 * run)[..., None]; g.tiles(col, b, .2, 1.); g.lampgrid(lit * .25 + front + .5 * run, b, C["warm"], .6)
        if v["slots"] > 0:
            i, j = np.mgrid[0:4, 0:16]; q = i * 16 + j; f = np.clip((v["wrote"] - q) * 1.0, 0, 1); new = np.exp(-np.maximum(v["wrote"] - 1 - q, 0) / 2.5) * f * (v["wrote"] < 63.9); col = C["idle"] * .7 + (C["pale"] * .85 - C["idle"] * .7) * f[..., None]; col = col + (C["gold"] - col) * new[..., None]; bb = (-6.75, -2.95, 2.75, -.25); g.tiles(col, bb, .12, v["slots"]); g.lampgrid(new, bb, C["gold"], .5)


class Chat(Canvas):
    """pages laid in, then an answer of n words. Grey blocks, no invented text."""
    base = dict(pages=0., glow=0., n=0.)
    def draw(self, g, v, t):
        window(g, -6.7, -3.55, 6.7, 3.7)
        for k in range(4):
            f = float(np.clip(v["pages"] - k, 0, 1))
            if f <= 0: continue
            x, y = -5.95 + k * 3.06, .15 + (1 - f) ** 2 * 3.4; h = float(np.exp(-((v["glow"] * 5 - k - .5) / .7) ** 2)) if 0 < v["glow"] < 1 else 0.; c = C["pale"] * (.62 + .3 * h); g.rect(x, y, x + 2.72, y + 2.85, c, f, .1 + .7 * h, .06)
            for q in range(11): g.line([(x + .22, y + 2.55 - q * .225), (x + .22 + 2.28 * (.98 if (q + k) % 4 else .6), y + 2.55 - q * .225)], C["slate"], .06, f)
        g.line([(-6.4, -.22), (6.4, -.22)], C["edge"], .02, .7); x, y = words_(g, -5.95, -.85, 11.3, v["n"], 4, .34, .66, C["ink"] * .86, 1., 1.) if v["n"] >= 1 else (-5.95, -.85)
        if (t * 1.6) % 1 < .6: g.rect(x + .02, y - .24, x + .10, y + .24, C["gold"], 1, .7, .02)


class Price(Canvas):
    base = dict(a=0., n=0.)
    def draw(self, g, v, t): coins(g, -3.5, -1.75, v["a"], 2.0, .78); coins(g, 3.5, -1.75, v["n"], 2.0, .78); q = (t * .23) % 1; g.dots([-3.5 + 3.4 * (q - .5) * 1.1], [-1.75 + .64 + .3 * np.sin(q * 6)], C["ink"], v["a"] * np.sin(np.pi * q), 5, 1.); g.dots([3.5 + 3.4 * (q - .5) * 1.1], [-1.75 + 4.42 * .86 + .3 * np.sin(q * 6)], C["ink"], (v["n"] > 4.9) * np.sin(np.pi * q), 5, 1.)


class TitlePic(Canvas):
    def draw(self, g, v, t):
        a = .34; tower(g, (-6.9, -3.3, -.25, 3.6), t, 6, a, sheet=min(1., (t * 1.1) % 1.6), feet=.5); tower(g, (.25, -3.3, 6.9, 3.6), t, 6, a, [3.58], climb((t * .22) % 1.1, 6), feet=.5, wide=.2)


class RaceScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Race(); s = src("PaLM, 540 billion weights, 64 chips, two separate measurements. Pope et al. 2022, Table 2"); self.play(m.come(.2), m.to("come", 1), run_time=.6); self.play(FadeIn(s), run_time=.3)
        n1 = count(lambda: m["read"] * READ, 0, -3.28, 56, GOLD, "{:.2f} s"); self.on("a1", "timed", d=-.1); self.add(n1); self.on("a1", "fast", d=-.1); self.play(m.to("read", 1), run_time=READ, rate_func=linear); self.on("a1", "about", d=-.35); self.play(m.to("read", 0), run_time=.35)
        self.on("a1", "third", d=0); self.play(m.to("read", 1), run_time=READ, rate_func=linear); n1.clear_updaters()
        self.until(T["a2"] - .25); r1 = VGroup(label("reading", 4.9, 2.85, 42, SOFT), label("2,048 tokens", 4.85, 2.08, 42, INK)); w1 = VGroup(label("writing", 4.9, -.72, 42, SOFT), label("64 tokens", 4.9, -1.5, 44, INK)); self.play(m.to("split", 1), n1.animate.move_to([4.9, 1.2, 0]), FadeIn(r1), run_time=.7); self.play(m.to("slots", 1), FadeIn(w1), run_time=.35)
        n2 = count(lambda: m["wrote"] / 64 * WRITE, 4.9, -2.55, 56, GOLD, "{:.2f} s"); self.add(n2); self.play(m.to("wrote", 64), run_time=WRITE, rate_func=linear); self.on("a2", "chips", d=.25); self.play(m.to("wrote", 0), run_time=.3); self.on("a2", "almost", d=-.1); self.play(m.to("wrote", 64), run_time=WRITE, rate_func=linear); n2.clear_updaters(); self.play(Indicate(n2, 1.15, GOLD), run_time=.6)
        # ---- the same thing in a chat
        self.until(T["b1"] - .3); bye(self); c = Chat(pages=.35); self.play(c.come(.2), c.to("pages", 1), run_time=.5); self.on("b1", "paste", d=-.1); self.play(c.to("pages", 4), run_time=self.left("b1", "and", d=-.35), rate_func=linear); self.play(c.to("glow", 1), run_time=.4, rate_func=linear); self.on("b1", "answer", d=-.2); self.play(c.to("n", 21), run_time=self.left("b1", "effect", d=.5), rate_func=linear)
        # ---- the bill
        self.until(T["c1"] - .3); bye(self); p = Price(); self.play(p.come(.2), run_time=.3); d = src("list prices, newest models of OpenAI and Anthropic, prompts of ordinary length, 27 December 2026"); self.play(p.to("a", 1), run_time=.5); l1 = label("a million tokens read", -3.5, -3.1, 42, INK); self.play(FadeIn(l1), FadeIn(d), run_time=.35); self.play(p.to("n", 1), run_time=.5); l2 = label("a million tokens written", 3.5, -3.1, 42, INK); self.play(FadeIn(l2), run_time=.35)
        self.on("c1", "cost", d=.0); self.play(p.to("n", 5), run_time=1.6, rate_func=linear); f = VGroup(label("1", -.95, -1.2, 60, GOLD), label("5", .95, -1.2, 60, GOLD)); self.play(FadeIn(f), run_time=.3)
        self.until(T["c1"] + 12.6); bye(self); q = TitlePic(start=.4); a, b = label("Reading Is Fast,", -3.58, .1, 50), label("Writing Is Slow", 3.58, .1, 50, GOLD); self.play(q.come(.2), FadeIn(a), run_time=.35); self.play(FadeIn(b), run_time=.35); self.close(END, .35)
