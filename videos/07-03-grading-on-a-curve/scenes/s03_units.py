"""7.3, scene 3: marks out of one, ten or a hundred. The average doesn't help with the units, so what would you divide by?"""
from kit import *

T = dict(a1=0.4, b1=18.5, c1=26.4, d1=48.6)
END = 61.4
MUSIC = [(0, .4), (16, .15), (19, .5), (26, .7), (45, .6), (50, .4), (57, .15)]
PTS = np.array([0, .5, 0, 1, .5, 0, 0, .5]); AVG = PTS.mean(); X = lambda i: -1.15 + 1.02 * i; YW = .10


def marks(m, c, v):
    """Eight scores and their average. gift: points for everybody. u: how tall one point is on the screen. The water stays where it is."""
    a = v["a"]; u = v["u"]; floor = YW - (AVG + v["gift"]) * u
    for i, p in enumerate(PTS):
        x = X(i); d = (p - AVG) * u; col = COIN if p > 0 else BAD; lo = max(floor, -4.3); rect(c, x - .38, lo, .76, max(0, min(YW, YW + d) - lo), "#8A7A45" if p > 0 else "#5A6273", .75 * a); spike(c, x, YW, .76, d, col, a); d > 0 and glow(c, x, min(YW + d, 3.9), .9, COIN, .2 * a)
    wavy(c, -1.85, 6.7, YW, m.time, a)


