from kit import *
T = dict(a1=0.5, b1=19.0, c1=32.6, d1=40.3)
END = 48.9
MUSIC = [(0, .35), (38.2, .5), (40.3, .3), (48.9, .35)]
PAGES = [(-5.75 + 1.8 * i, 1.7 - 3.4 * j) for j in range(2) for i in range(5)]; GOOD = {1, 5, 8}


class Loop(Canvas):
    """One round as a loop: pages are written (w), marked (s), learned from (up). Then the two jobs: words one by one (n), whole pages at once (p). Then the chips (q)."""
    base = dict(w=0., s=0., up=-1., one=1., two=0., n=0., p=0., three=0.)
    def draw(self, g, v, t):
        a = v["one"]
        if a > .01:
            for k, (x, y) in enumerate(PAGES):
                f = float(np.clip(v["w"] * 1.5 - .5 * rnd(3, 10)[k], 0, 1)); page(g, x, y, 1.64, 3.16, k, a, tint(9) * (.93 + .14 * rnd(6, 10)[k]), fill=f, lines=8); s = float(np.clip(v["s"] * 3 - .22 * k, 0, 1))
                if s > .02: g.disc(x, y - .1, .62, C["dark"], .82 * a * s); mark(g, x, y - .1, .78, k in GOOD, a * s)
        b = v["two"]
        if b > .01:
            n = v["n"]
            for k in range(20):
                x, y = -6.55 + 1.8 * (k % 5), 2.68 - 1.48 * (k // 5); on = float(np.clip(n - k, 0, 1)); g.rect(x, y - .6, x + 1.62, y + .6, mix(C["trough"], tint(9) * (.92 + .16 * rnd(14, 20)[k]), on), b, .5 * on * np.exp(-max(0, n - k - 1) * .9), .1, C["edge"], .02, b)
            f = float(np.exp(-(((n % 1) - .25) / .2) ** 2)) if n < 20 else 0; g.rect(-6.55, -3.35, 2.27, -2.72, mix(C["grey"], C["ember"], f), b, .9 * f, .1)
            for k in range(3): u = float(np.clip(v["p"] * 1.6 - .3 * k, 0, 1)); page(g, 4.7, 5.6 - 3.7 * u, 3.4, 1.9, k + 20, b * (1 - ease(.75, 1, u)) * (u > .01), lines=5)
        if a + b > .01: tower(g, (2.75, -3.35, 6.6, 3.3 - 1.3 * b), t, v["up"], 6, max(a, b))
        c = v["three"]
        if c > .01:
            for k in range(4):
                x = -6.3 + 3.22 * k; g.rect(x, .35, x + 2.94, 2.75, C["panel"], c, 0, .14, C["edge"], .035, c)
                for s in range(8):
                    y = 2.55 - .27 * s; fl = (t * (.11 + .05 * rnd(8, 32)[k * 8 + s]) + rnd(9, 32)[k * 8 + s]) % 1; g.rect(x + .16, y - .2, x + 2.78, y, C["trough"], c, 0, .04); g.rect(x + .16, y - .2, x + .16 + 2.62 * fl, y, tint(9) * (.9 + .2 * rnd(15, 32)[k * 8 + s]), c, .25, .04)
            tower(g, (-6.3, -3.0, 6.3, -.85), t, (t * .45) % 2.3, 3, c)
            for k in (0, 1, 2, 6, 7, 8): u = (t * .35 + k / 9) % 1; g.dots([-5.6 + 1.4 * k], [.25 - 1.0 * u], C["ember"], c * np.sin(np.pi * u), 7, .8)


class Round(Wall):
    """One round, with the learner's tower at the right."""
    base = Wall.base | dict(x1=3.55, y0=-3.0, y1=3.0, tb=19.2, band=0., fly=0., wait=0.)
    def more(self, g, v, t):
        h = v["head"]; f = v["fly"]; tower(g, (4.25, -3.0, 6.45, 3.0), t, (h - 16.7) / 2.1 * 2 if h > 16.72 else -1, 6)
        if v["wait"] > .01:
            for r in range(64): y = 2.955 - 6.0 * (r + .43) / 64; z = .5 + .5 * np.sin(t * 2.6 - r * .16); g.rect(-6.45, y - .032, 3.55, y + .032, mix(C["trough"], C["greyhi"], .55 * z), v["wait"], .1 * z, .01)
        if 0 < f < 1:
            for k in range(32): u = float(np.clip(f * 1.5 - .5 * k / 32, 0, 1)); y = 2.9 - 5.8 * k / 32; g.rect(3.2 + 1.7 * u, y * (1 - .3 * u) - .06, 3.7 + 1.7 * u, y * (1 - .3 * u) + .06, C["lit"], np.sin(np.pi * u), .4, .03)


class S02Round(Sc):
    T, sid = T, "s02_round"
    def construct(self):
        c = Loop(); self.play(c.come(.3), run_time=.3); self.play(c.to("w", 1), run_time=self.left("a1", "checker", 0, -.1)); self.play(c.to("s", 1), run_time=self.left("a1", "then", 0, .1)); c.set(up=0.); self.play(c.to("up", 2, rate_func=linear), run_time=self.left("a1", "writing", 0, -.35))
        c.set(up=-1.); self.play(c.to("one", 0), run_time=.3); self.play(c.to("two", 1), run_time=.35); self.play(c.to("n", 11, rate_func=linear), run_time=self.left("a1", "learning", 0, 0)); c.set(up=0.); self.play(c.to("n", 17, rate_func=linear), c.to("p", 1), c.to("up", 2, rate_func=linear), run_time=self.left("a1", "such", 0, -.1))
        self.play(c.to("two", 0), run_time=.35); c.set(up=-1.); self.play(c.to("three", 1), run_time=.5); self.on("a1", "writers"); wr = label("the writers, 32 seats", 0, 3.12, 46); self.play(FadeIn(wr), run_time=.4); self.on("a1", "learner"); le = label("the learner", 0, -.6, 46); self.play(FadeIn(le), run_time=.4)
        self.until(self.t("b1", d=-.6)); r = Round(head=0.); num = follow(lambda: (f"{min(r['head'], 18.8):.0f} min", 5.35, 3.3, 46, INK)); tg = tag(); self.swap(r, num, tg, t=.6)
        self.play(r.to("head", 2.3, rate_func=linear), run_time=self.left("b1", "minutes", 0, .3)); self.play(r.to("head", 16.7), run_time=self.left("b1", "17", 0, .4)); self.play(r.to("fly", 1, rate_func=linear), r.to("gold", .8), run_time=.8); self.play(r.to("head", 18.8, rate_func=linear), run_time=self.left("b1", "waiting", 0, -.2)); self.play(r.to("grey", 1), run_time=.5)
        self.until(self.t("c1", d=-.1)); s1 = says("32 seats", -6.45, 3.3, 44); self.play(r.to("grey", 0), r.to("gold", 0), FadeIn(s1), run_time=.4); self.on("c1", "twice"); s2 = says("64 seats, the same 32 answers", -6.45, 3.3, 44); self.play(r.to("extra", 1), r.to("head", 0), r.to("wait", 1), FadeOut(s1, run_time=.3), run_time=1.1); self.play(FadeIn(s2), run_time=.35)
        self.on("c1", "how"); q = label("?", -1.45, -.75, 230, GOLD, "BOLD"); self.play(FadeIn(q, scale=.8), run_time=.5); self.play(q.animate(rate_func=there_and_back).scale(1.12), run_time=1.0); self.until(self.t("d1", d=-.75)); self.play(FadeOut(q), r.to("wait", 0), run_time=.3)
        self.play(r.to("head", 16.7), r.to("gold", 1), run_time=self.left("d1", "answer", 0, .8)); self.play(r.to("head", 18.8, rate_func=linear), run_time=self.left("d1", "ending", 0, .2)); self.play(r.to("grey", 1), run_time=.7); self.close(END)
