"""10.11, scene 10: one word goes up without a cut, the city, and a page of test results that asks for Part 11. Gap: Epoch AI, 29 May 2026. The exam question: MMLU, virology, word for word."""
from kit import *
from city import City

T = dict(a1=0.6, b1=11.2, c1=29.4, d1=32.8, e1=52.7)
END = 63.6
MUSIC = [(0, .5), (11, .8), (28, .9), (32, .4), (51, .3), (59, .7)]
YOF = lambda q: -3.4 + (ROOFY + 3.6) * q


class Up(Build):
    """The tower of today with a word on its way. crowd: strangers' rivers; draft: guessed words behind it; meter: how full the way through the door is. chat: 9.6's window in front, glass: it turns to glass; door: weights stream through."""
    base = Build.base | dict(crowd=0., draft=0., meter=1., chat=0., glass=0., door=0.)
    def draw(self, g, v, t):
        if v["chat"] < .99 or v["glass"] > .01: super().draw(g, v, t)
        c = v["chat"]
        if c > .01:
            o = c * (1 - v["glass"]); g.rect(-7.2, -4.1, 7.2, 4.1, NIGHT, c * (1 - v["glass"] * (1 - .92 * v["door"]))); d = v["door"]
            if d > .01:
                g.rect(-.9, -3.4, .9, 3.4, C["dark"], c * d, 0, .05); [g.rect(x - .22, -3.9, x + .22, 3.9, C["steel"] * .6, c * d, .1, .05, C["steel"], .04, c * d) for x in (-1.1, 1.1)]; r = np.random.default_rng(3); n = 260; p = (r.random(n) + t * .30) % 1; y0 = r.uniform(-3.8, 3.8, n); x = -7.3 + 14.6 * p; sq = 1 - .55 * np.exp(-(x / 2.6) ** 2)
                for i in range(n): g.rect(x[i] - .17, y0[i] * sq[i] - .12, x[i] + .17, y0[i] * sq[i] + .12, C["pale"] * (.45 + .5 * r.random()), c * d, .12, .04)
            if o > .01 or v["glass"] < .99:
                g.rect(-6.6, -3.4, 6.6, 3.4, C["panel"], o, 0, .25); g.rect(-6.6, -3.4, 6.6, 3.4, C["panel"], 0, 0, .25, C["pale"], .05, c * (1 - .8 * v["glass"])); w = [1.4, .8, 1.9, 1.1, 1.6, .7, 2.0, 1.3, .9, 1.7, 1.2]; n = min(11, int((t * 2.2) % 15) + 1); x, y = -5.9, .3
                for k in range(4): g.rect(-1.2 + 0 * k, 2.6 - .42 * k, 5.9 - (1.8 if k == 3 else 0), 2.82 - .42 * k, C["slate"], o, 0, .08)
                for k in range(n):
                    if x + w[k] > 5.9: x = -5.9; y -= .85
                    g.rect(x, y - .2, x + w[k], y + .2, C["ink"] * .9, o, .1, .07); x += w[k] + .2
                (t * 1.7) % 1 < .6 and g.rect(x, y - .3, x + .1, y + .3, C["gold"], o, .8, .02)
        m = v["crowd"]
        if m > .01:
            with lens(g, v["cx"], v["cy"], v["z"]):
                q = max(v["light"], 0); y1 = YOF(q)
                for k, x in enumerate((-.62, -.46, .46, .62)): flow(g, RX + x, STRIP[3], max(STRIP[3] + .05, y1 - .25 * abs(x)), .085, t, m, k + 3)
                for k in range(4): yy = y1 - .42 - .34 * k; f = v["draft"]; f > .01 and yy > STRIP[3] and g.rect(RX - .24, yy - .11, RX + .24, yy + .11, C["dark"], .75 * f, 0, .04, C["pale"], .022, f)
        q = v["meter"]
        if v["chat"] < .5 and m > .01: g.rect(6.2, -3.2, 6.85, 3.0, C["dark"], .92 * m, 0, .12, C["pale"], .045, m); g.rect(6.28, -3.12, 6.77, -3.12 + 6.04 * max(.02, q), C["steel"] + (C["ink"] - C["steel"]) * .5, m, .4, .08)