class Units(VoiceScene):
    T, sid = T, "s03_units"
    def construct(self):
        M = Painted(marks, a=1., gift=0., u=2.2); K = calc(-4.55, .2, 5.3); self.play(FadeIn(M), FadeIn(K), run_time=.4); self.on("a1", "calculator", d=-.1); self.go(Indicate(K, scale_factor=1.04), t=.6); self.on("a1", "ten", d=-.3); g = shown(K, "+10", BAD); self.play(FadeIn(g), M.to("gift", 10.), run_time=1.3); self.on("a1", "subtracted", d=-.1); aw = num("average", 4.46, .42, 38, WATER); self.go(FadeIn(aw), t=.3); self.on("a1", "gone", d=-.4); self.play(FadeOut(g), M.to("gift", 0.), run_time=.9)
        self.on("a1", "close", d=-.6); o1 = shown(K, "½", COIN); self.play(FadeIn(o1), run_time=.25); half = [plate("½", X(i), -3.35, 38, COIN) for i in (1, 4, 7)]; full = plate("1", X(3), -3.35, 38, COIN); self.go(*[FadeIn(q) for q in half], FadeIn(full), t=.3); self.on("a1", "out", d=-.4); w1 = num("out of 1", -4.55, 3.18, 58); self.go(FadeIn(w1), t=.3)
        self.on("a1", "out", 1, d=-.3); w2 = num("out of 10", -4.55, 3.18, 58, BAD); o5 = shown(K, "5", COIN); self.go(FadeOut(w1), FadeOut(o1), t=.15); H5 = [plate("5", X(i), -3.35, 38, COIN) for i in (1, 4, 7)]; f10 = plate("10", X(3), -3.35, 38, COIN); self.go(FadeIn(w2), FadeIn(o5), t=.2); self.go(*[FadeOut(q) for q in (*half, full)], *[FadeIn(q) for q in (*H5, f10)], t=.35); self.on("a1", "average", 1, d=-.1); self.go(Indicate(aw, scale_factor=1.3), t=.8); q = num("?", 2.4, 2.2, 150); self.on("a1", "that", 2, d=.1); self.go(FadeIn(q, scale=.7), t=.3); self.go(Indicate(q, scale_factor=1.15), t=.9)
        self.on("b1", "because", d=-.1); self.go(FadeOut(q), FadeOut(aw), t=.2); self.play(M.to("u", 22.), run_time=self.left("b1", "distance", d=.5, least=2.)); self.on("b1", "steps", d=-.2); t10 = plate("steps 10 × as long", 2.4, 2.9, 62, INK, BAD); self.go(FadeIn(t10), t=.35)
        # ---- three trees
        self.until(self.T["c1"] - .2); xs = (-4.6, 0, 4.6); F = forest(["average x1", "average x10", "average x100"], xs, bad=(2,)); F.set(a=0.); self.add(F); hs = [num(s, x, 3.0, 62) for s, x in zip(("out of 1", "out of 10", "out of 100"), xs)]; self.swap([FadeOut(z) for z in (M, K, w2, o5, *H5, f10, t10)], [F.to("a", 1.)]); self.remove(M); self.on("c1", "units", d=-.4); self.play(LaggedStart(*[FadeIn(h, shift=DOWN * .2) for h in hs], lag_ratio=.3), run_time=.8)
        cap = small("typical runs on our tree, averages of 1,000", 6.75, -3.77)
        self.on("c1", "marked", d=-.2); self.go(FadeIn(cap), t=.2); self.play(F.to("t0", 1.), F.to("o1", .3), F.to("o2", .3), run_time=self.left("c1", "groups", 1, d=0., least=2.), rate_func=linear); p0 = num("64%", xs[0], -3.4, 72, COIN); self.go(FadeIn(p0), t=.3); self.on("c1", "marked", 1, d=-.1); self.play(F.to("t1", 1.), F.to("o1", 1.), run_time=self.left("c1", "percent", d=-.6, least=1.2), rate_func=linear); p1 = num("96%", xs[1], -3.4, 72, COIN); self.go(FadeIn(p1), t=.3)
        self.on("c1", "out", 2, d=-.3); self.play(F.to("o2", 1.), run_time=.4); self.on("c1", "throws", d=-.2); self.play(F.to("t2", 1.), run_time=2.2, rate_func=linear); wr = num("36", xs[2] + 1.35, 2.40, 40, BAD); self.go(FadeIn(wr), t=.25); self.on("c1", "nearly", d=-.1); p2 = num("45% lost", xs[2], -3.4, 66, BAD); self.go(FadeIn(p2), t=.35); self.on("c1", "three", 1, d=-.1); self.go(Indicate(p2, scale_factor=1.12), t=.7)
        # ---- divide by what?
        self.until(self.T["d1"] - .1); self.play(F.to("a", .35), *[FadeOut(z) for z in (p0, p1, p2, wr, cap)], run_time=.4); self.on("d1", "hand", d=-.3); st = [num(s, x, -3.4, 52, SOFT) for s, x in zip(("short steps?", "long steps?", "tiny steps?"), xs)]; self.play(LaggedStart(*[FadeIn(q) for q in st], lag_ratio=.4), run_time=1.0)
        self.on("d1", "divide", d=-.5); S = VGroup(*[VGroup(*plate(s, -5.6 + 1.6 * i, 1.9, 92, COIN if s != "0" else INK)) for i, s in enumerate(("0", "½", "0", "1", "½", "0", "0", "½"))]).set_z_index(20); self.swap([F.to("a", 0.), *[FadeOut(z) for z in (*hs, *st)]], [FadeIn(S)], .45); self.remove(F); bar = Line([-6.3, .35, 0], [6.3, .35, 0], stroke_width=11, color=INK); self.go(Create(bar), t=.4); bx = RoundedRectangle(width=3.2, height=2.6, corner_radius=.2, stroke_color=COIN, stroke_width=8, fill_color=PANEL, fill_opacity=1).move_to([0, -1.75, 0]); q = num("?", 0, -2.42, 170, COIN); self.go(FadeIn(bx), FadeIn(q), t=.35)
        self.on("d1", "eight", d=-.2); self.play(LaggedStart(*[Indicate(z, scale_factor=1.15) for z in S], lag_ratio=.12), run_time=1.0); self.on("d1", "use", d=.1); [self.go(Indicate(q, scale_factor=1.2), Indicate(bx, scale_factor=1.05), t=.95) for _ in range(3)]; self.finish(END)
