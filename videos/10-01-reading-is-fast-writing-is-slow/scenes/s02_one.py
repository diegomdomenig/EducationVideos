"""10.1, scene 2: a page goes up as one sheet, an answer one river at a time. Counts: experiments/door.py."""
from kit import *

T = dict(a1=0.4, a2=7.8, b1=17.8, c1=32.0, c2=43.4)
END = 51.0
MUSIC = [(0, .5), (8, .4), (18, .5), (32, .6), (43, .4), (47.8, .2), (51, .4)]


SL = 24


class Climb(Canvas):
    """A strip of words under the tower. read: how many are there from the start. word: which new word climbs, head: how high."""
    base = dict(sheet=0., had=0., word=0., head=0., strip=0., light=0.)
    def draw(self, g, v, t):
        x0, x1 = -6.6, 6.6; X = lambda k: x0 + (k + .5) / SL * (x1 - x0); w = int(round(v["word"])); f = np.zeros(5)
        if w and v["head"] < 1: f = .75 * np.exp(-((v["head"] * 5 - np.arange(5) - .55) / .32) ** 2)
        if 0 < v["sheet"] < 1: f = np.exp(-((v["sheet"] * 5 - np.arange(5) - .5) / .7) ** 2)
        tower(g, (x0, -2.35, x1, 3.35), t, 5, 1., [X(19 + w) - .14] if w else [], v["head"], v["sheet"] * (1 - v["light"]) if v["light"] < .99 else 0., v["had"], .3, f, .2, SL, span=20 / SL)
        for k in range(20): g.rect(X(k) - .22, -3.45, X(k) + .22, -3.0, C["pale"] * .55, v["strip"], .1, .06)
        for k in range(w): last = k == w - 1; g.rect(X(20 + k) - .22, -3.45, X(20 + k) + .22, -3.0, C["gold"] if last else C["pale"] * .75, 1, .6 * last, .06)


class Floor(Canvas):
    """One square of weights, close up. Every weight is used twice."""
    def draw(self, g, v, t):
        n, m = 13, 34; i, j = np.mgrid[0:n, 0:m]; r = order(n, m); d = np.hypot(i - n + .5, (j - m / 2 + .5) * .8); ph = (t * .42) % 1; a = np.exp(-((d / 17 - ph * 1.5 + .1) / .055) ** 2); b = np.exp(-((d / 17 - ph * 1.5 + .28) / .055) ** 2); on = np.clip(a + b, 0, 1); col = C["weight"] * (.30 + .28 * r[..., None]); col = col + (C["hot"] - col) * a[..., None]; col = col + (C["gold"] - col) * b[..., None] * .9; bx = (-6.7, -1.35, 6.7, 3.6); g.tiles(col, bx, .16); g.lampgrid(on, bx, C["warm"], .45); river(g, 0, -4.1, -1.42, .42, t, 1.)


class Lines(Canvas):
    """n words' worth of chopping, to scale: 1,000 of them fill the bar."""
    base = dict(n=0., ghost=0., busy=0., one=1.)
    def draw(self, g, v, t):
        field(g, (-6.7, 1.55, 6.7, 3.65), 60, 10, v["busy"], t, 1. - .65 * v["ghost"]); x0, x1, y0, y1 = -6.5, 6.5, -1.55, .35; g.rect(x0 - .1, y0 - .1, x1 + .1, y1 + .1, C["dark"], 1, 0, .1, C["edge"], .025, 1); w = (x1 - x0) * v["n"] / 1000; s = 1 - v["ghost"]
        if v["n"] > 1.5:
            g.rect(x0, y0, x0 + w, y1, C["hot"] * .80, s, .4 * s, .02)
            for k in range(1, int(v["n"] / 10)): g.line([(x0 + k * (x1 - x0) / 100, y0), (x0 + k * (x1 - x0) / 100, y1)], C["slate"], .012, .55 * s)
        if v["ghost"] > 0:                       # the page that was there a moment ago: its thousand lines light up in passing
            k = np.arange(1, 100); u = x0 + k * (x1 - x0) / 100; hot = np.exp(-(((t * .55) % 1.3 - k / 100) / .06) ** 2)
            for p, q in zip(u, hot): g.line([(p, y0 + .08), (p, y1 - .08)], C["pale"], .03, v["ghost"] * (.10 + .55 * q), .5 * q)
        if v["n"] > 0: g.rect(x0, y0, x0 + .05, y1, C["gold"], 1, 1.4 + .8 * np.sin(t * 5), 0)


