from kit import *
T = dict(a1=0.4, b1=15.5, c1=23.8, d1=33.6, e1=44.3, f1=53.9)
END = 60.9
MUSIC = [(0, .3), (9.8, 0), (12.8, .9), (15.4, .35), (51.2, 0), (53.6, .35)]
XF = np.array([0, 0, .77, .81, .80, .77, .79, .765, .71, .66, .60, .63, .605, .62, .62, .60, .67, .71, .785, .79, .765, .885, .85, .86, .86, .87, .85, .88, .87, .82, .855, .55])     # read off Figure 12 of Xiao et al.
PX = lambda i: -6.12 + 1.02 * i


class Row(Canvas):
    """The last word asks: thirteen shares, averaged over the 144 heads."""
    base = dict(up=0., cups=0.)
    def draw(self, g, v, t):
        floor(g, -6.7, 6.7, -2.1)
        for i, z in enumerate(LAST):
            u = float(np.clip(v["up"] * 1.6 - .05 * i, 0, 1)); cup = i in (8, 11); col = C["gold"] if i == 0 else mixc(C["ink"] * .9, C["hot"], v["cups"]) if cup else C["ink"] * (.9 - .5 * v["cups"]); column(g, PX(i), .84, -2.1, 10. * z * float(ease(0, 1, u)), col, 1, .4 if i == 0 or cup else .15, t)
        if v["cups"] > .01: y = -.85; g.line([(PX(8), -1.65), (PX(8), y), (PX(11), y), (PX(11), y - .1)], C["ink"], .04, v["cups"])
        q = (np.arange(6) / 6 + t * .4) % 1; arc = lambda w: ((1 - w) ** 2 * PX(12) + 2 * w * (1 - w) * 1.5 + w * w * (PX(0) + .5), (1 - w) ** 2 * -.95 + 2 * w * (1 - w) * 4.2 + w * w * 1.3); s = np.linspace(0, 1, 40); g.line(list(zip(*arc(s))), C["orange"], .035, .45, .4); g.dots(*arc(q), C["orange"], np.sin(np.pi * q), 5, .9)


class Long(Canvas):
    """pos: where we are in 4,096 tiles, from the last to the first. Then one bar for every floor."""
    base = dict(pos=4095., big=0., out=0., up=0., half=0.)
    def draw(self, g, v, t):
        a = 1 - v["out"]; p = v["pos"]
        if a > .01:
            for i in range(max(0, int(p) - 9), int(p) + 11):
                x = (i - p) * 1.6; fade = a
                if abs(x) < 7.6: word(g, x, -2.3, i, 1.42, 1.5, fade, edge=C["gold"] if i == 0 else None); column(g, x, 1.1, -1.42, (.08 + .22 * float(hsh(i, 9))) if i else 0, C["ink"] * .8, fade, .1, t)
            g.line([(-6.4, 3.2), (6.4, 3.2)], C["trough"] * 1.8, .16, a); X = -6.4 + 12.8 * p / 4095; g.line([(X, 3.2), (6.4, 3.2)], C["orange"], .16, a, .5); g.disc(X, 3.2, .17, C["ink"], a, .8); column(g, -p * 1.6, 1.42, -1.42, 4.5 * v["big"], C["gold"], a * (p < 9), .5, t)
        if v["up"] > 0:
            floor(g, -6.6, 6.6, -2.75)
            for i, z in enumerate(XF): column(g, -6.36 + .41 * i, .31, -2.75, 6. * z * float(ease(0, 1, np.clip(v["up"] * 1.6 - .6 * i / 32, 0, 1))), C["gold"], 1, .3, t)
            if v["half"] > .01: g.line([(-6.6, .25), (-6.6 + 13.2 * v["half"], .25)], C["ink"], .035, .9, 0, False, (.16, .12))


