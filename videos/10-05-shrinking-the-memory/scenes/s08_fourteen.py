"""10.5, scene 8: fourteen readers, what nobody has tested, and a card that several words share. DeepSeek-V4: section 2.3.1."""
from kit import *

T = dict(a1=0.4, b1=12.2, c1=32.7, d1=54.2)
END = 72.4
MUSIC = [(0, .6), (12, .3), (32, .5), (54, .6), (68, .5), (72, .3)]


class Tests(Canvas):
    """Two short papers and a whole book."""
    base = dict(a=0., b=0., c=0.)
    def draw(self, g, v, t):
        for x, k, n in ((-5.0, "a", 9), (-1.05, "b", 13)):
            f = v[k]
            if f < .01: continue
            g.rect(x - 1.85, -2.35, x + 1.85, 3.3, C["pale"] * .92, f, .08, .06)
            for q in range(n): y = 2.85 - q * (5.0 / n); g.line([(x - 1.5, y), (x + (1.45 if q % 4 != 3 else .4), y)], C["slate"], .065, .75 * f)
            if k == "a": [g.rect(x + .95, 2.62 - q * 1.11, x + 1.4, 3.07 - q * 1.11, C["ink"], f, 0, .04, C["slate"], .04, f) for q in range(5)]
            g.line([(x - .9, .1), (x - .2, -.75), (x + 1.2, 1.6)], C["leaf"] * 1.25, .27, f, .5)
        f = v["c"]
        if f > .01:
            x0, x1 = 1.3, 6.85; g.rect(x0 + .2, -2.5, x1 + .1, 3.15, C["pale"] * .75, f, 0, .05); g.rect(x0, -2.35, x1 - .15, 3.35, rgb("#2C2742"), f, .15, .08, rgb("#8C7CC0"), .05, f); g.line([(x0 + .4, -2.35), (x0 + .4, 3.35)], rgb("#15121F"), .06, f); g.rect(x0 + .7, -1.95, x1 - .5, 2.95, C["dark"], 0, 0, .05, rgb("#A98C4A"), .05, f)


class Steps(Canvas):
    """Numbers per word and floor, to scale: a card each, eight cards, a summary (our small model), and one card of DeepSeek-V4."""
    base = dict(n=0.); xs, z, Y, K = (-5.1, -1.75, 1.75, 5.1), (8192, 2048, 576, 512), -2.4, 5.0 / 8192
    def draw(self, g, v, t):
        g.line([(-6.8, self.Y), (6.8, self.Y)], C["edge"], .05, 1)
        for k, (x, z) in enumerate(zip(self.xs, self.z)):
            f = ease(0, 1, v["n"] - k)
            if f > .01: mound(g, x - 1.25, self.Y + .04, x + 1.25, self.Y + .04 + z * self.K * f, 1., t + k, 0., .5)


class Scale(Canvas):
    """Eight shared cards and a summary, to scale: 2,048 and 576 numbers."""
    base = dict(a=0., b=0., big=1.)
    def draw(self, g, v, t): band(g, -6.5, -6.5 + 13 * v["a"], mix(.7, -1.9, v["big"]), mix(2.2, 1.2, v["big"]), 8, 1., t); stripe(g, -6.5, -6.5 + 13 * 576 / 2048 * v["b"] + .001, -2.1, -.6, 1., t, 1., 24, .6)


class Road(Canvas):
    """tables: the heads' own tables fall away. join: four words slide together over one note."""
    base = dict(tables=1., join=0., long=0.)
    def draw(self, g, v, t):
        a, j, L = v["tables"], v["join"], v["long"]
        for k in range(6):
            x = -5.6 + k * 2.24; y = 2.85; g.disc(x, 3.35, .17, C["orange"], 1 - j, .5); w = mix(.28, .92, L); stripe(g, x - w, x + w, 2.35, 2.75, 1 - j, t + k, 1., 14, .5, C["orange"]); d = (1 - a) * 4.5
            if a > .02: table(g, x - .75, .75 - d, x + .75, 1.75 - d, a, t, .15, 5, 8)
            g.line([(x, 2.25), (x, 1.85 if a > .5 else -.2)], C["orange"], .05, (1 - j) * .9, .5)
            if a > .5: g.line([(x, .65), (x, -.2)], C["warm"], .04, a, .5)
        stripe(g, -6.5, 6.5, -1.35, -.3, 1., t, 1., 60, .7)
        if j > .01:
            for k in range(4): x = mix(-5.2 + k * 3.45, -2.4 + k * 1.6, j); g.rect(x - .72, 1.1, x + .72, 1.95, C["dark"], j, 0, .13, C["ink"], .045, j); g.rect(x - .45, 1.43, x + .45, 1.62, C["pale"], .75 * j, .1, .05); g.line([(x, 1.0), (x * .8, -.2)], C["ink"], .04, j, .5)


