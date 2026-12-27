"""11.2, scene 4: is 33 to 18 a lot for 51 coins?"""
from kit import *

T = dict(a1=0.4, b1=9.6, c1=20.0, d1=27.8, e1=36.8)
END = 48.6
MUSIC = [(0.0, 0.4), (9.5, 0.6), (16.7, 0.7), (20.0, 0.7), (28.0, 0.5), (36.5, 0.4), (48.0, 0.3)]
SPLITS = [(33, 18), (27, 24), (23, 28), (25, 26), (29, 22), (24, 27), (30, 21), (26, 25)]
LEAD20 = np.array([-3, 5, 1, -7, 9, -1, 3, -11, 15, 5, -5, 7, -3, 1, -9, 13, 3, -1, -5, 7])


class Pairs(Canvas):
    """Twenty pairs of equally good models. Each bar is the lead that luck gave to one side."""
    base = dict(up=0., flare=0.); X = np.linspace(-5.4, 5.4, 5); Y = np.array([2.2, .75, -.7, -2.15])
    def draw(self, g, v, t):
        for k, l in enumerate(LEAD20):
            x, y = self.X[k % 5], self.Y[k // 5]; f = sm(0, 1, v["up"] * 24 - k * .95); w = l * .078 * f; hit = abs(l) >= 15; hue = mixc(C["a"] if l > 0 else C["b"], C["gold"], v["flare"] * hit); dim = 1 - .55 * v["flare"] * (not hit)
            g.rect(x - 1.27, y - .60, x + 1.27, y + .60, C["dark"], 1, 0, .1, C["gold"] if hit and v["flare"] > .5 else C["edge"], .03 + .04 * hit * v["flare"], .8); g.rect(min(x, x + w), y - .26, max(x, x + w), y + .26, hue * dim, 1, .2 + .8 * hit * v["flare"], .04); g.line([(x, y - .45), (x, y + .45)], C["ink"], .04, .9 * dim)


class CoinsScene(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Coins([pile(*s, seed=k) for k, s in enumerate(SPLITS)]); tg = tag(); LA = label("A", -5.2, 2.0, 66, AT); LB = label("B", 1.7, 2.0, 66, BT); na = count(lambda: m.counts()[0], -3.2, 2.0, 80, AT); nb = count(lambda: m.counts()[1], 3.7, 2.0, 80, BT); self.play(m.come(.35), FadeIn(LA), FadeIn(LB), FadeIn(tg), run_time=.35); self.add(na, nb); self.on("a1", "33"); self.play(bump(na, 1.25), run_time=.6); self.on("a1", "18"); self.play(bump(nb, 1.25), run_time=.6)
        self.on("a1", "equally", d=-.3); q = label("if they were equally good", 0, 3.25, 38, INK); self.play(FadeIn(q), run_time=.3); self.on("a1", "one", d=-.2); self.play(bump(LA, 1.4), run_time=.45); self.play(bump(LB, 1.4), run_time=.45); self.on("a1", "toss", d=-.4); self.play(FadeOut(q), run_time=.2); self.play(m.to("stage", 1), run_time=1.3, rate_func=linear)
        self.on("b1", "throw", d=-.2); self.play(m.to("stage", 2), run_time=1.3, rate_func=linear); self.on("b1", "at", 1, d=-.3); r = label("33 or more on one side?", 0, 3.25, 38, GOLD); self.play(FadeIn(r), run_time=.3)
        self.on("b1", "one", d=0); self.play(m.to("stage", 7), run_time=self.T["c1"] - .4 - self.renderer.time, rate_func=linear); na.clear_updaters(); nb.clear_updaters()
        # ---- a million rounds
        bye(self); h = Hill(); tg = tag(); X = Hill.x; F = VGroup(label("18 or fewer", X(13.4), -3.15, 36, BT), label("33 or more", X(37.6), -3.15, 36, AT), label("even", 0, -3.15, 36, SAND)); self.play(h.come(.2), FadeIn(F[2]), FadeIn(tg), run_time=.2); n = count(lambda: h.rounds(), -4.35, 2.75, 54, INK); nl = label("rounds of 51 coins", -4.35, 2.05, 32, SAND); self.add(n); self.play(FadeIn(nl), h.to("fill", 1), run_time=self.left("c1", "lopsided", d=-.4), rate_func=linear); n.clear_updaters()
        self.on("c1", "lopsided", d=-.3); self.play(h.to("tail", 1), FadeIn(F[:2]), run_time=.5); s = stamp("1 in 20", 4.5, 1.9, 84, GOLD, 5); self.on("c1", "one", d=-.2); self.play(slam(s)); self.until(T["d1"] - .3)
        # ---- the range, narrowed
        bye(self); p = Gap(w=5.09); W = rulerwords(0, 34, 1.35).shift(DOWN * .15); tg = tag(); self.play(p.come(.2), FadeIn(W), FadeIn(tg), run_time=.3); s = stamp("1 in 20", -4.8, 2.8, 66, GOLD, 5); self.on("d1", "second", d=-.1); self.play(slam(s)); self.on("d1", "tying", d=0); p.set(ghost=5.09); self.play(p.to("w", 2.79), run_time=2.); lo, hi = label("0.2", gx(.21) + .78, 1.25, 48, GOLD), label("5.8", gx(5.79), 1.25, 48, INK); self.play(FadeIn(hi), run_time=.3); self.on("d1", "zero", d=-.2); self.play(FadeIn(lo), run_time=.3); self.on("d1", "close"); self.play(bump(lo, 1.3), run_time=.8)
        # ---- what it doesn't mean
        self.until(T["e1"] - .3); bye(self); v = Pairs(); hd = label("20 pairs, all equally good", 0, 3.2, 40, INK); a = VGroup(stamp("1 in 20", 0, 1.5, 120, GOLD, 0), label("chance that A is no better than B", 0, -1.2, 62, INK)); self.play(FadeIn(a[0]), run_time=.3); self.play(FadeIn(a[1]), run_time=.3); st = Line(A(-6.2, -1.15), A(6.2, -.8), color=WRONG, stroke_width=9).set_z_index(9); self.on("e1", "isnt", d=0); self.play(Create(st), run_time=.4); self.on("e1", "means", d=-.35); bye(self); tg = tag(); self.play(v.come(.2), FadeIn(hd), FadeIn(tg), run_time=.25); self.play(v.to("up", 1), run_time=self.left("e1", "about", d=-.3), rate_func=linear); self.on("e1", "one", d=-.15); f = label("one of them: a lead of 15", 0, 3.2, 40, GOLD); self.play(v.to("flare", 1), FadeOut(hd), run_time=.25); self.play(FadeIn(f), run_time=.25); self.close(END, .3)