class S03Edge(Look):
    T, sid = T, "s03"
    def construct(self):
        w = Wall(); self.play(w.come(.2), FadeIn(src("GPT-2 small, all 144 heads, measured")), run_time=.2); self.play(w.to("show", 12, rate_func=linear), run_time=self.left("a1", "side")); self.until(self.t("b1", d=-2.4)); self.play(w.to("gold", 1), w.to("dim", 1), run_time=1.5); self.on("b1", "brightest", 0, -.2); self.play(w.to("zoom", 1), w.to("dim", .25), run_time=1.6)
        h = (NEAR[3] - NEAR[1]) / 12; row = VGroup(*[says(x, NEAR[0] - .25, NEAR[3] - (i + .5) * h - .12, 32, SOFT, True) for i, x in enumerate(WORDS[1:])]); self.play(FadeIn(row), FadeIn(says("one of the 144", 6.7, 3.2, 40, INK, True)), run_time=.4); self.on("b1", "first", 0, -.1); she = label("She", NEAR[0] + .26, 3.2, 46, GOLD); self.play(FadeIn(she), run_time=.3); self.until(self.t("c1", d=-.35))
        c = Row(); ws = [label(x, PX(i), -2.72 - .58 * (i % 2), 38, GOLD if i == 0 else ORANGE if i == 12 else INK) for i, x in enumerate(WORDS)]; self.next(c, *ws, src("GPT-2 small, average over all 144 heads")); self.play(c.to("up", 1), run_time=1.8); self.on("c1", "11"); p11 = label("11%", (PX(8) + PX(11)) / 2, -.65, 60); self.play(c.to("cups", 1), FadeIn(p11), run_time=.5); self.on("c1", "52"); p52 = label("52%", PX(0) + 1.95, 2.35, 84, GOLD); self.play(FadeIn(p52), run_time=.4); self.until(self.t("d1", d=-.5))
        f = Long(); a = src("read off the chart: Xiao et al., Figure 12. Llama 2, 7 billion weights"); n = follow(lambda: (f"word {int(round(f['pos'])) + 1 if f['pos'] > 4080 or f['pos'] < 12 else int(round(f['pos'] / 50)) * 50 + 1:,}", 0, 2.2, 54, INK)); self.next(f, n, a); self.play(f.to("pos", 4086, rate_func=linear), run_time=self.left("d1", "4", 0, -.9)); self.play(f.to("pos", 0, rate_func=lambda u: ease(0, 1, u)), run_time=self.left("d1", "nearly", 0, -1.0)); self.play(f.to("big", .72), run_time=.6); self.play(f.to("out", 1), FadeOut(n), run_time=.3)
        l1 = label("the share of the first word, on each of 32 floors", 0, 3.3, 44); self.play(f.to("up", 1), FadeIn(l1), run_time=1.6); self.on("d1", "half", 0, -.5); self.play(f.to("half", 1), run_time=.6); hp = plate("half", -6.05, .62, 38); self.play(FadeIn(hp), run_time=.3); self.until(self.t("e1", d=-.5))
        g = Pages(cen=1.); ws = ride(g, FOUR, g.word, 50, GOLD); self.next(g, ws, tag("words from Moby-Dick, to show the idea")); self.on("e1", "replace"); self.play(g.to("brk", 1), run_time=1.3); self.on("e1", "breaks"); la = label("four line breaks", 0, -2.6, 56, GOLD); self.play(FadeIn(la), run_time=.3); self.until(self.t("f1", d=-2.5))
        r = Gauge(n=np.log10(5.4)); d = dial(r, "{:.1f}"); self.next(r, *d, src("Xiao et al., 2023, Table 1. Llama 2, 13 billion weights")); self.play(r.to("shake", 1.3), run_time=.3); self.play(r.to("n", np.log10(9.), rate_func=there_and_back), run_time=1.3); self.play(r.to("n", np.log10(5.6)), r.to("shake", 0), run_time=.5); self.on("f1", "worked", 0, -.1); self.play(FadeOut(d[0]), FadeOut(d[1]), run_time=.25); self.play(FadeIn(label("original words  5.40", 0, -1.3, 60)), FadeIn(label("line breaks  5.60", 0, -2.45, 60, GOLD)), run_time=.35)
        self.on("f1", "what", 1, -.25); g = Pages(brk=1.); self.next(g); self.on("f1", "first", 0, -.2); self.close(END, .16)