class Charts(Canvas):
    """A page of results: many small pairs of bars. The heights are drawn, not read. at: the pair that is lit; near: how close the camera is to it."""
    base = dict(at=.6, near=1.)
    def draw(self, g, v, t):
        z = np.random.default_rng(14); n = v["near"]; at = v["at"]
        with lens(g, mix(0, -5.85 + 1.95 * min(at, 4), n), mix(0, 2.42, n), mix(1, 3.1, n)):
            g.rect(-6.8, -3.45, 6.8, 3.75, C["paper"], 1, .12, .05)
            for i in range(4):
                for j in range(7):
                    now = np.exp(-((at - (i * 7 + j)) / .55) ** 2); x, y = -5.85 + 1.95 * j, 2.05 - 1.62 * i; h = z.uniform(.55, 1.0, 3); now > .03 and g.rect(x - .85, y - .12, x + .85, y + 1.28, C["gold"], .7 * now, .3 * now, .08); g.line([(x - .72, y), (x + .72, y)], C["pencil"], .025, .8)
                    for k in range(3): g.rect(x - .62 + .43 * k, y, x - .27 + .43 * k, y + 1.12 * h[k], (C["pencil"], rgb("#8D8878"), rgb("#B3AD9B"))[k], 1, 0, .03)


class Gap(Canvas):
    """Two rows of models over time. The open ones follow the closed ones, g months behind."""
    base = dict(g=0., on=0.); X0, M = -6.2, 1.02
    def draw(self, g, v, t):
        for y, col, d in ((1.35, C["ink"], 0.), (-1.15, C["gold"], v["g"])):
            g.line([(-6.8, y), (6.8, y)], C["edge"], .06); xs = self.X0 + self.M * (np.array([0, 1.6, 2.9, 4.4, 5.7]) + d)
            for k, x in enumerate(xs): x < 6.9 and (g.disc(x, y, .20 + .08 * k, col, v["on"], .5), k == 4 and g.disc(x, y, .75 + .06 * np.sin(t * 3), col, v["on"], .3, .05))
        a, b = self.X0 + self.M * 5.7, self.X0 + self.M * (5.7 + v["g"])
        if v["g"] > .1: g.line([(a, .45), (a, -2.0)], C["pale"], .03, .7, 0, False, (.12, .1)); g.line([(a, -2.3), (b, -2.3)], C["ink"], .09, 1, .5); [g.line([(x + s * .28, -2.1), (x, -2.3), (x + s * .28, -2.5)], C["ink"], .09, 1) for x, s in ((a, 1), (b, -1))]


class Exam(Canvas):
    """11.1's sheet. The key lies face down. The pen only hovers."""
    def draw(self, g, v, t): g.rect(-6.8, -3.45, 6.8, 3.75, C["paper"], 1, .12, .05); g.rect(4.35, -3.1, 6.35, .55, rgb("#6E5A3E"), 1, 0, .12, rgb("#4A3B27"), .05, 1); [g.line([(4.6, .3 - .28 * k), (6.1, .3 - .28 * k)], rgb("#7E6A4C"), .025, 1) for k in range(12)]