class OneScene(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Climb(); self.play(m.come(.2), m.to("strip", 1), run_time=.5); self.on("a1", "go", d=-.2); self.play(m.to("sheet", 1), run_time=1.5, rate_func=linear); self.on("a1", "leaves", d=-.1); self.play(m.to("had", 20), run_time=1.1); self.on("a1", "later", d=0); self.play(m.to("light", 1), run_time=.6); m.set(sheet=0.)
        self.on("a2", "second", d=-.3); m.set(word=1.); self.on("a2", "single", d=-.1)
        up = lambda t, w: (self.play(UpdateFromAlphaFunc(m.v["head"], lambda q, a: q.set_value(climb(a, 5))), run_time=t, rate_func=linear), m.set(had=20. + w, head=0., word=w + 1.))
        up(self.left("a2", "through", d=.1), 1); up(self.left("b1", d=-.5), 2)
        self.until(T["b1"] - .3); bye(self); f = Floor(); h = plate("8 billion weights, one chip", 0, 2.95, 44, INK, "#59617A"); self.play(f.come(.2), run_time=.3); self.on("b1", "8", d=-.2); self.play(FadeIn(h), run_time=.3); self.on("b1", "every", d=-.2); c = VGroup(label("one word", -4.4, -2.45, 48, GOLD), label("× 2 for each weight", 3.75, -2.45, 46, INK)); self.play(FadeIn(c[0]), run_time=.3); self.on("b1", "one", d=-.1); self.play(FadeIn(c[1]), run_time=.3)
        self.on("b1", "which", d=0); k = plate("16,000,000,000 operations for one word", 0, -3.3, 48, GOLD); self.play(FadeOut(c), FadeIn(k), run_time=.4)
        # ---- how long that takes
        self.until(T["c1"] - .3); bye(self); b = Lines(n=1.); s = tag("the chip at its very best, to scale"); self.play(b.come(.2), b.to("busy", 1), run_time=.5); p = label("989 trillion operations a second", 0, .76, 44, INK); self.play(FadeIn(p), FadeIn(s), run_time=.35); self.on("c1", "16", d=-.1); l1 = says("one word: 0.016 ms", -6.5, -2.4, 48, GOLD); self.play(FadeIn(l1), run_time=.3)
        self.on("c1", "page", d=-.1); self.play(UpdateFromAlphaFunc(b.v["n"], lambda q, a: q.set_value(1000 ** a)), run_time=1.8); l2 = says("a page of 1,000 words: 16 ms", 6.5, -3.25, 48, INK, right=True); self.play(FadeIn(l2), run_time=.3)
        self.on("c2", "single", d=-.1); self.play(b.to("ghost", 1), b.to("busy", .04), FadeOut(l2), FadeOut(p), run_time=.6); q = label("a thousandth of the page?", .4, -.85, 56, INK); self.on("c2", "take", d=0); self.play(FadeIn(q), run_time=.35)
        self.until(T["c2"] + 4.55); bye(self, .25); m2 = Climb(had=20., word=1., strip=1.); self.play(m2.come(.25), run_time=.25); self.play(UpdateFromAlphaFunc(m2.v["head"], lambda z, a: z.set_value(climb(a * .62, 5))), run_time=END - self.renderer.time - .32, rate_func=linear); self.close(END, .25)