class FourteenScene(Sc):
    sid, T = "s08", T
    def construct(self):
        s = Shelf(); m = SHELF_L(); n = count(lambda: s["gb"], 1.4, -2.98, 40, TEALTEXT, "one book: {:.1f} GB"); self.play(s.come(.3), FadeIn(m), run_time=.35); self.add(n); self.on("a1", "shrinks", d=-.1); self.play(s.to("gb", GB["summary"]), run_time=1.5); self.on("a1", "room", 0, 0); self.play(s.to("n", 14), run_time=self.left("a1", "14", d=0), rate_func=linear); f = plate("14 readers", 1.32, .05, 66, GOLD); self.play(FadeIn(f), run_time=.35); self.on("a1", "only", d=-.1); o = label("size only", 0, 3.05, 42, INK); self.play(FadeIn(o), run_time=.3); n.clear_updaters()
        # ---- what the tests don't ask
        self.until(T["b1"] - .3); bye(self); S = Shelf(gb=GB["summary"], n=14.); h = label("how small can they get?", 0, 3.05, 44, GOLD); self.play(S.come(.3), FadeIn(h), run_time=.35); self.play(S.to("gb", 1.2), run_time=self.left("b1", "tests", 0, -.5)); bye(self); X = Tests(); self.play(X.come(.25), X.to("a", 1), run_time=.4); a = label("exams", -5.0, -3.2, 50, INK); self.play(FadeIn(a), run_time=.25); self.on("b1", "short", d=-.2); b = label("short texts", -1.05, -3.2, 50, INK); self.play(X.to("b", 1), FadeIn(b), run_time=.4); self.on("b1", "whole", 0, -.4); c = label("a whole book", 4.05, -3.2, 50, GOLD); q = label("?", 4.2, -.5, 230, GOLD); self.play(X.to("c", 1), FadeIn(c), run_time=.4); self.play(FadeIn(q), run_time=.3)
        self.on("b1", "story", d=.45); bye(self); Z = Scale(a=.02); self.play(Z.come(.3), run_time=.3); a = says("eight shared cards: lost points", -6.5, 1.6, 38, INK); self.play(Z.to("a", 1), run_time=1.1); self.on("b1", "lost", d=-.3); self.play(FadeIn(a), run_time=.3); self.on("b1", "much", d=-.4); self.play(Z.to("big", 0), a.animate.shift(UP * .95), run_time=.6); b = says("a summary: mostly didn't", -6.5, -.25, 38, GOLD); self.play(Z.to("b", 1), run_time=.6); self.on("b1", "different", d=-.1); d = says("another test, other models", -2.4, -1.5, 34, SOFT); self.play(FadeIn(d), run_time=.3); self.on("b1", "mostly", d=-.1); self.play(FadeIn(b), run_time=.3)
        # ---- one card again
        self.until(T["c1"] - .3); bye(self); R = Road(); self.play(R.come(.3), run_time=.3); s0 = src("DeepSeek-V4 (2026), section 2.3.1"); self.play(FadeIn(s0), run_time=.3); self.on("c1", "unpacking", d=-.2); self.play(R.to("tables", 0), run_time=.8); self.on("c1", "single", d=-.1); a = label("one card for all the heads", 0, -2.2, 46, INK); self.play(FadeIn(a), run_time=.3); self.on("c1", "512", d=-.2); b = label("512 numbers", 0, -3.05, 50, GOLD); self.play(FadeIn(b), run_time=.3); self.on("c1", "i", d=-.2); bye(self); P = Steps(); ls = [VGroup(label(w, x, -3.05, 44, INK), label(f"{z:,}", x, P.Y + z * P.K + .3, 50, c)) for w, x, z, c in zip(("a card each", "8 cards", "a summary", "one card"), P.xs, P.z, (INK, INK, INK, GOLD))]; self.play(P.come(.25), P.to("n", 1), FadeIn(ls[0]), run_time=.4); h = label("numbers kept, on every floor", 1.9, 2.7, 46, SOFT); self.play(P.to("n", 2), FadeIn(ls[1]), FadeIn(h), run_time=.5); self.play(P.to("n", 3), FadeIn(ls[2]), run_time=.5); self.on("c1", "road", d=-.5); self.play(P.to("n", 4), FadeIn(ls[3]), run_time=.5)
        self.on("c1", "every", d=-.35); bye(self); R = Road(tables=0.); s0 = src("DeepSeek-V4 (2026), section 2.3.1"); self.play(R.come(.25), FadeIn(s0), run_time=.3); self.play(R.to("long", 1), run_time=self.left("c1", "learn", d=.5), rate_func=smooth); b = label("they ask in its language", 0, -2.4, 46, ORANGE); self.play(FadeIn(b), run_time=.3)
        self.on("c1", "notes", d=-.3); self.play(FadeOut(b), R.to("join", 1), run_time=1.1); a = label("one note for several words", 0, -2.4, 46, INK); self.play(FadeIn(a), run_time=.35)
        # ---- all of them, for every word
        self.until(T["d1"] - .3); bye(self); c = Corridor(pace=.5); self.play(c.come(.3), run_time=.3); self.on("d1", "every", d=0); l = plate("for every word, all 120,000", 0, -3.2, 40, INK); self.play(FadeIn(l), run_time=.3)
        while self.renderer.time < T["d1"] + 11.0: c.set(run=0.001); self.play(c.to("run", 1), run_time=1.55, rate_func=linear)
        self.on("d1", "really", d=-.1); c.set(run=0.); q = plate("really everything?", 0, .1, 56, GOLD); self.play(FadeOut(l), FadeIn(q), run_time=.35); self.until(T["d1"] + 14.9); bye(self); endcard(self, "Looking Selectively", END)