class Climb(S):
    sid, T = "s10", T
    def construct(self):
        b = Up(g0=1., g1=1., g2=1., g3=1., p=1., shut=1., r=1., w=1., beams=1., shelf=0., chat=1., light=0., z=2.15, cx=1.45, cy=-1.95); self.play(b.come(.18), run_time=.2); q = label("quick to read, slow to write: why?", 0, -2.75, 48, GOLD); self.on("a1", "quick", d=-.2); self.show(q); self.on("a1", "it", d=-.1); self.play(b.to("glass", 1), b.to("door", 1), FadeOut(q), run_time=.8); k = plate("the door", 0, 0, 72, INK); self.on("a1", "door", d=-.2); self.show(k); self.on("a1", "weights", d=-.1); k2 = plate("every weight, for every word", 0, 0, 54, INK); self.trade(k, k2)
        # ---- one word
        self.until(T["b1"] - .45); self.play(FadeOut(k2), run_time=.15); self.play(b.to("chat", 0), run_time=.5); mt = plate("door", 6.2, 3.45, 34, SOFT); self.on("b1", "go", d=-.2); self.play(b.to("light", .13), run_time=.6); self.on("b1", "strangers", d=-.1); self.play(b.to("crowd", 1), b.to("meter", .8), FadeIn(mt), run_time=.5); k = plate("strangers", -1.4, -1.55, 50, INK); self.show(k, t=.25); self.on("b1", "guest", d=-.2); k2 = plate("guesses in pencil", -1.6, -1.55, 46, INK); self.play(b.to("draft", 1), b.to("meter", .6), FadeOut(k), run_time=.35); self.show(k2, t=.2)
        self.on("b1", "most", d=-.2); self.off(k2, t=.15); t1 = self.left("b1", "still", d=.1); self.play(b.to("light", .87), b.to("cy", 1.05), b.to("meter", .38), run_time=t1); k = plate("squeezed", -4.6, 3.2, 46, INK); self.on("b1", "squeezed", d=-.3); self.show(k); self.on("b1", "scout", d=-.2); k2 = plate("scouted", -4.6, 3.2, 46, INK); self.trade(k, k2); self.on("b1", "all", d=-.3); self.off(k2, t=.15); self.play(b.to("cx", 3.65), b.to("meter", .14), run_time=.8); self.on("b1", "few", 1, d=-.3); k = plate("16 of 896", -4.3, 3.2, 52, GOLD); self.show(k)
        self.until(T["b1"] + 16.75); self.play(b.to("light", 1), b.to("cx", 2.1), b.to("cy", .1), b.to("z", 1.), FadeOut(k), FadeOut(mt), b.to("crowd", 0), run_time=.9)
        # ---- the city
        self.until(T["c1"] - .4); C_ = City(self, {**{k: "cleared" for k in range(1, 10)}, 10: "named"}, zoom=2.6, cx=-1.6, cy=-1.9, level=0); self.swap(t=.3); self.add(C_); self.play(C_.to("level", 1), run_time=.3); self.play(C_.state(10, "cleared"), C_.flash(10), C_.to("zoom", 1), C_.to("cx", 0), C_.to("cy", 0), run_time=1.5); sg = C_.sign(10); end = sg[2].get_center(); [z.scale(1.5, about_point=sg[0].get_right()) for z in (sg[0], sg[3])]; VGroup(sg[0], sg[3]).shift(RIGHT * max(0, -6.75 - sg[0].get_left()[0])); sg[1].put_start_and_end_on(sg[0].get_right() + RIGHT * .05, end); sg[0].set_fill(opacity=.85); self.play(FadeIn(sg), run_time=.3)
        # ---- results
        self.until(T["d1"] - .4); self.play(FadeOut(sg), C_.to("level", 0), run_time=.3); self.remove(C_, sg); h = Charts(); ta = tag("illustration, after page 1 of the report"); ta.set_z_index(8); self.show(h, ta, t=.3); self.play(h.to("at", 3.6), run_time=self.left("d1", "another", d=-.1), rate_func=linear); self.play(h.to("near", 0), h.to("at", 9), run_time=1.2); self.play(h.to("at", 13), run_time=self.left("d1", "trails", d=-.4), rate_func=linear); k = plate("still behind the two strongest closed models", 0, .15, 43, INK, GOLD); self.play(FadeIn(k), h.to("at", 27), run_time=self.left("d1", "models", d=.3), rate_func=linear)
        self.on("d1", "in", 1, -.35); p = Gap(); so = src("Epoch AI, 29 May 2026, average over many tests; the dots are an illustration"); self.swap(p, so, t=.45); n1, n2 = says("best closed models", -6.7, 2.35, 44, INK), says("best open models", -6.7, -.2, 44, GOLD); self.play(p.to("on", 1), FadeIn(n1), FadeIn(n2), run_time=.4); self.on("d1", "open", d=-.1); self.play(p.to("g", 4), run_time=.7); m = label("4 months", 1.65, -3.2, 60, INK); self.show(m, t=.2); self.on("d1", "stricter", d=0.); self.play(FadeOut(m), run_time=.12); self.play(p.to("g", 6), run_time=.5); m = label("6 months, stricter rule", 2.65, -3.2, 56, INK); self.show(m, t=.25)
        # ---- the exam
        self.until(T["e1"] - .35); e = Exam(); tx = typed(["A virus such as influenza which", "emerges suddenly and spreads", "globally is called:"], -6.2, 2.75, 52, .82, PENCIL); an = VGroup(*[says(s, -6.2 + 4.9 * (i % 2), -.45 - 1.35 * (i // 2), 50, PENCIL) for i, s in enumerate(("A  Epidemic", "B  Endemic", "C  Pandemic", "D  Zoonotic"))]); so = src("MMLU, virology"); self.swap(e, tx, an, so, t=.45); ky = label("key", 5.35, -1.4, 40, "#E9DDBF"); self.show(ky, t=.2)
        pn = VGroup(Polygon([0, 0, 0], [-.12, -.40, 0], [-.40, -.12, 0], stroke_width=0, fill_color="#23252E", fill_opacity=1), Polygon([-.12, -.40, 0], [-1.45, -1.73, 0], [-1.73, -1.45, 0], [-.40, -.12, 0], stroke_width=0, fill_color="#C8283C", fill_opacity=1)).set_z_index(8).move_to([5.6, 2.2, 0]); self.play(FadeIn(pn), run_time=.25)          # it waits over the empty corner and points away from the answers
        dt = max(.5, (T["e1"] + 7.3 - self.renderer.time) / 5)
        for x, y, r in ((5.75, 2.45, .12), (5.5, 2.15, -.2), (5.7, 2.4, .2), (5.5, 2.2, -.15), (5.65, 2.35, .05)): self.play(pn.animate(rate_func=smooth).move_to([x, y, 0]).rotate(r), run_time=dt)
        self.until(T["e1"] + 7.6); self.swap(t=.35); endcard(self, "The Exam with Wrong Answers", END - .05); self.until(END)
